"""Stories 32.3 and 44.4 / SCRIBE-CAP-35 -- no initiative ticket is behind its memlog.

Ruling 1 of 2026-11-10 makes Dream plus memlog the seed, and ruling (n) of 2026-12-06 ("Through bmad-agent-po") has a
container ticket's requirement and invariant lines change only through ``bmad-agent-po``, which records the decision in
the ticket's ``.memlog.md`` first. The deterministic half of fidelity is small: an entry added to the memlog after the
ticket's requirement or invariant lines last changed means the ticket is behind.

The live subjects are every initiative ticket the store-path resolver ``pyforge.core.planning_store`` names, each
station's and the guild's (rulings (ah), (ai) and (bf) of 2026-12-07 fold the four Guild Specs into the guild's
initiative, so no Spec folder is read any more): the ticket ``<folder>/<folder>.md`` of each ``initiative_dir``, and
the ``.memlog.md`` beside it. A name whose ticket is missing fails, naming the path looked for, and a folder the program
holds beside them that the resolver does not name fails, naming it. For each ticket, C is the commit that last changed
its requirement or invariant lines: the lines under ``## Requirements``, ``## Capabilities`` or ``## Capabilities
Matrix`` and under ``## Invariants`` or ``## Constraints``, as v7's ``tickets.py`` reads a container; a change to any
other section is not a change of them. An entry of the working-tree memlog that the memlog at C does not hold, and that
is not bookkeeping, is behind; an entry that rewords the one whose place it takes is that entry (``reworded``). Every non-bookkeeping entry is judged, events included. No date is read from an entry's
text or from frontmatter: git dates everything.

Entries are parsed and classified by ``scripts/fleet_scan.py`` (``_parse_memlog_body`` and
``_memlog_entry_is_bookkeeping``), where marshal Story 139.14 leaves the definition: an ``event`` whose text starts
``Surface reconcile`` or ``Story N.M landed``, on an initiative's memlog as on a Spec's (ruling (ak)), whether or not
chain currency keeps the edge it was written for (ruling (al)). This module defines none, and normalises a tag the way
that function does (the kind is the text before `` by ``). An uncommitted change of the lines counts as a change. In a
shallow clone (CI checks out two commits) C collapses to the base tip or the head, so the same rule judges exactly the
entries the change under test added without a change of the lines; the shrink rule (a known row that is no longer
behind fails) runs only with full history, which is the local merge bar.

Known rows live in ``data/spec_behind_memlog_known.json``: initiative name -> rows of ``fingerprint`` (the first 16
hex digits of the SHA-256 of the entry line), ``kind``, ``committed`` (the date of the commit that added the entry) and
``owner`` (the initiative asked to follow its memlog). The file only shrinks. Scribe's own ticket is judged with no
known row. Nothing is re-derived here: the LLM comparison stays ``memlog-fidelity-check --compare``.

The live tests read every initiative and ``scripts/``, so the module is marked ``live_tree``; the repository root is
resolved only inside the tests, so collecting the package half outside the repository imports nothing from it. Fixture
stores are written by the testing kit's builder (marshal Story 139.3) into a scratch git repository.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass, replace
from pathlib import Path

import pytest
from pyforge.core import planning_store
from pyforge.testing_kit import ticket_store as kit

pytestmark = pytest.mark.live_tree

KNOWN_FILE = Path(__file__).resolve().parent / "data" / "spec_behind_memlog_known.json"
SCRIBE = "scribe"
MEMLOG = ".memlog.md"
#: v7's sections of a container ticket: its requirement lines, then its invariant lines (``tickets.py``).
LINE_SECTIONS = frozenset({"requirements", "capabilities", "capabilities matrix", "invariants", "constraints"})
ROW_KEYS = frozenset({"fingerprint", "kind", "committed", "owner"})
_HEADING = re.compile(r"^#{1,2}[ \t]+")
_SECTION = re.compile(r"^##[ \t]+(.+?)[ \t]*$")
_FENCE = re.compile(r"^[ ]{0,3}(`{3,}|~{3,})")


def _repo_root() -> Path:
    here = Path(__file__).resolve()
    for candidate in here.parents:
        if (candidate / "pixi.toml").is_file() and (candidate / ".agents" / "skills").is_dir():
            return candidate
    raise AssertionError("could not locate repo root (pixi.toml + .agents/skills)")


@pytest.fixture(autouse=True)
def _fleet_scan_importable(monkeypatch: pytest.MonkeyPatch) -> None:
    """``scripts/fleet_scan.py`` holds the definition of bookkeeping; a bare ``pytest`` run puts no ``scripts`` on the
    import path, so each test puts the checkout's own there."""
    monkeypatch.syspath_prepend(_repo_root() / "scripts")


def _git(root: Path, *args: str) -> str:
    """Run a read-only git command in ``root``; a hook's ``GIT_*`` variables never redirect it."""
    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    result = subprocess.run(["git", *args], cwd=root, env=env, capture_output=True, text=True, check=False)
    assert result.returncode == 0, f"git {' '.join(args)} failed in {root}: {result.stderr.strip()}"
    return result.stdout


@dataclass(frozen=True)
class Behind:
    """One memlog entry its initiative ticket's requirement and invariant lines have not followed."""

    initiative: str
    fingerprint: str
    kind: str
    line: str


def fingerprint(line: str) -> str:
    """The first 16 hex digits of the SHA-256 of the entry line."""
    return hashlib.sha256(line.strip().encode("utf-8")).hexdigest()[:16]


#: Ruling (fd) of 2026-12-20: a full link to an old pull request or issue of this repository became plain text, `old PR N`
#: or `old issue N`. The rewording of an entry's reference is no new entry.
_OLD_REFERENCE = re.compile(
    r"(?:(?:https?://)?github\.com/)?rxm7706/local-recipes(?:/pull/|/issues/|#)(\d+)|old (?:PR|issue) (\d+)"
)


def same_entry(line: str) -> str:
    """The line as the memlog at the ticket's last change would hold it: an old pull request or issue reference reads
    the same before and after ruling (fd)."""
    return _OLD_REFERENCE.sub(lambda match: f"<old reference {match.group(1) or match.group(2)}>", line.strip())


#: How much of the words of the two an entry and the one it rewords share, at least. The sweep of 2026-12-26, which
#: changed names in some 600 entries, left every pair above 0.8.
REWORDED = 0.75
_WORD = re.compile(r"[a-z0-9]+")
_NUMBER = re.compile(r"\d+")


def rewords(new: str, old: str) -> bool:
    """``new`` is ``old`` in other words: the two share ``REWORDED`` of their words, and ``new`` holds no number (a date,
    an id, a pull request) that ``old`` lacks."""
    if not set(_NUMBER.findall(new)) <= set(_NUMBER.findall(old)):
        return False
    words, before = set(_WORD.findall(new.lower())), set(_WORD.findall(old.lower()))
    return len(words & before) >= REWORDED * len(words | before)


def reworded(changed: Sequence[tuple[str, str]], gone: Sequence[tuple[str, str]]) -> set[str]:
    """The lines of ``changed`` that reword an entry of ``gone``, both ``(line, kind)`` in the memlog's order.

    A memlog grows at its end only, so an entry the older memlog holds and the current one lacks was reworded or deleted
    where it stood. Each changed entry takes the first entry of its kind it rewords after the one before it took."""
    found: set[str] = set()
    start = 0
    for line, kind in changed:
        for index in range(start, len(gone)):
            if gone[index][1] == kind and rewords(line, gone[index][0]):
                found.add(line)
                start = index + 1
                break
    return found


def entry_kind(tag: str) -> str:
    """The tag normalised as fleet_scan's classifier reads it: the kind is the text before `` by ``."""
    return tag.split(" by ", 1)[0].strip()


def is_shallow(root: Path) -> bool:
    return _git(root, "rev-parse", "--is-shallow-repository").strip() == "true"


def ticket_path(root: Path, name: str) -> Path:
    """The initiative ticket of ``name``: ``<folder>/<folder>.md`` of the resolver's ``initiative_dir``."""
    folder = planning_store.initiative_dir(root, name)
    return folder / f"{folder.name}.md"


def ticket_lines(text: str) -> tuple[str, ...]:
    """The ticket's requirement and invariant lines: the non-blank lines of its ``LINE_SECTIONS``, in order.

    A section runs from its ``##`` heading to the next heading of level one or two; a heading inside a code fence is
    no heading. The frontmatter is no section."""
    lines = text.splitlines()
    if lines and lines[0].strip() == "---":
        end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), len(lines) - 1)
        lines = lines[end + 1 :]
    out: list[str] = []
    inside = fenced = False
    for line in lines:
        if _FENCE.match(line):
            fenced = not fenced
        elif not fenced and _HEADING.match(line.strip()):
            section = _SECTION.match(line.strip())
            inside = bool(section) and section.group(1).strip().lower() in LINE_SECTIONS
            continue
        if inside and line.strip():
            out.append(line.strip())
    return tuple(out)


def _lines_at(root: Path, commit: str, rel: str) -> tuple[str, ...] | None:
    if not _git(root, "ls-tree", "--name-only", commit, "--", rel).strip():
        return None
    return ticket_lines(_git(root, "show", f"{commit}:{rel}"))


def last_change(root: Path, rel: str) -> str | None:
    """The commit that last changed the ticket's requirement or invariant lines.

    ``None`` when the working tree changes them, or git does not track the ticket: an uncommitted change counts as a
    change. In a shallow clone the boundary commit stands as the one that
    added the ticket."""
    current = ticket_lines((root / rel).read_text(encoding="utf-8"))
    commits = _git(root, "log", "--format=%H", "--", rel).split()
    versions = [_lines_at(root, commit, rel) for commit in commits]
    if not versions or versions[0] != current:
        return None
    for index, commit in enumerate(commits):
        before = versions[index + 1] if index + 1 < len(versions) else None
        if versions[index] != before:
            return commit
    raise AssertionError(f"{rel}: no commit changed its lines")  # pragma: no cover -- the oldest version differs


def behind_entries(root: Path, name: str) -> list[Behind]:
    """The working-tree memlog's entries that the memlog at the ticket's last change lacks, bookkeeping aside."""
    from fleet_scan import _memlog_entry_is_bookkeeping, _parse_memlog_body

    memlog = planning_store.initiative_dir(root, name) / MEMLOG
    if not memlog.is_file():
        return []
    commit = last_change(root, ticket_path(root, name).relative_to(root).as_posix())
    if commit is None:
        return []
    memlog_rel = memlog.relative_to(root).as_posix()
    rendered = ""
    if _git(root, "ls-tree", "--name-only", commit, "--", memlog_rel).strip():
        rendered = _git(root, "show", f"{commit}:{memlog_rel}")
    before = [(same_entry(line), entry_kind(tag)) for line, tag, _text in _parse_memlog_body(rendered)]
    now = [(line, tag, text) for line, tag, text in _parse_memlog_body(memlog.read_text(encoding="utf-8"))]
    old, held = {line for line, _kind in before}, {same_entry(line) for line, _tag, _text in now}
    changed = [(line, entry_kind(tag)) for line, tag, _text in now if same_entry(line) not in old]
    in_place = reworded(changed, [entry for entry in before if entry[0] not in held])
    return [
        Behind(name, fingerprint(line), entry_kind(tag), line.strip())
        for line, tag, text in now
        if same_entry(line) not in old and line not in in_place and not _memlog_entry_is_bookkeeping(tag, text)
    ]


def collection_problems(root: Path, names: Sequence[str]) -> list[str]:
    """A name whose ticket is missing, naming the path looked for; a folder beside the initiatives it does not name."""
    folders = {planning_store.initiative_dir(root, name): name for name in names}
    problems = [
        f"{name}: no initiative ticket at {ticket_path(root, name).relative_to(root).as_posix()}"
        for name in names
        if not ticket_path(root, name).is_file()
    ]
    for parent in sorted({folder.parent for folder in folders}):
        if parent.is_dir():
            problems += [
                f"{child.name}: the program holds this initiative ({child.relative_to(root).as_posix()}) and the "
                "test does not collect it"
                for child in sorted(parent.iterdir())
                if child.is_dir() and child not in folders
            ]
    return problems


def load_known(path: Path) -> dict[str, list[dict[str, str]]]:
    """The known-rows file, its shape checked: initiative -> non-empty rows with the four keys and an initiative owner."""
    data = json.loads(path.read_text(encoding="utf-8"))
    assert isinstance(data, dict), f"{path.name}: expected an object of initiative -> rows"
    owners = planning_store.initiatives()
    for name, rows in data.items():
        assert name in owners, f"{path.name}: {name!r} names no initiative of {', '.join(owners)}"
        assert isinstance(rows, list) and rows, f"{path.name}: {name} holds no rows; drop the key"
        for row in rows:
            assert isinstance(row, dict) and set(row) == ROW_KEYS, f"{path.name}: {name} row {row!r}"
            assert row["owner"] in owners, f"{path.name}: {name} row {row['fingerprint']} owner {row['owner']!r}"
    return data


def judge(root: Path, known: Mapping[str, list[dict[str, str]]], names: Iterable[str] | None = None) -> list[str]:
    """Every finding, each naming the initiative and the entry, the known row or the path.

    ``names`` defaults to every initiative the resolver names. A ticket that is missing, or a folder the program holds
    that ``names`` leaves out, fails. A behind entry with no known row fails. With full history a known row that is no
    longer behind fails too (the file only shrinks); a shallow clone skips that rule, since there the rows older than
    the base tip are invisible.
    """
    collected = tuple(planning_store.initiatives() if names is None else names)
    full_history = not is_shallow(root)
    problems = collection_problems(root, collected)
    for name in collected:
        ticket = ticket_path(root, name)
        if not ticket.is_file():
            continue
        rows = known.get(name, [])
        allowed = {row["fingerprint"] for row in rows}
        entries = behind_entries(root, name)
        problems += [
            f"{name}: {ticket.relative_to(root).as_posix()} is behind its memlog -- its requirement and invariant "
            f"lines have not changed since this {entry.kind} entry ({entry.fingerprint}): {entry.line}"
            for entry in entries
            if entry.fingerprint not in allowed
        ]
        if full_history:
            current = {entry.fingerprint for entry in entries}
            problems += [
                f"{name}: known row {row['fingerprint']} ({row['kind']}, owner {row['owner']}) is no longer behind; "
                f"drop it from {KNOWN_FILE.name}"
                for row in rows
                if row["fingerprint"] not in current
            ]
    if full_history:
        problems += [
            f"{name}: known rows for an initiative the test does not collect; drop them from {KNOWN_FILE.name}"
            for name in sorted(set(known) - set(collected))
        ]
    return problems


# --- the live tree ---------------------------------------------------------------------------------


def test_live_tree_no_initiative_ticket_is_behind_its_memlog() -> None:
    root = _repo_root()
    found = [name for name in planning_store.initiatives() if ticket_path(root, name).is_file()]
    assert found, f"no initiative ticket under {planning_store.store_root(root).relative_to(root).as_posix()}"
    problems = judge(root, load_known(KNOWN_FILE))
    assert not problems, (
        "initiative tickets behind their memlog (record the decision in the ticket's requirement or invariant lines "
        "through bmad-agent-po):\n" + "\n".join(problems)
    )


def test_scribe_ticket_is_judged_with_no_known_row() -> None:
    root = _repo_root()
    ticket = ticket_path(root, SCRIBE)
    assert ticket.is_file(), f"no initiative ticket at {ticket.relative_to(root).as_posix()}"
    assert SCRIBE not in load_known(KNOWN_FILE), f"{SCRIBE} takes no known row"
    assert [entry.line for entry in behind_entries(root, SCRIBE)] == []


# --- planted fixture stores ------------------------------------------------------------------------

_MEMLOG_HEAD = "---\ntopic: demo memlog\nupdated: 2026-01-01\n---\n\n"
_CAP_1 = "- (capability) CAP-1 (ready 2026-01-01) -- the first capability"
_REQUIREMENTS = "## Requirements\n\n- DEMO-CAP-1: the first capability. Success: it holds"
_CONSTRAINTS = "## Constraints\n\n- **AD-1 (one rule):** the rule holds"
_NOTES = "## Notes\n\n- Assumption: the demo is small"


def _run(cwd: Path, *args: str) -> None:
    """A git write in a planted repository, isolated from the operator's and any hook's git config."""
    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    env.update(
        GIT_CONFIG_GLOBAL=os.devnull,
        GIT_CONFIG_NOSYSTEM="1",
        GIT_AUTHOR_NAME="fixture",
        GIT_AUTHOR_EMAIL="fixture@example.invalid",
        GIT_COMMITTER_NAME="fixture",
        GIT_COMMITTER_EMAIL="fixture@example.invalid",
    )
    result = subprocess.run(["git", *args], cwd=cwd, env=env, capture_output=True, text=True, check=False)
    assert result.returncode == 0, f"git {' '.join(args)}: {result.stderr.strip()}"


def _initiative(name: str, *entries: str) -> kit.Initiative:
    body = "\n\n".join((_REQUIREMENTS, _CONSTRAINTS, _NOTES))
    return kit.Initiative(name, body=body, memlog=_MEMLOG_HEAD + "".join(f"{entry}\n" for entry in entries))


@dataclass
class _Store:
    """A scratch git repository holding a kit-built store; each change rebuilds it with the kit's builder."""

    repo: Path
    initiatives: dict[str, kit.Initiative]

    def build(self, files: Mapping[str, str] | None = None) -> None:
        kit.build_store(self.repo, self.initiatives.values(), files=files)

    def append(self, *entries: str, name: str = SCRIBE) -> None:
        current = self.initiatives[name]
        memlog = (current.memlog or "") + "".join(f"{entry}\n" for entry in entries)
        self.initiatives[name] = replace(current, memlog=memlog)
        self.build()

    def rewrite(self, old: str, new: str, name: str = SCRIBE) -> None:
        """Change one line of the ticket's body (a requirement, an invariant or a note)."""
        current = self.initiatives[name]
        assert old in current.body, f"{old!r} is not in the ticket's body"
        self.initiatives[name] = replace(current, body=current.body.replace(old, new))
        self.build()

    def rewrite_memlog(self, old: str, new: str, name: str = SCRIBE) -> None:
        """Change the text of one memlog entry in place."""
        current = self.initiatives[name]
        assert old in (current.memlog or ""), f"{old!r} is not in the memlog"
        self.initiatives[name] = replace(current, memlog=(current.memlog or "").replace(old, new))
        self.build()

    def commit(self, message: str) -> None:
        _run(self.repo, "add", "-A")
        _run(self.repo, "commit", "-q", "-m", message)

    def ticket(self, name: str = SCRIBE) -> str:
        return ticket_path(self.repo, name).relative_to(self.repo).as_posix()


def _plant(tmp_path: Path, *entries: str, names: Sequence[str] = (SCRIBE,)) -> _Store:
    """A repository whose kit-built store (each initiative's memlog holding ``entries``) lands in one commit."""
    repo = tmp_path / "repo"
    repo.mkdir()
    store = _Store(repo, {name: _initiative(name, *entries) for name in names})
    store.build()
    _run(repo, "init", "-q", "-b", "main")
    store.commit("build the demo store")
    return store


def _row(line: str, kind: str, owner: str = SCRIBE) -> dict[str, str]:
    return {"fingerprint": fingerprint(line), "kind": kind, "committed": "2026-01-02", "owner": owner}


def test_fixture_decision_entry_its_requirement_lines_have_not_followed_is_behind(tmp_path: Path) -> None:
    store = _plant(tmp_path, _CAP_1)
    added = "- (decision by operator, 2026-01-02) CAP-1 also covers the second case"
    store.append(added)
    store.commit("memlog only, the lines unchanged")

    problems = judge(store.repo, {}, names=(SCRIBE,))

    assert problems == [
        f"{SCRIBE}: {store.ticket()} is behind its memlog -- its requirement and invariant lines have not changed "
        f"since this decision entry ({fingerprint(added)}): {added}"
    ]


def test_fixture_decision_entry_its_requirement_lines_followed_is_clean(tmp_path: Path) -> None:
    store = _plant(tmp_path, _CAP_1)
    store.append("- (decision) CAP-1 also covers the second case")
    store.rewrite("Success: it holds", "Success: it holds in both cases")
    store.commit("the decision and its requirement line move in one commit")
    assert judge(store.repo, {}, names=(SCRIBE,)) == []

    later = "- (decision) the requirement line moves in a later commit"
    store.append(later)
    store.commit("memlog first")
    assert len(judge(store.repo, {}, names=(SCRIBE,))) == 1
    store.rewrite("in both cases", "in both cases, and later")
    store.commit("then the requirement line")
    assert judge(store.repo, {}, names=(SCRIBE,)) == []


def test_fixture_bookkeeping_entry_alone_is_clean_and_its_contract_twin_is_judged(tmp_path: Path) -> None:
    store = _plant(tmp_path, _CAP_1)
    store.append(
        "- (event) Surface reconcile 2026-01-03: src/demo/module.py moved under this initiative",
        "- (event by marshal) Story 3.2 landed (merge 0123abcd)",
    )
    store.commit("bookkeeping only")
    assert judge(store.repo, {}, names=(SCRIBE,)) == []

    twin = "- (event) Companion 2026-01-04: companions gains contract.md"
    store.append(twin)
    store.commit("a contract event")
    problems = judge(store.repo, {}, names=(SCRIBE,))
    assert len(problems) == 1 and "this event entry" in problems[0] and problems[0].endswith(twin), problems


def test_fixture_an_invariant_line_change_follows_and_a_note_change_does_not(tmp_path: Path) -> None:
    store = _plant(tmp_path, _CAP_1)
    entry = "- (direction) the rule holds everywhere"
    store.append(entry)
    store.rewrite("the demo is small", "the demo is small and plain")
    store.commit("the entry with a change of the Notes only")
    problems = judge(store.repo, {}, names=(SCRIBE,))
    assert len(problems) == 1 and problems[0].endswith(entry), problems

    store.rewrite("the rule holds", "the rule holds everywhere")
    store.commit("the invariant line follows")
    assert judge(store.repo, {}, names=(SCRIBE,)) == []


def test_fixture_typed_tag_is_judged_as_its_kind(tmp_path: Path) -> None:
    store = _plant(tmp_path, _CAP_1)
    store.append("- (event by operator, 2026-09-14) Surface reconcile 2026-09-14: src/demo/module.py")
    store.commit("a typed bookkeeping event")
    assert judge(store.repo, {}, names=(SCRIBE,)) == []

    store.append("- (decision by operator, 2026-09-14) Retire the satellite")
    store.commit("a typed decision")
    assert [entry.kind for entry in behind_entries(store.repo, SCRIBE)] == ["decision"]
    problems = judge(store.repo, {}, names=(SCRIBE,))
    assert len(problems) == 1 and "this decision entry" in problems[0], problems


def test_fixture_an_entry_reworded_only_by_the_old_reference_ruling_is_the_same_entry(tmp_path: Path) -> None:
    """Ruling (fd) of 2026-12-20 turns a full link to an old pull request or issue of this repository into plain text
    (`old PR N`, `old issue N`): that rewording of an entry is no new entry, and an entry added beside it still is."""
    store = _plant(
        tmp_path,
        _CAP_1,
        "- (decision by operator) 2026-01-02 (found landing rxm7706/local-recipes#1605): the rule holds",
        "- (finding) 2026-01-03 see https://github.com/rxm7706/local-recipes/pull/2236 and "
        "https://github.com/rxm7706/local-recipes/issues/77",
    )
    store.rewrite_memlog("rxm7706/local-recipes#1605", "old PR 1605")
    store.rewrite_memlog("https://github.com/rxm7706/local-recipes/pull/2236", "old PR 2236")
    store.rewrite_memlog("https://github.com/rxm7706/local-recipes/issues/77", "old issue 77")
    store.commit("the entries' old links become text")
    assert judge(store.repo, {}, names=(SCRIBE,)) == []

    other = "- (decision by operator) 2026-01-04 (found landing old PR 1606): the rule moves"
    store.append(other)
    store.commit("a new entry beside the reworded ones")
    problems = judge(store.repo, {}, names=(SCRIBE,))
    assert len(problems) == 1 and problems[0].endswith(other), problems

    store.rewrite_memlog("old PR 1605", "old PR 1999")
    store.commit("another PR number is another entry")
    assert len(judge(store.repo, {}, names=(SCRIBE,))) == 2


_REWORDED_FROM = (
    "- (decision by operator) 2026-01-02 the pull verb reads the ledger twin and names each story by its key",
    "- (decision by operator) 2026-01-03 the push verb writes the ledger twin and names each story by its key",
)


def test_fixture_an_entry_reworded_in_place_is_no_new_entry(tmp_path: Path) -> None:
    """A memlog grows at its end only, so an entry that takes another's place rewords it: a sweep that changes one name
    in many entries adds none. An entry the sweep deletes changes nothing, and one appended beside it is judged."""
    dropped = "- (change) 2026-01-04 the picture of the old store leaves the page"
    store = _plant(tmp_path, _CAP_1, *_REWORDED_FROM, dropped)
    store.rewrite_memlog("the ledger twin", "the ticket tree")
    store.rewrite_memlog(f"{dropped}\n", "")
    store.commit("the sweep")
    assert judge(store.repo, {}, names=(SCRIBE,)) == []

    added = "- (decision by operator) 2026-01-05 the push verb writes the ticket tree and marks each story done"
    store.append(added)
    store.commit("a new decision beside the reworded ones")
    problems = judge(store.repo, {}, names=(SCRIBE,))
    assert len(problems) == 1 and problems[0].endswith(added), problems


@pytest.mark.parametrize(
    ("old", "new"),
    [
        pytest.param("2026-01-03 the push verb", "2026-01-09 the push verb", id="another-date"),
        pytest.param("(decision by operator) 2026-01-03", "(correction) 2026-01-03", id="another-kind"),
        pytest.param(
            "the push verb writes the ledger twin and names each story by its key",
            "no verb writes to a remote store",
            id="another-text",
        ),
    ],
)
def test_fixture_an_entry_that_says_something_else_in_its_place_is_judged(tmp_path: Path, old: str, new: str) -> None:
    store = _plant(tmp_path, _CAP_1, *_REWORDED_FROM)
    store.rewrite_memlog(old, new)
    store.commit("an entry replaced")
    assert len(judge(store.repo, {}, names=(SCRIBE,))) == 1


def test_fixture_the_guild_ticket_is_judged_like_a_station_ticket(tmp_path: Path) -> None:
    store = _plant(tmp_path, _CAP_1, names=(SCRIBE, "guild"))
    added = "- (decision) the guild's rule moves"
    store.append(added, name="guild")
    store.commit("the guild's memlog only")

    problems = judge(store.repo, {}, names=(SCRIBE, "guild"))

    assert len(problems) == 1, problems
    assert problems[0].startswith(f"guild: {store.ticket('guild')} is behind its memlog"), problems
    assert problems[0].endswith(added), problems


def test_fixture_a_missing_ticket_names_the_path_looked_for(tmp_path: Path) -> None:
    store = _plant(tmp_path, _CAP_1)
    looked_for = ticket_path(store.repo, "guild").relative_to(store.repo).as_posix()

    assert judge(store.repo, {}, names=(SCRIBE, "guild")) == [f"guild: no initiative ticket at {looked_for}"]


def test_fixture_an_initiative_the_test_does_not_collect_is_named(tmp_path: Path) -> None:
    store = _plant(tmp_path, _CAP_1)
    scribe_folder = planning_store.initiative_dir(store.repo, SCRIBE)
    tenth = scribe_folder.name.replace(SCRIBE, "tenth")
    rel = scribe_folder.parent.relative_to(planning_store.store_root(store.repo)).as_posix()
    store.build(files={f"{rel}/{tenth}/{tenth}.md": "---\ntype: initiative\ntitle: tenth\n---\n\n# tenth\n"})
    store.commit("a folder the resolver does not name")
    held = (scribe_folder.parent / tenth).relative_to(store.repo).as_posix()

    assert judge(store.repo, {}, names=(SCRIBE,)) == [
        f"{tenth}: the program holds this initiative ({held}) and the test does not collect it"
    ]


def test_fixture_known_row_is_tolerated(tmp_path: Path) -> None:
    store = _plant(tmp_path, _CAP_1)
    line = "- (correction) CAP-1 reads CAP-2"
    store.append(line)
    store.commit("memlog only")

    assert judge(store.repo, {SCRIBE: [_row(line, "correction")]}, names=(SCRIBE,)) == []
    assert len(judge(store.repo, {}, names=(SCRIBE,))) == 1


def test_fixture_stale_known_row_fails_with_full_history(tmp_path: Path) -> None:
    store = _plant(tmp_path, _CAP_1)
    line = "- (correction) CAP-1 reads CAP-2"
    store.append(line)
    store.commit("memlog only")
    known = {SCRIBE: [_row(line, "correction")]}
    assert judge(store.repo, known, names=(SCRIBE,)) == []

    store.rewrite("DEMO-CAP-1: the first capability", "DEMO-CAP-1: the first capability, as corrected")
    store.commit("the requirement line follows")
    assert not is_shallow(store.repo)
    problems = judge(store.repo, known, names=(SCRIBE,))
    assert len(problems) == 1, problems
    assert f"known row {fingerprint(line)}" in problems[0] and "no longer behind" in problems[0]
    assert judge(store.repo, {}, names=(SCRIBE,)) == []
    assert judge(store.repo, {"guild": [_row(line, "correction")]}, names=(SCRIBE,)) == [
        f"guild: known rows for an initiative the test does not collect; drop them from {KNOWN_FILE.name}"
    ]


def test_fixture_depth_two_clone_flags_the_change_and_skips_the_shrink_rule(tmp_path: Path) -> None:
    origin = _plant(tmp_path, _CAP_1)
    older = "- (decision) an entry the base tip already carried"
    origin.append(older)
    origin.commit("base tip: memlog only")
    added = "- (direction) the change under test"
    origin.append(added)
    origin.commit("head: memlog only")
    stale = "- (correction) a row a later change of the lines cleared"
    known = {SCRIBE: [_row(older, "decision"), _row(stale, "correction")]}

    full = judge(origin.repo, known, names=(SCRIBE,))
    assert len(full) == 2 and full[0].endswith(added) and f"known row {fingerprint(stale)}" in full[1], full

    _run(tmp_path, "clone", "-q", "--depth", "2", origin.repo.as_uri(), "clone")
    clone = tmp_path / "clone"
    assert is_shallow(clone)
    shallow = judge(clone, known, names=(SCRIBE,))
    assert len(shallow) == 1 and shallow[0].endswith(added), shallow
    assert judge(clone, {SCRIBE: [*known[SCRIBE], _row(added, "direction")]}, names=(SCRIBE,)) == []


def test_fixture_uncommitted_change_of_the_lines_counts_and_of_a_note_does_not(tmp_path: Path) -> None:
    store = _plant(tmp_path, _CAP_1)
    store.append("- (direction) the ticket should say more")
    store.commit("memlog only")
    assert len(judge(store.repo, {}, names=(SCRIBE,))) == 1

    store.rewrite("the demo is small", "the demo is small, not yet committed")
    assert len(judge(store.repo, {}, names=(SCRIBE,))) == 1
    store.rewrite("it holds", "it holds, not yet committed")
    assert judge(store.repo, {}, names=(SCRIBE,)) == []


def test_fixture_an_untracked_ticket_counts_as_a_change(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    repo.mkdir()
    _run(repo, "init", "-q", "-b", "main")
    _run(repo, "commit", "-q", "--allow-empty", "-m", "an empty start")
    store = _Store(repo, {SCRIBE: _initiative(SCRIBE, _CAP_1, "- (decision) not yet committed")})
    store.build()
    assert last_change(repo, store.ticket()) is None
    assert judge(repo, {}, names=(SCRIBE,)) == []


@pytest.mark.parametrize(
    ("body", "lines"),
    [
        pytest.param(
            "## Requirements\n\n- R-1: one\n\n## Notes\n\n- a note\n\n## Constraints\n\n- AD-1: two\n",
            ("- R-1: one", "- AD-1: two"),
            id="requirements-and-constraints",
        ),
        pytest.param(
            "## Capabilities\n\n- C-1: one\n### a sub-heading\n- C-2: two\n# Top\n- not a line\n",
            ("- C-1: one", "### a sub-heading", "- C-2: two"),
            id="capabilities-to-the-next-top-heading",
        ),
        pytest.param(
            "## Invariants\n\n- I-1: one\n```\n## Notes\n```\n- I-2: two\n## Notes\n- a note\n",
            ("- I-1: one", "```", "## Notes", "```", "- I-2: two"),
            id="a-heading-in-a-fence-is-no-heading",
        ),
        pytest.param("---\ntitle: x\n---\n\n# x\n\n## Notes\n\n- a note\n", (), id="no-line-section"),
    ],
)
def test_ticket_lines_reads_the_requirement_and_invariant_sections(body: str, lines: tuple[str, ...]) -> None:
    assert ticket_lines(body) == lines


# --- the shape of the known rows ------------------------------------------------------------------


def _known_file(tmp_path: Path, data: object) -> Path:
    path = tmp_path / "known.json"
    path.write_text(json.dumps(data), encoding="utf-8")
    return path


def _a_row(**overrides: str) -> dict[str, str]:
    owner = next(iter(planning_store.initiatives()))
    return {"fingerprint": "abc", "kind": "decision", "committed": "2026-12-19", "owner": owner, **overrides}


def test_load_known_returns_a_file_of_the_right_shape_unchanged(tmp_path: Path) -> None:
    owner = next(iter(planning_store.initiatives()))
    data = {owner: [_a_row()]}

    assert load_known(_known_file(tmp_path, data)) == data
    assert load_known(_known_file(tmp_path, {})) == {}


@pytest.mark.parametrize(
    ("data", "complaint"),
    [
        pytest.param([], "expected an object of initiative -> rows", id="not-an-object"),
        pytest.param({"no-such-initiative": [{}]}, "names no initiative", id="a-key-that-names-no-initiative"),
        pytest.param({next(iter(planning_store.initiatives())): []}, "holds no rows", id="an-empty-list-of-rows"),
        pytest.param({next(iter(planning_store.initiatives())): "rows"}, "holds no rows", id="rows-that-are-no-list"),
        pytest.param(
            {next(iter(planning_store.initiatives())): [{"fingerprint": "abc"}]}, "row {", id="a-row-missing-keys"
        ),
        pytest.param(
            {next(iter(planning_store.initiatives())): [{**_a_row(), "extra": "x"}]},
            "row {",
            id="a-row-with-a-fifth-key",
        ),
        pytest.param(
            {next(iter(planning_store.initiatives())): [_a_row(owner="nobody")]},
            "owner 'nobody'",
            id="an-unknown-owner",
        ),
    ],
)
def test_load_known_refuses_a_file_of_the_wrong_shape(tmp_path: Path, data: object, complaint: str) -> None:
    with pytest.raises(AssertionError, match=re.escape(complaint)):
        load_known(_known_file(tmp_path, data))
