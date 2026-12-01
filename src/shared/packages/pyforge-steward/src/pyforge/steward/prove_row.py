"""``steward preflight prove-row <DW-id>`` -- a fixed row's test fails without its fix (spec-pyforge-steward CAP-186,
Story 156.1).

The burn-down of PR #2460 closed about 40 rows whose tests pass with the fix reverted, and its 708 shell calls hold no
fail-first run. This verb is the fail-first proof, one row at a time, for the burn-down how-to and the reviewer
(ruling D14). It needs the row's station environment, so it is a command, not a CI detector.

**The row.** The ``DW-<id>`` heading in a project's tracked ``deferred-work-ledger.md`` at ``HEAD``; its station is the
project (``pyforge-<station>``). Its latest ``fixed`` resolution line names the test node in backticks (the form
spec-pyforge-doctor:CAP-29 requires): ``tests/x.py::test_y``, ``x.py::test_y``, ``::test_y`` or a bare ``test_y``. A
path is read relative to the station's package, else the repository root; a bare name, or a file named only by its
basename, is looked up among the station's test files.

**The fix commit.** The commit in ``HEAD``'s history that wrote that line, when it changed a file outside the tests and
the planning files; else a commit the line names by SHA that did (the rule doctor's ``hunk-survival`` uses to judge a
row, spec-pyforge-doctor:CAP-102, read here with plain git: steward imports no other station). The hunks reverted are
that commit's changes to files outside the tests (a ``tests/`` directory, a ``test_*.py``) and the planning files (any
``deferred-work-ledger.md``, ``_bmad-output/**/planning-artifacts/**``, ``docs/dreams/``, the spec-surface stamp file).

**The proof.** In a detached scratch worktree of ``HEAD`` under the preflight scratch root (on disk, Story 155.2): the
hunks are reverted and the node runs (it must fail), then restored and the node runs again (it must pass). When the
fix commit is not already on ``origin/main``, the node runs in a second detached worktree of ``origin/main`` too (it
must not pass), but only when ``origin/main``'s copy of the node's file defines the node's test function, and its
class for a ``Class::test_x`` node; a node it lacks, a new test in an existing file included, reads ``absent`` there
and counts as not passing (Story 157.1, rule 1). The node runs in its station's environment
(``pixi run --manifest-path <root>/pixi.toml --as-is -e pyforge-<station> python -m pytest <node>``, from the
worktree's station package, the worktree's package sources first on ``PYTHONPATH`` so the code under test is the
worktree's). A node whose file is tracked under the repository's root outside ``src/shared/packages/`` (the session
hook's ``tests/scripts/`` tests) runs from the worktree's root in ``pyforge-guild`` instead, and the report's
``environment`` names the environment it ran in (Story 157.1, rule 2). ``--as-is`` installs nothing: an environment that is not materialized cannot run, and the row cannot be
judged.

**Exits.** ``0`` the row is proved; ``1`` it is not, naming the half that failed (``without-fix``: the test passes
without the fix; ``with-fix``: it fails with it; ``origin-main``: it passes on ``origin/main``); ``2`` the row cannot be
judged (no such row, no ``fixed`` line, no test node, no fix commit, hunks that do not revert at ``HEAD``, a node
pytest cannot collect, or an environment that cannot run). It writes no ledger row and no file outside its scratch,
creates no branch, and removes every scratch worktree and its admin entry on every exit.
"""

from __future__ import annotations

import json
import os
import re
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath

from pyforge.core.errors import PyforgeError
from pyforge.core.process import PosixProcess, ProcessError

from .root_layout import STATION_PACKAGES, STATION_PACKAGES_DIR

EXIT_PROVED = 0
EXIT_NOT_PROVED = 1
#: A row prove-row cannot judge (CAP-186's own exit 2).
EXIT_UNJUDGED = 2

_GIT_TIMEOUT_S = 120.0
_TEST_TIMEOUT_S = 1800.0
_LEDGER_RE = re.compile(
    r"^_bmad-output/projects/(pyforge-[a-z][a-z0-9-]*)/planning-artifacts/deferred-work-ledger\.md$"
)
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
    #: ``(worktree, station package name, node) -> pytest's exit code``.
    run_node: Callable[[Path, str, str], int] | None = None
    #: ``station package name -> can its environment run here``.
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
        }


class _Unjudged(PyforgeError, Exception):
    """The row cannot be judged: exit 2, with the reason."""


def _is_planning(path: str) -> bool:
    parts = PurePosixPath(path).parts
    if path in _PLANNING_FILES or (parts and parts[-1] == "deferred-work-ledger.md") or parts[:2] == ("docs", "dreams"):
        return True
    return bool(parts) and parts[0] == "_bmad-output" and "planning-artifacts" in parts[1:-1]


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
        return [p for p in out.split("\0") if p and not _is_planning(p)]


def _find_row(git: _Git, ident: str, station: str | None) -> tuple[str, str, str]:
    """``(ledger path, station package, the row's text)`` at ``HEAD``. Row ids repeat across stations' ledgers, so
    ``station`` (``pyforge-<station>`` or ``<station>``) narrows them; without it, the one row with a ``fixed`` line
    is taken, and more than one is ambiguous."""
    listing = git.run("ls-tree", "-r", "--name-only", "HEAD", "--", "_bmad-output/projects")
    wanted = None if station is None else (station if station.startswith("pyforge-") else f"pyforge-{station}")
    found: list[tuple[str, str, str]] = []
    for ledger in sorted(listing.split("\n")):
        match = _LEDGER_RE.match(ledger)
        if not match or (wanted is not None and match.group(1) != wanted):
            continue
        span = _row_span(git.show("HEAD", ledger) or "", ident)
        if span is not None:
            found.append((ledger, match.group(1), span))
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
    the 2026-11-29 audit did to add evidence, is passed over), else a commit the current line names by SHA that
    changed such a file."""
    for commit in git.run("log", "--format=%H", "HEAD", "--", ledger).split():
        after = _fixed_values(_row_span(git.show(commit, ledger) or "", ident) or "")
        if not after:
            continue
        before = set(_fixed_values(_row_span(git.show(f"{commit}^", ledger) or "", ident) or ""))
        if any(value not in before for value in after) and git.fix_files(commit):
            return commit
    for sha in _SHA_RE.findall(line):
        full = git.run("rev-parse", "--verify", "--quiet", f"{sha}^{{commit}}", check=False).strip()
        if full and git.ok("merge-base", "--is-ancestor", full, "HEAD") and git.fix_files(full):
            return full
    raise _Unjudged(
        f"{ident}: no resolving commit -- every commit that wrote a fixed line for it changed only tests or "
        "planning files, and the line names no commit that changed anything else"
    )


def _resolve_node(git: _Git, station: str, line: str, ident: str) -> str:
    """The node as pytest takes it from the station package's directory; or, for a file tracked under the
    repository's root outside the station packages, as pytest takes it from the root (Story 157.1, rule 2)."""
    match = _NODE_RE.search(line)
    if match is None:
        raise _Unjudged(f"{ident}'s fixed line names no test node in backticks")
    node = match.group(1)
    package = f"{STATION_PACKAGES}/{station}"
    tracked = [p for p in git.run("ls-tree", "-r", "--name-only", "HEAD", "--", package).split("\n") if p]
    tests = [p for p in tracked if _is_test_path(p) and p.endswith(".py")]
    path, sep, name = node.partition("::")
    if not sep:
        name, path = node, ""
    if path:
        for candidate in (f"{package}/{path}", path):
            if candidate in tracked or candidate in tests:
                return f"{PurePosixPath(candidate).relative_to(package)}::{name}"
        if (
            not path.startswith(f"{STATION_PACKAGES}/")
            and git.run("ls-tree", "--name-only", "HEAD", "--", path).strip()
        ):
            return f"{path}::{name}"
        by_name = [p for p in tests if PurePosixPath(p).name == PurePosixPath(path).name]
        if len(by_name) == 1:
            return f"{PurePosixPath(by_name[0]).relative_to(package)}::{name}"
        raise _Unjudged(f"{ident}: the test file {path!r} is not one of {station}'s tracked test files")
    test_name = name.split("::")[-1].split("[")[0]
    defining = [
        p
        for p in tests
        if re.search(rf"^\s*(?:async\s+)?def {re.escape(test_name)}\b", git.show("HEAD", p) or "", re.M)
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
        argv = [
            "pixi", "run", "--manifest-path", str(root / "pixi.toml"), "--as-is", "-e", station,
            "python", "-m", "pytest", node, "-q", "-p", "no:cacheprovider",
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


def _verdict(code: int) -> str:
    if code == 0:
        return "passes"
    if code in (1, 2):  # a failed test, or one that cannot even be collected without the fix
        return "fails"
    if code == 5:
        return "not collected"
    raise _Unjudged(f"pytest exited {code} (an internal or usage error)")


def prove_row(deps: ProveRowDeps, ident: str, *, station: str | None = None) -> Report:
    from . import preflight  # noqa: PLC0415 -- the scratch root's on-disk rule (Story 155.2); a heavy module

    git = _Git(deps)
    run_node = deps.run_node or _production_runner(deps.root)
    env_ready = deps.env_ready or _production_env_ready(deps.root)
    worktrees: list[Path] = []
    scratch: Path | None = None
    report = Report(row=ident, exit_code=EXIT_UNJUDGED, message="", environment="")
    try:
        ledger, station, span = _find_row(git, ident, station)
        report.station = station
        line = _fix_line(ident, span)
        report.commit = commit = _fix_commit(git, ledger, ident, line)
        report.node = node = _resolve_node(git, station, line, ident)
        # Rule 2 (Story 157.1): a node outside the station's package is the root's, run in pyforge-guild.
        in_package = git.ok("cat-file", "-e", f"HEAD:{STATION_PACKAGES}/{station}/{node.split('::', 1)[0]}")
        report.environment = environment = station if in_package else "pyforge-guild"
        if not env_ready(environment):
            raise _Unjudged(
                f"{ident}: the {environment} environment cannot run here (`pixi install --frozen -e {environment}`)"
            )
        reverted = [f for f in git.fix_files(commit) if not _is_test_path(f)]
        if not reverted:
            raise _Unjudged(f"{ident}: commit {commit[:10]} changed only tests and planning files, nothing to revert")

        scratch = preflight._mk_scratch_root(deps.scratch_parent)
        head = scratch / "head"
        git.run("worktree", "add", "--detach", "--quiet", str(head), "HEAD")
        worktrees.append(head)
        patch = deps.process.run_bytes(
            ["git", "diff", "--binary", f"{commit}^", commit, "--", *reverted], cwd=deps.root, timeout_s=_GIT_TIMEOUT_S
        )
        if patch.returncode != 0 or not patch.stdout:
            raise _Unjudged(f"{ident}: the diff of {commit[:10]} could not be read")
        undo = deps.process.run_bytes(["git", "apply", "-R"], cwd=head, input=patch.stdout, timeout_s=_GIT_TIMEOUT_S)
        if undo.returncode != 0:
            raise _Unjudged(f"{ident}: the hunks of {commit[:10]} do not revert at HEAD (a later commit moved them)")
        report.halves["without-fix"] = _verdict(run_node(head, environment, node))
        redo = deps.process.run_bytes(["git", "apply"], cwd=head, input=patch.stdout, timeout_s=_GIT_TIMEOUT_S)
        if redo.returncode != 0:
            raise _Unjudged(f"{ident}: the hunks of {commit[:10]} did not re-apply in the scratch worktree")
        report.halves["with-fix"] = _verdict(run_node(head, environment, node))
        if report.halves["without-fix"] == "not collected" or report.halves["with-fix"] == "not collected":
            raise _Unjudged(f"{ident}: pytest collected no test for {node}")

        node_path = node.split("::", 1)[0]
        node_file = node_path if environment != station else f"{STATION_PACKAGES}/{station}/{node_path}"
        main = "refs/remotes/origin/main"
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
                report.message = f"{ident} is not proved: {node} {said} (commit {commit[:10]}, {station})"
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
    return "\n".join(lines)
