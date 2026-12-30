"""Unit tests for ``marshal factory dispatch`` (Story 22.1)."""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import TYPE_CHECKING

import pytest
from pyforge.core import planning_store
from pyforge.core.process import ProcessError, ProcessResult
from pyforge.testing_kit.ticket_store import Entry, Epic, Initiative, Plan, build_store
from scope_triangle import point_scope_triangle
from test_dispatch_fleet import FakeHarness, ticket_feed_from
from ticket_dispatch_fixture import answer_tickets, copy_store_into_worktree, seed_ticket

from pyforge.marshal.adapters.fs_local import FsError
from pyforge.marshal.adapters.vcs_git import VcsCommandError
from pyforge.marshal.cli import dispatch as dispatch_module
from pyforge.marshal.cli.dispatch import (
    _surface_session_precondition_findings,
    dispatch_once,
    resolve_max_parallel,
    run_dispatch,
)
from pyforge.marshal.core import dispatch as dispatch_core
from pyforge.marshal.core import policy
from pyforge.marshal.core.dispatch_completion import DispatchSessionVerdict
from pyforge.marshal.core.dispatch_harness_done import FollowupReview, parse_spec_status
from pyforge.marshal.core.dispatch_landing import DispatchLandingVerdict
from pyforge.marshal.core.model import Severity
from pyforge.marshal.core.refs import ORIGIN_MAIN
from pyforge.marshal.core.status import FleetHomeFacts, build_fleet_row
from pyforge.marshal.core.verdict import EXIT_OK
from pyforge.marshal.ports.build_harness import (
    DispatchLaunchResult,
    HarnessCandidateSkip,
    HarnessResolution,
)
from pyforge.marshal.ports.fs import AdvisoryLock

if TYPE_CHECKING:
    # Story 136.2 (ruling D79): imported at call time in the tests, so a run before it fails those tests only.
    from pyforge.marshal.ports.build_harness import HookListingResult

# Story 116.2 (MARSHL-CAP-305): a path literal that names a tracked file is joined from its
# segments, so steward's trigger-map derivation does not read it as a file this suite opens -- each is a
# fixture path or a value the code under test names, never a read of the tracked tree.


def _init_git_repo(path: Path, *, scope_slug: str | None = None) -> None:
    subprocess.run(["git", "init"], cwd=path, check=True, capture_output=True)
    subprocess.run(
        ["git", "config", "user.email", "dispatch@test"],
        cwd=path,
        check=True,
        capture_output=True,
    )
    subprocess.run(
        ["git", "config", "user.name", "dispatch"],
        cwd=path,
        check=True,
        capture_output=True,
    )
    if scope_slug is not None:
        point_scope_triangle(path, scope_slug)
        os.environ["BMAD_ACTIVE_PROJECT"] = scope_slug


class FakeFs:
    def __init__(self) -> None:
        self.dirs: set[Path] = set()
        self.files: dict[Path, str] = {}
        self.appended: list[tuple[Path, str, bool]] = []
        self.repointed: list[tuple[Path, Path]] = []

    def is_dir(self, path: Path) -> bool:
        return path in self.dirs

    def ensure_dir(self, path: Path) -> None:
        self.dirs.add(path)

    def create_dir_exclusive(self, path: Path) -> None:
        self.dirs.add(path)

    def append_line(self, path: Path, line: str, *, fsync: bool) -> None:
        self.appended.append((path, line, fsync))

    def write_text_atomic(self, path: Path, content: str) -> None:
        self.files[path] = content
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    def read_text(self, path: Path) -> str | None:
        if path in self.files:
            return self.files[path]
        try:
            return path.read_text(encoding="utf-8")
        except OSError:
            return None

    def read_symlink_target(self, path: Path) -> Path | None:
        if not path.is_symlink():
            return None
        return path.readlink()

    def repoint_symlink_atomic(self, path: Path, target: Path) -> None:
        if not path.is_symlink() and path.exists():
            raise FsError(f"{path} is a real file/directory, not a symlink -- refusing to replace it")
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.is_symlink() or path.exists():
            path.unlink()
        path.symlink_to(target)
        self.repointed.append((path, target))

    def exists(self, path: Path) -> bool:
        return path.exists()

    def acquire_advisory_lock(self, path: Path, *, timeout_s: float) -> AdvisoryLock:
        # Story 22.11: `dispatch --stories` delegates to `run_fleet_drain`,
        # which acquires the fleet-wide cycle lock -- a no-op fake, matching
        # `test_dispatch_fleet.py`'s own `FakeFs`.
        return AdvisoryLock(path=path.with_suffix(path.suffix + ".lock"), handle=None)

    def release_advisory_lock(self, lock: AdvisoryLock) -> None:
        pass


class FakeVcs:
    def __init__(self, repo_root: Path) -> None:
        self.repo_root = repo_root
        self.added: list[tuple[Path, Path, str, str]] = []
        # Story 22.9: which branches git already has, and where each is
        # checked out -- the two facts branch resolution reads.
        self.branches: set[str] = set()
        self.worktrees: dict[str, Path] = {}
        self.blame_lines: dict[int, tuple[str, int]] = {}

    def repo_common_root(self, _cwd: Path) -> Path:
        return self.repo_root

    def branch_exists(self, _repo_root: Path, branch: str) -> bool:
        return branch in self.branches or branch in self.worktrees

    def worktree_path_for_branch(self, _repo_root: Path, branch: str) -> Path | None:
        return self.worktrees.get(branch)

    def add_worktree(self, repo_root: Path, home: Path, branch: str, *, base: str) -> None:
        self.added.append((repo_root, home, branch, base))
        self.worktrees[branch] = home
        home.mkdir(parents=True, exist_ok=True)
        copy_store_into_worktree(repo_root, home)

    def worktree_head_sha(self, _worktree: Path) -> str:
        return "baseline0001"

    def changed_files(self, _repo_root: Path, _worktree_path: Path, *, base: str) -> tuple[str, ...]:
        return ()

    def worktree_unified_patch(self, _worktree_path: Path, *, baseline_sha: str) -> str:
        return ""

    # Story 51.9: simulate a clean, unmoved local `main` by default, so the
    # campaign's ledger reads keep going through the local `HarnessPort`
    # read unchanged for every pre-existing test in this file.
    def has_uncommitted_changes(self, _worktree_path: Path) -> bool:
        return False

    def resolve_ref(self, _repo_root: Path, _ref: str) -> str:
        return self.worktree_head_sha(_repo_root)

    def merge_base(self, _repo_root: Path, a: str, b: str) -> str:
        return a

    def fetch(self, _repo_root: Path, _remote: str, _ref: str) -> None:
        return None

    def line_blame_facts(
        self,
        *,
        repo_root: Path,
        path: str,
        worktree: Path | None = None,
        ref: str | None = None,
    ) -> dict[int, tuple[str, int]]:
        _ = (repo_root, path, worktree, ref)
        return dict(self.blame_lines)


class FakeBuildHarness:
    def __init__(self, *, present: bool = True, pid: int = 4242) -> None:
        self.present = present
        self.pid = pid
        self.calls: list[dict[str, object]] = []
        self.preference_seen: tuple[str, ...] | None = None

    def binary_present(self, preference=(), repo_root=None) -> HarnessResolution:
        self.preference_seen = tuple(preference)
        if not self.present:
            return HarnessResolution(
                profile=None,
                skipped=tuple(
                    HarnessCandidateSkip(profile=name, reason=f"binary {name!r} not found on PATH")
                    for name in preference
                ),
            )
        chosen = next(iter(preference), "claude")
        return HarnessResolution(profile=chosen, binary_path=f"/usr/bin/{chosen}")

    def dispatch(self, worktree: Path, **kwargs) -> DispatchLaunchResult:
        self.calls.append({"worktree": worktree, **kwargs})
        resolution = kwargs.get("resolution")
        return DispatchLaunchResult(
            pid=self.pid,
            command=("fake-harness",),
            model=kwargs.get("model"),
            budget_env=dict(kwargs.get("budget_env") or {}),
            profile=resolution.profile if resolution is not None else None,
        )


class FakeProcess:
    def __init__(self, *, alive: bool = True, session_check_returncode: int = 0) -> None:
        self.alive = alive
        # Story 63.4: dispatch_once shells `steward session check --json`
        # right after repo_root resolves. Default 0 ("ok") keeps every
        # pre-existing fixture behaviour byte-identical -- no unexpected
        # MRS-DISP-049 finding unless a test opts in.
        self.session_check_returncode = session_check_returncode
        self.run_calls: list[list[str]] = []

    def is_alive(self, _pid: int) -> bool:
        return self.alive

    def process_start_time(self, _pid: int) -> float | None:
        return None

    def spawn_detached(self, argv, *, cwd: Path, log_path: Path) -> int:
        return 4243

    def run(self, argv, *, cwd: Path, timeout_s: float | None = None) -> ProcessResult:
        self.run_calls.append(list(argv))
        answered = answer_tickets(list(argv), cwd)
        if answered is not None:
            return answered
        return ProcessResult(returncode=self.session_check_returncode, stdout="", stderr="")


def test_surface_session_precondition_findings_ok_returns_none(tmp_path: Path) -> None:
    process = FakeProcess(session_check_returncode=0)
    finding = _surface_session_precondition_findings(process=process, repo_root=tmp_path)
    assert finding is None
    assert process.run_calls == [
        ["pixi", "run", "--frozen", "-e", "pyforge-guild", "steward", "session", "check", "--json"]
    ]


def test_surface_session_precondition_findings_names_non_ok_findings(tmp_path: Path) -> None:
    """The stdout path: a report on stdout is read from there. Steward itself prints a
    failing report to stderr; the stderr tests below cover that real shape (Story 79.1)."""

    class Proc:
        def run(self, argv, *, cwd: Path, timeout_s: float | None = None) -> ProcessResult:
            payload = json.dumps(
                {
                    "ok": False,
                    "findings": [
                        {"name": "gh-auth", "ok": False},
                        {"name": "pixi-guild", "ok": True},
                    ],
                }
            )
            return ProcessResult(returncode=1, stdout=payload, stderr="")

    finding = _surface_session_precondition_findings(process=Proc(), repo_root=tmp_path)
    assert finding is not None
    assert finding.code == "MRS-DISP-049"
    assert finding.severity is Severity.WARN
    assert "gh-auth" in finding.message
    assert "pixi-guild" not in finding.message


def test_surface_session_precondition_findings_unparseable_output_uses_tail(tmp_path: Path) -> None:
    class Proc:
        def run(self, argv, *, cwd: Path, timeout_s: float | None = None) -> ProcessResult:
            return ProcessResult(returncode=1, stdout="not json", stderr="traceback\nlast line")

    finding = _surface_session_precondition_findings(process=Proc(), repo_root=tmp_path)
    assert finding is not None
    assert finding.code == "MRS-DISP-049"
    assert "last line" in finding.message


def test_surface_session_precondition_findings_process_error_warns(tmp_path: Path) -> None:
    class Proc:
        def run(self, argv, *, cwd: Path, timeout_s: float | None = None) -> ProcessResult:
            raise ProcessError("steward is not on PATH")

    finding = _surface_session_precondition_findings(process=Proc(), repo_root=tmp_path)
    assert finding is not None
    assert finding.code == "MRS-DISP-049"
    assert finding.severity is Severity.WARN
    assert "could not run" in finding.message


def _steward_failing_report_on_stderr(*non_ok: str) -> ProcessResult:
    """``steward session check --json``'s real non-ok output: steward prints a failed
    duty's report to stderr (its ``cli.py::main``), indented, with stdout empty. Story
    79.1: the fakes above put it on stdout, so the tests passed while every real
    dispatch read the last stderr line, ``}``."""
    findings = [{"name": name, "ok": False, "detail": "broken", "remedy": "fix"} for name in non_ok]
    findings.append({"name": "pixi-guild", "ok": True, "detail": "fine", "remedy": None})
    report = json.dumps({"ok": False, "findings": findings}, indent=2)
    return ProcessResult(returncode=1, stdout="", stderr=report + "\n")


def _steward_stale_codegraph_report_on_stderr() -> ProcessResult:
    """Story 83.6: steward's shape when only the codegraph index is stale."""
    findings = [
        {"name": "token-kit", "ok": False, "detail": "codegraph-index: stale", "remedy": "marshal seed kit"},
        {
            "name": "codegraph-index",
            "ok": False,
            "detail": "codegraph-index: stale -- predates HEAD",
            "remedy": "marshal seed kit",
        },
        {"name": "pixi-guild", "ok": True, "detail": "fine", "remedy": None},
    ]
    report = json.dumps({"ok": False, "findings": findings}, indent=2)
    return ProcessResult(returncode=1, stdout="", stderr=report + "\n")


def test_surface_session_precondition_findings_reads_the_report_from_stderr(tmp_path: Path) -> None:
    class Proc:
        def run(self, argv, *, cwd: Path, timeout_s: float | None = None) -> ProcessResult:
            return _steward_failing_report_on_stderr("token-kit", "codegraph-index")

    finding = _surface_session_precondition_findings(process=Proc(), repo_root=tmp_path)
    assert finding is not None
    assert finding.code == "MRS-DISP-049"
    assert finding.message.endswith("non-ok findings: token-kit, codegraph-index")
    assert "pixi-guild" not in finding.message


@pytest.mark.parametrize(
    ("before", "after"),
    [
        ("UserWarning: something deprecated\n", ""),
        ("", "WARN trailing line\n"),
        ("warning one\nwarning two\n", "trailer\n"),
        ('{"level": "warning", "msg": "a JSON log line"}\n', ""),
    ],
)
def test_surface_session_precondition_findings_finds_the_report_among_other_lines(
    tmp_path: Path, before: str, after: str
) -> None:
    """Review finding (Story 79.1): a warning printed before the report, or a line after
    it, must not bring back the bare ``}`` detail."""
    report = _steward_failing_report_on_stderr("gh-auth")

    class Proc:
        def run(self, argv, *, cwd: Path, timeout_s: float | None = None) -> ProcessResult:
            return ProcessResult(returncode=1, stdout="", stderr=before + report.stderr + after)

    finding = _surface_session_precondition_findings(process=Proc(), repo_root=tmp_path)
    assert finding is not None
    assert finding.message.endswith("non-ok findings: gh-auth")


def test_surface_session_precondition_findings_prefers_a_stdout_report(tmp_path: Path) -> None:
    class Proc:
        def run(self, argv, *, cwd: Path, timeout_s: float | None = None) -> ProcessResult:
            stdout = json.dumps({"ok": False, "findings": [{"name": "gh-auth", "ok": False}]})
            stderr = json.dumps({"ok": False, "findings": [{"name": "tier3-feed", "ok": False}]})
            return ProcessResult(returncode=1, stdout=stdout, stderr=stderr)

    finding = _surface_session_precondition_findings(process=Proc(), repo_root=tmp_path)
    assert finding is not None
    assert "gh-auth" in finding.message
    assert "tier3-feed" not in finding.message


def test_surface_session_precondition_resyncs_stale_codegraph_then_clears_warn(tmp_path: Path) -> None:
    """Story 83.6 AC1: stale-only session check triggers resync and a clean re-check."""
    resync_calls: list[tuple[Path, bool]] = []

    def index_builder(root: Path, *, stale: bool, process=None) -> str | None:
        resync_calls.append((root, stale))
        assert stale is True
        return None

    class Proc:
        def __init__(self) -> None:
            self.checks = 0

        def run(self, argv, *, cwd: Path, timeout_s: float | None = None) -> ProcessResult:
            assert list(argv) == list(dispatch_module._SESSION_CHECK_ARGV)
            self.checks += 1
            if self.checks == 1:
                return _steward_stale_codegraph_report_on_stderr()
            return ProcessResult(returncode=0, stdout="", stderr="")

    proc = Proc()
    finding = _surface_session_precondition_findings(process=proc, repo_root=tmp_path, index_builder=index_builder)
    assert finding is None
    assert proc.checks == 2
    assert resync_calls == [(tmp_path, True)]


def _advisory_rows() -> list[dict[str, object]]:
    """The three machine-baseline rows (steward Story 168.2) as ``steward session check --json`` prints them while the
    flag is on and a machine departs from the policy: ``ok`` false, ``advisory`` true, the exit code untouched."""
    return [
        {
            "name": name,
            "ok": False,
            "detail": "1 departure",
            "remedy": "fix by hand",
            "advisory": True,
            "items": ["Claude Code .claude/settings.local.json: Bash(pkill -f x)"],
        }
        for name in ("machine-allows", "machine-guards", "machine-only-denials")
    ]


def test_surface_session_precondition_resyncs_stale_codegraph_though_advisory_rows_are_non_ok(tmp_path: Path) -> None:
    """Review finding (steward Story 168.2): an advisory row is ``ok`` false but never fails the check, so it must not
    count as a second non-ok row and keep the stale-codegraph resync from firing."""
    resync_calls: list[Path] = []

    def index_builder(root: Path, *, stale: bool, process=None) -> str | None:
        resync_calls.append(root)
        return None

    stale = json.loads(_steward_stale_codegraph_report_on_stderr().stderr)
    stale["findings"].extend(_advisory_rows())
    report = json.dumps(stale, indent=2)

    class Proc:
        def __init__(self) -> None:
            self.checks = 0

        def run(self, argv, *, cwd: Path, timeout_s: float | None = None) -> ProcessResult:
            self.checks += 1
            if self.checks == 1:
                return ProcessResult(returncode=1, stdout="", stderr=report + "\n")
            return ProcessResult(returncode=0, stdout="", stderr="")

    proc = Proc()
    finding = _surface_session_precondition_findings(process=proc, repo_root=tmp_path, index_builder=index_builder)
    assert finding is None
    assert proc.checks == 2
    assert resync_calls == [tmp_path]


def test_session_check_only_stale_codegraph_ignores_advisory_rows_and_needs_a_real_non_ok_row() -> None:
    stale = json.loads(_steward_stale_codegraph_report_on_stderr().stderr)
    assert dispatch_module._session_check_only_stale_codegraph(stale) is True
    stale["findings"].extend(_advisory_rows())
    assert dispatch_module._session_check_only_stale_codegraph(stale) is True
    # An advisory row alone is no stale pair; a real third non-ok row still stops the resync.
    assert dispatch_module._session_check_only_stale_codegraph({"findings": _advisory_rows()}) is False
    stale["findings"].append({"name": "gh-auth", "ok": False, "detail": "not logged in"})
    assert dispatch_module._session_check_only_stale_codegraph(stale) is False


def test_surface_session_precondition_findings_does_not_list_advisory_rows_as_non_ok(tmp_path: Path) -> None:
    """The MRS-DISP-049 detail names the rows that failed the check, not the advisory ones that only inform."""
    report = json.loads(_steward_failing_report_on_stderr("gh-auth").stderr)
    report["findings"].extend(_advisory_rows())

    class Proc:
        def run(self, argv, *, cwd: Path, timeout_s: float | None = None) -> ProcessResult:
            return ProcessResult(returncode=1, stdout="", stderr=json.dumps(report, indent=2) + "\n")

    finding = _surface_session_precondition_findings(process=Proc(), repo_root=tmp_path)
    assert finding is not None
    assert finding.message.endswith("non-ok findings: gh-auth")
    assert "machine-" not in finding.message


def test_surface_session_precondition_resync_failure_still_warns(tmp_path: Path) -> None:
    """Story 83.6 AC2: a failed resync leaves MRS-DISP-049 and never blocks."""

    def failing_builder(_root: Path, *, stale: bool, process=None) -> str:
        return "codegraph sync exited 1"

    class Proc:
        def run(self, argv, *, cwd: Path, timeout_s: float | None = None) -> ProcessResult:
            return _steward_stale_codegraph_report_on_stderr()

    finding = _surface_session_precondition_findings(process=Proc(), repo_root=tmp_path, index_builder=failing_builder)
    assert finding is not None
    assert finding.code == "MRS-DISP-049"


def test_surface_session_precondition_skips_resync_when_other_findings_non_ok(tmp_path: Path) -> None:
    """Story 83.6 AC3: gh-auth (or any third non-ok row) skips resync."""
    resync_calls: list[Path] = []

    def index_builder(root: Path, *, stale: bool, process=None) -> str | None:
        resync_calls.append(root)
        return None

    class Proc:
        def run(self, argv, *, cwd: Path, timeout_s: float | None = None) -> ProcessResult:
            findings = [
                {"name": "token-kit", "ok": False, "detail": "codegraph-index: stale"},
                {"name": "codegraph-index", "ok": False, "detail": "codegraph-index: stale"},
                {"name": "gh-auth", "ok": False, "detail": "not logged in"},
            ]
            report = json.dumps({"ok": False, "findings": findings}, indent=2)
            return ProcessResult(returncode=1, stdout="", stderr=report + "\n")

    finding = _surface_session_precondition_findings(process=Proc(), repo_root=tmp_path, index_builder=index_builder)
    assert finding is not None
    assert "gh-auth" in finding.message
    assert resync_calls == []


def test_surface_session_precondition_resync_is_required_for_stale_clear(tmp_path: Path) -> None:
    """Story 83.6 mutation: without the resync step the stale warning remains."""

    class Proc:
        def __init__(self) -> None:
            self.checks = 0

        def run(self, argv, *, cwd: Path, timeout_s: float | None = None) -> ProcessResult:
            self.checks += 1
            return _steward_stale_codegraph_report_on_stderr()

    def noop_builder(_root: Path, *, stale: bool, process=None) -> str | None:
        return None

    finding = _surface_session_precondition_findings(process=Proc(), repo_root=tmp_path, index_builder=noop_builder)
    assert finding is not None
    assert finding.code == "MRS-DISP-049"


def test_dispatch_once_surfaces_mrs_disp_049_when_session_check_non_ok(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Story 63.4 review finding (Verification Gap #1): the ``_surface_session_precondition_findings``
    unit is covered directly above, but its wiring into ``dispatch_once`` --
    the call site an operator actually drives -- was never exercised
    end-to-end. This proves a non-ok ``steward session check`` verdict
    reaches ``attempt.findings`` through the real ``dispatch_once`` call,
    not only through the isolated helper. Story 79.1: the report arrives the way
    steward really sends a failing one, on stderr with stdout empty."""
    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    story = "22-1-the-dispatch-verb-launches-one-governed-isolated-story-session"

    class NonOkSessionProcess(FakeProcess):
        def run(self, argv, *, cwd: Path, timeout_s: float | None = None) -> ProcessResult:
            self.run_calls.append(list(argv))
            return _steward_failing_report_on_stderr("gh-auth")

    monkeypatch.chdir(tmp_path)
    attempt = dispatch_once(
        slug=slug,
        story=story,
        fs=FakeFs(),
        vcs=FakeVcs(tmp_path),
        build_harness=FakeBuildHarness(),
        process=NonOkSessionProcess(),
    )
    [finding] = [f for f in attempt.findings if f.code == "MRS-DISP-049"]
    assert finding.severity is Severity.WARN
    assert finding.message.endswith("non-ok findings: gh-auth")


def test_resolve_story_spec_path_finds_tracked_spec(tmp_path: Path) -> None:
    slug = "pyforge-marshal"
    story = "22-1-the-dispatch-verb-launches-one-governed-isolated-story-session"
    specs = dispatch_core.planning_specs_dir(tmp_path, slug)
    specs.mkdir(parents=True)
    spec = specs / f"spec-{story}.md"
    spec.write_text("---\ndifficulty: medium\n---\n", encoding="utf-8")
    resolved = dispatch_core.resolve_story_spec_path(tmp_path, slug, story)
    assert resolved == spec


class _FakeVcsForSpecTextAtRef:
    """A minimal ``VcsPort`` double: ``file_text_at_ref`` looks up canned
    content keyed by the exact ``(ref, path)`` pair it was called with --
    review finding for Story 51.7/CAP-255: ``spec_text_at_ref`` itself
    (the impure half every ``corroborated_merged_story_keys`` caller
    shares) had no direct test at all before this."""

    def __init__(self, content_by_ref_path: dict[tuple[str, str], str]) -> None:
        self._content = content_by_ref_path

    def file_text_at_ref(self, repo_root: Path, ref: str, path: str) -> str | None:
        return self._content.get((ref, path))


def test_story_spec_rel_path_is_the_repo_relative_posix_path_of_the_resolved_spec(tmp_path: Path) -> None:
    """Story 79.1: the path half of `spec_text_at_ref`, for a caller that publishes the spec."""
    slug = "pyforge-marshal"
    plan = seed_ticket(tmp_path, slug, "79-1-a-landing-promotes", status="backlog")

    assert dispatch_core.story_spec_rel_path(tmp_path, slug, "79.1") == plan.relative_to(tmp_path).as_posix()


def test_story_spec_rel_path_is_none_for_a_missing_spec_a_bad_key_or_another_story(tmp_path: Path) -> None:
    slug = "pyforge-marshal"
    seed_ticket(tmp_path, slug, "79-1-a-landing-promotes", status="backlog")

    assert dispatch_core.story_spec_rel_path(tmp_path, slug, "79.2") is None
    assert dispatch_core.story_spec_rel_path(tmp_path, slug, "not-a-key") is None
    assert dispatch_core.story_spec_rel_path(tmp_path / "elsewhere", slug, "79.1") is None


def test_spec_text_at_ref_reads_the_resolved_path_at_the_given_ref(tmp_path: Path) -> None:
    """The local working tree only resolves the spec's stable PATH; the
    CONTENT returned is whatever the ref holds there -- proving the two
    halves (local path resolution, ref-scoped content read) are wired
    together correctly, not just each independently correct."""
    slug = "pyforge-doctor"
    story = "27-4"
    spec = seed_ticket(tmp_path, slug, story)
    rel_path = spec.relative_to(dispatch_core.canonical_repo_root(tmp_path)).as_posix()
    vcs = _FakeVcsForSpecTextAtRef({("refs/remotes/origin/main", rel_path): "---\nstatus: done\n---\n"})
    assert dispatch_core.spec_text_at_ref(vcs, tmp_path, slug, story) == "---\nstatus: done\n---\n"


def test_spec_text_at_ref_none_when_no_local_candidate_resolves(tmp_path: Path) -> None:
    vcs = _FakeVcsForSpecTextAtRef({})
    assert dispatch_core.spec_text_at_ref(vcs, tmp_path, "pyforge-doctor", "27-4") is None


def test_spec_text_at_ref_none_when_ref_has_no_such_path(tmp_path: Path) -> None:
    """A spec minted after ``ref`` was fetched (or never fetched at all):
    the local candidate resolves but the ref has nothing there -- fails
    closed, never falling back to the local working tree's own copy."""
    slug = "pyforge-doctor"
    story = "27-4"
    seed_ticket(tmp_path, slug, story)
    vcs = _FakeVcsForSpecTextAtRef({})
    assert dispatch_core.spec_text_at_ref(vcs, tmp_path, slug, story) is None


def test_build_fleet_row_surfaces_live_dispatch(tmp_path: Path) -> None:
    facts = FleetHomeFacts(
        slug="pyforge-marshal",
        branch="loop/pyforge-marshal",
        has_run=False,
        dispatch_story="22-1-example",
        dispatch_engine_alive=True,
        dispatch_elapsed_seconds=12.5,
        dispatch_run_id="pyforge-marshal-20260823T000000000Z-deadbeef",
    )
    row, finding = build_fleet_row(facts)
    assert finding is None
    assert row["state"] == "running"
    assert row["current_story"] == "22-1-example"
    assert row["elapsed_seconds"] == 12.5


def test_run_dispatch_journals_and_returns(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    story = "22-1-the-dispatch-verb-launches-one-governed-isolated-story-session"
    seed_ticket(
        tmp_path, slug, story, plan_text=(f"---\ndifficulty: medium\n---\n# spec\n{_BINDING_VERIFICATION_TAIL}")
    )

    fs = FakeFs()
    vcs = FakeVcs(tmp_path)
    harness = FakeBuildHarness()
    process = FakeProcess()

    args = argparse.Namespace(slug=slug, story=story, format="json")
    monkeypatch.chdir(tmp_path)
    code = run_dispatch(
        args,
        fs=fs,
        vcs=vcs,
        build_harness=harness,
        process=process,
    )
    assert code == EXIT_OK
    assert harness.calls
    assert harness.calls[0]["project_slug"] == slug
    assert fs.appended
    assert any("dispatch-launch" in line for _, line, _ in fs.appended)


def test_run_dispatch_surfaces_the_context_payload(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture
) -> None:
    """Story 28.1 (SPEC-marshal-token-economy CAP-1): `dispatch_once`'s
    returned AND journaled data both carry the SAME `context` payload
    `core/policy.py::resolve_context_layers` computes -- the one
    composition site both `render_policy_toml` (bmad-loop loop) and this
    engine (factory dispatch) resolve from. Story 33.2 enables layers in the
    tracked marshal-policy.toml; this test pins an explicit layers-off
    composition to preserve the absent-block contract."""
    import json

    from pyforge.marshal.cli import dispatch as dispatch_module
    from pyforge.marshal.core import policy

    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    story = "22-1-the-dispatch-verb-launches-one-governed-isolated-story-session"
    seed_ticket(
        tmp_path, slug, story, plan_text=(f"---\ndifficulty: medium\n---\n# spec\n{_BINDING_VERIFICATION_TAIL}")
    )

    effective, _ = policy.compose(project_slug=slug, project={}, flags={})
    monkeypatch.setattr(
        dispatch_module,
        "_compose_policy",
        lambda _slug, flags=None: effective,
    )

    fs = FakeFs()
    args = argparse.Namespace(slug=slug, story=story, format="json")
    monkeypatch.chdir(tmp_path)
    code = run_dispatch(
        args,
        fs=fs,
        vcs=FakeVcs(tmp_path),
        build_harness=FakeBuildHarness(),
        process=FakeProcess(),
    )
    assert code == EXIT_OK
    expected = {layer: {"enabled": False, "aggressiveness": "medium"} for layer in policy.CONTEXT_LAYER_NAMES}
    payload = json.loads(capsys.readouterr().out)
    assert payload["data"]["context"] == expected
    launch_lines = [line for _, line, _ in fs.appended if "dispatch-launch" in line]
    assert any(json.loads(line)["payload"].get("context") == expected for line in launch_lines)


def test_run_dispatch_refuses_missing_harness(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    story = "22-1-the-dispatch-verb-launches-one-governed-isolated-story-session"
    args = argparse.Namespace(slug=slug, story=story, format="text")
    monkeypatch.chdir(tmp_path)
    code = run_dispatch(
        args,
        fs=FakeFs(),
        vcs=FakeVcs(tmp_path),
        build_harness=FakeBuildHarness(present=False),
        process=FakeProcess(),
    )
    assert code != EXIT_OK


def _enable_wire_layer(monkeypatch: pytest.MonkeyPatch, slug: str) -> None:
    """Compose the SAME `EffectivePolicy` the real code composes, but with a
    declared `[context] wire` layer -- the conventional project-policy file
    `_compose_policy` reads lives at a module-derived repo path no test may
    write to, so the composition is redirected, never faked."""
    from pyforge.marshal.cli import dispatch as dispatch_module
    from pyforge.marshal.core import policy

    effective, _ = policy.compose(
        project_slug=slug,
        project={"context": {"wire": {"enabled": True, "aggressiveness": "high"}}},
        flags={},
    )
    monkeypatch.setattr(
        dispatch_module,
        "_compose_policy",
        lambda _slug, flags=None: effective,
    )


def test_dispatch_hands_the_launch_seam_only_the_wire_layer(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture
) -> None:
    """Story 28.2 (SPEC-marshal-token-economy CAP-2): the wire entry of the
    SAME `[context]` payload Story 28.1 resolves is what reaches
    `BuildHarnessPort.dispatch` -- one composition site, and only the layer
    this seam implements (the launch has no business reading a layer it
    cannot apply)."""
    import json

    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    story = "28-2-wire-compression-at-the-harness-seam"
    seed_ticket(tmp_path, slug, story, plan_text=(f"---\n---\n# spec\n{_BINDING_VERIFICATION_TAIL}"))

    _enable_wire_layer(monkeypatch, slug)
    harness = FakeBuildHarness()
    args = argparse.Namespace(slug=slug, story=story, format="json")
    monkeypatch.chdir(tmp_path)
    assert (
        run_dispatch(
            args,
            fs=FakeFs(),
            vcs=FakeVcs(tmp_path),
            build_harness=harness,
            process=FakeProcess(),
        )
        == EXIT_OK
    )
    payload = json.loads(capsys.readouterr().out)
    expected = {"enabled": True, "aggressiveness": "high"}
    assert harness.calls[0]["wire_layer"] == expected
    assert payload["data"]["context"]["wire"] == expected


def test_dispatch_journals_and_echoes_what_the_wire_layer_did(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture
) -> None:
    """ "Was this session wrapped?" is a RECORDED fact of every dispatch --
    echoed in `data` and journaled in the launch outcome entry -- rather
    than an inference from an argv nobody kept. An APPLIED layer raises no
    finding: nothing degraded."""
    import json

    from pyforge.marshal.core.harness_profile import WireWrap

    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    story = "28-2-wire-compression-at-the-harness-seam"
    seed_ticket(tmp_path, slug, story, plan_text=(f"---\n---\n# spec\n{_BINDING_VERIFICATION_TAIL}"))

    store = str(tmp_path / "wt" / ".marshal" / "wire")

    class WrappingHarness(FakeBuildHarness):
        def dispatch(self, worktree: Path, **kwargs) -> DispatchLaunchResult:
            result = super().dispatch(worktree, **kwargs)
            return DispatchLaunchResult(
                pid=result.pid,
                command=result.command,
                model=result.model,
                budget_env=result.budget_env,
                profile=result.profile,
                wire=WireWrap(
                    applied=True,
                    argv_prefix=("/bin/headroom", "wrap", "claude", "--"),
                    store_dir=store,
                    aggressiveness="high",
                ),
            )

    _enable_wire_layer(monkeypatch, slug)
    fs = FakeFs()
    args = argparse.Namespace(slug=slug, story=story, format="json")
    monkeypatch.chdir(tmp_path)
    assert (
        run_dispatch(
            args,
            fs=fs,
            vcs=FakeVcs(tmp_path),
            build_harness=WrappingHarness(),
            process=FakeProcess(),
        )
        == EXIT_OK
    )
    payload = json.loads(capsys.readouterr().out)
    expected = {
        "applied": True,
        "reason": None,
        "store_dir": store,
        "aggressiveness": "high",
        "wrapper_binary": "/bin/headroom",
        "argv_prefix": ["/bin/headroom", "wrap", "claude", "--"],
    }
    assert payload["data"]["wire"] == expected
    assert [f for f in payload["findings"] if f["code"] == "MRS-DISP-033"] == []
    launch_lines = [line for _, line, _ in fs.appended if "dispatch-launch" in line]
    assert any(json.loads(line)["payload"].get("wire") == expected for line in launch_lines)


def test_dispatch_reports_a_degraded_wire_layer_as_a_warning(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture
) -> None:
    """CAP-2's graceful-degradation AC at the report boundary: the layer
    disabling itself is NAMED (`MRS-DISP-033`), and it is a WARN over a
    session that is already live and unwrapped -- never a refusal, never
    silence."""
    import json

    from pyforge.marshal.core.harness_profile import WireWrap

    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    story = "28-2-wire-compression-at-the-harness-seam"
    seed_ticket(tmp_path, slug, story, plan_text=(f"---\n---\n# spec\n{_BINDING_VERIFICATION_TAIL}"))

    reason = "wire-compression wrapper binary 'headroom' did not resolve"

    class DegradingHarness(FakeBuildHarness):
        def dispatch(self, worktree: Path, **kwargs) -> DispatchLaunchResult:
            result = super().dispatch(worktree, **kwargs)
            return DispatchLaunchResult(
                pid=result.pid,
                command=result.command,
                model=result.model,
                budget_env=result.budget_env,
                profile=result.profile,
                wire=WireWrap(applied=False, reason=reason, aggressiveness="high"),
            )

    _enable_wire_layer(monkeypatch, slug)
    args = argparse.Namespace(slug=slug, story=story, format="json")
    monkeypatch.chdir(tmp_path)
    code = run_dispatch(
        args,
        fs=FakeFs(),
        vcs=FakeVcs(tmp_path),
        build_harness=DegradingHarness(),
        process=FakeProcess(),
    )
    # WARN, so the dispatch still succeeds -- the run is live and unwrapped
    assert code == EXIT_OK
    payload = json.loads(capsys.readouterr().out)
    [finding] = [f for f in payload["findings"] if f["code"] == "MRS-DISP-033"]
    assert finding["severity"] == "warn"
    assert finding["message"] == reason
    assert payload["data"]["wire"]["applied"] is False
    assert payload["data"]["wire"]["reason"] == reason


def test_dispatch_with_no_wire_decision_reports_the_layer_as_off(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture
) -> None:
    """A harness that returns no wire decision at all (the port's field is
    optional) still yields a stated disposition rather than a missing key --
    and raises nothing, because nothing was enabled."""
    import json

    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    story = "28-2-wire-compression-at-the-harness-seam"
    seed_ticket(tmp_path, slug, story, plan_text=(f"---\n---\n# spec\n{_BINDING_VERIFICATION_TAIL}"))

    args = argparse.Namespace(slug=slug, story=story, format="json")
    monkeypatch.chdir(tmp_path)
    assert (
        run_dispatch(
            args,
            fs=FakeFs(),
            vcs=FakeVcs(tmp_path),
            build_harness=FakeBuildHarness(),
            process=FakeProcess(),
        )
        == EXIT_OK
    )
    payload = json.loads(capsys.readouterr().out)
    assert payload["data"]["wire"] == {
        "applied": False,
        "reason": None,
        "store_dir": None,
        "aggressiveness": None,
        "wrapper_binary": None,
        "argv_prefix": [],
    }
    assert [f for f in payload["findings"] if f["code"] == "MRS-DISP-033"] == []


def test_dispatch_wire_payload_has_exactly_the_single_spellings_fields(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture
) -> None:
    """``WireWrap.journal_payload()`` is the ONE spelling of this payload,
    on both engines. The expected key set is derived FROM that method rather
    than restated here, so adding a field to ``WireWrap`` fails this test
    the moment a call site hand-spells the shape instead of projecting it --
    the drift a literal dict makes silent."""
    import json

    from pyforge.marshal.core.harness_profile import WireWrap

    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    story = "28-2-wire-compression-at-the-harness-seam"
    seed_ticket(tmp_path, slug, story, plan_text=(f"---\n---\n# spec\n{_BINDING_VERIFICATION_TAIL}"))

    fs = FakeFs()
    args = argparse.Namespace(slug=slug, story=story, format="json")
    monkeypatch.chdir(tmp_path)
    assert (
        run_dispatch(
            args,
            fs=fs,
            vcs=FakeVcs(tmp_path),
            build_harness=FakeBuildHarness(),
            process=FakeProcess(),
        )
        == EXIT_OK
    )
    expected_fields = set(WireWrap(applied=False).journal_payload())
    payload = json.loads(capsys.readouterr().out)
    assert set(payload["data"]["wire"]) == expected_fields
    launch_lines = [line for _, line, _ in fs.appended if "dispatch-launch" in line]
    journaled = [json.loads(line)["payload"]["wire"] for line in launch_lines if "wire" in json.loads(line)["payload"]]
    assert journaled and all(set(entry) == expected_fields for entry in journaled)


def test_dispatch_states_the_wire_disposition_even_when_the_launch_fails(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture
) -> None:
    """``ports/build_harness.py`` promises the wire disposition is "a
    recorded fact of every dispatch", and ``cli/loop_run.py`` echoes its own
    unconditionally -- but the ``BuildHarnessError`` branch returns without
    ever reaching a launch result, so the key went missing from precisely
    the envelope an operator most wants to inspect. A consumer reading
    ``data["wire"]`` unguarded broke on the failure case alone."""
    import json

    from pyforge.marshal.adapters.harness_bmadbuild import BuildHarnessError

    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    story = "28-2-wire-compression-at-the-harness-seam"
    seed_ticket(tmp_path, slug, story, plan_text=(f"---\n---\n# spec\n{_BINDING_VERIFICATION_TAIL}"))

    class FailingHarness(FakeBuildHarness):
        def dispatch(self, worktree: Path, **kwargs) -> DispatchLaunchResult:
            raise BuildHarnessError("cannot launch session harness: boom")

    _enable_wire_layer(monkeypatch, slug)
    args = argparse.Namespace(slug=slug, story=story, format="json")
    monkeypatch.chdir(tmp_path)
    code = run_dispatch(
        args,
        fs=FakeFs(),
        vcs=FakeVcs(tmp_path),
        build_harness=FailingHarness(),
        process=FakeProcess(),
    )
    assert code != EXIT_OK  # the launch genuinely failed
    payload = json.loads(capsys.readouterr().out)
    assert [f for f in payload["findings"] if f["code"] == "MRS-DISP-008"]
    assert payload["data"]["wire"] == {
        "applied": False,
        "reason": None,
        "store_dir": None,
        "aggressiveness": None,
        "wrapper_binary": None,
        "argv_prefix": [],
    }


def test_run_dispatch_carries_profile_and_reports_skips(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture
) -> None:
    """Story 22.8: the envelope names the resolved profile; every skipped
    preference candidate surfaces as a structured MRS-DISP-027 WARN."""
    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    story = "22-8-the-session-harness-is-profile-driven-across-agent-clis"
    seed_ticket(tmp_path, slug, story, plan_text=(f"---\n---\n# spec\n{_BINDING_VERIFICATION_TAIL}"))

    import json

    from pyforge.marshal.cli.dispatch import _compose_policy
    from pyforge.marshal.ports.build_harness import (
        HarnessCandidateSkip as Skip,
    )
    from pyforge.marshal.ports.build_harness import (
        HarnessResolution as Resolution,
    )

    class SkippingHarness(FakeBuildHarness):
        def binary_present(self, preference=(), repo_root=None):
            self.preference_seen = tuple(preference)
            return Resolution(
                profile="claude",
                binary_path="/usr/bin/claude",
                skipped=(Skip(profile="cursor", reason="authcheck exited 1 (auth required)"),),
            )

    harness = SkippingHarness()
    args = argparse.Namespace(slug=slug, story=story, format="json", harness=None)
    monkeypatch.chdir(tmp_path)
    code = run_dispatch(
        args,
        fs=FakeFs(),
        vcs=FakeVcs(tmp_path),
        build_harness=harness,
        process=FakeProcess(),
    )
    assert code == EXIT_OK
    effective = _compose_policy(slug)
    assert harness.preference_seen == tuple(effective.harness_preference.value)
    payload = json.loads(capsys.readouterr().out)
    assert payload["data"]["harness_profile"] == "claude"
    skips = [f for f in payload["findings"] if f["code"] == "MRS-DISP-027"]
    assert len(skips) == 1 and "cursor" in skips[0]["message"]
    assert harness.calls and harness.calls[0]["resolution"].profile == "claude"


@pytest.mark.parametrize("pins_session", [True, False], ids=["argv-carries-id", "argv-lacks-id"])
def test_run_dispatch_journals_the_harness_session_id_only_when_the_launch_carried_it(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, pins_session: bool
) -> None:
    """Story 85.3 landing review H2: a session id is minted for every launch, but journaled -- the one a fix turn
    may resume -- only when the rendered launch argv carried it (Claude's ``--session-id``); a profile whose launch
    never passes it (Cursor) records none, so its fix turn is fix-only."""
    import json

    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    story = "22-8-the-session-harness-is-profile-driven-across-agent-clis"
    seed_ticket(tmp_path, slug, story, plan_text=(f"---\n---\n# spec\n{_BINDING_VERIFICATION_TAIL}"))

    class SessionHarness(FakeBuildHarness):
        def dispatch(self, worktree: Path, **kwargs) -> DispatchLaunchResult:
            launch = super().dispatch(worktree, **kwargs)
            sid = str(kwargs["harness_session_id"])
            command = ("claude", "-p", "--session-id", sid, "go") if pins_session else ("cursor-agent", "-p", "go")
            return DispatchLaunchResult(
                pid=launch.pid,
                command=command,
                model=launch.model,
                budget_env=launch.budget_env,
                profile=launch.profile,
            )

    harness = SessionHarness()
    fs = FakeFs()
    monkeypatch.chdir(tmp_path)
    code = run_dispatch(
        argparse.Namespace(slug=slug, story=story, format="json", harness=None),
        fs=fs,
        vcs=FakeVcs(tmp_path),
        build_harness=harness,
        process=FakeProcess(),
    )

    assert code == EXIT_OK
    minted = harness.calls[0]["harness_session_id"]
    assert isinstance(minted, str) and minted
    outcomes = [
        json.loads(line)["payload"]
        for _path, line, _fsync in fs.appended
        if json.loads(line).get("kind") == dispatch_core.KIND_DISPATCH_LAUNCH
        and json.loads(line).get("phase") == "outcome"
        and "session_pid" in json.loads(line)["payload"]
    ]
    assert len(outcomes) == 1
    if pins_session:
        assert outcomes[0]["harness_session_id"] == minted
    else:
        assert "harness_session_id" not in outcomes[0]


def test_run_dispatch_refusal_names_every_candidate_tried(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture
) -> None:
    """MRS-DISP-003 must say what was tried and why each candidate was
    skipped -- the 2026-08-27 silent cursor-auth death, made loud."""
    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    story = "22-8-the-session-harness-is-profile-driven-across-agent-clis"
    seed_ticket(tmp_path, slug, story, plan_text=(f"---\n---\n# spec\n{_BINDING_VERIFICATION_TAIL}"))

    import json

    from pyforge.marshal.cli.dispatch import _compose_policy

    args = argparse.Namespace(slug=slug, story=story, format="json", harness=None)
    monkeypatch.chdir(tmp_path)
    code = run_dispatch(
        args,
        fs=FakeFs(),
        vcs=FakeVcs(tmp_path),
        build_harness=FakeBuildHarness(present=False),
        process=FakeProcess(),
    )
    assert code != EXIT_OK
    payload = json.loads(capsys.readouterr().out)
    refusals = [f for f in payload["findings"] if f["code"] == "MRS-DISP-003"]
    assert len(refusals) == 1
    message = refusals[0]["message"]
    assert "no dispatchable session-harness profile" in message
    effective = _compose_policy(slug)
    for name in effective.harness_preference.value:
        assert name in message


# --------------------------------------------------------------------------
# Story 22.9: a dispatch branch names its station
# --------------------------------------------------------------------------


_ATLAS = "pyforge-atlas"
_DOCTOR = "pyforge-doctor"
_SHARED_STORY = "20-1-a-story-key-two-stations-both-happen-to-use"
_SHARED_FEED_KEY = "20.1"


from dispatch_spec_fixtures import BINDING_VERIFICATION_TAIL as _BINDING_VERIFICATION_TAIL


def _seed_spec(repo_root: Path, slug: str, story: str) -> Path:
    return seed_ticket(repo_root, slug, story)


def test_dispatch_refuses_a_station_whose_initiative_holds_no_ticket_breakdown(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A checkout whose initiative holds no breakdown is refused. The launch does not read a tracked v6 story spec."""
    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    story = "22-1-the-dispatch-verb-launches-one-governed-isolated-story-session"
    specs = dispatch_core.planning_specs_dir(tmp_path, slug)
    specs.mkdir(parents=True, exist_ok=True)
    (specs / f"spec-{story}.md").write_text(
        f"---\ndifficulty: medium\n---\n# spec\n{_BINDING_VERIFICATION_TAIL}", encoding="utf-8"
    )
    monkeypatch.chdir(tmp_path)
    harness = FakeBuildHarness()
    attempt = dispatch_once(
        slug=slug,
        story=story,
        fs=FakeFs(),
        vcs=FakeVcs(tmp_path),
        build_harness=harness,
        process=FakeProcess(),
    )
    assert not attempt.launched
    assert harness.calls == []
    messages = [finding.message for finding in attempt.findings]
    assert any("holds no ticket breakdown" in message for message in messages)
    assert not any("planning-artifacts" in message for message in messages)


def _dispatch(
    repo_root: Path,
    slug: str,
    story: str,
    *,
    vcs: FakeVcs,
    monkeypatch: pytest.MonkeyPatch,
) -> int:
    """Run one dispatch and RETURN ITS EXIT CODE.

    The code is the assertion that keeps ``MRS-DISP-030``'s ERROR tier
    honest: without it, downgrading that code to WARN in ``verdict.py``
    would leave a dispatch that provisioned nothing exiting 0 with the
    whole suite still green.
    """
    point_scope_triangle(repo_root, slug)
    os.environ["BMAD_ACTIVE_PROJECT"] = slug
    _seed_spec(repo_root, slug, story)
    for home in vcs.worktrees.values():
        copy_store_into_worktree(repo_root, home)
    monkeypatch.chdir(repo_root)
    args = argparse.Namespace(slug=slug, story=story, format="json")
    return run_dispatch(
        args,
        fs=FakeFs(),
        vcs=vcs,
        build_harness=FakeBuildHarness(),
        process=FakeProcess(),
    )


def test_dispatch_branch_carries_its_station() -> None:
    assert dispatch_core.dispatch_worktree_branch(_ATLAS, "20.2") == "dispatch/pyforge-atlas/20.2"
    assert dispatch_core.legacy_dispatch_worktree_branch("20.2") == "marshal/20.2"


def test_dispatch_branch_requires_its_station() -> None:
    """The pre-22.9 one-argument call must not silently keep working."""
    with pytest.raises(TypeError):
        dispatch_core.dispatch_worktree_branch("20.2")  # type: ignore[call-arg]


def test_two_stations_sharing_a_story_key_never_reuse_one_worktree(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The motivating defect: ``_ensure_dispatch_worktree`` resolved by
    branch name, so a station-less ``marshal/20.1`` handed the second
    station the first station's tree. Two stations, one story key, zero
    reuse -- collision is impossible by construction."""
    _init_git_repo(tmp_path)
    vcs = FakeVcs(tmp_path)
    _dispatch(tmp_path, _ATLAS, _SHARED_STORY, vcs=vcs, monkeypatch=monkeypatch)
    _dispatch(tmp_path, _DOCTOR, _SHARED_STORY, vcs=vcs, monkeypatch=monkeypatch)

    branches = [branch for _root, _home, branch, _base in vcs.added]
    homes = [home for _root, home, _branch, _base in vcs.added]
    assert branches == [
        dispatch_core.dispatch_worktree_branch(_ATLAS, _SHARED_FEED_KEY),
        dispatch_core.dispatch_worktree_branch(_DOCTOR, _SHARED_FEED_KEY),
    ]
    assert len(set(branches)) == 2
    assert len(set(homes)) == 2


def test_legacy_branch_at_this_stations_worktree_is_still_resolved(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture
) -> None:
    """An in-flight run started before 22.9 keeps its ``marshal/<key>``
    branch: git has it checked out at THIS station's dispatch worktree, so
    it is attributable and reused -- under a loud MRS-DISP-031 advisory,
    never silently."""
    import json

    _init_git_repo(tmp_path)
    vcs = FakeVcs(tmp_path)
    legacy = dispatch_core.legacy_dispatch_worktree_branch(_SHARED_FEED_KEY)
    ours = dispatch_core.dispatch_worktree_path(tmp_path, _ATLAS, _SHARED_FEED_KEY)
    ours.mkdir(parents=True)
    vcs.worktrees[legacy] = ours

    code = _dispatch(tmp_path, _ATLAS, _SHARED_STORY, vcs=vcs, monkeypatch=monkeypatch)
    payload = json.loads(capsys.readouterr().out)

    assert code == EXIT_OK  # MRS-DISP-031 is an advisory, never a refusal
    assert vcs.added == []  # the existing tree was reused, not re-provisioned
    assert payload["data"]["branch"] == legacy
    assert payload["data"]["worktree_path"] == str(ours)
    advisories = [f for f in payload["findings"] if f["code"] == "MRS-DISP-031"]
    assert len(advisories) == 1
    assert legacy in advisories[0]["message"]


def test_legacy_branch_of_another_station_is_refused_land_first(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture
) -> None:
    """The refusal names the legacy branch and the land-first remedy --
    never a silent reuse of another station's tree."""
    import json

    _init_git_repo(tmp_path)
    vcs = FakeVcs(tmp_path)
    legacy = dispatch_core.legacy_dispatch_worktree_branch(_SHARED_FEED_KEY)
    theirs = dispatch_core.dispatch_worktree_path(tmp_path, _DOCTOR, _SHARED_FEED_KEY)
    theirs.mkdir(parents=True)
    vcs.worktrees[legacy] = theirs

    code = _dispatch(tmp_path, _ATLAS, _SHARED_STORY, vcs=vcs, monkeypatch=monkeypatch)
    payload = json.loads(capsys.readouterr().out)

    assert code != EXIT_OK
    assert vcs.added == []
    refusals = [f for f in payload["findings"] if f["code"] == "MRS-DISP-030"]
    assert len(refusals) == 1
    message = refusals[0]["message"]
    assert legacy in message
    assert str(theirs) in message
    assert "Land that branch first" in message
    # No session was launched off another station's tree.
    assert "session_pid" not in payload["data"]


def test_preserved_legacy_branch_without_a_worktree_is_refused_not_stranded(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture
) -> None:
    """A preserved ``marshal/<key>`` branch (pushed 2026-08-27, no worktree)
    cannot be attributed to a station, so dispatch refuses with the
    land-first remedy rather than minting a fresh branch beside it and
    stranding the work."""
    import json

    _init_git_repo(tmp_path)
    vcs = FakeVcs(tmp_path)
    legacy = dispatch_core.legacy_dispatch_worktree_branch(_SHARED_FEED_KEY)
    vcs.branches.add(legacy)

    code = _dispatch(tmp_path, _ATLAS, _SHARED_STORY, vcs=vcs, monkeypatch=monkeypatch)
    payload = json.loads(capsys.readouterr().out)

    assert code != EXIT_OK
    assert vcs.added == []
    refusals = [f for f in payload["findings"] if f["code"] == "MRS-DISP-030"]
    assert len(refusals) == 1
    assert legacy in refusals[0]["message"]
    assert "Land that branch first" in refusals[0]["message"]


def test_station_scoped_branch_wins_over_a_same_key_legacy_branch(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture
) -> None:
    """Once a station has migrated, an unrelated station's leftover legacy
    branch under the same key neither blocks it nor is adopted by it."""
    import json

    _init_git_repo(tmp_path)
    vcs = FakeVcs(tmp_path)
    branch = dispatch_core.dispatch_worktree_branch(_ATLAS, _SHARED_FEED_KEY)
    ours = dispatch_core.dispatch_worktree_path(tmp_path, _ATLAS, _SHARED_FEED_KEY)
    ours.mkdir(parents=True)
    vcs.worktrees[branch] = ours
    vcs.branches.add(dispatch_core.legacy_dispatch_worktree_branch(_SHARED_FEED_KEY))

    _dispatch(tmp_path, _ATLAS, _SHARED_STORY, vcs=vcs, monkeypatch=monkeypatch)
    payload = json.loads(capsys.readouterr().out)

    assert payload["data"]["branch"] == branch
    assert [f["code"] for f in payload["findings"] if f["code"].startswith("MRS-DISP-03")] == []


class RecordingVcs(FakeVcs):
    """``FakeVcs`` that records every ``is_branch_merged`` question asked."""

    def __init__(self, repo_root: Path) -> None:
        super().__init__(repo_root)
        self.merge_checked: list[str] = []

    def changed_files(self, _repo_root: Path, _worktree: Path, *, base: str):
        return ()

    def is_branch_merged(self, _repo_root: Path, branch: str, *, into: str, into_ref: str | None = None) -> bool:
        self.merge_checked.append(branch)
        return False

    def commit_subjects(self, _repo_root: Path, _ref: str):
        return ()


def test_every_branch_consumer_agrees_on_the_one_derivation(tmp_path: Path) -> None:
    """Worktree provisioning, the completion supervisor's git facts, and
    landing must all render the SAME branch for the same station+story."""
    from pyforge.marshal.cli.dispatch import _ensure_dispatch_worktree
    from pyforge.marshal.dispatch_supervisor.__main__ import gather_dispatch_git_facts

    expected = dispatch_core.dispatch_worktree_branch(_ATLAS, _SHARED_FEED_KEY)

    # 1. worktree provisioning
    provision_vcs = RecordingVcs(tmp_path)
    provisioned = _ensure_dispatch_worktree(provision_vcs, tmp_path, _ATLAS, _SHARED_FEED_KEY)
    assert provisioned.branch == expected
    assert [b for _r, _h, b, _base in provision_vcs.added] == [expected]

    # 2. the completion supervisor's git facts (feeds the CAP-2 zombie
    #    refusal and the CAP-5 in-flight guard). The branch must EXIST for
    #    the supervisor to ask about it at all -- see the sibling test that
    #    pins the never-ask-about-a-missing-branch rule.
    facts_vcs = RecordingVcs(tmp_path)
    facts_vcs.branches.add(expected)
    gather_dispatch_git_facts(
        facts_vcs,
        fs=FakeFs(),
        repo_root=tmp_path,
        worktree=dispatch_core.dispatch_worktree_path(tmp_path, _ATLAS, _SHARED_FEED_KEY),
        story_key=_SHARED_FEED_KEY,
        project_slug=_ATLAS,
        baseline_head_sha="baseline0001",
        merge_subject_template="Story {key}",
    )
    assert facts_vcs.merge_checked == [expected]

    # 3. landing pushes that same branch (covered live by
    #    tests/unit/test_dispatch_landing.py's push assertion)
    land_vcs = RecordingVcs(tmp_path)
    land_vcs.branches.add(expected)
    assert (
        dispatch_core.resolve_dispatch_branch(
            land_vcs, tmp_path, slug=_ATLAS, story_key=_SHARED_FEED_KEY
        ).effective_branch
        == expected
    )


def test_git_facts_never_ask_about_a_branch_the_resolver_did_not_resolve(
    tmp_path: Path,
) -> None:
    """`is_branch_merged` shells `git merge-base --is-ancestor`, which exits
    128 on a missing ref -- `GitVcs` turns that into `VcsCommandError`, the
    supervisor loop swallows it and `continue`s inside `while True`, and the
    run spins forever without ever being judged complete. So when the
    resolver resolved nothing, the question is never asked: a branch that
    does not exist is not merged."""
    from pyforge.marshal.dispatch_supervisor.__main__ import gather_dispatch_git_facts

    # The refusal state: no station-scoped branch, and the legacy branch is
    # checked out at ANOTHER station's worktree.
    vcs = RecordingVcs(tmp_path)
    vcs.worktrees[dispatch_core.legacy_dispatch_worktree_branch(_SHARED_FEED_KEY)] = (
        dispatch_core.dispatch_worktree_path(tmp_path, _DOCTOR, _SHARED_FEED_KEY)
    )
    resolution = dispatch_core.resolve_dispatch_branch(vcs, tmp_path, slug=_ATLAS, story_key=_SHARED_FEED_KEY)
    assert resolution.refusal is not None and resolution.resolved is None

    facts = gather_dispatch_git_facts(
        vcs,
        fs=FakeFs(),
        repo_root=tmp_path,
        worktree=dispatch_core.dispatch_worktree_path(tmp_path, _ATLAS, _SHARED_FEED_KEY),
        story_key=_SHARED_FEED_KEY,
        project_slug=_ATLAS,
        baseline_head_sha="baseline0001",
        merge_subject_template="Story {key}",
    )
    assert facts.branch_merged is False
    assert vcs.merge_checked == []

    # Same rule for the plain "no branch exists yet / already retired" case.
    fresh = RecordingVcs(tmp_path)
    fresh_facts = gather_dispatch_git_facts(
        fresh,
        fs=FakeFs(),
        repo_root=tmp_path,
        worktree=dispatch_core.dispatch_worktree_path(tmp_path, _ATLAS, _SHARED_FEED_KEY),
        story_key=_SHARED_FEED_KEY,
        project_slug=_ATLAS,
        baseline_head_sha="baseline0001",
        merge_subject_template="Story {key}",
    )
    assert fresh_facts.branch_merged is False
    assert fresh.merge_checked == []


class AlwaysMergedVcs(RecordingVcs):
    """`is_branch_merged` always says yes -- mirrors `git merge-base
    --is-ancestor branch into`'s trivially-true answer the instant a
    dispatch branch is forked from `into`'s current tip, before any real
    commit lands. `worktree_head_sha` is settable so a test can control
    whether the branch has actually diverged from its launch baseline."""

    def __init__(self, repo_root: Path, *, head_sha: str = "baseline0001") -> None:
        super().__init__(repo_root)
        self._head_sha = head_sha

    def is_branch_merged(self, _repo_root: Path, branch: str, *, into: str, into_ref: str | None = None) -> bool:
        self.merge_checked.append(branch)
        return True

    def worktree_head_sha(self, _worktree: Path) -> str:
        return self._head_sha


def test_branch_merged_ignores_ancestry_when_the_branch_has_not_diverged(
    tmp_path: Path,
) -> None:
    """A freshly-provisioned dispatch branch equals `into`'s own tip, so
    `git merge-base --is-ancestor` trivially answers "yes, merged" before
    the dispatched session has done any work -- confirmed live in
    `journal.jsonl` for three real dispatches (2026-08-28), each recording
    `branch_merged: true` ~2 seconds after launch with `changed_paths: []`
    and `current_head_sha == baseline_head_sha`. `branch_merged` must not
    trust that "yes" until the branch has actually diverged from its own
    launch baseline -- otherwise `dispatch-resume`/`dispatch-attach` can
    never recover a dispatch's supervision for its entire lifetime, since
    `resolve_dispatch_session_verdict` trusts any journaled COMPLETED
    verdict without re-deriving it."""
    from pyforge.marshal.dispatch_supervisor.__main__ import gather_dispatch_git_facts

    branch = dispatch_core.dispatch_worktree_branch(_ATLAS, _SHARED_FEED_KEY)
    vcs = AlwaysMergedVcs(tmp_path, head_sha="baseline0001")
    vcs.branches.add(branch)

    facts = gather_dispatch_git_facts(
        vcs,
        fs=FakeFs(),
        repo_root=tmp_path,
        worktree=dispatch_core.dispatch_worktree_path(tmp_path, _ATLAS, _SHARED_FEED_KEY),
        story_key=_SHARED_FEED_KEY,
        project_slug=_ATLAS,
        baseline_head_sha="baseline0001",
        merge_subject_template="Story {key}",
    )

    # the ancestry question still gets asked (existing branch-derivation
    # callers rely on the ask itself)...
    assert vcs.merge_checked == [branch]
    # ...but its "yes" is not trusted with zero real divergence.
    assert facts.branch_merged is False


def test_branch_merged_trusts_ancestry_once_the_branch_has_diverged(
    tmp_path: Path,
) -> None:
    """Once the branch carries real commits past its launch baseline, a
    genuine "merged" ancestry answer is trusted again -- this is not a
    blanket distrust of `is_branch_merged`, only a guard against its
    vacuously-true answer at zero divergence."""
    from pyforge.marshal.dispatch_supervisor.__main__ import gather_dispatch_git_facts

    branch = dispatch_core.dispatch_worktree_branch(_ATLAS, _SHARED_FEED_KEY)
    vcs = AlwaysMergedVcs(tmp_path, head_sha="deadbeef0002")
    vcs.branches.add(branch)

    facts = gather_dispatch_git_facts(
        vcs,
        fs=FakeFs(),
        repo_root=tmp_path,
        worktree=dispatch_core.dispatch_worktree_path(tmp_path, _ATLAS, _SHARED_FEED_KEY),
        story_key=_SHARED_FEED_KEY,
        project_slug=_ATLAS,
        baseline_head_sha="baseline0001",
        merge_subject_template="Story {key}",
    )

    assert facts.branch_merged is True


class _SubjectsVcs(RecordingVcs):
    """``RecordingVcs`` whose ``commit_subjects`` returns caller-supplied
    subjects, for exercising ``merged_story_keys``'s templated-shape path
    end to end through ``gather_dispatch_git_facts``."""

    def __init__(self, repo_root: Path, subjects: tuple[str, ...]) -> None:
        super().__init__(repo_root)
        self._subjects = subjects

    def commit_subjects(self, _repo_root: Path, _ref: str):
        return self._subjects


def test_gather_dispatch_git_facts_does_not_leak_another_stations_templated_key(
    tmp_path: Path,
) -> None:
    """Story 35.1 (spec-marshal-templated-merge-subject-cross-project-
    collision CAP-1): reproduces the exact live false-positive class from
    2026-09-11's doctor Epic 22 dispatch -- a bare "Merge {key} into main"
    subject from ANOTHER station (here, marshal's own historical "22.11")
    must not report `story_merged_on_main: True` for atlas's own,
    never-merged "22.11". `_load_known_story_keys` reads atlas's own tickets
    (marshal Story 139.6); they do not name "22.11", so the templated match is correctly excluded."""
    from pyforge.marshal.dispatch_supervisor.__main__ import gather_dispatch_git_facts

    subjects = ("Merge 22.11 into main",)
    vcs = _SubjectsVcs(tmp_path, subjects)

    owns = Entry(1, "Owns", v6_key="1-1-atlas-owns-story", plan=Plan("done"))
    build_store(tmp_path, [Initiative("atlas", epics=(Epic(1, "Epic", entries=(owns,)),))])
    fs = FakeFs()

    facts = gather_dispatch_git_facts(
        vcs,
        fs=fs,
        repo_root=tmp_path,
        worktree=dispatch_core.dispatch_worktree_path(tmp_path, _ATLAS, "22.11"),
        story_key="22.11",
        project_slug=_ATLAS,
        baseline_head_sha="baseline0001",
        merge_subject_template="Merge {key} into main",
    )

    assert facts.story_merged_on_main is False


def test_gather_dispatch_git_facts_still_recognizes_the_project_own_templated_key(
    tmp_path: Path,
) -> None:
    """The corroboration signal must not become a blanket denial: once
    atlas's own tickets name "22.11" as one of ITS stories (marshal Story
    139.6: a ticket's kept v6 key, never a sprint ledger), the identical
    templated merge subject IS trusted for atlas."""
    from pyforge.marshal.dispatch_supervisor.__main__ import gather_dispatch_git_facts

    subjects = ("Merge 22.11 into main",)
    vcs = _SubjectsVcs(tmp_path, subjects)

    owned = Entry(1, "Owned", v6_key="22-11-atlas-owns-this-one", plan=Plan("built"))
    build_store(tmp_path, [Initiative("atlas", epics=(Epic(1, "Epic", entries=(owned,)),))])
    fs = FakeFs()

    worktree = dispatch_core.dispatch_worktree_path(tmp_path, _ATLAS, "22.11")
    kwargs = dict(
        fs=fs,
        repo_root=tmp_path,
        worktree=worktree,
        story_key="22.11",
        project_slug=_ATLAS,
        baseline_head_sha="baseline0001",
        merge_subject_template="Merge {key} into main",
    )
    facts = gather_dispatch_git_facts(vcs, **kwargs)

    class _MovedHeadSubjectsVcs(_SubjectsVcs):
        def worktree_head_sha(self, _worktree: Path) -> str:
            return "moved0002"

    facts_moved = gather_dispatch_git_facts(_MovedHeadSubjectsVcs(tmp_path, subjects), **kwargs)

    assert facts.story_merged_on_main is False
    assert facts_moved.story_merged_on_main is True


def test_gather_dispatch_git_facts_missing_ledger_fails_closed(
    tmp_path: Path,
) -> None:
    """No ledger on disk (not yet provisioned, or an unrelated read
    failure) must degrade to trusting NOTHING from the templated shape --
    the safe direction, mirroring today's fix rather than reopening the
    original unscoped bug as an error-path fallback."""
    from pyforge.marshal.dispatch_supervisor.__main__ import gather_dispatch_git_facts

    subjects = ("Merge 22.11 into main",)
    vcs = _SubjectsVcs(tmp_path, subjects)
    fs = FakeFs()

    facts = gather_dispatch_git_facts(
        vcs,
        fs=fs,
        repo_root=tmp_path,
        worktree=dispatch_core.dispatch_worktree_path(tmp_path, _ATLAS, "22.11"),
        story_key="22.11",
        project_slug=_ATLAS,
        baseline_head_sha="baseline0001",
        merge_subject_template="Merge {key} into main",
    )

    assert facts.story_merged_on_main is False


def test_branch_and_worktree_path_sanitize_the_key_identically(
    tmp_path: Path,
) -> None:
    """Attribution compares a branch-derived decision against a path-derived
    location, so the two must sanitize the story key the same way. Real keys
    render untouched; a key needing sanitization still agrees."""
    for key in ("22.9", "20.2", "12.1"):
        assert dispatch_core.dispatch_worktree_branch(_ATLAS, key) == (f"dispatch/{_ATLAS}/{key}")
        assert dispatch_core.dispatch_worktree_path(tmp_path, _ATLAS, key).name == (f"dispatch-{_ATLAS}-{key}")

    dirty = "20.1 rc/1"
    branch = dispatch_core.dispatch_worktree_branch(_ATLAS, dirty)
    worktree = dispatch_core.dispatch_worktree_path(tmp_path, _ATLAS, dirty)
    # One key, one segment on both sides -- no stray path/ref separator.
    assert branch == f"dispatch/{_ATLAS}/20.1-rc-1"
    assert worktree.name == f"dispatch-{_ATLAS}-20.1-rc-1"

    # And the two still agree at the attribution site: a legacy branch
    # checked out at THIS station's (sanitized) worktree path resolves.
    vcs = RecordingVcs(tmp_path)
    legacy = dispatch_core.legacy_dispatch_worktree_branch(dirty)
    vcs.worktrees[legacy] = worktree
    resolution = dispatch_core.resolve_dispatch_branch(vcs, tmp_path, slug=_ATLAS, story_key=dirty)
    assert resolution.refusal is None
    assert resolution.resolved == legacy
    assert resolution.legacy is True


def test_traversal_segments_can_never_escape_the_branch_name() -> None:
    """A slug or key carrying `..` or `/` neither splits the ref into extra
    components nor traverses -- this is now the single security-relevant
    derivation site."""
    assert dispatch_core.dispatch_worktree_branch("..", "..") == "dispatch/project/story"
    # `git check-ref-format` rejects `..` anywhere in a ref, so the dot run
    # collapses rather than surviving inside a segment.
    assert dispatch_core.dispatch_worktree_branch("a/../b", "1.2") == "dispatch/a-.-b/1.2"
    assert dispatch_core.dispatch_worktree_branch(_ATLAS, "") == f"dispatch/{_ATLAS}/story"
    assert dispatch_core.legacy_dispatch_worktree_branch("..") == "marshal/story"
    # ... and no rendered segment ever carries a traversal or a separator.
    for segment in dispatch_core.dispatch_worktree_branch("../x", "../y").split("/"):
        assert ".." not in segment and segment not in (".", "")


def test_only_one_dispatch_branch_derivation_site() -> None:
    """AC-3's guard: fail on a SECOND site that builds a dispatch branch
    string. ``core/dispatch.py`` owns both the station-scoped and the legacy
    spellings; anywhere else must import them."""
    import re

    import pyforge.marshal

    package_file = pyforge.marshal.__file__
    assert package_file is not None
    package_dir = Path(package_file).resolve().parent
    owner = package_dir / "core" / "dispatch.py"

    # Two shapes a second derivation site can take:
    # (a) a quoted literal that OPENS with a branch prefix and interpolates
    #     -- f"dispatch/{slug}...", f"marshal/{key}", "marshal/%s" % key --
    #     but NOT a path such as ".marshal/plan.json", which does not start
    #     with the prefix;
    # (b) referencing a branch-prefix constant and rebuilding the name from
    #     it -- either marshal's own private aliases or `pyforge.core.
    #     landing_evidence.DISPATCH_BRANCH_PREFIX`, which owns the literal
    #     for BOTH packages (marshal mints these branches, pyforge-core's
    #     landing grammar recognizes them).
    derivation = re.compile(
        r"""["'](?:dispatch|marshal)/(?:\{|%s)"""
        r"""|_?(?:LEGACY_)?DISPATCH_BRANCH_PREFIX"""
    )

    offenders = sorted(
        str(path.relative_to(package_dir))
        for path in package_dir.rglob("*.py")
        if path != owner and derivation.search(path.read_text(encoding="utf-8"))
    )
    assert offenders == [], (
        "dispatch branch names must be derived only by "
        f"core/dispatch.py::dispatch_worktree_branch; second site(s) in {offenders}"
    )
    # The guard genuinely fires on every shape it claims to catch, and does
    # not fire on the `.marshal/` state-dir paths that live all over seed/.
    for caught in (
        'f"dispatch/{slug}/{story_key}"',
        'f"marshal/{story_key}"',
        '"marshal/%s" % story_key',
        'f"{_DISPATCH_BRANCH_PREFIX}/{slug}/{key}"',
        "_LEGACY_DISPATCH_BRANCH_PREFIX",
        "from pyforge.core.landing_evidence import DISPATCH_BRANCH_PREFIX",
    ):
        assert derivation.search(caught), caught
    assert derivation.search('".marshal/plan.json"') is None


# --------------------------------------------------------------------------
# Story 22.11: `dispatch <slug> --stories k1,k2,...` chains an explicit
# sequence via the same machinery `drain` uses (FR-193 CAP-10)
# --------------------------------------------------------------------------


def test_dispatch_refuses_when_neither_story_nor_stories_given(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture
) -> None:
    import json

    _init_git_repo(tmp_path)
    monkeypatch.chdir(tmp_path)
    args = argparse.Namespace(slug="pyforge-marshal", story=None, stories=None, format="json")
    code = run_dispatch(
        args, fs=FakeFs(), vcs=FakeVcs(tmp_path), build_harness=FakeBuildHarness(), process=FakeProcess()
    )
    assert code != EXIT_OK
    payload = json.loads(capsys.readouterr().out)
    assert any(f["code"] == "MRS-DISP-032" for f in payload["findings"])


def test_dispatch_refuses_when_both_story_and_stories_given(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture
) -> None:
    import json

    _init_git_repo(tmp_path)
    monkeypatch.chdir(tmp_path)
    args = argparse.Namespace(slug="pyforge-marshal", story="22-11-fleet", stories="22-11-fleet", format="json")
    code = run_dispatch(
        args, fs=FakeFs(), vcs=FakeVcs(tmp_path), build_harness=FakeBuildHarness(), process=FakeProcess()
    )
    assert code != EXIT_OK
    payload = json.loads(capsys.readouterr().out)
    assert any(f["code"] == "MRS-DISP-032" for f in payload["findings"])


def test_dispatch_stories_dispatches_the_first_key_in_the_given_order(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """`dispatch <slug> --stories a,b` reuses `run_fleet_drain`'s own
    chaining/preflight/journal machinery -- no second implementation."""
    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    _seed_spec(tmp_path, slug, "22-11-fleet")
    _seed_spec(tmp_path, slug, "22-12-next")
    monkeypatch.chdir(tmp_path)
    # Marshal Story 139.26: the drain reads the ticket tree only; the station's feed is these rows.
    harness = FakeHarness({slug: (("22-11-fleet", "backlog"), ("22-12-next", "backlog"))})
    build_harness = FakeBuildHarness()
    args = argparse.Namespace(
        slug=slug,
        story=None,
        stories="22-12-next,22-11-fleet",
        format="json",
        max_in_flight=1,
    )
    with ticket_feed_from(harness):
        code = run_dispatch(
            args,
            fs=FakeFs(),
            vcs=FakeVcs(tmp_path),
            build_harness=build_harness,
            process=FakeProcess(),
            harness=harness,
        )
    assert code == EXIT_OK
    assert build_harness.calls
    assert build_harness.calls[0]["story_key"] == "22.12"


def test_dispatch_stories_refuses_an_unknown_key_before_any_worktree(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture
) -> None:
    import json

    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    _seed_spec(tmp_path, slug, "22-11-fleet")
    monkeypatch.chdir(tmp_path)
    # Marshal Story 139.26: the drain reads the ticket tree only; the station's feed is this row.
    harness = FakeHarness({slug: (("22-11-fleet", "backlog"),)})
    vcs = FakeVcs(tmp_path)
    build_harness = FakeBuildHarness()
    args = argparse.Namespace(slug=slug, story=None, stories="22-11-fleet,99-9-ghost", format="json")
    with ticket_feed_from(harness):
        code = run_dispatch(
            args, fs=FakeFs(), vcs=vcs, build_harness=build_harness, process=FakeProcess(), harness=harness
        )
    assert code != EXIT_OK
    payload = json.loads(capsys.readouterr().out)
    assert any(f["code"] == "MRS-DISP-032" for f in payload["findings"])
    # Nothing was provisioned: no worktree add, no session launch.
    assert vcs.added == []
    assert build_harness.calls == []


_DONE_SPEC = (
    "---\nstatus: done\nfollowup_review_recommended: false\ndifficulty: medium\n---\n# spec\n"
    + _BINDING_VERIFICATION_TAIL
)
_READY_SPEC = "---\nstatus: ready-for-dev\ndifficulty: medium\n---\n# spec\n" + _BINDING_VERIFICATION_TAIL


def _write_worktree_spec(repo: Path, slug: str, story: str, text: str) -> Path:
    from pyforge.marshal.core.identity import normalize, render_feed_key

    plan = seed_ticket(repo, slug, story)
    feed = render_feed_key(normalize(story))
    worktree = dispatch_core.dispatch_worktree_path(repo, slug, feed)
    dest = worktree / plan.relative_to(repo)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(text, encoding="utf-8")
    return worktree


def test_done_spec_does_not_launch_harness(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Story 29.2: worktree spec done + follow-up false → 0 harness launches."""
    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    story = "13-2-recipe-refresh"
    worktree = _write_worktree_spec(tmp_path, slug, story, _DONE_SPEC)
    monkeypatch.chdir(tmp_path)
    harness = FakeBuildHarness()
    attempt = dispatch_once(
        slug=slug,
        story=story,
        fs=FakeFs(),
        vcs=FakeVcs(tmp_path),
        build_harness=harness,
        process=FakeProcess(),
    )
    assert harness.calls == []
    assert attempt.data.get("session_pid") is None
    codes = [f.code for f in attempt.findings]
    assert "MRS-DISP-040" in codes
    assert any("awaiting-operator" in f.message for f in attempt.findings)
    assert any(str(worktree) in f.message for f in attempt.findings)


_BLOCKED_SPEC = (
    '---\nstatus: blocked\nblocking_condition: "awaiting operator review"\ndifficulty: medium\n---\n# spec\n'
)


def test_a_backlog_worktree_spec_is_rewritten_before_launch_and_journaled(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A ticket plan is the build's to route: marshal writes no status into the worktree plan."""
    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    story = "83-8-dispatch-hands-a-session-a-story-status-bmad-build-auto-recognizes"
    primary_spec = seed_ticket(tmp_path, slug, story)
    worktree = _write_worktree_spec(tmp_path, slug, story, _BACKLOG_SPEC)
    worktree_spec = worktree / primary_spec.relative_to(tmp_path)
    monkeypatch.chdir(tmp_path)
    fs = FakeFs()
    harness = FakeBuildHarness()
    dispatch_once(
        slug=slug,
        story=story,
        fs=fs,
        vcs=FakeVcs(tmp_path),
        build_harness=harness,
        process=FakeProcess(),
    )
    assert len(harness.calls) == 1
    assert parse_spec_status(worktree_spec.read_text(encoding="utf-8")) == "backlog"
    assert parse_spec_status(primary_spec.read_text(encoding="utf-8")) == "ready-for-dev"
    intent = _launch_intent(fs)
    assert "spec_status_rewrite" not in intent


def test_launch_without_the_backlog_rewrite_leaves_the_worktree_spec_at_backlog(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Story 83.8 mutation: disabling the rewrite leaves ``backlog`` on disk and off the journal."""
    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    story = "83-8-dispatch-hands-a-session-a-story-status-bmad-build-auto-recognizes"
    primary_spec = seed_ticket(tmp_path, slug, story)
    worktree = _write_worktree_spec(tmp_path, slug, story, _BACKLOG_SPEC)
    worktree_spec = worktree / primary_spec.relative_to(tmp_path)
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(
        dispatch_core,
        "rewrite_worktree_spec_status_for_bmad_build_auto",
        lambda text: (text, None),
    )
    fs = FakeFs()
    dispatch_once(
        slug=slug,
        story=story,
        fs=fs,
        vcs=FakeVcs(tmp_path),
        build_harness=FakeBuildHarness(),
        process=FakeProcess(),
    )
    assert parse_spec_status(worktree_spec.read_text(encoding="utf-8")) == "backlog"
    assert "spec_status_rewrite" not in _launch_intent(fs)


def test_blocked_spec_does_not_relaunch_harness(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Story 51.4: worktree spec status: blocked -> MRS-DISP-045, 0 launches, no CAP-4 land attempt."""
    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    story = "13-2-recipe-refresh"
    _write_worktree_spec(tmp_path, slug, story, _BLOCKED_SPEC)
    monkeypatch.chdir(tmp_path)
    harness = FakeBuildHarness()
    attempt = dispatch_once(
        slug=slug,
        story=story,
        fs=FakeFs(),
        vcs=FakeVcs(tmp_path),
        build_harness=harness,
        process=FakeProcess(),
    )
    assert harness.calls == []
    assert attempt.data.get("harness_blocked_no_relaunch") is True
    assert attempt.data.get("land_verdict") is None
    codes = [f.code for f in attempt.findings]
    assert "MRS-DISP-045" in codes
    [finding] = [f for f in attempt.findings if f.code == "MRS-DISP-045"]
    assert "status: blocked" in finding.message
    assert "awaiting operator review" in finding.message


def test_dirty_pr_land_fail_names_pr_and_does_not_relaunch(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """41.2-shaped: DIRTY PR → MRS-DISP-040 names the PR, launch count 0."""
    from pyforge.marshal.cli import dispatch as dispatch_module

    slug = "pyforge-steward"
    _init_git_repo(tmp_path, scope_slug=slug)
    story = "41-2-query-plane"
    _write_worktree_spec(tmp_path, slug, story, _DONE_SPEC)
    pr_url = "https://github.com/rxm7706/local-recipes/pull/1017"
    monkeypatch.setattr(
        dispatch_module,
        "_attempt_harness_done_cap4",
        lambda **_kwargs: (DispatchLandingVerdict.REFUSED, pr_url, None),
    )
    monkeypatch.chdir(tmp_path)
    harness = FakeBuildHarness()
    attempt = dispatch_once(
        slug=slug,
        story=story,
        fs=FakeFs(),
        vcs=FakeVcs(tmp_path),
        build_harness=harness,
        process=FakeProcess(),
    )
    assert harness.calls == []
    [finding] = [f for f in attempt.findings if f.code == "MRS-DISP-040"]
    assert "1017" in finding.message
    assert "CHAIN" in finding.message


_IN_PROGRESS_SPEC = "---\nstatus: in-progress\ndifficulty: medium\n---\n# spec\n"


def _seed_refused_dispatch_land_run(
    repo: Path,
    slug: str,
    *,
    run_id: str,
    story_key: str,
) -> None:
    from pyforge.marshal.core.identity import render_feed_key
    from pyforge.marshal.core.journal import JournalEntryId, Phase, build_entry, prepare_for_write

    feed = render_feed_key(dispatch_core.normalize(story_key))
    run_dir = dispatch_core.dispatch_run_dir(repo, slug, run_id)
    run_dir.mkdir(parents=True, exist_ok=True)
    land_intent_id = JournalEntryId("w", 1)
    entries = (
        build_entry(
            id=JournalEntryId("w", 0),
            ts="2026-10-02T12:00:00.000Z",
            run_id=run_id,
            kind=dispatch_core.KIND_DISPATCH_LAUNCH,
            phase=Phase.INTENT,
            payload={"story_key": feed, "harness_profile": "claude"},
        ),
        build_entry(
            id=land_intent_id,
            ts="2026-10-02T12:00:00.500Z",
            run_id=run_id,
            kind=dispatch_core.KIND_DISPATCH_LAND,
            phase=Phase.INTENT,
            payload={"verdict": "refused"},
        ),
        build_entry(
            id=JournalEntryId("w", 2),
            ts="2026-10-02T12:00:01.000Z",
            run_id=run_id,
            kind=dispatch_core.KIND_DISPATCH_LAND,
            phase=Phase.OUTCOME,
            intent_id=land_intent_id,
            payload={
                "verdict": "refused",
                "ok": False,
                "land_findings": [
                    {
                        "code": "MRS-DISP-056",
                        "severity": "error",
                        "message": "check run blocks the landing",
                    }
                ],
            },
        ),
    )
    (run_dir / "journal.jsonl").write_text(
        "".join(prepare_for_write(entry).line.rstrip("\n") + "\n" for entry in entries),
        encoding="utf-8",
    )


def _seed_held_for_review_dispatch_land_run(
    repo: Path,
    slug: str,
    *,
    run_id: str,
    story_key: str,
    pr_number: int = 1796,
) -> None:
    from pyforge.marshal.core.identity import render_feed_key
    from pyforge.marshal.core.journal import JournalEntryId, Phase, build_entry, prepare_for_write

    feed = render_feed_key(dispatch_core.normalize(story_key))
    run_dir = dispatch_core.dispatch_run_dir(repo, slug, run_id)
    run_dir.mkdir(parents=True, exist_ok=True)
    land_intent_id = JournalEntryId("w", 1)
    entries = (
        build_entry(
            id=JournalEntryId("w", 0),
            ts="2026-10-02T12:00:00.000Z",
            run_id=run_id,
            kind=dispatch_core.KIND_DISPATCH_LAUNCH,
            phase=Phase.INTENT,
            payload={"story_key": feed, "harness_profile": "claude"},
        ),
        build_entry(
            id=land_intent_id,
            ts="2026-10-02T12:00:00.500Z",
            run_id=run_id,
            kind=dispatch_core.KIND_DISPATCH_LAND,
            phase=Phase.INTENT,
            payload={},
        ),
        build_entry(
            id=JournalEntryId("w", 2),
            ts="2026-10-02T12:00:01.000Z",
            run_id=run_id,
            kind=dispatch_core.KIND_DISPATCH_LAND,
            phase=Phase.OUTCOME,
            intent_id=land_intent_id,
            payload={
                "verdict": "held-for-review",
                "ok": True,
                "pr_number": pr_number,
            },
        ),
    )
    (run_dir / "journal.jsonl").write_text(
        "".join(prepare_for_write(entry).line.rstrip("\n") + "\n" for entry in entries),
        encoding="utf-8",
    )


def test_in_progress_spec_with_refused_landing_journal_is_land_only(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Story 89.1: in-progress after refused dispatch-land → MRS-DISP-063, not CAP-4."""
    from pyforge.marshal.cli import dispatch as dispatch_module

    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    story = "83-7-redispatch"
    _write_worktree_spec(tmp_path, slug, story, _IN_PROGRESS_SPEC)
    _seed_refused_dispatch_land_run(
        tmp_path,
        slug,
        run_id="pyforge-marshal-20261002T120000000Z-deadbeef",
        story_key=story,
    )
    monkeypatch.setattr(
        dispatch_module,
        "_attempt_harness_done_cap4",
        lambda **_kwargs: (_ for _ in ()).throw(AssertionError("CAP-4 must not run")),
    )
    monkeypatch.chdir(tmp_path)
    harness = FakeBuildHarness()
    attempt = dispatch_once(
        slug=slug,
        story=story,
        fs=FakeFs(),
        vcs=FakeVcs(tmp_path),
        build_harness=harness,
        process=FakeProcess(),
    )
    assert harness.calls == []
    assert attempt.data.get("harness_done_land_only") is not True
    assert any(f.code == "MRS-DISP-063" for f in attempt.findings)


def test_in_progress_spec_with_held_landing_journal_is_land_only(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Story 89.1: in-progress after held dispatch-land → MRS-DISP-063."""
    from pyforge.marshal.cli import dispatch as dispatch_module

    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    story = "83-18-redispatch"
    _write_worktree_spec(tmp_path, slug, story, _IN_PROGRESS_SPEC)
    _seed_held_for_review_dispatch_land_run(
        tmp_path,
        slug,
        run_id="pyforge-marshal-20261003T120000000Z-heldbeef",
        story_key=story,
    )
    monkeypatch.setattr(
        dispatch_module,
        "_attempt_harness_done_cap4",
        lambda **_kwargs: (_ for _ in ()).throw(AssertionError("CAP-4 must not run")),
    )
    monkeypatch.chdir(tmp_path)
    harness = FakeBuildHarness()
    attempt = dispatch_once(
        slug=slug,
        story=story,
        fs=FakeFs(),
        vcs=FakeVcs(tmp_path),
        build_harness=harness,
        process=FakeProcess(),
    )
    assert harness.calls == []
    assert attempt.data.get("harness_done_land_only") is not True
    assert any(f.code == "MRS-DISP-063" for f in attempt.findings)


_IN_REVIEW_SPEC = "---\nstatus: in-review\ndifficulty: medium\n---\n# spec\n"


def test_in_review_spec_with_refused_landing_journal_still_land_only(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Story 83.7 / 89.1: in-review with refused dispatch-land still takes CAP-4."""
    from pyforge.marshal.cli import dispatch as dispatch_module

    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    story = "83-7-in-review"
    _write_worktree_spec(tmp_path, slug, story, _IN_REVIEW_SPEC)
    _seed_refused_dispatch_land_run(
        tmp_path,
        slug,
        run_id="pyforge-marshal-20261002T120000000Z-deadbeef",
        story_key=story,
    )
    monkeypatch.setattr(
        dispatch_module,
        "_attempt_harness_done_cap4",
        lambda **_kwargs: (DispatchLandingVerdict.LANDED, "PR #83", None),
    )
    monkeypatch.chdir(tmp_path)
    harness = FakeBuildHarness()
    attempt = dispatch_once(
        slug=slug,
        story=story,
        fs=FakeFs(),
        vcs=FakeVcs(tmp_path),
        build_harness=harness,
        process=FakeProcess(),
    )
    assert harness.calls == []
    assert attempt.data["harness_done_land_only"] is True
    assert attempt.data["land_verdict"] == "landed"


def test_in_progress_spec_without_landing_journal_still_launches(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Story 83.7: no journaled landing attempt → session launches as before."""
    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    story = "83-7-fresh"
    _write_worktree_spec(tmp_path, slug, story, _IN_PROGRESS_SPEC)
    monkeypatch.chdir(tmp_path)
    harness = FakeBuildHarness()
    dispatch_once(
        slug=slug,
        story=story,
        fs=FakeFs(),
        vcs=FakeVcs(tmp_path),
        build_harness=harness,
        process=FakeProcess(),
    )
    assert harness.calls


def test_ready_for_dev_with_refused_landing_journal_still_launches(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Story 83.7: operator send-back after a refused landing → session, not land-only."""
    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    story = "83-7-sent-back"
    _write_worktree_spec(
        tmp_path,
        slug,
        story,
        "---\nstatus: ready-for-dev\ndifficulty: medium\n---\n# spec\n",
    )
    _seed_refused_dispatch_land_run(
        tmp_path,
        slug,
        run_id="pyforge-marshal-20261003T120000000Z-cafebabe",
        story_key=story,
    )
    monkeypatch.chdir(tmp_path)
    harness = FakeBuildHarness()
    attempt = dispatch_once(
        slug=slug,
        story=story,
        fs=FakeFs(),
        vcs=FakeVcs(tmp_path),
        build_harness=harness,
        process=FakeProcess(),
    )
    assert harness.calls
    assert attempt.data.get("harness_done_land_only") is not True


def test_refused_land_only_retry_refuses_again_when_cap4_still_fails(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Story 89.1: in-progress after refused land cannot reach CAP-4 (MRS-DISP-063)."""
    from pyforge.marshal.cli import dispatch as dispatch_module

    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    story = "83-7-still-refused"
    _write_worktree_spec(tmp_path, slug, story, _IN_PROGRESS_SPEC)
    _seed_refused_dispatch_land_run(
        tmp_path,
        slug,
        run_id="pyforge-marshal-20261002T130000000Z-cafebabe",
        story_key=story,
    )
    monkeypatch.setattr(
        dispatch_module,
        "_attempt_harness_done_cap4",
        lambda **_kwargs: (_ for _ in ()).throw(AssertionError("CAP-4 must not run")),
    )
    monkeypatch.chdir(tmp_path)
    harness = FakeBuildHarness()
    attempt = dispatch_once(
        slug=slug,
        story=story,
        fs=FakeFs(),
        vcs=FakeVcs(tmp_path),
        build_harness=harness,
        process=FakeProcess(),
    )
    assert harness.calls == []
    assert any(f.code == "MRS-DISP-063" for f in attempt.findings)


def test_harness_done_lands_via_cap4_without_second_session(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """When CAP-4 can land, no second session and no MRS-DISP-040."""
    from pyforge.marshal.cli import dispatch as dispatch_module

    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    story = "29-2-cap4-only"
    _write_worktree_spec(tmp_path, slug, story, _DONE_SPEC)
    monkeypatch.setattr(
        dispatch_module,
        "_attempt_harness_done_cap4",
        lambda **_kwargs: (DispatchLandingVerdict.LANDED, "PR #9", None),
    )
    monkeypatch.chdir(tmp_path)
    harness = FakeBuildHarness()
    attempt = dispatch_once(
        slug=slug,
        story=story,
        fs=FakeFs(),
        vcs=FakeVcs(tmp_path),
        build_harness=harness,
        process=FakeProcess(),
    )
    assert harness.calls == []
    assert attempt.data["land_verdict"] == "landed"
    assert all(f.code != "MRS-DISP-040" for f in attempt.findings)


def test_harness_done_land_carries_the_landing_checks_record_into_the_command_data(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Story 80.1 (CAP-284): a refused landing is re-run through the harness-done path, so the check
    wait's record on the landing envelope must reach this command's data -- not be discarded."""
    from pyforge.marshal.cli import dispatch as dispatch_module
    from pyforge.marshal.core.model import build_envelope
    from pyforge.marshal.core.verdict import compute_verdict

    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    story = "80-1-checks-record"
    _write_worktree_spec(tmp_path, slug, story, _DONE_SPEC)
    record = {
        "head_sha": "abc123",
        "outcome": "green",
        "polls": 2,
        "waited_seconds": 60.0,
        "runs": [{"name": "Lint / ruff", "status": "completed", "conclusion": "success"}],
    }
    envelope = build_envelope(
        command="dispatch land",
        verdict=compute_verdict(()),
        data={"landing_checks": record},
        findings=(),
    )
    monkeypatch.setattr(
        dispatch_module,
        "_attempt_harness_done_cap4",
        lambda **_kwargs: (DispatchLandingVerdict.LANDED, "PR #9", envelope),
    )
    monkeypatch.chdir(tmp_path)
    attempt = dispatch_once(
        slug=slug,
        story=story,
        fs=FakeFs(),
        vcs=FakeVcs(tmp_path),
        build_harness=FakeBuildHarness(),
        process=FakeProcess(),
    )
    assert attempt.data["land_verdict"] == "landed"
    assert attempt.data["landing_checks"] == record


def test_harness_done_land_carries_marked_ready_for_review_into_command_data(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Story 94.2: land-only copies ``marked_ready_for_review`` from the landing envelope."""
    from pyforge.marshal.cli import dispatch as dispatch_module
    from pyforge.marshal.core.model import build_envelope
    from pyforge.marshal.core.verdict import compute_verdict

    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    story = "94-2-marked-ready"
    _write_worktree_spec(tmp_path, slug, story, _DONE_SPEC)
    envelope = build_envelope(
        command="dispatch land",
        verdict=compute_verdict(()),
        data={"marked_ready_for_review": True},
        findings=(),
    )
    monkeypatch.setattr(
        dispatch_module,
        "_attempt_harness_done_cap4",
        lambda **_kwargs: (DispatchLandingVerdict.LANDED, "PR #9", envelope),
    )
    monkeypatch.chdir(tmp_path)
    attempt = dispatch_once(
        slug=slug,
        story=story,
        fs=FakeFs(),
        vcs=FakeVcs(tmp_path),
        build_harness=FakeBuildHarness(),
        process=FakeProcess(),
    )
    assert attempt.data["land_verdict"] == "landed"
    assert attempt.data["marked_ready_for_review"] is True


def test_followup_true_still_launches(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    story = "29-1-followup"
    followup = "---\nstatus: built\nfollowup_review_recommended: true\ndifficulty: medium\n---\n# spec\n"
    worktree = _write_worktree_spec(tmp_path, slug, story, followup)
    vcs = _OriginVcs(tmp_path, ledger_at_origin="# Deferred work\n\nnothing carried\n")
    vcs.worktrees[dispatch_core.dispatch_worktree_branch(slug, "29.1")] = worktree
    monkeypatch.chdir(tmp_path)
    harness = FakeBuildHarness()
    dispatch_once(
        slug=slug,
        story=story,
        fs=FakeFs(),
        vcs=vcs,
        build_harness=harness,
        process=FakeProcess(),
    )
    assert harness.calls


# --- Story 73.1 (CAP-281): a launch on a `done` spec that still recommends a review is a follow-up run ---

_FOLLOWUP_SLUG = "pyforge-marshal"
_FOLLOWUP_STORY = "51-2-the-landing-record"
_FOLLOWUP_SPEC = (
    "---\nstatus: done\nfollowup_review_recommended: true\ndifficulty: medium\n---\n# spec\n"
    + _BINDING_VERIFICATION_TAIL
)
_ORIGIN_TIP = "0f1e2d3c4b5a69788796a5b4c3d2e1f001122334"
_FOLLOWUP_LEDGER_REL = (planning_store.initiative_dir(Path(), _FOLLOWUP_SLUG) / "deferred-work-ledger.md").as_posix()


def _followup_ledger_text(*, status: str = "open") -> str:
    """A station ledger holding the ``DW-FRR-51-2`` row exactly as finalize's carry renders it (Story 66.1)."""
    from pyforge.marshal.core import deferred_work

    candidate = deferred_work.followup_review_candidate(
        _FOLLOWUP_SPEC,
        dispatch_core.normalize(_FOLLOWUP_STORY),
        f"_bmad-output/projects/{_FOLLOWUP_SLUG}/planning-artifacts/specs/spec-{_FOLLOWUP_STORY}.md",
    )
    assert candidate is not None
    row = deferred_work.render_followup_review_entry(candidate, promoted_date="2026-09-28")
    return "# Deferred work\n\n" + row.replace("status: open", f"status: {status}")


class _OriginVcs(FakeVcs):
    """``FakeVcs`` with the three ``origin/main`` reads a follow-up launch makes: the fetch, the tip and the
    station's deferred-work ledger as ``origin/main`` holds it. ``calls`` logs them in order."""

    def __init__(
        self,
        repo_root: Path,
        *,
        ledger_at_origin: str | None = None,
        fetch_raises: bool = False,
        tip_raises: bool = False,
        ledger_raises: bool = False,
    ) -> None:
        super().__init__(repo_root)
        self.ledger_at_origin = ledger_at_origin
        self._fetch_raises, self._tip_raises, self._ledger_raises = fetch_raises, tip_raises, ledger_raises
        self.calls: list[tuple[str, ...]] = []

    def fetch(self, _repo_root: Path, remote: str, ref: str) -> None:
        self.calls.append(("fetch", remote, ref))
        if self._fetch_raises:
            raise VcsCommandError("git fetch failed (test double)")

    def merge_base(self, _repo_root: Path, a: str, b: str) -> str:
        self.calls.append(("merge_base", a, b))
        if self._tip_raises:
            raise VcsCommandError("git merge-base failed (test double)")
        return _ORIGIN_TIP

    def file_text_at_ref(self, _repo_root: Path, ref: str, path: str) -> str | None:
        self.calls.append(("file_text_at_ref", ref, path))
        if self._ledger_raises:
            raise VcsCommandError("git show failed (test double)")
        return self.ledger_at_origin if path == _FOLLOWUP_LEDGER_REL else None


def _plant_ticket_worktree(repo: Path, slug: str, story: str, plan_text: str) -> Path:
    """A reused dispatch worktree whose plan carries ``plan_text``. The checkout plan stays startable."""
    from pyforge.marshal.core.identity import normalize, render_feed_key

    plan = seed_ticket(repo, slug, story)
    feed = render_feed_key(normalize(story))
    worktree = dispatch_core.dispatch_worktree_path(repo, slug, feed)
    copy_store_into_worktree(repo, worktree)
    dest = worktree / plan.relative_to(repo)
    dest.write_text(plan_text, encoding="utf-8")
    return worktree


def _seed_followup_spec(repo: Path, text: str = _FOLLOWUP_SPEC) -> Path:
    """A startable checkout ticket and a reused worktree whose plan is ``text``. Returns the initiative folder."""
    # Ticket follow-up is a ``built`` plan. The v6 fixtures still say ``done``.
    planted = text.replace("status: done", "status: built", 1) if "status: done" in text else text
    _plant_ticket_worktree(repo, _FOLLOWUP_SLUG, _FOLLOWUP_STORY, planted)
    return planning_store.initiative_dir(repo, _FOLLOWUP_SLUG)


def _launch_intent(fs: FakeFs) -> dict:
    """The payload of the launch INTENT the fake fs journaled."""
    for _path, line, _fsync in fs.appended:
        entry = json.loads(line)
        if entry["kind"] == "dispatch-launch" and entry["phase"] == "intent":
            return entry["payload"]
    raise AssertionError("no dispatch-launch INTENT was journaled")


def _launch_followup_story(repo: Path, monkeypatch: pytest.MonkeyPatch, vcs: FakeVcs | None = None):
    _init_git_repo(repo, scope_slug=_FOLLOWUP_SLUG)
    monkeypatch.chdir(repo)
    fs = FakeFs()
    harness = FakeBuildHarness()
    vcs = vcs if vcs is not None else _OriginVcs(repo, ledger_at_origin=_followup_ledger_text())
    from pyforge.marshal.core.identity import normalize, render_feed_key

    feed = render_feed_key(normalize(_FOLLOWUP_STORY))
    worktree = dispatch_core.dispatch_worktree_path(repo, _FOLLOWUP_SLUG, feed)
    if worktree.is_dir():
        vcs.worktrees[dispatch_core.dispatch_worktree_branch(_FOLLOWUP_SLUG, feed)] = worktree
    attempt = dispatch_once(
        slug=_FOLLOWUP_SLUG,
        story=_FOLLOWUP_STORY,
        fs=fs,
        vcs=vcs,
        build_harness=harness,
        process=FakeProcess(),
    )
    return fs, harness, attempt, vcs


def test_dispatch_launch_intent_carries_marshal_and_harness_versions(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Story 86.3 (DW-FU-3-3-9): dispatch-launch intent records both version fields."""
    from pyforge.marshal.cli import main as marshal_main

    _init_git_repo(tmp_path, scope_slug=_FOLLOWUP_SLUG)
    _seed_followup_spec(tmp_path)
    fs, _harness, _attempt, _vcs = _launch_followup_story(tmp_path, monkeypatch)
    payload = _launch_intent(fs)
    assert payload["marshal_version"] == marshal_main.__version__
    assert isinstance(payload["harness_version"], (str, type(None)))


def test_a_follow_up_review_launch_journals_the_marker_with_the_open_row(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _init_git_repo(tmp_path, scope_slug=_FOLLOWUP_SLUG)
    _seed_followup_spec(tmp_path)

    fs, harness, attempt, _vcs = _launch_followup_story(tmp_path, monkeypatch)

    # `bmad-build-auto` is launched on the `done` spec, and the INTENT names the row it serves.
    assert len(harness.calls) == 1
    assert attempt.data["session_pid"] == 4242
    assert _launch_intent(fs)["followup_review"] == {"dw_id": "DW-FRR-51-2"}


def test_a_follow_up_review_launch_records_origin_mains_tip_on_the_intent(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _init_git_repo(tmp_path, scope_slug=_FOLLOWUP_SLUG)
    _seed_followup_spec(tmp_path)

    fs, _harness, _attempt, _vcs = _launch_followup_story(tmp_path, monkeypatch)

    assert _launch_intent(fs)["launch_origin_main_sha"] == _ORIGIN_TIP


def test_a_follow_up_review_launch_reads_origin_main_after_its_fetch_by_full_refname(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _init_git_repo(tmp_path, scope_slug=_FOLLOWUP_SLUG)
    _seed_followup_spec(tmp_path)

    _fs, _harness, _attempt, vcs = _launch_followup_story(tmp_path, monkeypatch)

    assert vcs.calls == [
        ("fetch", "origin", "main"),
        ("merge_base", ORIGIN_MAIN, ORIGIN_MAIN),
        ("file_text_at_ref", ORIGIN_MAIN, _FOLLOWUP_LEDGER_REL),
    ]


def test_a_follow_up_review_launch_reads_the_row_at_origin_main_not_the_primarys_copy(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The primary's working copy lags a carry's publish: here it holds no ledger at all, yet the row that
    ``origin/main`` carries is the one the INTENT names."""
    _init_git_repo(tmp_path, scope_slug=_FOLLOWUP_SLUG)
    planning = _seed_followup_spec(tmp_path)
    assert not (planning / "deferred-work-ledger.md").exists()

    fs, harness, _attempt, _vcs = _launch_followup_story(tmp_path, monkeypatch)

    assert len(harness.calls) == 1
    assert _launch_intent(fs)["followup_review"] == {"dw_id": "DW-FRR-51-2"}


def test_a_follow_up_review_launch_ignores_a_row_only_the_primarys_copy_carries(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _init_git_repo(tmp_path, scope_slug=_FOLLOWUP_SLUG)
    planning = _seed_followup_spec(tmp_path)
    (planning / "deferred-work-ledger.md").write_text(_followup_ledger_text(), encoding="utf-8")
    vcs = _OriginVcs(tmp_path, ledger_at_origin="# Deferred work\n\nnothing carried\n")

    fs, harness, _attempt, _vcs = _launch_followup_story(tmp_path, monkeypatch, vcs)

    assert len(harness.calls) == 1
    assert _launch_intent(fs)["followup_review"] == {"dw_id": None}


def test_a_follow_up_review_launch_without_a_row_journals_a_null_row_id(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _init_git_repo(tmp_path, scope_slug=_FOLLOWUP_SLUG)
    _seed_followup_spec(tmp_path)
    vcs = _OriginVcs(tmp_path, ledger_at_origin="# Deferred work\n\nnothing carried\n")

    fs, harness, _attempt, _vcs = _launch_followup_story(tmp_path, monkeypatch, vcs)

    assert len(harness.calls) == 1
    intent = _launch_intent(fs)
    assert intent["followup_review"] == {"dw_id": None}
    assert intent["launch_origin_main_sha"] == _ORIGIN_TIP


def test_a_follow_up_review_launch_without_a_ledger_at_origin_main_still_launches(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _init_git_repo(tmp_path, scope_slug=_FOLLOWUP_SLUG)
    _seed_followup_spec(tmp_path)

    fs, harness, _attempt, _vcs = _launch_followup_story(tmp_path, monkeypatch, _OriginVcs(tmp_path))

    assert len(harness.calls) == 1
    assert _launch_intent(fs)["followup_review"] == {"dw_id": None}


def test_a_follow_up_review_launch_does_not_name_a_closed_row(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _init_git_repo(tmp_path, scope_slug=_FOLLOWUP_SLUG)
    _seed_followup_spec(tmp_path)
    vcs = _OriginVcs(tmp_path, ledger_at_origin=_followup_ledger_text(status="closed"))

    fs, _harness, _attempt, _vcs = _launch_followup_story(tmp_path, monkeypatch, vcs)

    assert _launch_intent(fs)["followup_review"] == {"dw_id": None}


def test_a_follow_up_review_launch_survives_an_unreadable_ledger(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _init_git_repo(tmp_path, scope_slug=_FOLLOWUP_SLUG)
    _seed_followup_spec(tmp_path)
    vcs = _OriginVcs(tmp_path, ledger_at_origin=_followup_ledger_text(), ledger_raises=True)

    fs, harness, _attempt, _vcs = _launch_followup_story(tmp_path, monkeypatch, vcs)

    assert len(harness.calls) == 1
    assert _launch_intent(fs)["followup_review"] == {"dw_id": None}


def test_a_follow_up_review_launch_survives_a_failed_fetch(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """The fetch is best effort, as ``dispatch land`` and the supervisor make it: the launch reads the
    last-fetched remote-tracking ref."""
    _init_git_repo(tmp_path, scope_slug=_FOLLOWUP_SLUG)
    _seed_followup_spec(tmp_path)
    vcs = _OriginVcs(tmp_path, ledger_at_origin=_followup_ledger_text(), fetch_raises=True)

    fs, harness, _attempt, _vcs = _launch_followup_story(tmp_path, monkeypatch, vcs)

    assert len(harness.calls) == 1
    intent = _launch_intent(fs)
    assert intent["followup_review"] == {"dw_id": "DW-FRR-51-2"}
    assert intent["launch_origin_main_sha"] == _ORIGIN_TIP


def test_a_follow_up_review_launch_is_refused_when_origin_main_cannot_be_resolved(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A follow-up run with no launch tip could not be judged by its own branch, so no session is launched."""
    _init_git_repo(tmp_path, scope_slug=_FOLLOWUP_SLUG)
    _seed_followup_spec(tmp_path)
    vcs = _OriginVcs(tmp_path, ledger_at_origin=_followup_ledger_text(), tip_raises=True)

    fs, harness, attempt, _vcs = _launch_followup_story(tmp_path, monkeypatch, vcs)

    assert harness.calls == []
    assert [line for _path, line, _fsync in fs.appended if "dispatch-launch" in line] == []
    refusal = [f for f in attempt.findings if f.code == "MRS-DISP-016"]
    assert len(refusal) == 1
    assert refusal[0].severity == Severity.ERROR
    assert "refs/remotes/origin/main" not in refusal[0].message  # the human form, not the refname
    assert "origin/main" in refusal[0].message


def test_a_done_spec_with_the_flag_false_journals_no_marker_and_stays_land_only(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Story 29.2's land-only path is unchanged: no harness launch, so no launch INTENT and no marker -- and
    no ``origin/main`` read the follow-up derivation would have made."""
    _init_git_repo(tmp_path, scope_slug=_FOLLOWUP_SLUG)
    _seed_followup_spec(tmp_path, _DONE_SPEC)
    monkeypatch.setattr(
        dispatch_module,
        "_attempt_harness_done_cap4",
        lambda **_kwargs: (DispatchLandingVerdict.LANDED, "PR #9", None),
    )

    fs, harness, attempt, vcs = _launch_followup_story(tmp_path, monkeypatch)

    assert harness.calls == []
    assert attempt.data["land_verdict"] == "landed"
    assert [line for _path, line, _fsync in fs.appended if "dispatch-launch" in line] == []
    assert vcs.calls == []


def test_a_normal_launch_journals_no_follow_up_marker_and_reads_nothing_from_origin(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _init_git_repo(tmp_path, scope_slug=_FOLLOWUP_SLUG)
    # Even with an open row for the story in the ledger, a spec that is not `done` is a normal run.
    _seed_followup_spec(tmp_path, _READY_SPEC)

    fs, harness, _attempt, vcs = _launch_followup_story(tmp_path, monkeypatch)

    assert len(harness.calls) == 1
    intent = _launch_intent(fs)
    assert "followup_review" not in intent
    assert "launch_origin_main_sha" not in intent
    assert vcs.calls == []


def test_a_done_spec_that_never_asked_for_a_review_is_not_a_follow_up_even_with_a_row(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The marker is derived from the spec's own frontmatter: a spec reading `status: done` with the flag
    absent is blocked by Story 29.2's gate, never launched as a review."""
    _init_git_repo(tmp_path, scope_slug=_FOLLOWUP_SLUG)
    _seed_followup_spec(tmp_path, "---\nstatus: done\ndifficulty: medium\n---\n# spec\n")
    monkeypatch.setattr(
        dispatch_module,
        "_attempt_harness_done_cap4",
        lambda **_kwargs: (DispatchLandingVerdict.LANDED, "PR #9", None),
    )

    fs, harness, _attempt, vcs = _launch_followup_story(tmp_path, monkeypatch)

    assert harness.calls == []
    assert [line for _path, line, _fsync in fs.appended if "dispatch-launch" in line] == []
    assert vcs.calls == []


# --- the derivation against real git: the tip is the fetched origin/main, the row is origin/main's -------


def _git_in(repo: Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True, text=True).stdout.strip()


def test_derive_followup_review_reads_the_fetched_origin_main_tip_and_ledger_against_real_git(tmp_path: Path) -> None:
    from pyforge.marshal.adapters.vcs_git import GitVcs

    remote, clone, other = tmp_path / "remote.git", tmp_path / "clone", tmp_path / "other"
    subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(remote)], check=True)
    for repo in (clone, other):
        subprocess.run(["git", "clone", "-q", str(remote), str(repo)], check=True, capture_output=True)
        _git_in(repo, "config", "user.email", "t@example.com")
        _git_in(repo, "config", "user.name", "T")
    (clone / "README.md").write_text("base\n", encoding="utf-8")
    _git_in(clone, "add", "-A")
    _git_in(clone, "commit", "-qm", "base")
    _git_in(clone, "push", "-q", "origin", "main")
    # A second clone publishes the carry: the row reaches origin/main while `clone` has not fetched it.
    _git_in(other, "pull", "-q", "origin", "main")
    ledger = other / _FOLLOWUP_LEDGER_REL
    ledger.parent.mkdir(parents=True)
    ledger.write_text(_followup_ledger_text(), encoding="utf-8")
    _git_in(other, "add", "-A")
    _git_in(other, "commit", "-qm", "carry the follow-up review row")
    _git_in(other, "push", "-q", "origin", "main")
    published_tip = _git_in(other, "rev-parse", "HEAD")
    assert _git_in(clone, "rev-parse", ORIGIN_MAIN) != published_tip  # not yet fetched

    marker = dispatch_module._derive_followup_review(
        vcs=GitVcs(),
        repo_root=clone,
        slug=_FOLLOWUP_SLUG,
        story_key=dispatch_core.normalize(_FOLLOWUP_STORY),
        spec_text=_FOLLOWUP_SPEC,
    )

    assert marker is not None
    # The launch's own fetch brought the carry in: the tip is the published one and the row is named,
    # although `clone`'s working copy never held the ledger.
    assert marker.launch_origin_main_sha == published_tip
    assert marker.dw_id == "DW-FRR-51-2"
    assert not (clone / _FOLLOWUP_LEDGER_REL).exists()


def test_derive_followup_review_is_none_for_a_spec_that_is_not_a_follow_up(tmp_path: Path) -> None:
    class _NoReads:
        def __getattr__(self, name: str):
            raise AssertionError(f"a normal launch must not touch vcs.{name}")

    for text in (_READY_SPEC, _DONE_SPEC):
        assert (
            dispatch_module._derive_followup_review(
                vcs=_NoReads(),  # type: ignore[arg-type]
                repo_root=tmp_path,
                slug=_FOLLOWUP_SLUG,
                story_key=dispatch_core.normalize(_FOLLOWUP_STORY),
                spec_text=text,
            )
            is None
        )


# --- the readers: each takes the marker off the run's launch INTENT and scopes its merge facts ---------

_READER_STORY = "51.11"
_READER_TIP_RANGE = f"{_ORIGIN_TIP}..{ORIGIN_MAIN}"
_READER_PR_MERGE = "Merge pull request #1477 from rxm7706/marshal/51-11-halt"
_READER_DONE = "---\nstatus: done\n---\n"
_READER_MARKER = FollowupReview(dw_id="DW-FRR-51-11", launch_origin_main_sha=_ORIGIN_TIP)
_MOVED_HEAD = "feedfacecafebabe0000000000000000deadbeef"


class _ReaderVcs(FakeVcs):
    """The story's FIRST merge is on ``origin/main`` (whole ref), and the launch-tip range is empty until the
    run's own merge reaches it (``own_merge``). Every ``commit_subjects`` read is logged."""

    def __init__(self, repo_root: Path, *, own_merge: bool = False, head_sha: str = "baseline0001") -> None:
        super().__init__(repo_root)
        self.subjects = {ORIGIN_MAIN: (_READER_PR_MERGE,), _READER_TIP_RANGE: (_READER_PR_MERGE,) if own_merge else ()}
        self.reads: list[str] = []
        self._head_sha = head_sha

    def worktree_head_sha(self, _worktree: Path) -> str:
        return self._head_sha

    def changed_files(self, _repo_root: Path, _worktree: Path, *, base: str):
        return ()

    def is_branch_merged(self, _repo_root: Path, branch: str, *, into: str, into_ref: str | None = None) -> bool:
        return False

    def commit_subjects(self, _repo_root: Path, ref: str):
        self.reads.append(ref)
        return self.subjects.get(ref, ())

    def file_text_at_ref(self, _repo_root: Path, ref: str, path: str) -> str | None:
        return _READER_DONE


class _AliveProcess:
    def __init__(self, alive: bool) -> None:
        self._alive = alive

    def is_alive(self, _pid: int) -> bool:
        return self._alive

    def process_start_time(self, _pid: int) -> float | None:
        return None


def _reader_effective():
    from types import SimpleNamespace

    return SimpleNamespace(merge_subject_template=SimpleNamespace(value="Merge {slug}/{key} into main"))


def _seed_reader_spec(tmp_path: Path) -> None:
    """The story's tracked spec, so the PR-merge subject's station branch can be corroborated against it."""
    plan = seed_ticket(tmp_path, _FOLLOWUP_SLUG, "51-11-halt")
    _plant_ticket_worktree(
        tmp_path, _FOLLOWUP_SLUG, "51-11-halt", _DONE_SPEC.replace("status: done", "status: built", 1)
    )
    journal_worktree = tmp_path / "wt"
    journal_worktree.mkdir(parents=True, exist_ok=True)
    copy_store_into_worktree(tmp_path, journal_worktree)
    global _READER_SPEC_REL
    _READER_SPEC_REL = plan.relative_to(tmp_path).as_posix()


def _reader_journal(tmp_path: Path, followup_review: FollowupReview | None):
    worktree = tmp_path / "wt"
    worktree.mkdir(parents=True, exist_ok=True)
    return dispatch_core.DispatchJournalFacts(
        story_key=_READER_STORY,
        session_pid=999999,
        model=None,
        launched_at=None,
        worktree_path=str(worktree),
        baseline_head_sha="baseline0001",
        followup_review=followup_review,
    )


def _reader_verdict(tmp_path: Path, vcs: _ReaderVcs, *, alive: bool, followup_review: FollowupReview | None):
    _seed_reader_spec(tmp_path)
    return dispatch_module.resolve_dispatch_session_verdict(
        fs=FakeFs(),
        vcs=vcs,
        process=_AliveProcess(alive),
        repo_root=tmp_path,
        slug=_FOLLOWUP_SLUG,
        journal=_reader_journal(tmp_path, followup_review),
        effective_policy=_reader_effective(),
    )


def test_the_journal_facts_read_the_marker_and_the_launch_tip_off_the_launch_intent(tmp_path: Path) -> None:
    from pyforge.marshal.core.journal import JournalEntryId, Phase, build_entry, prepare_for_write

    run_id = "pyforge-marshal-20261001T000000000Z-cafebabe"
    run_dir = dispatch_core.dispatch_run_dir(tmp_path, _FOLLOWUP_SLUG, run_id)
    run_dir.mkdir(parents=True)

    def _journal(payload: dict[str, object]) -> None:
        entry = build_entry(
            id=JournalEntryId("w", 0),
            ts="2026-10-01T00:00:00.000Z",
            run_id=run_id,
            kind=dispatch_core.KIND_DISPATCH_LAUNCH,
            phase=Phase.INTENT,
            payload=payload,
        )
        (run_dir / "journal.jsonl").write_text(prepare_for_write(entry).line.rstrip("\n") + "\n", encoding="utf-8")

    _journal({"story_key": _READER_STORY, **_READER_MARKER.to_intent_payload()})
    assert dispatch_module.gather_dispatch_journal_facts(FakeFs(), run_dir, run_id).followup_review == _READER_MARKER
    _journal({"story_key": _READER_STORY})
    assert dispatch_module.gather_dispatch_journal_facts(FakeFs(), run_dir, run_id).followup_review is None


def test_the_session_verdict_of_a_live_follow_up_run_is_not_completed_by_the_stories_first_merge(
    tmp_path: Path,
) -> None:
    vcs = _ReaderVcs(tmp_path)

    verdict = _reader_verdict(tmp_path, vcs, alive=True, followup_review=_READER_MARKER)

    assert verdict == DispatchSessionVerdict.LIVE
    assert vcs.reads == [_READER_TIP_RANGE]


def test_the_session_verdict_of_a_follow_up_run_completes_on_its_own_merge(tmp_path: Path) -> None:
    vcs = _ReaderVcs(tmp_path, own_merge=True, head_sha="moved0001")

    assert _reader_verdict(tmp_path, vcs, alive=True, followup_review=_READER_MARKER) == DispatchSessionVerdict.LIVE
    assert (
        _reader_verdict(tmp_path, vcs, alive=False, followup_review=_READER_MARKER) == DispatchSessionVerdict.COMPLETED
    )


def test_the_session_verdict_of_a_normal_run_is_still_completed_by_the_stories_merge(tmp_path: Path) -> None:
    vcs = _ReaderVcs(tmp_path, head_sha="moved0001")

    assert _reader_verdict(tmp_path, vcs, alive=True, followup_review=None) == DispatchSessionVerdict.LIVE
    assert _reader_verdict(tmp_path, vcs, alive=False, followup_review=None) == DispatchSessionVerdict.COMPLETED
    assert vcs.reads == [ORIGIN_MAIN, ORIGIN_MAIN]


_READER_SPEC_REL = f"_bmad-output/projects/{_FOLLOWUP_SLUG}/planning-artifacts/specs/spec-51-11-halt.md"


class _SpecOnlyVcs(_ReaderVcs):
    """No merge anywhere, and the whole diff is the story's own spec (head unmoved)."""

    def __init__(self, repo_root: Path) -> None:
        super().__init__(repo_root)
        self.subjects = {}

    def changed_files(self, _repo_root: Path, _worktree: Path, *, base: str):
        return (_READER_SPEC_REL,)


def test_a_dead_follow_up_runs_spec_only_diff_is_progress_where_a_normal_runs_is_narration(tmp_path: Path) -> None:
    """The narration path is dropped for a follow-up run: a diff of only its own spec is its record."""
    _seed_reader_spec(tmp_path)

    def _verdict(followup_review: FollowupReview | None):
        return dispatch_module.resolve_dispatch_session_verdict(
            fs=FakeFs(),
            vcs=_SpecOnlyVcs(tmp_path),
            process=_AliveProcess(False),
            repo_root=tmp_path,
            slug=_FOLLOWUP_SLUG,
            journal=_reader_journal(tmp_path, followup_review),
            effective_policy=_reader_effective(),
            spec_relative_path=_READER_SPEC_REL,
        )

    assert _verdict(None) == DispatchSessionVerdict.FAILED
    assert _verdict(_READER_MARKER) == DispatchSessionVerdict.STOPPED_EXTERNALLY


def test_the_live_evidence_of_a_follow_up_run_gathers_with_the_launch_tip_scope(tmp_path: Path) -> None:
    _seed_reader_spec(tmp_path)
    vcs = _ReaderVcs(tmp_path)

    evidence = dispatch_module._live_dispatch_evidence(
        journal=_reader_journal(tmp_path, _READER_MARKER),
        verdict=DispatchSessionVerdict.LIVE,
        fs=FakeFs(),
        vcs=vcs,
        process=_AliveProcess(True),
        repo_root=tmp_path,
        slug=_FOLLOWUP_SLUG,
        effective_policy=_reader_effective(),
    )

    assert "live" in evidence
    assert vcs.reads == [_READER_TIP_RANGE]


def test_the_live_evidence_of_a_normal_run_reads_origin_main_whole(tmp_path: Path) -> None:
    _seed_reader_spec(tmp_path)
    vcs = _ReaderVcs(tmp_path)

    dispatch_module._live_dispatch_evidence(
        journal=_reader_journal(tmp_path, None),
        verdict=DispatchSessionVerdict.LIVE,
        fs=FakeFs(),
        vcs=vcs,
        process=_AliveProcess(True),
        repo_root=tmp_path,
        slug=_FOLLOWUP_SLUG,
        effective_policy=_reader_effective(),
    )

    assert vcs.reads == [ORIGIN_MAIN]


def _seed_reader_run(
    tmp_path: Path,
    *,
    followup_review: FollowupReview | None,
    story_key: str = _READER_STORY,
    verification_verdict: str | None = None,
    session_log: str | None = None,
) -> None:
    """A dispatch run for story 51.11 whose session is dead, with no git progress and no verdict journaled --
    unless ``verification_verdict`` journals a verification outcome, or ``session_log`` writes the session's log."""
    from pyforge.marshal.core.journal import JournalEntryId, Phase, build_entry, prepare_for_write

    run_id = "pyforge-marshal-20261001T000000000Z-cafebabe"
    run_dir = dispatch_core.dispatch_run_dir(tmp_path, _FOLLOWUP_SLUG, run_id)
    run_dir.mkdir(parents=True)
    worktree = tmp_path / "wt"
    worktree.mkdir(parents=True, exist_ok=True)
    payload: dict[str, object] = {
        "story_key": story_key,
        "worktree_path": str(worktree),
        "baseline_head_sha": "baseline0001",
    }
    if followup_review is not None:
        payload.update(followup_review.to_intent_payload())
    intent = build_entry(
        id=JournalEntryId("w", 0),
        ts="2026-10-01T00:00:00.000Z",
        run_id=run_id,
        kind=dispatch_core.KIND_DISPATCH_LAUNCH,
        phase=Phase.INTENT,
        payload=payload,
    )
    outcome = build_entry(
        id=JournalEntryId("w", 1),
        ts="2026-10-01T00:00:01.000Z",
        run_id=run_id,
        kind=dispatch_core.KIND_DISPATCH_LAUNCH,
        phase=Phase.OUTCOME,
        intent_id=JournalEntryId("w", 0),
        payload={"session_pid": 999999},
    )
    entries = [intent, outcome]
    if verification_verdict is not None:
        entries += [
            build_entry(
                id=JournalEntryId("w", 2),
                ts="2026-10-01T00:00:02.000Z",
                run_id=run_id,
                kind=dispatch_core.KIND_DISPATCH_VERIFICATION,
                phase=Phase.INTENT,
                payload={"verdict": verification_verdict},
            ),
            build_entry(
                id=JournalEntryId("w", 3),
                ts="2026-10-01T00:00:03.000Z",
                run_id=run_id,
                kind=dispatch_core.KIND_DISPATCH_VERIFICATION,
                phase=Phase.OUTCOME,
                intent_id=JournalEntryId("w", 2),
                payload={"verdict": verification_verdict, "ok": True},
            ),
        ]
    (run_dir / "journal.jsonl").write_text(
        "".join(prepare_for_write(entry).line.rstrip("\n") + "\n" for entry in entries), encoding="utf-8"
    )
    if session_log is not None:
        (run_dir / "session.log").write_text(session_log, encoding="utf-8")


def _block_facts(tmp_path: Path, vcs: _ReaderVcs):
    return dispatch_module.station_story_block_facts(
        fs=FakeFs(),
        vcs=vcs,
        process=_AliveProcess(False),
        repo_root=tmp_path,
        slug=_FOLLOWUP_SLUG,
        story_key=_READER_STORY,
        effective_policy=_reader_effective(),
    )


def test_the_drains_block_facts_do_not_read_a_follow_up_run_completed_by_the_stories_first_merge(
    tmp_path: Path,
) -> None:
    """The follow-up run died having done nothing: it is a blocked story, not a completed one."""
    _seed_reader_spec(tmp_path)
    _seed_reader_run(tmp_path, followup_review=_READER_MARKER)
    vcs = _ReaderVcs(tmp_path)

    facts = _block_facts(tmp_path, vcs)

    assert facts is not None
    assert "ended 'failed'" in facts.reason
    assert vcs.reads and all(ref == _READER_TIP_RANGE for ref in vcs.reads)


def test_the_drains_block_facts_still_read_a_normal_run_completed_by_the_stories_merge(tmp_path: Path) -> None:
    _seed_reader_spec(tmp_path)
    _seed_reader_run(tmp_path, followup_review=None)
    vcs = _ReaderVcs(tmp_path, head_sha="moved0001")

    assert _block_facts(tmp_path, vcs) is None
    assert vcs.reads == [ORIGIN_MAIN]


@pytest.mark.parametrize(
    ("followup_review", "blocked"),
    [pytest.param(_READER_MARKER, True, id="follow-up"), pytest.param(None, False, id="normal")],
)
def test_the_drains_block_facts_read_a_follow_up_runs_spec_only_diff_as_progress(
    tmp_path: Path, followup_review: FollowupReview | None, blocked: bool
) -> None:
    """A dead session, a refused verification and a diff that is only the story's own spec, with a transient
    harness outcome in the session log. A normal run's spec-only diff is narration (zero changed paths), so the
    transient outcome makes it re-dispatchable and nothing blocks the station; a follow-up run's is its record
    (one changed path), so the same facts are a block."""
    _seed_reader_spec(tmp_path)
    _seed_reader_run(
        tmp_path,
        followup_review=followup_review,
        verification_verdict="refused",
        session_log="background tasks still running\n",
    )

    facts = _block_facts(tmp_path, _SpecOnlyVcs(tmp_path))

    if blocked:
        assert facts is not None
        assert "ended 'failed'" in facts.reason
    else:
        assert facts is None


def test_the_cap4_retry_hands_a_follow_up_runs_marker_to_the_landing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    landings: list[dict] = []

    def _fake_land(**kwargs):
        landings.append(kwargs)
        from pyforge.marshal.core.model import build_envelope
        from pyforge.marshal.dispatch_land import DispatchLandingResult

        return DispatchLandingResult(verdict=DispatchLandingVerdict.ALREADY_LANDED), build_envelope(
            command="dispatch land", verdict="clean", data={}
        )

    monkeypatch.setattr(dispatch_module, "execute_dispatch_land", _fake_land)
    from pyforge.marshal.core.dispatch_verification import DispatchVerificationVerdict

    monkeypatch.setattr(
        dispatch_module,
        "_verification_verdict_for_cap4",
        lambda **_kwargs: dispatch_module.Cap4VerificationResult(
            verdict=DispatchVerificationVerdict.VERIFIED,
            findings=(),
            gate_envelope_verdict="clean",
            verify_data={},
        ),
    )
    common = {
        "slug": _FOLLOWUP_SLUG,
        "story_key": dispatch_core.normalize(_READER_STORY),
        "worktree": tmp_path / "wt",
        "repo_root": tmp_path,
        "effective_policy": None,
        "spec_text": _DONE_SPEC,
        "fs": FakeFs(),
        "vcs": FakeVcs(tmp_path),
        "process": FakeProcess(),
    }

    dispatch_module._attempt_harness_done_cap4(**common, followup_review=_READER_MARKER)
    dispatch_module._attempt_harness_done_cap4(**common)

    assert landings[0]["followup_review"] == _READER_MARKER
    assert "followup_review" not in landings[1]


def _dispatch_cap4_retry(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, *, followup_review: FollowupReview | None):
    """``dispatch_once`` on a `done` spec whose flag is false (Story 29.2's land-only path), the story's latest
    run having been launched with ``followup_review``; returns what the CAP-4 seam was called with."""
    from pyforge.marshal.core.identity import normalize, render_feed_key

    _init_git_repo(tmp_path, scope_slug=_FOLLOWUP_SLUG)
    story = "51-11-halt"
    _seed_reader_spec(tmp_path)
    _seed_reader_run(tmp_path, followup_review=followup_review, story_key=render_feed_key(normalize(story)))
    captured: list[dict] = []

    def _fake_cap4(**kwargs):
        captured.append(kwargs)
        return DispatchLandingVerdict.LANDED, "PR #9", None

    monkeypatch.setattr(dispatch_module, "_attempt_harness_done_cap4", _fake_cap4)
    monkeypatch.chdir(tmp_path)
    from pyforge.marshal.core.identity import normalize, render_feed_key

    feed = render_feed_key(normalize(story))
    vcs = _ReaderVcs(tmp_path)
    vcs.worktrees[dispatch_core.dispatch_worktree_branch(_FOLLOWUP_SLUG, feed)] = dispatch_core.dispatch_worktree_path(
        tmp_path, _FOLLOWUP_SLUG, feed
    )

    attempt = dispatch_once(
        slug=_FOLLOWUP_SLUG,
        story=story,
        fs=FakeFs(),
        vcs=vcs,
        build_harness=FakeBuildHarness(),
        process=FakeProcess(alive=False),
    )
    assert attempt.data["land_verdict"] == "landed"
    return captured


def test_the_cap4_retry_of_a_story_whose_latest_run_was_a_follow_up_review_lands_it_as_one(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    captured = _dispatch_cap4_retry(tmp_path, monkeypatch, followup_review=_READER_MARKER)

    assert len(captured) == 1
    assert captured[0]["followup_review"] == _READER_MARKER


def test_the_cap4_retry_of_a_story_whose_latest_run_was_normal_passes_no_marker(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    captured = _dispatch_cap4_retry(tmp_path, monkeypatch, followup_review=None)

    assert len(captured) == 1
    assert "followup_review" not in captured[0]


def test_relocated_spec_path_maps_primary_tree_onto_worktree(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    wt = tmp_path / "wt"
    rel = Path("_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-42-5.md")
    (repo / rel).parent.mkdir(parents=True)
    (wt / rel).parent.mkdir(parents=True)
    (repo / rel).write_text("primary\n", encoding="utf-8")
    (wt / rel).write_text("worktree\n", encoding="utf-8")
    relocated = dispatch_core.relocated_spec_path(repo / rel, repo, wt)
    assert relocated == (wt / rel).resolve()
    assert relocated.read_text(encoding="utf-8") == "worktree\n"


def test_relocated_spec_path_keeps_already_worktree_path(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    wt = tmp_path / "wt"
    rel = Path("specs/spec.md")
    (wt / rel).parent.mkdir(parents=True)
    target = wt / rel
    target.write_text("ok\n", encoding="utf-8")
    assert dispatch_core.relocated_spec_path(target, repo, wt) == target.resolve()


_BACKLOG_SPEC = "---\nstatus: 'backlog'\ndifficulty: medium\n---\n# spec\n"


def test_rewrite_worktree_spec_status_for_bmad_build_auto_rewrites_backlog_only() -> None:
    """Story 83.8: the pure rewrite is the mutation guard's seam."""
    rewritten, payload = dispatch_core.rewrite_worktree_spec_status_for_bmad_build_auto(_BACKLOG_SPEC)
    assert payload == {"from": "backlog", "to": "ready-for-dev"}
    assert parse_spec_status(rewritten) == "ready-for-dev"
    assert parse_spec_status(_BACKLOG_SPEC) == "backlog"


@pytest.mark.parametrize(
    "text",
    [
        _READY_SPEC,
        "---\nstatus: in-progress\ndifficulty: medium\n---\n",
        _DONE_SPEC,
        _BLOCKED_SPEC,
        "---\ndifficulty: medium\n---\n# no status key\n",
        # DW-marshal-139-11-6: v7's own plan statuses before and after a build, which the table rows apart.
        "---\nstatus: draft\n---\n",
        "---\nstatus: planned\n---\n",
        "---\nstatus: built\n---\n",
    ],
)
def test_rewrite_worktree_spec_status_for_bmad_build_auto_leaves_every_other_shape_unchanged(text: str) -> None:
    new, payload = dispatch_core.rewrite_worktree_spec_status_for_bmad_build_auto(text)
    assert new == text
    assert payload is None


def test_relocated_spec_path_rejects_unrelated_path(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="neither under worktree"):
        dispatch_core.relocated_spec_path(
            tmp_path / "other" / "spec.md",
            tmp_path / "repo",
            tmp_path / "wt",
        )


# --- Story 33.6: dispatch retry floor-raise (spec-adaptive-model-tiering CAP-2) ---


def test_dispatch_escalates_model_after_prior_failed_attempts(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Prior failed runs >= max_dev_attempts floor-raise dev -> review on launch."""
    import json

    from pyforge.marshal.cli import dispatch as dispatch_module
    from pyforge.marshal.cli.dispatch import _count_prior_failed_dispatch_attempts
    from pyforge.marshal.core import policy
    from pyforge.marshal.core.dispatch_completion import DispatchSessionVerdict
    from pyforge.marshal.core.identity import normalize, render_feed_key
    from pyforge.marshal.core.journal import JournalEntryId, Phase, build_entry, prepare_for_write

    def _seed_failed_run(run_id: str) -> None:
        run_dir = dispatch_core.dispatch_run_dir(tmp_path, slug, run_id)
        run_dir.mkdir(parents=True, exist_ok=True)
        intent = prepare_for_write(
            build_entry(
                id=JournalEntryId("w", 0),
                ts="2026-09-01T00:00:00.000Z",
                run_id=run_id,
                kind=dispatch_core.KIND_DISPATCH_LAUNCH,
                phase=Phase.INTENT,
                payload={"story_key": feed},
            )
        ).line
        completion_intent = prepare_for_write(
            build_entry(
                id=JournalEntryId("w", 2),
                ts="2026-09-01T00:01:00.000Z",
                run_id=run_id,
                kind=dispatch_core.KIND_DISPATCH_COMPLETION,
                phase=Phase.INTENT,
                payload={"verdict": DispatchSessionVerdict.FAILED.value},
            )
        ).line
        completion_outcome = prepare_for_write(
            build_entry(
                id=JournalEntryId("w", 3),
                ts="2026-09-01T00:01:01.000Z",
                run_id=run_id,
                kind=dispatch_core.KIND_DISPATCH_COMPLETION,
                phase=Phase.OUTCOME,
                intent_id=JournalEntryId("w", 2),
                payload={"verdict": DispatchSessionVerdict.FAILED.value, "ok": True},
            )
        ).line
        (run_dir / "journal.jsonl").write_text(
            intent + "\n" + completion_intent + "\n" + completion_outcome + "\n",
            encoding="utf-8",
        )

    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    story = "33-6-adaptive-tiering"
    feed = render_feed_key(normalize(story))
    seed_ticket(tmp_path, slug, story, plan_text=(_READY_SPEC))

    effective, _ = policy.compose(
        project_slug=slug,
        project={
            "model_tier_map": {
                # Story 51.5 (CAP-253): claude's own default/alias ids --
                # any OTHER string here now trips the widened MRS-DISP-043
                # uncatalogued-model guard, which this fixture (adaptive
                # tiering escalation, unrelated to model-provider matching)
                # has no catalog declared to satisfy.
                "medium": {"dev": "sonnet", "review": "opus"},
            }
        },
        flags={"max_dev_attempts": 2},
    )
    monkeypatch.setattr(
        dispatch_module,
        "_compose_policy",
        lambda _slug, flags=None: effective,
    )

    for run_id in ("run-fail-1", "run-fail-2"):
        _seed_failed_run(run_id)

    class JournalFs(FakeFs):
        def read_text(self, path: Path) -> str | None:
            try:
                return path.read_text(encoding="utf-8")
            except OSError:
                return self.files.get(path)

    fs = JournalFs()
    monkeypatch.chdir(tmp_path)
    attempt = dispatch_once(
        slug=slug,
        story=story,
        fs=fs,
        vcs=FakeVcs(tmp_path),
        build_harness=FakeBuildHarness(),
        process=FakeProcess(),
    )
    assert _count_prior_failed_dispatch_attempts(fs, tmp_path, slug, feed) == 2
    assert attempt.data.get("escalated") is True
    assert attempt.data.get("from_model") == "sonnet"
    assert attempt.data.get("to_model") == "opus"
    assert attempt.data.get("model") == "opus"
    assert not [f for f in attempt.findings if f.code == "MRS-DISP-043"]
    launch_lines = [line for _, line, _ in fs.appended if "dispatch-launch" in line]
    intent = json.loads(launch_lines[0])
    assert intent["payload"]["escalated"] is True
    assert intent["payload"]["from_model"] == "sonnet"
    assert intent["payload"]["to_model"] == "opus"
    assert attempt.data.get("session_pid") == 4242


def test_dispatch_does_not_escalate_on_first_attempt(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Story 33.6: zero prior failures keeps the base dev model."""
    from pyforge.marshal.cli import dispatch as dispatch_module
    from pyforge.marshal.core import policy

    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    story = "33-6-first-attempt"
    seed_ticket(tmp_path, slug, story, plan_text=(_READY_SPEC))

    effective, _ = policy.compose(
        project_slug=slug,
        project={
            "model_tier_map": {
                # Story 51.5 (CAP-253): see the sibling escalation test --
                # claude's own default/alias ids avoid tripping the widened
                # MRS-DISP-043 uncatalogued-model guard.
                "medium": {"dev": "sonnet", "review": "opus"},
            }
        },
        flags={"max_dev_attempts": 2},
    )
    monkeypatch.setattr(
        dispatch_module,
        "_compose_policy",
        lambda _slug, flags=None: effective,
    )
    monkeypatch.chdir(tmp_path)
    attempt = dispatch_once(
        slug=slug,
        story=story,
        fs=FakeFs(),
        vcs=FakeVcs(tmp_path),
        build_harness=FakeBuildHarness(),
        process=FakeProcess(),
    )
    assert attempt.data.get("model") == "sonnet"
    assert "escalated" not in attempt.data
    assert not [f for f in attempt.findings if f.code == "MRS-DISP-043"]


def test_dispatch_drops_a_tier_mapped_model_catalogued_under_a_different_provider(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """2026-09-12 (dispatch-tier-routing-fails-safe): the dispatch engine's
    own counterpart to render_policy_toml's provider-mismatch guard on the
    loop engine. `dev = "composer-2.5-fast"` carries no explicit harness,
    so it was resolved BEFORE the live binary+authcheck walk below ran --
    when the declared cost catalog says that model belongs to `cursor` but
    the walk (here `FakeBuildHarness`, which always lands on the first
    `harness_preference` entry, `claude`) resolves a DIFFERENT provider,
    the model override must be dropped rather than launch `claude` with a
    model it was never meant to receive. MRS-DISP-043 records why."""
    from pyforge.marshal.cli import dispatch as dispatch_module
    from pyforge.marshal.core import policy

    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    story = "33-6-cross-provider-mismatch"
    seed_ticket(tmp_path, slug, story, plan_text=(_READY_SPEC))

    effective, _ = policy.compose(
        project_slug=slug,
        project={
            "model_tier_map": {
                "medium": {"dev": "composer-2.5-fast"},
            },
            "model_cost_catalog": {
                "providers": {
                    "cursor": {
                        "models": {
                            "composer-2.5-fast": {
                                "input_per_million": 3.0,
                                "output_per_million": 15.0,
                            },
                        },
                    },
                },
            },
        },
        flags={},
    )
    monkeypatch.setattr(
        dispatch_module,
        "_compose_policy",
        lambda _slug, flags=None: effective,
    )
    monkeypatch.chdir(tmp_path)
    attempt = dispatch_once(
        slug=slug,
        story=story,
        fs=FakeFs(),
        vcs=FakeVcs(tmp_path),
        build_harness=FakeBuildHarness(),
        process=FakeProcess(),
    )
    assert attempt.data.get("harness_profile") == "claude"
    assert attempt.data.get("model") is None
    assert "escalated" not in attempt.data
    assert "resolved_models" not in attempt.data or "dev" not in attempt.data["resolved_models"]
    mismatch_findings = [f for f in attempt.findings if f.code == "MRS-DISP-043"]
    assert len(mismatch_findings) == 1
    assert mismatch_findings[0].severity is Severity.WARN


def test_dispatch_drops_a_tier_mapped_model_catalogued_under_no_provider(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Story 51.5 (CAP-253): `provider_declaring_model` returns `None` both
    for a genuinely uncatalogued/foreign model id AND, by documented design,
    for a harness's own default/alias id (`sonnet`/`opus`/`haiku`) -- the
    catalog is a declared PRICE snapshot, not a model registry. The ORIGINAL
    guard only fired on a cross-provider mismatch, so a plainly foreign or
    mistyped model id (here `gpt-9-turbo-nonexistent`, declared by no
    provider and not one of marshal's own tier ids) silently reached launch
    unchanged. A `model_cost_catalog` IS declared here (for an unrelated
    model) so this exercises "catalogued under no provider despite a
    declared catalog" specifically -- not the no-catalog-at-all case, which
    must stay silent (see the sibling test below). It must now raise
    MRS-DISP-043 and have its override dropped, exactly like the
    cross-provider case above -- before any live launch."""
    from pyforge.marshal.cli import dispatch as dispatch_module
    from pyforge.marshal.core import policy

    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    story = "51-5-uncatalogued-model"
    seed_ticket(tmp_path, slug, story, plan_text=(_READY_SPEC))

    effective, _ = policy.compose(
        project_slug=slug,
        project={
            "model_tier_map": {
                "medium": {"dev": "gpt-9-turbo-nonexistent"},
            },
            "model_cost_catalog": {
                "providers": {
                    "anthropic": {
                        "models": {
                            "claude-opus-4": {
                                "input_per_million": 15.0,
                                "output_per_million": 75.0,
                            },
                        },
                    },
                },
            },
        },
        flags={},
    )
    monkeypatch.setattr(
        dispatch_module,
        "_compose_policy",
        lambda _slug, flags=None: effective,
    )
    monkeypatch.chdir(tmp_path)
    attempt = dispatch_once(
        slug=slug,
        story=story,
        fs=FakeFs(),
        vcs=FakeVcs(tmp_path),
        build_harness=FakeBuildHarness(),
        process=FakeProcess(),
    )
    assert attempt.data.get("harness_profile") == "claude"
    assert attempt.data.get("model") is None
    assert "escalated" not in attempt.data
    assert "resolved_models" not in attempt.data or "dev" not in attempt.data["resolved_models"]
    uncatalogued_findings = [f for f in attempt.findings if f.code == "MRS-DISP-043"]
    assert len(uncatalogued_findings) == 1
    assert uncatalogued_findings[0].severity is Severity.WARN
    assert "gpt-9-turbo-nonexistent" in uncatalogued_findings[0].message
    assert "no known provider" in uncatalogued_findings[0].message
    assert "declared cost catalog" in uncatalogued_findings[0].message


def test_dispatch_tier_mapped_model_with_no_declared_catalog_at_all_is_preserved(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Story 51.5 (CAP-253) regression: most real stations (cursor-only
    `harness_preference`, no `model_cost_catalog` block at all -- the shape
    every one of pyforge-atlas/-mason/-scribe/-warden's real
    `marshal-policy.toml` uses) never declare a catalog. `catalog_declared`
    is `False` there, so `provider_declaring_model` returns `None` for
    EVERY model, correctly-matched ones included. A correctly tier-mapped,
    correctly resolved cursor model must NOT be flagged uncatalogued or
    have its override dropped in that shape -- there is nothing to compare
    against when no catalog was ever declared."""
    from pyforge.marshal.cli import dispatch as dispatch_module
    from pyforge.marshal.core import policy

    slug = "pyforge-atlas"
    _init_git_repo(tmp_path, scope_slug=slug)
    story = "51-5-no-catalog-preserved"
    seed_ticket(tmp_path, slug, story, plan_text=(_READY_SPEC))

    effective, _ = policy.compose(
        project_slug=slug,
        project={
            "harness_preference": ["cursor"],
            "model_tier_map": {
                "medium": {"dev": {"harness": "cursor", "model": "composer-2.5-fast"}},
            },
        },
        flags={},
    )
    monkeypatch.setattr(
        dispatch_module,
        "_compose_policy",
        lambda _slug, flags=None: effective,
    )
    monkeypatch.chdir(tmp_path)
    attempt = dispatch_once(
        slug=slug,
        story=story,
        fs=FakeFs(),
        vcs=FakeVcs(tmp_path),
        build_harness=FakeBuildHarness(),
        process=FakeProcess(),
    )
    assert attempt.data.get("harness_profile") == "cursor"
    assert attempt.data.get("model") == "composer-2.5-fast"
    assert not [f for f in attempt.findings if f.code == "MRS-DISP-043"]


def test_dispatch_hands_the_readiness_hook_its_resolved_launch_model(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Story 113.9 (CAP-299): the EGM readiness hook compares the challenger against the run's resolved launch
    model, so dispatch passes the model it launches with."""
    from pyforge.marshal.cli import challenge as challenge_module
    from pyforge.marshal.cli import dispatch as dispatch_module
    from pyforge.marshal.core import policy

    slug = "pyforge-atlas"
    _init_git_repo(tmp_path, scope_slug=slug)
    story = "113-9-launch-model"
    seed_ticket(tmp_path, slug, story, plan_text=(_READY_SPEC))
    effective, _ = policy.compose(
        project_slug=slug,
        project={
            "harness_preference": ["cursor"],
            "model_tier_map": {"medium": {"dev": {"harness": "cursor", "model": "composer-2.5-fast"}}},
        },
        flags={},
    )
    monkeypatch.setattr(dispatch_module, "_compose_policy", lambda _slug, flags=None: effective)
    seen: list[object] = []

    def readiness(**kwargs: object) -> challenge_module.ReadinessResult:
        seen.append(kwargs.get("launch_model"))
        return challenge_module.ReadinessResult(ran=False)

    monkeypatch.setattr(challenge_module, "readiness_for_dispatch", readiness)
    monkeypatch.chdir(tmp_path)
    attempt = dispatch_once(
        slug=slug,
        story=story,
        fs=FakeFs(),
        vcs=FakeVcs(tmp_path),
        build_harness=FakeBuildHarness(),
        process=FakeProcess(),
    )
    assert attempt.data.get("model") == "composer-2.5-fast"
    assert seen == ["composer-2.5-fast"]


def test_a_timed_out_readiness_review_warns_and_the_launch_proceeds(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Story 113.14 (CAP-300): a readiness session killed at its ``[challenge].timeout_s`` ceiling comes back as an
    unevaluable result; dispatch reports it as the MRS-DISP-067 WARN and launches the harness anyway."""
    from pyforge.marshal.cli import challenge as challenge_module

    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    story = "113-14-ceiling"
    seed_ticket(tmp_path, slug, story, plan_text=(_READY_SPEC))
    effective, _ = policy.compose(
        project_slug=slug, project={"model_tier_map": {"medium": {"dev": "sonnet"}}}, flags={}
    )
    monkeypatch.setattr(dispatch_module, "_compose_policy", lambda _slug, flags=None: effective)
    error = "challenge session did not run: challenge session outlived its 600 s ceiling and was killed"
    monkeypatch.setattr(
        challenge_module,
        "readiness_for_dispatch",
        lambda **_kwargs: challenge_module.ReadinessResult(ran=True, report_path="/r/report.json", error=error),
    )
    monkeypatch.chdir(tmp_path)
    harness = FakeBuildHarness()
    attempt = dispatch_once(
        slug=slug, story=story, fs=FakeFs(), vcs=FakeVcs(tmp_path), build_harness=harness, process=FakeProcess()
    )
    (warn,) = [f for f in attempt.findings if f.code == "MRS-DISP-067"]
    assert warn.severity is Severity.WARN and "ceiling" in warn.message
    assert attempt.data["readiness_challenge"]["error"] == error
    assert len(harness.calls) == 1  # the harness launched


def test_dispatch_tier_mapped_sonnet_on_claude_is_byte_identical(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Story 51.5 (CAP-253): the widened MRS-DISP-043 guard must not flag a
    harness's own default/alias model id. `sonnet` on `claude` (the
    `FakeBuildHarness` default) is never catalogued by design -- it must
    stay byte-identical to pre-fix behavior: no MRS-DISP-043 finding at
    all, and the model override survives unchanged."""
    from pyforge.marshal.cli import dispatch as dispatch_module
    from pyforge.marshal.core import policy

    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    story = "51-5-sonnet-byte-identical"
    seed_ticket(tmp_path, slug, story, plan_text=(_READY_SPEC))

    effective, _ = policy.compose(
        project_slug=slug,
        project={
            "model_tier_map": {
                "medium": {"dev": "sonnet"},
            },
        },
        flags={},
    )
    monkeypatch.setattr(
        dispatch_module,
        "_compose_policy",
        lambda _slug, flags=None: effective,
    )
    monkeypatch.chdir(tmp_path)
    attempt = dispatch_once(
        slug=slug,
        story=story,
        fs=FakeFs(),
        vcs=FakeVcs(tmp_path),
        build_harness=FakeBuildHarness(),
        process=FakeProcess(),
    )
    assert attempt.data.get("harness_profile") == "claude"
    assert attempt.data.get("model") == "sonnet"
    assert not [f for f in attempt.findings if f.code == "MRS-DISP-043"]


def test_dispatch_tier_mapped_haiku_on_claude_is_byte_identical(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Story 51.5 (CAP-253): `haiku` is the third member of
    `HARNESS_DEFAULT_MODEL_IDS` alongside `sonnet`/`opus` -- exercised here
    the same way the sonnet case above is, so the widened guard's silence
    on all three harness-default ids is actually verified, not just
    asserted in a docstring."""
    from pyforge.marshal.cli import dispatch as dispatch_module
    from pyforge.marshal.core import policy

    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    story = "51-5-haiku-byte-identical"
    seed_ticket(tmp_path, slug, story, plan_text=(_READY_SPEC))

    effective, _ = policy.compose(
        project_slug=slug,
        project={
            "model_tier_map": {
                "medium": {"dev": "haiku"},
            },
        },
        flags={},
    )
    monkeypatch.setattr(
        dispatch_module,
        "_compose_policy",
        lambda _slug, flags=None: effective,
    )
    monkeypatch.chdir(tmp_path)
    attempt = dispatch_once(
        slug=slug,
        story=story,
        fs=FakeFs(),
        vcs=FakeVcs(tmp_path),
        build_harness=FakeBuildHarness(),
        process=FakeProcess(),
    )
    assert attempt.data.get("harness_profile") == "claude"
    assert attempt.data.get("model") == "haiku"
    assert not [f for f in attempt.findings if f.code == "MRS-DISP-043"]


def test_dispatch_explicit_harness_flag_outranks_tier_map_harness(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Story 50.3 (CAP-246): the 2026-09-18 incident. herald's tier map names
    an inline `{harness = "cursor", model = "grok-4.6"}` dev entry; an
    EXPLICIT `--harness claude` must still win the walk -- Story 28.11's
    tier-map-leads rule may not override a flag the operator actually typed.
    The tier map names no model for `claude`, so the pre-existing
    MRS-DISP-043 fails-safe (2026-09-12) fires and drops the override
    (never a foreign `grok-4.6` handed to the `claude` CLI) -- but it must
    ALSO clear the LOCAL `model` used by the intent journal entry and the
    live `build_harness.dispatch(model=..., ...)` call, not just the
    envelope's `data["model"]`, or the drop is cosmetic and the launch still
    ships the foreign model id."""
    import json

    from pyforge.marshal.cli import dispatch as dispatch_module
    from pyforge.marshal.core import policy

    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    story = "50-3-explicit-harness-flag"
    seed_ticket(tmp_path, slug, story, plan_text=(_READY_SPEC))

    effective, _ = policy.compose(
        project_slug=slug,
        project={
            "model_tier_map": {
                "medium": {"dev": {"harness": "cursor", "model": "grok-4.6"}},
            },
            "model_cost_catalog": {
                "providers": {
                    "cursor": {
                        "models": {
                            "grok-4.6": {
                                "input_per_million": 3.0,
                                "output_per_million": 15.0,
                            },
                        },
                    },
                },
            },
        },
        flags={"harness_preference": ("claude",)},
    )
    assert effective.harness_preference.layer is policy.PolicyLayer.FLAG
    monkeypatch.setattr(
        dispatch_module,
        "_compose_policy",
        lambda _slug, flags=None: effective,
    )
    monkeypatch.chdir(tmp_path)
    build_harness = FakeBuildHarness()
    fs = FakeFs()
    attempt = dispatch_once(
        slug=slug,
        story=story,
        fs=fs,
        vcs=FakeVcs(tmp_path),
        build_harness=build_harness,
        process=FakeProcess(),
    )
    assert attempt.data.get("harness_profile") == "claude"
    # The walk itself never let cursor lead: `--harness claude` alone was
    # handed to `binary_present`, unchanged by the tier map's cursor entry.
    assert build_harness.preference_seen == ("claude",)
    assert attempt.data.get("model") is None
    mismatch_findings = [f for f in attempt.findings if f.code == "MRS-DISP-043"]
    assert len(mismatch_findings) == 1
    assert mismatch_findings[0].severity is Severity.WARN
    # The live launch call -- not just the envelope -- must never receive
    # the foreign `grok-4.6` model id.
    assert build_harness.calls[-1]["model"] is None
    # The entry actually PERSISTED to the journal must be equally clean --
    # not just the in-memory `attempt.data` envelope -- or the drop is
    # cosmetic in exactly the disk-durable record an operator would read.
    launch_lines = [line for _, line, _ in fs.appended if "dispatch-launch" in line]
    assert launch_lines
    journaled_payload = json.loads(launch_lines[0])["payload"]
    assert journaled_payload.get("model") is None
    assert "escalated" not in journaled_payload
    assert "from_model" not in journaled_payload
    assert "to_model" not in journaled_payload


def test_dispatch_tier_map_leads_without_an_explicit_harness_flag(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Story 50.3 (CAP-246): the flip side -- with no `--harness` flag at
    all, resolution stays byte-identical to Story 28.11's existing
    behavior: the tier map's declared harness still leads the walk, and its
    matching model still applies cleanly."""
    from pyforge.marshal.cli import dispatch as dispatch_module
    from pyforge.marshal.core import policy

    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    story = "50-3-tier-map-still-leads"
    seed_ticket(tmp_path, slug, story, plan_text=(_READY_SPEC))

    effective, _ = policy.compose(
        project_slug=slug,
        project={
            "model_tier_map": {
                "medium": {"dev": {"harness": "cursor", "model": "grok-4.6"}},
            },
            "model_cost_catalog": {
                "providers": {
                    "cursor": {
                        "models": {
                            "grok-4.6": {
                                "input_per_million": 3.0,
                                "output_per_million": 15.0,
                            },
                        },
                    },
                },
            },
        },
        flags={},
    )
    assert effective.harness_preference.layer is not policy.PolicyLayer.FLAG
    monkeypatch.setattr(
        dispatch_module,
        "_compose_policy",
        lambda _slug, flags=None: effective,
    )
    monkeypatch.chdir(tmp_path)
    build_harness = FakeBuildHarness()
    attempt = dispatch_once(
        slug=slug,
        story=story,
        fs=FakeFs(),
        vcs=FakeVcs(tmp_path),
        build_harness=build_harness,
        process=FakeProcess(),
    )
    assert attempt.data.get("harness_profile") == "cursor"
    assert build_harness.preference_seen is not None
    assert build_harness.preference_seen[0] == "cursor"
    assert attempt.data.get("model") == "grok-4.6"
    assert not [f for f in attempt.findings if f.code == "MRS-DISP-043"]
    assert build_harness.calls[-1]["model"] == "grok-4.6"


def test_dispatch_failure_count_resets_after_completed_run(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Story 33.6: a COMPLETED dispatch breaks the prior-failure streak."""
    from pyforge.marshal.cli import dispatch as dispatch_module
    from pyforge.marshal.cli.dispatch import _count_prior_failed_dispatch_attempts
    from pyforge.marshal.core import policy
    from pyforge.marshal.core.dispatch_completion import DispatchSessionVerdict
    from pyforge.marshal.core.identity import normalize, render_feed_key
    from pyforge.marshal.core.journal import JournalEntryId, Phase, build_entry, prepare_for_write

    def _seed_run(run_id: str, verdict: DispatchSessionVerdict) -> None:
        run_dir = dispatch_core.dispatch_run_dir(tmp_path, slug, run_id)
        run_dir.mkdir(parents=True, exist_ok=True)
        intent = prepare_for_write(
            build_entry(
                id=JournalEntryId("w", 0),
                ts="2026-09-01T00:00:00.000Z",
                run_id=run_id,
                kind=dispatch_core.KIND_DISPATCH_LAUNCH,
                phase=Phase.INTENT,
                payload={"story_key": feed},
            )
        ).line
        completion_intent = prepare_for_write(
            build_entry(
                id=JournalEntryId("w", 2),
                ts="2026-09-01T00:01:00.000Z",
                run_id=run_id,
                kind=dispatch_core.KIND_DISPATCH_COMPLETION,
                phase=Phase.INTENT,
                payload={"verdict": verdict.value},
            )
        ).line
        completion_outcome = prepare_for_write(
            build_entry(
                id=JournalEntryId("w", 3),
                ts="2026-09-01T00:01:01.000Z",
                run_id=run_id,
                kind=dispatch_core.KIND_DISPATCH_COMPLETION,
                phase=Phase.OUTCOME,
                intent_id=JournalEntryId("w", 2),
                payload={"verdict": verdict.value, "ok": True},
            )
        ).line
        (run_dir / "journal.jsonl").write_text(
            intent + "\n" + completion_intent + "\n" + completion_outcome + "\n",
            encoding="utf-8",
        )

    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    story = "33-6-reset-after-complete"
    feed = render_feed_key(normalize(story))
    seed_ticket(tmp_path, slug, story, plan_text=(_READY_SPEC))

    _seed_run("run-1-fail", DispatchSessionVerdict.FAILED)
    _seed_run("run-2-complete", DispatchSessionVerdict.COMPLETED)
    _seed_run("run-3-fail", DispatchSessionVerdict.FAILED)

    effective, _ = policy.compose(
        project_slug=slug,
        project={
            "model_tier_map": {
                # Story 51.5 (CAP-253): see the sibling escalation tests --
                # claude's own default/alias ids avoid tripping the widened
                # MRS-DISP-043 uncatalogued-model guard.
                "medium": {"dev": "sonnet", "review": "opus"},
            }
        },
        flags={"max_dev_attempts": 2},
    )
    monkeypatch.setattr(
        dispatch_module,
        "_compose_policy",
        lambda _slug, flags=None: effective,
    )

    class JournalFs(FakeFs):
        def read_text(self, path: Path) -> str | None:
            try:
                return path.read_text(encoding="utf-8")
            except OSError:
                return self.files.get(path)

    fs = JournalFs()
    assert _count_prior_failed_dispatch_attempts(fs, tmp_path, slug, feed) == 1

    monkeypatch.chdir(tmp_path)
    attempt = dispatch_once(
        slug=slug,
        story=story,
        fs=fs,
        vcs=FakeVcs(tmp_path),
        build_harness=FakeBuildHarness(),
        process=FakeProcess(),
    )
    assert attempt.data.get("model") == "sonnet"
    assert "escalated" not in attempt.data
    assert not [f for f in attempt.findings if f.code == "MRS-DISP-043"]


def test_resolve_max_parallel_ignores_seed_max_parallel() -> None:
    """Story 33.8: factory cap reads dispatch only, not scm max_parallel."""
    effective, _ = policy.compose(
        project_slug="acme",
        project={"max_parallel": 4},
        flags={},
    )
    assert effective.seed_view()["max_parallel"].value == 4
    assert resolve_max_parallel(effective) == 1


def test_resolve_max_parallel_cli_override_wins() -> None:
    effective, _ = policy.compose(
        project_slug="acme",
        project={"dispatch": {"max_parallel": 1}},
        flags={},
    )
    assert resolve_max_parallel(effective, cli_override=2) == 2


# --------------------------------------------------------------------------
# Story 33.9: the scope guard at factory dispatch (the worktree side retired by marshal Story 139.17)
# --------------------------------------------------------------------------


def test_dispatch_launches_despite_primary_triangle_naming_another_station(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Story 64.1 (CAP-273, FR-219): the PRIMARY checkout's shared marker
    naming another station's slug must never block a dispatch launch, and
    dispatch never touches it. Marshal Story 139.17: nothing reads the
    marker or the two top-level links after the move to BMAD v7, so the
    dispatch worktree gets neither (see the worktree tests below)."""
    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    point_scope_triangle(tmp_path, "pyforge-steward")
    os.environ["BMAD_ACTIVE_PROJECT"] = slug
    story = "64-1-worktree-scope"
    _seed_spec(tmp_path, slug, story)
    monkeypatch.chdir(tmp_path)
    primary_marker = tmp_path / "_bmad" / "custom" / ".active-project"
    primary_planning_link = tmp_path / "_bmad-output" / "planning-artifacts"
    primary_implementation_link = tmp_path / "_bmad-output" / "implementation-artifacts"
    marker_before = primary_marker.read_text(encoding="utf-8")
    planning_target_before = primary_planning_link.readlink()
    implementation_target_before = primary_implementation_link.readlink()
    fake_fs = FakeFs()
    harness = FakeBuildHarness()
    attempt = dispatch_once(
        slug=slug,
        story=story,
        fs=fake_fs,
        vcs=FakeVcs(tmp_path),
        build_harness=harness,
        process=FakeProcess(),
    )
    assert [f for f in attempt.findings if f.code == "MRS-DISP-041"] == []
    assert attempt.launched
    worktree = Path(str(attempt.data["worktree_path"]))
    # AC #1: the fake harness records exactly one launch, for this slug.
    assert [c["project_slug"] for c in harness.calls] == [slug]
    # AC #1: the primary checkout's marker bytes and both readlink targets
    # are identical before and after -- dispatch never touches them.
    assert primary_marker.read_text(encoding="utf-8") == marker_before
    assert primary_planning_link.readlink() == planning_target_before
    assert primary_implementation_link.readlink() == implementation_target_before
    # AC #2: every write this run made is under the dispatch worktree or
    # `_bmad-output/projects/<slug>/` -- never the primary's own corners.
    allowed_roots = (worktree, tmp_path / "_bmad-output" / "projects" / slug)
    for written in (*fake_fs.files, *(path for path, _target in fake_fs.repointed)):
        assert any(written == root or root in written.parents for root in allowed_roots), (
            f"write outside allowed scope: {written}"
        )


def test_a_dispatch_worktree_holds_no_marker_and_no_top_level_artifact_link(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Marshal Story 139.17 (MARSHL-CAP-278): a dispatch writes
    neither `_bmad/custom/.active-project` nor the two top-level links
    `_bmad-output/planning-artifacts` and `_bmad-output/implementation-artifacts`
    into its worktree -- v7 has no `planning_artifacts` key, so nothing reads them."""
    slug = "pyforge-marshal"
    _init_git_repo(tmp_path)
    story = "139-17-no-marker"
    _seed_spec(tmp_path, slug, story)
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("BMAD_ACTIVE_PROJECT", raising=False)
    fake_fs = FakeFs()
    attempt = dispatch_once(
        slug=slug,
        story=story,
        fs=fake_fs,
        vcs=FakeVcs(tmp_path),
        build_harness=FakeBuildHarness(),
        process=FakeProcess(),
    )
    assert attempt.launched
    worktree = Path(str(attempt.data["worktree_path"]))
    marker = worktree / "_bmad" / "custom" / ".active-project"
    links = (worktree / "_bmad-output" / "planning-artifacts", worktree / "_bmad-output" / "implementation-artifacts")
    assert not marker.exists()
    assert marker not in fake_fs.files
    for link in links:
        assert not link.is_symlink() and not link.exists(), link
    assert [path for path, _target in fake_fs.repointed if path in links] == []
    assert [f for f in attempt.findings if f.code in {"MRS-DISP-006", "MRS-DISP-041"}] == []


def test_dispatch_neither_reads_nor_rewrites_a_v6_marker_a_reused_worktree_still_holds(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A REUSED dispatch worktree left from before the move, whose marker and
    links name a DIFFERENT station, is no longer drift (marshal Story 139.17):
    nothing reads them, so the dispatch launches and leaves each byte-identical."""
    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    story = "64-1-foreign-worktree-marker"
    worktree = dispatch_core.dispatch_worktree_path(tmp_path, slug, "64.1")
    worktree.mkdir(parents=True)
    point_scope_triangle(worktree, "pyforge-steward")
    vcs = FakeVcs(tmp_path)
    vcs.worktrees[dispatch_core.dispatch_worktree_branch(slug, "64.1")] = worktree
    worktree_marker = worktree / "_bmad" / "custom" / ".active-project"
    marker_before = worktree_marker.read_text(encoding="utf-8")
    implementation_link = worktree / "_bmad-output" / "implementation-artifacts"
    link_before = implementation_link.readlink()
    _seed_spec(tmp_path, slug, story)
    copy_store_into_worktree(tmp_path, worktree)
    monkeypatch.chdir(tmp_path)
    fake_fs = FakeFs()
    attempt = dispatch_once(
        slug=slug,
        story=story,
        fs=fake_fs,
        vcs=vcs,
        build_harness=FakeBuildHarness(),
        process=FakeProcess(),
    )
    assert [f for f in attempt.findings if f.code == "MRS-DISP-041"] == []
    assert attempt.launched
    assert worktree_marker.read_text(encoding="utf-8") == marker_before
    assert implementation_link.readlink() == link_before
    assert worktree_marker not in fake_fs.files


def test_dispatch_never_writes_the_marker_so_a_refusing_fs_cannot_block_it(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Before marshal Story 139.17 a refused marker write was MRS-DISP-006 and
    nothing launched; the dispatch writes no marker now, so it launches."""

    class _RefusingFs(FakeFs):
        def write_text_atomic(self, path: Path, content: str) -> None:
            if path.name == ".active-project":
                raise FsError(f"cannot write {path}")
            super().write_text_atomic(path, content)

    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    story = "64-1-worktree-scope-write-fails"
    _seed_spec(tmp_path, slug, story)
    monkeypatch.chdir(tmp_path)
    attempt = dispatch_once(
        slug=slug,
        story=story,
        fs=_RefusingFs(),
        vcs=FakeVcs(tmp_path),
        build_harness=FakeBuildHarness(),
        process=FakeProcess(),
    )
    assert [f for f in attempt.findings if f.code == "MRS-DISP-006"] == []
    assert attempt.launched


def test_dispatch_refuses_bmad_active_project_env_disagreement(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    os.environ["BMAD_ACTIVE_PROJECT"] = "pyforge-atlas"
    story = "33-9-env-guard"
    _seed_spec(tmp_path, slug, story)
    monkeypatch.chdir(tmp_path)
    attempt = dispatch_once(
        slug=slug,
        story=story,
        fs=FakeFs(),
        vcs=FakeVcs(tmp_path),
        build_harness=FakeBuildHarness(),
        process=FakeProcess(),
    )
    [finding] = [f for f in attempt.findings if f.code == "MRS-DISP-041"]
    assert "pyforge-marshal" in finding.message
    assert "pyforge-atlas" in finding.message


def test_format_scope_drift_names_each_disagreeing_corner() -> None:
    from pyforge.marshal.scope import ScopeDrift, format_scope_drift

    drift = ScopeDrift(
        expected="project-a",
        marker="project-b",
        planning_artifacts="project-b",
        implementation_artifacts="project-b",
    )
    text = format_scope_drift(drift)
    assert text.startswith("scope drift:")
    assert "expected 'project-a'" in text
    assert "marker='project-b'" in text


# --- Story 74.2 (FTFLAG-CAP-3): the pre-session flag-gate consult ---------------

_FLAG_STORY = "22-1-the-dispatch-verb-launches-one-governed-isolated-story-session"
_FLAG_SPEC_REL = f"_bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-{_FLAG_STORY}.md"
_FLAG_RED_ROW = {
    "kind": "flag-missing",
    "severity": "fail",
    "message": "a post-rule `type: feature` spec carries neither a `flag:` block nor a `flag-exempt:` value",
}
_FLAG_WARN_ROW = {"kind": "flag-pre-rule", "severity": "warn", "message": "minted before the rule date"}


def _gate_json(verdict: str, *rows: dict[str, str]) -> str:
    return json.dumps({"verdict": verdict, "spec": _FLAG_SPEC_REL, "rule_date": "2026-09-28", "findings": list(rows)})


class GateProcess(FakeProcess):
    """A ``ProcessPort`` whose ``scripts/flag_gate_check.py`` call answers ``result`` (or raises ``error``);
    every other argv (the ``steward session check``) is ``FakeProcess``'s."""

    def __init__(self, *, result: ProcessResult | None = None, error: Exception | None = None) -> None:
        super().__init__()
        self.result = result
        self.error = error
        self.gate_calls: list[tuple[list[str], Path, float | None]] = []

    def run(self, argv, *, cwd: Path, timeout_s: float | None = None) -> ProcessResult:
        if any(str(part).endswith("flag_gate_check.py") for part in argv):
            self.gate_calls.append((list(argv), cwd, timeout_s))
            if self.error is not None:
                raise self.error
            assert self.result is not None
            return self.result
        return super().run(argv, cwd=cwd, timeout_s=timeout_s)


def _seed_flag_gate_repo(tmp_path: Path, *, with_gate: bool = True) -> tuple[str, Path]:
    """A git repo with the story's tracked spec and (by default) a stand-in ``scripts/flag_gate_check.py``
    -- the gate is a process, so every test answers it through ``GateProcess``."""
    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    spec = _seed_spec(tmp_path, slug, _FLAG_STORY)
    story = spec.with_name(spec.name.replace("-plan.md", ".md"))
    global _FLAG_SPEC_REL
    _FLAG_SPEC_REL = story.relative_to(tmp_path).as_posix()
    if with_gate:
        (tmp_path / "scripts").mkdir()
        (tmp_path / "scripts" / "flag_gate_check.py").write_text("# stand-in; the gate is faked\n", encoding="utf-8")
    return slug, spec


def _tree(root: Path) -> dict[str, bytes]:
    return {
        str(path.relative_to(root)): path.read_bytes()
        for path in sorted(root.rglob("*"))
        if path.is_file() and ".git" not in path.relative_to(root).parts
    }


def _dispatch_flag_story(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, process: FakeProcess
) -> tuple[dispatch_module.DispatchAttempt, FakeFs, FakeVcs, FakeBuildHarness]:
    monkeypatch.chdir(tmp_path)
    fs, vcs, harness = FakeFs(), FakeVcs(tmp_path), FakeBuildHarness()
    attempt = dispatch_once(
        slug="pyforge-marshal", story=_FLAG_STORY, fs=fs, vcs=vcs, build_harness=harness, process=process
    )
    return attempt, fs, vcs, harness


def _flag_findings(attempt: dispatch_module.DispatchAttempt) -> list:
    return [f for f in attempt.findings if f.code in {"MRS-DISP-052", "MRS-DISP-055"}]


def test_dispatch_once_refuses_a_spec_the_flag_gate_reds_before_any_worktree_or_session(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """AC1 / I-O row 1: gate ``red`` (exit 1) -> REFUSED ``MRS-DISP-052`` naming the spec and the findings; no worktree,
    no harness launch, and zero changed paths."""
    _seed_flag_gate_repo(tmp_path)
    before = _tree(tmp_path)
    process = GateProcess(result=ProcessResult(returncode=1, stdout=_gate_json("red", _FLAG_RED_ROW), stderr=""))
    attempt, fs, vcs, harness = _dispatch_flag_story(tmp_path, monkeypatch, process)

    [refusal] = [f for f in attempt.errors if f.code == "MRS-DISP-052"]
    assert refusal.severity is Severity.ERROR
    assert _FLAG_SPEC_REL in refusal.message
    assert "flag-missing" in refusal.message
    assert "neither a `flag:` block nor a `flag-exempt:` value" in refusal.message
    assert "/".join(("docs", "reference", "story-spec-flag-block.md")) in refusal.message
    assert attempt.errors == (refusal,)
    assert not attempt.launched
    assert harness.calls == [] and vcs.added == []
    assert fs.dirs == set() and fs.appended == [] and fs.files == {}
    assert _tree(tmp_path) == before
    assert "session_pid" not in attempt.data
    # The gate was consulted once, as a process, from the repo root.
    [(argv, cwd, timeout_s)] = process.gate_calls
    assert argv == [sys.executable, "/".join(("scripts", "flag_gate_check.py")), "--spec", _FLAG_SPEC_REL]
    assert cwd == tmp_path
    assert timeout_s == dispatch_module._FLAG_GATE_TIMEOUT_S


def test_dispatch_once_journals_one_warn_for_a_pre_rule_spec_and_proceeds(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """AC2 / I-O row 2: gate ``warn`` (exit 0) -> one WARN finding, the dispatch proceeds."""
    _seed_flag_gate_repo(tmp_path)
    process = GateProcess(result=ProcessResult(returncode=0, stdout=_gate_json("warn", _FLAG_WARN_ROW), stderr=""))
    attempt, fs, vcs, harness = _dispatch_flag_story(tmp_path, monkeypatch, process)

    [warning] = _flag_findings(attempt)
    assert (warning.code, warning.severity) == ("MRS-DISP-055", Severity.WARN)
    assert _FLAG_SPEC_REL in warning.message and "pre-rule" in warning.message
    assert attempt.errors == ()
    assert attempt.launched
    assert harness.calls and vcs.added
    assert any("dispatch-launch" in line for _, line, _ in fs.appended)  # the WARN rides the journaled dispatch


def test_dispatch_once_adds_no_flag_finding_when_the_gate_passes(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """AC3 / I-O row 3: gate ``pass`` -> no flag finding and the dispatch proceeds as today."""
    _seed_flag_gate_repo(tmp_path)
    process = GateProcess(result=ProcessResult(returncode=0, stdout=_gate_json("pass"), stderr=""))
    attempt, _fs, _vcs, harness = _dispatch_flag_story(tmp_path, monkeypatch, process)

    assert _flag_findings(attempt) == []
    assert attempt.errors == ()
    assert attempt.launched and harness.calls
    assert len(process.gate_calls) == 1


def test_dispatch_once_warns_once_and_proceeds_when_the_gate_script_is_absent(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """AC4 / I-O row 4: no ``scripts/flag_gate_check.py`` -> one WARN naming its absence, the dispatch proceeds, and
    nothing is run."""
    _seed_flag_gate_repo(tmp_path, with_gate=False)
    process = GateProcess(error=AssertionError("the gate must not be run when its script is absent"))
    attempt, _fs, _vcs, harness = _dispatch_flag_story(tmp_path, monkeypatch, process)

    [warning] = _flag_findings(attempt)
    assert (warning.code, warning.severity) == ("MRS-DISP-055", Severity.WARN)
    assert "scripts/flag_gate_check.py is not in this repository" in warning.message
    assert attempt.errors == ()
    assert attempt.launched and harness.calls
    assert process.gate_calls == []


@pytest.mark.parametrize(
    ("label", "process", "expected"),
    [
        (
            "exit 2",
            GateProcess(
                result=ProcessResult(
                    returncode=2,
                    stdout=json.dumps({"verdict": "unknown", "findings": [], "error": "cannot read the roster"}),
                    stderr="[flag-gate] unknown -- cannot read the roster",
                )
            ),
            "cannot read the roster",
        ),
        (
            "timeout",
            GateProcess(error=ProcessError("command timed out after 60.0s: python scripts/flag_gate_check.py")),
            "timed out after 60.0s",
        ),
        (
            "unlaunchable",
            GateProcess(error=ProcessError("cannot launch python: not found")),
            "cannot launch python",
        ),
        (
            "non-JSON output",
            GateProcess(result=ProcessResult(returncode=0, stdout="Traceback: boom", stderr="KeyError: 'x'")),
            "KeyError: 'x'",
        ),
        (
            "verdict contradicting the exit code",
            GateProcess(result=ProcessResult(returncode=0, stdout=_gate_json("red", _FLAG_RED_ROW), stderr="")),
            "contradicts its exit code",
        ),
    ],
)
def test_dispatch_once_refuses_when_the_gate_cannot_judge(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, label: str, process: GateProcess, expected: str
) -> None:
    """AC5 / I-O rows 5-6: exit 2, a timeout, or output that is not the gate's JSON -> REFUSED ``MRS-DISP-052`` naming the
    gate's failure (AD-8: unevaluable is failure), with nothing provisioned."""
    _seed_flag_gate_repo(tmp_path)
    before = _tree(tmp_path)
    attempt, fs, vcs, harness = _dispatch_flag_story(tmp_path, monkeypatch, process)

    [refusal] = [f for f in attempt.errors if f.code == "MRS-DISP-052"]
    assert expected in refusal.message, label
    assert "could not judge" in refusal.message
    assert not attempt.launched
    assert harness.calls == [] and vcs.added == [] and fs.dirs == set() and fs.appended == []
    assert _tree(tmp_path) == before


def test_the_flag_gate_refusal_is_the_first_campaign_block_detail_a_drain_reads(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A drain relays ``errors[0]`` as ``"<code>: <message>"`` -- the form ``parse_refuse_gate`` reads back, which is what
    lets ``MRS-DISP-052`` be re-preflighted."""
    from pyforge.marshal.core import dispatch_re_preflight

    _seed_flag_gate_repo(tmp_path)
    process = GateProcess(result=ProcessResult(returncode=1, stdout=_gate_json("red", _FLAG_RED_ROW), stderr=""))
    attempt, *_ = _dispatch_flag_story(tmp_path, monkeypatch, process)

    _status, detail, _findings = dispatch_module._classify_attempt("pyforge-marshal", _FLAG_STORY, attempt)
    assert detail is not None and detail.startswith("MRS-DISP-052:")
    assert dispatch_re_preflight.parse_refuse_gate(detail) == "MRS-DISP-052"
    assert dispatch_re_preflight.is_re_preflightable_gate("MRS-DISP-052")


def test_dispatch_refuses_a_story_whose_second_flag_key_is_invalid(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """DOCTOR-CAP-124 dispatch: a Story whose second key is invalid, dispatch refuses it."""
    _seed_flag_gate_repo(tmp_path)
    second = {
        "kind": "flag-key-not-in-tree",
        "severity": "fail",
        "message": "a `done` spec names flag key `pyforge.test.second`, which src/platform/config/flags.json does not hold",
        "key": "pyforge.test.second",
    }
    process = GateProcess(result=ProcessResult(returncode=1, stdout=_gate_json("red", second), stderr=""))
    attempt, fs, vcs, harness = _dispatch_flag_story(tmp_path, monkeypatch, process)

    [refusal] = [f for f in attempt.errors if f.code == "MRS-DISP-052"]
    assert "pyforge.test.second" in refusal.message
    assert not attempt.launched
    assert harness.calls == [] and vcs.added == []
    [(argv, cwd, timeout_s)] = process.gate_calls
    assert argv[-2:] == ["--spec", _FLAG_SPEC_REL]


def test_the_flag_gate_refusal_keeps_the_earlier_preflight_refusals_in_order(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The consult sits after the spec lookup: a story with no tracked spec is still ``MRS-DISP-005``, and the gate is
    never run for it."""
    slug = "pyforge-marshal"
    _init_git_repo(tmp_path, scope_slug=slug)
    (tmp_path / "scripts").mkdir()
    (tmp_path / "scripts" / "flag_gate_check.py").write_text("# stand-in\n", encoding="utf-8")
    process = GateProcess(error=AssertionError("the gate must not be run before the spec resolves"))
    attempt, *_ = _dispatch_flag_story(tmp_path, monkeypatch, process)

    assert [f.code for f in attempt.errors] == ["MRS-DISP-005"]
    assert process.gate_calls == []


def test_removing_the_flag_gate_consult_lets_the_red_fixture_dispatch(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The mutation: with ``_consult_flag_gate`` returning ``None`` the red fixture launches -- exactly what the refusal
    test above asserts does not happen, so that test fails on the mutant."""
    _seed_flag_gate_repo(tmp_path)
    monkeypatch.setattr(dispatch_module, "_consult_flag_gate", lambda **_kwargs: None)
    process = GateProcess(result=ProcessResult(returncode=1, stdout=_gate_json("red", _FLAG_RED_ROW), stderr=""))
    attempt, _fs, vcs, harness = _dispatch_flag_story(tmp_path, monkeypatch, process)

    assert attempt.errors == ()
    assert attempt.launched
    assert harness.calls and vcs.added
    assert process.gate_calls == []


# --- Story 65.2 (CAP-274): pre-launch spec binding refusal -----------------------------------------

_UNBOUND_SPEC_BODY = "\n## Intent\n\nNo verification section at all.\n"
_OUT_OF_POLICY_SPEC = """\
---
difficulty: medium
---

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` -- expected: pass
- `pixi run --frozen -e pyforge-ci pyforge-deps-test` -- expected: pass
"""


def _seed_binding_dispatch_repo(
    tmp_path: Path, *, body: str, slug: str = "pyforge-marshal", story: str = "65-2-binding"
) -> None:
    _init_git_repo(tmp_path, scope_slug=slug)
    seed_ticket(tmp_path, slug, story, plan_text=(f"---\ndifficulty: medium\n---\n{body}"))


def test_dispatch_once_refuses_an_unbound_spec_before_harness_or_worktree(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _seed_binding_dispatch_repo(tmp_path, body=_UNBOUND_SPEC_BODY)
    monkeypatch.chdir(tmp_path)
    harness = FakeBuildHarness()
    attempt = dispatch_once(
        slug="pyforge-marshal",
        story="65-2-binding",
        fs=FakeFs(),
        vcs=FakeVcs(tmp_path),
        build_harness=harness,
        process=FakeProcess(),
    )
    [refusal] = [f for f in attempt.errors if f.code == "MRS-DISP-050"]
    assert "MRS-GATE-010" in refusal.message
    assert not attempt.launched
    assert harness.calls == []


def test_dispatch_once_refuses_a_command_outside_policy_before_launch(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    body = _OUT_OF_POLICY_SPEC.replace("pyforge-deps-test", "pyforge-atlas-test")
    _seed_binding_dispatch_repo(tmp_path, body=body)
    monkeypatch.chdir(tmp_path)
    harness = FakeBuildHarness()
    attempt = dispatch_once(
        slug="pyforge-marshal",
        story="65-2-binding",
        fs=FakeFs(),
        vcs=FakeVcs(tmp_path),
        build_harness=harness,
        process=FakeProcess(),
    )
    [refusal] = [f for f in attempt.errors if f.code == "MRS-DISP-050"]
    assert "MRS-GATE-011" in refusal.message
    assert "pyforge-atlas-test" in refusal.message
    assert not attempt.launched
    assert harness.calls == []


def test_the_spec_binding_refusal_is_re_preflightable_through_classify_attempt(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    from pyforge.marshal.core import dispatch_re_preflight

    _seed_binding_dispatch_repo(tmp_path, body=_UNBOUND_SPEC_BODY)
    monkeypatch.chdir(tmp_path)
    attempt = dispatch_once(
        slug="pyforge-marshal",
        story="65-2-binding",
        fs=FakeFs(),
        vcs=FakeVcs(tmp_path),
        build_harness=FakeBuildHarness(),
        process=FakeProcess(),
    )
    _status, detail, _findings = dispatch_module._classify_attempt("pyforge-marshal", "65-2-binding", attempt)
    assert detail is not None and detail.startswith("MRS-DISP-050:")
    assert dispatch_re_preflight.parse_refuse_gate(detail) == "MRS-DISP-050"
    assert dispatch_re_preflight.is_re_preflightable_gate("MRS-DISP-050")


# --- Story 136.2 (CAP-306 amended 2026-11-30, AD-11 target (e)): the workspace-trust step ---------------------------

_TRUST_SLUG = "pyforge-marshal"
_TRUST_STORY = "136-2-an-antigravity-dispatch-profile-launches-agy-once-its-hook-is-live-verified"


def _trust_settings(home: Path, entries: list[str] | None = None) -> Path:
    settings = home / ".gemini" / "antigravity-cli" / "settings.json"
    settings.parent.mkdir(parents=True, exist_ok=True)
    settings.write_text(json.dumps({"trustedWorkspaces": entries or []}), encoding="utf-8")
    return settings


class _TrustFs(FakeFs):
    """The dispatch's fake ``FsPort`` with the real resolve, copy and lock the trust step uses."""

    def __init__(self) -> None:
        super().__init__()
        from pyforge.marshal.adapters.fs_local import LocalFs

        self.real = LocalFs()

    def resolve_path(self, path: Path) -> Path:
        return self.real.resolve_path(path)

    def copy_file(self, src: Path, dst: Path) -> None:
        self.real.copy_file(src, dst)

    # The settings file is the harness's, outside the run: read and written for real, never through FakeFs's cache.
    def read_text(self, path: Path) -> str | None:
        if path.name == "settings.json":
            return self.real.read_text(path)
        return super().read_text(path)

    def write_text_atomic(self, path: Path, content: str) -> None:
        if path.name == "settings.json":
            self.real.write_text_atomic(path, content)
            return
        super().write_text_atomic(path, content)

    def acquire_advisory_lock(self, path: Path, *, timeout_s: float) -> AdvisoryLock:
        if path.name == "settings.json":
            return self.real.acquire_advisory_lock(path, timeout_s=timeout_s)
        return super().acquire_advisory_lock(path, timeout_s=timeout_s)

    def release_advisory_lock(self, lock: AdvisoryLock) -> None:
        if lock.path.name == "settings.json.lock":
            self.real.release_advisory_lock(lock)


class _AntigravityHarness(FakeBuildHarness):
    """Resolves the packaged ``antigravity`` profile, as the walk will once steward Story 158.2 records its hook.

    Its hook listing (ruling D79) reads the guardrail hook enabled unless a test hands it ``on_listing``, which sees
    the worktree and returns the result to report."""

    def __init__(self, on_listing=None) -> None:
        super().__init__()
        self.on_listing = on_listing
        self.listing_calls: list[Path] = []

    def binary_present(self, preference=(), repo_root=None):
        from pyforge.marshal.core.harness_profile import load_packaged_profiles

        self.preference_seen = tuple(preference)
        return HarnessResolution(
            profile="antigravity", binary_path="/usr/bin/agy", spec=load_packaged_profiles()["antigravity"]
        )

    def list_hooks(self, worktree: Path, *, resolution: HarnessResolution) -> HookListingResult:
        from pyforge.marshal.ports.build_harness import HookListingResult

        self.listing_calls.append(worktree)
        if self.on_listing is not None:
            return self.on_listing(worktree)
        return HookListingResult(
            argv=("/usr/bin/agy", "-p", "/hooks"),
            worktree=str(worktree),
            hook="pyforge-session-guardrails",
            outcome="enabled",
            returncode=0,
            row="pyforge-session-guardrails  enabled  PreToolUse",
        )


def _trust_dispatch(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, fs: FakeFs, harness: _AntigravityHarness | None = None
) -> tuple[int, dict, _AntigravityHarness]:
    repo = tmp_path / "repo"
    repo.mkdir()
    _init_git_repo(repo, scope_slug=_TRUST_SLUG)
    seed_ticket(repo, _TRUST_SLUG, _TRUST_STORY, plan_text=(f"---\n---\n# spec\n{_BINDING_VERIFICATION_TAIL}"))
    monkeypatch.chdir(repo)
    harness = harness if harness is not None else _AntigravityHarness()
    import io
    from contextlib import redirect_stdout

    buffer = io.StringIO()
    with redirect_stdout(buffer):
        code = run_dispatch(
            argparse.Namespace(slug=_TRUST_SLUG, story=_TRUST_STORY, format="json", harness="antigravity"),
            fs=fs,
            vcs=FakeVcs(repo),
            build_harness=harness,
            process=FakeProcess(),
        )
    return code, json.loads(buffer.getvalue()), harness


def _journal(fs: FakeFs) -> list[dict]:
    return [json.loads(line) for _path, line, _fsync in fs.appended if '"run_id"' in line]


def test_workspace_trust_on_real_git_trusts_the_provisioned_worktree_and_no_other(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    from pyforge.marshal.adapters.fs_local import LocalFs
    from pyforge.marshal.adapters.vcs_git import GitVcs
    from pyforge.marshal.adapters.workspace_trust import trust_dispatch_worktree
    from pyforge.marshal.cli.dispatch import _ensure_dispatch_worktree
    from pyforge.marshal.core.harness_profile import load_packaged_profiles

    remote, clone = tmp_path / "remote.git", tmp_path / "clone"
    subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(remote)], check=True)
    subprocess.run(["git", "clone", "-q", str(remote), str(clone)], check=True, capture_output=True)
    _git_in(clone, "config", "user.email", "t@example.com")
    _git_in(clone, "config", "user.name", "T")
    (clone / "README.md").write_text("base\n", encoding="utf-8")
    _git_in(clone, "add", "-A")
    _git_in(clone, "commit", "-qm", "base")
    _git_in(clone, "push", "-q", "origin", "main")
    home = tmp_path / "home"
    settings = _trust_settings(home, ["/srv/earlier"])
    monkeypatch.setenv("HOME", str(home))

    provisioned = _ensure_dispatch_worktree(GitVcs(), clone, _TRUST_SLUG, _TRUST_STORY)
    expected = dispatch_core.dispatch_worktree_path(clone, _TRUST_SLUG, _TRUST_STORY)
    trust = load_packaged_profiles()["antigravity"].workspace_trust
    assert trust is not None and provisioned.worktree is not None
    result = trust_dispatch_worktree(
        LocalFs(), trust, worktree=provisioned.worktree, dispatch_path=expected, repo_root=clone
    )

    assert result.outcome == "added"
    assert expected.resolve().is_dir()
    assert json.loads(settings.read_text(encoding="utf-8"))["trustedWorkspaces"] == [
        "/srv/earlier",
        str(expected.resolve()),
    ]


@pytest.mark.parametrize("present", [False, True], ids=["refused", "trusted"])
def test_workspace_trust_runs_after_the_intent_journal_and_a_refusal_launches_nothing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, present: bool
) -> None:
    home = tmp_path / "home"
    home.mkdir()
    monkeypatch.setenv("HOME", str(home))
    if present:
        _trust_settings(home)
    fs = _TrustFs()

    code, payload, harness = _trust_dispatch(tmp_path, monkeypatch, fs)

    entries = [(e["kind"], e["phase"], e["payload"]) for e in _journal(fs)]
    kinds = [(kind, phase) for kind, phase, _payload in entries]
    trust_at = kinds.index(("dispatch-workspace-trust", "observation"))
    assert kinds[trust_at - 1] == ("dispatch-launch", "intent")
    trust_payload = entries[trust_at][2]
    if present:
        # Ruling D79: the hook listing sits between the trust entry and the launch outcome.
        assert kinds[trust_at + 1 : trust_at + 3] == [
            ("dispatch-hook-listing", "observation"),
            ("dispatch-launch", "outcome"),
        ]
        assert trust_payload["outcome"] == "added"
        assert entries[trust_at + 2][2].get("ok") is not False and len(harness.calls) == 1
    else:
        assert kinds[trust_at + 1] == ("dispatch-launch", "outcome")
        assert harness.listing_calls == [], "a trust refusal runs no hook listing"
        assert trust_payload["outcome"] == "refused" and "does not exist" in trust_payload["reason"]
        assert entries[trust_at + 1][2] == {"ok": False, "error": trust_payload["reason"]}
        assert harness.calls == [] and code != 0
        refusal = [f for f in payload["findings"] if f["code"] == "MRS-DISP-003"]
        assert refusal and "does not exist" in refusal[0]["message"]


def test_workspace_trust_recheck_right_before_launch_refuses_a_dropped_entry(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    home = tmp_path / "home"
    settings = _trust_settings(home)
    monkeypatch.setenv("HOME", str(home))

    class _DroppingFs(_TrustFs):
        """Releases the settings lock, then drops the new entry by a plain rename that takes no lock -- agy's own
        read-modify-rename -- so the loss lands after the read-back and before the re-check."""

        def release_advisory_lock(self, lock: AdvisoryLock) -> None:
            super().release_advisory_lock(lock)
            if lock.path.name == "settings.json.lock":
                dropped = settings.with_name("dropped.json")
                dropped.write_text(json.dumps({"trustedWorkspaces": []}), encoding="utf-8")
                os.replace(dropped, settings)

    fs = _DroppingFs()
    code, payload, harness = _trust_dispatch(tmp_path, monkeypatch, fs)

    assert harness.calls == [] and code != 0
    refusal = [f for f in payload["findings"] if f["code"] == "MRS-DISP-003"]
    assert refusal and "re-check" in refusal[0]["message"]
    trust = [e for e in _journal(fs) if e["kind"] == "dispatch-workspace-trust"]
    assert trust and trust[0]["payload"]["outcome"] == "added"


# --- Story 136.2, operator ruling D79 (2026-12-02): the pre-launch hook listing -----------------------------------


def test_hook_listing_runs_in_the_dispatch_worktree_after_the_trust_step_and_before_the_launch(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    home = tmp_path / "home"
    _trust_settings(home)
    monkeypatch.setenv("HOME", str(home))
    fs = _TrustFs()

    code, payload, harness = _trust_dispatch(tmp_path, monkeypatch, fs)

    kinds = [(e["kind"], e["phase"]) for e in _journal(fs)]
    listing_at = kinds.index(("dispatch-hook-listing", "observation"))
    assert kinds[listing_at - 1] == ("dispatch-workspace-trust", "observation")
    trusted = Path(_journal(fs)[listing_at - 1]["payload"]["worktree_path"]).resolve()
    assert trusted.parent == (tmp_path / "repo" / ".worktrees").resolve(), "the run's own dispatch worktree"
    assert [Path(w).resolve() for w in harness.listing_calls] == [trusted]
    assert kinds[listing_at + 1] == ("dispatch-launch", "outcome")
    assert _journal(fs)[listing_at]["payload"]["outcome"] == "enabled"
    assert payload["data"]["hook_listing"]["hook"] == "pyforge-session-guardrails"
    assert len(harness.calls) == 1 and not [f for f in payload["findings"] if f["code"] == "MRS-DISP-003"]


def test_hook_listing_not_enabled_refuses_mrs_disp_003_and_launches_nothing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    home = tmp_path / "home"
    _trust_settings(home)
    monkeypatch.setenv("HOME", str(home))
    from pyforge.marshal.ports.build_harness import HookListingResult

    fs = _TrustFs()
    reason = "the hook listing '/usr/bin/agy -p /hooks' does not list the guardrail hook 'pyforge-session-guardrails'"
    harness = _AntigravityHarness(
        on_listing=lambda worktree: HookListingResult(
            argv=("/usr/bin/agy", "-p", "/hooks"),
            worktree=str(worktree),
            hook="pyforge-session-guardrails",
            outcome="refused",
            returncode=0,
            reason=reason,
        )
    )

    code, payload, harness = _trust_dispatch(tmp_path, monkeypatch, fs, harness)

    assert harness.calls == [] and code != 0
    refusal = [f for f in payload["findings"] if f["code"] == "MRS-DISP-003"]
    assert refusal and "without its guardrail hook listed enabled" in refusal[0]["message"]
    assert reason in refusal[0]["message"]
    entries = [(e["kind"], e["phase"], e["payload"]) for e in _journal(fs)]
    listing_at = [kind for kind, _phase, _payload in entries].index("dispatch-hook-listing")
    assert entries[listing_at][2]["outcome"] == "refused"
    assert entries[listing_at + 1][:2] == ("dispatch-launch", "outcome")
    assert entries[listing_at + 1][2] == {"ok": False, "error": reason}


def test_hook_listing_a_trust_entry_dropped_during_the_listing_is_refused_by_the_recheck(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The listing runs the harness itself, which rewrites its own settings file; the trust re-check stays the last
    step before the launch, so an entry the listing's run drops is refused, not launched past."""
    home = tmp_path / "home"
    settings = _trust_settings(home)
    monkeypatch.setenv("HOME", str(home))
    fs = _TrustFs()
    enabled = _AntigravityHarness()

    def drop_then_list(worktree: Path) -> HookListingResult:
        dropped = settings.with_name("dropped.json")
        dropped.write_text(json.dumps({"trustedWorkspaces": []}), encoding="utf-8")
        os.replace(dropped, settings)
        return enabled.list_hooks(worktree, resolution=HarnessResolution(profile="antigravity"))

    code, payload, harness = _trust_dispatch(tmp_path, monkeypatch, fs, _AntigravityHarness(on_listing=drop_then_list))

    assert harness.calls == [] and code != 0
    refusal = [f for f in payload["findings"] if f["code"] == "MRS-DISP-003"]
    assert refusal and "re-check" in refusal[0]["message"]
    listing = [e for e in _journal(fs) if e["kind"] == "dispatch-hook-listing"]
    assert listing and listing[0]["payload"]["outcome"] == "enabled"
