"""``steward preflight prove-row <DW-id>`` -- a fixed row's test fails without its fix (STEWRD-CAP-186,
Story 156.1); ``steward preflight prove-rows`` -- every fixed row a branch resolves (Story 157.2).

The burn-down of PR #2460 closed about 40 rows whose tests pass with the fix reverted, and its 708 shell calls hold no
fail-first run. This verb is the fail-first proof, one row at a time, for the burn-down how-to and the reviewer
(ruling D14). It needs the row's station environment, so it runs in the full preflight's ``preflight-prove-rows``
lane (Story 157.2), never as a CI detector.

**The row.** The ``DW-<id>`` heading in a project's tracked ``deferred-work-ledger.md`` at ``HEAD``; its station is the
project (``pyforge-<station>``). Its latest ``fixed`` resolution line names the test node in backticks (the form
DOCTOR-CAP-29 requires): ``tests/x.py::test_y``, ``x.py::test_y``, ``::test_y`` or a bare ``test_y``. A
path is read relative to the station's package, else the repository root; a bare name, or a file named only by its
basename, is looked up among the station's test files. A node whose file is tracked under the repository's root
outside ``src/shared/packages/`` (the session hook's ``tests/scripts/`` tests) runs from the worktree's root in
``pyforge-guild``, and the report's ``environment`` names the environment it ran in (Story 157.1, rule 2).

**The fix (Story 157.1, rule 3; ruling D64).** The fix commit is the newest commit in ``HEAD``'s history that added a
``fixed`` value to the row and changed a file outside the tests and the planning files; else a commit the line names
by SHA that did (the rule doctor's ``hunk-survival`` uses to judge a row, DOCTOR-CAP-102, read here with
plain git: steward imports no other station). The row's fix-writing commits are that commit, the earlier commits
``origin/main`` does not hold that pass the same test, and the later ones that add a ``fixed`` value and change only
tests and planning files (a test-only follow-up). The proof runs in a detached scratch worktree of the newest of them,
the last fix commit, never ``HEAD``: the hunks outside tests and planning files of every fix-writing commit are
reverted there, newest first, so a later commit that rewrites the fix's context never stops the revert. The node is
resolved in that tree and must also exist at ``HEAD``.

**The proof.** The node runs with the fix reverted (it must fail), then restored (it must pass; under ``--per-hunk``
every node the line names must pass restored, the 157.2 review's H3). When the fix commit
is not already on ``origin/main``, the node runs in a detached worktree of ``origin/main`` too (it must not pass), but
only when ``origin/main``'s copy of the node's file defines the node's test function (and its class); a node it lacks,
a new test in an existing file included, reads ``absent`` there and counts as not passing (Story 157.1, rule 1). The
node runs in its environment (``pixi run --manifest-path <root>/pixi.toml --as-is -e <environment> python -m pytest
<node> --junitxml=<report>``), the worktree's package sources first on ``PYTHONPATH``; a row's nodes run one pytest
per environment, each from its own directory (rule 2, per node; the 157.2 review's M3). ``--as-is`` installs nothing:
an environment that is not materialized cannot run, and the row cannot be judged.

**A failure of the node (rule 4).** A run's result is read from pytest's JUnit report, never its exit code. A failure,
a setup or teardown error, or a collection error is ``unjudged`` only when its exception line (a failure's first
message line, a setup or teardown error's reason inside pytest's ``failed on ... with "..."`` wrapper, a collection
error's last ``E   `` line) begins with ``NameError``, ``AttributeError``, ``ImportError`` or ``ModuleNotFoundError``,
or carries one straight after a node's crash prefix ``AssertionError: crash: ``, and names a name the reverted hunks
delete (one the fixed module defines and the reverted one does not) or a module they delete. Every other failure
fails. An unjudged without-fix run makes the row exit 2. A node that names a parametrized function without an
``[id]`` reads every case of it: it fails when any case fails (the 157.2 review's H1).

**``--per-hunk`` (rule 5).** After the whole proof, each judged hunk of the fix (``git diff``'s hunks, three lines of
context, of a ``.py`` file outside tests and planning files whose reversal changes the module's AST, docstrings
removed) is reverted alone at the last fix commit's tree, and every node the row's ``fixed`` line names runs against
it: ``pinned`` when a node fails; ``not-judged`` (``name-error``) when the hunk is a pure add, a node is unjudged on a
name it adds and every other node passes, covered only when a ``pinned`` hunk uses one of its names through the name's
binding (``used_by``); ``unpinned`` otherwise (an uncovered ``name-error`` hunk too). A hunk whose reversal leaves the
AST equal is ``inert``; a hunk of any other file is ``not-judged`` (``not-python``); both are listed and the
``not-judged`` ones counted. **The preparatory commits (rule 6; ruling D58).** The window is
``merge-base(origin/main, <last fix commit>)..<last fix commit>^`` less ``origin/main`` and every branch row's
fix-writing commits; a window commit that touches the row's ``location:`` files, a ``.py`` file a judged hunk of the
fix touches (a covered ``name-error`` hunk is judged), or adds a name the fix's hunks use, pure add or not, is judged
(the 157.2 review's M1 and H4): each ``.py`` hunk must be a pure add a ``pinned`` hunk of
the fix uses (``prepared``), or one another row's fix uses whose last fix commit descends from it (``not-judged``,
``prepares <station>:<DW-id>``); any other is ``unpinned``.

**Exits.** ``0`` the row is proved (and, with ``--per-hunk``, no hunk is unpinned); ``1`` it is not, naming the half
that failed (``without-fix``, ``with-fix``, ``origin-main`` or ``hunk``); ``2`` the row cannot be judged (no such row,
no ``fixed`` line, no test node, no fix commit, hunks that do not revert, a node ``HEAD`` no longer has, a node pytest
cannot collect, an unjudged without-fix run, or an environment that cannot run). It writes no ledger row and no file
outside its scratch (``prove-rows`` also writes its report under ``.steward/preflight/prove-rows/`` in a preflight
run), creates no branch, and removes every scratch worktree and its admin entry on every exit. ``docs/map.yaml`` and
the pages it marks ``kind: generated`` at ``HEAD`` are planning files here, never reverted or judged (ruling D74).
"""

from __future__ import annotations

import json
import os
import re
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath

from pyforge.core import planning_store
from pyforge.core.errors import PyforgeError
from pyforge.core.process import PosixProcess, ProcessError

from .root_layout import STATION_PACKAGES, STATION_PACKAGES_DIR

EXIT_PROVED = 0
EXIT_NOT_PROVED = 1
#: A row prove-row cannot judge (CAP-186's own exit 2).
EXIT_UNJUDGED = 2

_GIT_TIMEOUT_S = 120.0
_TEST_TIMEOUT_S = 1800.0
#: The program store, and the folder prefix of a station's initiative, as paths from the checkout's root; both come
#: from the resolver (Story 165.5), which names a station's initiative ``<prefix><station>``.
_STORE = planning_store.store_root(Path()).as_posix()
_INITIATIVE_PREFIX = planning_store.initiative_dir(Path(), "steward").as_posix().removesuffix("steward")
#: A station's deferred-work ledger: ``deferred-work-ledger.md`` in its initiative; group 1 is the station's short name.
_LEDGER_RE = re.compile("^" + re.escape(_INITIATIVE_PREFIX) + r"([a-z][a-z0-9-]*)/deferred-work-ledger\.md$")
#: The planning output folder the store sits in. A ledger before the store sat in it too: the conversion (Story 164.3)
#: moved each station's v6 project ledger whole into the station's initiative.
_OUTPUT = PurePosixPath(_STORE).parent.as_posix()
_LEDGER_NAME = "deferred-work-ledger.md"
#: The station of a ledger under ``_OUTPUT`` in either layout: group 1 of its first ``pyforge-<station>`` folder (a
#: v6 project's, or an initiative's, whose prefix ends in ``pyforge-``).
_STATION_DIR_RE = re.compile(r"(?:^|[/-])pyforge-([a-z][a-z0-9-]*)/")
_ENTRY_RE = re.compile(r"^#{2,4}\s+(DW-[A-Za-z0-9][A-Za-z0-9-]*)", re.M)
_RESOLUTION_RE = re.compile(r"^[ \t]*(?:-[ \t]+)?resolution:[ \t]*(.*)$")
_STOP_RE = re.compile(r"^\s*$|^#|^\s*-\s|^\s*[A-Za-z_][\w-]*:(?:\s|$)")
_FIXED_RE = re.compile(r"(?:\d{4}-\d{2}-\d{2}(?!\d)[\s—–,:;-]*)?fixed\b", re.I)
_SHA_RE = re.compile(r"(?<![\w./-])[0-9a-f]{10,40}(?![\w/-])")
_NODE_RE = re.compile(r"`((?:[\w./-]+\.py)?::(?:[A-Za-z_]\w*::)*test_\w+(?:\[[^\]`]*\])?|test_\w+(?:\[[^\]`]*\])?)`")
_PLANNING_FILES = frozenset({"scripts/.spec-surface-baseline.json"})


@dataclass
class ProveRowDeps:
    """Everything prove-row reaches outside this module; the unit tests replace the runner and the readiness."""

    root: Path
    process: PosixProcess = field(default_factory=PosixProcess)
    #: ``(worktree, environment, nodes space-separated) -> pytest's exit code``; it writes its JUnit report to
    #: ``<worktree>/<JUNIT_NAME>`` (Story 157.1, rule 4).
    run_node: Callable[[Path, str, str], int] | None = None
    #: ``environment name -> can it run here`` (a station's, or ``pyforge-guild``).
    env_ready: Callable[[str], bool] | None = None
    scratch_parent: Path | None = None


@dataclass
class Report:
    row: str
    exit_code: int
    message: str
    station: str = ""
    node: str = ""
    commit: str = ""
    halves: dict[str, str] = field(default_factory=dict)
    failed_half: str = ""
    #: The pixi environment the node runs in: its station's, or ``pyforge-guild`` for a node under the repository's
    #: own ``tests/`` (Story 157.1, rule 2).
    environment: str = ""
    #: ``--per-hunk`` (Story 157.1, rules 5 and 6): the nodes, each hunk's verdict, the ``not-judged`` count, the
    #: preparatory window and the row's fix-writing commits, oldest first.
    per_hunk: bool = False
    nodes: list[str] = field(default_factory=list)
    hunks: list[dict[str, object]] = field(default_factory=list)
    not_judged: int = 0
    window: dict[str, object] = field(default_factory=dict)
    fix_commits: list[str] = field(default_factory=list)

    def payload(self) -> dict[str, object]:
        return {
            "row": self.row,
            "exit_code": self.exit_code,
            "message": self.message,
            "station": self.station,
            "node": self.node,
            "commit": self.commit,
            "halves": self.halves,
            "failed_half": self.failed_half or None,
            "environment": self.environment,
            "per_hunk": self.per_hunk,
            "nodes": self.nodes,
            "hunks": self.hunks,
            "not_judged": self.not_judged,
            "window": self.window,
            "fix_commits": self.fix_commits,
        }


class _Unjudged(PyforgeError, Exception):
    """The row cannot be judged: exit 2, with the reason."""


def _is_planning(path: str) -> bool:
    parts = PurePosixPath(path).parts
    if path in _PLANNING_FILES or (parts and parts[-1] == "deferred-work-ledger.md") or parts[:2] == ("docs", "dreams"):
        return True
    return path.startswith(_STORE + "/")


def _is_test_path(path: str) -> bool:
    pure = PurePosixPath(path)
    return "tests" in pure.parts[:-1] or (pure.name.startswith("test_") and pure.name.endswith(".py"))


def _resolutions(span: str) -> list[str]:
    lines = span.splitlines()
    values: list[str] = []
    i = 0
    while i < len(lines):
        start = _RESOLUTION_RE.match(lines[i])
        if start is None:
            i += 1
            continue
        parts = [start.group(1).strip()]
        j = i + 1
        while j < len(lines) and not _STOP_RE.match(lines[j]):
            parts.append(lines[j].strip())
            j += 1
        values.append(" ".join(p for p in parts if p))
        i = j
    return values


def _row_span(text: str, ident: str) -> str | None:
    marks = [(m.start(), m.group(1)) for m in _ENTRY_RE.finditer(text)]
    for i, (pos, found) in enumerate(marks):
        if found == ident:
            return text[pos : marks[i + 1][0] if i + 1 < len(marks) else len(text)]
    return None


class _Git:
    def __init__(self, deps: ProveRowDeps) -> None:
        self.deps = deps
        self.held: dict[str, dict[tuple[str, str], set[str]]] = {}

    def run(self, *args: str, cwd: Path | None = None, check: bool = True) -> str:
        try:
            result = self.deps.process.run(["git", *args], cwd=cwd or self.deps.root, timeout_s=_GIT_TIMEOUT_S)
        except ProcessError as exc:
            raise _Unjudged(f"git {args[0]} could not run: {exc}") from exc
        if check and result.returncode != 0:
            raise _Unjudged(f"`git {' '.join(args[:3])}` exited {result.returncode}: {result.stderr.strip()[:200]}")
        return result.stdout if result.returncode == 0 else ""

    def ok(self, *args: str) -> bool:
        try:
            result = self.deps.process.run(["git", *args], cwd=self.deps.root, timeout_s=_GIT_TIMEOUT_S)
        except ProcessError:
            return False
        return result.returncode == 0

    def show(self, rev: str, path: str) -> str | None:
        return self.run("show", f"{rev}:{path}", check=False) or None

    def fix_files(self, commit: str) -> list[str]:
        out = self.run("diff-tree", "--no-commit-id", "-r", "--name-only", "--no-renames", "-z", commit)
        generated = _generated_pages(self.show("HEAD", _DOCS_MAP))
        return [p for p in out.split("\0") if p and not _is_planning(p) and p not in generated]


#: The docs map (ruling D74): it, and every page it marks ``kind: generated``, is derived output, never a fix.
_DOCS_MAP = "docs/map.yaml"


def _generated_pages(text: str | None) -> frozenset[str]:
    """Ruling D74 (the 157.2 review, H2): ``docs/map.yaml`` and the repository paths of the pages it marks ``kind:
    generated``, read as planning files -- never reverted, never judged, never what makes a commit a fix -- since a
    commit that regenerates one between a row's fix-writing commits would otherwise stop the union's revert."""
    import yaml  # noqa: PLC0415 -- only a fix's files read the map

    try:
        data = yaml.safe_load(text or "") or {}
    except yaml.YAMLError:
        data = {}
    pages = data.get("pages") if isinstance(data, dict) else None
    return frozenset(
        {_DOCS_MAP}
        | {
            f"docs/{page['path']}"
            for page in (pages if isinstance(pages, list) else [])
            if isinstance(page, dict) and page.get("kind") == "generated" and isinstance(page.get("path"), str)
        }
    )


def _find_row(git: _Git, ident: str, station: str | None) -> tuple[str, str, str]:
    """``(ledger path, station package, the row's text)`` at ``HEAD``. Row ids repeat across stations' ledgers, so
    ``station`` (``pyforge-<station>`` or ``<station>``) narrows them; without it, the one row with a ``fixed`` line
    is taken, and more than one is ambiguous."""
    listing = git.run("ls-tree", "-r", "--name-only", "HEAD", "--", _STORE)
    wanted = None if station is None else (station if station.startswith("pyforge-") else f"pyforge-{station}")
    found: list[tuple[str, str, str]] = []
    for ledger in sorted(listing.split("\n")):
        match = _LEDGER_RE.match(ledger)
        if not match or (wanted is not None and f"pyforge-{match.group(1)}" != wanted):
            continue
        span = _row_span(git.show("HEAD", ledger) or "", ident)
        if span is not None:
            found.append((ledger, f"pyforge-{match.group(1)}", span))
    if not found:
        where = f"{wanted}'s tracked ledger" if wanted else "no tracked ledger row"
        raise _Unjudged(f"{ident} heads {where} at HEAD")
    if len(found) > 1:
        fixed = [row for row in found if any(_FIXED_RE.match(v) for v in _resolutions(row[2]))]
        if len(fixed) == 1:
            return fixed[0]
        stations = ", ".join(row[1] for row in found)
        raise _Unjudged(f"{ident} heads a row in {stations}; name one with --station")
    return found[0]


def _fix_line(ident: str, span: str) -> str:
    fixed = [value for value in _resolutions(span) if _FIXED_RE.match(value)]
    if not fixed:
        raise _Unjudged(f"{ident} has no `fixed` resolution line: only a fixed row is proved by its test")
    return fixed[-1]


def _fixed_values(span: str) -> list[str]:
    return [value for value in _resolutions(span) if _FIXED_RE.match(value)]


def _fix_commit(git: _Git, ledger: str, ident: str, line: str) -> str:
    """The fix the row's test is judged against: the newest commit in HEAD's history that added a ``fixed`` line to
    the row and changed a file outside the tests and planning files (a later commit that only rewrote the line, as
    the 2026-11-29 audit did to add evidence, or only changed tests, is passed over), else a commit the current line
    names by SHA that changed such a file (Story 157.1, rule 3)."""
    for commit in git.run("log", "--topo-order", "--format=%H", "HEAD", "--", ledger).split():
        if _adds_fixed(git, commit, ledger, ident) and _code_files(git, commit):
            return commit
    for sha in _SHA_RE.findall(line):
        full = git.run("rev-parse", "--verify", "--quiet", f"{sha}^{{commit}}", check=False).strip()
        if full and git.ok("merge-base", "--is-ancestor", full, "HEAD") and _code_files(git, full):
            return full
    raise _Unjudged(
        f"{ident}: no resolving commit -- every commit that wrote a fixed line for it changed only tests or "
        "planning files, and the line names no commit that changed anything else"
    )


def _resolve_node(git: _Git, station: str, node: str, ident: str, rev: str) -> str:
    """One node as pytest takes it from the station package's directory; or, for a file tracked under the
    repository's root outside the station packages, as pytest takes it from the root (Story 157.1, rule 2). It is
    resolved in ``rev``'s tree, the row's last fix commit (rule 3)."""
    package = f"{STATION_PACKAGES}/{station}"
    tracked = [p for p in git.run("ls-tree", "-r", "--name-only", rev, "--", package).split("\n") if p]
    tests = [p for p in tracked if _is_test_path(p) and p.endswith(".py")]
    path, sep, name = node.partition("::")
    if not sep:
        name, path = node, ""
    if path:
        for candidate in (f"{package}/{path}", path):
            if candidate in tracked or candidate in tests:
                return f"{PurePosixPath(candidate).relative_to(package)}::{name}"
        if not path.startswith(f"{STATION_PACKAGES}/") and git.run("ls-tree", "--name-only", rev, "--", path).strip():
            return f"{path}::{name}"
        by_name = [p for p in tests if PurePosixPath(p).name == PurePosixPath(path).name]
        if len(by_name) == 1:
            return f"{PurePosixPath(by_name[0]).relative_to(package)}::{name}"
        raise _Unjudged(f"{ident}: the test file {path!r} is not one of {station}'s tracked test files")
    test_name = name.split("::")[-1].split("[")[0]
    defining = [
        p for p in tests if re.search(rf"^\s*(?:async\s+)?def {re.escape(test_name)}\b", git.show(rev, p) or "", re.M)
    ]
    if len(defining) != 1:
        raise _Unjudged(f"{ident}: {len(defining)} of {station}'s test files define {test_name}; name its file")
    return f"{PurePosixPath(defining[0]).relative_to(package)}::{name.lstrip(':')}"


def _defines_node(text: str, node: str) -> bool:
    """Does a test file's text define the node's test function, and its class for a ``Class::test_x`` node (the
    ``def`` pattern ``_resolve_node`` uses)? Story 157.1, rule 1."""
    *classes, name = node.split("::")[1:]
    if not re.search(rf"^\s*(?:async\s+)?def {re.escape(name.split('[')[0])}\b", text, re.M):
        return False
    return all(re.search(rf"^\s*class {re.escape(cls)}\b", text, re.M) for cls in classes)


def _production_runner(root: Path) -> Callable[[Path, str, str], int]:
    process = PosixProcess()

    def run(worktree: Path, station: str, node: str) -> int:
        sources = sorted(str(p) for p in (worktree / STATION_PACKAGES_DIR).glob("*/src"))
        # The caller's PYTEST_ADDOPTS is not the node's: under a preflight lane it carries that lane's --basetemp,
        # which the node's own pytest would wipe and share, and options a bare node run rejects (exit 4).
        env = {key: value for key, value in os.environ.items() if key != "PYTEST_ADDOPTS"}
        env["PYTHONPATH"] = os.pathsep.join(sources + [os.environ.get("PYTHONPATH", "")]).rstrip(os.pathsep)
        # A revert and its restore can land in the same second at the same size: a .pyc the first run wrote would
        # then pass for the second run's source, and both halves would judge the same code.
        env["PYTHONDONTWRITEBYTECODE"] = "1"
        # Story 157.1, rule 4: the result is read from the JUnit report, one file per worktree; `node` may hold
        # several nodes, space-separated (a `--per-hunk` run runs every node at once).
        argv = [
            "pixi", "run", "--manifest-path", str(root / "pixi.toml"), "--as-is", "-e", station,
            "python", "-m", "pytest", *node.split(), "-q", "-p", "no:cacheprovider",
            f"--junitxml={worktree / JUNIT_NAME}",
        ]  # fmt: skip
        # A node under the repository's own tests/ runs from the worktree root (Story 157.1, rule 2).
        package = worktree / STATION_PACKAGES_DIR / station
        return process.run(
            argv, cwd=package if package.is_dir() else worktree, timeout_s=_TEST_TIMEOUT_S, env=env
        ).returncode

    return run


def _production_env_ready(root: Path) -> Callable[[str], bool]:
    def ready(station: str) -> bool:
        return (root / ".pixi" / "envs" / station / "conda-meta" / "pixi").is_file()

    return ready


#: The JUnit report a node run writes at its worktree's root (Story 157.1, rule 4); a runner passes
#: ``--junitxml=<worktree>/<JUNIT_NAME>``.
JUNIT_NAME = ".prove-row-junit.xml"


# --- Story 157.1, rules 3 to 6 (landed with Story 157.2): the fix's own tree, a failure of the node, --per-hunk ---
#
# Every helper below is a module-level function, used by its bare name: `prove_row` and `prove_rows` call them, so a
# reverted helper is a missing name their nodes read as unjudged, never a silent pass.

#: The missing-name exception lines (rule 4), anchored on the class at the start of the line.
_MISSING_RE = re.compile(
    r"^(?:AssertionError: crash: )?(?P<cls>NameError|AttributeError|ImportError|ModuleNotFoundError): (?P<text>.*)$"
)
_NAME_ERROR_RE = re.compile(r"name '(?P<name>[A-Za-z_]\w*)' is not defined")
_ATTRIBUTE_ERROR_RE = re.compile(r"has no attribute '(?P<name>[A-Za-z_]\w*)'")
_IMPORT_ERROR_RE = re.compile(r"cannot import name '(?P<name>[A-Za-z_]\w*)'")
_MODULE_ERROR_RE = re.compile(r"No module named '(?P<name>[A-Za-z_][\w.]*)'")
_CRASH_PREFIX = "AssertionError: crash: "
_WRAPPER_RE = re.compile(r'^failed on (?:setup|teardown) with "(?P<reason>.*)"?$', re.S)
#: ``git apply``'s line for a file whose patch does not apply (rule 3, D66: exit 2 names the file; review M2, bug B).
_STUCK_RE = re.compile(r"^error: (\S+): patch does not apply$", re.M)
_HUNK_HEADER_RE = re.compile(r"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@")
_ORIGIN_MAIN = "refs/remotes/origin/main"
#: The standard-library bases a pure add's class may reach (rule 5, the seventh look's M-a): read through the
#: ``__dict__`` of each class in their ``__mro__``. Builtin exception classes are on the list too.
_SHORT_LIST = (
    ("builtins", "object"),
    ("builtins", "str"),
    ("builtins", "int"),
    ("abc", "ABC"),
    ("enum", "Enum"),
    ("enum", "IntEnum"),
    ("enum", "StrEnum"),
    ("typing", "Protocol"),
    ("typing", "Generic"),
)
_CONSTRUCTORS = frozenset({"frozenset", "tuple", "set", "dict", "list"})


def _code_files(git: _Git, commit: str) -> list[str]:
    """The files ``commit`` changed outside the tests and the planning files."""
    return [path for path in git.fix_files(commit) if not _is_test_path(path)]


def _adds_fixed(git: _Git, commit: str, ledger: str, ident: str) -> bool:
    """Did ``commit`` add a ``fixed`` value to the row? Where ``ledger`` is absent at the parent (the commit moved it
    there), the values the station's ledgers held at the parent are the row's before, so the move is no writer."""
    after = _fixed_values(_row_span(git.show(commit, ledger) or "", ident) or "")
    if not after:
        return False
    parent = git.show(f"{commit}^", ledger)
    if parent is None:
        before = _held_fixed(git, f"{commit}^").get((ident, _ledger_station(ledger)), set())
    else:
        before = set(_fixed_values(_row_span(parent, ident) or ""))
    return any(value not in before for value in after)


def _ledger_station(ledger: str) -> str:
    """The station package of a ledger under ``_OUTPUT``, in the store or in the layout before it."""
    match = _STATION_DIR_RE.search(ledger)
    return f"pyforge-{match.group(1)}" if match else ""


def _held_fixed(git: _Git, rev: str) -> dict[tuple[str, str], set[str]]:
    """``{(row, station package): its fixed values}`` over every deferred-work ledger tracked under ``_OUTPUT`` at
    ``rev``, in the store or in the layout before it, read once a ``rev``. The conversion (Story 164.3) moved each
    station's ledger whole, so a ``fixed`` value a ledger of the row's station held at ``rev`` is no fix after it."""
    if rev not in git.held:
        held: dict[tuple[str, str], set[str]] = {}
        listing = git.run("ls-tree", "-r", "--name-only", rev, "--", _OUTPUT, check=False)
        for path in listing.split("\n"):
            station = _ledger_station(path)
            if PurePosixPath(path).name != _LEDGER_NAME or not station:
                continue
            for ident, span in _row_spans(git.show(rev, path) or "").items():
                held.setdefault((ident, station), set()).update(_fixed_values(span))
        git.held[rev] = held
    return git.held[rev]


def _fix_commits(git: _Git, ledger: str, ident: str, fix: str) -> list[str]:
    """The row's fix-writing commits, oldest first (rule 3; D64): ``fix``, the earlier commits ``origin/main`` does
    not hold that added a ``fixed`` value and changed code, and the later ones that added a ``fixed`` value and
    changed tests only (a test-only follow-up). A fix off ``origin/main`` reads the ledger's history off it only: its
    earlier writers must be off it, and its later ones descend from it (the 157.2 review, M4)."""
    off_main = git.ok("rev-parse", "--verify", "--quiet", _ORIGIN_MAIN) and not git.ok(
        "merge-base", "--is-ancestor", fix, _ORIGIN_MAIN
    )
    bound = ["--not", _ORIGIN_MAIN] if off_main else []
    history = git.run("log", "--topo-order", "--format=%H", "HEAD", *bound, "--", ledger).split()
    writers = [commit for commit in history if _adds_fixed(git, commit, ledger, ident)]
    if fix not in writers:
        return [fix]
    at = writers.index(fix)
    later = [c for c in writers[:at] if not _code_files(git, c) and any(_is_test_path(p) for p in git.fix_files(c))]
    earlier = [
        c
        for c in writers[at + 1 :]
        if _code_files(git, c) and not git.ok("merge-base", "--is-ancestor", c, _ORIGIN_MAIN)
    ]
    return [*reversed(earlier), fix, *reversed(later)]


def _node_file(git: _Git, station: str, node: str, rev: str) -> tuple[str, str]:
    """``(the node's file from the repository root, its environment)``: the station's for a file in its package,
    ``pyforge-guild`` for one under the root (rule 2)."""
    path = node.split("::", 1)[0]
    in_package = f"{STATION_PACKAGES}/{station}/{path}"
    if git.ok("cat-file", "-e", f"{rev}:{in_package}"):
        return in_package, station
    return path, "pyforge-guild"


def _exception_line(element: object) -> str:
    """The exception line of a JUnit ``<failure>`` or ``<error>`` element (rule 4)."""
    message = str(getattr(element, "get")("message") or "")
    text = str(getattr(element, "text") or "")
    if message == "collection failure":
        lines = [line[4:].strip() for line in text.splitlines() if line.startswith("E   ")]
        return lines[-1] if lines else ""
    wrapped = _WRAPPER_RE.match(message)
    if wrapped is not None:
        return wrapped.group("reason").splitlines()[0].rstrip('"') if wrapped.group("reason") else ""
    return message.splitlines()[0] if message else ""


def _case_named(case: str, name: str) -> bool:
    """Is a JUnit ``<testcase>`` named ``case`` a case of the node name ``name``: the name itself, or, for a name with
    no ``[id]``, one of its parametrized cases ``name[<id>]`` (the 157.2 review, H1)?"""
    return case == name or ("[" not in name and case.startswith(f"{name}["))


def _junit_results(path: Path, nodes: list[str]) -> dict[str, tuple[str, str]]:
    """``{node: (outcome, exception line)}`` from a JUnit report: ``passes`` with no ``<failure>`` or ``<error>``,
    else ``fails`` with its exception line; a node with no ``<testcase>`` takes its module's collection error. A node
    that names a parametrized function without an ``[id]`` reads every case of it: it fails when any case fails, with
    the first failing case's line, and passes when all pass."""
    import xml.etree.ElementTree as ElementTree  # noqa: PLC0415 -- only a node run's report needs it

    try:
        root = ElementTree.parse(path).getroot()
    except (OSError, ElementTree.ParseError) as exc:
        raise _Unjudged(f"pytest wrote no readable JUnit report ({exc})") from exc
    cases = list(root.iter("testcase"))
    results: dict[str, tuple[str, str]] = {}
    for node in nodes:
        file, _, rest = node.partition("::")
        name = rest.split("::")[-1]
        dotted = file.removesuffix(".py").replace("/", ".")
        found = [
            case
            for case in cases
            if _case_named(str(case.get("name", "")), name)
            and str(case.get("classname", ""))
            .replace("::", ".")
            .endswith(".".join([dotted.split(".")[-1], *rest.split("::")[:-1]]))
        ]
        found = found or [case for case in cases if _case_named(str(case.get("name", "")), name)]
        if found:
            bad = [e for case in found for e in (case.find("failure"), case.find("error")) if e is not None]
            results[node] = ("fails", _exception_line(bad[0])) if bad else ("passes", "")
            continue
        errors = [
            case.find("error")
            for case in cases
            if case.find("error") is not None and str(case.get("name", "")).endswith(dotted.split(".")[-1])
        ]
        errors = errors or [case.find("error") for case in cases if case.find("error") is not None]
        if not errors:
            raise _Unjudged(f"pytest's report holds no result for {node}")
        results[node] = ("fails", _exception_line(errors[0]))
    return results


def _missing_name(line: str, deleted: tuple[set[str], set[str], set[str]]) -> str | None:
    """The missing name an exception line reads, when the reversal deletes it (rule 4), else ``None``.
    ``deleted`` is ``(module-level names, class-body members, modules)``."""
    match = _MISSING_RE.match(line.strip())
    if match is None:
        return None
    names, members, modules = deleted
    cls, text = match.group("cls"), match.group("text")
    if cls == "ModuleNotFoundError":
        found = _MODULE_ERROR_RE.search(text)
        if found and any(found.group("name") == m or found.group("name").startswith(f"{m}.") for m in modules):
            return found.group("name")
        return None
    pattern = {"NameError": _NAME_ERROR_RE, "AttributeError": _ATTRIBUTE_ERROR_RE, "ImportError": _IMPORT_ERROR_RE}
    found = pattern[cls].search(text)
    if found is None:
        return None
    name = found.group("name")
    if name in names or (cls == "AttributeError" and name in members):
        return name
    return None


def _run_nodes(
    run_node: Callable[[Path, str, str], int],
    worktree: Path,
    environments: dict[str, str],
    deleted: tuple[set[str], set[str], set[str]],
) -> dict[str, dict[str, object]]:
    """Run the nodes of ``{node: its environment}``, each environment's nodes at once in one pytest run of their own
    (rule 2, per node; the 157.2 review, M3); ``{node: {result, missing, crash}}`` (rule 4)."""
    report = worktree / JUNIT_NAME
    results: dict[str, dict[str, object]] = {}
    for environment in dict.fromkeys(environments.values()):
        nodes = [node for node, each in environments.items() if each == environment]
        report.unlink(missing_ok=True)
        code = run_node(worktree, environment, " ".join(nodes))
        if code not in (0, 1, 2, 4):
            report.unlink(missing_ok=True)
            if code == 5:
                raise _Unjudged(f"pytest collected no test for {' '.join(nodes)}")
            raise _Unjudged(f"pytest exited {code} (an internal or usage error)")
        try:
            # A node whose module fails to import is exit 4 by its id, its collection error in the report; a node
            # pytest cannot find at all (a parametrize id the tree lacks) leaves no result there, and stays exit 2.
            read = _junit_results(report, nodes)
        except _Unjudged:
            if code == 4:
                raise _Unjudged(f"pytest exited {code} (an internal or usage error)") from None
            raise
        finally:
            report.unlink(missing_ok=True)
        for node, (outcome, line) in read.items():
            crash = line[len(_CRASH_PREFIX) :] if line.startswith(_CRASH_PREFIX) else None
            missing = _missing_name(line, deleted) if outcome == "fails" else None
            result = "passes" if outcome == "passes" else ("unjudged" if missing else "fails")
            results[node] = {"node": node, "result": result, "missing": missing, "crash": crash}
    return results


class _Hunk:
    """One hunk of a ``git diff`` (three lines of context): its one-hunk patch, its new-side lines, its added line
    numbers and, once judged, its verdict."""

    def __init__(self, commit: str, file: str, header: str, head: list[str], new_start: int, new_count: int) -> None:
        self.commit = commit
        self.file = file
        self.header = header
        self.head = head
        self.new_start = new_start
        self.new_count = new_count
        self.lines: list[str] = [header]
        self.old: list[str] = []
        self.new: list[str] = []
        self.added: set[int] = set()
        self.verdict = ""
        self.why = ""
        self.node: str | None = None
        self.used_by: list[dict[str, str]] = []
        self.results: list[dict[str, object]] = []
        self.pure: tuple[set[str], set[str]] | None = None

    def key(self) -> dict[str, str]:
        return {"commit": self.commit, "file": self.file, "header": self.header}

    def entry(self) -> dict[str, object]:
        return {
            **self.key(),
            "verdict": self.verdict,
            "node": self.node,
            "why": self.why or None,
            "used_by": self.used_by,
            "results": self.results,
        }


def _diff_hunks(diff: str, commit: str) -> list[_Hunk]:
    """Every hunk of a ``git diff`` (three lines of context)."""
    hunks: list[_Hunk] = []
    header: list[str] = []
    path = ""
    current: _Hunk | None = None
    for line in diff.split("\n"):
        if line.startswith("diff --git "):
            header, path, current = [line], line.split(" b/", 1)[-1], None
            continue
        found = _HUNK_HEADER_RE.match(line)
        if found is not None and header:
            current = _Hunk(commit, path, found.group(0), list(header), int(found.group(3)), int(found.group(4) or 1))
            current.lines = [line]
            hunks.append(current)
            continue
        if current is None:
            if header:
                header.append(line)
                if line.startswith("+++ b/"):
                    path = line[6:]
            continue
        mark = line[:1]
        if mark not in (" ", "-", "+", "\\"):
            current = None
            continue
        current.lines.append(line)
        if mark in (" ", "-"):
            current.old.append(line[1:])
        if mark in (" ", "+"):
            current.new.append(line[1:])
        if mark == "+":
            current.added.add(current.new_start + len(current.new) - 1)
    return hunks


def _hunk_patch(hunk: _Hunk) -> bytes:
    """A one-hunk patch, as ``git apply`` takes it."""
    return ("\n".join([*hunk.head, *hunk.lines]) + "\n").encode()


def _reverted_text(fixed: str | None, hunk: _Hunk) -> str | None:
    """The file's text with one hunk reverted, from the fixed text; ``None`` when the reversal deletes the file."""
    if any(line.startswith("--- /dev/null") for line in hunk.head):
        return None
    lines = (fixed or "").split("\n")
    begin = hunk.new_start - 1 if hunk.new_count else hunk.new_start
    return "\n".join([*lines[:begin], *hunk.old, *lines[begin + len(hunk.new) :]])


def _module_name(path: str) -> str:
    """A file's module name: its path below its package's ``src/``, else below the repository root; ``/`` read as
    ``.``, ``.py`` dropped, ``__init__.py`` naming its package (rule 4)."""
    parts = list(PurePosixPath(path).with_suffix("").parts)
    root = list(PurePosixPath(STATION_PACKAGES).parts)
    if parts[: len(root)] == root and len(parts) > len(root) + 2 and parts[len(root) + 1] == "src":
        parts = parts[len(root) + 2 :]
    if parts and parts[-1] == "__init__":
        parts = parts[:-1]
    return ".".join(parts)


def _parse(text: str | None) -> object | None:
    import ast  # noqa: PLC0415 -- the AST rules are --per-hunk's alone

    if text is None:
        return None
    try:
        return ast.parse(text)
    except SyntaxError:
        return None


def _without_docstrings(tree: object) -> str:
    """The module's AST dump, docstrings of the module, its classes and its functions removed (rule 5)."""
    import ast  # noqa: PLC0415
    import copy  # noqa: PLC0415

    clone = copy.deepcopy(tree)
    for node in ast.walk(clone):  # type: ignore[arg-type]
        if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
            body = node.body
            first = body[0] if body else None
            if (
                isinstance(first, ast.Expr)
                and isinstance(first.value, ast.Constant)
                and isinstance(first.value.value, str)
            ):
                node.body = body[1:] or [ast.Pass()]
    return ast.dump(clone)  # type: ignore[arg-type]


def _module_bindings(tree: object) -> set[str]:
    """Every name a module binds at its top level (rule 4's "defines", and the names a pure add must leave unbound)."""
    import ast  # noqa: PLC0415

    names: set[str] = set()

    def targets(node: object) -> None:
        if isinstance(node, ast.Name):
            names.add(node.id)
        elif isinstance(node, (ast.Tuple, ast.List)):
            for element in node.elts:
                targets(element)
        elif isinstance(node, ast.Starred):
            targets(node.value)

    def walk(body: list[ast.stmt]) -> None:
        for stmt in body:
            if isinstance(stmt, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                names.add(stmt.name)
            elif isinstance(stmt, ast.Assign):
                for target in stmt.targets:
                    targets(target)
            elif isinstance(stmt, (ast.AnnAssign, ast.AugAssign)):
                targets(stmt.target)
            elif isinstance(stmt, ast.Import):
                names.update((alias.asname or alias.name.split(".")[0]) for alias in stmt.names)
            elif isinstance(stmt, ast.ImportFrom):
                names.update((alias.asname or alias.name) for alias in stmt.names if alias.name != "*")
            elif isinstance(stmt, (ast.For, ast.AsyncFor)):
                targets(stmt.target)
                walk(stmt.body)
                walk(stmt.orelse)
            elif isinstance(stmt, (ast.With, ast.AsyncWith)):
                for item in stmt.items:
                    if item.optional_vars is not None:
                        targets(item.optional_vars)
                walk(stmt.body)
            elif isinstance(stmt, (ast.If, ast.While)):
                walk(stmt.body)
                walk(stmt.orelse)
            elif isinstance(stmt, ast.Try):
                walk(stmt.body)
                for handler in stmt.handlers:
                    if handler.name:
                        names.add(handler.name)
                    walk(handler.body)
                walk(stmt.orelse)
                walk(stmt.finalbody)

    walk(getattr(tree, "body", []))
    return names


def _class_members(tree: object) -> set[str]:
    """``"<class>.<member>"`` for every member a module-level class's body binds."""
    import ast  # noqa: PLC0415

    members: set[str] = set()
    for stmt in getattr(tree, "body", []):
        if isinstance(stmt, ast.ClassDef):
            body = ast.Module(body=stmt.body, type_ignores=[])
            members.update(f"{stmt.name}.{name}" for name in _module_bindings(body))
    return members


def _deleted(files: dict[str, tuple[str | None, str | None]]) -> tuple[set[str], set[str], set[str]]:
    """What a reversal deletes, from ``{path: (fixed text, reverted text)}``: the module-level names a fixed module
    defines and its reverted copy does not, the class-body members likewise (by member name), and the modules it
    removes whole."""
    names: set[str] = set()
    members: set[str] = set()
    modules: set[str] = set()
    for path, (fixed, reverted) in files.items():
        if not path.endswith(".py"):
            continue
        if reverted is None and fixed is not None:
            modules.add(_module_name(path))
        after, before = _parse(fixed), _parse(reverted)
        if after is None:
            continue
        names |= _module_bindings(after) - (_module_bindings(before) if before is not None else set())
        gone = _class_members(after) - (_class_members(before) if before is not None else set())
        members |= {member.split(".", 1)[1] for member in gone}
    return names, members, modules


def _imports(tree: object, module: str) -> dict[str, tuple[str, str]]:
    """The module-level import bindings: ``{name: ("module", <module>)}`` or ``{name: ("from", <module>.<attr>)}``,
    a relative import resolved against ``module``'s own package."""
    import ast  # noqa: PLC0415

    bound: dict[str, tuple[str, str]] = {}
    for stmt in getattr(tree, "body", []):
        if isinstance(stmt, ast.Import):
            for alias in stmt.names:
                bound[alias.asname or alias.name.split(".")[0]] = (
                    "module",
                    alias.name if alias.asname else alias.name.split(".")[0],
                )
        elif isinstance(stmt, ast.ImportFrom):
            base = _absolute(module, stmt.module or "", stmt.level)
            for alias in stmt.names:
                if alias.name != "*":
                    bound[alias.asname or alias.name] = ("from", f"{base}.{alias.name}" if base else alias.name)
    return bound


def _absolute(module: str, target: str, level: int, *, package: bool = False) -> str:
    """``target`` (a relative import of ``level`` dots in ``module``) as an absolute module name."""
    if level == 0:
        return target
    parts = module.split(".")
    keep = len(parts) - level + (1 if package else 0)
    base = ".".join(parts[: max(keep, 0)])
    return f"{base}.{target}".strip(".") if target else base


def _resolves(expr: object, imports: dict[str, tuple[str, str]], wanted: str) -> bool:
    """Does ``expr`` (a decorator or a called function) name ``wanted`` (``module.attr``, or ``builtins.<name>``)
    through the module's imports and the builtins?"""
    import ast  # noqa: PLC0415

    module, _, attr = wanted.rpartition(".")
    if isinstance(expr, ast.Name):
        if expr.id in imports:
            return imports[expr.id] == ("from", wanted)
        return module == "builtins" and expr.id == attr
    if isinstance(expr, ast.Attribute) and isinstance(expr.value, ast.Name) and expr.attr == attr:
        return imports.get(expr.value.id) == ("module", module)
    return False


def _calls_only_constructors(expr: object, imports: dict[str, tuple[str, str]], bound: set[str]) -> bool:
    """Does ``expr`` call nothing at load but ``frozenset``, ``tuple``, ``set``, ``dict``, ``list``, ``re.compile``
    or ``enum.auto``, each over arguments that call nothing (rule 5, N3)?"""
    import ast  # noqa: PLC0415

    for node in ast.walk(expr):  # type: ignore[arg-type]
        if not isinstance(node, ast.Call):
            continue
        func = node.func
        allowed = (isinstance(func, ast.Name) and func.id in _CONSTRUCTORS and func.id not in bound) or any(
            _resolves(func, imports, wanted) for wanted in ("re.compile", "enum.auto")
        )
        if not allowed:
            return False
        inner = [*node.args, *(keyword.value for keyword in node.keywords)]
        if any(isinstance(sub, ast.Call) for arg in inner for sub in ast.walk(arg)):
            return False
    return True


def _class_index(paths: list[str]) -> dict[str, str]:
    """``{module name: path}`` of the tracked ``.py`` files, so a base the repository defines can be read."""
    return {_module_name(path): path for path in paths if path.endswith(".py")}


def _find_class(
    name_expr: object,
    module: str,
    tree: object,
    read: Callable[[str], str | None],
    index: dict[str, str],
) -> tuple[str, object, object] | None:
    """``(module, ClassDef, its module's tree)`` for a base the repository defines, else ``None``."""
    import ast  # noqa: PLC0415

    imports = _imports(tree, module)
    if isinstance(name_expr, ast.Subscript):
        name_expr = name_expr.value
    if isinstance(name_expr, ast.Name):
        for stmt in getattr(tree, "body", []):
            if isinstance(stmt, ast.ClassDef) and stmt.name == name_expr.id:
                return module, stmt, tree
        bound = imports.get(name_expr.id)
        if bound and bound[0] == "from":
            source, _, cls = bound[1].rpartition(".")
            return _class_in(source, cls, read, index)
        return None
    if isinstance(name_expr, ast.Attribute) and isinstance(name_expr.value, ast.Name):
        bound = imports.get(name_expr.value.id)
        if bound and bound[0] == "module":
            return _class_in(bound[1], name_expr.attr, read, index)
        if bound and bound[0] == "from":
            return _class_in(bound[1], name_expr.attr, read, index)
    return None


def _class_in(
    module: str, cls: str, read: Callable[[str], str | None], index: dict[str, str]
) -> tuple[str, object, object] | None:
    import ast  # noqa: PLC0415

    path = index.get(module)
    tree = _parse(read(path)) if path else None
    if tree is None:
        return None
    for stmt in getattr(tree, "body", []):
        if isinstance(stmt, ast.ClassDef) and stmt.name == cls:
            return module, stmt, tree
    return None


def _std_class(expr: object, imports: dict[str, tuple[str, str]], bound: set[str]) -> object | None:
    """The short-list standard-library class a base names, or ``None``."""
    import abc  # noqa: PLC0415
    import builtins  # noqa: PLC0415
    import enum  # noqa: PLC0415
    import typing  # noqa: PLC0415

    modules = {"builtins": builtins, "abc": abc, "enum": enum, "typing": typing}
    target = expr.value if type(expr).__name__ == "Subscript" else expr  # type: ignore[attr-defined]
    for module, name in _SHORT_LIST:
        if module == "builtins" and type(target).__name__ == "Name" and getattr(target, "id", "") in bound:
            continue
        if _resolves(target, imports, f"{module}.{name}"):
            return getattr(modules[module], name)
    if (
        type(target).__name__ == "Name"
        and getattr(target, "id", "") not in bound
        and getattr(target, "id", "") not in imports
    ):
        found = getattr(builtins, getattr(target, "id", ""), None)
        if isinstance(found, type) and issubclass(found, BaseException):
            return found
    return None


def _class_facts(
    cls: object,
    module: str,
    tree: object,
    read: Callable[[str], str | None],
    index: dict[str, str],
    seen: frozenset[str] = frozenset(),
) -> tuple[bool, set[str]] | None:
    """For a class: ``(decorated or registering, the members its MRO binds)``, or ``None`` when a base reaches
    outside the repository and the short list (rule 5, the seventh look's M-a). "Registering" is a class (or a
    repository base) that is decorated, names a ``metaclass=``, or defines ``__init_subclass__``."""
    import ast  # noqa: PLC0415

    key = f"{module}.{getattr(cls, 'name', '')}"
    if key in seen:
        return None
    body = ast.Module(body=getattr(cls, "body", []), type_ignores=[])
    members = _module_bindings(body)
    special = bool(getattr(cls, "decorator_list", [])) or bool(getattr(cls, "keywords", []))
    special = special or "__init_subclass__" in members
    imports = _imports(tree, module)
    bound = _module_bindings(tree)
    for base in getattr(cls, "bases", []):
        std = _std_class(base, imports, bound)
        if std is not None:
            for klass in std.__mro__:  # type: ignore[attr-defined]
                members |= set(vars(klass))
            continue
        found = _find_class(base, module, tree, read, index)
        if found is None:
            return None
        facts = _class_facts(found[1], found[0], found[2], read, index, seen | {key})
        if facts is None:
            return None
        special = special or facts[0]
        members |= facts[1]
    members |= set(vars(object))
    return special, members


def _pure_add(
    fixed: str | None,
    reverted: str | None,
    module: str,
    read: Callable[[str], str | None],
    index: dict[str, str],
) -> tuple[set[str], set[str]] | None:
    """When a hunk's reversal removes only whole pure-add statements (rule 5, as D58, D62, N2, N3 and M-a define
    them): ``(the module-level names it adds, the class-body members it adds)``; else ``None``."""
    import ast  # noqa: PLC0415
    import builtins  # noqa: PLC0415
    import difflib  # noqa: PLC0415

    after = _parse(fixed)
    before = _parse(reverted) if reverted is not None else ast.parse("")
    if after is None or before is None:
        return None
    before_body = [s for s in before.body if not _is_docstring(s)]  # type: ignore[attr-defined]
    after_body = [s for s in after.body if not _is_docstring(s)]  # type: ignore[attr-defined]
    bound_before = _module_bindings(before)
    imports = _imports(after, module)
    bound_after = _module_bindings(after)
    names: set[str] = set()
    members: set[str] = set()
    blocked = set(dir(builtins)) | bound_before
    matcher = difflib.SequenceMatcher(
        None,
        [_without_docstrings(s) for s in before_body],
        [_without_docstrings(s) for s in after_body],
        autojunk=False,
    )
    for op, i1, i2, j1, j2 in matcher.get_opcodes():
        if op == "equal":
            continue
        if op == "delete":
            return None
        if op == "insert":
            for stmt in after_body[j1:j2]:
                added = _added_statement(stmt, imports, bound_after, module, after, read, index)
                if added is None or added & blocked or added & names:
                    return None
                names |= added
            continue
        if i2 - i1 != j2 - j1:
            return None
        for old, new in zip(before_body[i1:i2], after_body[j1:j2], strict=True):
            grown = _grown(old, new, imports, bound_after, module, after, read, index)
            if grown is None:
                return None
            kind, added = grown
            if kind == "import":
                if added & blocked or added & names:
                    return None
                names |= added
            else:
                members |= added
    return names, members


def _is_docstring(stmt: object) -> bool:
    import ast  # noqa: PLC0415

    return isinstance(stmt, ast.Expr) and isinstance(stmt.value, ast.Constant) and isinstance(stmt.value.value, str)


def _added_statement(
    stmt: object,
    imports: dict[str, tuple[str, str]],
    bound: set[str],
    module: str,
    tree: object,
    read: Callable[[str], str | None],
    index: dict[str, str],
) -> set[str] | None:
    """The names one added module-level statement binds, when it is a pure add that runs nothing at load (N3)."""
    import ast  # noqa: PLC0415

    if isinstance(stmt, (ast.FunctionDef, ast.AsyncFunctionDef)):
        if stmt.decorator_list or not _defaults_call_nothing(stmt, imports, bound):
            return None
        return {stmt.name}
    if isinstance(stmt, ast.ClassDef):
        return {stmt.name} if _added_class_is_pure(stmt, imports, bound, module, tree, read, index) else None
    if isinstance(stmt, ast.Assign):
        if not all(isinstance(target, ast.Name) for target in stmt.targets):
            return None
        if not _calls_only_constructors(stmt.value, imports, bound):
            return None
        return {target.id for target in stmt.targets if isinstance(target, ast.Name)}
    if isinstance(stmt, ast.AnnAssign):
        if not isinstance(stmt.target, ast.Name):
            return None
        if stmt.value is not None and not _calls_only_constructors(stmt.value, imports, bound):
            return None
        return {stmt.target.id}
    if isinstance(stmt, ast.Import):
        return {alias.asname or alias.name.split(".")[0] for alias in stmt.names}
    if isinstance(stmt, ast.ImportFrom):
        if stmt.module == "__future__" or any(alias.name == "*" for alias in stmt.names):
            return None
        return {alias.asname or alias.name for alias in stmt.names}
    return None


def _defaults_call_nothing(func: object, imports: dict[str, tuple[str, str]], bound: set[str]) -> bool:
    arguments = getattr(func, "args")
    defaults = [*arguments.defaults, *(value for value in arguments.kw_defaults if value is not None)]
    return all(_calls_only_constructors(value, imports, bound) for value in defaults)


def _decorators_allowed(func: object, imports: dict[str, tuple[str, str]], *, added_class: bool) -> bool:
    """``property`` (its ``.setter`` and ``.deleter``), ``staticmethod``, ``classmethod``, and ``abstractmethod`` in a
    class the hunk adds, each resolved through the module's imports and the builtins (N3)."""
    import ast  # noqa: PLC0415

    for decorator in getattr(func, "decorator_list", []):
        if any(
            _resolves(decorator, imports, f"builtins.{name}") for name in ("property", "staticmethod", "classmethod")
        ):
            continue
        if isinstance(decorator, ast.Attribute) and decorator.attr in ("setter", "deleter", "getter"):
            continue
        if added_class and _resolves(decorator, imports, "abc.abstractmethod"):
            continue
        return False
    return True


def _added_class_is_pure(
    cls: object,
    imports: dict[str, tuple[str, str]],
    bound: set[str],
    module: str,
    tree: object,
    read: Callable[[str], str | None],
    index: dict[str, str],
) -> bool:
    """An added class runs nothing at load and reaches only the repository and the short list (N3, M-a)."""
    import ast  # noqa: PLC0415

    if getattr(cls, "decorator_list", []) or getattr(cls, "keywords", []):
        return False
    for stmt in getattr(cls, "body", []):
        if _is_docstring(stmt) or isinstance(stmt, ast.Pass):
            continue
        if isinstance(stmt, (ast.FunctionDef, ast.AsyncFunctionDef)):
            if not _decorators_allowed(stmt, imports, added_class=True) or not _defaults_call_nothing(
                stmt, imports, bound
            ):
                return False
        elif isinstance(stmt, (ast.Assign, ast.AnnAssign)):
            value = stmt.value
            if value is not None and not _calls_only_constructors(value, imports, bound):
                return False
        else:
            return False
    for base in getattr(cls, "bases", []):
        if not _calls_only_constructors(base, imports, bound):
            return False
        if _std_class(base, imports, bound) is not None:
            continue
        found = _find_class(base, module, tree, read, index)
        if found is None:
            return False
        facts = _class_facts(found[1], found[0], found[2], read, index)
        if facts is None or facts[0]:
            return False
    return True


def _grown(
    old: object,
    new: object,
    imports: dict[str, tuple[str, str]],
    bound: set[str],
    module: str,
    tree: object,
    read: Callable[[str], str | None],
    index: dict[str, str],
) -> tuple[str, set[str]] | None:
    """A statement that grew by pure adds: an import with names added (``("import", names)``), or an existing class
    with members added (``("members", members)``); ``None`` for any other change."""
    import ast  # noqa: PLC0415
    import difflib  # noqa: PLC0415

    if isinstance(old, ast.ImportFrom) and isinstance(new, ast.ImportFrom):
        if (old.module, old.level) != (new.module, new.level) or new.module == "__future__":
            return None
        before = {(a.name, a.asname) for a in old.names}
        after = {(a.name, a.asname) for a in new.names}
        if not before < after or any(name == "*" for name, _ in after):
            return None
        return "import", {asname or name for name, asname in after - before}
    if isinstance(old, ast.Import) and isinstance(new, ast.Import):
        before = {(a.name, a.asname) for a in old.names}
        after = {(a.name, a.asname) for a in new.names}
        if not before < after:
            return None
        return "import", {asname or name.split(".")[0] for name, asname in after - before}
    if not (isinstance(old, ast.ClassDef) and isinstance(new, ast.ClassDef)) or old.name != new.name:
        return None
    if [ast.dump(x) for x in (*old.decorator_list, *old.bases, *old.keywords)] != [
        ast.dump(x) for x in (*new.decorator_list, *new.bases, *new.keywords)
    ]:
        return None
    facts = _class_facts(new, module, tree, read, index)
    if facts is None or facts[0]:
        return None  # a decorated or registering class, or one on a base outside the repository and the short list
    old_body = [s for s in old.body if not _is_docstring(s)]
    new_body = [s for s in new.body if not _is_docstring(s)]
    old_class = ast.ClassDef(
        name=old.name, bases=old.bases, keywords=old.keywords, body=old.body, decorator_list=[], type_params=[]
    )
    mro_before = _class_facts(old_class, module, tree, read, index)
    taken = (mro_before[1] if mro_before else set()) | set(dir(object))
    added: set[str] = set()
    matcher = difflib.SequenceMatcher(
        None, [_without_docstrings(s) for s in old_body], [_without_docstrings(s) for s in new_body], autojunk=False
    )
    for op, _i1, _i2, j1, j2 in matcher.get_opcodes():
        if op == "equal":
            continue
        if op != "insert":
            return None
        for stmt in new_body[j1:j2]:
            if isinstance(stmt, (ast.FunctionDef, ast.AsyncFunctionDef)):
                if not _decorators_allowed(stmt, imports, added_class=False) or not _defaults_call_nothing(
                    stmt, imports, bound
                ):
                    return None
                names = {stmt.name}
            elif isinstance(stmt, ast.Assign) and all(isinstance(t, ast.Name) for t in stmt.targets):
                if not _calls_only_constructors(stmt.value, imports, bound):
                    return None
                names = {t.id for t in stmt.targets if isinstance(t, ast.Name)}
            elif isinstance(stmt, ast.AnnAssign) and isinstance(stmt.target, ast.Name):
                if stmt.value is not None and not _calls_only_constructors(stmt.value, imports, bound):
                    return None
                names = {stmt.target.id}
            else:
                return None
            if names & taken or names & added:
                return None
            added |= names
    return "members", added


def _scopes(tree: object, module: str) -> dict[int, list[dict[str, object]]]:
    """For each AST node (by ``id``), its enclosing scopes, innermost last: each ``{"kind", "names", "imports",
    "class"}``; a class scope is visible only to its own body (rule 5's binding rule)."""
    import ast  # noqa: PLC0415

    found: dict[int, list[dict[str, object]]] = {}

    def scope_of(node: object, kind: str) -> dict[str, object]:
        names: set[str] = set()
        imports: dict[str, tuple[str, str]] = {}
        if kind == "module":
            names = _module_bindings(node)
            imports = _imports(node, module)
        elif kind in ("function", "lambda"):
            arguments = getattr(node, "args")
            params = [*arguments.posonlyargs, *arguments.args, *arguments.kwonlyargs]
            params += [a for a in (arguments.vararg, arguments.kwarg) if a is not None]
            names = {a.arg for a in params}
            if kind == "function":
                body = ast.Module(body=getattr(node, "body"), type_ignores=[])
                names |= _module_bindings(body)
                for stmt in ast.walk(body):
                    if isinstance(stmt, ast.Global):
                        names -= set(stmt.names)
                    if isinstance(stmt, (ast.Import, ast.ImportFrom)):
                        imports.update(_imports(ast.Module(body=[stmt], type_ignores=[]), module))
        elif kind == "class":
            names = _module_bindings(ast.Module(body=getattr(node, "body"), type_ignores=[]))
        elif kind == "comprehension":
            for generator in getattr(node, "generators", []):
                for target in ast.walk(generator.target):
                    if isinstance(target, ast.Name):
                        names.add(target.id)
        return {"kind": kind, "names": names, "imports": imports, "node": node}

    def visit(node: object, stack: list[dict[str, object]]) -> None:
        found[id(node)] = stack
        inner = stack
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            inner = [*stack, scope_of(node, "function")]
        elif isinstance(node, ast.Lambda):
            inner = [*stack, scope_of(node, "lambda")]
        elif isinstance(node, ast.ClassDef):
            inner = [*stack, scope_of(node, "class")]
        elif isinstance(node, (ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)):
            inner = [*stack, scope_of(node, "comprehension")]
        for child in ast.iter_child_nodes(node):  # type: ignore[arg-type]
            visit(child, inner)

    visit(tree, [scope_of(tree, "module")])
    return found


def _binding(name: str, stack: list[dict[str, object]]) -> dict[str, object] | None:
    """The scope that binds ``name`` for code with ``stack`` (a class scope counts only when it is innermost)."""
    for depth, scope in enumerate(reversed(stack)):
        if scope["kind"] == "class" and depth > 0:
            continue
        if name in scope["names"]:  # type: ignore[operator]
            return scope
    return None


def _uses(
    hunk: _Hunk,
    tree: object,
    module: str,
    target_module: str,
    names: set[str],
    members: set[str],
) -> bool:
    """Do ``hunk``'s added lines (in ``tree``, module ``module``) use a name ``target_module`` defines -- a module-level
    name in ``names`` or a class-body member in ``members`` -- through the name's binding (rule 5; F3)?"""
    import ast  # noqa: PLC0415

    added = hunk.added
    scopes = _scopes(tree, module)
    method_of: dict[int, str] = {}
    for stmt in getattr(tree, "body", []):
        if isinstance(stmt, ast.ClassDef):
            for member in stmt.body:
                if isinstance(member, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    for sub in ast.walk(member):
                        method_of[id(sub)] = stmt.name

    def module_of(name: str, stack: list[dict[str, object]]) -> str | None:
        scope = _binding(name, stack)
        if scope is None:
            return None
        bound = scope["imports"].get(name)  # type: ignore[attr-defined]
        if bound is None:
            return None
        kind, target = bound
        return target if kind == "module" else target  # `from P import m` names module P.m when it is one

    for node in ast.walk(tree):  # type: ignore[arg-type]
        line = getattr(node, "lineno", None)
        if line is None or not ({line, getattr(node, "end_lineno", line)} & added):
            continue
        stack = scopes.get(id(node), [])
        if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load):
            scope = _binding(node.id, stack)
            if scope is None:
                continue
            if module == target_module and node.id in names and scope["kind"] == "module":
                # The module's own binding of a name the hunk adds, a definition or an import (G3; review M2, bug A).
                return True
            bound = scope["imports"].get(node.id)  # type: ignore[attr-defined]
            if bound and bound[0] == "from":
                source, _, attr = bound[1].rpartition(".")
                if source == target_module and attr in names:
                    return True
        elif isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name):
            owner = node.value.id
            if node.attr in names and module_of(owner, stack) == target_module:
                return True
            if node.attr in members:
                if owner in ("self", "cls") and method_of.get(id(node)) and module == target_module:
                    return True
                scope = _binding(owner, stack)
                if scope is not None and scope["kind"] == "module" and module == target_module:
                    if owner not in scope["imports"]:  # type: ignore[operator]
                        return True
                bound = scope["imports"].get(owner) if scope is not None else None  # type: ignore[attr-defined]
                if bound and bound[0] == "from" and bound[1].rpartition(".")[0] == target_module:
                    return True
    return False


def _used_by(
    hunk: _Hunk,
    added: tuple[set[str], set[str]],
    others: list[_Hunk],
    read_fixed: Callable[[str], str | None],
) -> list[_Hunk]:
    """The hunks among ``others`` whose added lines use a name ``hunk`` adds, through its binding (rule 5)."""
    target = _module_name(hunk.file)
    names, members = added
    users: list[_Hunk] = []
    for other in others:
        if other is hunk or not other.file.endswith(".py"):
            continue
        tree = _parse(read_fixed(other.file))
        if tree is not None and _uses(other, tree, _module_name(other.file), target, names, members):
            users.append(other)
    return users


def _row_spans(text: str) -> dict[str, str]:
    """``{row id: its span}`` from one scan of a ledger's text, each id's first heading (``_row_span``'s rule), so a
    reader of every row scans the text once, never once per row (the 157.2 re-review, M5)."""
    marks = [(m.start(), m.group(1)) for m in _ENTRY_RE.finditer(text)]
    spans: dict[str, str] = {}
    for i, (pos, found) in enumerate(marks):
        spans.setdefault(found, text[pos : marks[i + 1][0] if i + 1 < len(marks) else len(text)])
    return spans


def _branch_rows(git: _Git) -> tuple[str, list[tuple[str, str]]]:
    """``(the merge-base, [(row, station package)])``: every row of a tracked ledger the range
    ``merge-base(origin/main, HEAD)..HEAD`` changes whose set of ``fixed`` values at ``HEAD`` is not a subset of the
    set the station's ledgers held at the merge-base (Story 157.2), the ledger at its path before the store included:
    a range that moves a ledger fixes none of the rows the move carries (``_held_fixed``)."""
    if not git.ok("rev-parse", "--verify", "--quiet", _ORIGIN_MAIN):
        raise _Unjudged(f"{_ORIGIN_MAIN} is absent: there is no range to read")
    base = git.run("merge-base", _ORIGIN_MAIN, "HEAD").strip()
    changed = git.run("diff", "--name-only", "--no-renames", base, "HEAD", "--", _STORE).split("\n")
    held = _held_fixed(git, base)
    rows: list[tuple[str, str]] = []
    for ledger in sorted(path for path in changed if _LEDGER_RE.match(path)):
        station = f"pyforge-{_LEDGER_RE.match(ledger).group(1)}"  # type: ignore[union-attr]
        for ident, span in _row_spans(git.show("HEAD", ledger) or "").items():
            now = set(_fixed_values(span))
            if now and not now <= held.get((ident, station), set()):
                rows.append((ident, station))
    return base, rows


def _row_fixes(git: _Git, rows: list[tuple[str, str]] | None = None) -> list[tuple[str, str, list[str]]]:
    """``[(row, station, its fix-writing commits)]`` for every row the branch resolves (``rows``, when the caller has
    read them already; M5); a row that cannot be read is left out here (its own proof names why)."""
    fixes: list[tuple[str, str, list[str]]] = []
    if rows is None:
        try:
            _base, rows = _branch_rows(git)
        except _Unjudged:
            return fixes
    for ident, station in rows:
        try:
            ledger, _station, span = _find_row(git, ident, station)
            line = _fix_line(ident, span)
            fixes.append((ident, station, _fix_commits(git, ledger, ident, _fix_commit(git, ledger, ident, line))))
        except _Unjudged:
            continue
    return fixes


def _location_paths(span: str) -> list[str]:
    """The file paths a row's ``location:`` lines name (doctor ``hunk_survival._location_paths``'s rule)."""
    found: list[str] = []
    for value in re.findall(r"^[ \t]*(?:-[ \t]+)?location:[ \t]*(.*)$", span, re.M):
        for match in re.finditer(r"[\w.@+-]*(?:/[\w.@+-]+)+|[\w@+-]+\.[A-Za-z][\w]*", value):
            token = match.group(0).strip(".")
            if token and token not in found:
                found.append(token)
    return found


def _names_path(locations: list[str], path: str) -> bool:
    """Does a ``location:`` path name ``path`` -- the path itself, a tail of it, or a directory above it (doctor
    ``hunk_survival._names``)?"""
    for location in locations:
        stem = location.rstrip("/")
        if path == stem or path.endswith(f"/{stem}") or path.startswith(f"{stem}/") or f"/{stem}/" in f"/{path}":
            return True
    return False


def _commit_hunks(git: _Git, commit: str) -> list[_Hunk]:
    """A window commit's hunks outside tests and planning files; a merge's from ``git show --remerge-diff``."""
    parents = git.run("rev-list", "--parents", "-n", "1", commit).split()
    if len(parents) > 2:
        diff = git.run("show", "--remerge-diff", "--format=", "-U3", "--no-color", commit)
    else:
        diff = git.run("diff", "-U3", "--no-renames", "--no-color", f"{commit}^", commit)
    return [h for h in _diff_hunks(diff, commit) if not _is_test_path(h.file) and not _is_planning(h.file)]


def _renames(git: _Git, base: str, last: str) -> dict[str, str]:
    """``{earlier name: later name}`` for every rename in ``base..last`` (rule 6: a commit that touched a file under its
    earlier name counts; the 157.2 review's M2, bug C)."""
    renamed: dict[str, str] = {}
    out = git.run("log", "--format=", "--name-status", "-M", "--diff-filter=R", f"{base}..{last}")
    for line in out.split("\n"):
        parts = line.split("\t")
        if len(parts) == 3 and parts[0].startswith("R"):
            renamed[parts[1]] = parts[2]
    return renamed


def _renamed_to(renamed: dict[str, str], path: str) -> str:
    """``path``'s name after the renames of ``renamed`` that follow it, a chain followed link by link."""
    seen = {path}
    while path in renamed and renamed[path] not in seen:
        path = renamed[path]
        seen.add(path)
    return path


def _judge_window(
    git: _Git,
    ident: str,
    station: str,
    span: str,
    fix_commits: list[str],
    fix_hunks: list[_Hunk],
    others: list[tuple[str, str, list[str]]] | None,
) -> tuple[dict[str, object], list[dict[str, object]]]:
    """Rule 6: the preparatory commits and their hunks' verdicts (``prepared``, ``not-judged``, ``inert`` or
    ``unpinned``). ``others`` is every branch row's fix-writing commits, found once per ``prove-rows`` run (M4)."""
    last = fix_commits[-1]
    if git.ok("merge-base", "--is-ancestor", last, _ORIGIN_MAIN):
        return {"base": "", "commits": []}, []
    base = git.run("merge-base", _ORIGIN_MAIN, last).strip()
    window = git.run("rev-list", "--topo-order", "--reverse", f"{base}..{last}^", "--not", _ORIGIN_MAIN).split()
    others = _row_fixes(git) if others is None else others
    excluded = {commit for _row, _station, commits in others for commit in commits} | set(fix_commits)
    locations = _location_paths(span)
    renamed = _renames(git, base, last)
    fix_files = {h.file for h in fix_hunks if h.file.endswith(".py") and h.verdict and h.why != "inert"}
    read_last = _reader(git, last)
    pinned = [h for h in fix_hunks if h.verdict == "pinned"]
    judged_commits: list[str] = []
    verdicts: list[dict[str, object]] = []
    for commit in window:
        if commit in excluded:
            continue
        names = [
            part
            for status_line in git.run(
                "diff-tree", "--no-commit-id", "-r", "--name-status", "--find-renames", "-m", commit
            ).split("\n")
            for part in status_line.split("\t")[1:]
            if part
        ]
        read_at = _reader(git, commit)
        index = _class_index(git.run("ls-tree", "-r", "--name-only", commit).split("\n"))
        entries: list[dict[str, object]] = []
        uses_fix = False
        for hunk in _commit_hunks(git, commit):
            if not hunk.file.endswith(".py"):
                hunk.verdict, hunk.why = "not-judged", "not-python"
                entries.append(hunk.entry())
                continue
            fixed_text = read_at(hunk.file)
            reverted = _reverted_text(fixed_text, hunk)
            after, before = _parse(fixed_text), _parse(reverted)
            if after is not None and before is not None and _without_docstrings(after) == _without_docstrings(before):
                hunk.verdict, hunk.why = "inert", "inert"
                entries.append(hunk.entry())
                continue
            gone = _deleted({hunk.file: (fixed_text, reverted)})
            uses_fix = uses_fix or bool(_used_by(hunk, (gone[0], gone[1]), fix_hunks, read_last))
            added = _pure_add(fixed_text, reverted, _module_name(hunk.file), read_at, index)
            if added is None:
                hunk.verdict, hunk.why = "unpinned", "preparatory, not a pure add"
                entries.append(hunk.entry())
                continue
            users = _used_by(hunk, added, fix_hunks, read_last)
            uses_fix = uses_fix or bool(users)
            covering = [user.key() for user in users if user in pinned]
            if covering:
                hunk.verdict, hunk.why, hunk.used_by = "prepared", "prepared", covering
                entries.append(hunk.entry())
                continue
            claim = _claim(git, hunk, added, commit, others, (ident, station))
            if claim is not None:
                hunk.verdict, hunk.why = "not-judged", claim
            else:
                hunk.verdict, hunk.why, hunk.used_by = "unpinned", "preparatory, uncovered", [u.key() for u in users]
            entries.append(hunk.entry())
        current = [_renamed_to(renamed, path) for path in names]
        if uses_fix or any(_names_path(locations, path) or path in fix_files for path in current):
            judged_commits.append(commit)
            verdicts.extend(entries)
    return {"base": base, "commits": judged_commits}, verdicts


def _claim(
    git: _Git,
    hunk: _Hunk,
    added: tuple[set[str], set[str]],
    commit: str,
    others: list[tuple[str, str, list[str]]],
    own: tuple[str, str],
) -> str | None:
    """``prepares <station>:<DW-id>`` when another row's fix uses a name the preparatory ``hunk`` adds and that
    row's last fix commit descends from ``commit`` (rule 6, N2), else ``None``."""
    for row, station, commits in others:
        if (row, station) == own or not git.ok("merge-base", "--is-ancestor", commit, commits[-1]):
            continue
        row_hunks = [h for c in commits for h in _commit_hunks(git, c) if h.file.endswith(".py")]
        if _used_by(hunk, added, row_hunks, _reader(git, commits[-1])):
            return f"prepares {station.removeprefix('pyforge-')}:{row}"
    return None


def _reader(git: _Git, rev: str) -> Callable[[str], str | None]:
    cache: dict[str, str | None] = {}

    def read(path: str) -> str | None:
        if path not in cache:
            cache[path] = git.show(rev, path)
        return cache[path]

    return read


def _judge_hunks(
    git: _Git,
    head: Path,
    run_node: Callable[[Path, str, str], int],
    environments: dict[str, str],
    union: str,
    last: str,
) -> list[_Hunk]:
    """Rule 5: each hunk of the fix's net change, reverted alone at the last fix commit's tree, against every node."""
    read_fixed = _reader(git, last)
    index = _class_index(git.run("ls-tree", "-r", "--name-only", last).split("\n"))
    hunks = _diff_hunks(union, last)
    judged: list[_Hunk] = []
    for hunk in hunks:
        if not hunk.file.endswith(".py"):
            hunk.verdict, hunk.why = "not-judged", "not-python"
            continue
        fixed_text = read_fixed(hunk.file)
        reverted = _reverted_text(fixed_text, hunk)
        after, before = _parse(fixed_text), _parse(reverted)
        if after is not None and before is not None and _without_docstrings(after) == _without_docstrings(before):
            hunk.verdict, hunk.why = "inert", "inert"
            continue
        undo = git.deps.process.run_bytes(
            ["git", "apply", "-R"], cwd=head, input=_hunk_patch(hunk), timeout_s=_GIT_TIMEOUT_S
        )
        if undo.returncode != 0:
            raise _Unjudged(f"the hunk {hunk.header} of {hunk.file} does not revert alone at {last[:10]}")
        try:
            deleted = _deleted({hunk.file: (fixed_text, reverted)})
            results = _run_nodes(run_node, head, environments, deleted)
        finally:
            git.run("reset", "--hard", "--quiet", cwd=head)
            git.run("clean", "-fdq", "-e", JUNIT_NAME, cwd=head)
        hunk.results = [results[node] for node in environments]
        hunk.pure = _pure_add(fixed_text, reverted, _module_name(hunk.file), read_fixed, index)
        judged.append(hunk)
    for hunk in judged:
        failing = [r for r in hunk.results if r["result"] == "fails"]
        unjudged = [r for r in hunk.results if r["result"] == "unjudged"]
        adds = (hunk.pure[0] | hunk.pure[1]) if hunk.pure is not None else set()
        if failing:
            hunk.verdict, hunk.node = "pinned", str(failing[0]["node"])
        elif (
            hunk.pure is not None
            and unjudged
            and all(r["result"] == "passes" or r["missing"] in adds for r in hunk.results)
        ):
            hunk.verdict, hunk.why = "not-judged", "name-error"
        elif not unjudged:
            hunk.verdict, hunk.why = "unpinned", "every node passes"
        else:
            hunk.verdict, hunk.why = "unpinned", "unjudged on a hunk that is not a pure add"
    pinned = [h for h in judged if h.verdict == "pinned"]
    for hunk in judged:
        if hunk.why != "name-error" or hunk.pure is None:
            continue
        users = _used_by(hunk, hunk.pure, judged, read_fixed)
        hunk.used_by = [user.key() for user in users]
        if not any(user in pinned for user in users):
            hunk.verdict, hunk.why = "unpinned", "name-error, uncovered"
    return hunks


def prove_rows(deps: ProveRowDeps, *, per_hunk: bool = False) -> dict[str, object]:
    """``steward preflight prove-rows [--per-hunk]`` (Story 157.2): every row the branch resolves ``fixed``, each by
    ``prove_row`` at its own fix commit. ``exit_code`` 0 every row proved or none resolved, 1 a row not proved and
    every row judged, 2 a row cannot be judged, no ``origin/main``, or a range that cannot be read."""
    git = _Git(deps)
    try:
        base, rows = _branch_rows(git)
    except _Unjudged as exc:
        return {
            "base": None,
            "head": None,
            "rows": [],
            "not_judged": 0,
            "exit_code": EXIT_UNJUDGED,
            "message": str(exc),
        }
    head = git.run("rev-parse", "HEAD").strip()
    # The 157.2 review, M4: every row's window reads the branch rows' fixes, found here once, never once per row.
    others = _row_fixes(git, rows) if per_hunk else None
    reports = [prove_row(deps, ident, station=station, per_hunk=per_hunk, others=others) for ident, station in rows]
    codes = {report.exit_code for report in reports}
    code = EXIT_UNJUDGED if EXIT_UNJUDGED in codes else (EXIT_NOT_PROVED if EXIT_NOT_PROVED in codes else EXIT_PROVED)
    return {
        "base": base,
        "head": head,
        "rows": [report.payload() for report in reports],
        "not_judged": sum(report.not_judged for report in reports),
        "exit_code": code,
        "message": f"{len(reports)} fixed row(s) in {base[:10]}..{head[:10]}; exit {code}",
    }


def branch_environments(root: Path) -> list[str]:
    """The station environments the branch's fixed rows run in (Story 157.2): the full preflight installs them
    before any lane starts. A range that cannot be read names none (the lane then says why)."""
    git = _Git(ProveRowDeps(root=root))
    try:
        _base, rows = _branch_rows(git)
    except _Unjudged:
        return []
    return sorted({station for _ident, station in rows})


def render_rows(report: dict[str, object], *, as_json: bool) -> str:
    """``prove-rows``'s report: one JSON document, or a line per row with every ``inert`` and ``not-judged`` hunk
    listed by path with its ``why`` (ruling D41) and the ``not-judged`` total."""
    if as_json:
        return json.dumps(report, indent=2)
    lines = [str(report.get("message", ""))]
    for row in report.get("rows", []):  # type: ignore[attr-defined]
        lines.append(f"  {row['row']} ({row['station']}): exit {row['exit_code']} -- {row['message']}")
        for hunk in row.get("hunks", []):
            if hunk.get("verdict") in ("inert", "not-judged"):
                lines.append(f"    {hunk['verdict']}: {hunk['file']} {hunk['header']} ({hunk.get('why')})")
    lines.append(f"  not-judged hunks: {report.get('not_judged', 0)}")
    return "\n".join(lines)


def write_rows_report(root: Path, report: dict[str, object], environ: dict[str, str] | None = None) -> Path | None:
    """Under a preflight run (``PYFORGE_PREFLIGHT_RUN_ID``), the report also lands at
    ``.steward/preflight/prove-rows/<run_id>.json``, outside the scratch root, for the receipt (Story 157.2)."""
    run_id = (os.environ if environ is None else environ).get("PYFORGE_PREFLIGHT_RUN_ID", "")
    if not re.fullmatch(r"[A-Za-z0-9._-]+", run_id or ""):
        return None
    path = root / ".steward" / "preflight" / "prove-rows" / f"{run_id}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return path


def _verdict(code: int) -> str:
    if code == 0:
        return "passes"
    if code in (1, 2):  # a failed test, or one that cannot even be collected without the fix
        return "fails"
    if code == 5:
        return "not collected"
    raise _Unjudged(f"pytest exited {code} (an internal or usage error)")


def prove_row(
    deps: ProveRowDeps,
    ident: str,
    *,
    station: str | None = None,
    per_hunk: bool = False,
    others: list[tuple[str, str, list[str]]] | None = None,
) -> Report:
    from . import preflight  # noqa: PLC0415 -- the scratch root's on-disk rule (Story 155.2); a heavy module

    git = _Git(deps)
    run_node = deps.run_node or _production_runner(deps.root)
    env_ready = deps.env_ready or _production_env_ready(deps.root)
    worktrees: list[Path] = []
    scratch: Path | None = None
    # Every field is named here, the defaulted ones too, so a Report without them fails loudly (a TypeError at once),
    # never silently (the per-hunk proof reverts a field's hunk alone; commit A's review, L6).
    report = Report(
        row=ident, exit_code=EXIT_UNJUDGED, message="", environment="", per_hunk=per_hunk, nodes=[], hunks=[],
        not_judged=0, window={}, fix_commits=[],
    )  # fmt: skip
    try:
        ledger, station, span = _find_row(git, ident, station)
        report.station = station
        line = _fix_line(ident, span)
        report.commit = commit = _fix_commit(git, ledger, ident, line)
        # Rule 3 (Story 157.1; D64): the row's fix-writing commits, judged at the newest one's tree.
        report.fix_commits = fix_commits = _fix_commits(git, ledger, ident, commit)
        last = fix_commits[-1]
        named = [m.group(1) for m in _NODE_RE.finditer(line)]
        if not named:
            raise _Unjudged(f"{ident}'s fixed line names no test node in backticks")
        nodes = list(dict.fromkeys(_resolve_node(git, station, node, ident, last) for node in named))
        report.node = node = nodes[0]
        report.nodes = nodes if per_hunk else []
        # Rule 2 (Story 157.1): a node outside the station's package is the root's, run in pyforge-guild.
        node_file, environment = _node_file(git, station, node, last)
        report.environment = environment
        environments: dict[str, str] = {}
        for each in nodes:
            each_file, environments[each] = _node_file(git, station, each, last)
            if not _defines_node(git.show("HEAD", each_file) or "", each):
                raise _Unjudged(f"{ident}: HEAD no longer has the node {each}, so its proof stands for nothing")
        for needed in dict.fromkeys(environments.values()):
            if not env_ready(needed):
                raise _Unjudged(
                    f"{ident}: the {needed} environment cannot run here (`pixi install --frozen -e {needed}`)"
                )
        reverted = sorted({f for c in fix_commits for f in _code_files(git, c)})
        if not reverted:
            raise _Unjudged(f"{ident}: commit {commit[:10]} changed only tests and planning files, nothing to revert")

        scratch = preflight._mk_scratch_root(deps.scratch_parent)
        head = scratch / "head"
        git.run("worktree", "add", "--detach", "--quiet", str(head), last)
        worktrees.append(head)
        for writer in reversed(fix_commits):
            files = _code_files(git, writer)
            if not files:
                continue
            patch = deps.process.run_bytes(
                ["git", "diff", "--binary", "--full-index", f"{writer}^", writer, "--", *files],
                cwd=deps.root,
                timeout_s=_GIT_TIMEOUT_S,
            )
            if patch.returncode != 0 or not patch.stdout:
                raise _Unjudged(f"{ident}: the diff of {writer[:10]} could not be read")
            # `--index` keeps the index on the reverted tree, so a later three-way revert can read it.
            undo = deps.process.run_bytes(
                ["git", "apply", "-R", "--index"], cwd=head, input=patch.stdout, timeout_s=_GIT_TIMEOUT_S
            )
            stuck = _STUCK_RE.findall(undo.stderr.decode(errors="replace"))
            if undo.returncode != 0:
                # A later commit changed only the hunks' context (an integration merge between a fix and its
                # follow-up): a three-way revert, as `git revert` makes, still reverses exactly these lines (D66).
                undo = deps.process.run_bytes(
                    ["git", "apply", "-R", "--3way"], cwd=head, input=patch.stdout, timeout_s=_GIT_TIMEOUT_S
                )
            if undo.returncode != 0:
                raise _Unjudged(
                    f"{ident}: the hunks of {writer[:10]} do not revert at {last[:10]} (the fix's own tree)"
                    + (f": {', '.join(stuck)}" if stuck else "")
                )
        # The fix's net change, reverted tree to last fix commit (D64): `--per-hunk` reverts its hunks one by one.
        # The reverts updated the index; a file a revert deleted is no pathspec `git add` takes.
        remaining = [f for f in reverted if (head / f).exists()]
        if remaining:
            git.run("add", "-A", "--", *remaining, cwd=head)
        union = git.run(
            # `-R` swaps the side labels, so the prefixes are swapped too: the patch reads `a/` (reverted) to `b/`.
            "diff", "--cached", "-R", "--src-prefix=b/", "--dst-prefix=a/", "-U3", "--no-renames", "--no-color", "--",
            *reverted, cwd=head,
        )  # fmt: skip
        fixed_files = {
            f: (git.show(last, f), (head / f).read_text(encoding="utf-8") if (head / f).is_file() else None)
            for f in reverted
            if f.endswith(".py")
        }
        without = _run_nodes(run_node, head, {node: environment}, _deleted(fixed_files))[node]
        if without["result"] == "unjudged":
            raise _Unjudged(
                f"{ident}: without its fix {node} only errors on the missing name {without['missing']!r}, which "
                "proves nothing; reach the code through an entry point that exists without the fix"
            )
        report.halves["without-fix"] = str(without["result"])
        git.run("reset", "--hard", "--quiet", cwd=head)
        git.run("clean", "-fdq", "-e", JUNIT_NAME, cwd=head)
        # The 157.2 review, H3: under --per-hunk every node must pass at the fixed tree, or a node that fails there
        # for any reason would pin every hunk.
        checked = nodes if per_hunk else [node]
        results = _run_nodes(run_node, head, {each: environments[each] for each in checked}, (set(), set(), set()))
        failing = [each for each in checked if results[each]["result"] != "passes"]
        report.halves["with-fix"] = "fails" if failing else "passes"

        main = "refs/remotes/origin/main"
        if not git.ok("rev-parse", "--verify", "--quiet", main):
            raise _Unjudged(f"{main} does not resolve, so the origin-main half cannot run")
        if not git.ok("merge-base", "--is-ancestor", commit, main):
            # Rule 1 (Story 157.1): the half runs only for a node origin/main defines; a new test, even in a file
            # origin/main has, is `absent` there, which counts as not passing.
            on_main = git.show(main, node_file)
            if on_main is not None and _defines_node(on_main, node):
                base = scratch / "origin-main"
                git.run("worktree", "add", "--detach", "--quiet", str(base), main)
                worktrees.append(base)
                report.halves["origin-main"] = _verdict(run_node(base, environment, node))
            else:
                report.halves["origin-main"] = "absent"

        for half, bad, said in (
            ("without-fix", "passes", "passes without its fix"),
            ("with-fix", "fails", "fails with its fix"),
            ("origin-main", "passes", "already passes on origin/main"),
        ):
            if report.halves.get(half) == bad:
                report.exit_code, report.failed_half = EXIT_NOT_PROVED, half
                who = failing[0] if half == "with-fix" else node
                report.message = f"{ident} is not proved: {who} {said} (commit {commit[:10]}, {station})"
                return report
        if per_hunk:
            hunks = _judge_hunks(git, head, run_node, environments, union, last)
            window, prepared = _judge_window(git, ident, station, span, fix_commits, hunks, others)
            report.window = window
            report.hunks = [h.entry() for h in hunks] + prepared
            report.not_judged = sum(1 for h in report.hunks if h["verdict"] == "not-judged")
            bad_hunks = [h for h in report.hunks if h["verdict"] == "unpinned"]
            if bad_hunks:
                first = bad_hunks[0]
                report.exit_code, report.failed_half = EXIT_NOT_PROVED, "hunk"
                report.message = (
                    f"{ident} is not proved hunk by hunk: {first['file']} {first['header']} of "
                    f"{str(first['commit'])[:10]} is unpinned ({first['why']})"
                )
                return report
        report.exit_code = EXIT_PROVED
        report.message = (
            f"{ident} is proved: {node} fails without commit {commit[:10]}'s fix and passes with it ({station})"
        )
        return report
    except _Unjudged as exc:
        report.exit_code, report.message = EXIT_UNJUDGED, f"{ident} cannot be judged: {exc}"
        return report
    finally:
        for worktree in reversed(worktrees):
            git.ok("worktree", "remove", "--force", str(worktree))
        if worktrees:
            git.ok("worktree", "prune")
        if scratch is not None:
            preflight._remove_scratch(scratch)


def render(report: Report, *, as_json: bool) -> str:
    if as_json:
        return json.dumps(report.payload(), indent=2)
    lines = [report.message]
    for half, verdict in report.halves.items():
        lines.append(f"  {half}: {verdict}")
    for hunk in report.hunks:
        if hunk.get("verdict") in ("inert", "not-judged"):
            lines.append(f"  {hunk['verdict']}: {hunk['file']} {hunk['header']} ({hunk.get('why')})")
    return "\n".join(lines)
