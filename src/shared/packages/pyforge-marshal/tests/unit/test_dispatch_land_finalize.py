"""dispatch_land_finalize: the mark, the primary's resync, the deferred-work intake and the follow-up review row.

Marshal Story 139.6 retired the ledger promotion, the landed-key ledger readback, the Tier-3 feed row, the tracked
spec and ``epics.md`` promotion and the Tier-3 spec scan with their 52 tests; the mark itself is proved in
``test_dispatch_land_marks_the_plan_live_tree.py`` and ``test_dispatch_land_finalize_marks_the_plan_live_tree.py``,
and every test here stubs it (``_no_mark``) unless it says otherwise."""

from __future__ import annotations

import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path

import pytest
from pyforge.core.planning_store import initiative_dir
from pyforge.core.process import ProcessError, ProcessResult
from pyforge.testing_kit.flags import flag_states, flagd_tree
from ticket_dispatch_fixture import seed_ticket, write_plan

from pyforge.marshal.adapters.fs_local import FsError, LocalFs
from pyforge.marshal.adapters.vcs_git import VcsCommandError
from pyforge.marshal.core.identity import normalize
from pyforge.marshal.core.journal import Phase
from pyforge.marshal.core.model import Finding, Severity
from pyforge.marshal.core.refs import ORIGIN_MAIN
from pyforge.marshal.dispatch_land_finalize.__main__ import (
    _FINALIZE_RESYNC_KIND,
    _run_deferred_work_intake,
    finalize_dispatch_land,
)

# Story 116.2 (MARSHL-CAP-305): a path literal that names a tracked file is joined from its
# segments, so steward's trigger-map derivation does not read it as a file this suite opens -- each is a
# fixture path or a value the code under test names, never a read of the tracked tree.

#: What the fake serves for a file read at `origin/main`. Story 68.1's ledger read-back (`MRS-DISP-051`) retired in
#: marshal Story 139.6; finalize's one read there now is the deferred-work ledger's. Tests that stub the promotion
#: out land `42.5` / `53.2`.
_DONE_LEDGER = "development_status:\n  epic-42: in-progress\n  42-5-x: done\n  epic-53: in-progress\n  53-2-x: done\n"


@pytest.fixture(autouse=True)
def _no_mark(monkeypatch):
    """Marshal Story 139.6: finalize's mark is proved on real stores elsewhere; here it is a clean no-op."""
    monkeypatch.setattr(
        "pyforge.marshal.dispatch_land_finalize.__main__.mark_plan_done_on_origin_main", lambda *a, **k: None
    )


class _StubVcs:
    """Story 51.9: production now calls ``vcs.has_uncommitted_changes(root)``
    directly, before ever reaching a monkeypatched ``_resync_home_branch`` --
    a bare ``object()`` can't take new attributes, so these tests (which
    aren't exercising vcs behavior itself) need this minimal fake instead.

    Story 68.1, moved by marshal Story 139.6: ``ledger_text`` is what a ``file_text_at_ref`` read at
    ``origin/main`` returns (``None`` = no such file), and the fetch or the read can be made to fail."""

    def __init__(
        self,
        *,
        dirty: bool = False,
        ledger_text: str | None = _DONE_LEDGER,
        fetch_raises: bool = False,
        read_raises: bool = False,
    ) -> None:
        self.dirty = dirty
        self.ledger_text = ledger_text
        self.fetch_raises = fetch_raises
        self.read_raises = read_raises
        self.fetch_calls: list[tuple[Path, str, str]] = []
        self.read_calls: list[tuple[Path, str, str]] = []

    def has_uncommitted_changes(self, _worktree_path: Path) -> bool:
        return self.dirty

    def fetch(self, repo_root: Path, remote: str, ref: str) -> None:
        self.fetch_calls.append((repo_root, remote, ref))
        if self.fetch_raises:
            raise VcsCommandError("git fetch origin refs/heads/main failed: could not read from remote")

    def file_text_at_ref(self, repo_root: Path, ref: str, path: str) -> str | None:
        self.read_calls.append((repo_root, ref, path))
        if self.read_raises:
            raise VcsCommandError(f"git show {ref}:{path} failed: bad object")
        return self.ledger_text

    def commit_subjects(self, _repo_root: Path, _ref: str) -> tuple[str, ...]:
        """Story 79.1: a scan with a plan makes finalize re-read ``origin/main``'s history for the
        landing gate; this fake has none (the tests that need one use ``_PublishVcs``)."""
        return ()

    def line_blame_facts(
        self,
        *,
        repo_root: Path,
        path: str,
        worktree: Path | None = None,
        ref: str | None = None,
    ) -> dict[int, tuple[str, int]]:
        _ = (repo_root, path, worktree, ref)
        return {}


def _read_finalize_resync_entry(tmp_path: Path, slug: str) -> dict:
    """Read back the single ``_FINALIZE_RESYNC_KIND`` journal entry written
    under ``tmp_path``'s real (unstubbed) ``LocalFs`` for this test run."""
    runs_dir = tmp_path / "_bmad-output" / "projects" / slug / "implementation-artifacts" / "runs"
    run_dirs = list(runs_dir.iterdir())
    assert len(run_dirs) == 1
    lines = (run_dirs[0] / "journal.jsonl").read_text(encoding="utf-8").splitlines()
    entries = [json.loads(line) for line in lines if line]
    matches = [entry for entry in entries if entry["kind"] == _FINALIZE_RESYNC_KIND]
    assert len(matches) == 1
    return matches[0]


def test_finalize_resyncs_the_primary_after_the_mark(tmp_path: Path, monkeypatch) -> None:
    """Story 51.9 (re-mint of 51.3): the mark never touches
    the primary checkout's own working tree (CAP-5), so nothing else picked
    up that write either. `dispatch_land_finalize` must reuse
    `_resync_home_branch` VERBATIM, immediately after the mark (Story 139.6),
    to fast-forward the primary checkout (``root``) onto `origin/main`'s
    tip whenever it is safely a clean `main` at its own tip."""
    seen: dict[str, object] = {}

    class _Scan:
        findings: list = []
        plan = None

    monkeypatch.setattr(
        "pyforge.marshal.dispatch_land_finalize.__main__.repo_root",
        lambda: tmp_path,
    )
    # Story 51.9: `LocalFs` is left unstubbed (real class, real `tmp_path`)
    # because the new `_resync_home_branch` + `deploy_run.write(...)`
    # observation write now exercises real fs operations. `GitVcs` is a
    # minimal `_StubVcs` (clean by default) rather than a bare `object()`,
    # since production now calls `has_uncommitted_changes` directly before
    # `_resync_home_branch` (itself monkeypatched to a no-op below).
    monkeypatch.setattr(
        "pyforge.marshal.dispatch_land_finalize.__main__.GitVcs",
        lambda: _StubVcs(),
    )

    def _capture_resync(*args, **kwargs):
        seen["resync_args"] = args
        return True

    monkeypatch.setattr(
        "pyforge.marshal.dispatch_land_finalize.__main__._resync_home_branch",
        _capture_resync,
    )

    assert finalize_dispatch_land("pyforge-steward", "42.5") == 0
    assert "resync_args" in seen
    (
        _vcs,
        resync_enabled,
        merge_strategy,
        git_repo_root,
        home,
        base,
        head_branch,
        _findings,
    ) = seen["resync_args"]
    assert resync_enabled is True
    assert merge_strategy == "merge"
    assert git_repo_root == tmp_path
    assert home == tmp_path
    assert base == "main"
    assert head_branch == "main"

    # Group 3 (IA2/BH6, review pass 2026-09-19): assert the actual written
    # journal entry, not just the mocked call's own arguments.
    entry = _read_finalize_resync_entry(tmp_path, "pyforge-steward")
    assert entry["kind"] == _FINALIZE_RESYNC_KIND
    assert entry["phase"] == Phase.OBSERVATION
    assert entry["payload"]["resynced"] is True


def test_finalize_skips_resync_on_a_dirty_primary(tmp_path: Path, monkeypatch) -> None:
    """Story 51.9 (review pass 2026-09-19, Group 1): `_resync_home_branch`
    only checks SHA-match, never dirtiness -- a dirty checkout sitting
    exactly at local `main`'s own tip would pass that check unchanged and
    still get fast-forwarded with the dirty changes in place. Guard on
    `vcs.has_uncommitted_changes(root)` BEFORE ever calling
    `_resync_home_branch`, skip it entirely when dirty, and journal
    `resynced=False`."""
    seen: dict[str, object] = {}

    class _Scan:
        findings: list = []
        plan = None

    monkeypatch.setattr(
        "pyforge.marshal.dispatch_land_finalize.__main__.repo_root",
        lambda: tmp_path,
    )
    # `LocalFs` is left unstubbed (real class, real `tmp_path`) since the
    # unconditional `deploy_run.write(...)` observation write still fires
    # on this skip branch -- only the resync call itself is skipped.
    monkeypatch.setattr(
        "pyforge.marshal.dispatch_land_finalize.__main__.GitVcs",
        lambda: _StubVcs(dirty=True),
    )

    def _capture_resync(*args, **kwargs):
        seen["resync_called"] = True
        return True

    monkeypatch.setattr(
        "pyforge.marshal.dispatch_land_finalize.__main__._resync_home_branch",
        _capture_resync,
    )

    assert finalize_dispatch_land("pyforge-steward", "42.5") == 0
    assert "resync_called" not in seen

    entry = _read_finalize_resync_entry(tmp_path, "pyforge-steward")
    assert entry["kind"] == _FINALIZE_RESYNC_KIND
    assert entry["phase"] == Phase.OBSERVATION
    assert entry["payload"]["resynced"] is False


# Story 53.2 (MARSHL-CAP-261b): `_run_deferred_work_intake`
# promotes a landed story's `deferred:` entries via
# `scripts/deferred_work_intake.py --fix` -- unit-level coverage of its own
# three branches (clean, refused, could-not-launch), plus one integration
# test proving `finalize_dispatch_land` actually wires its return value
# into the SAME `findings` list that gates the function's own return code.


class _FakeIntakeProcess:
    def __init__(self, *, returncode: int = 0, stderr: str = "", stdout: str = "") -> None:
        self.returncode = returncode
        self.stderr = stderr
        self.stdout = stdout
        self.calls: list[tuple[list[str], Path]] = []

    def run(self, tokens, *, cwd: Path):
        self.calls.append((list(tokens), cwd))
        return ProcessResult(returncode=self.returncode, stdout=self.stdout, stderr=self.stderr)


class _RaisingIntakeProcess:
    def run(self, tokens, *, cwd: Path):
        raise ProcessError("deferred_work_intake.py could not be launched")


class _FakeIntakeVcs:
    """Records ``commit_paths_onto_remote_tip`` calls; never touches a real
    git repo -- these tests never expect it to be called unless noted."""

    def __init__(self, *, raises: bool = False) -> None:
        self.raises = raises
        self.calls: list[dict] = []

    def commit_paths_onto_remote_tip(self, repo_root, *, remote, ref, writes, message, preflight_skip_reason=None):
        self.calls.append(
            {
                "repo_root": repo_root,
                "remote": remote.value,
                "ref": ref.value,
                "writes": writes,
                "message": message.text,
                "preflight_skip_reason": (preflight_skip_reason.text if preflight_skip_reason is not None else None),
            }
        )
        if self.raises:
            from pyforge.marshal.adapters.vcs_git import VcsCommandError

            raise VcsCommandError("push rejected")
        return "new-sha"


def test_run_deferred_work_intake_clean_run_returns_none(tmp_path: Path) -> None:
    """The script runs but the tracked ledger's text is unchanged (the
    fake process never touches the filesystem) -- no commit, no finding."""
    process = _FakeIntakeProcess(returncode=0)
    fs = LocalFs()
    vcs = _FakeIntakeVcs()
    assert _run_deferred_work_intake(process, fs, vcs, tmp_path, "pyforge-steward", "53.2") is None
    [argv], [cwd] = zip(*process.calls)
    assert argv[-2:] == ["--project", "steward"]
    assert "--fix" in argv
    assert cwd == tmp_path
    assert vcs.calls == []


def test_run_deferred_work_intake_refusal_returns_warn_finding(tmp_path: Path) -> None:
    process = _FakeIntakeProcess(returncode=1, stderr="no resolvable location:")
    fs = LocalFs()
    vcs = _FakeIntakeVcs()
    finding = _run_deferred_work_intake(process, fs, vcs, tmp_path, "pyforge-marshal", "53.2")
    assert finding is not None
    assert finding.code == "MRS-DISP-047"
    assert finding.severity == Severity.WARN
    assert "marshal" in finding.message
    assert "no resolvable location:" in finding.message
    assert vcs.calls == []


def test_run_deferred_work_intake_process_error_returns_warn_finding(tmp_path: Path) -> None:
    fs = LocalFs()
    vcs = _FakeIntakeVcs()
    finding = _run_deferred_work_intake(_RaisingIntakeProcess(), fs, vcs, tmp_path, "pyforge-doctor", "53.2")
    assert finding is not None
    assert finding.code == "MRS-DISP-047"
    assert finding.severity == Severity.WARN
    assert "doctor" in finding.message
    assert vcs.calls == []


def test_run_deferred_work_intake_publishes_change_and_restores_local_text(
    tmp_path: Path,
) -> None:
    """Story 53.2 review (B5/B6): when ``--fix`` actually mutates the
    tracked ledger, the new text is published onto ``origin/main`` via
    ``commit_paths_onto_remote_tip`` and ``root``'s own working-tree copy is
    restored to its pre-``--fix`` text -- never left dirty for the next
    finalize's ``has_uncommitted_changes`` gate to trip over."""
    tracked_path = initiative_dir(tmp_path, "pyforge-marshal") / "deferred-work-ledger.md"
    tracked_path.parent.mkdir(parents=True)
    tracked_path.write_text("# Deferred Work Ledger\n\nold entry\n", encoding="utf-8")

    class _WritingProcess:
        def __init__(self) -> None:
            self.calls: list[tuple[list[str], Path]] = []

        def run(self, tokens, *, cwd: Path):
            self.calls.append((list(tokens), cwd))
            tracked_path.write_text("# Deferred Work Ledger\n\nold entry\n\nnew entry\n", encoding="utf-8")
            return ProcessResult(returncode=0, stdout="", stderr="")

    process = _WritingProcess()
    fs = LocalFs()
    vcs = _FakeIntakeVcs()
    finding = _run_deferred_work_intake(process, fs, vcs, tmp_path, "pyforge-marshal", "53.2")
    assert finding is None
    assert len(vcs.calls) == 1
    call = vcs.calls[0]
    assert call["remote"] == "origin"
    assert call["ref"] == "main"
    assert call["writes"] == (
        (
            (initiative_dir(Path("."), "pyforge-marshal") / "deferred-work-ledger.md").as_posix(),
            "# Deferred Work Ledger\n\nold entry\n\nnew entry\n",
        ),
    )
    # Story 68.1 (CAP-277): the publish names its story in the preflight opt-out's reason.
    assert "53.2" in call["preflight_skip_reason"]
    assert "'marshal'" in call["preflight_skip_reason"]
    # root's own working tree is restored to the pre-`--fix` text.
    assert tracked_path.read_text(encoding="utf-8") == "# Deferred Work Ledger\n\nold entry\n"


def test_run_deferred_work_intake_warns_when_publish_fails(tmp_path: Path) -> None:
    """Story 53.2 review (B5): a failed publish to ``origin/main`` is a
    WARN, never a crash -- and the local working tree is still restored."""
    tracked_path = initiative_dir(tmp_path, "pyforge-marshal") / "deferred-work-ledger.md"
    tracked_path.parent.mkdir(parents=True)
    tracked_path.write_text("old\n", encoding="utf-8")

    class _WritingProcess:
        def run(self, tokens, *, cwd: Path):
            tracked_path.write_text("new\n", encoding="utf-8")
            return ProcessResult(returncode=0, stdout="", stderr="")

    fs = LocalFs()
    vcs = _FakeIntakeVcs(raises=True)
    finding = _run_deferred_work_intake(_WritingProcess(), fs, vcs, tmp_path, "pyforge-marshal", "53.2")
    assert finding is not None
    assert finding.code == "MRS-DISP-047"
    assert finding.severity == Severity.WARN
    assert "could not be published" in finding.message
    assert tracked_path.read_text(encoding="utf-8") == "old\n"


def test_finalize_appends_deferred_work_intake_finding_into_the_gating_findings_list(
    tmp_path: Path, monkeypatch
) -> None:
    """Black-box proof that `_run_deferred_work_intake`'s return value
    reaches the SAME `findings` list `finalize_dispatch_land` checks for a
    blocking severity: force it to return an ERROR-severity finding and
    confirm the whole finalize call goes non-zero because of it, exactly
    as it would for any other blocking finding this function collects."""
    seen: dict[str, object] = {}

    class _Scan:
        findings: list = []
        plan = None

    monkeypatch.setattr(
        "pyforge.marshal.dispatch_land_finalize.__main__.repo_root",
        lambda: tmp_path,
    )
    monkeypatch.setattr(
        "pyforge.marshal.dispatch_land_finalize.__main__.GitVcs",
        lambda: _StubVcs(),
    )
    monkeypatch.setattr(
        "pyforge.marshal.dispatch_land_finalize.__main__._resync_home_branch",
        lambda *args, **kwargs: True,
    )

    def _fake_intake(process, fs, vcs, root, project_slug, story_key, **_kwargs):
        seen["intake_args"] = (root, project_slug, story_key)
        return Finding(code="MRS-DISP-047", severity=Severity.ERROR, message="forced for test")

    monkeypatch.setattr(
        "pyforge.marshal.dispatch_land_finalize.__main__._run_deferred_work_intake",
        _fake_intake,
    )

    assert finalize_dispatch_land("pyforge-steward", "42.5") == 1
    # Story 68.1: the story key finalize hands the intake is the landed story's, never the slug.
    assert seen["intake_args"] == (tmp_path, "pyforge-steward", "42.5")


def test_finalize_stays_green_when_intake_returns_no_finding(tmp_path: Path, monkeypatch) -> None:
    """The common case: intake ran clean (or found nothing to promote) and
    returned ``None`` -- finalize must not append anything for it and must
    stay green."""
    seen: dict[str, object] = {}

    class _Scan:
        findings: list = []
        plan = None

    monkeypatch.setattr(
        "pyforge.marshal.dispatch_land_finalize.__main__.repo_root",
        lambda: tmp_path,
    )
    monkeypatch.setattr(
        "pyforge.marshal.dispatch_land_finalize.__main__.GitVcs",
        lambda: _StubVcs(),
    )
    monkeypatch.setattr(
        "pyforge.marshal.dispatch_land_finalize.__main__._resync_home_branch",
        lambda *args, **kwargs: True,
    )

    def _fake_intake(process, fs, vcs, root, project_slug, story_key, **_kwargs):
        seen["called"] = True
        return None

    monkeypatch.setattr(
        "pyforge.marshal.dispatch_land_finalize.__main__._run_deferred_work_intake",
        _fake_intake,
    )

    assert finalize_dispatch_land("pyforge-steward", "42.5") == 0
    assert seen["called"] is True


def test_finalize_journals_the_intake_finding_into_the_resync_payload(tmp_path: Path, monkeypatch) -> None:
    """Story 53.2 review (I2): the intake finding's serialized form must
    reach the ``_FINALIZE_RESYNC_KIND`` journal payload -- a WARN-severity
    intake refusal never blocks the return code, so without this the
    finding would be visible nowhere durable once it prints to stderr."""

    class _Scan:
        findings: list = []
        plan = None

    monkeypatch.setattr(
        "pyforge.marshal.dispatch_land_finalize.__main__.repo_root",
        lambda: tmp_path,
    )
    monkeypatch.setattr(
        "pyforge.marshal.dispatch_land_finalize.__main__.GitVcs",
        lambda: _StubVcs(),
    )
    monkeypatch.setattr(
        "pyforge.marshal.dispatch_land_finalize.__main__._resync_home_branch",
        lambda *args, **kwargs: True,
    )

    def _fake_intake(process, fs, vcs, root, project_slug, story_key, **_kwargs):
        return Finding(code="MRS-DISP-047", severity=Severity.WARN, message="forced for test")

    monkeypatch.setattr(
        "pyforge.marshal.dispatch_land_finalize.__main__._run_deferred_work_intake",
        _fake_intake,
    )

    assert finalize_dispatch_land("pyforge-steward", "42.5") == 0
    entry = _read_finalize_resync_entry(tmp_path, "pyforge-steward")
    assert entry["payload"]["deferred_work_intake_finding"] == {
        "code": "MRS-DISP-047",
        "severity": "warn",
        "message": "forced for test",
    }


def test_finalize_journals_a_null_intake_finding_when_intake_is_clean(tmp_path: Path, monkeypatch) -> None:
    """The common (no-op) case journals an explicit ``None``, not an
    absent key -- so a reader never has to distinguish "never ran" from
    "ran clean"."""

    class _Scan:
        findings: list = []
        plan = None

    monkeypatch.setattr(
        "pyforge.marshal.dispatch_land_finalize.__main__.repo_root",
        lambda: tmp_path,
    )
    monkeypatch.setattr(
        "pyforge.marshal.dispatch_land_finalize.__main__.GitVcs",
        lambda: _StubVcs(),
    )
    monkeypatch.setattr(
        "pyforge.marshal.dispatch_land_finalize.__main__._resync_home_branch",
        lambda *args, **kwargs: True,
    )
    monkeypatch.setattr(
        "pyforge.marshal.dispatch_land_finalize.__main__._run_deferred_work_intake",
        lambda process, fs, vcs, root, project_slug, story_key, **_kwargs: None,
    )

    assert finalize_dispatch_land("pyforge-steward", "42.5") == 0
    entry = _read_finalize_resync_entry(tmp_path, "pyforge-steward")
    assert entry["payload"]["deferred_work_intake_finding"] is None


# --- 53.2 landing (2026-09-20): the touched-module coverage floor measured this
# module at 77% -- the branches below were the uncovered ones: the CLI entry,
# a malformed story key, a contended deferred-work lock, and the 51.7
# corroboration re-gate over a non-empty promotion plan.


def test_main_parses_argv_and_forwards_the_optional_worktree(monkeypatch, tmp_path: Path) -> None:
    from pyforge.marshal.dispatch_land_finalize import __main__ as mod

    seen: list[tuple] = []
    monkeypatch.setattr(
        mod,
        "finalize_dispatch_land",
        lambda slug, key, worktree, **kwargs: seen.append((slug, key, worktree)) or 0,
    )
    assert mod.main(["pyforge-marshal", "53.2"]) == 0
    assert mod.main(["pyforge-marshal", "53.2", str(tmp_path)]) == 0
    assert seen == [("pyforge-marshal", "53.2", None), ("pyforge-marshal", "53.2", tmp_path)]


def test_a_malformed_story_key_is_refused_before_any_mark(monkeypatch, tmp_path: Path, capsys) -> None:
    from pyforge.marshal.dispatch_land_finalize import __main__ as mod

    monkeypatch.setattr(mod, "repo_root", lambda: tmp_path)
    monkeypatch.setattr(
        mod, "mark_plan_done_on_origin_main", lambda *a, **k: (_ for _ in ()).throw(AssertionError("marked"))
    )
    assert mod.finalize_dispatch_land("pyforge-marshal", "not-a-key") == 1
    assert "dispatch land finalize:" in capsys.readouterr().err


def test_a_contended_deferred_work_lock_is_a_warn_finding_not_a_crash(tmp_path: Path) -> None:
    class _LockedFs(LocalFs):
        def acquire_advisory_lock(self, path, *, timeout_s):
            raise FsError(f"lock held: {path}")

    finding = _run_deferred_work_intake(
        _FakeIntakeProcess(), _LockedFs(), _FakeIntakeVcs(), tmp_path, "pyforge-marshal", "53.2"
    )
    assert finding is not None and finding.code == "MRS-DISP-047" and finding.severity == Severity.WARN
    assert "lock" in finding.message and "marshal" in finding.message


# --- Story 79.1 fixtures, kept for the follow-up review tests below: a fake git whose `origin/main` history shows the
# landing's merge subject only AFTER `fetch`, as a real GitHub merge does. (Marshal Story 139.6 retired the feed row,
# tracked-spec and epics promotions these fixtures were first written for.)

_SLUG_79 = "pyforge-marshal"
_FEED_KEY_79 = "79-1-a-landing-promotes-the-feed-row"
_FEED_HEADER_79 = "generated: 2026-10-01T00:00:00Z\nproject: pyforge-marshal\n"
_FEED_BACKLOG_79 = (
    f"{_FEED_HEADER_79}development_status:\n  epic-79: in-progress\n  {_FEED_KEY_79}: backlog\n"
    "  79-2-another-story: backlog\n"
)
_DONE_LEDGER_79 = (
    f"development_status:\n  epic-79: in-progress\n  {_FEED_KEY_79}: done\n  79-2-another-story: backlog\n"
)
#: A `dispatch/<slug>/<key>` merge is trusted outright; a station-branch merge needs the spec `done` on origin/main.
_DISPATCH_MERGE_79 = "Merge pull request #1705 from rxm7706/dispatch/pyforge-marshal/79.1"
_SPEC_NAME_79 = "spec-79-1-a-landing-promotes-the-feed-row.md"
_SPEC_REL_79 = f"_bmad-output/projects/{_SLUG_79}/planning-artifacts/specs/{_SPEC_NAME_79}"
# Default fake origin epics: the landed story's section carries no **Status:** line (Story 22.13 no-op).
_DEFAULT_FAKE_EPICS_79 = "### Story 79.1: x\n\nSection without a status line.\n"
_TRACKED_SPEC_79 = (
    "---\ntitle: \"79.1: x\"\nstatus: 'backlog'\n---\n\n## Review Triage Log\n\n- No independent review has run yet.\n"
)
_FINALIZE_MOD_79 = "pyforge.marshal.dispatch_land_finalize.__main__"


def _feed_path_79(root: Path) -> Path:
    return root / "_bmad-output" / "projects" / _SLUG_79 / "implementation-artifacts" / "sprint-status.yaml"


def _write_feed_79(root: Path, text: str = _FEED_BACKLOG_79) -> Path:
    path = _feed_path_79(root)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def _write_tracked_spec_79(root: Path, text: str = _TRACKED_SPEC_79, name: str = _SPEC_NAME_79) -> Path:
    story = name.removeprefix("spec-").removesuffix(".md")
    plan = seed_ticket(root, _SLUG_79, story, status="done", plan_text=text)
    write_plan(plan, text)
    return plan


class _Plan79:
    to_promote: tuple = ()


class _PlannedScan:
    """A scan that HAS a plan, with nothing for the Tier-3 promotion to copy -- the shape a session that
    committed its tracked spec itself leaves -- and the merge subjects it read BEFORE finalize's fetch."""

    def __init__(self, subjects: tuple[str, ...] = ()) -> None:
        self.findings: list = []
        self.plan = _Plan79()
        self.combined_subjects = subjects
        self.template = "Merge {slug}/{key} into main"


class _PublishVcs(_StubVcs):
    """`_StubVcs` that answers the tracked-spec read separately from the ledger read, records (or refuses)
    the `commit_paths_onto_remote_tip` publishes, and models `origin/main`'s history as a real merge leaves
    it: BEFORE `fetch` it reads ``('base',)``, AFTER it ``merge_subjects`` on top of ``'base'``."""

    def __init__(
        self,
        *,
        spec_text: str | None = None,
        epics_text: str | None = _DEFAULT_FAKE_EPICS_79,
        spec_read_raises: bool = False,
        epics_read_raises: bool = False,
        publish_raises: bool = False,
        merge_subjects: tuple[str, ...] = (_DISPATCH_MERGE_79,),
        history_raises: bool = False,
        fail_fetch_from: int | None = None,
        **kwargs,
    ) -> None:
        super().__init__(**kwargs)
        self.fail_fetch_from = fail_fetch_from
        self.spec_text = spec_text
        self.epics_text = epics_text
        self.spec_read_raises = spec_read_raises
        self.epics_read_raises = epics_read_raises
        self.publish_raises = publish_raises
        self.merge_subjects = merge_subjects
        self.history_raises = history_raises
        self.fetched = False
        self.subject_reads: list[tuple[str, bool]] = []
        self.publishes: list[dict] = []

    def fetch(self, repo_root: Path, remote: str, ref: str) -> None:
        super().fetch(repo_root, remote, ref)
        if self.fail_fetch_from is not None and len(self.fetch_calls) >= self.fail_fetch_from:
            raise VcsCommandError("git fetch origin refs/heads/main failed: could not read from remote")
        self.fetched = True

    def commit_subjects(self, _repo_root: Path, ref: str) -> tuple[str, ...]:
        self.subject_reads.append((ref, self.fetched))
        if self.history_raises and self.fetched:
            raise VcsCommandError(f"git log {ref} --format=%s failed: bad object")
        if ref == ORIGIN_MAIN and self.fetched:
            return (*self.merge_subjects, "base")
        return ("base",)

    def file_text_at_ref(self, repo_root: Path, ref: str, path: str) -> str | None:
        if path.endswith("sprint-status-ledger.yaml"):
            return super().file_text_at_ref(repo_root, ref, path)
        self.read_calls.append((repo_root, ref, path))
        if path.endswith("planning-artifacts/epics.md") and self.epics_read_raises:
            raise VcsCommandError(f"git show {ref}:{path} failed: bad object")
        if self.spec_read_raises and not path.endswith("planning-artifacts/epics.md"):
            raise VcsCommandError(f"git show {ref}:{path} failed: bad object")
        if path.endswith("planning-artifacts/epics.md"):
            return self.epics_text
        return self.spec_text

    def commit_paths_onto_remote_tip(self, repo_root, *, remote, ref, writes, message, preflight_skip_reason=None):
        if self.publish_raises:
            raise VcsCommandError("git push origin main failed: not a fast-forward")
        self.publishes.append(
            {
                "remote": remote.value,
                "ref": ref.value,
                "writes": writes,
                "message": message.text,
                "preflight_skip_reason": (preflight_skip_reason.text if preflight_skip_reason is not None else None),
            }
        )
        return "deadbeefdeadbeef"


def _observation_79(tmp_path: Path) -> dict:
    return _read_finalize_resync_entry(tmp_path, _SLUG_79)["payload"]


def _journaled_findings_79(tmp_path: Path) -> list[dict]:
    return _observation_79(tmp_path)["findings"]


# -- the Tier-3 feed row (AC 1-3) ----------------------------------------------------------------


# -- the tracked spec (AC 4) ---------------------------------------------------------------------


# -- the gate (AC 5): fed FRESH evidence --------------------------------------------------------


# -- real git: the stale scan, the gate's own fetch, and the spec publish through the real adapter ---------


def _git_79(repo: Path, *args: str) -> str:
    result = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, check=False)
    assert result.returncode == 0, result.stderr
    return result.stdout


def _configure_git_79(repo: Path) -> None:
    _git_79(repo, "config", "user.email", "test@example.com")
    _git_79(repo, "config", "user.name", "Test")
    _git_79(repo, "config", "commit.gpgsign", "false")
    _git_79(repo, "config", "core.hooksPath", "/dev/null")  # never the machine's own pre-push hook


# -- Story 66.1 (MARSHL-CAP-275): a recommended follow-up review rides into the ledger --------
#
# The REAL `_run_deferred_work_intake` runs here (a fake process for the script, the real `LocalFs` over a real
# ledger file in `tmp_path`); only git is a fake. `_FrrVcs` serves the deferred-work ledger AT `origin/main`
# -- the text a publish replaces, which is what the row is built on -- apart from the primary's own copy, and
# keeps it current: a published ledger becomes what the next fetch reads.

_FRR_KEY = "51.2"
_FRR_NAME = "spec-51-2-the-landing-record-follows-the-session-s-write-not-the-primary-s-directory.md"
_FRR_SPEC_REL = f"_bmad-output/projects/{_SLUG_79}/planning-artifacts/specs/{_FRR_NAME}"
# Marshal Story 139.6: the tracked ledger is the initiative's.
_FRR_LEDGER_REL = (initiative_dir(Path("."), _SLUG_79) / "deferred-work-ledger.md").as_posix()
_FRR_ID = "DW-FRR-51-2"
_FRR_SPEC = (
    "---\ntitle: '51.2: x'\nstatus: 'done'\nreview_loop_iteration: 1\nfollowup_review_recommended: true\n---\n\n"
    "## Auto Run Result\n"
)
#: The hand-filed row for the same story: a `DW-FU-` id, never the dispatch twin's `DW-FRR-`.
_FRR_BASE_LEDGER = "# Deferred Work Ledger\n\n### DW-FU-51-2-1: hand-filed\n\n- source_spec: `x`\n  status: open\n"
#: A row a concurrent finalize published onto origin/main after the primary's copy was last synced.
_FRR_CONCURRENT_ROW = (
    "\n### DW-CONCURRENT-1: published since the primary's copy\n\n- source_spec: `y`\n  status: open\n"
)
_FRR_DONE_TWIN = (
    "development_status:\n  epic-51: in-progress\n  51-2-the-landing-record-follows-the-session-s-write: done\n"
)


class _FixedClock:
    def now(self) -> datetime:
        return datetime(2026, 10, 1, 12, 0, tzinfo=timezone.utc)

    def monotonic(self) -> float:
        return 0.0


class _FrrVcs(_PublishVcs):
    """`_PublishVcs` for story 51.2 (spec `done` and flagged at `origin/main`) that also serves the deferred-work
    ledger at `origin/main` (`origin_ledger`, `None` = absent) and applies a published ledger to it.

    The carry's own fetch is observable: the carry reads the spec at `origin/main` first and fetches second, so
    a fetch after that read is the carry's (`carry_fetched`). `stale_until_carry_fetch` is the ledger the tip
    shows until that fetch has run (a clone that has not yet fetched); `carry_fetch_raises` makes that fetch fail."""

    def __init__(
        self,
        *,
        origin_ledger: str | None = _FRR_BASE_LEDGER,
        origin_ledger_raises: bool = False,
        stale_until_carry_fetch: str | None = None,
        carry_fetch_raises: bool = False,
        **kwargs,
    ) -> None:
        kwargs.setdefault("ledger_text", _FRR_DONE_TWIN)
        kwargs.setdefault("spec_text", _FRR_SPEC)
        super().__init__(**kwargs)
        self.origin_ledger = origin_ledger
        self.origin_ledger_raises = origin_ledger_raises
        self.stale_until_carry_fetch = stale_until_carry_fetch
        self.carry_fetch_raises = carry_fetch_raises
        self.carry_fetched = False
        self.ledger_refs: list[str] = []

    def fetch(self, repo_root: Path, remote: str, ref: str) -> None:
        if self._carry_started():
            if self.carry_fetch_raises:
                self.fetch_calls.append((repo_root, remote, ref))
                raise VcsCommandError("git fetch origin refs/heads/main failed: could not read from remote")
            self.carry_fetched = True
        super().fetch(repo_root, remote, ref)

    def _carry_started(self) -> bool:
        return any(path == _FRR_SPEC_REL for _root, _ref, path in self.read_calls)

    def file_text_at_ref(self, repo_root: Path, ref: str, path: str) -> str | None:
        if path == _FRR_LEDGER_REL:
            self.ledger_refs.append(ref)
            if self.origin_ledger_raises:
                raise VcsCommandError(f"git show {ref}:{path} failed: bad object")
            if self.stale_until_carry_fetch is not None and not self.carry_fetched:
                return self.stale_until_carry_fetch
            return self.origin_ledger
        return super().file_text_at_ref(repo_root, ref, path)

    def commit_paths_onto_remote_tip(self, repo_root, *, remote, ref, writes, message, preflight_skip_reason=None):
        sha = super().commit_paths_onto_remote_tip(
            repo_root,
            remote=remote,
            ref=ref,
            writes=writes,
            message=message,
            preflight_skip_reason=preflight_skip_reason,
        )
        for rel, text in writes:
            if rel == _FRR_LEDGER_REL:
                self.origin_ledger = text
        return sha


class _AddingIntakeProcess:
    """The intake script as it runs when it files a row of its own: appends to the primary's ledger file (and, with
    a non-zero ``returncode``, then refuses -- a script that wrote before it failed)."""

    def __init__(self, ledger: Path, *, returncode: int = 0) -> None:
        self.ledger = ledger
        self.returncode = returncode
        self.calls: list[list[str]] = []

    def run(self, tokens, *, cwd: Path):
        self.calls.append(list(tokens))
        self.ledger.write_text(
            self.ledger.read_text(encoding="utf-8") + "\n### DW-INTAKE-1: filed by intake\n", encoding="utf-8"
        )
        return ProcessResult(returncode=self.returncode, stdout="", stderr="intake exploded" if self.returncode else "")


class _LedgerLockedFs(LocalFs):
    """The deferred-work ledger's advisory lock is held by another finalize; every other lock is free."""

    def acquire_advisory_lock(self, path, *, timeout_s):
        if path.name == "deferred-work-ledger.md":
            raise FsError(f"lock held: {path}")
        return super().acquire_advisory_lock(path, timeout_s=timeout_s)


def _frr_ledger_path(root: Path) -> Path:
    return root / _FRR_LEDGER_REL


def _frr_setup(root: Path, ledger: str | None = _FRR_BASE_LEDGER, *, spec: bool = True) -> Path:
    """The primary checkout's own files: the story's ticket plan (so the path resolves locally) and the ledger."""
    global _FRR_SPEC_REL
    if spec:
        plan = _write_tracked_spec_79(root, text=_FRR_SPEC, name=_FRR_NAME)
        _FRR_SPEC_REL = plan.relative_to(root).as_posix()
    path = _frr_ledger_path(root)
    if ledger is not None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(ledger, encoding="utf-8")
    return path


def _frr_finalize(
    monkeypatch,
    root: Path,
    vcs,
    process=None,
    *,
    worktree: Path | None = None,
    fs=None,
    with_clock: bool = True,
    **finalize_kwargs,
) -> int:
    monkeypatch.setattr(f"{_FINALIZE_MOD_79}.repo_root", lambda: root)
    monkeypatch.setattr(f"{_FINALIZE_MOD_79}.GitVcs", lambda: vcs)
    if fs is not None:
        monkeypatch.setattr(f"{_FINALIZE_MOD_79}.LocalFs", lambda: fs)
    monkeypatch.setattr(f"{_FINALIZE_MOD_79}._resync_home_branch", lambda *a, **k: True)
    process = process if process is not None else _FakeIntakeProcess(returncode=0)
    clock = _FixedClock() if with_clock else None
    return finalize_dispatch_land(
        _SLUG_79, _FRR_KEY, worktree=worktree, process=process, clock=clock, **finalize_kwargs
    )


def _frr_published_ledger(vcs: _PublishVcs) -> str:
    [publish] = vcs.publishes
    [(path, text)] = publish["writes"]
    assert path == _FRR_LEDGER_REL
    return text


def _frr_promoted_id(root: Path) -> str | None:
    return _observation_79(root)["followup_review_promoted_id"]


def _frr_messages(root: Path) -> list[str]:
    return [finding["message"] for finding in _journaled_findings_79(root)]


def test_finalize_publishes_one_followup_review_row_for_a_flagged_landing(tmp_path: Path, monkeypatch) -> None:
    """AC 1: the landed story's spec on origin/main reads `done` with the flag true and the ledger carries no
    `DW-FRR-51-2` -> exactly one row is published onto origin/main's ledger, the ledger's own rows are untouched,
    the payload names it, and the primary's working copy is back to what it was."""
    ledger = _frr_setup(tmp_path)
    vcs = _FrrVcs()

    assert _frr_finalize(monkeypatch, tmp_path, vcs) == 0

    published = _frr_published_ledger(vcs)
    assert published.startswith(_FRR_BASE_LEDGER)
    assert published.count(f"### {_FRR_ID}:") == 1
    row = published[len(_FRR_BASE_LEDGER) :]
    assert f"- source_spec: `{_FRR_SPEC_REL}`" in row
    assert f"  location: {_FRR_SPEC_REL}" in row
    assert "  origin: dispatch-followup-review" in row
    assert "  severity: low" in row
    assert "  status: open" in row
    assert "  promoted: 2026-10-01 — dispatch-land finalize" in row
    [publish] = vcs.publishes
    assert (publish["remote"], publish["ref"]) == ("origin", "main")
    assert _FRR_ID in publish["message"] and _FRR_KEY in publish["preflight_skip_reason"]
    assert vcs.ledger_refs == [ORIGIN_MAIN]
    assert ledger.read_text(encoding="utf-8") == _FRR_BASE_LEDGER
    assert _frr_promoted_id(tmp_path) == _FRR_ID
    assert _journaled_findings_79(tmp_path) == []


def test_a_second_finalize_adds_nothing_even_when_the_primarys_copy_is_still_stale(tmp_path: Path, monkeypatch) -> None:
    """AC 2: the first run published the row onto origin/main; its primary copy is restored to the pre-publish
    text (and no resync has run), so a second finalize sees a primary ledger WITHOUT the row. Idempotency is
    judged on origin/main's ledger, so nothing is added and no second publish is made."""
    vcs = _FrrVcs()
    first_root = tmp_path / "first"
    _frr_setup(first_root)
    assert _frr_finalize(monkeypatch, first_root, vcs) == 0
    published = _frr_published_ledger(vcs)
    assert vcs.origin_ledger == published

    second_root = tmp_path / "second"
    stale = _frr_setup(second_root)
    assert stale.read_text(encoding="utf-8") == _FRR_BASE_LEDGER
    assert _frr_finalize(monkeypatch, second_root, vcs) == 0

    assert len(vcs.publishes) == 1
    assert vcs.origin_ledger.count(f"### {_FRR_ID}:") == 1
    assert _frr_promoted_id(second_root) is None
    assert _journaled_findings_79(second_root) == []
    assert stale.read_text(encoding="utf-8") == _FRR_BASE_LEDGER


@pytest.mark.parametrize(
    "spec_text",
    [
        _FRR_SPEC.replace("followup_review_recommended: true", "followup_review_recommended: false"),
        _FRR_SPEC.replace("followup_review_recommended: true", "followup_review_recommended: no"),
        _FRR_SPEC.replace("followup_review_recommended: true\n", ""),
        _FRR_SPEC.replace("status: 'done'", "status: 'in-review'"),
        _FRR_SPEC.replace("status: 'done'", "status: 'backlog'"),
        None,
    ],
    ids=["flag-false", "flag-no", "flag-absent", "in-review", "backlog", "spec-absent-at-origin-main"],
)
def test_finalize_adds_no_row_unless_the_spec_is_done_and_explicitly_flagged(
    tmp_path: Path, monkeypatch, spec_text: str | None
) -> None:
    """AC 3: a flag `false`/`no`/absent, a status other than `done`, or a spec origin/main does not hold yet adds
    no row, publishes nothing and reports a null id -- silently."""
    ledger = _frr_setup(tmp_path)
    vcs = _FrrVcs(spec_text=spec_text)

    assert _frr_finalize(monkeypatch, tmp_path, vcs) == 0

    assert vcs.publishes == []
    assert vcs.ledger_refs == []
    assert _frr_promoted_id(tmp_path) is None
    assert _journaled_findings_79(tmp_path) == []
    assert ledger.read_text(encoding="utf-8") == _FRR_BASE_LEDGER


def test_finalize_adds_the_row_when_the_ledger_holds_a_longer_sibling_id(tmp_path: Path, monkeypatch) -> None:
    """AC 4: `DW-FRR-51-20` is a different story's row, never a hit for `DW-FRR-51-2`."""
    sibling = _FRR_BASE_LEDGER + "\n### DW-FRR-51-20: Follow-up review still recommended for story 51.20\n"
    _frr_setup(tmp_path, ledger=sibling)
    vcs = _FrrVcs(origin_ledger=sibling)

    assert _frr_finalize(monkeypatch, tmp_path, vcs) == 0

    published = _frr_published_ledger(vcs)
    assert published.startswith(sibling)
    assert published.count("### DW-FRR-51-20:") == 1 and published.count(f"### {_FRR_ID}:") == 1
    assert _frr_promoted_id(tmp_path) == _FRR_ID


def test_finalize_publishes_the_intakes_rows_and_the_followup_row_together(tmp_path: Path, monkeypatch) -> None:
    """AC 5: an intake that also adds rows in the same finalize -> ONE publish holds the intake's row and the new
    row, so neither can drop the other; the primary's copy is restored to its pre-intake text; and the commit
    message and the preflight opt-out's reason name BOTH, the reason still naming the story."""
    ledger = _frr_setup(tmp_path)
    vcs = _FrrVcs()
    process = _AddingIntakeProcess(ledger)

    assert _frr_finalize(monkeypatch, tmp_path, vcs, process) == 0

    published = _frr_published_ledger(vcs)
    assert "### DW-INTAKE-1: filed by intake" in published
    assert published.count(f"### {_FRR_ID}:") == 1
    assert published.index("### DW-INTAKE-1:") < published.index(f"### {_FRR_ID}:")
    [publish] = vcs.publishes
    assert "intake" in publish["message"] and _FRR_ID in publish["message"]
    assert "intake" in publish["preflight_skip_reason"] and "follow-up review" in publish["preflight_skip_reason"]
    assert _FRR_KEY in publish["preflight_skip_reason"]
    assert ledger.read_text(encoding="utf-8") == _FRR_BASE_LEDGER
    assert _frr_promoted_id(tmp_path) == _FRR_ID
    assert _journaled_findings_79(tmp_path) == []


@flag_states("pyforge.marshal.followup_review_to_ledger")
def test_the_followup_kill_switch_drops_only_the_followup_row_and_keeps_the_intake(
    flag_provider: dict[str, bool], tmp_path: Path, monkeypatch
) -> None:
    """Story 110.26 (spec-feature-flag-governance CAP-7; CAP-275): ON publishes the intake's row and the follow-up
    row together (the test above); OFF still publishes the intake's row (Story 53.2's deferred-work intake is not
    this switch's capability) and carries no follow-up row."""
    on = flag_provider["pyforge.marshal.followup_review_to_ledger"]
    folder = tmp_path.parent / f"{tmp_path.name}-flag-tree-110-26"
    folder.mkdir(exist_ok=True)
    monkeypatch.setenv(
        "PYFORGE_FLAGS_PATH",
        str(flagd_tree(folder, {"pyforge.marshal.followup_review_to_ledger": "on" if on else "off"})),
    )
    ledger = _frr_setup(tmp_path)
    vcs = _FrrVcs()

    assert _frr_finalize(monkeypatch, tmp_path, vcs, _AddingIntakeProcess(ledger)) == 0

    published = _frr_published_ledger(vcs)
    assert "### DW-INTAKE-1: filed by intake" in published
    assert published.count(f"### {_FRR_ID}:") == (1 if on else 0)
    assert _frr_promoted_id(tmp_path) == (_FRR_ID if on else None)


def test_the_row_is_built_on_origin_mains_ledger_never_the_stale_primary_copy(tmp_path: Path, monkeypatch) -> None:
    """The base-text rule, intake-changed-nothing branch: finalize skipped its resync (a dirty primary) or a
    concurrent finalize published since, so the primary's copy lacks a row origin/main holds. The publish writes
    its text over origin/main's, so the row is appended to ORIGIN/MAIN's ledger -- the concurrent row survives."""
    remote = _FRR_BASE_LEDGER + _FRR_CONCURRENT_ROW
    stale = _frr_setup(tmp_path)
    vcs = _FrrVcs(origin_ledger=remote, dirty=True)

    assert _frr_finalize(monkeypatch, tmp_path, vcs) == 0

    published = _frr_published_ledger(vcs)
    assert published.startswith(remote)
    assert "### DW-CONCURRENT-1:" in published and published.count(f"### {_FRR_ID}:") == 1
    assert stale.read_text(encoding="utf-8") == _FRR_BASE_LEDGER
    assert _frr_promoted_id(tmp_path) == _FRR_ID
    assert _journaled_findings_79(tmp_path) == []


def test_the_intakes_text_is_the_base_when_it_changed_a_copy_that_was_the_tip(tmp_path: Path, monkeypatch) -> None:
    """The base-text rule, intake-changed-the-tip's-copy branch: the primary's copy equals origin/main's, so the
    intake's text is a faithful successor of the tip and the row goes onto IT (the intake's row is not lost)."""
    ledger = _frr_setup(tmp_path)
    vcs = _FrrVcs(origin_ledger=_FRR_BASE_LEDGER)

    assert _frr_finalize(monkeypatch, tmp_path, vcs, _AddingIntakeProcess(ledger)) == 0

    published = _frr_published_ledger(vcs)
    assert published.startswith(_FRR_BASE_LEDGER + "\n### DW-INTAKE-1: filed by intake\n")
    assert published.count(f"### {_FRR_ID}:") == 1


def test_no_row_is_carried_and_the_intakes_publish_stands_when_it_changed_a_copy_that_is_not_the_tip(
    tmp_path: Path, monkeypatch
) -> None:
    """The base-text rule, third branch: the intake changed a primary copy that differs from origin/main's. Two
    texts are never merged, so the row is skipped (a WARN says a re-run carries it) and the intake's own publish
    proceeds exactly as it always has -- the row is the one that waits."""
    ledger = _frr_setup(tmp_path)
    vcs = _FrrVcs(origin_ledger=_FRR_BASE_LEDGER + _FRR_CONCURRENT_ROW)

    assert _frr_finalize(monkeypatch, tmp_path, vcs, _AddingIntakeProcess(ledger)) == 0

    published = _frr_published_ledger(vcs)
    assert published == _FRR_BASE_LEDGER + "\n### DW-INTAKE-1: filed by intake\n"
    assert _FRR_ID not in published
    [message] = _frr_messages(tmp_path)
    assert _FRR_ID in message and "re-run of finalize carries it" in message and _FRR_LEDGER_REL in message
    assert _frr_promoted_id(tmp_path) is None
    assert ledger.read_text(encoding="utf-8") == _FRR_BASE_LEDGER


def test_a_refused_intake_still_publishes_the_followup_row_and_restores_what_it_half_wrote(
    tmp_path: Path, monkeypatch
) -> None:
    """An intake refusal is its own WARN; the row is still published, built on origin/main's ledger -- and a
    script that wrote the primary's copy before it failed has that copy put back, never carried or left dirty."""
    ledger = _frr_setup(tmp_path)
    vcs = _FrrVcs()

    assert _frr_finalize(monkeypatch, tmp_path, vcs, _AddingIntakeProcess(ledger, returncode=1)) == 0

    published = _frr_published_ledger(vcs)
    assert "DW-INTAKE-1" not in published
    assert published.startswith(_FRR_BASE_LEDGER) and published.count(f"### {_FRR_ID}:") == 1
    assert ledger.read_text(encoding="utf-8") == _FRR_BASE_LEDGER
    assert _frr_promoted_id(tmp_path) == _FRR_ID
    [message] = _frr_messages(tmp_path)
    assert "refused (exit 1)" in message


def test_a_refused_intake_with_nothing_to_carry_still_restores_the_half_written_copy(
    tmp_path: Path, monkeypatch
) -> None:
    """No follow-up row at all (the flag is false): a refusing script that wrote first no longer leaves the
    primary's ledger dirty -- the pre-script text is put back and nothing is published."""
    ledger = _frr_setup(tmp_path)
    vcs = _FrrVcs(spec_text=_FRR_SPEC.replace("recommended: true", "recommended: false"))

    assert _frr_finalize(monkeypatch, tmp_path, vcs, _AddingIntakeProcess(ledger, returncode=1)) == 0

    assert vcs.publishes == []
    assert ledger.read_text(encoding="utf-8") == _FRR_BASE_LEDGER
    [message] = _frr_messages(tmp_path)
    assert "refused (exit 1)" in message


def test_finalize_warns_when_the_followup_publish_fails_and_keeps_its_exit_code(tmp_path: Path, monkeypatch) -> None:
    """AC 6: `commit_paths_onto_remote_tip` raising `VcsCommandError` is an `MRS-DISP-047` WARN naming the
    failure and the row, the payload's id is null (nothing landed), the exit code is the one the landing would
    have had without the flag (0), and the primary's copy is untouched."""
    ledger = _frr_setup(tmp_path)
    vcs = _FrrVcs(publish_raises=True)

    assert _frr_finalize(monkeypatch, tmp_path, vcs) == 0

    [finding] = _journaled_findings_79(tmp_path)
    assert (finding["code"], finding["severity"]) == ("MRS-DISP-047", "warn")
    assert "not a fast-forward" in finding["message"] and _FRR_ID in finding["message"]
    assert _frr_promoted_id(tmp_path) is None
    assert ledger.read_text(encoding="utf-8") == _FRR_BASE_LEDGER
    assert vcs.origin_ledger == _FRR_BASE_LEDGER


def test_a_failed_publish_of_the_intakes_rows_and_the_row_names_both(tmp_path: Path, monkeypatch) -> None:
    """When both are published together, the publish-failure WARN names both -- not only the row."""
    ledger = _frr_setup(tmp_path)
    vcs = _FrrVcs(publish_raises=True)

    assert _frr_finalize(monkeypatch, tmp_path, vcs, _AddingIntakeProcess(ledger)) == 0

    [message] = _frr_messages(tmp_path)
    assert "deferred-work intake" in message and _FRR_ID in message and "not a fast-forward" in message
    assert _frr_promoted_id(tmp_path) is None
    assert ledger.read_text(encoding="utf-8") == _FRR_BASE_LEDGER


def test_a_failed_publish_after_a_refused_intake_reports_both_warns(tmp_path: Path, monkeypatch) -> None:
    """Only the follow-up row is published after a refused intake, so its publish failure is a second WARN
    beside the refusal's, never swallowed by it."""
    ledger = _frr_setup(tmp_path)
    vcs = _FrrVcs(publish_raises=True)

    assert _frr_finalize(monkeypatch, tmp_path, vcs, _AddingIntakeProcess(ledger, returncode=1)) == 0

    messages = _frr_messages(tmp_path)
    assert len(messages) == 2
    assert any("refused (exit 1)" in message for message in messages)
    assert any("not a fast-forward" in message and _FRR_ID in message for message in messages)
    assert _frr_promoted_id(tmp_path) is None
    assert ledger.read_text(encoding="utf-8") == _FRR_BASE_LEDGER


def test_finalize_warns_and_adds_nothing_when_the_spec_cannot_be_read_at_origin_main(
    tmp_path: Path, monkeypatch
) -> None:
    """The I/O matrix row: a `VcsCommandError` reading the spec at origin/main -> nothing added, an
    `MRS-DISP-047` WARN naming the spec path in the payload, the landing's exit code unchanged."""
    ledger = _frr_setup(tmp_path)
    vcs = _FrrVcs(spec_read_raises=True)

    assert _frr_finalize(monkeypatch, tmp_path, vcs) == 0

    [finding] = _journaled_findings_79(tmp_path)
    assert (finding["code"], finding["severity"]) == ("MRS-DISP-047", "warn")
    assert _FRR_SPEC_REL in finding["message"] and "follow-up review" in finding["message"]
    assert finding["path"] == _FRR_SPEC_REL
    assert vcs.publishes == []
    assert _frr_promoted_id(tmp_path) is None
    assert ledger.read_text(encoding="utf-8") == _FRR_BASE_LEDGER


def test_finalize_reads_the_spec_through_the_dispatch_worktree_when_the_primary_does_not_hold_it(
    tmp_path: Path, monkeypatch
) -> None:
    """The primary's tree does not hold a spec the merged PR added until a resync -- only the dispatch worktree
    does. The carry resolves the path through it (as the tracked-spec promotion does) and still reads the spec
    at origin/main; with no worktree and no local spec there is nothing to read and nothing is said."""
    primary = tmp_path / "primary"
    _frr_setup(primary, spec=False)
    worktree = tmp_path / "dispatch-worktree"
    plan = _write_tracked_spec_79(worktree, text=_FRR_SPEC, name=_FRR_NAME)
    spec_rel = plan.relative_to(worktree).as_posix()
    vcs = _FrrVcs()

    assert _frr_finalize(monkeypatch, primary, vcs, worktree=worktree) == 0

    published = _frr_published_ledger(vcs)
    assert published.count(f"### {_FRR_ID}:") == 1 and f"  location: {spec_rel}" in published
    assert (primary, ORIGIN_MAIN, spec_rel) in vcs.read_calls
    assert _frr_promoted_id(primary) == _FRR_ID

    bare = tmp_path / "bare"
    _frr_setup(bare, spec=False)
    bare_vcs = _FrrVcs()
    assert _frr_finalize(monkeypatch, bare, bare_vcs) == 0
    assert bare_vcs.publishes == []
    assert [path for _root, _ref, path in bare_vcs.read_calls if path == spec_rel] == []
    assert _journaled_findings_79(bare) == []
    assert _frr_promoted_id(bare) is None


def test_finalize_warns_and_adds_nothing_when_the_ledger_cannot_be_read_at_origin_main(
    tmp_path: Path, monkeypatch
) -> None:
    """The tip's ledger is unreadable: the row is skipped with a WARN naming the ledger path and the cause, and
    the intake's own publish still goes out exactly as it always has."""
    ledger = _frr_setup(tmp_path)
    vcs = _FrrVcs(origin_ledger_raises=True)

    assert _frr_finalize(monkeypatch, tmp_path, vcs, _AddingIntakeProcess(ledger)) == 0

    published = _frr_published_ledger(vcs)
    assert published == _FRR_BASE_LEDGER + "\n### DW-INTAKE-1: filed by intake\n"
    [message] = _frr_messages(tmp_path)
    assert _FRR_LEDGER_REL in message and "bad object" in message and _FRR_ID in message
    assert _frr_promoted_id(tmp_path) is None


def test_a_primary_with_no_ledger_copy_still_publishes_the_row_and_gains_no_file(tmp_path: Path, monkeypatch) -> None:
    """The primary's tree holds no ledger (nothing checked out there yet) but origin/main does: the row is built
    on origin/main's text and published, and the primary is left with no ledger file it never had."""
    ledger = _frr_setup(tmp_path, ledger=None)
    vcs = _FrrVcs()

    assert _frr_finalize(monkeypatch, tmp_path, vcs) == 0

    published = _frr_published_ledger(vcs)
    assert published.startswith(_FRR_BASE_LEDGER) and published.count(f"### {_FRR_ID}:") == 1
    assert not ledger.exists()
    assert _frr_promoted_id(tmp_path) == _FRR_ID
    assert _journaled_findings_79(tmp_path) == []


def test_finalize_never_creates_a_ledger_for_a_followup_row(tmp_path: Path, monkeypatch) -> None:
    """No ledger at origin/main: a WARN naming it, no publish, and nothing created in the primary's tree."""
    ledger = _frr_setup(tmp_path, ledger=None)
    vcs = _FrrVcs(origin_ledger=None)

    assert _frr_finalize(monkeypatch, tmp_path, vcs) == 0

    [finding] = _journaled_findings_79(tmp_path)
    assert (finding["code"], finding["severity"]) == ("MRS-DISP-047", "warn")
    assert _FRR_LEDGER_REL in finding["message"] and "does not exist" in finding["message"]
    assert vcs.publishes == []
    assert not ledger.exists()
    assert _frr_promoted_id(tmp_path) is None


def test_a_contended_ledger_lock_names_the_row_that_was_not_carried(tmp_path: Path, monkeypatch) -> None:
    """The intake step cannot take its lock, so nothing is published -- and the WARN says which follow-up row
    that cost, beside the intake skip it already reports."""
    ledger = _frr_setup(tmp_path)
    vcs = _FrrVcs()

    assert _frr_finalize(monkeypatch, tmp_path, vcs, fs=_LedgerLockedFs()) == 0

    [message] = _frr_messages(tmp_path)
    assert "lock" in message and "intake skipped" in message
    assert _FRR_ID in message and "was not carried" in message
    assert vcs.publishes == []
    assert _frr_promoted_id(tmp_path) is None
    assert ledger.read_text(encoding="utf-8") == _FRR_BASE_LEDGER


def test_the_live_ledger_shape_a_prose_mention_of_the_id_is_not_the_row(tmp_path: Path, monkeypatch) -> None:
    """Review pass 2, on the shape the live marshal ledger has today: the hand-filed `DW-FU-51-2-1` row's
    `verified:` line names `DW-FRR-51-2` in prose. That is not the row, so 51.2 -- the story this feature exists
    for -- is carried; a real `### DW-FRR-51-2:` heading (the second finalize) still is not added again."""
    live = (
        _FRR_BASE_LEDGER
        + "  verified: 2026-09-28 -- carried by `DW-FRR-51-2` once Story 66.1 lands (placeholder: DW-FRR-<story>).\n"
    )
    _frr_setup(tmp_path, ledger=live)
    vcs = _FrrVcs(origin_ledger=live)

    assert _frr_finalize(monkeypatch, tmp_path, vcs) == 0

    published = _frr_published_ledger(vcs)
    assert published.startswith(live)
    assert published.count(f"### {_FRR_ID}:") == 1
    assert _frr_promoted_id(tmp_path) == _FRR_ID

    again = tmp_path / "again"
    _frr_setup(again, ledger=live)
    assert _frr_finalize(monkeypatch, again, vcs) == 0
    assert len(vcs.publishes) == 1
    assert _frr_promoted_id(again) is None


@pytest.mark.parametrize(
    "status_line",
    ["status: done  # landed via dispatch", "status: Done", 'status: "done"', "status: done"],
)
def test_finalize_carries_a_done_spec_whose_status_line_the_strict_reader_cannot_parse(
    tmp_path: Path, monkeypatch, status_line: str
) -> None:
    """Review pass 2: the status is read through the harness guard's own reader, so the `done  # note` and
    capitalised shapes are carried, not dropped silently."""
    _frr_setup(tmp_path)
    vcs = _FrrVcs(spec_text=_FRR_SPEC.replace("status: 'done'", status_line))

    assert _frr_finalize(monkeypatch, tmp_path, vcs) == 0

    assert _frr_published_ledger(vcs).count(f"### {_FRR_ID}:") == 1
    assert _frr_promoted_id(tmp_path) == _FRR_ID


def test_the_carrys_own_fetch_runs_before_it_reads_the_ledger_at_origin_main(tmp_path: Path, monkeypatch) -> None:
    """Review pass 2: the tip shows a stale ledger until the carry's own `fetch` has run. The row must be built
    on the fetched text, so the row a concurrent finalize published since survives; deleting the fetch, or moving
    it after the read, builds the row on the stale tip and drops that row."""
    fresh = _FRR_BASE_LEDGER + _FRR_CONCURRENT_ROW
    _frr_setup(tmp_path)
    vcs = _FrrVcs(origin_ledger=fresh, stale_until_carry_fetch=_FRR_BASE_LEDGER)

    assert _frr_finalize(monkeypatch, tmp_path, vcs) == 0

    assert vcs.carry_fetched
    published = _frr_published_ledger(vcs)
    assert published.startswith(fresh)
    assert "### DW-CONCURRENT-1:" in published and published.count(f"### {_FRR_ID}:") == 1


def test_a_failing_carry_fetch_skips_the_row_with_a_warn_and_the_intakes_publish_stands(
    tmp_path: Path, monkeypatch
) -> None:
    """Review pass 2: the carry's own fetch raising is the "cannot read the ledger" skip -- a WARN naming the
    ledger and the cause, no row, and the intake's own publish goes out as it always has. A carry that swallowed
    the error would publish a row built on an unfetched tip."""
    ledger = _frr_setup(tmp_path)
    vcs = _FrrVcs(carry_fetch_raises=True)

    assert _frr_finalize(monkeypatch, tmp_path, vcs, _AddingIntakeProcess(ledger)) == 0

    published = _frr_published_ledger(vcs)
    assert published == _FRR_BASE_LEDGER + "\n### DW-INTAKE-1: filed by intake\n"
    [message] = _frr_messages(tmp_path)
    assert _FRR_LEDGER_REL in message and "could not read from remote" in message and _FRR_ID in message
    assert _frr_promoted_id(tmp_path) is None
    assert ledger.read_text(encoding="utf-8") == _FRR_BASE_LEDGER


def test_the_followup_row_depends_on_finalizes_own_carry_call(tmp_path: Path, monkeypatch) -> None:
    """AC 7 (mutation): with the carry call answering nothing -- what removing it from `finalize_dispatch_land`
    leaves -- the 51.2 fixture adds no row, so `test_finalize_publishes_one_followup_review_row_for_a_flagged_landing`
    cannot pass without it. The stub records that finalize called it, once, for this story and worktree, so the
    test cannot pass by never reaching the seam."""
    _frr_setup(tmp_path)
    worktree = tmp_path / "dispatch-worktree"
    worktree.mkdir()
    vcs = _FrrVcs()
    calls: list[tuple[str, str, Path | None]] = []

    def _no_carry(_vcs, _root, project_slug, key, carry_worktree, _clock, _findings):
        calls.append((project_slug, str(key), carry_worktree))

    monkeypatch.setattr(f"{_FINALIZE_MOD_79}._followup_review_carry", _no_carry)

    assert _frr_finalize(monkeypatch, tmp_path, vcs, worktree=worktree) == 0

    assert calls == [(_SLUG_79, _FRR_KEY, worktree)]
    assert vcs.publishes == []
    assert _frr_promoted_id(tmp_path) is None


def test_finalize_dates_the_row_through_its_own_default_clock(tmp_path: Path, monkeypatch) -> None:
    """`main()` passes no clock, so every production flagged landing runs on `finalize_dispatch_land`'s own
    default. With none injected the row is dated by the module's `SystemClock` (swapped here for the fixed one,
    so the date is deterministic); a default that is not wired fails the carry instead of dating the row."""
    _frr_setup(tmp_path)
    vcs = _FrrVcs()
    monkeypatch.setattr(f"{_FINALIZE_MOD_79}.SystemClock", _FixedClock)

    assert _frr_finalize(monkeypatch, tmp_path, vcs, with_clock=False) == 0

    assert "  promoted: 2026-10-01 \u2014 dispatch-land finalize" in _frr_published_ledger(vcs)
    assert _frr_promoted_id(tmp_path) == _FRR_ID


def test_against_real_git_the_row_is_published_onto_origin_mains_ledger_while_the_primary_copy_is_stale(
    tmp_path: Path, monkeypatch
) -> None:
    """The base-text rule against REAL git, finalize end to end: a bare `origin`, the primary clone (a dirty tree,
    so no resync) and a second clone that "lands" story 79.1 -- its flagged `done` spec, its `done` ledger twin
    and a ledger row a concurrent finalize published -- while the primary has not fetched. The row is published
    through the real `commit_paths_onto_remote_tip` onto origin/main's ledger text (the concurrent row survives),
    the primary's tracked copy is left stale exactly as it was, and a second finalize adds nothing."""
    ledger_rel = _FRR_LEDGER_REL
    twin_rel = f"_bmad-output/projects/{_SLUG_79}/planning-artifacts/sprint-status-ledger.yaml"
    stale = "# Deferred Work Ledger\n\n### DW-FU-1-1: old\n\n- source_spec: `x`\n  status: open\n"
    flagged = _TRACKED_SPEC_79.replace("'backlog'", "'done'").replace(
        "---\n\n", "followup_review_recommended: true\n---\n\n", 1
    )
    origin = tmp_path / "origin.git"
    origin.mkdir()
    _git_79(origin, "init", "--bare", "-b", "main")
    primary = tmp_path / "primary"
    primary.mkdir()
    _git_79(primary, "init", "-b", "main")
    _configure_git_79(primary)
    (primary / ledger_rel).parent.mkdir(parents=True)
    (primary / ledger_rel).write_text(stale, encoding="utf-8")
    _git_79(primary, "add", ledger_rel)
    _git_79(primary, "commit", "-m", "base")
    _git_79(primary, "remote", "add", "origin", str(origin))
    _git_79(primary, "push", "-u", "origin", "main")

    landing = tmp_path / "landing"
    _git_79(tmp_path, "clone", str(origin), str(landing))
    _configure_git_79(landing)
    remote_ledger = stale + _FRR_CONCURRENT_ROW
    spec_rel = _write_tracked_spec_79(landing, text=flagged).relative_to(landing).as_posix()
    _git_79(landing, "add", spec_rel)
    for rel, text in ((twin_rel, _DONE_LEDGER_79), (ledger_rel, remote_ledger)):
        (landing / rel).parent.mkdir(parents=True, exist_ok=True)
        (landing / rel).write_text(text, encoding="utf-8")
        _git_79(landing, "add", rel)
    _git_79(landing, "commit", "-m", _DISPATCH_MERGE_79)
    landing_sha = _git_79(landing, "rev-parse", "HEAD").strip()
    _git_79(landing, "push", "origin", "main")

    # The dispatch worktree holds the spec; the primary's tree does not, and its tree is dirty (a Tier-3 feed).
    worktree = tmp_path / "dispatch-worktree"
    _write_tracked_spec_79(worktree, text=flagged)
    _write_feed_79(primary)
    monkeypatch.setattr(f"{_FINALIZE_MOD_79}.repo_root", lambda: primary)
    monkeypatch.setattr(f"{_FINALIZE_MOD_79}._resync_home_branch", lambda *a, **k: True)
    head_before = _git_79(primary, "rev-parse", "HEAD").strip()

    assert (
        finalize_dispatch_land(
            _SLUG_79, "79.1", worktree=worktree, process=_FakeIntakeProcess(returncode=0), clock=_FixedClock()
        )
        == 0
    )

    published = _git_79(origin, "show", f"main:{ledger_rel}")
    assert published.startswith(remote_ledger.rstrip("\n"))
    assert "### DW-CONCURRENT-1:" in published
    assert published.count("### DW-FRR-79-1:") == 1
    assert "  origin: dispatch-followup-review" in published and f"  location: {spec_rel}" in published
    assert _git_79(origin, "rev-parse", "main~1").strip() == landing_sha
    assert _git_79(origin, "diff", "--name-only", "main~1", "main").split() == [ledger_rel]
    assert _observation_79(primary)["followup_review_promoted_id"] == "DW-FRR-79-1"
    # CAP-233: the operator checkout's tracked ledger is the stale copy it was, with no leaked publish worktree.
    assert (primary / ledger_rel).read_text(encoding="utf-8") == stale
    assert _git_79(primary, "status", "--porcelain", "--", ledger_rel) == ""
    assert _git_79(primary, "rev-parse", "HEAD").strip() == head_before
    assert _git_79(primary, "worktree", "list", "--porcelain").count("worktree ") == 1

    tip = _git_79(origin, "rev-parse", "main").strip()
    assert (
        finalize_dispatch_land(
            _SLUG_79, "79.1", worktree=worktree, process=_FakeIntakeProcess(returncode=0), clock=_FixedClock()
        )
        == 0
    )
    assert _git_79(origin, "rev-parse", "main").strip() == tip
    assert _git_79(origin, "show", f"main:{ledger_rel}").count("### DW-FRR-79-1:") == 1


# -- Story 73.1 (MARSHL-CAP-281): the landed follow-up review run closes the row it served -----
#
# Same fixtures as the carry above. After a follow-up review lands, its spec reads `done` with the flag
# `false` (`bmad-build-auto` step 04), so the carry has nothing to add; the open `DW-FRR-51-2` row the review
# served is rendered closed in the intake step's own locked publish.

_FRR_REVIEWED_SPEC = _FRR_SPEC.replace("followup_review_recommended: true", "followup_review_recommended: false")
_FRR_LANDING = "Merge pyforge-marshal/51-2 into main"
_FRR_CLOSED_LINES = f"  resolved: 2026-10-01 (dispatch-land finalize: {_FRR_LANDING})\n  status: closed\n"


def _frr_open_row_ledger(base: str = _FRR_BASE_LEDGER) -> str:
    """``base`` plus the open ``DW-FRR-51-2`` row exactly as the carry renders it (Story 66.1)."""
    from pyforge.marshal.core import deferred_work

    candidate = deferred_work.followup_review_candidate(_FRR_SPEC, normalize(_FRR_KEY), _FRR_SPEC_REL)
    assert candidate is not None
    return deferred_work.append_ledger_entry(
        base, deferred_work.render_followup_review_entry(candidate, promoted_date="2026-09-28")
    )


def _frr_expected_closed(ledger: str) -> str:
    """``ledger`` with ONLY the ``DW-FRR-51-2`` row's own ``status: open`` line closed (other rows' stay)."""
    head, heading, row = ledger.partition(f"### {_FRR_ID}:")
    assert heading, "the ledger holds no DW-FRR-51-2 row"
    return head + heading + row.replace("  status: open\n", _FRR_CLOSED_LINES, 1)


def _frr_closed_id(root: Path) -> str | None:
    return _observation_79(root)["followup_review_closed_id"]


def _frr_close(monkeypatch, root: Path, vcs, process=None, **kwargs) -> int:
    return _frr_finalize(monkeypatch, root, vcs, process, followup_review_id=_FRR_ID, landing=_FRR_LANDING, **kwargs)


def test_a_landed_follow_up_review_closes_its_row_and_adds_no_new_one(tmp_path: Path, monkeypatch) -> None:
    """AC 8: `DW-FRR-51-2` is published `status: closed` with `resolved:` naming the landing, no new `DW-FRR` row
    is added, the rest of the ledger is byte-identical, and the primary's working copy is back as it was."""
    open_ledger = _frr_open_row_ledger()
    ledger = _frr_setup(tmp_path, open_ledger)
    vcs = _FrrVcs(spec_text=_FRR_REVIEWED_SPEC, origin_ledger=open_ledger)

    assert _frr_close(monkeypatch, tmp_path, vcs) == 0

    published = _frr_published_ledger(vcs)
    assert published == _frr_expected_closed(open_ledger)
    assert published.count("### DW-FRR-") == 1
    assert published.startswith(_FRR_BASE_LEDGER)
    [publish] = vcs.publishes
    assert (publish["remote"], publish["ref"]) == ("origin", "main")
    assert publish["message"] == "marshal: close follow-up review row DW-FRR-51-2 for 'marshal'"
    assert _FRR_KEY in publish["preflight_skip_reason"]
    assert ledger.read_text(encoding="utf-8") == open_ledger
    assert _frr_closed_id(tmp_path) == _FRR_ID
    assert _frr_promoted_id(tmp_path) is None
    assert _journaled_findings_79(tmp_path) == []


def test_a_second_finalize_closes_nothing_twice(tmp_path: Path, monkeypatch) -> None:
    open_ledger = _frr_open_row_ledger()
    vcs = _FrrVcs(spec_text=_FRR_REVIEWED_SPEC, origin_ledger=open_ledger)
    first = tmp_path / "first"
    _frr_setup(first, open_ledger)
    assert _frr_close(monkeypatch, first, vcs) == 0
    closed = vcs.origin_ledger
    assert "status: closed" in closed

    second = tmp_path / "second"
    _frr_setup(second, open_ledger)
    assert _frr_close(monkeypatch, second, vcs) == 0

    assert len(vcs.publishes) == 1
    assert vcs.origin_ledger == closed
    assert _frr_closed_id(second) is None
    assert _journaled_findings_79(second) == []


def test_a_follow_up_landing_with_no_row_to_close_publishes_nothing(tmp_path: Path, monkeypatch) -> None:
    """The row is absent at origin/main (a closed or never-carried row reads the same): nothing to close."""
    ledger = _frr_setup(tmp_path)
    vcs = _FrrVcs(spec_text=_FRR_REVIEWED_SPEC)

    assert _frr_close(monkeypatch, tmp_path, vcs) == 0

    assert vcs.publishes == []
    assert _frr_closed_id(tmp_path) is None
    assert _journaled_findings_79(tmp_path) == []
    assert ledger.read_text(encoding="utf-8") == _FRR_BASE_LEDGER


def test_a_normal_landing_closes_no_row_even_when_one_is_open(tmp_path: Path, monkeypatch) -> None:
    """No `--followup-review-id`: an open row for the story stays open, and the payload says null."""
    open_ledger = _frr_open_row_ledger()
    _frr_setup(tmp_path, open_ledger)
    vcs = _FrrVcs(spec_text=_FRR_REVIEWED_SPEC, origin_ledger=open_ledger)

    assert _frr_finalize(monkeypatch, tmp_path, vcs) == 0

    assert vcs.publishes == []
    assert vcs.origin_ledger == open_ledger
    assert _frr_closed_id(tmp_path) is None


def test_the_closure_rides_the_same_publish_as_the_intakes_rows(tmp_path: Path, monkeypatch) -> None:
    open_ledger = _frr_open_row_ledger()
    ledger = _frr_setup(tmp_path, open_ledger)
    vcs = _FrrVcs(spec_text=_FRR_REVIEWED_SPEC, origin_ledger=open_ledger)

    assert _frr_close(monkeypatch, tmp_path, vcs, _AddingIntakeProcess(ledger)) == 0

    published = _frr_published_ledger(vcs)
    assert published == _frr_expected_closed(open_ledger + "\n### DW-INTAKE-1: filed by intake\n")
    [publish] = vcs.publishes
    assert publish["message"] == (
        "marshal: promote deferred-work intake and close follow-up review row DW-FRR-51-2 for 'marshal'"
    )
    assert ledger.read_text(encoding="utf-8") == open_ledger
    assert _frr_closed_id(tmp_path) == _FRR_ID


def test_the_closure_is_built_on_origin_mains_ledger_not_a_stale_primary_copy(tmp_path: Path, monkeypatch) -> None:
    """The primary's copy lacks a row a concurrent finalize published; the closure is built on the tip's text,
    so that row survives and the primary's stale copy is left exactly as it was."""
    stale = _frr_open_row_ledger()
    tip = stale + _FRR_CONCURRENT_ROW
    ledger = _frr_setup(tmp_path, stale)
    vcs = _FrrVcs(spec_text=_FRR_REVIEWED_SPEC, origin_ledger=tip)

    assert _frr_close(monkeypatch, tmp_path, vcs) == 0

    published = _frr_published_ledger(vcs)
    assert published == _frr_expected_closed(tip)
    assert "### DW-CONCURRENT-1:" in published
    assert ledger.read_text(encoding="utf-8") == stale


def test_a_failed_closure_publish_is_a_warn_naming_the_row_and_keeps_the_exit_code(tmp_path: Path, monkeypatch) -> None:
    """AC 9: `commit_paths_onto_remote_tip` raising `VcsCommandError` while closing is an `MRS-DISP-047` WARN
    naming the closure and the row; nothing landed, the payload id is null, finalize's exit code is unchanged."""
    open_ledger = _frr_open_row_ledger()
    ledger = _frr_setup(tmp_path, open_ledger)
    vcs = _FrrVcs(spec_text=_FRR_REVIEWED_SPEC, origin_ledger=open_ledger, publish_raises=True)

    assert _frr_close(monkeypatch, tmp_path, vcs) == 0

    [finding] = _journaled_findings_79(tmp_path)
    assert (finding["code"], finding["severity"]) == ("MRS-DISP-047", "warn")
    assert "closure of follow-up review row" in finding["message"] and _FRR_ID in finding["message"]
    assert "not a fast-forward" in finding["message"]
    assert _frr_closed_id(tmp_path) is None
    assert vcs.origin_ledger == open_ledger
    assert ledger.read_text(encoding="utf-8") == open_ledger


def test_a_failed_closure_publish_after_a_refused_intake_reports_both_warns(tmp_path: Path, monkeypatch) -> None:
    open_ledger = _frr_open_row_ledger()
    ledger = _frr_setup(tmp_path, open_ledger)
    vcs = _FrrVcs(spec_text=_FRR_REVIEWED_SPEC, origin_ledger=open_ledger, publish_raises=True)

    assert _frr_close(monkeypatch, tmp_path, vcs, _AddingIntakeProcess(ledger, returncode=1)) == 0

    messages = _frr_messages(tmp_path)
    assert len(messages) == 2
    assert any("refused (exit 1)" in message for message in messages)
    assert any("not a fast-forward" in message and _FRR_ID in message for message in messages)
    assert _frr_closed_id(tmp_path) is None


def test_a_refused_intake_still_publishes_the_closure(tmp_path: Path, monkeypatch) -> None:
    open_ledger = _frr_open_row_ledger()
    ledger = _frr_setup(tmp_path, open_ledger)
    vcs = _FrrVcs(spec_text=_FRR_REVIEWED_SPEC, origin_ledger=open_ledger)

    assert _frr_close(monkeypatch, tmp_path, vcs, _AddingIntakeProcess(ledger, returncode=1)) == 0

    published = _frr_published_ledger(vcs)
    assert "DW-INTAKE-1" not in published and "status: closed" in published
    assert ledger.read_text(encoding="utf-8") == open_ledger
    assert _frr_closed_id(tmp_path) == _FRR_ID
    [message] = _frr_messages(tmp_path)
    assert "refused (exit 1)" in message


def test_an_unreadable_tip_skips_the_closure_with_a_warn_and_the_intakes_publish_stands(
    tmp_path: Path, monkeypatch
) -> None:
    open_ledger = _frr_open_row_ledger()
    ledger = _frr_setup(tmp_path, open_ledger)
    vcs = _FrrVcs(spec_text=_FRR_REVIEWED_SPEC, origin_ledger=open_ledger, origin_ledger_raises=True)

    assert _frr_close(monkeypatch, tmp_path, vcs, _AddingIntakeProcess(ledger)) == 0

    assert _frr_published_ledger(vcs) == open_ledger + "\n### DW-INTAKE-1: filed by intake\n"
    [message] = _frr_messages(tmp_path)
    assert _FRR_ID in message and "was not closed" in message and "bad object" in message
    assert _frr_closed_id(tmp_path) is None


def test_a_ledger_absent_at_the_tip_is_never_created_for_a_closure(tmp_path: Path, monkeypatch) -> None:
    ledger = _frr_setup(tmp_path, ledger=None)
    vcs = _FrrVcs(spec_text=_FRR_REVIEWED_SPEC, origin_ledger=None)

    assert _frr_close(monkeypatch, tmp_path, vcs) == 0

    [finding] = _journaled_findings_79(tmp_path)
    assert (finding["code"], finding["severity"]) == ("MRS-DISP-047", "warn")
    assert "does not exist" in finding["message"] and "was not closed" in finding["message"]
    assert vcs.publishes == []
    assert not ledger.exists()


def test_a_primary_copy_the_intake_changed_that_is_not_the_tips_skips_the_closure(tmp_path: Path, monkeypatch) -> None:
    """The carry's rule: two texts are never merged. The intake changed a copy that differs from the tip's, so
    the closure is skipped (a re-run closes it) and the intake's own publish goes out as it always has."""
    stale = _frr_open_row_ledger()
    ledger = _frr_setup(tmp_path, stale)
    vcs = _FrrVcs(spec_text=_FRR_REVIEWED_SPEC, origin_ledger=stale + _FRR_CONCURRENT_ROW)

    assert _frr_close(monkeypatch, tmp_path, vcs, _AddingIntakeProcess(ledger)) == 0

    assert _frr_published_ledger(vcs) == stale + "\n### DW-INTAKE-1: filed by intake\n"
    [message] = _frr_messages(tmp_path)
    assert _FRR_ID in message and "was not closed" in message and "a re-run of finalize closes it" in message
    assert _frr_closed_id(tmp_path) is None


def test_a_contended_ledger_lock_names_the_row_that_was_not_closed(tmp_path: Path, monkeypatch) -> None:
    open_ledger = _frr_open_row_ledger()
    _frr_setup(tmp_path, open_ledger)
    vcs = _FrrVcs(spec_text=_FRR_REVIEWED_SPEC, origin_ledger=open_ledger)

    assert _frr_close(monkeypatch, tmp_path, vcs, fs=_LedgerLockedFs()) == 0

    [message] = _frr_messages(tmp_path)
    assert "lock" in message and _FRR_ID in message and "was not closed" in message
    assert vcs.publishes == []
    assert _frr_closed_id(tmp_path) is None


def test_a_landed_review_that_left_its_flag_true_carries_nothing_but_closes_its_row(
    tmp_path: Path, monkeypatch
) -> None:
    """A review that (against step 04) left `followup_review_recommended: true`: the carry sees the row's
    heading, so it adds nothing; the closure closes it, so the row is not re-queued."""
    open_ledger = _frr_open_row_ledger()
    _frr_setup(tmp_path, open_ledger)
    vcs = _FrrVcs(origin_ledger=open_ledger)  # the spec at origin/main still reads done + flagged

    assert _frr_close(monkeypatch, tmp_path, vcs) == 0

    published = _frr_published_ledger(vcs)
    assert published == _frr_expected_closed(open_ledger)
    assert published.count("### DW-FRR-") == 1
    assert _frr_closed_id(tmp_path) == _FRR_ID
    assert _frr_promoted_id(tmp_path) is None


def test_a_carry_and_a_closure_in_one_finalize_share_one_publish(tmp_path: Path, monkeypatch) -> None:
    """The row is absent and the spec is still flagged: the carry adds it and, on the same tip-built text, the
    closure closes it -- one publish, no second fetch for the closure."""
    _frr_setup(tmp_path)
    vcs = _FrrVcs()

    assert _frr_close(monkeypatch, tmp_path, vcs) == 0

    published = _frr_published_ledger(vcs)
    assert published.startswith(_FRR_BASE_LEDGER) and published.count("### DW-FRR-") == 1
    assert published.endswith(_FRR_CLOSED_LINES)
    assert len(vcs.publishes) == 1
    assert _frr_promoted_id(tmp_path) == _FRR_ID and _frr_closed_id(tmp_path) == _FRR_ID
    [publish] = vcs.publishes
    assert "carry follow-up review row DW-FRR-51-2" in publish["message"]
    assert "close follow-up review row DW-FRR-51-2" in publish["message"]
    assert "follow-up review carry and follow-up review closure" in publish["preflight_skip_reason"]


def test_a_follow_up_landing_without_a_merge_subject_still_closes_its_row(tmp_path: Path, monkeypatch) -> None:
    open_ledger = _frr_open_row_ledger()
    _frr_setup(tmp_path, open_ledger)
    vcs = _FrrVcs(spec_text=_FRR_REVIEWED_SPEC, origin_ledger=open_ledger)

    assert _frr_finalize(monkeypatch, tmp_path, vcs, followup_review_id=_FRR_ID) == 0

    assert "(dispatch-land finalize: the follow-up review landed)" in _frr_published_ledger(vcs)
    assert _frr_closed_id(tmp_path) == _FRR_ID


def test_main_forwards_the_follow_up_flags_and_only_them(monkeypatch, tmp_path: Path) -> None:
    from pyforge.marshal.dispatch_land_finalize import __main__ as mod

    seen: list[tuple] = []

    def _record(slug, key, worktree, **kwargs):
        seen.append((slug, key, worktree, kwargs))
        return 0

    monkeypatch.setattr(mod, "finalize_dispatch_land", _record)

    assert (
        mod.main(
            [
                "pyforge-marshal",
                "51.2",
                str(tmp_path),
                "--followup-review-id",
                "DW-FRR-51-2",
                "--landing-subject",
                "Merge pyforge-marshal/51-2 into main",
            ]
        )
        == 0
    )
    assert mod.main(["pyforge-marshal", "51.2", str(tmp_path), "--followup-review-id", "DW-FRR-51-2"]) == 0
    assert seen == [
        (
            "pyforge-marshal",
            "51.2",
            tmp_path,
            {
                "followup_review_id": "DW-FRR-51-2",
                "landing": "Merge pyforge-marshal/51-2 into main",
                "ci_pauses_at_merge": None,
            },
        ),
        (
            "pyforge-marshal",
            "51.2",
            tmp_path,
            {"followup_review_id": "DW-FRR-51-2", "landing": None, "ci_pauses_at_merge": None},
        ),
    ]


def test_against_real_git_the_closure_is_published_onto_origin_mains_ledger(tmp_path: Path, monkeypatch) -> None:
    """The closure against REAL git, finalize end to end: a bare `origin`, a primary clone with a stale ledger and
    a second clone that lands the follow-up review of story 79.1 (its reviewed `done` spec, `done` twin and a
    ledger holding the open `DW-FRR-79-1` row beside a row a concurrent finalize published). The closure is
    published through the real `commit_paths_onto_remote_tip` onto origin/main's text; a second finalize is a no-op."""
    ledger_rel = _FRR_LEDGER_REL
    twin_rel = f"_bmad-output/projects/{_SLUG_79}/planning-artifacts/sprint-status-ledger.yaml"
    stale = "# Deferred Work Ledger\n\n### DW-FU-1-1: old\n\n- source_spec: `x`\n  status: open\n"
    reviewed = _TRACKED_SPEC_79.replace("'backlog'", "'done'").replace(
        "---\n\n", "followup_review_recommended: false\n---\n\n", 1
    )
    from pyforge.marshal.core import deferred_work

    candidate = deferred_work.followup_review_candidate(
        reviewed.replace("recommended: false", "recommended: true"), normalize("79.1"), "plan"
    )
    assert candidate is not None
    open_row = deferred_work.render_followup_review_entry(candidate, promoted_date="2026-09-28")
    remote_ledger = deferred_work.append_ledger_entry(stale + _FRR_CONCURRENT_ROW, open_row)

    origin = tmp_path / "origin.git"
    origin.mkdir()
    _git_79(origin, "init", "--bare", "-b", "main")
    primary = tmp_path / "primary"
    primary.mkdir()
    _git_79(primary, "init", "-b", "main")
    _configure_git_79(primary)
    (primary / ledger_rel).parent.mkdir(parents=True)
    (primary / ledger_rel).write_text(stale, encoding="utf-8")
    _git_79(primary, "add", ledger_rel)
    _git_79(primary, "commit", "-m", "base")
    _git_79(primary, "remote", "add", "origin", str(origin))
    _git_79(primary, "push", "-u", "origin", "main")

    landing = tmp_path / "landing"
    _git_79(tmp_path, "clone", str(origin), str(landing))
    _configure_git_79(landing)
    spec_rel = _write_tracked_spec_79(landing, text=reviewed).relative_to(landing).as_posix()
    _git_79(landing, "add", spec_rel)
    for rel, text in ((twin_rel, _DONE_LEDGER_79), (ledger_rel, remote_ledger)):
        (landing / rel).parent.mkdir(parents=True, exist_ok=True)
        (landing / rel).write_text(text, encoding="utf-8")
        _git_79(landing, "add", rel)
    _git_79(landing, "commit", "-m", _DISPATCH_MERGE_79)
    landing_sha = _git_79(landing, "rev-parse", "HEAD").strip()
    _git_79(landing, "push", "origin", "main")

    worktree = tmp_path / "dispatch-worktree"
    _write_tracked_spec_79(worktree, text=reviewed)
    _write_feed_79(primary)
    monkeypatch.setattr(f"{_FINALIZE_MOD_79}.repo_root", lambda: primary)
    monkeypatch.setattr(f"{_FINALIZE_MOD_79}._resync_home_branch", lambda *a, **k: True)
    head_before = _git_79(primary, "rev-parse", "HEAD").strip()

    def _finalize() -> int:
        return finalize_dispatch_land(
            _SLUG_79,
            "79.1",
            worktree=worktree,
            process=_FakeIntakeProcess(returncode=0),
            clock=_FixedClock(),
            followup_review_id="DW-FRR-79-1",
            landing=_DISPATCH_MERGE_79,
        )

    assert _finalize() == 0

    published = _git_79(origin, "show", f"main:{ledger_rel}")
    assert published.count("### DW-FRR-79-1:") == 1
    # Only the follow-up row's own (last) `status: open` line moved; the concurrent row published since survives.
    head, _, tail = remote_ledger.rpartition("  status: open\n")
    closed_lines = f"  resolved: 2026-10-01 (dispatch-land finalize: {_DISPATCH_MERGE_79})\n  status: closed\n"
    assert published == head + closed_lines + tail
    assert "### DW-CONCURRENT-1:" in published
    assert _git_79(origin, "rev-parse", "main~1").strip() == landing_sha
    assert _git_79(origin, "diff", "--name-only", "main~1", "main").split() == [ledger_rel]
    # The story's key reads `done` in the tracked ledger throughout: the closure never touches it.
    assert _git_79(origin, "show", f"main:{twin_rel}") == _DONE_LEDGER_79
    assert _observation_79(primary)["followup_review_closed_id"] == "DW-FRR-79-1"
    assert (primary / ledger_rel).read_text(encoding="utf-8") == stale
    assert _git_79(primary, "status", "--porcelain", "--", ledger_rel) == ""
    assert _git_79(primary, "rev-parse", "HEAD").strip() == head_before

    tip = _git_79(origin, "rev-parse", "main").strip()
    assert _finalize() == 0
    assert _git_79(origin, "rev-parse", "main").strip() == tip


# -- Story 83.20: the atlas 27.1 finalize of 2026-10-03, replayed against real git ----------------------
#
# That finalize made local-main commit cb80aeac52 "marshal: promote 3 story spec(s) to tracked artifacts":
# three pre-rekey Tier-3 leftovers whose stories had landed under their OLD numbers (bmad-loop merges, August)
# and been promoted, then renamed by the 2026-09-17 rekey to new keys -- so the old numbers still read as
# merged and had no tracked spec under them. The fixture rebuilds that history in a real repository.
