"""Unit tests for Story 51.11 (MARSHL-CAP-258).

A session that halts ``blocked`` correctly -- code reverted, the tracked
spec flipped to ``status: blocked`` with an Auto Run Result -- but exits
before committing that halt must be classified ``blocked``, not
``stopped_externally``: the supervisor reads the worktree's own tracked
spec before attributing an unexplained exit to an operator stop. Scoped at
the same level ``test_dispatch_supervisor_spec_block.py`` establishes for
the sibling Story 51.4 helpers: the pure classifier and the commit/journal/
promote helpers directly, with a fake git port -- no real subprocess.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from ticket_dispatch_fixture import copy_store_into_worktree, plant_story, write_plan

from pyforge.marshal.adapters.fs_local import FsError
from pyforge.marshal.adapters.vcs_git import VcsCommandError
from pyforge.marshal.core import dispatch as dispatch_core
from pyforge.marshal.core.dispatch_completion import (
    DispatchGitFacts,
)
from pyforge.marshal.core.egress import Redacted
from pyforge.marshal.core.journal import Phase
from pyforge.marshal.core.model import Finding, Severity
from pyforge.marshal.dispatch_supervisor.__main__ import (
    _attempted_change_patch_paths,
    _blocked_halt_reason,
    _commit_and_journal_blocked_halt,
)

# Story 116.2 (MARSHL-CAP-305): a path literal that names a tracked file is joined from its
# segments, so steward's trigger-map derivation does not read it as a file this suite opens -- each is a
# fixture path or a value the code under test names, never a read of the tracked tree.

_SLUG = "pyforge-marshal"
_STORY_KEY = "51.11"
_RUN_ID = "run-51-11"
_BASELINE = "c8277c03c117ff4779d54a2ff9d900f519415971"


class FakeFs:
    """Mirrors ``test_dispatch_supervisor_spec_block.py``'s FakeFs -- reads
    through to the real tree since the tracked-spec resolution helpers glob
    real files on disk."""

    def __init__(self, *, raise_fs_error_for: frozenset[Path] = frozenset()) -> None:
        self.files: dict[Path, str] = {}
        self.appended: list[tuple[Path, str, bool]] = []
        self._raise_fs_error_for = raise_fs_error_for

    def append_line(self, path: Path, line: str, *, fsync: bool) -> None:
        self.appended.append((path, line, fsync))
        text = self.files.get(path, "")
        if text and not text.endswith("\n"):
            text += "\n"
        self.files[path] = text + line + "\n"

    def write_text_atomic(self, path: Path, content: str) -> None:
        self.files[path] = content

    def read_text(self, path: Path) -> str | None:
        if path in self._raise_fs_error_for:
            raise FsError(f"cannot read {path} (test double)")
        try:
            return path.read_text(encoding="utf-8")
        except OSError:
            return None


class FakeVcs:
    def __init__(
        self,
        *,
        changed: tuple[str, ...] = (),
        changed_files_raises: bool = False,
        commit_paths_raises: bool = False,
        commit_paths_onto_remote_tip_raises: bool = False,
    ) -> None:
        self.changed = changed
        self.changed_files_raises = changed_files_raises
        self.commit_paths_raises = commit_paths_raises
        self.commit_paths_onto_remote_tip_raises = commit_paths_onto_remote_tip_raises
        self.commit_paths_calls: list[tuple[Path, tuple[Path, ...], str]] = []
        self.isolated_promote_calls: list[tuple] = []
        self.isolated_promote_reasons: list[str | None] = []

    def changed_files(self, repo_root: Path, worktree_path: Path, *, base: str):
        if self.changed_files_raises:
            raise VcsCommandError("git diff failed (test double)")
        return self.changed

    def commit_paths(self, repo_root: Path, paths: tuple[Path, ...], message: Redacted) -> str:
        if self.commit_paths_raises:
            raise VcsCommandError("git commit failed (test double)")
        self.commit_paths_calls.append((repo_root, paths, message.text))
        return "committed-sha"

    def commit_paths_onto_remote_tip(self, repo_root, *, remote, ref, writes, message, preflight_skip_reason=None):
        self.isolated_promote_calls.append((repo_root, remote.value, ref.value, tuple(writes), message.text))
        self.isolated_promote_reasons.append(
            (preflight_skip_reason.text if preflight_skip_reason is not None else None)
        )
        if self.commit_paths_onto_remote_tip_raises:
            raise VcsCommandError("git push failed: non-fast-forward (test double)")
        return "isolated-promote-sha"


def _git_facts(*, baseline_head_sha: str = _BASELINE) -> DispatchGitFacts:
    return DispatchGitFacts(
        baseline_head_sha=baseline_head_sha,
        current_head_sha="feature0002",
        changed_paths=(),
        branch_merged=False,
        story_merged_on_main=False,
    )


def _seed_spec(*, repo_root: Path, worktree: Path, slug: str, story_key: str, text: str) -> str:
    plant_story(repo_root, slug, story_key, text)
    copy_store_into_worktree(repo_root, worktree)
    plan = dispatch_core.ticket_plan_path(worktree, slug, story_key)
    assert plan is not None
    write_plan(plan, text)
    return str(plan.resolve().relative_to(worktree.resolve()))


def _worktree(tmp_path: Path, slug: str = _SLUG) -> Path:
    return tmp_path / ".worktrees" / f"dispatch-{slug}"


_BLOCKED_SPEC_TEXT = (
    "---\n"
    "status: blocked\n"
    f"baseline_revision: '{_BASELINE}'\n"
    'blocking_condition: "an intent gap"\n'
    "---\n\n"
    "## Auto Run Result\n\n"
    "Status: escalated\n"
)


# --------------------------------------------------------------------------
# _blocked_halt_reason (the four I/O matrix rows)
# --------------------------------------------------------------------------


def test_blocked_halt_reason_doctor_26_1_replay(tmp_path: Path) -> None:
    """Row 1: a genuine self-halt -- blocked, ARR, baseline matches."""
    fs = FakeFs()
    worktree = _worktree(tmp_path)
    _seed_spec(
        repo_root=tmp_path,
        worktree=worktree,
        slug=_SLUG,
        story_key=_STORY_KEY,
        text=_BLOCKED_SPEC_TEXT,
    )

    reason, stale = _blocked_halt_reason(
        fs=fs,
        repo_root=tmp_path,
        slug=_SLUG,
        story_key=_STORY_KEY,
        worktree=worktree,
        git_facts=_git_facts(),
    )

    assert reason == "an intent gap"
    assert stale is False


def test_blocked_halt_reason_operator_kill_no_signal(tmp_path: Path) -> None:
    """Row 2: clean tree, spec ``in-progress`` -- no blocked signal at all."""
    fs = FakeFs()
    worktree = _worktree(tmp_path)
    _seed_spec(
        repo_root=tmp_path,
        worktree=worktree,
        slug=_SLUG,
        story_key=_STORY_KEY,
        text="---\nstatus: in-progress\n---\n",
    )

    reason, stale = _blocked_halt_reason(
        fs=fs,
        repo_root=tmp_path,
        slug=_SLUG,
        story_key=_STORY_KEY,
        worktree=worktree,
        git_facts=_git_facts(),
    )

    assert reason is None
    assert stale is False


def test_blocked_halt_reason_stale_baseline_mismatch(tmp_path: Path) -> None:
    """Row 4: spec ``blocked`` but the ARR's baseline predates this run --
    never re-attribute a stale blocked spec from an earlier dispatch pass."""
    fs = FakeFs()
    worktree = _worktree(tmp_path)
    _seed_spec(
        repo_root=tmp_path,
        worktree=worktree,
        slug=_SLUG,
        story_key=_STORY_KEY,
        text=_BLOCKED_SPEC_TEXT,
    )

    reason, stale = _blocked_halt_reason(
        fs=fs,
        repo_root=tmp_path,
        slug=_SLUG,
        story_key=_STORY_KEY,
        worktree=worktree,
        git_facts=_git_facts(baseline_head_sha="some-other-run-baseline"),
    )

    assert reason is None
    assert stale is True


def test_stale_blocked_finding_code_is_registered() -> None:
    """The tick loop's ``elif stale:`` branch constructs a Finding with code
    ``MRS-DISP-046`` (never exercised by ``_blocked_halt_reason`` alone,
    which only returns the ``stale`` flag) -- registration lives in
    findings.py/verdict.py, not in this helper, so this is the one place
    that would have caught the code being unregistered: ``Finding.__post_init__``
    raises ``UnregisteredFindingCodeError`` for any unregistered code."""
    finding = Finding(
        code="MRS-DISP-046",
        severity=Severity.WARN,
        message="stale blocked spec baseline mismatch",
    )
    assert finding.code == "MRS-DISP-046"


def test_blocked_halt_reason_no_signal_when_no_spec(tmp_path: Path) -> None:
    fs = FakeFs()
    worktree = _worktree(tmp_path)

    reason, stale = _blocked_halt_reason(
        fs=fs,
        repo_root=tmp_path,
        slug=_SLUG,
        story_key="99.9",
        worktree=worktree,
        git_facts=_git_facts(),
    )

    assert reason is None
    assert stale is False


@pytest.mark.parametrize("reason", ["", 'blocked_reason: "waits on a ruling"\n'], ids=["no-reason", "blocked-reason"])
def test_blocked_halt_reason_no_signal_without_auto_run_result(tmp_path: Path, reason: str) -> None:
    """A bare ``status: blocked`` with no ARR section is not enough signal
    that the harness itself (rather than a hand edit) produced this halt. A
    v6 story spec's ``blocked_reason`` is none either (marshal Story 142.6)."""
    fs = FakeFs()
    worktree = _worktree(tmp_path)
    _seed_spec(
        repo_root=tmp_path,
        worktree=worktree,
        slug=_SLUG,
        story_key=_STORY_KEY,
        text=f"---\nstatus: blocked\n{reason}baseline_revision: '{_BASELINE}'\n---\n",
    )

    halt, stale = _blocked_halt_reason(
        fs=fs,
        repo_root=tmp_path,
        slug=_SLUG,
        story_key=_STORY_KEY,
        worktree=worktree,
        git_facts=_git_facts(),
    )

    # A ticket plan's ``blocked_reason`` is the halt signal even without an Auto Run Result (Story 142.6).
    if "blocked_reason" in reason:
        assert halt == "waits on a ruling"
    else:
        assert halt is None
    assert stale is False


# --------------------------------------------------------------------------
# _attempted_change_patch_paths
# --------------------------------------------------------------------------


def test_attempted_change_patch_paths_finds_patch_outside_tier3(tmp_path: Path) -> None:
    worktree = _worktree(tmp_path)
    scratch = worktree / "scratch"
    scratch.mkdir(parents=True)
    patch = scratch / "51-11-attempted-change.patch"
    patch.write_text("diff --git a/x b/x\n", encoding="utf-8")

    found = _attempted_change_patch_paths(worktree)

    assert found == (patch,)


def test_attempted_change_patch_paths_excludes_implementation_artifacts(
    tmp_path: Path,
) -> None:
    """Tier-3 (``implementation-artifacts/``) is the backlinked store that
    already survives worktree teardown on the primary checkout and must
    never be git-tracked -- a patch there is never picked up here."""
    worktree = _worktree(tmp_path)
    tier3 = worktree / "_bmad-output" / "projects" / _SLUG / "implementation-artifacts"
    tier3.mkdir(parents=True)
    (tier3 / "51-11-attempted-change.patch").write_text("diff\n", encoding="utf-8")

    found = _attempted_change_patch_paths(worktree)

    assert found == ()


# --------------------------------------------------------------------------
# _commit_and_journal_blocked_halt
# --------------------------------------------------------------------------


def test_commit_and_journal_blocked_halt_commits_and_journals(tmp_path: Path) -> None:
    fs = FakeFs()
    run_dir = tmp_path / "run"
    run_dir.mkdir()
    journal_path = run_dir / "journal.jsonl"
    fs.files[journal_path] = ""
    worktree = _worktree(tmp_path)
    worktree.mkdir(parents=True)
    vcs = FakeVcs(changed=("spec-51-11.md",))

    counter, committed = _commit_and_journal_blocked_halt(
        fs=fs,
        vcs=vcs,
        run_dir=run_dir,
        run_id="run-51-11",
        writer_id="test-writer",
        counter=0,
        repo_root=tmp_path,
        slug=_SLUG,
        story_key=_STORY_KEY,
        worktree=worktree,
        reason="an intent gap",
    )

    assert committed is True
    assert counter == 2
    assert len(vcs.commit_paths_calls) == 1
    entries = [json.loads(line) for line in fs.files[journal_path].splitlines()]
    assert entries[0]["kind"] == dispatch_core.KIND_DISPATCH_BLOCKED
    assert entries[0]["phase"] == Phase.INTENT.value
    assert entries[1]["payload"]["reason"] == "an intent gap"
    assert entries[1]["payload"]["ok"] is True


def test_commit_and_journal_blocked_halt_also_commits_attempted_change_patch(
    tmp_path: Path,
) -> None:
    fs = FakeFs()
    run_dir = tmp_path / "run"
    run_dir.mkdir()
    fs.files[run_dir / "journal.jsonl"] = ""
    worktree = _worktree(tmp_path)
    scratch = worktree / "scratch"
    scratch.mkdir(parents=True)
    (scratch / "51-11-attempted-change.patch").write_text("diff\n", encoding="utf-8")
    vcs = FakeVcs(changed=("spec-51-11.md",))

    counter, committed = _commit_and_journal_blocked_halt(
        fs=fs,
        vcs=vcs,
        run_dir=run_dir,
        run_id="run-51-11",
        writer_id="test-writer",
        counter=0,
        repo_root=tmp_path,
        slug=_SLUG,
        story_key=_STORY_KEY,
        worktree=worktree,
        reason="an intent gap",
    )

    assert committed is True
    committed_paths = vcs.commit_paths_calls[0][1]
    assert Path("scratch/51-11-attempted-change.patch") in committed_paths


def test_commit_and_journal_blocked_halt_never_widens_on_commit_failure(
    tmp_path: Path,
) -> None:
    """The classifier must never claim a durable blocked record without one
    -- narrows, never widens (spec Always bullet 1)."""
    fs = FakeFs()
    run_dir = tmp_path / "run"
    run_dir.mkdir()
    fs.files[run_dir / "journal.jsonl"] = ""
    worktree = _worktree(tmp_path)
    worktree.mkdir(parents=True)
    vcs = FakeVcs(changed=("spec-51-11.md",), commit_paths_raises=True)

    counter, committed = _commit_and_journal_blocked_halt(
        fs=fs,
        vcs=vcs,
        run_dir=run_dir,
        run_id="run-51-11",
        writer_id="test-writer",
        counter=0,
        repo_root=tmp_path,
        slug=_SLUG,
        story_key=_STORY_KEY,
        worktree=worktree,
        reason="an intent gap",
    )

    assert committed is False
    assert counter == 0
    assert fs.files[run_dir / "journal.jsonl"] == ""


def test_commit_and_journal_blocked_halt_false_when_nothing_changed(
    tmp_path: Path,
) -> None:
    fs = FakeFs()
    run_dir = tmp_path / "run"
    run_dir.mkdir()
    fs.files[run_dir / "journal.jsonl"] = ""
    worktree = _worktree(tmp_path)
    worktree.mkdir(parents=True)
    vcs = FakeVcs(changed=())

    counter, committed = _commit_and_journal_blocked_halt(
        fs=fs,
        vcs=vcs,
        run_dir=run_dir,
        run_id="run-51-11",
        writer_id="test-writer",
        counter=0,
        repo_root=tmp_path,
        slug=_SLUG,
        story_key=_STORY_KEY,
        worktree=worktree,
        reason="an intent gap",
    )

    assert committed is False
    assert counter == 0


def test_commit_and_journal_blocked_halt_leaves_the_cfe_surface_out(tmp_path: Path) -> None:
    """Story 83.19: neither a dirty CFE path nor a patch dropped inside the CFE tree rides the
    blocked-halt commit -- the station guards would refuse that commit for good."""
    fs = FakeFs()
    run_dir = tmp_path / "run"
    run_dir.mkdir()
    fs.files[run_dir / "journal.jsonl"] = ""
    worktree = _worktree(tmp_path)
    cfe_dir = worktree / ".agents" / "skills" / "conda-forge-expert"  # the real tree (Story 139.21)
    cfe_dir.mkdir(parents=True)
    (cfe_dir / "51-11-attempted-change.patch").write_text("diff\n", encoding="utf-8")
    vcs = FakeVcs(changed=("spec-51-11.md", "/".join((".agents", "skills", "conda-forge-expert", "SKILL.md"))))

    _counter, committed = _commit_and_journal_blocked_halt(
        fs=fs,
        vcs=vcs,
        run_dir=run_dir,
        run_id="run-51-11",
        writer_id="test-writer",
        counter=0,
        repo_root=tmp_path,
        slug=_SLUG,
        story_key=_STORY_KEY,
        worktree=worktree,
        reason="an intent gap",
    )

    assert committed is True
    assert vcs.commit_paths_calls[0][1] == (Path("spec-51-11.md"),)
