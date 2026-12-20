"""Unit tests for Story 22.5 station in-flight guard and overlap advisory."""

from __future__ import annotations

import argparse
import subprocess
from pathlib import Path

import pytest
from dispatch_spec_fixtures import BINDING_VERIFICATION_TAIL as _BV
from pyforge.core.process import ProcessResult
from pyforge.testing_kit import ticket_store as kit
from pyforge.testing_kit.flags import flag_states, flagd_tree
from scope_triangle import point_scope_triangle

from pyforge.marshal.adapters.fs_local import FsError
from pyforge.marshal.cli.dispatch import (
    cross_station_surface_overlap_advisories,
    gather_dispatch_journal_facts,
    run_dispatch,
    station_in_flight_conflict,
)
from pyforge.marshal.core import dispatch as dispatch_core
from pyforge.marshal.core import policy
from pyforge.marshal.core.journal import (
    SCOPE_VIOLATION_ADVISORIES_FIELD,
    JournalEntryId,
    Phase,
    build_entry,
    fold,
    prepare_for_write,
    prepare_for_write_offloading_fields,
    sidecar_texts_for_lines,
)
from pyforge.marshal.core.verdict import EXIT_OK
from pyforge.marshal.dispatch_supervisor.__main__ import _verification_outcome_verdict
from pyforge.marshal.ports.build_harness import DispatchLaunchResult, HarnessResolution

# Story 116.2 (MARSHL-CAP-305): a path literal that names a tracked file is joined from its
# segments, so steward's trigger-map derivation does not read it as a file this suite opens -- each is a
# fixture path or a value the code under test names, never a read of the tracked tree.


def _init_git_repo(path: Path) -> None:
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


class FakeFs:
    def __init__(self) -> None:
        self.dirs: set[Path] = set()
        self.files: dict[Path, str] = {}
        self.appended: list[tuple[Path, str, bool]] = []

    def is_dir(self, path: Path) -> bool:
        return path in self.dirs or path.is_dir()

    def ensure_dir(self, path: Path) -> None:
        self.dirs.add(path)

    def create_dir_exclusive(self, path: Path) -> None:
        self.dirs.add(path)

    def append_line(self, path: Path, line: str, *, fsync: bool) -> None:
        self.appended.append((path, line, fsync))
        self.files[path] = self.files.get(path, "") + line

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

    def exists(self, path: Path) -> bool:
        return path.exists()


class FakeVcs:
    def __init__(self, repo_root: Path, *, head_sha: str = "baseline1234") -> None:
        self.repo_root = repo_root
        self.head_sha = head_sha
        self.added: list[tuple[Path, Path, str, str]] = []

    def repo_common_root(self, _cwd: Path) -> Path:
        return self.repo_root

    def branch_exists(self, _repo_root: Path, _branch: str) -> bool:
        return False

    def worktree_path_for_branch(self, _repo_root: Path, _branch: str) -> Path | None:
        return None

    def add_worktree(self, repo_root: Path, home: Path, branch: str, *, base: str) -> None:
        self.added.append((repo_root, home, branch, base))
        home.mkdir(parents=True, exist_ok=True)

    def worktree_head_sha(self, _worktree: Path) -> str:
        return self.head_sha


class FakeBuildHarness:
    def binary_present(self, preference=(), repo_root=None) -> HarnessResolution:
        chosen = next(iter(preference), "claude")
        return HarnessResolution(profile=chosen, binary_path=f"/usr/bin/{chosen}")

    def dispatch(self, worktree: Path, **kwargs) -> DispatchLaunchResult:
        return DispatchLaunchResult(
            pid=6060,
            command=("fake-harness",),
            model=kwargs.get("model"),
            budget_env=dict(kwargs.get("budget_env") or {}),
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
        return 6061

    def run(self, argv, *, cwd: Path, timeout_s: float | None = None) -> ProcessResult:
        self.run_calls.append(list(argv))
        return ProcessResult(returncode=self.session_check_returncode, stdout="", stderr="")


def _seed_live_dispatch_journal(
    tmp_path: Path,
    fs: FakeFs,
    *,
    slug: str,
    run_id: str,
    story_key: str,
    session_pid: int = 42,
) -> Path:
    run_dir = dispatch_core.dispatch_run_dir(tmp_path, slug, run_id)
    run_dir.mkdir(parents=True, exist_ok=True)
    worktree = tmp_path / "wt"
    worktree.mkdir(parents=True, exist_ok=True)
    fs.dirs.add(worktree)
    journal_path = run_dir / "journal.jsonl"
    intent = prepare_for_write(
        build_entry(
            id=JournalEntryId("w", 0),
            ts="2026-08-23T00:00:00.000Z",
            run_id=run_id,
            kind=dispatch_core.KIND_DISPATCH_LAUNCH,
            phase=Phase.INTENT,
            payload={
                "story_key": story_key,
                "worktree_path": str(worktree),
                "baseline_head_sha": "aaa111",
            },
        )
    ).line
    outcome = prepare_for_write(
        build_entry(
            id=JournalEntryId("w", 1),
            ts="2026-08-23T00:00:01.000Z",
            run_id=run_id,
            kind=dispatch_core.KIND_DISPATCH_LAUNCH,
            phase=Phase.OUTCOME,
            intent_id=JournalEntryId("w", 0),
            payload={"session_pid": session_pid},
        )
    ).line
    journal_text = intent + "\n" + outcome + "\n"
    journal_path.write_text(journal_text, encoding="utf-8")
    fs.files[journal_path] = journal_text
    return run_dir


def _append_journal_lines(fs: FakeFs, journal_path: Path, *lines: str) -> None:
    extra = "".join(line + "\n" for line in lines)
    with journal_path.open("a", encoding="utf-8") as fh:
        fh.write(extra)
    fs.files[journal_path] = fs.files[journal_path] + extra


def _append_verified_session(journal_path: Path, fs: FakeFs, *, run_id: str) -> None:
    verification_intent = prepare_for_write(
        build_entry(
            id=JournalEntryId("w", 2),
            ts="2026-10-02T00:00:00.000Z",
            run_id=run_id,
            kind=dispatch_core.KIND_DISPATCH_VERIFICATION,
            phase=Phase.INTENT,
            payload={"verdict": "verified"},
        )
    ).line
    verification_outcome = prepare_for_write(
        build_entry(
            id=JournalEntryId("w", 3),
            ts="2026-10-02T00:00:01.000Z",
            run_id=run_id,
            kind=dispatch_core.KIND_DISPATCH_VERIFICATION,
            phase=Phase.OUTCOME,
            intent_id=JournalEntryId("w", 2),
            payload={"verdict": "verified", "ok": True},
        )
    ).line
    _append_journal_lines(fs, journal_path, verification_intent, verification_outcome)


def _append_landing_refused(journal_path: Path, fs: FakeFs, *, run_id: str) -> None:
    land_intent = prepare_for_write(
        build_entry(
            id=JournalEntryId("w", 4),
            ts="2026-10-02T00:01:00.000Z",
            run_id=run_id,
            kind=dispatch_core.KIND_DISPATCH_LAND,
            phase=Phase.INTENT,
            payload={},
        )
    ).line
    land_outcome = prepare_for_write(
        build_entry(
            id=JournalEntryId("w", 5),
            ts="2026-10-02T00:01:01.000Z",
            run_id=run_id,
            kind=dispatch_core.KIND_DISPATCH_LAND,
            phase=Phase.OUTCOME,
            intent_id=JournalEntryId("w", 4),
            payload={"ok": False, "verdict": "refused"},
        )
    ).line
    _append_journal_lines(fs, journal_path, land_intent, land_outcome)


def _append_landing_held_for_review(journal_path: Path, fs: FakeFs, *, run_id: str, pr_number: int = 99) -> None:
    land_intent = prepare_for_write(
        build_entry(
            id=JournalEntryId("w", 4),
            ts="2026-10-02T00:01:00.000Z",
            run_id=run_id,
            kind=dispatch_core.KIND_DISPATCH_LAND,
            phase=Phase.INTENT,
            payload={},
        )
    ).line
    land_outcome = prepare_for_write(
        build_entry(
            id=JournalEntryId("w", 5),
            ts="2026-10-02T00:01:01.000Z",
            run_id=run_id,
            kind=dispatch_core.KIND_DISPATCH_LAND,
            phase=Phase.OUTCOME,
            intent_id=JournalEntryId("w", 4),
            payload={"ok": True, "verdict": "held-for-review", "pr_number": pr_number},
        )
    ).line
    _append_journal_lines(fs, journal_path, land_intent, land_outcome)


def test_declared_globs_overlap_detects_shared_prefix() -> None:
    assert dispatch_core.declared_globs_overlap("src/pkg/**", "src/pkg/foo.py")
    assert not dispatch_core.declared_globs_overlap("src/a/**", "src/b/**")


def test_serial_mode_still_refuses_unrelated_live_story(tmp_path: Path) -> None:
    """``max_parallel=1`` stays byte-identical: any LIVE story blocks."""
    from pyforge.marshal.cli.dispatch import _compose_policy

    slug = "pyforge-marshal"
    fs = FakeFs()
    _seed_live_dispatch_journal(tmp_path, fs, slug=slug, run_id="run-live", story_key="22.1")

    class LiveVcs(FakeVcs):
        def changed_files(self, repo_root: Path, worktree_path: Path, *, base: str):
            return ("src/changed.py",)

        def is_branch_merged(self, repo_root: Path, branch: str, *, into: str, into_ref: str | None = None) -> bool:
            return False

        def commit_subjects(self, repo_root: Path, ref: str):
            return ()

        def worktree_head_sha(self, worktree_path: Path) -> str:
            return "bbb222"

    conflict = station_in_flight_conflict(
        fs=fs,
        vcs=LiveVcs(tmp_path),
        process=FakeProcess(alive=True),
        repo_root=tmp_path,
        slug=slug,
        story_key="22-5-one-story-in-flight",
        effective_policy=_compose_policy(slug),
    )
    assert conflict is not None
    assert conflict.code == "MRS-DISP-021"


def _kill_switch_tree(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, key: str, on: bool) -> None:
    """A flagd tree holding one retrofit kill switch in the given state (Epic 110, CAP-7)."""
    folder = tmp_path / "flag-tree-110-18"
    folder.mkdir(exist_ok=True)
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(flagd_tree(folder, {key: "on" if on else "off"})))


@flag_states("pyforge.marshal.one_in_flight_per_station")
def test_the_one_in_flight_kill_switch_drops_only_the_busy_station_refusal(
    flag_provider: dict[str, bool], tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Story 110.18 (spec-feature-flag-governance CAP-7; CAP-163): ON, a live unrelated story refuses with
    MRS-DISP-021 (the serial-mode test above); OFF, the same station accepts the second dispatch."""
    from pyforge.marshal.cli.dispatch import _compose_policy

    on = flag_provider["pyforge.marshal.one_in_flight_per_station"]
    _kill_switch_tree(tmp_path, monkeypatch, "pyforge.marshal.one_in_flight_per_station", on)
    slug = "pyforge-marshal"
    fs = FakeFs()
    _seed_live_dispatch_journal(tmp_path, fs, slug=slug, run_id="run-live", story_key="22.1")

    class LiveVcs(FakeVcs):
        def changed_files(self, repo_root: Path, worktree_path: Path, *, base: str):
            return ("src/changed.py",)

        def is_branch_merged(self, repo_root: Path, branch: str, *, into: str, into_ref: str | None = None) -> bool:
            return False

        def commit_subjects(self, repo_root: Path, ref: str):
            return ()

        def worktree_head_sha(self, worktree_path: Path) -> str:
            return "bbb222"

    conflict = station_in_flight_conflict(
        fs=fs,
        vcs=LiveVcs(tmp_path),
        process=FakeProcess(alive=True),
        repo_root=tmp_path,
        slug=slug,
        story_key="22-5-one-story-in-flight",
        effective_policy=_compose_policy(slug),
    )
    if on:
        assert conflict is not None and conflict.code == "MRS-DISP-021"
    else:
        assert conflict is None or conflict.code != "MRS-DISP-021"


def test_unrelated_live_story_allowed_without_surface_data(
    tmp_path: Path,
) -> None:
    """Story 28.16: unrelated LIVE stories no longer blanket-refuse."""
    from pyforge.marshal.cli.dispatch import _compose_policy

    slug = "pyforge-marshal"
    fs = FakeFs()
    _seed_live_dispatch_journal(tmp_path, fs, slug=slug, run_id="run-live", story_key="22.1")

    class LiveVcs(FakeVcs):
        def changed_files(self, repo_root: Path, worktree_path: Path, *, base: str):
            return ("src/changed.py",)

        def is_branch_merged(self, repo_root: Path, branch: str, *, into: str, into_ref: str | None = None) -> bool:
            return False

        def commit_subjects(self, repo_root: Path, ref: str):
            return ()

        def worktree_head_sha(self, worktree_path: Path) -> str:
            return "bbb222"

    conflict = station_in_flight_conflict(
        fs=fs,
        vcs=LiveVcs(tmp_path),
        process=FakeProcess(alive=False),
        repo_root=tmp_path,
        slug=slug,
        story_key="22-5-one-story-in-flight",
        effective_policy=_compose_policy(slug),
        parallel_dispatch=True,
    )
    assert conflict is None


def test_surface_overlap_refuses_second_dispatch(tmp_path: Path) -> None:
    from pyforge.marshal.cli.dispatch import _compose_policy

    slug = "pyforge-marshal"
    fs = FakeFs()
    specs = tmp_path / "_bmad-output/projects/pyforge-marshal/planning-artifacts/specs"
    specs.mkdir(parents=True)
    live_spec = specs / "spec-22-1-live.md"
    live_spec.write_text(
        '---\nsurface: ["src/shared/packages/pyforge-marshal/**"]\n---\n' + _BV,
        encoding="utf-8",
    )
    cand_spec = specs / "spec-22-5-candidate.md"
    # AD-27 effective surface is policy ∩ spec (exact glob strings). The
    # candidate must declare a glob that survives intersection with the
    # auto-derived default so overlap is judged on effective surfaces.
    cand_spec.write_text(
        '---\nsurface: ["src/shared/packages/pyforge-marshal/**"]\n---\n' + _BV,
        encoding="utf-8",
    )
    _seed_live_dispatch_journal(tmp_path, fs, slug=slug, run_id="run-live", story_key="22.1")

    class LiveVcs(FakeVcs):
        def changed_files(self, repo_root: Path, worktree_path: Path, *, base: str):
            return ("src/changed.py",)

        def is_branch_merged(self, repo_root: Path, branch: str, *, into: str, into_ref: str | None = None) -> bool:
            return False

        def commit_subjects(self, repo_root: Path, ref: str):
            return ()

        def worktree_head_sha(self, worktree_path: Path) -> str:
            return "bbb222"

    conflict = station_in_flight_conflict(
        fs=fs,
        vcs=LiveVcs(tmp_path),
        process=FakeProcess(alive=True),
        repo_root=tmp_path,
        slug=slug,
        story_key="22-5-one-story-in-flight",
        effective_policy=_compose_policy(slug),
        candidate_spec_text=cand_spec.read_text(encoding="utf-8"),
        parallel_dispatch=True,
    )
    assert conflict is not None
    assert conflict.code == "MRS-DISP-034"
    assert conflict.overlap_paths


def test_redispatch_allowed_when_session_dead_and_verification_refused(
    tmp_path: Path,
) -> None:
    """Regression (2026-08-29, atlas Story 21.1): a crashed dispatch
    supervisor left ``dispatch_verification_verdict: refused`` +
    ``session_alive: false`` in the journal, but the redispatch-refusal
    check only consulted git.changed_paths (nonzero forever once any real
    edit landed before the crash), so it kept refusing redispatch of the
    SAME story indefinitely. A confirmed-dead process plus an independently
    (non-self-reported) refused verification must now let redispatch
    through instead of reading as still live."""
    from pyforge.marshal.cli.dispatch import _compose_policy

    slug = "pyforge-atlas"
    fs = FakeFs()
    run_dir = _seed_live_dispatch_journal(tmp_path, fs, slug=slug, run_id="run-dead", story_key="21.1")
    journal_path = run_dir / "journal.jsonl"
    verification_intent = prepare_for_write(
        build_entry(
            id=JournalEntryId("w", 2),
            ts="2026-08-29T19:55:44.943Z",
            run_id="run-dead",
            kind=dispatch_core.KIND_DISPATCH_VERIFICATION,
            phase=Phase.INTENT,
            payload={"verdict": "refused"},
        )
    ).line
    verification_outcome = prepare_for_write(
        build_entry(
            id=JournalEntryId("w", 3),
            ts="2026-08-29T19:55:44.943Z",
            run_id="run-dead",
            kind=dispatch_core.KIND_DISPATCH_VERIFICATION,
            phase=Phase.OUTCOME,
            intent_id=JournalEntryId("w", 2),
            payload={"verdict": "refused", "failed_gate": "MRS-GATE-001"},
        )
    ).line
    with journal_path.open("a", encoding="utf-8") as fh:
        fh.write(verification_intent + "\n" + verification_outcome + "\n")
    fs.files[journal_path] = fs.files[journal_path] + verification_intent + "\n" + verification_outcome + "\n"

    class StaleEvidenceVcs(FakeVcs):
        def changed_files(self, repo_root: Path, worktree_path: Path, *, base: str):
            return ("/".join(("src", "shared", "packages", "pyforge-atlas", "tools", "bootstrap.py")),)

        def is_branch_merged(self, repo_root: Path, branch: str, *, into: str, into_ref: str | None = None) -> bool:
            return False

        def commit_subjects(self, repo_root: Path, ref: str):
            return ()

        def worktree_head_sha(self, worktree_path: Path) -> str:
            return "aaa111"

    conflict = station_in_flight_conflict(
        fs=fs,
        vcs=StaleEvidenceVcs(tmp_path),
        process=FakeProcess(alive=False),
        repo_root=tmp_path,
        slug=slug,
        story_key="21.1",
        effective_policy=_compose_policy(slug),
    )
    assert conflict is None


def test_cross_station_dispatch_allowed_when_other_station_busy(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _init_git_repo(tmp_path)
    busy_slug = "pyforge-marshal"
    free_slug = "pyforge-doctor"
    fs = FakeFs()
    _seed_live_dispatch_journal(tmp_path, fs, slug=busy_slug, run_id="run-busy", story_key="22.1")

    story = "22-5-one-story-in-flight-per-station-stations-in-parallel-overlap-is-loud"
    for slug in (busy_slug, free_slug):
        specs = dispatch_core.planning_specs_dir(tmp_path, slug)
        specs.mkdir(parents=True, exist_ok=True)
        (specs / f"spec-{story}.md").write_text(
            '---\ndifficulty: medium\nsurface: ["src/free/**"]\n---\n' + _BV,
            encoding="utf-8",
        )
    (tmp_path / "_bmad-output" / "projects" / free_slug).mkdir(parents=True, exist_ok=True)

    class LiveVcs(FakeVcs):
        def changed_files(self, repo_root: Path, worktree_path: Path, *, base: str):
            if "marshal" in Path(worktree_path).name:
                return ("src/changed.py",)
            return ()

        def is_branch_merged(self, repo_root: Path, branch: str, *, into: str, into_ref: str | None = None) -> bool:
            return False

        def commit_subjects(self, repo_root: Path, ref: str):
            return ()

        def worktree_head_sha(self, worktree_path: Path) -> str:
            if "marshal" in Path(worktree_path).name:
                return "bbb222"
            return self.head_sha

    import os

    point_scope_triangle(tmp_path, free_slug)
    os.environ["BMAD_ACTIVE_PROJECT"] = free_slug
    args = argparse.Namespace(slug=free_slug, story=story, format="json")
    monkeypatch.chdir(tmp_path)
    code = run_dispatch(
        args,
        fs=fs,
        vcs=LiveVcs(tmp_path),
        build_harness=FakeBuildHarness(),
        process=FakeProcess(),
    )
    assert code == EXIT_OK


def test_a_stale_run_on_the_station_warns_mrs_disp_065_and_dispatch_proceeds(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Story 92.1 AC8/AC9 at the CLI: another story's run on THIS station lost its worktree (an operator sweep) and
    its session pid still reads alive (reused). ``marshal factory dispatch`` launches anyway -- never MRS-DISP-021
    -- and its envelope carries the MRS-DISP-065 WARN naming the run and the quarantine remedy."""
    import json

    _init_git_repo(tmp_path)
    slug = "pyforge-marshal"
    fs = FakeFs()
    run_dir = _seed_live_dispatch_journal(tmp_path, fs, slug=slug, run_id="run-stale", story_key="86.6")
    stale_worktree = tmp_path / "wt"
    stale_worktree.rmdir()
    fs.dirs.discard(stale_worktree)

    story = "22-5-one-story-in-flight-per-station-stations-in-parallel-overlap-is-loud"
    specs = dispatch_core.planning_specs_dir(tmp_path, slug)
    specs.mkdir(parents=True, exist_ok=True)
    (specs / f"spec-{story}.md").write_text(
        '---\ndifficulty: medium\nsurface: ["src/free/**"]\n---\n' + _BV,
        encoding="utf-8",
    )
    point_scope_triangle(tmp_path, slug)
    monkeypatch.setenv("BMAD_ACTIVE_PROJECT", slug)
    monkeypatch.chdir(tmp_path)

    class CleanVcs(FakeVcs):
        def changed_files(self, repo_root: Path, worktree_path: Path, *, base: str):
            return ()

        def is_branch_merged(self, repo_root: Path, branch: str, *, into: str, into_ref: str | None = None) -> bool:
            return False

        def commit_subjects(self, repo_root: Path, ref: str):
            return ()

    code = run_dispatch(
        argparse.Namespace(slug=slug, story=story, format="json"),
        fs=fs,
        vcs=CleanVcs(tmp_path),
        build_harness=FakeBuildHarness(),
        process=FakeProcess(alive=True),
    )

    envelope = json.loads(capsys.readouterr().out)
    codes = [finding["code"] for finding in envelope["findings"]]
    assert code == EXIT_OK
    assert "MRS-DISP-021" not in codes
    stale = [finding for finding in envelope["findings"] if finding["code"] == "MRS-DISP-065"]
    assert len(stale) == 1
    assert stale[0]["severity"] == "warn"
    assert run_dir.name in stale[0]["message"]
    assert "'86.6'" in stale[0]["message"]
    assert "dispatch-runs-quarantine/" in stale[0]["message"]
    # Story 93.1 owns MRS-DISP-064 (its recall WARN): the stale run is reported once, under 065 alone.
    about_the_stale_run = [finding for finding in envelope["findings"] if run_dir.name in finding["message"]]
    assert [finding["code"] for finding in about_the_stale_run] == ["MRS-DISP-065"]
    assert all(
        "recall layer failed" in finding["message"]
        for finding in envelope["findings"]
        if finding["code"] == "MRS-DISP-064"
    )


def test_a_live_session_group_behind_a_dead_leader_refuses_redispatch_and_reads_building(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Story 92.1 AC5 (review iteration 2, m1): the CLI readers read the whole session group, not the leader alone.
    The launched leader is dead, and a member of its group that started five minutes after the launch still runs
    (the atlas 25.1 shape). The in-flight guard refuses the same story as a live session (MRS-DISP-011), and the
    ``marshal status`` row reads ``running`` / ``building``. Both flip once the group is empty."""
    from pyforge.marshal import dispatch_verify
    from pyforge.marshal.adapters.clock_system import SystemClock
    from pyforge.marshal.cli import status as status_cli
    from pyforge.marshal.cli.dispatch import _compose_policy
    from pyforge.marshal.core import status as status_core
    from pyforge.marshal.ports.session_group import SessionGroupMember

    slug = "pyforge-marshal"
    story = "22.1"
    session_pid = 4242
    fs = FakeFs()
    run_dir = _seed_live_dispatch_journal(
        tmp_path, fs, slug=slug, run_id="run-group", story_key=story, session_pid=session_pid
    )
    launched_at = gather_dispatch_journal_facts(fs, run_dir, run_dir.name).launched_at
    assert launched_at is not None

    class Group:
        def __init__(self) -> None:
            self.members: tuple[SessionGroupMember, ...] = (
                SessionGroupMember(pid=session_pid + 7, started_at=launched_at.timestamp() + 300, is_zombie=False),
            )

        def iter_session_group_members(self, session_leader_pid: int):
            assert session_leader_pid == session_pid
            return iter(self.members)

    group = Group()
    monkeypatch.setattr(dispatch_verify, "_DEFAULT_SESSION_GROUP", group)

    class WorkingVcs(FakeVcs):
        def changed_files(self, repo_root: Path, worktree_path: Path, *, base: str):
            return ("src/changed.py",)

        def is_branch_merged(self, repo_root: Path, branch: str, *, into: str, into_ref: str | None = None) -> bool:
            return False

        def commit_subjects(self, repo_root: Path, ref: str):
            return ()

    vcs = WorkingVcs(tmp_path)
    leader_dead = FakeProcess(alive=False)

    def guard():
        return station_in_flight_conflict(
            fs=fs,
            vcs=vcs,
            process=leader_dead,
            repo_root=tmp_path,
            slug=slug,
            story_key=story,
            effective_policy=_compose_policy(slug),
        )

    def status_row() -> dict[str, object]:
        facts = status_cli._merge_dispatch_overlay(
            fs=fs,
            process=leader_dead,
            clock=SystemClock(),
            vcs=vcs,
            repo_root=tmp_path,
            slug=slug,
            facts=status_core.FleetHomeFacts(slug=slug, branch=f"loop/{slug}", has_run=False),
        )
        row, _finding = status_core.build_fleet_row(facts)
        return row

    conflict = guard()
    assert conflict is not None and conflict.code == "MRS-DISP-011"
    assert "session process alive" in conflict.message
    row = status_row()
    assert row["state"] == "running"
    assert row["current_story"] == story
    assert row["dispatch_phase"] == "building"

    group.members = ()

    assert guard() is None
    assert status_row().get("dispatch_phase") != "building"


def test_overlap_advisory_is_warn_and_dispatch_proceeds(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _init_git_repo(tmp_path)
    slug_a = "pyforge-marshal"
    slug_b = "pyforge-doctor"
    fs = FakeFs()
    _seed_live_dispatch_journal(
        tmp_path,
        fs,
        slug=slug_a,
        run_id="run-a",
        story_key="22.1",
        session_pid=99,
    )

    in_flight_story = "22-1-the-dispatch-verb-launches-one-governed-isolated-story-session"
    requested_story = "22-5-one-story-in-flight-per-station-stations-in-parallel-overlap-is-loud"
    shared_surface = 'surface: ["src/shared/**"]'
    for slug, story_name in (
        (slug_a, in_flight_story),
        (slug_b, requested_story),
    ):
        specs = dispatch_core.planning_specs_dir(tmp_path, slug)
        specs.mkdir(parents=True, exist_ok=True)
        (specs / f"spec-{story_name}.md").write_text(
            f"---\ndifficulty: medium\n{shared_surface}\n---\n{_BV}",
            encoding="utf-8",
        )
        (tmp_path / "_bmad-output" / "projects" / slug).mkdir(parents=True, exist_ok=True)

    class LiveVcs(FakeVcs):
        def changed_files(self, repo_root: Path, worktree_path: Path, *, base: str):
            return ()

        def is_branch_merged(self, repo_root: Path, branch: str, *, into: str, into_ref: str | None = None) -> bool:
            return False

        def commit_subjects(self, repo_root: Path, ref: str):
            return ()

    advisories = cross_station_surface_overlap_advisories(
        fs=fs,
        vcs=LiveVcs(tmp_path),
        process=FakeProcess(alive=True),
        repo_root=tmp_path,
        requested_slug=slug_b,
        requested_story_key=requested_story,
        requested_spec_text=f"---\n{shared_surface}\n---\n",
    )
    assert advisories
    assert advisories[0].code == "MRS-DISP-022"
    assert "LOUD ADVISORY" in advisories[0].message

    import os

    point_scope_triangle(tmp_path, slug_b)
    os.environ["BMAD_ACTIVE_PROJECT"] = slug_b
    args = argparse.Namespace(slug=slug_b, story=requested_story, format="json")
    monkeypatch.chdir(tmp_path)
    code = run_dispatch(
        args,
        fs=fs,
        vcs=LiveVcs(tmp_path),
        build_harness=FakeBuildHarness(),
        process=FakeProcess(),
    )
    assert code == EXIT_OK


def test_gather_dispatch_journal_facts_round_trips_scope_violation_advisories(
    tmp_path: Path,
) -> None:
    """Story 28.15 (CAP-17) write<->read round trip. ``dispatch_supervisor/
    __main__.py::_run_and_journal_verification`` journals ``warn``-mode
    scope-violation advisories under the ``scope_violation_advisories`` key
    of a ``KIND_DISPATCH_VERIFICATION`` OUTCOME payload;
    ``gather_dispatch_journal_facts`` folds that SAME key back into
    ``DispatchJournalFacts.verification_scope_advisories``. Every existing
    test touching this field either builds the dataclass by hand
    (``test_status.py``, ``test_dispatch_verification.py``) or exercises
    ``check_scope_with_mode`` in isolation -- none drove the real write side
    and the real read side together over an actual journal payload, so a
    key rename or a code-filter drift on either end could regress AC4's
    "visible, never journal-only" promise with every other test still
    green. Mirrors this file's own
    ``test_redispatch_allowed_when_session_dead_and_verification_refused``,
    which hand-writes a ``KIND_DISPATCH_VERIFICATION`` OUTCOME entry the
    same way but never populates ``scope_violation_advisories``."""
    slug = "pyforge-marshal"
    fs = FakeFs()
    run_dir = _seed_live_dispatch_journal(tmp_path, fs, slug=slug, run_id="run-scope", story_key="28.15")
    journal_path = run_dir / "journal.jsonl"
    advisories_payload = [
        {
            "code": "MRS-GATE-012",
            "message": (
                "scope-violation mode is 'warn' for this station -- "
                "changed path 'src/outside/surface.py' is outside the "
                "effective surface (would refuse landing under 'hard'; "
                "landing proceeds)"
            ),
            "path": "src/outside/surface.py",
        },
        {
            "code": "MRS-GATE-013",
            "message": (
                "scope-violation mode is 'warn' for this station -- a "
                "frozen path was touched (would refuse landing under "
                "'hard'; landing proceeds)"
            ),
            "path": None,
        },
    ]
    verification_intent = prepare_for_write(
        build_entry(
            id=JournalEntryId("w", 2),
            ts="2026-08-31T00:00:00.000Z",
            run_id="run-scope",
            kind=dispatch_core.KIND_DISPATCH_VERIFICATION,
            phase=Phase.INTENT,
            payload={"verdict": "verified"},
        )
    ).line
    verification_outcome = prepare_for_write(
        build_entry(
            id=JournalEntryId("w", 3),
            ts="2026-08-31T00:00:00.000Z",
            run_id="run-scope",
            kind=dispatch_core.KIND_DISPATCH_VERIFICATION,
            phase=Phase.OUTCOME,
            intent_id=JournalEntryId("w", 2),
            payload={
                "verdict": "verified",
                "ok": True,
                "failed_gate": None,
                "failed_message": None,
                "scope_violation_advisories": advisories_payload,
            },
        )
    ).line
    appended = verification_intent + "\n" + verification_outcome + "\n"
    with journal_path.open("a", encoding="utf-8") as fh:
        fh.write(appended)
    fs.files[journal_path] = fs.files[journal_path] + appended

    facts = gather_dispatch_journal_facts(fs, run_dir, "run-scope")

    assert facts.verification_scope_advisories == tuple(advisories_payload)


def test_verification_outcome_verdict_reads_legacy_sidecarred_payload(
    tmp_path: Path,
) -> None:
    """Regression: dispatch supervisor must fold sidecars before reading verdict."""
    slug = "pyforge-marshal"
    fs = FakeFs()
    run_dir = _seed_live_dispatch_journal(tmp_path, fs, slug=slug, run_id="run-sidecar", story_key="28.8")
    journal_path = run_dir / "journal.jsonl"
    payload = {
        "verdict": "verified",
        "ok": True,
        "scope_violation_advisories": [{"code": "MRS-GATE-012", "path": f"extra/{index}.py"} for index in range(500)],
    }
    prepared = prepare_for_write(
        build_entry(
            id=JournalEntryId("w", 2),
            ts="2026-09-01T00:00:00.000Z",
            run_id="run-sidecar",
            kind=dispatch_core.KIND_DISPATCH_VERIFICATION,
            phase=Phase.OUTCOME,
            intent_id=JournalEntryId("w", 1),
            payload=payload,
        )
    )
    assert prepared.sidecar_relative_path is not None
    assert prepared.sidecar_content is not None
    sidecar_path = run_dir / prepared.sidecar_relative_path
    sidecar_path.parent.mkdir(parents=True, exist_ok=True)
    sidecar_path.write_text(prepared.sidecar_content, encoding="utf-8")
    fs.files[sidecar_path] = prepared.sidecar_content
    appended = prepared.line + "\n"
    with journal_path.open("a", encoding="utf-8") as fh:
        fh.write(appended)
    fs.files[journal_path] = fs.files[journal_path] + appended

    text = fs.read_text(journal_path)
    assert text is not None
    sidecars = sidecar_texts_for_lines(
        text.splitlines(),
        read_sidecar=lambda ref: fs.read_text(run_dir / ref),
    )
    folded = fold(text.splitlines(), sidecars=sidecars)

    assert _verification_outcome_verdict(folded, "run-sidecar") == "verified"


def test_gather_dispatch_journal_facts_reads_offloaded_scope_advisories(
    tmp_path: Path,
) -> None:
    slug = "pyforge-marshal"
    fs = FakeFs()
    run_dir = _seed_live_dispatch_journal(tmp_path, fs, slug=slug, run_id="run-offload", story_key="28.15")
    journal_path = run_dir / "journal.jsonl"
    advisories = [{"code": "MRS-GATE-012", "path": f"src/outside/{index}.py"} for index in range(400)]
    prepared = prepare_for_write_offloading_fields(
        build_entry(
            id=JournalEntryId("w", 2),
            ts="2026-09-01T00:00:00.000Z",
            run_id="run-offload",
            kind=dispatch_core.KIND_DISPATCH_VERIFICATION,
            phase=Phase.OUTCOME,
            intent_id=JournalEntryId("w", 1),
            payload={
                "verdict": "verified",
                "ok": True,
                SCOPE_VIOLATION_ADVISORIES_FIELD: advisories,
            },
        ),
        offload_fields=frozenset({SCOPE_VIOLATION_ADVISORIES_FIELD}),
    )
    assert prepared.sidecar_relative_path is not None
    assert prepared.sidecar_content is not None
    sidecar_path = run_dir / prepared.sidecar_relative_path
    sidecar_path.parent.mkdir(parents=True, exist_ok=True)
    sidecar_path.write_text(prepared.sidecar_content, encoding="utf-8")
    fs.files[sidecar_path] = prepared.sidecar_content
    appended = prepared.line + "\n"
    with journal_path.open("a", encoding="utf-8") as fh:
        fh.write(appended)
    fs.files[journal_path] = fs.files[journal_path] + appended

    facts = gather_dispatch_journal_facts(fs, run_dir, "run-offload")

    assert facts.verification_verdict == "verified"
    assert len(facts.verification_scope_advisories) == 400


def test_refused_story_with_open_pr_blocks_overlapping_dispatch(tmp_path: Path) -> None:
    """Story 83.4: A refused story with an open PR blocks overlapping dispatches."""
    from pyforge.marshal.cli.dispatch import _compose_policy

    slug = "pyforge-marshal"
    fs = FakeFs()
    specs = tmp_path / "_bmad-output/projects/pyforge-marshal/planning-artifacts/specs"
    specs.mkdir(parents=True)

    # Create spec for refused story
    refused_spec = specs / "spec-82-4-refused.md"
    refused_spec.write_text(
        '---\nsurface: ["src/shared/packages/pyforge-marshal/**"]\n---\n' + _BV,
        encoding="utf-8",
    )

    # Create spec for candidate story with overlapping surface
    cand_spec = specs / "spec-82-5-candidate.md"
    cand_spec.write_text(
        '---\nsurface: ["src/shared/packages/pyforge-marshal/**"]\n---\n' + _BV,
        encoding="utf-8",
    )

    run_dir = _seed_live_dispatch_journal(tmp_path, fs, slug=slug, run_id="run-refused", story_key="82.4")
    journal_path = run_dir / "journal.jsonl"
    _append_verified_session(journal_path, fs, run_id="run-refused")
    _append_landing_refused(journal_path, fs, run_id="run-refused")

    class RefusedVcs(FakeVcs):
        def changed_files(self, repo_root: Path, worktree_path: Path, *, base: str):
            return ("src/shared/packages/pyforge-marshal/cli/dispatch.py",)

        def is_branch_merged(self, repo_root: Path, branch: str, *, into: str, into_ref: str | None = None) -> bool:
            # Refused story has unmerged branch (open PR)
            return False

        def commit_subjects(self, repo_root: Path, ref: str):
            return ()

        def worktree_head_sha(self, worktree_path: Path) -> str:
            return "bbb222"

    conflict = station_in_flight_conflict(
        fs=fs,
        vcs=RefusedVcs(tmp_path),
        process=FakeProcess(alive=False),  # Session is dead
        repo_root=tmp_path,
        slug=slug,
        story_key="82-5-candidate",
        effective_policy=_compose_policy(slug),
        candidate_spec_text=cand_spec.read_text(encoding="utf-8"),
        parallel_dispatch=True,
    )
    assert conflict is not None
    assert conflict.code == "MRS-DISP-034"
    assert conflict.in_flight_story_key == "82.4"
    assert "refused" in conflict.message


def test_held_for_review_story_with_open_pr_does_not_block_overlapping_dispatch(tmp_path: Path) -> None:
    """Story 83.18: held-for-review is not Story 83.4's refused-landing hold."""
    from pyforge.marshal.cli.dispatch import _compose_policy

    slug = "pyforge-marshal"
    fs = FakeFs()
    specs = tmp_path / "_bmad-output/projects/pyforge-marshal/planning-artifacts/specs"
    specs.mkdir(parents=True)

    held_spec = specs / "spec-83-18-held.md"
    held_spec.write_text(
        '---\nsurface: ["src/shared/packages/pyforge-marshal/**"]\n---\n' + _BV,
        encoding="utf-8",
    )
    cand_spec = specs / "spec-83-19-candidate.md"
    cand_spec.write_text(
        '---\nsurface: ["src/shared/packages/pyforge-marshal/**"]\n---\n' + _BV,
        encoding="utf-8",
    )

    run_dir = _seed_live_dispatch_journal(tmp_path, fs, slug=slug, run_id="run-held", story_key="83.18")
    journal_path = run_dir / "journal.jsonl"
    _append_verified_session(journal_path, fs, run_id="run-held")
    _append_landing_held_for_review(journal_path, fs, run_id="run-held")

    class HeldOpenPrVcs(FakeVcs):
        def changed_files(self, repo_root: Path, worktree_path: Path, *, base: str):
            return ("src/shared/packages/pyforge-marshal/cli/dispatch.py",)

        def is_branch_merged(self, repo_root: Path, branch: str, *, into: str, into_ref: str | None = None) -> bool:
            return False

        def commit_subjects(self, repo_root: Path, ref: str):
            return ()

        def worktree_head_sha(self, worktree_path: Path) -> str:
            return "ccc333"

    conflict = station_in_flight_conflict(
        fs=fs,
        vcs=HeldOpenPrVcs(tmp_path),
        process=FakeProcess(alive=False),
        repo_root=tmp_path,
        slug=slug,
        story_key="83-19-candidate",
        effective_policy=_compose_policy(slug),
        candidate_spec_text=cand_spec.read_text(encoding="utf-8"),
        parallel_dispatch=True,
    )
    assert conflict is None


def test_refused_story_with_closed_pr_allows_overlapping_dispatch(tmp_path: Path) -> None:
    """Story 83.4: A refused story with a closed PR (merged branch) allows overlapping dispatches."""
    from pyforge.marshal.cli.dispatch import _compose_policy

    slug = "pyforge-marshal"
    fs = FakeFs()
    specs = tmp_path / "_bmad-output/projects/pyforge-marshal/planning-artifacts/specs"
    specs.mkdir(parents=True)

    # Create spec for refused story
    refused_spec = specs / "spec-82-4-refused.md"
    refused_spec.write_text(
        '---\nsurface: ["src/shared/packages/pyforge-marshal/**"]\n---\n' + _BV,
        encoding="utf-8",
    )

    # Create spec for candidate story with overlapping surface
    cand_spec = specs / "spec-82-6-candidate.md"
    cand_spec.write_text(
        '---\nsurface: ["src/shared/packages/pyforge-marshal/**"]\n---\n' + _BV,
        encoding="utf-8",
    )

    run_dir = _seed_live_dispatch_journal(tmp_path, fs, slug=slug, run_id="run-refused-closed", story_key="82.4")
    journal_path = run_dir / "journal.jsonl"
    _append_verified_session(journal_path, fs, run_id="run-refused-closed")
    _append_landing_refused(journal_path, fs, run_id="run-refused-closed")

    class RefusedClosedPRVcs(FakeVcs):
        def changed_files(self, repo_root: Path, worktree_path: Path, *, base: str):
            return ("src/shared/packages/pyforge-marshal/cli/dispatch.py",)

        def is_branch_merged(self, repo_root: Path, branch: str, *, into: str, into_ref: str | None = None) -> bool:
            # Refused story has merged branch (closed PR)
            return True

        def branch_exists(self, repo_root: Path, branch: str) -> bool:
            # Simulate that the branch exists
            return True

        def worktree_path_for_branch(self, repo_root: Path, branch: str) -> Path | None:
            # Return the expected worktree path for the branch
            return tmp_path / "wt"

        def commit_subjects(self, repo_root: Path, ref: str):
            return ()

        def worktree_head_sha(self, worktree_path: Path) -> str:
            return "bbb222"

    conflict = station_in_flight_conflict(
        fs=fs,
        vcs=RefusedClosedPRVcs(tmp_path),
        process=FakeProcess(alive=False),  # Session is dead
        repo_root=tmp_path,
        slug=slug,
        story_key="82-6-candidate",
        effective_policy=_compose_policy(slug),
        candidate_spec_text=cand_spec.read_text(encoding="utf-8"),
        parallel_dispatch=True,
    )
    # Should allow dispatch since PR is closed
    assert conflict is None


def test_refused_story_with_disjoint_surfaces_allows_dispatch(tmp_path: Path) -> None:
    """Story 83.4: A refused story with disjoint surfaces allows overlapping dispatches."""
    from pyforge.marshal.cli.dispatch import _compose_policy

    slug = "pyforge-marshal"
    fs = FakeFs()
    specs = tmp_path / "_bmad-output/projects/pyforge-marshal/planning-artifacts/specs"
    specs.mkdir(parents=True)

    # Create spec for refused story
    refused_spec = specs / "spec-82-4-refused.md"
    refused_spec.write_text(
        '---\nsurface: ["src/shared/packages/pyforge-marshal/**"]\n---\n' + _BV,
        encoding="utf-8",
    )

    # Create spec for candidate story with disjoint surface
    cand_spec = specs / "spec-82-7-candidate.md"
    cand_spec.write_text(
        '---\nsurface: ["src/shared/packages/pyforge-doctor/**"]\n---\n' + _BV,
        encoding="utf-8",
    )

    run_dir = _seed_live_dispatch_journal(tmp_path, fs, slug=slug, run_id="run-refused-disjoint", story_key="82.4")
    journal_path = run_dir / "journal.jsonl"
    _append_verified_session(journal_path, fs, run_id="run-refused-disjoint")
    _append_landing_refused(journal_path, fs, run_id="run-refused-disjoint")

    class RefusedDisjointVcs(FakeVcs):
        def changed_files(self, repo_root: Path, worktree_path: Path, *, base: str):
            return ("src/shared/packages/pyforge-marshal/cli/dispatch.py",)

        def is_branch_merged(self, repo_root: Path, branch: str, *, into: str, into_ref: str | None = None) -> bool:
            # Refused story has unmerged branch (open PR)
            return False

        def commit_subjects(self, repo_root: Path, ref: str):
            return ()

        def worktree_head_sha(self, worktree_path: Path) -> str:
            return "bbb222"

    conflict = station_in_flight_conflict(
        fs=fs,
        vcs=RefusedDisjointVcs(tmp_path),
        process=FakeProcess(alive=False),  # Session is dead
        repo_root=tmp_path,
        slug=slug,
        story_key="82-7-candidate",
        effective_policy=_compose_policy(slug),
        candidate_spec_text=cand_spec.read_text(encoding="utf-8"),
        parallel_dispatch=True,
    )
    # Should allow dispatch since surfaces are disjoint
    assert conflict is None


def test_verification_refused_without_landing_does_not_block_overlapping_dispatch(
    tmp_path: Path,
) -> None:
    """Story 83.4: verification refusal alone (no PR) must not surface-hold others."""
    from pyforge.marshal.cli.dispatch import _compose_policy

    slug = "pyforge-marshal"
    fs = FakeFs()
    specs = tmp_path / "_bmad-output/projects/pyforge-marshal/planning-artifacts/specs"
    specs.mkdir(parents=True)
    cand_spec = specs / "spec-82-8-candidate.md"
    cand_spec.write_text(
        '---\nsurface: ["src/shared/packages/pyforge-marshal/**"]\n---\n' + _BV,
        encoding="utf-8",
    )
    run_dir = _seed_live_dispatch_journal(tmp_path, fs, slug=slug, run_id="run-verif-only", story_key="82.4")
    journal_path = run_dir / "journal.jsonl"
    verification_intent = prepare_for_write(
        build_entry(
            id=JournalEntryId("w", 2),
            ts="2026-10-02T00:00:00.000Z",
            run_id="run-verif-only",
            kind=dispatch_core.KIND_DISPATCH_VERIFICATION,
            phase=Phase.INTENT,
            payload={"verdict": "refused"},
        )
    ).line
    verification_outcome = prepare_for_write(
        build_entry(
            id=JournalEntryId("w", 3),
            ts="2026-10-02T00:00:00.000Z",
            run_id="run-verif-only",
            kind=dispatch_core.KIND_DISPATCH_VERIFICATION,
            phase=Phase.OUTCOME,
            intent_id=JournalEntryId("w", 2),
            payload={"verdict": "refused", "failed_gate": "MRS-GATE-001"},
        )
    ).line
    _append_journal_lines(fs, journal_path, verification_intent, verification_outcome)

    class OpenBranchVcs(FakeVcs):
        def changed_files(self, repo_root: Path, worktree_path: Path, *, base: str):
            return ("src/shared/packages/pyforge-marshal/cli/dispatch.py",)

        def is_branch_merged(self, repo_root: Path, branch: str, *, into: str, into_ref: str | None = None) -> bool:
            return False

        def commit_subjects(self, repo_root: Path, ref: str):
            return ()

        def worktree_head_sha(self, worktree_path: Path) -> str:
            return "bbb222"

    conflict = station_in_flight_conflict(
        fs=fs,
        vcs=OpenBranchVcs(tmp_path),
        process=FakeProcess(alive=False),
        repo_root=tmp_path,
        slug=slug,
        story_key="82-8-candidate",
        effective_policy=_compose_policy(slug),
        candidate_spec_text=cand_spec.read_text(encoding="utf-8"),
        parallel_dispatch=True,
    )
    assert conflict is None


def test_serial_station_refused_landing_disjoint_does_not_mrs_disp_021(tmp_path: Path) -> None:
    """Story 83.4: serial mode must not blanket-hold unrelated surfaces for refused landing."""
    from pyforge.marshal.cli.dispatch import _compose_policy

    slug = "pyforge-marshal"
    fs = FakeFs()
    specs = tmp_path / "_bmad-output/projects/pyforge-marshal/planning-artifacts/specs"
    specs.mkdir(parents=True)
    (specs / "spec-82-4-refused.md").write_text(
        '---\nsurface: ["src/shared/packages/pyforge-marshal/**"]\n---\n' + _BV,
        encoding="utf-8",
    )
    cand_spec = specs / "spec-82-9-candidate.md"
    cand_spec.write_text(
        '---\nsurface: ["src/shared/packages/pyforge-doctor/**"]\n---\n' + _BV,
        encoding="utf-8",
    )
    run_dir = _seed_live_dispatch_journal(tmp_path, fs, slug=slug, run_id="run-serial-disjoint", story_key="82.4")
    journal_path = run_dir / "journal.jsonl"
    _append_verified_session(journal_path, fs, run_id="run-serial-disjoint")
    _append_landing_refused(journal_path, fs, run_id="run-serial-disjoint")

    class RefusedDisjointVcs(FakeVcs):
        def changed_files(self, repo_root: Path, worktree_path: Path, *, base: str):
            return ("src/shared/packages/pyforge-marshal/cli/dispatch.py",)

        def is_branch_merged(self, repo_root: Path, branch: str, *, into: str, into_ref: str | None = None) -> bool:
            return False

        def commit_subjects(self, repo_root: Path, ref: str):
            return ()

        def worktree_head_sha(self, worktree_path: Path) -> str:
            return "bbb222"

    conflict = station_in_flight_conflict(
        fs=fs,
        vcs=RefusedDisjointVcs(tmp_path),
        process=FakeProcess(alive=False),
        repo_root=tmp_path,
        slug=slug,
        story_key="82-9-candidate",
        effective_policy=_compose_policy(slug),
        candidate_spec_text=cand_spec.read_text(encoding="utf-8"),
        parallel_dispatch=False,
    )
    assert conflict is None


def test_two_refused_landing_open_pr_stories_do_not_hold_each_other(tmp_path: Path) -> None:
    """Story 83.4: refused stories never block each other's re-dispatch."""
    from pyforge.marshal.cli.dispatch import _compose_policy

    slug = "pyforge-marshal"
    fs = FakeFs()
    specs = tmp_path / "_bmad-output/projects/pyforge-marshal/planning-artifacts/specs"
    specs.mkdir(parents=True)
    shared_surface = '---\nsurface: ["src/shared/packages/pyforge-marshal/**"]\n---\n' + _BV + _BV
    (specs / "spec-82-4-refused.md").write_text(shared_surface, encoding="utf-8")
    (specs / "spec-82-5-refused.md").write_text(shared_surface, encoding="utf-8")

    for run_id, story in (("run-a", "82.4"), ("run-b", "82.5")):
        run_dir = _seed_live_dispatch_journal(tmp_path, fs, slug=slug, run_id=run_id, story_key=story)
        journal_path = run_dir / "journal.jsonl"
        _append_verified_session(journal_path, fs, run_id=run_id)
        _append_landing_refused(journal_path, fs, run_id=run_id)

    class OpenBranchVcs(FakeVcs):
        def changed_files(self, repo_root: Path, worktree_path: Path, *, base: str):
            return ("src/shared/packages/pyforge-marshal/cli/dispatch.py",)

        def is_branch_merged(self, repo_root: Path, branch: str, *, into: str, into_ref: str | None = None) -> bool:
            return False

        def commit_subjects(self, repo_root: Path, ref: str):
            return ()

        def worktree_head_sha(self, worktree_path: Path) -> str:
            return "bbb222"

    conflict = station_in_flight_conflict(
        fs=fs,
        vcs=OpenBranchVcs(tmp_path),
        process=FakeProcess(alive=False),
        repo_root=tmp_path,
        slug=slug,
        story_key="82.5",
        effective_policy=_compose_policy(slug),
        candidate_spec_text=shared_surface,
        parallel_dispatch=True,
    )
    assert conflict is None


# -- marshal Story 139.28: the guard and the advisory read an in-flight ticket's declaration -----------------------

_TICKET_SLUG = "pyforge-marshal"
_TICKET_SRC = "src/shared/packages/pyforge-marshal/src/**"
_TICKET_CLI = "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/**"
_TICKET_TESTS = "src/shared/packages/pyforge-marshal/tests/**"


class _TicketLiveVcs(FakeVcs):
    """The in-flight run's worktree has work and is not merged: its session reads live."""

    def changed_files(self, repo_root: Path, worktree_path: Path, *, base: str):
        return ("src/changed.py",)

    def is_branch_merged(self, repo_root: Path, branch: str, *, into: str, into_ref: str | None = None) -> bool:
        return False

    def commit_subjects(self, repo_root: Path, ref: str):
        return ()

    def worktree_head_sha(self, worktree_path: Path) -> str:
        return "bbb222"


def _two_tickets(tmp_path: Path, candidate_surface: str) -> kit.BuiltStore:
    """Two kit-built tickets of one station: 7.1 declares ``_TICKET_SRC`` and 7.2 ``candidate_surface``, each in its
    story file; no tracked v6 story spec exists."""
    return kit.build_store(
        tmp_path,
        [
            kit.Initiative(
                _TICKET_SLUG,
                [
                    kit.Epic(
                        7,
                        "Marshal waves",
                        [
                            kit.Entry(1, "In flight", story={"surface": [_TICKET_SRC]}),
                            kit.Entry(2, "Candidate", story={"surface": [candidate_surface]}),
                        ],
                    )
                ],
            )
        ],
    )


def _ticket_conflict(tmp_path: Path, candidate_surface: str):
    built = _two_tickets(tmp_path, candidate_surface)
    fs = FakeFs()
    _seed_live_dispatch_journal(tmp_path, fs, slug=_TICKET_SLUG, run_id="run-7-1", story_key="7.1")
    effective, _findings = policy.compose(
        project_slug=_TICKET_SLUG,
        project={"epic_surfaces": {"7": [_TICKET_SRC, _TICKET_CLI, _TICKET_TESTS]}},
        flags={},
    )
    return station_in_flight_conflict(
        fs=fs,
        vcs=_TicketLiveVcs(tmp_path),
        process=FakeProcess(alive=True),
        repo_root=tmp_path,
        slug=_TICKET_SLUG,
        story_key="7.2",
        effective_policy=effective,
        candidate_spec_text=built.story_files["marshal:7.2"].read_text(encoding="utf-8"),
        parallel_dispatch=True,
    )


def test_a_ticket_whose_surface_overlaps_an_in_flight_ticket_is_refused_mrs_disp_034(tmp_path: Path) -> None:
    """Marshal Story 139.28 (DW-marshal-139-2-2): the in-flight ticket's surface is read from its story file, as the
    launch reads the candidate's; the v6 story-spec glob found nothing for a ticket, so the guard never fired."""
    conflict = _ticket_conflict(tmp_path, _TICKET_CLI)

    assert conflict is not None
    assert conflict.code == "MRS-DISP-034"
    assert "'7.2'" in conflict.message and "'7.1'" in conflict.message
    assert conflict.in_flight_story_key == "7.1"
    assert conflict.overlap_paths == (f"{_TICKET_CLI} \u2229 {_TICKET_SRC}",)


def test_a_ticket_whose_surface_is_disjoint_from_an_in_flight_ticket_is_not_refused(tmp_path: Path) -> None:
    assert _ticket_conflict(tmp_path, _TICKET_TESTS) is None


def test_two_stations_tickets_with_overlapping_surfaces_give_one_mrs_disp_022(tmp_path: Path) -> None:
    """Marshal Story 139.28: the cross-station advisory reads the in-flight ticket's story file too."""
    _init_git_repo(tmp_path)
    built = kit.build_store(
        tmp_path,
        [
            kit.Initiative(
                _TICKET_SLUG, [kit.Epic(7, "Marshal", [kit.Entry(1, "In flight", story={"surface": [_TICKET_SRC]})])]
            ),
            kit.Initiative(
                "pyforge-doctor", [kit.Epic(7, "Doctor", [kit.Entry(2, "Asked", story={"surface": [_TICKET_SRC]})])]
            ),
        ],
    )
    for slug in (_TICKET_SLUG, "pyforge-doctor"):
        (tmp_path / "_bmad-output" / "projects" / slug).mkdir(parents=True, exist_ok=True)
    fs = FakeFs()
    _seed_live_dispatch_journal(tmp_path, fs, slug=_TICKET_SLUG, run_id="run-7-1", story_key="7.1", session_pid=99)

    advisories = cross_station_surface_overlap_advisories(
        fs=fs,
        vcs=_TicketLiveVcs(tmp_path),
        process=FakeProcess(alive=True),
        repo_root=tmp_path,
        requested_slug="pyforge-doctor",
        requested_story_key="7.2",
        requested_spec_text=built.story_files["doctor:7.2"].read_text(encoding="utf-8"),
    )

    assert [finding.code for finding in advisories] == ["MRS-DISP-022"]
    assert advisories[0].severity.value == "warn"
    assert _TICKET_SLUG in advisories[0].message and "7.1" in advisories[0].message
