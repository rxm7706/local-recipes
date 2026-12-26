"""The id-mint-collision source -- a capability, requirement, Epic or Story id this branch adds that another branch
holds with different text is a named FAIL (``DOCTOR-CAP-110``, doctor Story 86.1; operator ruling (ek) of 2026-12-19,
principle P5).

On 2026-12-19 two side sessions, each on its own branch, minted ``DOCTOR-CAP-108`` with different text, and nothing
saw it before a merge would have: ``ticket-trace`` and ``spec-lint`` read one tree, and no check compared the ids one
branch adds with those another holds. This source compares them, in ``detectors-ci``, for every harness.

**What a branch mints.** The ids this branch (``HEAD``) holds and the base does not, the base being the merge base of
``HEAD`` and ``origin/main``, resolved as ``writer-lock`` resolves it. Three kinds, each read from the planning
store's tracked files through the store adapter (``sources/store.py``), at a revision with ``git show``, never from a
working tree:

* a requirement line ``- <PREFIX>-(CAP|REQ)-<n>:`` of an initiative ticket -- the text compared is its clause (the
  words after the ``:``);
* an ``[[epic]]`` id of an initiative's ``tickets.toml``, named ``Epic <n>`` of that initiative -- the text is its
  ``title``;
* an ``[[entry]]`` id of an epic's ``tickets.toml``, named ``Story <epic id>.<n>`` of that initiative -- the text is
  its ``title``. The epic's id is the one the initiative's ``tickets.toml`` gives the epic folder's slug, so two
  branches that mint one Story id under two folders collide.

Only the files the branch changed since the base are read (``git diff --name-status`` over the store folder), and an
id of a changed file the base's own copy holds is not a mint. A branch that mints nothing is one OK row that reads no
other branch.

**Which other branches.** Each local branch and each remote-tracking branch (every remote) whose tip is

* not contained in ``origin/main`` (a merged branch is main's, not another branch's);
* not contained in ``HEAD`` (a tip behind this branch, or a pull request's own head inside its merge commit, is this
  branch's own history) and not this branch's own upstream (the remote-tracking ref its configured upstream names, or
  its own name under a remote), which a rewrite of the branch leaves at the old tip until the push;
* newer than the window -- 30 days by default, ``--window-days`` of the source (``gather``'s ``window_days``) -- by its
  committer date;

the tips de-duplicated by commit: a commit under three names is read once and the finding names all three. For each,
the same files are read at the tip with ``git show``, from the tip's own merge base with ``origin/main`` (what that
branch added), and each id this branch mints is looked up there. The same id with the same text -- compared with runs
of white space collapsed -- passes; the same id with different text is one FAIL for each other commit, naming the id,
both branches and both texts. An id that this branch and the tip both hold at ``git merge-base HEAD <tip>`` is no
second mint -- both inherited it from an ancestor that ``origin/main`` does not contain (a stacked branch, a lane of an
integration branch) -- and a later wording of it on one side is not a collision. A tip that cannot be read (no merge base
with ``origin/main``, a ``tickets.toml`` that does not parse) is not read, and the count of such tips is evidence.

**Verdicts.** One FAIL ``id-mint-collision`` for each id and each other commit that holds it with other text; else one
OK ``id-mint-collision`` row saying how many ids the branch mints and how many branches were read. Evidence carries
``branches_read`` and ``window_days``. A remote whose fetched heads are all in ``origin/main`` or in this branch holds no
other branch, so a mint there is OK with no branch read (2026-12-20: a new repository's first pull request). A branch that
mints an id while no other branch could be read and no remote head was fetched, an unresolvable
``origin/main``, and a store file at this branch that cannot be read, are one cannot-evaluate WARN
(``id-mint-collision-unevaluable``, evidence ``unevaluable: true``; ``spec-pyforge-doctor:AD-15``), which
``--fail-unevaluable`` (``gather``'s ``unevaluable_fails``) makes a FAIL: the Detectors job runs it so, after it has
fetched the remote's branch heads, and a runner that lost them cannot pass the step.

**Read-only, independent, never a fetch.** Every git read goes through ``cli_bridge.run_git``
(``spec-pyforge-doctor:AD-5``): ``for-each-ref``, ``merge-base``, ``rev-parse``, ``symbolic-ref``, ``diff`` and ``show``.
No ref is written, no object fetched (the Detectors job fetches before the step), no station package is imported
(``spec-pyforge-doctor:AD-1``, ``spec-pyforge-doctor:AD-11``), and nothing in the judged tree is written. A WARN never
changes the exit code (``spec-pyforge-doctor:AD-2``); a collision is a FAIL by ``DOCTOR-CAP-110``'s own words.
"""

from __future__ import annotations

import re
import time
from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from pathlib import Path

from pyforge.core.errors import PyforgeError

from ..cli_bridge import CliBridgeError, run_git
from ..models import UNEVALUABLE_EVIDENCE_KEY, DoctorStatus, Finding, Source
from ..refs import ORIGIN_MAIN, display_ref
from . import degrade_on_exception, fail_unevaluable, store

__all__ = ("DEFAULT_WINDOW_DAYS", "gather")

#: How far back a tip's committer date may be for the branch to count (``--window-days`` of the source).
DEFAULT_WINDOW_DAYS = 30

_CHECK = "id-mint-collision"
#: ``spec-pyforge-doctor:AD-15``'s ``<source>-unevaluable`` check for a cannot-evaluate WARN.
_CHECK_UNEVALUABLE = f"{_CHECK}-unevaluable"

_SHORT_SHA = 12
_SECONDS_PER_DAY = 86_400
_UNIT_SEPARATOR = "\x1f"
#: The capability and requirement ids a requirement line may mint: ``<PREFIX>-CAP-<n>`` and ``<PREFIX>-REQ-<n>``.
_MINTED_REQUIREMENT = re.compile(r"^[A-Z][A-Z0-9]{0,5}-(?:CAP|REQ)-[0-9]+$")
_SPACES = re.compile(r"\s+")
#: ``git diff --name-status``'s letter for a path the base holds and the revision lacks, and for one the base never had.
_DELETED = "D"
_ADDED = "A"

_REQUIREMENT, _EPIC, _STORY = "requirement", "epic", "story"
_Key = tuple[str, str, str]


class _Unevaluable(PyforgeError, Exception):
    """An input cannot be read -- one cannot-evaluate WARN, never an OK."""

    def __init__(self, message: str, **evidence: object) -> None:
        super().__init__(message)
        self.evidence = evidence


@dataclass(frozen=True)
class _Mint:
    """One id a revision holds: its kind, the project it belongs to (``None`` for a requirement id, which carries its
    own prefix), the id as that kind writes it, and the text it is compared by."""

    kind: str
    project: str | None
    id: str
    text: str

    @property
    def key(self) -> _Key:
        return (self.kind, self.project or "", self.id)

    @property
    def label(self) -> str:
        if self.kind == _EPIC:
            return f"Epic {self.id} of {self.project}"
        if self.kind == _STORY:
            return f"Story {self.id} of {self.project}"
        return self.id


@dataclass(frozen=True)
class _Tip:
    """One commit that is the tip of at least one branch, with the names of those branches, sorted."""

    sha: str
    names: tuple[str, ...]


@dataclass(frozen=True)
class _File:
    """One changed file that holds ids: ``git diff``'s status letter and what ``store.id_bearing_file`` says it holds."""

    status: str
    initiative: str
    kind: str
    slug: str | None


@dataclass(frozen=True)
class _Wanted:
    """What a tip is read for: the requirement ids this branch mints, and the Epics and the Stories' epics it mints,
    each by project. A file that cannot hold one of them is not read."""

    requirements: frozenset[str]
    epics: frozenset[tuple[str, str]]
    story_epics: frozenset[tuple[str, str]]

    @classmethod
    def of(cls, mints: Iterable[_Mint]) -> _Wanted:
        mints = tuple(mints)
        return cls(
            requirements=frozenset(m.id for m in mints if m.kind == _REQUIREMENT),
            epics=frozenset((m.project or "", m.id) for m in mints if m.kind == _EPIC),
            story_epics=frozenset((m.project or "", m.id.partition(".")[0]) for m in mints if m.kind == _STORY),
        )

    def project_wants_epics(self, project: str) -> bool:
        return any(wanted == project for wanted, _ in self.epics)


def _git(target: Path, *args: str) -> str | None:
    """``git`` stdout, or ``None`` on any failure -- ``sources/writer_lock.py``'s own wrapper. Routes through
    ``cli_bridge.run_git`` (``spec-pyforge-doctor:AD-5``: the sole subprocess site)."""
    try:
        return run_git(target, list(args))
    except CliBridgeError, UnicodeDecodeError:
        return None


def _normal(text: str) -> str:
    """``text`` with each run of white space one space: wrapping and spacing are no difference of text."""
    return _SPACES.sub(" ", text).strip()


def _short(sha: str) -> str:
    return sha[:_SHORT_SHA]


# -- reading a revision --------------------------------------------------------------------------------------------


def _changed(target: Path, *revisions: str) -> dict[str, _File]:
    """The paths of the store that hold ids and that ``revisions`` change (``git diff``'s own two forms: ``<base>
    <head>``, or one ``<main>...<tip>``), each with its status letter and what it holds. Renames are split into a delete
    and an add, so a moved file names both paths. RAISES ``_Unevaluable`` on a git failure."""
    output = _git(target, "diff", "--name-status", "--no-renames", "-z", *revisions, "--", store.store_rel())
    if output is None:
        raise _Unevaluable(f"could not diff {' '.join(revisions)}", revisions=list(revisions))
    parts = [part for part in output.split("\0") if part]
    changed: dict[str, _File] = {}
    for status, path in zip(parts[0::2], parts[1::2], strict=False):
        classified = store.id_bearing_file(path)
        if classified is not None:
            changed[path] = _File(status[:1], *classified)
    return changed


class _Reader:
    """The ids of the files of one revision, read with ``git show``."""

    def __init__(self, target: Path, rev: str) -> None:
        self._target = target
        self._rev = rev
        self._texts: dict[str, str] = {}
        self._epic_ids: dict[str, dict[str, str]] = {}

    def _text(self, path: str) -> str:
        if path not in self._texts:
            text = _git(self._target, "show", f"{self._rev}:{path}")
            if text is None:
                raise _Unevaluable(f"could not read {path} at {_short(self._rev)}", path=path, rev=self._rev)
            self._texts[path] = text.removeprefix("﻿")
        return self._texts[path]

    def _epic_id(self, initiative: str, slug: str) -> str:
        """The id of the epic folder ``slug`` as the initiative's ``tickets.toml`` gives it at this revision; the
        folder's own name when that file is not there or does not list it (a tree ``ticket-trace`` reports on)."""
        if initiative not in self._epic_ids:
            path = store.breakdown_rel(initiative)
            ids: dict[str, str] = {}
            text = self._texts.get(path)
            if text is None:
                shown = _git(self._target, "show", f"{self._rev}:{path}")
                text = None if shown is None else shown.removeprefix("\ufeff")
            if text is not None:
                self._texts[path] = text
                for table in store.breakdown_tables(text, "epic", f"{_short(self._rev)}:{path}"):
                    number = store.tree_id(table.get("id"))
                    if number is not None and isinstance(table.get("slug"), str):
                        ids[table["slug"]] = number
            self._epic_ids[initiative] = ids
        return self._epic_ids[initiative].get(slug, slug)

    def mints(self, files: Mapping[str, _File], wanted: _Wanted | None = None) -> dict[_Key, _Mint]:
        """The ids ``files`` hold at this revision, by key; with ``wanted``, only those ids, and a file that cannot hold
        one is not read. RAISES ``_Unevaluable`` when a path cannot be read, and ``store.StoreUnavailable`` when a file is
        not what the store adapter reads."""
        found: dict[_Key, _Mint] = {}
        for path, file in sorted(files.items()):
            project = store.project_slug(file.initiative)
            where = f"{_short(self._rev)}:{path}"
            if file.kind == "ticket":
                if wanted is not None and not wanted.requirements:
                    continue
                text = self._text(path)
                if wanted is not None and not any(id_ in text for id_ in wanted.requirements):
                    continue
                for requirement in store.requirements_in_text(text, where):
                    if _MINTED_REQUIREMENT.match(requirement.id) and (
                        wanted is None or requirement.id in wanted.requirements
                    ):
                        self._add(found, _Mint(_REQUIREMENT, None, requirement.id, _normal(requirement.text)))
            elif file.kind == "epics":
                if wanted is not None and not wanted.project_wants_epics(project):
                    continue
                for table in store.breakdown_tables(self._text(path), "epic", where):
                    number = store.tree_id(table.get("id"))
                    if number is not None and (wanted is None or (project, number) in wanted.epics):
                        self._add(found, _Mint(_EPIC, project, number, _normal(str(table.get("title", "")))))
            elif file.slug is not None:
                if wanted is not None and not wanted.story_epics:
                    continue
                epic = self._epic_id(file.initiative, file.slug)
                if wanted is not None and (project, epic) not in wanted.story_epics:
                    continue
                for table in store.breakdown_tables(self._text(path), "entry", where):
                    number = store.tree_id(table.get("id"))
                    if number is not None:
                        self._add(
                            found, _Mint(_STORY, project, f"{epic}.{number}", _normal(str(table.get("title", ""))))
                        )
        return found

    @staticmethod
    def _add(found: dict[_Key, _Mint], mint: _Mint) -> None:
        found.setdefault(mint.key, mint)  # an id a file holds twice is the first line's: ticket-trace reports the rest


# -- this branch ---------------------------------------------------------------------------------------------------


def _rev_parse(target: Path, rev: str) -> str:
    """The commit ``rev`` names; RAISES ``_Unevaluable`` when it names none."""
    output = _git(target, "rev-parse", "--verify", "--quiet", f"{rev}^{{commit}}")
    sha = output.strip() if output else ""
    if not sha:
        raise _Unevaluable(f"{display_ref(rev)} cannot be resolved here", rev=display_ref(rev))
    return sha


def _merge_base(target: Path, head: str) -> str:
    """``git merge-base refs/remotes/origin/main <head>``; RAISES ``_Unevaluable`` when it cannot be resolved."""
    output = _git(target, "merge-base", ORIGIN_MAIN, head)
    base = output.strip() if output else ""
    if not base:
        shown = display_ref(ORIGIN_MAIN)
        raise _Unevaluable(
            f"no merge base of {shown} and HEAD -- {shown} cannot be resolved here", base=shown, head="HEAD"
        )
    return base


def _current_branch(target: Path) -> str | None:
    """The branch ``HEAD`` is on, or ``None`` when it is detached (CI's merge of a pull request)."""
    output = _git(target, "symbolic-ref", "--short", "--quiet", "HEAD")
    return output.strip() if output and output.strip() else None


def _branch_name(branch: str | None, head: str) -> str:
    """This branch's name, or ``HEAD (<commit>)`` when HEAD is detached."""
    return branch or f"HEAD ({_short(head)})"


def _own_upstreams(target: Path, branch: str | None) -> frozenset[str]:
    """The remote-tracking refs that are this branch's own earlier tip: its configured upstream, and the ref of its own
    name under each remote. A rewrite (an amend, a rebase) leaves the old tip there until the push, and the rewritten
    ``HEAD`` does not contain it."""
    if branch is None:
        return frozenset()
    found: set[str] = set()
    upstream = _git(target, "for-each-ref", "--format=%(upstream)", f"refs/heads/{branch}")
    if upstream and upstream.strip():
        found.add(upstream.strip())
    listing = _git(target, "for-each-ref", "--format=%(refname)", "refs/remotes")
    for refname in (listing or "").splitlines():
        if refname.removeprefix("refs/remotes/").partition("/")[2] == branch:
            found.add(refname)
    return frozenset(found)


def _own_mints(target: Path, head: str, base: str) -> dict[_Key, _Mint]:
    """The ids ``head`` holds that ``base`` does not: of the files the branch changed, those of ``head`` less those of
    ``base``. RAISES ``_Unevaluable``."""
    changed = _changed(target, base, head)
    try:
        at_head = _Reader(target, head).mints({path: f for path, f in changed.items() if f.status != _DELETED})
        at_base = _Reader(target, base).mints({path: f for path, f in changed.items() if f.status != _ADDED})
    except store.StoreUnavailable as exc:
        raise _Unevaluable(f"a store file of this branch cannot be read: {exc}") from exc
    return {key: mint for key, mint in at_head.items() if key not in at_base}


# -- the other branches --------------------------------------------------------------------------------------------


def _refs_not_in(target: Path, rev: str) -> dict[str, tuple[str, int]]:
    """Each local branch and remote-tracking ref whose tip ``rev`` does not contain, by full refname, with its tip and
    committer date (seconds). A remote's ``HEAD`` symbolic ref is no branch. RAISES ``_Unevaluable``."""
    output = _git(
        target,
        "for-each-ref",
        "--no-merged",
        rev,
        f"--format=%(refname){_UNIT_SEPARATOR}%(objectname){_UNIT_SEPARATOR}%(committerdate:unix)",
        "refs/heads",
        "refs/remotes",
    )
    if output is None:
        raise _Unevaluable(f"could not list the branches not contained in {display_ref(rev)}", rev=display_ref(rev))
    found: dict[str, tuple[str, int]] = {}
    for line in output.splitlines():
        refname, _, rest = line.partition(_UNIT_SEPARATOR)
        sha, _, date = rest.partition(_UNIT_SEPARATOR)
        if not refname or refname.endswith("/HEAD") or not sha or not date.isdigit():
            continue
        found[refname] = (sha, int(date))
    return found


def _fetched_other_than_main(target: Path) -> tuple[str, ...]:
    """The remote-tracking branch refs other than ``origin/main`` (and a remote's ``HEAD``), whose presence shows the
    remote's heads were fetched. RAISES ``_Unevaluable``."""
    output = _git(target, "for-each-ref", "--format=%(refname)", "refs/remotes")
    if output is None:
        raise _Unevaluable("could not list the remote-tracking refs")
    return tuple(
        ref
        for ref in output.splitlines()
        if ref and not ref.endswith("/HEAD") and ref != "refs/remotes/" + ORIGIN_MAIN.removeprefix("refs/remotes/")
    )


def _tips(target: Path, head: str, window_days: int, skip: frozenset[str]) -> tuple[_Tip, ...]:
    """The tips of the other branches this source reads, de-duplicated by commit: not contained in ``origin/main`` or
    in ``head``, not a ref of ``skip`` (this branch's own upstream), and newer than the window. RAISES ``_Unevaluable``."""
    outside_main = _refs_not_in(target, ORIGIN_MAIN)
    outside_head = _refs_not_in(target, head)
    cutoff = time.time() - window_days * _SECONDS_PER_DAY
    by_commit: dict[str, list[str]] = {}
    for refname, (sha, date) in outside_main.items():
        if refname in outside_head and refname not in skip and date >= cutoff:
            by_commit.setdefault(sha, []).append(display_ref(refname))
    return tuple(
        _Tip(sha, tuple(sorted(names))) for sha, names in sorted(by_commit.items(), key=lambda item: sorted(item[1]))
    )


def _tip_mints(target: Path, tip: _Tip, wanted: _Wanted) -> dict[_Key, _Mint] | None:
    """The ids of ``wanted`` that ``tip`` added over its own merge base with ``origin/main``, or ``None`` when it cannot
    be read there."""
    try:
        changed = _changed(target, f"{ORIGIN_MAIN}...{tip.sha}")
        return _Reader(target, tip.sha).mints({path: f for path, f in changed.items() if f.status != _DELETED}, wanted)
    except _Unevaluable, store.StoreUnavailable:
        return None


def _inherited(
    target: Path, base: str, head: str, tip: _Tip, wanted: _Wanted, seen: dict[str, frozenset[_Key] | None]
) -> frozenset[_Key] | None:
    """The ids of ``wanted`` that this branch and ``tip`` both hold at their merge base: they inherited them from a
    shared ancestor that ``origin/main`` does not contain (a stacked branch, a lane of an integration branch), so
    neither minted them and a later wording on one side is no second mint. Empty when that merge base is ``base`` or
    behind it, where no id this branch mints can be. ``seen`` keeps each merge base's answer; ``None`` when the
    ancestor cannot be read."""
    output = _git(target, "merge-base", head, tip.sha)
    common = output.strip() if output else ""
    if not common or common == base or _git(target, "merge-base", "--is-ancestor", common, base) is not None:
        return frozenset()
    if common not in seen:
        try:
            changed = _changed(target, base, common)
            held = _Reader(target, common).mints(
                {path: f for path, f in changed.items() if f.status != _DELETED}, wanted
            )
            seen[common] = frozenset(held)
        except _Unevaluable, store.StoreUnavailable:
            seen[common] = None
    return seen[common]


# -- the findings --------------------------------------------------------------------------------------------------


def _unevaluable(message: str, **evidence: object) -> Finding:
    return Finding(
        source=Source.ID_MINT_COLLISION,
        check=_CHECK_UNEVALUABLE,
        status=DoctorStatus.WARN,
        message=f"{message} -- id mint collisions cannot be evaluated",
        evidence={**evidence, UNEVALUABLE_EVIDENCE_KEY: True},
    )


def _collision(name: str, base: str, mine: _Mint, tip: _Tip, theirs: _Mint, read: int, window_days: int) -> Finding:
    others = ", ".join(tip.names)
    plural = "branches" if len(tip.names) > 1 else "branch"
    return Finding(
        source=Source.ID_MINT_COLLISION,
        check=_CHECK,
        status=DoctorStatus.FAIL,
        message=(
            f'{mine.label}: this branch ({name}) adds it as "{mine.text}" and {plural} {others} holds it as '
            f'"{theirs.text}" -- one of the two takes another id before either merges'
        ),
        evidence={
            "id": mine.id,
            "kind": mine.kind,
            "initiative": mine.project,
            "branch": name,
            "other_branches": list(tip.names),
            "other_commit": tip.sha,
            "text": mine.text,
            "other_text": theirs.text,
            "merge_base": base,
            "branches_read": read,
            "window_days": window_days,
        },
    )


def _gather(target: Path, window_days: int) -> tuple[Finding, ...]:
    if window_days < 1:
        raise ValueError(f"window_days must be at least 1, got {window_days}")
    shown = display_ref(ORIGIN_MAIN)
    try:
        head = _rev_parse(target, "HEAD")
        base = _merge_base(target, head)
        own = _own_mints(target, head, base)
        branch = _current_branch(target)
        name = _branch_name(branch, head)
        evidence: dict[str, object] = {
            "branch": name,
            "merge_base": base,
            "minted": len(own),
            "window_days": window_days,
        }
        if not own:
            return (
                Finding(
                    source=Source.ID_MINT_COLLISION,
                    check=_CHECK,
                    status=DoctorStatus.OK,
                    message=(
                        f"this branch ({name}) adds no capability, requirement, Epic or Story id over {shown} "
                        f"(merge base {_short(base)}): nothing to compare, no other branch read"
                    ),
                    evidence={**evidence, "branches_read": 0},
                ),
            )
        tips = _tips(target, head, window_days, _own_upstreams(target, branch))
        fetched = _fetched_other_than_main(target) if not tips else ()
    except _Unevaluable as exc:
        return (_unevaluable(str(exc), branches_read=0, **exc.evidence),)

    if not tips and fetched:
        # The remote's heads were fetched (a remote-tracking ref besides origin/main exists) and every one is contained
        # in origin/main or in this branch: no other branch exists that could hold an id with other text. A runner that
        # lost the heads holds no such ref and stays unevaluable below (2026-12-20, the one-repository reset).
        return (
            Finding(
                source=Source.ID_MINT_COLLISION,
                check=_CHECK,
                status=DoctorStatus.OK,
                message=(
                    f"this branch ({name}) adds {len(own)} id(s) over {shown} (merge base {_short(base)}), and the "
                    f"remote holds no other branch: its {len(fetched)} fetched head(s) are all in {shown} or in this branch"
                ),
                evidence={**evidence, "branches_read": 0, "remote_heads_fetched": len(fetched)},
            ),
        )

    findings: list[Finding] = []
    read = unreadable = 0
    held: list[tuple[_Tip, dict[_Key, _Mint], frozenset[_Key]]] = []
    wanted = _Wanted.of(own.values())
    ancestors: dict[str, frozenset[_Key] | None] = {}
    for tip in tips:
        mints = _tip_mints(target, tip, wanted)
        inherited = None if mints is None else _inherited(target, base, head, tip, wanted, ancestors)
        if mints is None or inherited is None:
            unreadable += 1
            continue
        read += 1
        held.append((tip, mints, inherited))
    if read == 0:
        return (
            _unevaluable(
                f"this branch ({name}) adds {len(own)} id(s) over {shown} (merge base {_short(base)}), and no other branch "
                f"could be read ({len(tips)} tip(s) not contained in {shown} or in this branch and newer than "
                f"{window_days} days, {unreadable} unreadable)",
                **{**evidence, "branches_read": 0, "branches_unreadable": unreadable},
            ),
        )
    for key, mine in own.items():
        for tip, mints, inherited in held:
            theirs = mints.get(key)
            if key not in inherited and theirs is not None and theirs.text != mine.text:
                findings.append(_collision(name, base, mine, tip, theirs, read, window_days))
    if findings:
        return tuple(findings)
    return (
        Finding(
            source=Source.ID_MINT_COLLISION,
            check=_CHECK,
            status=DoctorStatus.OK,
            message=(
                f"this branch ({name}) adds {len(own)} id(s) over {shown} (merge base {_short(base)}), and none is held "
                f"with other text by the {read} other branch(es) read (tips newer than {window_days} days that "
                f"{shown} does not contain)"
            ),
            evidence={**evidence, "branches_read": read, "branches_unreadable": unreadable},
        ),
    )


def gather(
    target: Path, *, window_days: int = DEFAULT_WINDOW_DAYS, unevaluable_fails: bool = False
) -> tuple[Finding, ...]:
    """Judge whether an id this branch mints is held with different text by another branch (``DOCTOR-CAP-110``).

    One FAIL for each minted id and each other commit that holds it with other text, naming the id, both branches and
    both texts; else one OK row. A branch that mints an id while no other branch is readable, an unresolvable
    ``origin/main`` and an unreadable store file of this branch are one cannot-evaluate WARN
    (``spec-pyforge-doctor:AD-15``); with ``unevaluable_fails`` (``--fail-unevaluable``, which the blocking Detectors
    step passes) that WARN, and the outer ``degrade_on_exception`` net's, are each one FAIL of the same check.
    ``window_days`` is how far back a tip's committer date may be for the branch to be read."""
    findings = degrade_on_exception(
        Source.ID_MINT_COLLISION, _CHECK_UNEVALUABLE, lambda: _gather(Path(target), window_days)
    )
    return fail_unevaluable(findings) if unevaluable_fails else findings
