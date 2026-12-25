"""The hunk-survival source -- a resolved row's fix survives the branch, and a test-only row touches only tests
(``DOCTOR-CAP-102``, doctor Story 77.2).

The deferral burn-down of PR #2460 reverted the fixes of resolved rows in later "clear the red lanes" commits while
the rows stayed ``resolved``, and shipped a production change under a row whose ``location:`` names a test file only.
Nothing tied a later commit to the row whose hunk it reverted; a subject regex found two of the five lane commits.
This source is the mechanical tie.

**The range.** ``ledger-regression``'s (``DOCTOR-CAP-78``): ``base`` defaults to
``refs/remotes/origin/main`` and ``head`` to ``HEAD``; the range is ``merge-base(base, head)..head``, so commits
``base`` gained after the fork are never this branch's, and when ``base`` and ``head`` are the same commit (a push to
``main``) the range is ``head^..head``. Merge commits are not walked: a resolution line is judged by the commit that
wrote it on the branch.

**Which rows.** Each initiative's tracked ``deferred-work-ledger.md`` at ``head``, its path from the store adapter
(``sources/store.py``; doctor Story 83.7). A row is judged when a commit in the range adds a ``resolution:`` line to
it and its ``status:`` at ``head`` is ``resolved``, ``closed`` or ``done``. A row whose lines were all written before
the range is never judged; a row reopened (any other status at ``head``) is not judged. A commit that moved a ledger
(a git rename, as the conversion to the ticket tree moved each of them; or, when it rewrote more than half of the file
as it moved it and git reads no rename, the one ledger the initiative's project folder held in ``_bmad-output/projects/``
at the parent) is read against the rows at the ledger's old path, so a line the move carried unchanged is not written
again: it was judged once, when it was written.

**Which commit.** A row's fix commits: each commit in the range that wrote a ``fixed`` resolution line for it
(``fixed:``, ``fixed (test only):``) and changed a file the row owns there, and each commit in the range that one of
its new lines names by SHA and that changed such a file. The latest of them, in the range's order, is the one
judged: a later resolution line naming a later commit, or written with a later fix, re-cites the row. An ``already
fixed``, ``obsolete`` or ``duplicate of`` line claims no hunk of its own, so a row closed that way, like a row
whose lines were written by planning-only commits, is a planning-only closure and is never failed for having no
hunk. The planning files are any ``deferred-work-ledger.md``, everything under the planning store (each initiative's
folder; doctor Story 83.7), everything tracked under ``_bmad-output/projects/`` (a station's project folder before the
move, whose tracked part was its planning; its Tier-3 folder is never tracked) and ``docs/dreams/``, and the
spec-surface stamp file ``scripts/.spec-surface-baseline.json``.

**Which files a row owns.** The burn-down's commits each fix many rows, so a commit is split among the rows it wrote
a ``fixed`` line for: a row owns the files its ``location:`` lines name; a row that names none of them owns the
files no other of those rows names, narrowed to its own station's packages (``src/shared/packages/pyforge-<s>/``
and ``django-<s>/``) when it has any there, else to the files outside every station package.

**Undone, per file.** Each file the row owns is judged alone, so an edit of another file never hides or fakes a
revert. A file the fix added is undone when it is absent at ``head``; one it deleted, when it is back; a binary file,
when it is its old blob again; a changed file, when it is gone or one of the fix's hunks (``git diff-tree -p -U3``)
is undone. A hunk stands while the lines it left (its context and its ``+`` lines) read contiguous in ``head``'s
blob. When they do not, it is undone only if what it added is gone and what it replaced is back: none of its telling
``+`` lines is in the file, and every telling ``-`` line is (each anywhere, compared stripped; a hunk that only added
lines needs only the first, and one that replaced nothing but untelling lines needs
every one of those that is not blank back, doctor bug 77.3). A telling line says something: longer than four characters once stripped, and not an
``import`` line or a bare name in a list. This is how a revert reads -- the old lines return and the new ones leave,
even when the revert adds a comment beside them -- and how a refinement does not: a fix a later commit edited in
place keeps some of its lines, or its old lines do not come back, and a look-alike of an old line in another
function leaves the fix's own new line in place. That membership rule is the floor; a hunk it reads as undone stays
undone. It cannot see one site of a line the file repeats come back, so a hunk is also undone when its lines,
counted stripped against the fix commit's own post-image (``git show <commit>:<path>``), moved as a revert moves
them (doctor Story 78.2): each telling ``+`` line occurs at ``head`` fewer times by at least its copies in the hunk,
each telling ``-`` line at least its copies more, and the hunk either removed a telling line or its own pre-image
(its context and ``-`` lines, in order) reads contiguous at ``head`` again -- the guard that keeps a refactor folding
two added copies into one helper from reading as a revert. A strict ``git apply --check -R`` reads every refinement
as a revert: measured on the burn-down's audited range ``29ed526669..3bc0160e1d``, with the same split, it failed
157 rows, and this rule 19, each explained in doctor Stories 77.2's and 78.2's Spec Change Logs. The check is computed here from ``git diff-tree`` and ``git show``
output, never by ``git apply``: ``cli_bridge.run_git`` takes no standard input, and a scratch tree that sits inside
any repository makes ``git apply`` ignore the patch's paths and pass.

**Scope.** A row is test-only when every path its ``location:`` lines name sits under a ``tests/`` directory or is a
``test_*.py`` file. Its judged commit may change test paths and planning files only: a test-only row resolved in a
commit that also changes production code fails, batch or not, since nothing tells its change from the others'.

**Citations (doctor Story 78.1, CAP-29 and CAP-102 amended 2026-11-30).** Each ``resolution:`` line the range writes
that still stands on a row resolved at ``head`` (operator ruling D69: a line the branch corrected is judged as
corrected, written by the first commit in the range that wrote that exact text; the survival pass above keeps reading
every line the range wrote) is judged once, at ``head``, when its own date or the committer date (``%cs``) of the
commit that wrote it is on or after ``chain.RESOLUTION_EVIDENCE_CUTOFF``; every other line is counted as
grandfathered, so a later move of a cited file never reds a line already on ``main``. ``chain.resolution_line_citations``
reads its citations (77.1's patterns; a URL, a host-prefixed token, an all-digit run id and a dotted module name are
not judged). A path resolves when ``head``'s tree holds it, or a path that ends in its file name and holds its
directories in order; ``:n`` (``:n-m``) needs a file of at least ``n`` (``m``) lines, ``::symbol`` one that names the
symbol as a word. A test node ``path::...::test_x`` needs its path and a file there that defines ``test_x`` (a
parametrize id dropped, a trailing ``*`` a prefix); a bare ``test_x``, a tracked ``*.py`` file at ``head`` that defines
it (``git grep``). A SHA must name a commit that is an ancestor of ``head`` (``git merge-base --is-ancestor``). A
``fixed:`` line (not ``already fixed:``) written by a commit that changes only planning files must name the SHA of a
commit that changed a file outside them.

**Verdicts.** One ``hunk-survival`` FAIL per judged row with a file whose fix is gone, naming the row, the commit and
the files; one ``hunk-survival-scope`` FAIL per test-only row whose commit changed another path; one ``hunk-survival``
OK, with the counts, when no fix is gone. One ``hunk-survival-citation`` FAIL per judged line with a citation that does
not resolve, naming the row, the commit that wrote the line and each citation with its reason; one
``hunk-survival-unbacked-fix`` FAIL per planning-only ``fixed:`` line that names no commit that changed code; and,
when no line fails, one ``hunk-survival-citation`` OK whose evidence holds ``judged``, ``judged_rows`` and
``grandfathered``, reported beside any survival FAIL. An unresolvable ``base`` or ``head``, no merge base, a ledger blob
that cannot be read, or a commit whose committer date cannot be read is one cannot-evaluate WARN (``hunk-survival-unevaluable``, ``spec-pyforge-doctor:AD-15``); anything
else raised is folded into one WARN by the outer ``degrade_on_exception`` net. With ``--fail-unevaluable`` (doctor
Story 78.2, ``DW-doctor-cursor-pilot-2026-11-30-3``), which the blocking Detectors step passes and the advisory sweep
and ``hunk-survival-check`` do not, either WARN is one FAIL ``hunk-survival-unevaluable`` with ``unevaluable: true``,
so a checkout that lost its base reds the step instead of passing it.

**Plain git, read-only, independent.** Every git read goes through ``cli_bridge.run_git``
(``spec-pyforge-doctor:AD-5``); no station package is imported (``spec-pyforge-doctor:AD-1``,
``spec-pyforge-doctor:AD-11``), and no station environment is needed, so the source runs in CI. Nothing is written:
not the working tree, not the index, not a temporary file.
"""

from __future__ import annotations

import re
from collections.abc import Iterable
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath

from pyforge.core.errors import PyforgeError

from ..cli_bridge import CliBridgeError, run_git
from ..models import UNEVALUABLE_EVIDENCE_KEY, DoctorStatus, Finding, Source
from ..refs import ORIGIN_MAIN, display_ref
from . import degrade_on_exception, store
from .chain import (
    _ENTRY_RE,
    _RESOLUTION_DATE_RE,
    _RESOLUTION_SHA_RE,
    _RESOLUTION_VERDICT_RE,
    RESOLUTION_EVIDENCE_CUTOFF,
    _resolution_values,
    resolution_line_citations,
)

__all__ = ("gather",)

_CHECK = "hunk-survival"
_CHECK_SCOPE = f"{_CHECK}-scope"
#: ``spec-pyforge-doctor:AD-15``'s ``<source>-unevaluable`` check for a cannot-evaluate WARN.
_CHECK_UNEVALUABLE = f"{_CHECK}-unevaluable"

#: Before the move to the ticket tree a station's planning lived in its project folder here (doctor Story 83.7).
_PROJECTS_PREFIX = "_bmad-output/projects"
#: The statuses that read as resolved: ``resolved``, ``closed`` and ``done``.
_RESOLVED = frozenset({"resolved", "closed", "done"})
_STATUS_RE = re.compile(r"^[ \t]*(?:-[ \t]+)?status:[ \t]*\**([A-Za-z][A-Za-z-]*)", re.M)
_LOCATION_RE = re.compile(r"^[ \t]*(?:-[ \t]+)?location:[ \t]*(.*)$", re.M)
#: A token of a ``location:`` value that names a file: it carries a ``/`` or an extension. A trailing ``:<n>``,
#: ``:<n>-<m>`` or ``::<symbol>`` is cut off; brackets and punctuation around it are stripped.
_LOCATION_TOKEN_RE = re.compile(r"[\w.@+-]*(?:/[\w.@+-]+)+|[\w@+-]+\.[A-Za-z][\w]*")
_HUNK_HEADER_RE = re.compile(r"^@@ -\d+(?:,\d+)? \+\d+(?:,\d+)? @@")
#: A removed line this short once stripped (a bracket, ``pass``, a blank) tells nothing when it is found again.
_TRIVIAL = 4
_SHORT = 10


class _Unevaluable(PyforgeError, Exception):
    """An input cannot be read -- one cannot-evaluate WARN, never an OK."""

    def __init__(self, message: str, **evidence: object) -> None:
        super().__init__(message)
        self.evidence = evidence


def _git(target: Path, *args: str) -> str | None:
    """``git`` stdout, or ``None`` on any failure (``sources/writer_lock.py``'s own wrapper)."""
    try:
        return run_git(target, list(args))
    except CliBridgeError, UnicodeDecodeError:
        return None


#: Chain bookkeeping a planning act writes beside the planning files: the spec-surface stamp file, rewritten by
#: every scoped stamp (AGENTS.md pre-PR checklist item 5), so a later stamp is never a revert of an earlier one.
_PLANNING_FILES = frozenset({"scripts/.spec-surface-baseline.json"})


def _ledgers() -> dict[str, str]:
    """Each initiative's tracked deferred-work ledger, relative to a checkout root, and the project its rows are
    judged under (``pyforge-<station>``, or ``guild``): from the store adapter (doctor Story 83.7)."""
    return {store.deferred_work_ledger_rel(name): store.project_slug(name) for name in store.initiative_names()}


def _is_planning(path: str) -> bool:
    """Any ``deferred-work-ledger.md``, anything under the planning store or ``_bmad-output/projects/`` (a station's
    planning before the move; doctor Story 83.7) or ``docs/dreams/`` (Tier 0), and the stamp file."""
    parts = PurePosixPath(path).parts
    if path in _PLANNING_FILES or (parts and parts[-1] == "deferred-work-ledger.md"):
        return True
    if parts[:2] == ("docs", "dreams"):
        return True
    return any(path.startswith(f"{root}/") for root in (store.store_rel(), _PROJECTS_PREFIX))


def _is_test_path(path: str) -> bool:
    """Under a ``tests/`` directory, or a ``test_*.py`` file."""
    pure = PurePosixPath(path)
    return "tests" in pure.parts[:-1] or (pure.name.startswith("test_") and pure.name.endswith(".py"))


def _names(locations: list[str], path: str) -> bool:
    """Does one of a row's ``location:`` paths name ``path`` -- the path itself, a tail of it
    (``core/journal.py``), or a directory above it?"""
    for location in locations:
        stem = location.rstrip("/")
        if path == stem or path.endswith(f"/{stem}") or path.startswith(f"{stem}/") or f"/{stem}/" in f"/{path}":
            return True
    return False


def _location_paths(values: Iterable[str]) -> list[str]:
    """The file paths a row's ``location:`` values name, in order, without their line or symbol suffix."""
    paths: list[str] = []
    for value in values:
        for match in _LOCATION_TOKEN_RE.finditer(value):
            token = match.group(0).strip(".")
            if token and token not in paths:
                paths.append(token)
    return paths


@dataclass
class _Row:
    status: str
    locations: list[str] = field(default_factory=list)
    resolutions: list[str] = field(default_factory=list)


def _rows(text: str) -> dict[str, _Row]:
    """Each ``DW-`` entry of a ledger: its first ``status:`` word (lower case), its ``location:`` values and its
    ``resolution:`` values (each with its wrapped lines joined, as ``chain.py`` reads them)."""
    marks = [(m.start(), m.group(1)) for m in _ENTRY_RE.finditer(text)]
    rows: dict[str, _Row] = {}
    for i, (pos, ident) in enumerate(marks):
        span = text[pos : marks[i + 1][0] if i + 1 < len(marks) else len(text)]
        status = _STATUS_RE.search(span)
        rows[ident] = _Row(
            status=status.group(1).lower() if status else "",
            locations=[m.group(1) for m in _LOCATION_RE.finditer(span)],
            resolutions=[value for _, value in _resolution_values(span, 1)],
        )
    return rows


def _is_fix_line(value: str) -> bool:
    """Does a resolution value claim a fix of its own -- its verdict, after the date, is ``fixed``? An ``already
    fixed``, ``obsolete`` or ``duplicate of`` line, or any other verdict, closes the row with no hunk of its own."""
    dated = _RESOLUTION_DATE_RE.match(value)
    verdict = _RESOLUTION_VERDICT_RE.match(value[dated.end() :] if dated else value)
    return verdict is not None and verdict.group("verdict").lower() == "fixed"


@dataclass
class _Hunk:
    """One hunk of a one-file unified diff."""

    #: The lines the hunk found: its context and its ``-`` lines, in file order.
    found: list[str] = field(default_factory=list)
    #: The lines the hunk left: its context and its ``+`` lines, in file order.
    left: list[str] = field(default_factory=list)
    #: Its ``-`` lines and its ``+`` lines.
    removed: list[str] = field(default_factory=list)
    added: list[str] = field(default_factory=list)


def _hunks(patch: str) -> list[_Hunk]:
    """Every hunk of a one-file unified diff."""
    hunks: list[_Hunk] = []
    current: _Hunk | None = None
    for line in patch.split("\n"):
        mark = line[:1]
        if _HUNK_HEADER_RE.match(line):
            current = _Hunk()
            hunks.append(current)
        elif current is None or mark == "\\":
            continue
        elif mark == " ":
            current.found.append(line[1:])
            current.left.append(line[1:])
        elif mark == "-":
            current.found.append(line[1:])
            current.removed.append(line[1:])
        elif mark == "+":
            current.left.append(line[1:])
            current.added.append(line[1:])
        else:
            current = None  # past the last hunk (an empty trailing line or the next header)
    return hunks


#: A line that carries no behaviour of its own: an ``import`` or ``from ... import`` line, or a bare name in an
#: import or argument list (``name,``, ``name as alias,``). A later commit that drops or moves one undoes no fix.
_INERT_RE = re.compile(r"^(?:import\s|from\s+\S+\s+import\s|[A-Za-z_][\w.]*(?:\s+as\s+\w+)?,?\)?$)")


def _telling(lines: list[str]) -> set[str]:
    """The lines that say something once stripped: longer than a bracket, ``pass`` or a blank, and not inert."""
    return {stripped for line in lines if len(stripped := line.strip()) > _TRIVIAL and not _INERT_RE.match(stripped)}


def _undone(lines: list[str], present: set[str], hunk: _Hunk, post: list[str]) -> bool:
    """Is ``hunk`` undone in a file whose ``lines`` (and stripped ``present`` set) are given at head, when the fix
    commit left the file as ``post``?

    The lines it left must be gone first: when they still read contiguous, the fix stands. Then the change is
    undone when what it added is gone and what it replaced is back: every telling line it removed is in the
    file again (anywhere: a revert may come back beside a new comment) and none of the telling lines it added
    is. A hunk that replaced untelling lines alone is undone when every one of those that is not blank is back. A
    hunk that only added lines is undone when none of them is left. A fix a later commit refined in place is not
    undone: some of its lines stay, or its old lines do not come back; a look-alike of an old line in another
    function does not undo it either, since the fix's own added line is still there. A hunk with no telling line at
    all (brackets, blanks, imports, bare names in a list) is never read as undone.

    That rule is the floor (doctor Story 77.2). It tests membership, so it cannot see one site of a line the file
    repeats come back (doctor Story 78.2, ``DW-doctor-cursor-pilot-2026-11-30-2``). So the hunk is also undone when
    its lines, counted stripped against ``post``, moved as a revert moves them: each telling line it added occurs at
    head fewer times by at least its copies in the hunk, each telling line it removed occurs at least its copies
    more, and either it removed a telling line or its own pre-image (``found``) reads contiguous at head again. A
    hunk that only added lines needs that guard: a refactor that folds two added copies into one helper drops a
    copy, but leaves the call sites rewritten, so their pre-image does not come back."""
    if _contains(lines, hunk.left):
        return False
    removed, added = _telling(hunk.removed), _telling(hunk.added)
    if not removed and not added:
        return False  # only brackets, blanks or inert lines: nothing that a revert would show
    added_gone = not (added & present)
    # Lines that say nothing are still what the hunk replaced (doctor bug 77.3): with none of them telling, each that is
    # not blank must be back, or the later commit took old line and new line out together.
    replaced = removed or {stripped for line in hunk.removed if (stripped := line.strip())}
    if added_gone and replaced <= present:
        return True
    at_head = [line.strip() for line in lines]
    at_fix = [line.strip() for line in post]
    copies_added = [line.strip() for line in hunk.added]
    copies_removed = [line.strip() for line in hunk.removed]
    return (
        all(at_head.count(line) <= at_fix.count(line) - copies_added.count(line) for line in added)
        and all(at_head.count(line) >= at_fix.count(line) + copies_removed.count(line) for line in removed)
        and (bool(removed) or _contains(lines, hunk.found))
    )


def _contains(lines: list[str], block: list[str]) -> bool:
    """``block`` occurs, contiguous, somewhere in ``lines``."""
    if not block:
        return True
    width = len(block)
    first = block[0]
    return any(lines[i] == first and lines[i : i + width] == block for i in range(len(lines) - width + 1))


@dataclass
class _Range:
    base_shown: str
    head: str
    head_sha: str
    merge_base: str
    commits: list[str]

    @property
    def order(self) -> dict[str, int]:
        return {sha: i for i, sha in enumerate(self.commits)}


@dataclass
class _FilePatch:
    """One file of a commit's diff against its parent."""

    status: str
    binary: bool = False
    pre_blob: str = ""
    hunks: list[_Hunk] = field(default_factory=list)


_INDEX_RE = re.compile(r"^index ([0-9a-f]+)\.\.([0-9a-f]+)", re.M)


class _Repo:
    """Cached plain-git reads of ``target``: one ``ls-tree`` of ``head``, one ``diff-tree`` per commit."""

    def __init__(self, target: Path) -> None:
        self.target = target
        self._blobs: dict[tuple[str, str], str | None] = {}
        self._touched: dict[str, list[tuple[str, str]]] = {}
        self._patches: dict[str, dict[str, _FilePatch]] = {}
        self._resolved: dict[str, str | None] = {}
        self._trees: dict[str, dict[str, str]] = {}
        self._reverted: dict[tuple[str, str], bool] = {}
        self._renames: dict[str, dict[str, str]] = {}

    def git(self, *args: str) -> str | None:
        return _git(self.target, *args)

    def show(self, rev: str, path: str) -> str | None:
        """``rev:path`` as text; ``None`` when the path is absent at ``rev``. RAISES ``_Unevaluable`` when it is
        present but cannot be read."""
        key = (rev, path)
        if key not in self._blobs:
            text = self.git("show", f"{rev}:{path}")
            if text is None and self.git("cat-file", "-e", f"{rev}:{path}") is not None:
                raise _Unevaluable(f"{path} at {rev[:_SHORT]} cannot be read", rev=rev, path=path)
            self._blobs[key] = text
        return self._blobs[key]

    def tree(self, rev: str) -> dict[str, str]:
        """``{path: blob}`` of every file at ``rev``."""
        if rev not in self._trees:
            out = self.git("-c", "core.quotePath=false", "ls-tree", "-r", "-z", "--full-tree", rev)
            if out is None:
                raise _Unevaluable(f"could not list the tree of {rev[:_SHORT]}", rev=rev)
            tree: dict[str, str] = {}
            for entry in out.split("\0"):
                meta, _, path = entry.partition("\t")
                fields = meta.split()
                if path and len(fields) == 3:
                    tree[path] = fields[2]
            self._trees[rev] = tree
        return self._trees[rev]

    def renamed_from(self, commit: str, path: str) -> str | None:
        """The path ``commit`` moved ``path`` from (a git rename against its parent), or ``None`` (doctor Story
        83.7). Read once per commit, renames found as ``git diff-tree -M`` finds them."""
        if commit not in self._renames:
            out = self.git(
                "-c", "core.quotePath=false", "diff-tree", "--no-commit-id", "-r", "--name-status", "-M", "-z", commit,
            )  # fmt: skip
            if out is None:
                raise _Unevaluable(f"could not list the renames of {commit[:_SHORT]}", commit=commit)
            parts = [part for part in out.split("\0") if part]
            renames: dict[str, str] = {}
            index = 0
            while index < len(parts):
                status = parts[index]
                if status[:1] in ("R", "C") and index + 2 < len(parts):
                    if status[:1] == "R":
                        renames[parts[index + 2]] = parts[index + 1]
                    index += 3
                else:
                    index += 2
            self._renames[commit] = renames
        return self._renames[commit].get(path)

    def before(self, commit: str, path: str) -> str:
        """``path`` as it stood before ``commit``: at ``commit^``, or, when ``commit`` moved it there, at the path it
        moved it from (doctor Story 83.7); empty when it was not there. A ledger git does not read as renamed (the
        commit rewrote more than half of it as it moved it) is read at its v6 home at ``commit^``."""
        text = self.show(f"{commit}^", path)
        if text is None:
            old = self.renamed_from(commit, path) or self.v6_ledger(commit, path)
            text = self.show(f"{commit}^", old) if old is not None else None
        return text or ""

    def v6_ledger(self, commit: str, path: str) -> str | None:
        """Where the initiative ledger ``path`` was at ``commit^`` before the conversion moved it: the one
        ``deferred-work-ledger.md`` under its project's folder in ``_bmad-output/projects/`` (doctor Story 83.7's
        review); ``None`` for a path that is no initiative's ledger, or when that folder held none or several."""
        project = _ledgers().get(path)
        if project is None:
            return None
        listing = self.git("ls-tree", "-r", "--name-only", f"{commit}^", "--", f"{_PROJECTS_PREFIX}/{project}")
        homes = [p for p in (listing or "").split("\n") if PurePosixPath(p).name == PurePosixPath(path).name]
        return homes[0] if len(homes) == 1 else None

    def touched(self, commit: str) -> list[tuple[str, str]]:
        """``[(status letter, path)]`` the commit changed against its parent, renames split."""
        if commit not in self._touched:
            out = self.git(
                "-c", "core.quotePath=false", "diff-tree", "--no-commit-id", "-r", "--name-status", "--no-renames", "-z",
                commit,
            )  # fmt: skip
            if out is None:
                raise _Unevaluable(f"could not list the files of {commit[:_SHORT]}", commit=commit)
            parts = [p for p in out.split("\0") if p]
            self._touched[commit] = [(parts[i][:1], parts[i + 1]) for i in range(0, len(parts) - 1, 2)]
        return self._touched[commit]

    def fix_paths(self, commit: str) -> list[str]:
        """The paths ``commit`` changed outside the planning files."""
        return [path for _, path in self.touched(commit) if not _is_planning(path)]

    def patches(self, commit: str) -> dict[str, _FilePatch]:
        """``{path: _FilePatch}`` for every file ``commit`` changed, from one ``diff-tree -p``. The patch of each
        file is matched to its path by order: ``diff-tree`` lists files in the same order with and without ``-p``."""
        if commit not in self._patches:
            out = self.git(
                "-c", "core.quotePath=false", "diff-tree", "--no-commit-id", "-r", "-p", "-U3", "--no-renames",
                "--full-index", commit,
            )  # fmt: skip
            files = self.touched(commit)
            chunks = re.split(r"^diff --git ", out, flags=re.M)[1:] if out else []
            if out is None or len(chunks) != len(files):
                raise _Unevaluable(f"could not read the diff of {commit[:_SHORT]}", commit=commit)
            patches: dict[str, _FilePatch] = {}
            for (status, path), chunk in zip(files, chunks, strict=True):
                head, _, _ = chunk.partition("\n@@")
                index = _INDEX_RE.search(head)
                patches[path] = _FilePatch(
                    status=status,
                    binary="\nBinary files " in head or "\nGIT binary patch" in head,
                    pre_blob=index.group(1) if index else "",
                    hunks=_hunks(chunk),
                )
            self._patches[commit] = patches
        return self._patches[commit]

    def commit_of(self, sha: str) -> str | None:
        """The full SHA of the commit ``sha`` names, or ``None``."""
        if sha not in self._resolved:
            out = self.git("rev-parse", "--verify", "--quiet", f"{sha}^{{commit}}")
            self._resolved[sha] = out.strip() if out else None
        return self._resolved[sha]

    def reverted(self, commit: str, path: str, head: str) -> bool:
        """Is ``commit``'s change to ``path`` undone at ``head``? A file it added is absent again, a file it
        deleted is back, a binary file is its old blob again, a file it changed is gone, or one of its hunks is
        undone (``_undone``)."""
        key = (commit, path)
        if key not in self._reverted:
            patch = self.patches(commit)[path]
            at_head = self.tree(head).get(path)
            if patch.status == "A":
                undone = at_head is None
            elif patch.status == "D":
                undone = at_head is not None
            elif at_head is None:
                undone = True
            elif patch.binary:
                undone = at_head.startswith(patch.pre_blob) if patch.pre_blob else False
            else:
                text = self.show(head, path)
                if text is None:
                    raise _Unevaluable(f"could not read {path} at {head[:_SHORT]}", path=path)
                lines = text.split("\n")
                present = {line.strip() for line in lines}
                post = (self.show(commit, path) or "").split("\n")
                undone = any(_undone(lines, present, hunk, post) for hunk in patch.hunks)
            self._reverted[key] = undone
        return self._reverted[key]


def _range(repo: _Repo, base: str, head: str) -> _Range:
    """``merge-base(base, head)..head``, or ``head^..head`` when they are the same commit (``ledger.py``'s rule)."""
    shown = display_ref(base)
    evidence = {"base": shown, "head": head}
    if repo.git("rev-parse", "--git-dir") is None:
        raise _Unevaluable(f"git is unavailable or {repo.target} is not a repository", **evidence)
    base_sha = (repo.git("rev-parse", "--verify", "--quiet", f"{base}^{{commit}}") or "").strip()
    if not base_sha:
        raise _Unevaluable(f"base revision {shown!r} is not resolvable", **evidence)
    head_sha = (repo.git("rev-parse", "--verify", "--quiet", f"{head}^{{commit}}") or "").strip()
    if not head_sha:
        raise _Unevaluable(f"head revision {head!r} is not resolvable", **evidence)
    if base_sha == head_sha:
        merge_base = (repo.git("rev-parse", "--verify", "--quiet", f"{head_sha}^") or "").strip()
        if not merge_base:
            raise _Unevaluable(f"{head!r} is {shown!r} and has no parent to compare against", **evidence)
    else:
        merge_base = (repo.git("merge-base", base_sha, head_sha) or "").strip()
        if not merge_base:
            raise _Unevaluable(f"no merge base of {shown!r} and {head!r}", **evidence)
    out = repo.git("rev-list", "--reverse", "--topo-order", "--no-merges", f"{merge_base}..{head_sha}")
    if out is None:
        raise _Unevaluable(f"could not list {merge_base[:_SHORT]}..{head_sha[:_SHORT]}", **evidence)
    return _Range(shown, head, head_sha, merge_base, out.split())


@dataclass
class _Judged:
    project: str
    ledger: str
    ident: str
    locations: list[str]
    commit: str | None = None
    #: The files of ``commit`` this row owns (see ``_owned``).
    files: list[str] = field(default_factory=list)
    #: The row's resolution lines that stand at head, each under the first commit in the range that wrote that exact
    #: text (Story 78.1; ruling D69).
    written: list[tuple[str, list[str]]] = field(default_factory=list)


#: A station package's directory: ``src/shared/packages/pyforge-<station>/`` or ``django-<station>/``.
_STATION_PACKAGE_RE = re.compile(r"^src/shared/packages/(?:pyforge|django)-([a-z][a-z0-9-]*)/")


def _station_of(path: str) -> str | None:
    match = _STATION_PACKAGE_RE.match(path)
    return match.group(1) if match else None


def _owned(repo: _Repo, commit: str, project: str, locations: list[str], others: list[list[str]]) -> list[str]:
    """Of the files ``commit`` changed outside the planning files, the ones a row owns.

    A row owns the files its ``location:`` names. A row that names none of them owns the files no other row
    ``commit`` wrote a ``fixed`` line for names (``others``: those rows' location paths), narrowed to its own
    station's packages (``project`` ``pyforge-<station>``) when any of those is one, else to the files outside
    every station package. A batch commit that fixes several rows, across stations, is split among them this
    way."""
    files = repo.fix_paths(commit)
    named = [f for f in files if _names(locations, f)]
    if named:
        return named
    unnamed = [f for f in files if not any(_names(other, f) for other in others)]
    station = project.removeprefix("pyforge-")
    own_station = [f for f in unnamed if _station_of(f) == station]
    return own_station or [f for f in unnamed if _station_of(f) is None]


def _judged_rows(repo: _Repo, rng: _Range) -> tuple[list[_Judged], int]:
    """``(rows to judge, reopened count)``: every row resolved at ``head`` that a commit in the range wrote a
    resolution line for, with its judged fix commit and the files it owns there (``commit`` ``None``: a
    planning-only closure)."""
    ledgers = _ledgers()
    listing = repo.git("ls-tree", "-r", "--name-only", rng.head_sha, "--", *sorted(ledgers))
    if listing is None:
        raise _Unevaluable(f"could not list the ledgers at {rng.head_sha[:_SHORT]}", head=rng.head)
    in_range = rng.order
    # Pass 1: every resolution line the range wrote, and, per commit, the rows it wrote a `fixed` line for.
    writes: dict[tuple[str, str], list[tuple[str, list[str]]]] = {}
    fixers: dict[str, dict[tuple[str, str], list[str]]] = {}
    heads: dict[str, dict[str, _Row]] = {}
    for ledger in sorted(path for path in listing.split("\n") if path in ledgers):
        touching = repo.git(
            "rev-list", "--reverse", "--topo-order", "--no-merges", "--full-history",
            f"{rng.merge_base}..{rng.head_sha}", "--", ledger,
        )  # fmt: skip
        if touching is None:
            raise _Unevaluable(f"could not walk the history of {ledger}", ledger=ledger)
        for commit in touching.split():
            after = _rows(repo.show(commit, ledger) or "")
            before = _rows(repo.before(commit, ledger))
            for ident, row in after.items():
                old = set(before[ident].resolutions) if ident in before else set()
                new = [value for value in row.resolutions if value not in old]
                if not new:
                    continue
                writes.setdefault((ledger, ident), []).append((commit, new))
                if any(_is_fix_line(value) for value in new):
                    fixers.setdefault(commit, {})[(ledger, ident)] = _location_paths(row.locations)
        if any(key[0] == ledger for key in writes):
            heads[ledger] = _rows(repo.show(rng.head_sha, ledger) or "")

    # Pass 2: each row resolved at `head` is judged by its latest fix commit.
    judged: list[_Judged] = []
    reopened = 0
    for (ledger, ident), written in sorted(writes.items()):
        at_head = heads[ledger].get(ident)
        if at_head is None:
            continue
        if at_head.status not in _RESOLVED:
            reopened += 1
            continue
        locations = _location_paths(at_head.locations)
        project = ledgers[ledger]
        candidates: dict[str, list[str]] = {}
        for commit, values in written:
            named = {repo.commit_of(sha) for value in values for sha in _RESOLUTION_SHA_RE.findall(value)}
            if any(_is_fix_line(value) for value in values):
                named.add(commit)
            for fix in named:
                if fix is None or fix not in in_range or fix in candidates:
                    continue
                others = [paths for key, paths in fixers.get(fix, {}).items() if key != (ledger, ident)]
                owned = _owned(repo, fix, project, locations, others)
                if owned:
                    candidates[fix] = owned
        # Ruling D69: the citation pass judges the lines that stand on the row at head, each written by the first
        # commit in the range that wrote that exact text, so a line this branch corrected is judged as corrected.
        seen: set[str] = set()
        standing: list[tuple[str, list[str]]] = []
        for commit, values in written:
            kept: list[str] = []
            for value in values:
                if value in at_head.resolutions and value not in seen:
                    seen.add(value)  # once per text, inside one commit too (the re-review's L1)
                    kept.append(value)
            if kept:
                standing.append((commit, kept))
        entry = _Judged(project, ledger, ident, locations, written=standing)
        if candidates:
            entry.commit = max(candidates, key=in_range.__getitem__)
            entry.files = candidates[entry.commit]
        judged.append(entry)
    return judged, reopened


# --- Story 78.1: a resolution line the range writes cites only what exists (CAP-29 and CAP-102, amended 2026-11-30) ---

#: One FAIL per line the range writes whose citation does not resolve in head's tree.
_CHECK_CITATION = f"{_CHECK}-citation"
#: One FAIL per `fixed:` line a planning-only commit writes that names no commit that changed code.
_CHECK_UNBACKED = f"{_CHECK}-unbacked-fix"
#: A path citation: the path, then `::<symbol>`, `:<n>` or `:<n>-<m>`.
_CITED_RE = re.compile(r"^(?P<path>.+?)(?:::(?P<symbol>[A-Za-z_]\w*)|:(?P<first>\d+)(?:-(?P<last>\d+))?)$")
#: A test node's name after its first `::`, past any `Class::` chain; a trailing `*` is a prefix match.
_NODE_NAME_RE = re.compile(r"(?:[A-Za-z_]\w*::)*(?P<name>test_\w+)(?P<star>\*)?")
_BARE_NODE_RE = re.compile(r"(?P<name>test_\w+)(?P<star>\*)?")


def _tracked_extensions(repo: _Repo, head: str) -> frozenset[str]:
    """Every file suffix ``head``'s tree carries (``.py``, ``.md``, ...)."""
    return frozenset(suffix for path in repo.tree(head) if (suffix := PurePosixPath(path).suffix))


def _cited_files(repo: _Repo, head: str, cited: str) -> list[str]:
    """The tracked files at ``head`` a cited path names: the path itself, or one that ends in its file name and
    holds its directories in order (``pyforge-core/landing_evidence.py`` names
    ``src/shared/packages/pyforge-core/src/pyforge/core/landing_evidence.py``)."""
    parts = [part for part in cited.split("/") if part not in ("", ".", "..")]
    if not parts:
        return []
    name, directories = parts[-1], parts[:-1]
    found: list[str] = []
    for path in repo.tree(head):
        segments = path.split("/")
        if segments[-1] != name:
            continue
        walk = iter(segments[:-1])
        if all(directory in walk for directory in directories):
            found.append(path)
    return found


def _line_count(text: str) -> int:
    return len(text.splitlines())


def _unresolved_path(repo: _Repo, head: str, citation: str) -> str | None:
    """Why a path citation (``path:n``, ``path:n-m``, ``path::symbol``) does not resolve at ``head``, or ``None``:
    a file it names has at least ``n`` (``m``) lines, or names the symbol as a word."""
    match = _CITED_RE.match(citation)
    if match is None:
        return "is not a path citation"
    path = match.group("path")
    files = _cited_files(repo, head, path)
    if not files:
        return f"no tracked file {path} at {head[:_SHORT]}"
    texts: list[str] = []
    for file in files:
        try:
            texts.append(repo.show(head, file) or "")
        except _Unevaluable:
            continue  # a file that is not text answers no line or symbol; the other files still may (review M1)
    if not texts:
        return f"{path} cannot be read as text at {head[:_SHORT]}"
    symbol = match.group("symbol")
    if symbol is not None:
        if any(re.search(rf"\b{re.escape(symbol)}\b", text) for text in texts):
            return None
        return f"{path} names no {symbol} at {head[:_SHORT]}"
    need = int(match.group("last") or match.group("first"))
    if any(_line_count(text) >= need for text in texts):
        return None
    return f"{path} has fewer than {need} lines at {head[:_SHORT]}"


def _def_pattern(name: str, prefix: bool) -> str:
    """An extended regex (POSIX classes, so ``git grep -E`` and ``re`` read it alike) for a line that defines
    ``name``, or a name starting with it."""
    end = "" if prefix else "([^[:alnum:]_]|$)"
    return rf"^[[:space:]]*(async[[:space:]]+)?def[[:space:]]+{re.escape(name)}{end}"


def _defines(text: str, name: str, prefix: bool) -> bool:
    end = "" if prefix else r"(?!\w)"
    return re.search(rf"^[ \t]*(?:async[ \t]+)?def[ \t]+{re.escape(name)}{end}", text, re.M) is not None


def _unresolved_node(repo: _Repo, head: str, node: str) -> str | None:
    """Why a test node does not resolve at ``head``, or ``None``. ``path::...::test_x`` resolves when its path (the
    last token before its first ``::``) names a tracked file that defines ``test_x``; a bare ``test_x`` (or
    ``::test_x``) when a tracked ``*.py`` file at ``head`` defines it. A parametrize id is dropped and a trailing
    ``*`` matches as a prefix."""
    text = node.strip().strip("`")
    before, sep, rest = text.partition("::")
    tokens = before.split()
    path = tokens[-1].strip("'\"") if sep and tokens else ""
    match = (_NODE_NAME_RE if sep else _BARE_NODE_RE).match(rest.strip("'\"") if sep else text.strip("'\""))
    if match is None:
        return "names no test function"
    name, prefix = match.group("name"), match.group("star") is not None
    if path:
        files = _cited_files(repo, head, path)
        if not files:
            return f"no tracked file {path} at {head[:_SHORT]}"
        for file in files:
            try:
                text = repo.show(head, file) or ""
            except _Unevaluable:
                continue  # not text, so it defines nothing (review M1)
            if _defines(text, name, prefix):
                return None
        return f"{path} defines no {name} at {head[:_SHORT]}"
    if repo.git("grep", "-q", "-E", _def_pattern(name, prefix), head, "--", "*.py") is not None:
        return None
    return f"no tracked .py file defines {name} at {head[:_SHORT]}"


def _unresolved_sha(repo: _Repo, head: str, sha: str) -> str | None:
    """Why a cited SHA does not resolve, or ``None``: it must name a commit that is an ancestor of ``head`` (the same
    answer on a laptop and on a runner, which a bare ``cat-file -e`` is not for a local-only object)."""
    full = repo.commit_of(sha)
    if full is None:
        return "names no commit"
    if repo.git("merge-base", "--is-ancestor", full, head) is None:
        return f"is not an ancestor of {head[:_SHORT]}"
    return None


def _changes_code(repo: _Repo, sha: str) -> bool:
    """Does the commit ``sha`` names change a file outside the planning files?"""
    full = repo.commit_of(sha)
    if full is None:
        return False
    parents = (repo.git("rev-list", "--parents", "-n", "1", full) or "").split()[1:]
    if len(parents) > 1:  # a merge changed what it brought against its first parent (review M2)
        out = repo.git("-c", "core.quotePath=false", "diff-tree", "-r", "--name-only", "-z", parents[0], full) or ""
        return any(path and not _is_planning(path) for path in out.split("\0"))
    return bool(repo.fix_paths(full))


def _commit_day(repo: _Repo, commit: str) -> str:
    """The committer date of ``commit``, ``YYYY-MM-DD`` (``%cs``); RAISES ``_Unevaluable`` when it cannot be read,
    never a silent grandfather (review L4)."""
    day = (repo.git("show", "-s", "--format=%cs", commit) or "").strip()
    if not day:
        raise _Unevaluable(f"could not read the committer date of {commit[:_SHORT]}", commit=commit)
    return day


def _unevaluable(message: str, **evidence: object) -> Finding:
    return Finding(
        source=Source.HUNK_SURVIVAL,
        check=_CHECK_UNEVALUABLE,
        status=DoctorStatus.WARN,
        message=f"{message} -- hunk survival cannot be evaluated",
        evidence={**evidence, UNEVALUABLE_EVIDENCE_KEY: True},
    )


def _gather(target: Path, base: str, head: str) -> tuple[Finding, ...]:
    repo = _Repo(target)
    try:
        rng = _range(repo, base, head)
        rows, reopened = _judged_rows(repo, rng)
        gone: list[tuple[_Judged, list[str]]] = []
        scope: list[tuple[_Judged, list[str]]] = []
        for row in rows:
            if row.commit is None:
                continue
            lost = [f for f in row.files if repo.reverted(row.commit, f, rng.head_sha)]
            if lost:
                gone.append((row, lost))
            if row.locations and all(_is_test_path(p) for p in row.locations):
                outside = [f for f in repo.fix_paths(row.commit) if not _is_test_path(f)]
                if outside:
                    scope.append((row, outside))
        # Story 78.1: each line the range wrote that stands on a row resolved at head (D69) cites only what exists, and a
        # `fixed:` line a planning-only commit writes names the commit that changed code. A line judged by neither
        # its own date nor its commit's is grandfathered.
        extensions = _tracked_extensions(repo, rng.head_sha)
        directories = frozenset(part for path in repo.tree(rng.head_sha) for part in path.split("/")[:-1])
        unresolved: list[tuple[_Judged, str, str, list[dict[str, str]]]] = []
        unbacked: list[tuple[_Judged, str, str]] = []
        judged_rows: list[str] = []
        judged_lines = grandfathered = 0
        for row in rows:
            for commit, values in row.written:
                day = _commit_day(repo, commit)
                for value in values:
                    dated = _RESOLUTION_DATE_RE.match(value)
                    if max(dated.group(1) if dated else "", day) < RESOLUTION_EVIDENCE_CUTOFF:
                        grandfathered += 1
                        continue
                    judged_lines += 1
                    if row.ident not in judged_rows:
                        judged_rows.append(row.ident)
                    paths, nodes, shas = resolution_line_citations(value, extensions, directories)
                    checked = [(path, _unresolved_path(repo, rng.head_sha, path)) for path in paths]
                    checked += [(node, _unresolved_node(repo, rng.head_sha, node)) for node in nodes]
                    checked += [(sha, _unresolved_sha(repo, rng.head_sha, sha)) for sha in shas]
                    misses = [{"citation": cited, "reason": why} for cited, why in checked if why is not None]
                    if misses:
                        unresolved.append((row, commit, value, misses))
                    if (
                        _is_fix_line(value)
                        and not repo.fix_paths(commit)
                        and not any(_changes_code(repo, s) for s in shas)
                    ):
                        unbacked.append((row, commit, value))
    except _Unevaluable as exc:
        return (_unevaluable(str(exc), **exc.evidence),)

    span = f"{rng.merge_base[:_SHORT]}..{rng.head_sha[:_SHORT]}"
    common = {"base": rng.base_shown, "head": rng.head, "merge_base": rng.merge_base}
    findings: list[Finding] = []
    for row, lost in gone:
        commit = row.commit or ""
        findings.append(
            Finding(
                source=Source.HUNK_SURVIVAL,
                check=_CHECK,
                status=DoctorStatus.FAIL,
                message=(
                    f"{row.project}/{row.ident}: its fix {commit[:_SHORT]} no longer stands at {rng.head_sha[:_SHORT]} "
                    f"in {', '.join(lost)} -- re-cite the row with a resolution line naming the commit that fixes it "
                    f"now, or reopen it"
                ),
                evidence={
                    **common,
                    "project": row.project,
                    "id": row.ident,
                    "ledger": row.ledger,
                    "commit": commit,
                    "files": lost,
                },
            )
        )
    for row, outside in scope:
        commit = row.commit or ""
        findings.append(
            Finding(
                source=Source.HUNK_SURVIVAL,
                check=_CHECK_SCOPE,
                status=DoctorStatus.FAIL,
                message=(
                    f"{row.project}/{row.ident}: a test-only row (location {', '.join(row.locations)}) was resolved "
                    f"by {commit[:_SHORT]}, which also changes {', '.join(outside)} -- a test-only row's commit "
                    f"touches test paths only"
                ),
                evidence={
                    **common,
                    "project": row.project,
                    "id": row.ident,
                    "ledger": row.ledger,
                    "commit": commit,
                    "location_paths": row.locations,
                    "out_of_scope": outside,
                },
            )
        )
    for row, commit, value, misses in unresolved:
        cited = "; ".join(f"{miss['citation']} ({miss['reason']})" for miss in misses)
        findings.append(
            Finding(
                source=Source.HUNK_SURVIVAL,
                check=_CHECK_CITATION,
                status=DoctorStatus.FAIL,
                message=(
                    f"{row.project}/{row.ident}: the resolution line {commit[:_SHORT]} wrote cites what does not exist "
                    f"at {rng.head_sha[:_SHORT]}: {cited} -- correct the line this branch wrote, or reopen the row"
                ),
                evidence={
                    **common,
                    "project": row.project,
                    "id": row.ident,
                    "ledger": row.ledger,
                    "commit": commit,
                    "line": value,
                    "citations": misses,
                },
            )
        )
    for row, commit, value in unbacked:
        findings.append(
            Finding(
                source=Source.HUNK_SURVIVAL,
                check=_CHECK_UNBACKED,
                status=DoctorStatus.FAIL,
                message=(
                    f"{row.project}/{row.ident}: {commit[:_SHORT]} changes only planning files, and the `fixed:` line "
                    f"it wrote names no commit that changed code -- name the fix's commit, or reopen the row"
                ),
                evidence={
                    **common,
                    "project": row.project,
                    "id": row.ident,
                    "ledger": row.ledger,
                    "commit": commit,
                    "line": value,
                },
            )
        )
    if not unresolved and not unbacked:
        findings.append(
            Finding(
                source=Source.HUNK_SURVIVAL,
                check=_CHECK_CITATION,
                status=DoctorStatus.OK,
                message=(
                    f"every citation of the {judged_lines} resolution line(s) judged in {span} exists at "
                    f"{rng.head_sha[:_SHORT]}; {grandfathered} line(s) dated and written before "
                    f"{RESOLUTION_EVIDENCE_CUTOFF} grandfathered"
                ),
                evidence={
                    **common,
                    "judged": judged_lines,
                    "judged_rows": judged_rows,
                    "grandfathered": grandfathered,
                    "cutoff": RESOLUTION_EVIDENCE_CUTOFF,
                },
            )
        )
    if not gone:
        judged = sum(1 for row in rows if row.commit is not None)
        planning_only = len(rows) - judged
        findings.insert(
            0,
            Finding(
                source=Source.HUNK_SURVIVAL,
                check=_CHECK,
                status=DoctorStatus.OK,
                message=(
                    f"every fix of the {judged} row(s) resolved in {span} still stands; {planning_only} "
                    f"planning-only closure(s), {reopened} reopened row(s)"
                ),
                evidence={**common, "judged": judged, "planning_only": planning_only, "reopened": reopened},
            ),
        )
    return tuple(findings)


def gather(
    target: Path, *, base: str = ORIGIN_MAIN, head: str = "HEAD", unevaluable_fails: bool = False
) -> tuple[Finding, ...]:
    """Judge whether each row resolved in ``merge-base(base, head)..head`` still has its fix at ``head``, whether a
    test-only row's fix touched tests only, and whether each resolution line the range wrote that stands at ``head``
    cites only what exists (``DOCTOR-CAP-102``; ruling D69).

    One FAIL per row whose fix is gone and per test-only row whose commit changed another path; one OK with the
    counts when no fix is gone; one FAIL per judged resolution line whose citation does not exist at ``head`` and per
    planning-only ``fixed:`` line that names no code commit, else one citation OK with its counts (Story 78.1); one
    cannot-evaluate WARN when the range or a ledger cannot be read. The outer ``degrade_on_exception`` net folds
    anything else into one WARN.

    With ``unevaluable_fails`` (``--fail-unevaluable``, which the blocking Detectors step passes; doctor Story 78.2,
    ``spec-pyforge-doctor:AD-15``), each of those two WARNs is one FAIL with check ``hunk-survival-unevaluable`` and
    evidence ``unevaluable: true``: the cannot-evaluate WARN keeps its check and evidence, and the outer net's WARN
    keeps its ``exception``. Nothing else changes.
    """
    findings = degrade_on_exception(Source.HUNK_SURVIVAL, _CHECK, lambda: _gather(target, base, head))
    if not unevaluable_fails:
        return findings
    # `_gather` reports a WARN only as `_unevaluable`'s; a WARN with `exception` is `degrade_on_exception`'s.
    return tuple(
        Finding(
            source=finding.source,
            check=_CHECK_UNEVALUABLE,
            status=DoctorStatus.FAIL,
            message=finding.message,
            evidence={**finding.evidence, UNEVALUABLE_EVIDENCE_KEY: True},
        )
        if finding.status is DoctorStatus.WARN
        and (finding.check == _CHECK_UNEVALUABLE or "exception" in finding.evidence)
        else finding
        for finding in findings
    )
