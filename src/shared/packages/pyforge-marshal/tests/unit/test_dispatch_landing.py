"""Unit tests for dispatch landing (Story 22.4, CAP-4)."""

from __future__ import annotations

import json
import sys
import time
from collections.abc import Callable
from pathlib import Path

import pytest
from pyforge.core.planning_store import initiative_dir
from pyforge.core.process import ProcessError, ProcessResult
from ticket_dispatch_fixture import copy_store_into_worktree, seed_ticket, write_plan

from pyforge.marshal.adapters.doctor_cli import BOOTSTRAP, SurfaceRow, spec_surface_argv
from pyforge.marshal.adapters.vcs_git import VcsCommandError
from pyforge.marshal.core import deferred_work, policy, promotion
from pyforge.marshal.core.dispatch_harness_done import FollowupReview
from pyforge.marshal.core.dispatch_landing import (
    DispatchLandingVerdict,
    landing_refusal_superseded,
    landing_was_refused,
    may_attempt_dispatch_landing,
    merge_subject_is_marshal_native,
    refuse_unverified_landing,
)
from pyforge.marshal.core.dispatch_verification import DispatchVerificationVerdict
from pyforge.marshal.core.egress import Redacted
from pyforge.marshal.core.identity import normalize, render_merge_subject
from pyforge.marshal.core.journal import resolve_landing_checks_from_payload
from pyforge.marshal.core.landing_checks import CheckRun
from pyforge.marshal.core.model import Severity, Status, status_for
from pyforge.marshal.core.refs import ORIGIN_MAIN, ORIGIN_MAIN_SHORT, local_branch_ref
from pyforge.marshal.dispatch_land import (
    _SPEC_SURFACE_NAME_RE,
    _landing_story_arg,
    _reconcile_spec_surface_drift,
    execute_dispatch_land,
)

_REAL_EXECUTE_DISPATCH_LAND = execute_dispatch_land


@pytest.fixture(autouse=True)
def _stamp_fallback_flag_off(monkeypatch: pytest.MonkeyPatch) -> None:
    """Story 94.1: existing landing stamp tests exercise the flag-off fallback.

    Package-half tests must not open the live flag tree. Patch the landing
    reader so only this key reads off; other keys still walk up to the
    checkout tree.
    """
    from pyforge.marshal import dispatch_land

    real = dispatch_land.read_boolean

    def _read(key: str, default: bool = False, **kwargs):
        if key == "pyforge.doctor.narrowed_docs_checks":
            return False
        return real(key, default, **kwargs)

    monkeypatch.setattr(dispatch_land, "read_boolean", _read)


def _built_plan_text(text: str) -> str:
    """Keep a planted spec's frontmatter, and make the plan landable."""
    if not text.startswith("---"):
        return "---\nstatus: built\n---\n" + text
    parts = text.split("---", 2)
    front = parts[1] if len(parts) > 1 else ""
    body = parts[2] if len(parts) > 2 else ""
    lines = [("status: built" if line.startswith("status:") else line) for line in front.splitlines()]
    if not any(line.startswith("status:") for line in lines):
        lines.append("status: built")
    return "---\n" + "\n".join(lines) + "\n---" + body


def _landable_plan(repo_root: Path, worktree: Path, slug: str, story: str) -> None:
    """Give the station a breakdown and the worktree a landable plan.

    A v6 spec the test planted in the worktree supplies the plan text, so ``landing_review`` still reaches the landing.
    """
    plan = seed_ticket(repo_root, slug, story, status="built")
    specs = worktree / "_bmad-output" / "projects" / slug / "planning-artifacts" / "specs"
    planted = next(iter(sorted(specs.glob("spec-*.md"))), None) if specs.is_dir() else None
    text = planted.read_text(encoding="utf-8") if planted is not None else plan.read_text(encoding="utf-8")
    planted_status = None
    if text.startswith("---"):
        planted_status = next(
            (
                line.split(":", 1)[1].strip().strip("'\"")
                for line in text.split("---", 2)[1].splitlines()
                if line.startswith("status:")
            ),
            None,
        )
    landable = planted_status if planted_status in {"built", "in-review"} else "built"
    write_plan(plan, text, status=landable)
    copy_store_into_worktree(repo_root, worktree)
    copied = worktree / plan.relative_to(repo_root)
    write_plan(copied, text, status=landable)


@pytest.fixture(autouse=True)
def _landing_reads_a_ticket_plan(monkeypatch: pytest.MonkeyPatch) -> None:
    def _wrapped(**kwargs):
        worktree = kwargs.get("worktree")
        repo_root = kwargs.get("repo_root")
        if isinstance(worktree, Path) and isinstance(repo_root, Path) and worktree.is_dir():
            _landable_plan(repo_root, worktree, str(kwargs["project_slug"]), str(kwargs["story_key"]))
        return _REAL_EXECUTE_DISPATCH_LAND(**kwargs)

    monkeypatch.setattr(sys.modules[__name__], "execute_dispatch_land", _wrapped)


from pyforge.marshal.ports.commit import VcsRef
from pyforge.marshal.ports.forge import ForgeCommandError, PrInfo

# Story 116.3 (MARSHL-CAP-305): a path literal that names a tracked file is joined from its
# segments, so steward's trigger-map derivation does not read it as a file this suite opens -- each is a
# fixture path or a value the code under test names, never a read of the tracked tree.


def test_refuse_unverified_landing() -> None:
    assert refuse_unverified_landing(DispatchVerificationVerdict.REFUSED) is True
    assert refuse_unverified_landing(DispatchVerificationVerdict.VERIFIED) is False


def test_may_attempt_only_when_verified_and_not_merged() -> None:
    assert may_attempt_dispatch_landing(DispatchVerificationVerdict.VERIFIED, story_merged_on_main=False)
    assert not may_attempt_dispatch_landing(DispatchVerificationVerdict.REFUSED, story_merged_on_main=False)
    assert not may_attempt_dispatch_landing(DispatchVerificationVerdict.VERIFIED, story_merged_on_main=True)


_REFUSAL = ({"code": "MRS-DISP-020", "severity": "error", "message": "merge of PR #1585 failed"},)
_WARN_ONLY = ({"code": "MRS-DISP-047", "severity": "warn", "message": "reconciled"},)


def test_only_an_error_severity_finding_is_a_refusal() -> None:
    """Story 56.1 (CAP-266)."""
    assert landing_was_refused(_REFUSAL)
    assert landing_was_refused((*_WARN_ONLY, *_REFUSAL))
    assert not landing_was_refused(_WARN_ONLY)
    assert not landing_was_refused(())


def test_a_refusal_is_superseded_only_once_its_story_is_on_main() -> None:
    """Story 56.1 (CAP-266): both a refusal and the merge are required; a
    WARN-only landing is never superseded, whatever `main` says."""
    assert landing_refusal_superseded(_REFUSAL, story_merged_on_main=True)
    assert not landing_refusal_superseded(_REFUSAL, story_merged_on_main=False)
    assert not landing_refusal_superseded(_WARN_ONLY, story_merged_on_main=True)
    assert not landing_refusal_superseded((), story_merged_on_main=True)


def test_merge_subject_is_marshal_native_with_policy_template() -> None:
    effective, _ = policy.compose(
        project_slug="pyforge-marshal",
        project={},
        flags={},
    )
    template = effective.merge_subject_template.value
    story_key = normalize("22-4-a-verified-story-lands-through-the-existing-machinery-classified-marshal-native")
    subject = render_merge_subject(story_key, template, "pyforge-marshal")
    assert merge_subject_is_marshal_native(subject, template, "pyforge-marshal")
    native = promotion.marshal_native_merged_keys((subject,), template, "pyforge-marshal")
    assert story_key in native


class FakeVcs:
    def __init__(
        self,
        *,
        merged: bool = False,
        branches: set[str] | None = None,
        worktrees: dict[str, Path] | None = None,
        conflict_paths: tuple[str, ...] | None = None,
        merged_at: frozenset[str] | None = None,
        fetch_fails: bool = False,
        unreadable_refs: frozenset[str] = frozenset(),
    ) -> None:
        """``merged_at`` (Story 72.1, CAP-280) makes ``commit_subjects`` ref-aware: the story's merge subject
        shows only at the full refs listed, never at another. Left ``None``, ``merged`` answers for any ref.
        ``fetch_fails`` makes ``fetch`` raise; ``unreadable_refs`` makes ``commit_subjects`` raise for a ref.
        ``calls`` logs the fetches, merge reads and pushes in order."""
        self._merged = merged
        self.merged_at = merged_at
        self.fetch_fails = fetch_fails
        self.unreadable_refs = unreadable_refs
        self.calls: list[tuple[str, ...]] = []
        self.pushed: list[str] = []
        # Story 22.9: branch resolution reads which branches exist and where
        # git has each checked out.
        self.branches: set[str] = set(branches or ())
        self.worktrees: dict[str, Path] = dict(worktrees or {})
        self.conflict_paths = conflict_paths if conflict_paths is not None else ()

    def merge_tree_conflict_paths(self, repo_root: Path, base: str, branch: str):
        return self.conflict_paths

    def file_text_at_ref(self, repo_root: Path, ref: str, path: str):
        return None

    def commit_subjects(self, repo_root: Path, ref: str):
        self.calls.append(("commit_subjects", ref))
        if ref in self.unreadable_refs:
            raise VcsCommandError(f"git log {ref} failed (test double)")
        merged_here = self._merged if self.merged_at is None else ref in self.merged_at
        if merged_here:
            effective, _ = policy.compose(project_slug="pyforge-marshal", project={}, flags={})
            key = normalize("22-4-example")
            subject = render_merge_subject(key, effective.merge_subject_template.value, "pyforge-marshal")
            return (subject,)
        return ()

    def branch_exists(self, _repo_root: Path, branch: str) -> bool:
        return branch in self.branches

    def worktree_path_for_branch(self, _repo_root: Path, branch: str) -> Path | None:
        return self.worktrees.get(branch)

    def push(self, repo_root: Path, branch: str) -> None:
        self.calls.append(("push", branch))
        self.pushed.append(branch)

    def resolve_ref(self, repo_root: Path, ref: str) -> str:
        return "abc123"

    def fetch(self, repo_root: Path, remote: str, ref: str) -> None:
        """Story 51.1: safe no-op default so every pre-existing ``FakeVcs()``
        construction keeps working now that ``execute_dispatch_land``
        unconditionally fetches ``origin/main`` before landing."""
        self.calls.append(("fetch", remote, ref))
        if self.fetch_fails:
            raise VcsCommandError("could not read from remote repository")

    def commit_paths(self, worktree: Path, paths: tuple[Path, ...], message: Redacted) -> str:
        return "fake-commit-sha"

    def changed_files(self, repo_root: Path, worktree: Path, *, base: str) -> tuple[str, ...]:
        return ()

    def commits_behind(self, worktree_path: Path, tip_ref: str) -> int:
        """Story 51.1: ``0`` by default -- "already even with origin/main",
        the byte-identical-to-pre-51.1 path every pre-existing test in this
        file implicitly exercises (the merge-tree-preview check
        short-circuits immediately). Fixtures that need the check to
        actually fire use ``MergeTreePreviewVcs`` below."""
        return 0


# Story 80.1 (CAP-284): the landing reads the PR head's check runs before it merges. Every landing
# fixture in this file answers green, so the wait ends on its first poll without ever sleeping.
_GREEN_RUNS = (
    CheckRun(name="Lint / ruff", status="completed", conclusion="success"),
    CheckRun(name="Station tests / marshal", status="completed", conclusion="success"),
)


class FakeForge:
    def __init__(self) -> None:
        self.create_draft: bool = False
        self.pr_is_draft: bool = False

    def find_open_pr(self, repo, head_branch):
        return None

    def check_runs(self, repo, ref):
        return _GREEN_RUNS

    def create_pr(self, repo, base, head_branch, title, body, *, draft: bool = False):
        self.create_draft = draft
        self.pr_is_draft = draft
        return PrInfo(
            number=42,
            url="https://example/pr/42",
            state="open",
            base="main",
            is_draft=draft,
        )

    def update_pr(self, repo, number, title, body):
        return PrInfo(
            number=number,
            url="https://example/pr/42",
            state="open",
            base="main",
            is_draft=self.pr_is_draft,
        )

    def set_pr_draft(self, repo, number, *, draft: bool):
        self.pr_is_draft = draft
        return PrInfo(
            number=number,
            url="https://example/pr/42",
            state="open",
            base="main",
            is_draft=draft,
        )

    def add_labels(self, repo, number, labels):
        return None

    def merge_pr(self, repo, number, strategy, *, expected_head_sha, delete_branch, subject):
        return None

    def pr_merge_state(self, repo, number):
        return "MERGEABLE"

    def close_pr(self, repo, number):
        return None


# Story 115.2 (MARSHL-CAP-261 (b)): the landing reads Doctor's spec-surface verdict by
# running Doctor's own command (`python -c BOOTSTRAP spec-surface --json`, the worktree's Doctor first on
# the child's `sys.path`) through its `ProcessPort` -- never an import of `pyforge.doctor`. A test scripts
# that command's result: the reader it installs with `monkeypatch` (so it never outlives the test) answers
# every Doctor call a process fake below receives. Doctor's calls are recorded in `doctor_calls`, apart
# from `calls`, so a test's assertions on the memlog, stamp and finalize commands stay about those.
_DOCTOR_SCRIPT: dict[str, Callable[[], ProcessResult]] = {}

#: The spec-surface rows Doctor reports as FAIL, which make it exit 2 (``drift-presumed`` is a WARN).
_DOCTOR_FAIL_CHECKS = frozenset({"drift", "no-baseline"})


def _doctor_answer(
    doctor_calls: list[tuple[list[str], Path, float | None]], tokens, cwd: Path, timeout_s: float | None
) -> ProcessResult | None:
    """``None`` unless ``tokens`` is Doctor's command. For Doctor's command: record the call, then answer
    with the scripted result -- or, when the test scripted none, with empty stdout, which is no verdict."""
    if list(tokens) != list(spec_surface_argv()):
        return None
    doctor_calls.append((list(tokens), cwd, timeout_s))
    reader = _DOCTOR_SCRIPT.get("read")
    if reader is None:
        return ProcessResult(returncode=0, stdout="", stderr="")
    return reader()


class FakeProcess:
    def __init__(self) -> None:
        self.calls: list[tuple[list[str], Path]] = []
        self.doctor_calls: list[tuple[list[str], Path, float | None]] = []

    def run(self, tokens, *, cwd: Path, timeout_s: float | None = None):
        doctor = _doctor_answer(self.doctor_calls, tokens, cwd, timeout_s)
        if doctor is not None:
            return doctor
        self.calls.append((list(tokens), cwd))
        return ProcessResult(returncode=0, stdout="", stderr="")


class BrokenProcess:
    """Story 51.2: a ``ProcessPort`` whose ``.run()`` always raises --
    simulates ``dispatch_land_finalize`` failing as a subprocess AFTER the
    PR has already been merged (``data["merged"] = True``). Doctor's command
    raises too, so the landing's first verdict read is unavailable."""

    def run(self, tokens, *, cwd: Path, timeout_s: float | None = None):
        raise ProcessError("dispatch land finalize subprocess failed")


class BrokenForge(FakeForge):
    def merge_pr(self, repo, number, strategy, *, expected_head_sha, delete_branch, subject):
        raise ForgeCommandError("merge blocked")


# Story 53.2 (MARSHL-CAP-261b): fixtures for
# `_reconcile_spec_surface_drift` -- the landing reconciles spec-surface
# drift on its own governed files before merging.


class _SurfaceFinding:
    """One row of Doctor's spec-surface verdict, as its ``--json`` prints it
    (``Finding.to_json_dict()``) -- the reconcile reads ``check``, ``message``
    and ``evidence``; ``source`` and ``status`` ride along as Doctor prints them."""

    def __init__(self, check: str, message: str, path: str) -> None:
        self.check = check
        self.message = message
        self.evidence = {"path": path}

    def to_json_dict(self) -> dict[str, object]:
        status = "fail" if self.check in _DOCTOR_FAIL_CHECKS else "warn"
        return {
            "source": "spec-surface",
            "check": self.check,
            "status": status,
            "message": self.message,
            "evidence": self.evidence,
        }


def _doctor_result(rows) -> ProcessResult:
    """Doctor's ``spec-surface --json`` result for ``rows``: exit 2 when one of them FAILs, as Doctor's
    ``exit_code_for`` projects it, else 0 -- a JSON list on stdout either way."""
    returncode = 2 if any(row.check in _DOCTOR_FAIL_CHECKS for row in rows) else 0
    return ProcessResult(returncode=returncode, stdout=json.dumps([row.to_json_dict() for row in rows]), stderr="")


def _script_doctor_reads(monkeypatch, *answers: ProcessResult | ProcessError) -> None:
    """Script Doctor's command read by read: each call takes the next answer (a ``ProcessError`` is raised,
    as the real port raises on a launch failure or a timeout), and the last answer repeats."""
    remaining = list(answers)

    def read() -> ProcessResult:
        answer = remaining.pop(0) if len(remaining) > 1 else remaining[0]
        if isinstance(answer, ProcessError):
            raise answer
        return answer

    monkeypatch.setitem(_DOCTOR_SCRIPT, "read", read)


def _stamped_spec_names(process) -> set[str]:
    """Every spec name a recorded ``spec_surface_check.py`` call named with ``--spec``."""
    names: set[str] = set()
    for tokens, _cwd in process.calls:
        if len(tokens) > 1 and "spec_surface_check.py" in tokens[1]:
            names.update(tokens[index + 1] for index, token in enumerate(tokens) if token == "--spec")
    return names


def _install_fake_spec_surface(
    monkeypatch,
    findings: tuple,
    *,
    process=None,
    settles: bool = True,
    reveal_after: dict[str, str] | None = None,
) -> None:
    """Script Doctor's spec-surface command (Story 115.2) so every read the reconcile makes through a
    process fake answers with ``findings``, as Doctor's ``--json`` prints them (exit 2 when one FAILs).

    Story 82.3: the verdict is STATEFUL when ``process`` (the fake the landing runs its stamp
    through) is given -- the reconcile re-reads it after each stamp, as the real verdict moves once
    a spec is stamped, so a spec's findings drop out once a recorded ``--spec NAME`` stamp call names
    it. ``settles=False`` keeps them (a stamp that did not settle the spec). ``reveal_after`` maps a
    spec to the spec that hides it, as Doctor's one-row-per-path collapse does for two co-governors of
    one path: the hidden spec's findings show only once the hiding spec has been stamped. Without
    ``process`` the verdict is fixed, which suits a test that never reaches a stamp."""

    def read() -> ProcessResult:
        stamped = _stamped_spec_names(process) if process is not None else set()
        visible = []
        for finding in findings:
            match = _SPEC_SURFACE_NAME_RE.search(finding.message)
            name = match.group(1) if match else None
            hidden_by = (reveal_after or {}).get(name)
            if hidden_by is not None and hidden_by not in stamped:
                continue
            if settles and name in stamped:
                continue
            visible.append(finding)
        return _doctor_result(visible)

    monkeypatch.setitem(_DOCTOR_SCRIPT, "read", read)


class _ReconcileVcs(FakeVcs):
    """``FakeVcs`` plus the ``changed_files``/``commit_paths`` surface
    ``_reconcile_spec_surface_drift`` needs, and a ``resolve_ref`` that
    returns a different sha on its second call -- proving the post-reconcile
    refresh in ``execute_dispatch_land`` actually re-resolves the tip rather
    than reusing the pre-reconcile sha."""

    def __init__(self, *, changed: tuple[str, ...], **kwargs) -> None:
        super().__init__(**kwargs)
        self.changed = changed
        self.committed: list[tuple[Path, tuple[Path, ...], str]] = []
        self._resolve_calls = 0

    def changed_files(self, repo_root: Path, worktree: Path, *, base: str) -> tuple[str, ...]:
        return self.changed

    def commit_paths(self, worktree: Path, paths: tuple[Path, ...], message: Redacted) -> str:
        self.committed.append((worktree, paths, message.text))
        return "reconcile-commit-sha"

    def resolve_ref(self, repo_root: Path, ref: str) -> str:
        self._resolve_calls += 1
        return "pre-reconcile-sha" if self._resolve_calls == 1 else "post-reconcile-sha"


class _RaisingReconcileProcess:
    """A ``ProcessPort`` whose ``.run()`` raises for every command but
    Doctor's -- simulates the memlog-append subprocess failing to even launch."""

    def __init__(self) -> None:
        self.doctor_calls: list[tuple[list[str], Path, float | None]] = []

    def run(self, tokens, *, cwd: Path, timeout_s: float | None = None):
        doctor = _doctor_answer(self.doctor_calls, tokens, cwd, timeout_s)
        if doctor is not None:
            return doctor
        raise ProcessError("memlog subprocess failed to launch")


class _RecordingForge(FakeForge):
    def __init__(self) -> None:
        self.merge_calls: list[str] = []

    def merge_pr(self, repo, number, strategy, *, expected_head_sha, delete_branch, subject):
        self.merge_calls.append(expected_head_sha.value)
        return None


def test_landing_story_arg_names_the_doctor_story_when_reconciling_marshal(tmp_path: Path) -> None:
    """Doctor Story 95.1 send-back 2: a doctor landing that reconciles marshal
    still names ``--story`` with the writing doctor Story."""
    seed_ticket(tmp_path, "doctor", "95.1")
    marshal_memlog = initiative_dir(tmp_path, "marshal") / ".memlog.md"
    marshal_memlog.parent.mkdir(parents=True, exist_ok=True)
    marshal_memlog.write_text("---\ntopic: marshal\nupdated: 2026-12-31T00:00\n---\n", encoding="utf-8")
    arg = _landing_story_arg(tmp_path, marshal_memlog, normalize("95.1"))
    assert arg is not None
    story = Path(arg)
    assert story.is_file()
    assert "initiative-pyforge-doctor" in story.as_posix()


def test_reconcile_spec_surface_drift_stamps_branch_specs_when_verdict_is_clean(tmp_path: Path, monkeypatch) -> None:
    """Story 22.18: after a heal merge, branch_stamp_specs alone can drive one scoped stamp."""
    process = FakeProcess()
    _install_fake_spec_surface(monkeypatch, (), process=process)
    vcs = _ReconcileVcs(changed=("src/a.py",))
    worktree = tmp_path / "wt"
    worktree.mkdir()

    outcome = _reconcile_spec_surface_drift(
        git_repo_root=tmp_path,
        worktree=worktree,
        head_branch=_BRANCH,
        key=normalize("22-18-example"),
        run_id="run-22-18",
        vcs=vcs,
        process=process,
        branch_stamp_specs=frozenset({_CORE_SPEC, _STATION_SPEC}),
        push_when_done=False,
    )

    assert outcome.refuse is False
    stamps = [c for c in process.calls if "spec_surface_check.py" in c[0][1]]
    assert len(stamps) == 1
    assert set(_spec_args(stamps[0][0])) == {_CORE_SPEC, _STATION_SPEC}
    assert vcs.pushed == []


def test_a_fix_turn_reconcile_makes_the_landing_reconcile_a_no_op(tmp_path: Path, monkeypatch) -> None:
    """DW-marshal-85-5-3: the fix turn stamps the drifted specs, so the landing reconcile of the same
    paths finds nothing left to stamp."""
    from pyforge.marshal.core.journal import Phase
    from pyforge.marshal.dispatch_supervisor.__main__ import _reconcile_fix_turn_spec_surface

    process = FakeProcess()
    _install_fake_spec_surface(monkeypatch, (_drift_on(_CORE_SPEC, "src/a.py"),), process=process)
    vcs = _ReconcileVcs(changed=("src/a.py",))
    worktree = tmp_path / "wt"
    worktree.mkdir()

    def journal_fix(phase: Phase, payload: dict[str, object]) -> None:
        del phase, payload

    ok, message = _reconcile_fix_turn_spec_surface(
        vcs=vcs,
        process=process,
        repo_root=tmp_path,
        worktree=worktree,
        slug="pyforge-marshal",
        story_key="85.5",
        run_id="run-85-5",
        head_before_turn="before",
        fix_intent_id=None,
        journal_fix=journal_fix,
    )
    stamps_after_fix = _calls(process, "spec_surface_check.py")
    landing = _reconcile_spec_surface_drift(
        git_repo_root=tmp_path,
        worktree=worktree,
        head_branch=_BRANCH,
        key=normalize("85-5-example"),
        run_id="run-85-5",
        vcs=vcs,
        process=process,
        push_when_done=False,
    )
    stamps_after_land = _calls(process, "spec_surface_check.py")
    assert ok is True and message is None
    assert stamps_after_fix
    assert landing.refuse is False
    assert len(stamps_after_land) == len(stamps_after_fix)


def test_reconcile_spec_surface_drift_noop_when_no_drift_findings(tmp_path: Path, monkeypatch) -> None:
    """No 'drift'/'drift-presumed' findings at all -- nothing to reconcile,
    no side effects."""
    _install_fake_spec_surface(monkeypatch, ())
    worktree = tmp_path / "wt"
    worktree.mkdir()
    vcs = _ReconcileVcs(changed=())
    process = FakeProcess()
    outcome = _reconcile_spec_surface_drift(
        git_repo_root=tmp_path,
        worktree=worktree,
        head_branch="dispatch/pyforge-marshal/53.2",
        key=normalize("53-2-example"),
        run_id="run-1",
        vcs=vcs,
        process=process,
    )
    assert outcome.finding is None
    assert outcome.refuse is False
    assert process.calls == []
    assert vcs.committed == []


def test_reconcile_spec_surface_drift_skips_unrelated_pre_existing_drift(tmp_path: Path, monkeypatch) -> None:
    """A spec's drift with ZERO overlap against this branch's own changed
    files is pre-existing and unrelated -- not this landing's to reconcile
    or refuse on."""
    findings = (
        _SurfaceFinding(
            "drift",
            "path drifted — reconcile the spec, then --write-baseline --spec pyforge-marshal/spec-unrelated",
            "some/unrelated/file.py",
        ),
    )
    _install_fake_spec_surface(monkeypatch, findings)
    worktree = tmp_path / "wt"
    worktree.mkdir()
    vcs = _ReconcileVcs(changed=("this/branch/file.py",))
    process = FakeProcess()
    outcome = _reconcile_spec_surface_drift(
        git_repo_root=tmp_path,
        worktree=worktree,
        head_branch="dispatch/pyforge-marshal/53.2",
        key=normalize("53-2-example"),
        run_id=None,
        vcs=vcs,
        process=process,
    )
    assert outcome.finding is None
    assert outcome.refuse is False
    assert process.calls == []
    assert vcs.committed == []


def _no_baseline_landing(tmp_path: Path, monkeypatch, spec: str, changed: tuple[str, ...]):
    """The reconcile over a verdict that names ``spec`` as never baselined and a branch that changed ``changed``."""
    _install_fake_spec_surface(
        monkeypatch,
        (_SurfaceFinding("no-baseline", f"{spec}: run --write-baseline --spec {spec}", ""),),
    )
    worktree = tmp_path / "wt"
    worktree.mkdir()
    vcs = _ReconcileVcs(changed=changed)
    process = FakeProcess()
    outcome = _reconcile_spec_surface_drift(
        git_repo_root=tmp_path,
        worktree=worktree,
        head_branch="dispatch/pyforge-marshal/53.2",
        key=normalize("53-2-example"),
        run_id=None,
        vcs=vcs,
        process=process,
    )
    return outcome, vcs, process


def _companion(initiative: str, slug: str, name: str) -> str:
    """A file in Spec ``<initiative>/<slug>``'s own folder (doctor Story 83.4's v7 layout): its companion folder,
    ``<initiative folder>/<slug>/``, read through the resolver."""
    return (initiative_dir(Path(), initiative) / slug / name).as_posix()


def test_reconcile_spec_surface_drift_refuses_no_baseline_spec_this_branch_touched(tmp_path: Path, monkeypatch) -> None:
    """Story 53.2 review (B2/E1): a spec with no stamped baseline has no
    per-file drift breakdown to diff against ``changed`` at all -- fail
    closed rather than silently skip it, but only when this branch actually
    touched that spec's own tracked folder (an unrelated repo-wide
    never-baselined spec stays none of this landing's business, same as
    zero-overlap drift). Doctor Story 83.4: the Spec's own folder is its
    companion folder, ``<initiative folder>/<slug>/``."""
    outcome, vcs, process = _no_baseline_landing(
        tmp_path, monkeypatch, "marshal/gamma", (_companion("marshal", "gamma", "notes.md"),)
    )
    assert outcome.refuse is True
    assert outcome.finding is not None
    assert outcome.finding.code == "MRS-DISP-048"
    assert "marshal/gamma" in outcome.finding.message
    assert _companion("marshal", "gamma", "notes.md") in outcome.finding.message
    assert process.calls == []
    assert vcs.committed == []


def test_reconcile_spec_surface_drift_skips_no_baseline_spec_this_branch_did_not_touch(
    tmp_path: Path, monkeypatch
) -> None:
    """Story 53.2 review (B2/E1): a never-baselined spec this branch did
    not touch at all is not this landing's business -- no-op, same as
    zero-overlap drift on an already-baselined spec."""
    outcome, vcs, process = _no_baseline_landing(tmp_path, monkeypatch, "marshal/gamma", ("src/unrelated.py",))
    assert outcome.finding is None
    assert outcome.refuse is False
    assert process.calls == []
    assert vcs.committed == []


def test_an_initiative_folder_change_is_not_a_touch_of_a_no_baseline_spec(tmp_path: Path, monkeypatch) -> None:
    """Doctor Story 83.4: the initiative's folder holds every Spec's ticket, plans and memlog, so a story plan, the
    initiative's memlog, a sibling Spec's companion file and a companion folder whose name only begins with the
    slug touch no never-baselined Spec: only a file under ``<initiative folder>/<slug>/`` does."""
    changed = (
        (initiative_dir(Path(), "marshal") / "story-the-landing-plan.md").as_posix(),
        (initiative_dir(Path(), "marshal") / ".memlog.md").as_posix(),
        _companion("marshal", "delta", "notes.md"),
        _companion("marshal", "gamma-two", "notes.md"),
    )
    outcome, vcs, process = _no_baseline_landing(tmp_path, monkeypatch, "marshal/gamma", changed)
    assert outcome.finding is None
    assert outcome.refuse is False
    assert process.calls == []
    assert vcs.committed == []


def test_a_v6_spec_folder_path_is_not_a_touch_of_a_no_baseline_spec(tmp_path: Path, monkeypatch) -> None:
    """The v6 form of a Spec's own folder (``_bmad-output/projects/<project>/planning-artifacts/specs/<slug>/``) names
    nothing in the v7 tree, so a path under it is no touch of the Spec."""
    v6 = "/".join(("_bmad-output", "projects", "marshal", "planning-artifacts", "specs", "gamma", "SPEC.md"))
    outcome, vcs, process = _no_baseline_landing(tmp_path, monkeypatch, "marshal/gamma", (v6,))
    assert outcome.finding is None
    assert outcome.refuse is False
    assert process.calls == []


@pytest.mark.parametrize("spec", ["nowhere/gamma", "marshal", "marshal/"])
def test_a_no_baseline_key_that_names_no_spec_folder_refuses(tmp_path: Path, monkeypatch, spec: str) -> None:
    """A never-baselined key whose initiative the store does not hold, or that names no slug, has no folder to judge a
    touch by: refused (MRS-DISP-048) naming it, never skipped as untouched (and a bare ``marshal`` is not the whole
    initiative folder)."""
    outcome, vcs, process = _no_baseline_landing(
        tmp_path, monkeypatch, spec, (_companion("marshal", "gamma", "notes.md"),)
    )
    assert outcome.refuse is True
    assert outcome.finding is not None and outcome.finding.code == "MRS-DISP-048"
    assert spec in outcome.finding.message
    assert "cannot place the folder of" in outcome.finding.message
    assert process.calls == []
    assert vcs.committed == []


def test_reconcile_spec_surface_drift_reconciles_own_drift_across_specs(tmp_path: Path, monkeypatch) -> None:
    """The 2026-09-20 fixture shape: own drift spans more than one
    co-governing spec -- each gets its own memlog append, one scoped stamp
    names every drifted spec, the reconcile is committed and pushed, and a
    single aggregate MRS-DISP-047 names every path."""
    findings = (
        _SurfaceFinding(
            "drift",
            "path drifted — reconcile the spec, then --write-baseline --spec pyforge-marshal/spec-alpha",
            "src/a.py",
        ),
        _SurfaceFinding(
            "drift-presumed",
            "path presumed drifted — confirm it was reconciled, then --write-baseline --spec pyforge-marshal/spec-beta",
            "src/b.py",
        ),
    )
    process = FakeProcess()
    _install_fake_spec_surface(monkeypatch, findings, process=process)
    worktree = tmp_path / "wt"
    worktree.mkdir()
    vcs = _ReconcileVcs(changed=("src/a.py", "src/b.py"))
    outcome = _reconcile_spec_surface_drift(
        git_repo_root=tmp_path,
        worktree=worktree,
        head_branch="dispatch/pyforge-marshal/53.2",
        key=normalize("53-2-example"),
        run_id="run-7",
        vcs=vcs,
        process=process,
    )
    assert outcome.refuse is False
    assert outcome.finding is not None
    assert outcome.finding.code == "MRS-DISP-047"
    assert outcome.finding.severity == Severity.WARN
    assert "spec-alpha" in outcome.finding.message
    assert "spec-beta" in outcome.finding.message
    assert "src/a.py" in outcome.finding.message
    assert "src/b.py" in outcome.finding.message

    memlog_calls = [c for c in process.calls if "memlog.py" in c[0][1]]
    stamp_calls = [c for c in process.calls if "spec_surface_check.py" in c[0][1]]
    assert len(memlog_calls) == 2
    assert len(stamp_calls) == 1
    # Story 53.2 review (V1): the caller-supplied `run_id` must actually
    # reach the memlog `--text` argv, not just be accepted as a parameter.
    for tokens, _cwd in memlog_calls:
        text_arg = tokens[tokens.index("--text") + 1]
        assert "(run run-7)" in text_arg
    # Doctor Story 83.4: both specs are of one initiative, so both appends go to its one memlog.
    assert {tokens[tokens.index("--path") + 1] for tokens, _cwd in memlog_calls} == {
        str(worktree / _memlog_rel("pyforge-marshal/spec-alpha"))
    }
    stamp_argv = stamp_calls[0][0]
    assert stamp_argv.count("--spec") == 2
    assert "pyforge-marshal/spec-alpha" in stamp_argv
    assert "pyforge-marshal/spec-beta" in stamp_argv
    assert "--write-baseline" in stamp_argv

    # Story 53.2 review (B4/E2): each spec's memlog append is committed
    # immediately inside the loop -- so this fixture (two specs) produces
    # three commits: one per-spec memlog commit plus the final baseline
    # -stamp commit, not one batched commit.
    assert len(vcs.committed) == 3
    for _committed_worktree, _committed_paths, commit_message in vcs.committed:
        assert "53.2" in commit_message
    assert vcs.pushed == ["dispatch/pyforge-marshal/53.2"]


def test_spec_surface_name_re_matches_doctor_message_formats() -> None:
    """Story 53.2 review (B8): ``_SPEC_SURFACE_NAME_RE`` is documented only by
    a code comment as matching doctor's exact message text -- pin that
    coupling with a test built from the three literal formats
    ``pyforge.doctor.sources.chain._drift_findings`` emits today (the
    ``no-baseline``, ``drift``, and ``drift-presumed`` kinds), so a future
    edit to either side that breaks the match fails loudly here instead of
    only inside a real dispatch landing."""
    name = "pyforge-marshal/spec-alpha"
    messages = (
        f"{name}: run --write-baseline --spec {name}",
        f"{name}: src/a.py changed but the spec's memlog did not move — "
        f"reconcile the spec, then --write-baseline --spec {name}",
        f"{name}: src/a.py changed; the memlog moved but does not name "
        f"this path — confirm it was reconciled, then --write-baseline "
        f"--spec {name}",
    )
    for message in messages:
        match = _SPEC_SURFACE_NAME_RE.search(message)
        assert match is not None, message
        assert match.group(1) == name


def test_reconcile_spec_surface_drift_reconciles_cross_project_co_governor(tmp_path: Path, monkeypatch) -> None:
    """Story 53.2 review (S3): a drifted spec named by a DIFFERENT initiative
    than the one being landed is handled by the same generic
    ``name.partition("/")`` string logic as an own-initiative spec -- this
    covers that already-correct path rather than leaving it proven only by
    inspection. Doctor Story 83.4: its memlog is the OTHER initiative's."""
    findings = (
        _SurfaceFinding(
            "drift",
            "doctor/zeta: src/a.py changed but the spec's "
            "memlog did not move — reconcile the spec, then "
            "--write-baseline --spec doctor/zeta",
            "src/a.py",
        ),
    )
    process = FakeProcess()
    _install_fake_spec_surface(monkeypatch, findings, process=process)
    worktree = tmp_path / "wt"
    worktree.mkdir()
    vcs = _ReconcileVcs(changed=("src/a.py",))
    outcome = _reconcile_spec_surface_drift(
        git_repo_root=tmp_path,
        worktree=worktree,
        head_branch="dispatch/pyforge-marshal/53.2",
        key=normalize("53-2-example"),
        run_id=None,
        vcs=vcs,
        process=process,
    )
    assert outcome.refuse is False
    assert outcome.finding is not None
    assert outcome.finding.code == "MRS-DISP-047"
    assert "doctor/zeta" in outcome.finding.message

    stamp_calls = [c for c in process.calls if "spec_surface_check.py" in c[0][1]]
    assert len(stamp_calls) == 1
    assert "doctor/zeta" in stamp_calls[0][0]
    memlog_calls = _calls(process, "memlog.py")
    assert [Path(tokens[tokens.index("--path") + 1]) for tokens in memlog_calls] == [
        worktree / _memlog_rel("doctor/zeta")
    ]
    assert _committed_paths(vcs) == _pass_commits("doctor/zeta")


# Story 82.3 (DW-FU-53-2-3): Doctor's verdict keeps one row per path, so for a station `src/` edit only
# `spec-pyforge-core` is named and the station's own spec stays hidden until the first is stamped.
_CORE_SPEC = "steward/pyforge-core"
_STATION_SPEC = "marshal/pyforge-marshal"
_BRANCH = "dispatch/pyforge-marshal/82.3"
_BASELINE_PATH = "/".join(("scripts", ".spec-surface-baseline.json"))


def _memlog_rel(spec: str) -> str:
    """Where the landing appends for Spec ``<initiative>/<slug>`` (doctor Story 83.4): the ``.memlog.md`` of its
    initiative, the file the stamp reads its ``Surface reconcile`` lines from and appends its own to."""
    return (initiative_dir(Path(), spec.partition("/")[0]) / ".memlog.md").as_posix()


def _pass_commits(*specs: str) -> list[tuple[Path, ...]]:
    """The commits of reconcile passes that each reconciled one Spec: its memlog append, then the baseline together
    with the Spec's initiative memlog, which the stamp appended its own line to."""
    return [
        path for spec in specs for path in ((Path(_memlog_rel(spec)),), (Path(_BASELINE_PATH), Path(_memlog_rel(spec))))
    ]


def _drift_on(spec: str, path: str) -> _SurfaceFinding:
    return _SurfaceFinding(
        "drift",
        f"{spec}: {path} changed but the spec's memlog did not move — reconcile the spec, then "
        f"--write-baseline --spec {spec}",
        path,
    )


def _reconcile(tmp_path: Path, vcs, process):
    worktree = tmp_path / "wt"
    worktree.mkdir(exist_ok=True)
    return _reconcile_spec_surface_drift(
        git_repo_root=tmp_path,
        worktree=worktree,
        head_branch=_BRANCH,
        key=normalize("82-3-example"),
        run_id="run-82",
        vcs=vcs,
        process=process,
    )


def _calls(process, script: str) -> list[list[str]]:
    return [tokens for tokens, _cwd in process.calls if script in tokens[1]]


def _spec_args(tokens: list[str]) -> list[str]:
    return [tokens[index + 1] for index, token in enumerate(tokens) if token == "--spec"]


def _accepted(tokens: list[str]) -> set[str]:
    return {tokens[index + 1] for index, token in enumerate(tokens) if token == "--accept"}


def _committed_paths(vcs) -> list[tuple[Path, ...]]:
    """The paths of every commit the reconcile made, in order."""
    return [paths for _worktree, paths, _message in vcs.committed]


def test_reconcile_spec_surface_drift_reconciles_the_co_governor_the_first_read_hid(
    tmp_path: Path, monkeypatch
) -> None:
    """A station `src/` edit drifts both `spec-pyforge-core` and the station's own spec; the verdict names
    only core until it is stamped. The reconcile re-reads after the stamp and reconciles the station's spec
    too: each gets a memlog entry and its own scoped stamp, each pass commits its memlog and then its stamped
    baseline, and the branch is pushed ONCE after the loop."""
    process = FakeProcess()
    _install_fake_spec_surface(
        monkeypatch,
        (_drift_on(_CORE_SPEC, "src/a.py"), _drift_on(_STATION_SPEC, "src/a.py")),
        process=process,
        reveal_after={_STATION_SPEC: _CORE_SPEC},
    )
    vcs = _ReconcileVcs(changed=("src/a.py",))

    outcome = _reconcile(tmp_path, vcs, process)

    assert outcome.refuse is False
    assert outcome.finding is not None and outcome.finding.code == "MRS-DISP-047"
    assert _CORE_SPEC in outcome.finding.message and _STATION_SPEC in outcome.finding.message
    memlogs = _calls(process, "memlog.py")
    stamps = _calls(process, "spec_surface_check.py")
    worktree = tmp_path / "wt"
    assert [Path(tokens[tokens.index("--path") + 1]).relative_to(worktree).as_posix() for tokens in memlogs] == [
        _memlog_rel(_CORE_SPEC),
        _memlog_rel(_STATION_SPEC),
    ]
    assert [_spec_args(tokens) for tokens in stamps] == [[_CORE_SPEC], [_STATION_SPEC]]
    # core is memlogged and stamped before the station's spec is even read
    order = [("memlog" if "memlog.py" in tokens[1] else "stamp") for tokens, _cwd in process.calls]
    assert order == ["memlog", "stamp", "memlog", "stamp"]
    # per pass: one memlog commit, then one baseline commit; ONE push after the loop
    assert _committed_paths(vcs) == _pass_commits(_CORE_SPEC, _STATION_SPEC)
    assert vcs.pushed == [_BRANCH]


def test_every_stamp_accepts_the_branchs_own_paths_and_what_the_loop_wrote(tmp_path: Path, monkeypatch) -> None:
    """The scoped stamp refuses a differing path its memlog does not name (DW-9-1-1), so each pass
    `--accept`s the branch's own changed paths plus the memlogs and baseline the loop itself wrote -- and
    nothing the branch did not touch."""
    process = FakeProcess()
    _install_fake_spec_surface(
        monkeypatch,
        (_drift_on(_CORE_SPEC, "src/a.py"), _drift_on(_STATION_SPEC, "src/a.py")),
        process=process,
        reveal_after={_STATION_SPEC: _CORE_SPEC},
    )
    vcs = _ReconcileVcs(changed=("src/a.py", "src/b.py"))

    assert _reconcile(tmp_path, vcs, process).refuse is False

    first, second = _calls(process, "spec_surface_check.py")
    assert _accepted(first) == {"src/a.py", "src/b.py", _BASELINE_PATH, _memlog_rel(_CORE_SPEC)}
    assert _accepted(second) == {
        "src/a.py",
        "src/b.py",
        _BASELINE_PATH,
        _memlog_rel(_CORE_SPEC),
        _memlog_rel(_STATION_SPEC),
    }


def test_a_stamp_that_does_not_settle_its_spec_refuses_with_no_second_memlog_append(
    tmp_path: Path, monkeypatch
) -> None:
    """Own-path drift that survives the bound: the verdict still names the spec after its own stamp, so
    the reconcile refuses (MRS-DISP-048) rather than append to it again or loop."""
    process = FakeProcess()
    _install_fake_spec_surface(monkeypatch, (_drift_on(_CORE_SPEC, "src/a.py"),), process=process, settles=False)
    vcs = _ReconcileVcs(changed=("src/a.py",))

    outcome = _reconcile(tmp_path, vcs, process)

    assert outcome.refuse is True
    assert outcome.finding is not None and outcome.finding.code == "MRS-DISP-048"
    assert _CORE_SPEC in outcome.finding.message and "src/a.py" in outcome.finding.message
    assert len(_calls(process, "memlog.py")) == 1
    assert len(_calls(process, "spec_surface_check.py")) == 1
    # The pass that did stamp committed its baseline before the refusal, so no stamped baseline is left
    # uncommitted for a retry to read as clean; nothing is pushed.
    assert _committed_paths(vcs) == _pass_commits(_CORE_SPEC)
    assert vcs.committed[-1][2] == "marshal: reconcile spec-surface drift for 82.3"
    assert vcs.pushed == []


@pytest.mark.parametrize(
    ("re_read", "named"),
    [
        (
            ProcessResult(
                returncode=1,
                stdout="",
                stderr="Traceback (most recent call last):\nRuntimeError: doctor crashed mid-read\n",
            ),
            "doctor crashed mid-read",
        ),
        (
            ProcessResult(returncode=2, stdout="", stderr="usage: python -m pyforge.doctor.sources\nerror: bad\n"),
            "no verdict on stdout",
        ),
        (ProcessError("command timed out after 300.0s"), "timed out"),
    ],
    ids=["exit_1_crash", "exit_2_without_a_verdict", "timeout"],
)
def test_unavailable_reread_after_a_stamp_refuses_with_048(
    tmp_path: Path, monkeypatch, re_read: ProcessResult | ProcessError, named: str
) -> None:
    """Story 115.2: the first read is Doctor's verdict, the re-read after the stamp is not -- the post-stamp
    state is unverified, so it is MRS-DISP-048 naming why, never a quiet success."""
    process = FakeProcess()
    _script_doctor_reads(monkeypatch, _doctor_result((_drift_on(_CORE_SPEC, "src/a.py"),)), re_read)
    vcs = _ReconcileVcs(changed=("src/a.py",))

    outcome = _reconcile(tmp_path, vcs, process)

    assert outcome.refuse is True
    assert outcome.finding is not None and outcome.finding.code == "MRS-DISP-048"
    assert "unverified" in outcome.finding.message and named in outcome.finding.message
    assert len(process.doctor_calls) == 2
    assert len(_calls(process, "spec_surface_check.py")) == 1  # the one stamp before the re-read
    assert vcs.pushed == []


def _doctor_stdout(*rows: dict[str, object]) -> str:
    return json.dumps(list(rows))


def _doctor_row(check: str, spec: str, path: str, **extra: object) -> dict[str, object]:
    """One row as Doctor's ``--json`` prints it, plus any ``extra`` key a later Doctor may add."""
    return {
        "source": "spec-surface",
        "check": check,
        "status": "fail" if check in _DOCTOR_FAIL_CHECKS else "warn",
        "message": f"{spec}: {path} changed but the spec's memlog did not move — reconcile the spec, then "
        f"--write-baseline --spec {spec}",
        "evidence": {"path": path},
        **extra,
    }


def test_rc_2_with_own_path_drift_rows_reaches_the_grouping_and_reconciles(tmp_path: Path, monkeypatch) -> None:
    """Story 115.2 AC4: Doctor exits 2 (``drift`` is a FAIL) with a JSON list -- that is its verdict. Each
    row reaches ``_group_surface_findings`` as a record of ``check``/``message``/``evidence`` (the extra keys
    Doctor prints are ignored), and the own-path drift is reconciled: memlog, scoped stamp, re-read, push."""
    from pyforge.marshal import dispatch_land

    grouped: list[tuple] = []
    real_group = dispatch_land._group_surface_findings

    def spy(rows):
        rows = tuple(rows)
        grouped.append(rows)
        return real_group(rows)

    monkeypatch.setattr(dispatch_land, "_group_surface_findings", spy)
    _script_doctor_reads(
        monkeypatch,
        ProcessResult(
            returncode=2,
            stdout=_doctor_stdout(
                _doctor_row("drift", _CORE_SPEC, "src/a.py", unevaluable=False),
                _doctor_row("drift-presumed", _CORE_SPEC, "src/b.py"),
            ),
            stderr="",
        ),
        ProcessResult(returncode=0, stdout="[]", stderr=""),
    )
    process = FakeProcess()
    vcs = _ReconcileVcs(changed=("src/a.py", "src/b.py"))

    outcome = _reconcile(tmp_path, vcs, process)

    assert outcome.refuse is False
    assert outcome.finding is not None and outcome.finding.code == "MRS-DISP-047"
    assert "src/a.py" in outcome.finding.message and "src/b.py" in outcome.finding.message
    first_read = grouped[0]
    assert all(isinstance(row, SurfaceRow) for row in first_read)
    assert [(row.check, row.evidence["path"]) for row in first_read] == [
        ("drift", "src/a.py"),
        ("drift-presumed", "src/b.py"),
    ]
    assert grouped[1] == ()  # the re-read after the stamp: Doctor's clean verdict
    assert [_spec_args(tokens) for tokens in _calls(process, "spec_surface_check.py")] == [[_CORE_SPEC]]
    assert len(_calls(process, "memlog.py")) == 1
    assert vcs.pushed == [_BRANCH]


def test_rc_2_with_a_foreign_drift_row_refuses_with_048(tmp_path: Path, monkeypatch) -> None:
    """Story 115.2 AC4: an exit-2 verdict whose spec also drifts on a path the branch did not touch is
    foreign drift -- refused (MRS-DISP-048) naming that path, nothing appended, stamped or pushed."""
    _script_doctor_reads(
        monkeypatch,
        ProcessResult(
            returncode=2,
            stdout=_doctor_stdout(
                _doctor_row("drift", _STATION_SPEC, "src/mine.py"),
                _doctor_row("drift", _STATION_SPEC, "src/not-mine.py"),
            ),
            stderr="",
        ),
    )
    process = FakeProcess()
    vcs = _ReconcileVcs(changed=("src/mine.py",))

    outcome = _reconcile(tmp_path, vcs, process)

    assert outcome.refuse is True
    assert outcome.finding is not None and outcome.finding.code == "MRS-DISP-048"
    assert "src/not-mine.py" in outcome.finding.message
    assert len(process.doctor_calls) == 1
    assert process.calls == []
    assert vcs.committed == [] and vcs.pushed == []


def test_rc_2_with_empty_stdout_on_the_first_read_is_047_and_no_refusal(tmp_path: Path, monkeypatch) -> None:
    """Story 115.2 AC4: exit 2 with nothing on stdout is argparse refusing, not a verdict -- the first read
    is unavailable, so the landing goes on with a non-blocking MRS-DISP-047 and reconciles nothing."""
    _script_doctor_reads(
        monkeypatch,
        ProcessResult(
            returncode=2,
            stdout="",
            stderr="usage: python -m pyforge.doctor.sources\nerror: argument source: invalid choice: 'spec-surface'\n",
        ),
    )
    process = FakeProcess()
    vcs = _ReconcileVcs(changed=("src/a.py",))

    outcome = _reconcile(tmp_path, vcs, process)

    assert outcome.refuse is False
    assert outcome.finding is not None
    assert outcome.finding.code == "MRS-DISP-047" and outcome.finding.severity == Severity.WARN
    assert "cannot reach the spec-surface verdict" in outcome.finding.message
    assert "invalid choice" in outcome.finding.message
    assert process.calls == []
    assert vcs.committed == [] and vcs.pushed == []


def test_doctor_argv_runs_through_the_landing_process_port_with_the_worktree_as_cwd(
    tmp_path: Path, monkeypatch
) -> None:
    """Story 115.2 AC5: the landing reads the verdict by running Doctor's command through the ProcessPort it
    was handed -- ``[sys.executable, "-c", BOOTSTRAP, "spec-surface", "--json"]``, the worktree as cwd,
    bounded at 300 s -- and the bootstrap runs the worktree's own Doctor command module."""
    process = FakeProcess()
    _install_fake_spec_surface(monkeypatch, (), process=process)
    worktree = tmp_path / "wt"
    worktree.mkdir()

    result, _envelope = execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key="22-4-example",
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        vcs=FakeVcs(merged=False),
        forge=FakeForge(),
        process=process,
    )

    assert result.verdict == DispatchLandingVerdict.LANDED
    assert process.doctor_calls == [([sys.executable, "-c", BOOTSTRAP, "spec-surface", "--json"], worktree, 300.0)]
    assert "/".join(("src", "shared", "packages", "pyforge-doctor", "src")) in BOOTSTRAP.replace("', '", "/")
    assert "runpy.run_module('pyforge.doctor.sources', run_name='__main__', alter_sys=True)" in BOOTSTRAP


def test_a_memlog_the_loop_wrote_is_the_branchs_own_on_a_re_read(tmp_path: Path, monkeypatch) -> None:
    """A spec that governs the memlog the loop just appended drifts on a path `changed` (read once, before
    any commit) never held; it must read as own, not foreign, and be reconciled in a later pass."""
    broad_spec = "pyforge-marshal/spec-broad"
    process = FakeProcess()
    _install_fake_spec_surface(
        monkeypatch,
        (_drift_on(_CORE_SPEC, "src/a.py"), _drift_on(broad_spec, _memlog_rel(_CORE_SPEC))),
        process=process,
        reveal_after={broad_spec: _CORE_SPEC},
    )
    vcs = _ReconcileVcs(changed=("src/a.py",))

    outcome = _reconcile(tmp_path, vcs, process)

    assert outcome.refuse is False
    assert outcome.finding is not None and broad_spec in outcome.finding.message
    assert [_spec_args(tokens) for tokens in _calls(process, "spec_surface_check.py")] == [
        [_CORE_SPEC],
        [broad_spec],
    ]
    assert vcs.pushed == [_BRANCH]


def test_foreign_drift_the_re_read_reveals_refuses_and_pushes_nothing(tmp_path: Path, monkeypatch) -> None:
    """The foreign-drift refusal stays: the station's spec, hidden behind core, also drifts on a path the
    branch did not touch -- refused naming that path, never absorbed into its scoped stamp."""
    process = FakeProcess()
    _install_fake_spec_surface(
        monkeypatch,
        (
            _drift_on(_CORE_SPEC, "src/a.py"),
            _drift_on(_STATION_SPEC, "src/a.py"),
            _drift_on(_STATION_SPEC, "src/not-mine.py"),
        ),
        process=process,
        reveal_after={_STATION_SPEC: _CORE_SPEC},
    )
    vcs = _ReconcileVcs(changed=("src/a.py",))

    outcome = _reconcile(tmp_path, vcs, process)

    assert outcome.refuse is True
    assert outcome.finding is not None and outcome.finding.code == "MRS-DISP-048"
    assert "src/not-mine.py" in outcome.finding.message
    assert len(_calls(process, "spec_surface_check.py")) == 1  # only core was stamped
    # core's stamped baseline was committed before the refusal (nothing left stamped but uncommitted); no push
    assert _committed_paths(vcs) == _pass_commits(_CORE_SPEC)
    assert vcs.pushed == []


def test_a_chain_of_hidden_co_governors_is_reconciled_one_pass_each(tmp_path: Path, monkeypatch) -> None:
    """Three co-governors of one path, each hidden behind the previous: one pass each, bounded by the
    number of specs, one push."""
    specs = ("marshal/one", "marshal/two", "marshal/three")
    process = FakeProcess()
    _install_fake_spec_surface(
        monkeypatch,
        tuple(_drift_on(spec, "src/a.py") for spec in specs),
        process=process,
        reveal_after={specs[1]: specs[0], specs[2]: specs[1]},
    )
    vcs = _ReconcileVcs(changed=("src/a.py",))

    outcome = _reconcile(tmp_path, vcs, process)

    assert outcome.refuse is False
    assert [_spec_args(tokens) for tokens in _calls(process, "spec_surface_check.py")] == [[spec] for spec in specs]
    assert len(_calls(process, "memlog.py")) == 3
    # one baseline commit per pass, each right after that pass's memlog commit; one push. The three Specs share
    # their initiative's memlog, so each pass appends to the one file.
    assert _committed_paths(vcs) == _pass_commits(*specs)
    assert vcs.pushed == [_BRANCH]


def test_reconcile_spec_surface_drift_refuses_foreign_drift(tmp_path: Path, monkeypatch) -> None:
    """A spec's drift names a path this branch did NOT change -- foreign
    drift is refused (MRS-DISP-048) naming the foreign path, never absorbed
    into a scoped stamp, and nothing is committed or pushed."""
    findings = (
        _SurfaceFinding(
            "drift",
            "--write-baseline --spec pyforge-marshal/spec-shared",
            "src/mine.py",
        ),
        _SurfaceFinding(
            "drift",
            "--write-baseline --spec pyforge-marshal/spec-shared",
            "src/not-mine.py",
        ),
    )
    _install_fake_spec_surface(monkeypatch, findings)
    worktree = tmp_path / "wt"
    worktree.mkdir()
    vcs = _ReconcileVcs(changed=("src/mine.py",))
    process = FakeProcess()
    outcome = _reconcile_spec_surface_drift(
        git_repo_root=tmp_path,
        worktree=worktree,
        head_branch="dispatch/pyforge-marshal/53.2",
        key=normalize("53-2-example"),
        run_id=None,
        vcs=vcs,
        process=process,
    )
    assert outcome.refuse is True
    assert outcome.finding is not None
    assert outcome.finding.code == "MRS-DISP-048"
    assert "src/not-mine.py" in outcome.finding.message
    assert process.calls == []
    assert vcs.committed == []


def test_reconcile_spec_surface_drift_reconciles_own_paths_when_foreign_drift_refuses_is_false(
    tmp_path: Path, monkeypatch
) -> None:
    """Story 85.5: foreign drift on the same spec does not block memlog/stamp of the fix turn's own paths."""
    spec = "pyforge-marshal/spec-alpha"
    findings = (
        _SurfaceFinding("drift", f"--write-baseline --spec {spec}", "src/mine.py"),
        _SurfaceFinding("drift", f"--write-baseline --spec {spec}", "src/not-mine.py"),
    )
    process = FakeProcess()
    _install_fake_spec_surface(monkeypatch, findings, process=process)
    worktree = tmp_path / "wt"
    worktree.mkdir()
    vcs = _ReconcileVcs(changed=("src/mine.py",))
    outcome = _reconcile_spec_surface_drift(
        git_repo_root=tmp_path,
        worktree=worktree,
        head_branch=_BRANCH,
        key=normalize("85-5-example"),
        run_id="run-85-5",
        vcs=vcs,
        process=process,
        own_changed_paths=frozenset({"src/mine.py"}),
        push_when_done=False,
        foreign_drift_refuses=False,
    )
    assert outcome.refuse is False
    assert outcome.finding is not None
    assert len(_calls(process, "memlog.py")) == 1
    assert _spec_args(_calls(process, "spec_surface_check.py")[0]) == [spec]
    assert vcs.pushed == []


def test_reconcile_spec_surface_drift_refuses_when_memlog_append_exits_nonzero(tmp_path: Path, monkeypatch) -> None:
    """The memlog append subprocess runs but refuses (locked file, missing
    frontmatter, ...) -- refused (MRS-DISP-048), never silently skipped,
    nothing stamped or committed."""
    findings = (
        _SurfaceFinding(
            "drift",
            "--write-baseline --spec pyforge-marshal/spec-alpha",
            "src/a.py",
        ),
    )
    _install_fake_spec_surface(monkeypatch, findings)
    worktree = tmp_path / "wt"
    worktree.mkdir()
    vcs = _ReconcileVcs(changed=("src/a.py",))

    class _RefusingProcess:
        def __init__(self) -> None:
            self.calls: list[tuple[list[str], Path]] = []
            self.doctor_calls: list[tuple[list[str], Path, float | None]] = []

        def run(self, tokens, *, cwd: Path, timeout_s: float | None = None):
            doctor = _doctor_answer(self.doctor_calls, tokens, cwd, timeout_s)
            if doctor is not None:
                return doctor
            self.calls.append((list(tokens), cwd))
            return ProcessResult(returncode=1, stdout="", stderr="memlog locked")

    process = _RefusingProcess()
    outcome = _reconcile_spec_surface_drift(
        git_repo_root=tmp_path,
        worktree=worktree,
        head_branch="dispatch/pyforge-marshal/53.2",
        key=normalize("53-2-example"),
        run_id=None,
        vcs=vcs,
        process=process,
    )
    assert outcome.refuse is True
    assert outcome.finding is not None
    assert outcome.finding.code == "MRS-DISP-048"
    assert "spec-alpha" in outcome.finding.message
    assert vcs.committed == []


def test_reconcile_spec_surface_drift_refuses_a_key_that_names_no_initiative(tmp_path: Path, monkeypatch) -> None:
    """Doctor Story 83.4: a Spec is keyed ``<initiative>/<slug>`` and its memlog is its initiative's. A key whose first
    part is no initiative has no memlog to append to: refused (MRS-DISP-048) naming the key, before any append, stamp
    or commit -- never a path composed from it."""
    findings = (
        _SurfaceFinding(
            "drift",
            "--write-baseline --spec nowhere/spec-alpha",
            "src/a.py",
        ),
    )
    process = FakeProcess()
    _install_fake_spec_surface(monkeypatch, findings, process=process)
    worktree = tmp_path / "wt"
    worktree.mkdir()
    vcs = _ReconcileVcs(changed=("src/a.py",))

    outcome = _reconcile_spec_surface_drift(
        git_repo_root=tmp_path,
        worktree=worktree,
        head_branch="dispatch/pyforge-marshal/83.4",
        key=normalize("83-4-example"),
        run_id=None,
        vcs=vcs,
        process=process,
    )

    assert outcome.refuse is True
    assert outcome.finding is not None and outcome.finding.code == "MRS-DISP-048"
    assert "nowhere/spec-alpha" in outcome.finding.message
    assert process.calls == []
    assert vcs.committed == [] and vcs.pushed == []


def test_reconcile_spec_surface_drift_refuses_when_memlog_process_errors(tmp_path: Path, monkeypatch) -> None:
    """The memlog append subprocess fails to even launch -- refused
    (MRS-DISP-048), same as a non-zero exit."""
    findings = (
        _SurfaceFinding(
            "drift",
            "--write-baseline --spec pyforge-marshal/spec-alpha",
            "src/a.py",
        ),
    )
    _install_fake_spec_surface(monkeypatch, findings)
    worktree = tmp_path / "wt"
    worktree.mkdir()
    vcs = _ReconcileVcs(changed=("src/a.py",))
    outcome = _reconcile_spec_surface_drift(
        git_repo_root=tmp_path,
        worktree=worktree,
        head_branch="dispatch/pyforge-marshal/53.2",
        key=normalize("53-2-example"),
        run_id=None,
        vcs=vcs,
        process=_RaisingReconcileProcess(),
    )
    assert outcome.refuse is True
    assert outcome.finding is not None
    assert outcome.finding.code == "MRS-DISP-048"
    assert vcs.committed == []


def test_reconcile_spec_surface_drift_refuses_when_per_spec_commit_fails(tmp_path: Path, monkeypatch) -> None:
    """Story 53.2 review (V2): the per-spec memlog commit (inside the
    B4/E2 loop) raising ``VcsCommandError`` refuses the landing
    (MRS-DISP-048) naming the spec, rather than proceeding to the stamp
    step with an uncommitted memlog edit left behind."""
    findings = (
        _SurfaceFinding(
            "drift",
            "--write-baseline --spec pyforge-marshal/spec-alpha",
            "src/a.py",
        ),
    )
    _install_fake_spec_surface(monkeypatch, findings)
    worktree = tmp_path / "wt"
    worktree.mkdir()

    class _CommitFailsVcs(_ReconcileVcs):
        def commit_paths(self, worktree: Path, paths: tuple[Path, ...], message: Redacted) -> str:
            raise VcsCommandError("commit rejected")

    vcs = _CommitFailsVcs(changed=("src/a.py",))
    process = FakeProcess()
    outcome = _reconcile_spec_surface_drift(
        git_repo_root=tmp_path,
        worktree=worktree,
        head_branch="dispatch/pyforge-marshal/53.2",
        key=normalize("53-2-example"),
        run_id=None,
        vcs=vcs,
        process=process,
    )
    assert outcome.refuse is True
    assert outcome.finding is not None
    assert outcome.finding.code == "MRS-DISP-048"
    assert "spec-alpha" in outcome.finding.message
    stamp_calls = [c for c in process.calls if "spec_surface_check.py" in c[0][1]]
    assert stamp_calls == []
    assert vcs.pushed == []


def test_reconcile_spec_surface_drift_refuses_when_stamp_subprocess_exits_nonzero(tmp_path: Path, monkeypatch) -> None:
    """Story 53.2 review (V2): a non-zero exit from the scoped
    ``spec_surface_check.py --write-baseline`` stamp refuses the landing
    (MRS-DISP-048), after the per-spec memlog append/commit already
    succeeded."""
    findings = (
        _SurfaceFinding(
            "drift",
            "--write-baseline --spec pyforge-marshal/spec-alpha",
            "src/a.py",
        ),
    )
    _install_fake_spec_surface(monkeypatch, findings)
    worktree = tmp_path / "wt"
    worktree.mkdir()
    vcs = _ReconcileVcs(changed=("src/a.py",))

    class _StampRefusingProcess:
        def __init__(self) -> None:
            self.calls: list[tuple[list[str], Path]] = []
            self.doctor_calls: list[tuple[list[str], Path, float | None]] = []

        def run(self, tokens, *, cwd: Path, timeout_s: float | None = None):
            doctor = _doctor_answer(self.doctor_calls, tokens, cwd, timeout_s)
            if doctor is not None:
                return doctor
            self.calls.append((list(tokens), cwd))
            if "spec_surface_check.py" in tokens[1]:
                return ProcessResult(returncode=1, stdout="", stderr="baseline stamp refused")
            return ProcessResult(returncode=0, stdout="", stderr="")

    process = _StampRefusingProcess()
    outcome = _reconcile_spec_surface_drift(
        git_repo_root=tmp_path,
        worktree=worktree,
        head_branch="dispatch/pyforge-marshal/53.2",
        key=normalize("53-2-example"),
        run_id=None,
        vcs=vcs,
        process=process,
    )
    assert outcome.refuse is True
    assert outcome.finding is not None
    assert outcome.finding.code == "MRS-DISP-048"
    assert "baseline stamp refused" in outcome.finding.message
    assert vcs.pushed == []


def test_reconcile_spec_surface_drift_refuses_when_final_push_fails(tmp_path: Path, monkeypatch) -> None:
    """Story 53.2 review (V2): the final baseline-stamp commit succeeds
    but the push to ``head_branch`` raises ``VcsCommandError`` -- refused
    (MRS-DISP-048), never treated as a landed reconcile."""
    findings = (
        _SurfaceFinding(
            "drift",
            "--write-baseline --spec pyforge-marshal/spec-alpha",
            "src/a.py",
        ),
    )
    process = FakeProcess()
    _install_fake_spec_surface(monkeypatch, findings, process=process)
    worktree = tmp_path / "wt"
    worktree.mkdir()

    class _PushFailsVcs(_ReconcileVcs):
        def push(self, repo_root: Path, branch: str) -> None:
            raise VcsCommandError("push rejected")

    vcs = _PushFailsVcs(changed=("src/a.py",))
    outcome = _reconcile_spec_surface_drift(
        git_repo_root=tmp_path,
        worktree=worktree,
        head_branch="dispatch/pyforge-marshal/53.2",
        key=normalize("53-2-example"),
        run_id=None,
        vcs=vcs,
        process=process,
    )
    assert outcome.refuse is True
    assert outcome.finding is not None
    assert outcome.finding.code == "MRS-DISP-048"
    assert "cannot commit/push" in outcome.finding.message
    assert vcs.pushed == []


def test_execute_dispatch_land_refuses_when_resolve_ref_fails_after_reconcile_push(tmp_path: Path, monkeypatch) -> None:
    """Story 53.2 review (V2): the reconcile committed and pushed onto
    ``head_branch`` (a non-refusing MRS-DISP-047), but re-resolving the
    branch's tip afterward raises ``VcsCommandError`` -- refused
    (MRS-DISP-048) rather than merging on a stale, pre-reconcile sha."""
    process = FakeProcess()
    _install_fake_spec_surface(
        monkeypatch,
        (
            _SurfaceFinding(
                "drift",
                "--write-baseline --spec pyforge-marshal/spec-alpha",
                "src/a.py",
            ),
        ),
        process=process,
    )
    worktree = tmp_path / "wt"
    worktree.mkdir()

    class _ResolveFailsAfterPushVcs(_ReconcileVcs):
        def resolve_ref(self, repo_root: Path, ref: str) -> str:
            self._resolve_calls += 1
            if self._resolve_calls == 1:
                return "pre-reconcile-sha"
            raise VcsCommandError("cannot resolve ref")

    vcs = _ResolveFailsAfterPushVcs(merged=False, changed=("src/a.py",))
    forge = _RecordingForge()
    result, envelope = execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key="22-4-example",
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        vcs=vcs,
        forge=forge,
        process=process,
    )
    assert result.verdict == DispatchLandingVerdict.REFUSED
    findings_048 = [f for f in envelope.findings if f.code == "MRS-DISP-048"]
    assert len(findings_048) == 1
    assert "cannot resolve" in findings_048[0].message
    assert forge.merge_calls == []


def test_reconcile_spec_surface_drift_degrades_when_doctor_unreachable(tmp_path: Path) -> None:
    """Doctor's command prints no verdict at all (nothing scripted: the
    fake answers with empty stdout) -- the exact path a real dispatch
    worktree never hits (always a full checkout with doctor's own source
    tree in place), but it must degrade to a non-blocking MRS-DISP-047
    rather than refuse the landing on an environment gap this story is not
    scoped to fix."""
    worktree = tmp_path / "wt"
    worktree.mkdir()
    outcome = _reconcile_spec_surface_drift(
        git_repo_root=tmp_path,
        worktree=worktree,
        head_branch="dispatch/pyforge-marshal/53.2",
        key=normalize("53-2-example"),
        run_id=None,
        vcs=_ReconcileVcs(changed=()),
        process=FakeProcess(),
    )
    assert outcome.refuse is False
    assert outcome.finding is not None
    assert outcome.finding.code == "MRS-DISP-047"


def test_execute_dispatch_land_reconciles_own_drift_before_merging(tmp_path: Path, monkeypatch) -> None:
    """End-to-end: a landing whose branch left drift on its OWN governed
    files reconciles it before ``forge.merge_pr`` -- and the sha handed to
    ``forge.merge_pr`` (and reported in the envelope) is the POST-reconcile
    tip, not the sha resolved before the reconcile commit was pushed onto
    the branch."""
    process = FakeProcess()
    _install_fake_spec_surface(
        monkeypatch,
        (
            _SurfaceFinding(
                "drift",
                "--write-baseline --spec pyforge-marshal/spec-alpha",
                "src/a.py",
            ),
        ),
        process=process,
    )
    worktree = tmp_path / "wt"
    worktree.mkdir()
    vcs = _ReconcileVcs(merged=False, changed=("src/a.py",))
    forge = _RecordingForge()
    result, envelope = execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key="22-4-example",
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        vcs=vcs,
        forge=forge,
        process=process,
    )
    assert result.verdict == DispatchLandingVerdict.LANDED
    findings_047 = [f for f in envelope.findings if f.code == "MRS-DISP-047"]
    assert len(findings_047) == 1
    assert "spec-alpha" in findings_047[0].message
    assert forge.merge_calls == ["post-reconcile-sha"]
    assert envelope.data["head_sha"] == "post-reconcile-sha"
    # Story 53.2 review (B4/E2): one per-spec memlog commit plus the
    # final baseline-stamp commit -- two commits for this single-spec
    # fixture, not one batched commit.
    assert len(vcs.committed) == 2
    assert vcs.pushed.count("dispatch/pyforge-marshal/22.4") == 2


def test_execute_dispatch_land_reconciles_both_co_governors_before_merging(tmp_path: Path, monkeypatch) -> None:
    """Story 82.3: a branch whose station-`src/` edit drifts both `spec-pyforge-core` and the station's own
    spec lands only after BOTH specs have a memlog entry and a scoped stamp."""
    process = FakeProcess()
    _install_fake_spec_surface(
        monkeypatch,
        (_drift_on(_CORE_SPEC, "src/a.py"), _drift_on(_STATION_SPEC, "src/a.py")),
        process=process,
        reveal_after={_STATION_SPEC: _CORE_SPEC},
    )
    worktree = tmp_path / "wt"
    worktree.mkdir()
    forge = _RecordingForge()
    stamps_before_merge: list[list[str]] = []
    real_merge = forge.merge_pr

    def merge_pr(*args, **kwargs):
        stamps_before_merge.extend(_calls(process, "spec_surface_check.py"))
        return real_merge(*args, **kwargs)

    forge.merge_pr = merge_pr
    result, envelope = execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key="22-4-example",
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        vcs=_ReconcileVcs(merged=False, changed=("src/a.py",)),
        forge=forge,
        process=process,
    )

    assert result.verdict == DispatchLandingVerdict.LANDED
    assert [_spec_args(tokens) for tokens in stamps_before_merge] == [[_CORE_SPEC], [_STATION_SPEC]]
    findings_047 = [f for f in envelope.findings if f.code == "MRS-DISP-047"]
    assert len(findings_047) == 1
    assert _CORE_SPEC in findings_047[0].message and _STATION_SPEC in findings_047[0].message


def test_execute_dispatch_land_refuses_own_drift_that_survives_the_stamp(tmp_path: Path, monkeypatch) -> None:
    """Story 82.3: own-path drift the verdict still names after its spec's stamp refuses the landing
    (MRS-DISP-048) and never reaches `forge.merge_pr`."""
    process = FakeProcess()
    _install_fake_spec_surface(monkeypatch, (_drift_on(_CORE_SPEC, "src/a.py"),), process=process, settles=False)
    worktree = tmp_path / "wt"
    worktree.mkdir()
    forge = _RecordingForge()
    result, envelope = execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key="22-4-example",
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        vcs=_ReconcileVcs(merged=False, changed=("src/a.py",)),
        forge=forge,
        process=process,
    )

    assert result.verdict == DispatchLandingVerdict.REFUSED
    assert [f.code for f in envelope.findings if f.code == "MRS-DISP-048"] == ["MRS-DISP-048"]
    assert forge.merge_calls == []
    assert len(_calls(process, "memlog.py")) == 1


def test_execute_dispatch_land_refuses_on_foreign_spec_surface_drift(tmp_path: Path, monkeypatch) -> None:
    """End-to-end: foreign drift on a shared spec refuses the landing
    (MRS-DISP-048) and never reaches ``forge.merge_pr``."""
    _install_fake_spec_surface(
        monkeypatch,
        (
            _SurfaceFinding(
                "drift",
                "--write-baseline --spec pyforge-marshal/spec-shared",
                "src/mine.py",
            ),
            _SurfaceFinding(
                "drift",
                "--write-baseline --spec pyforge-marshal/spec-shared",
                "src/not-mine.py",
            ),
        ),
    )
    worktree = tmp_path / "wt"
    worktree.mkdir()
    vcs = _ReconcileVcs(merged=False, changed=("src/mine.py",))
    process = FakeProcess()
    forge = _RecordingForge()
    result, envelope = execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key="22-4-example",
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        vcs=vcs,
        forge=forge,
        process=process,
    )
    assert result.verdict == DispatchLandingVerdict.REFUSED
    findings_048 = [f for f in envelope.findings if f.code == "MRS-DISP-048"]
    assert len(findings_048) == 1
    assert "src/not-mine.py" in findings_048[0].message
    assert forge.merge_calls == []
    assert vcs.committed == []


def test_execute_dispatch_land_refuses_unverified(tmp_path: Path) -> None:
    worktree = tmp_path / "wt"
    worktree.mkdir()
    result, envelope = execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key="22-4-example",
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.REFUSED,
        vcs=FakeVcs(),
        forge=FakeForge(),
        process=FakeProcess(),
    )
    assert result.verdict == DispatchLandingVerdict.SKIPPED_UNVERIFIED
    assert any(f.code == "MRS-DISP-014" for f in envelope.findings)


def test_execute_dispatch_land_refuses_unknown_merge_conflicts(tmp_path: Path) -> None:
    worktree = tmp_path / "wt"
    worktree.mkdir()
    vcs = FakeVcs(
        merged=False,
        conflict_paths=("recipes/foo/recipe.yaml",),
    )
    result, envelope = execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key="28-20-example",
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        vcs=vcs,
        forge=BrokenForge(),
        process=FakeProcess(),
    )
    assert result.verdict == DispatchLandingVerdict.REFUSED
    disp038 = [f for f in envelope.findings if f.code == "MRS-DISP-038"]
    assert len(disp038) == 1
    assert "recipes/foo/recipe.yaml" in disp038[0].message
    assert result.pr_number == 42
    effective, _ = policy.compose(project_slug="pyforge-marshal", project={}, flags={})
    expected_subject = render_merge_subject(
        normalize("28-20-example"), effective.merge_subject_template.value, "pyforge-marshal"
    )
    assert result.subject == expected_subject
    assert result.marshal_native is True


def test_execute_dispatch_land_refused_result_keeps_pr_facts_when_heal_fails(
    tmp_path: Path,
) -> None:
    """Story 51.2: when the forge merge fails and the heal attempt neither
    finds an escalated (non-mechanical) conflict path nor manages to heal
    (``heal.healed=False``, ``heal.escalated_paths=()`` -- no ledger-only
    conflicts to union and no stale-GitHub-state to locally advance past),
    the REFUSED result must still carry ``pr_number``/``subject``/
    ``marshal_native=True`` -- not the dataclass's ``None``/``False``
    defaults."""
    worktree = tmp_path / "wt"
    worktree.mkdir()
    result, envelope = execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key="28-20-example",
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        vcs=FakeVcs(merged=False),
        forge=BrokenForge(),
        process=FakeProcess(),
    )
    assert result.verdict == DispatchLandingVerdict.REFUSED
    assert result.pr_number == 42
    effective, _ = policy.compose(project_slug="pyforge-marshal", project={}, flags={})
    expected_subject = render_merge_subject(
        normalize("28-20-example"), effective.merge_subject_template.value, "pyforge-marshal"
    )
    assert result.subject == expected_subject
    assert result.marshal_native is True
    assert any(f.code == "MRS-DISP-020" for f in envelope.findings)


# Marshal Story 139.6: no sprint ledger is left to union; the heal cases below need one mechanical conflict and take
# the station's deferred-work ledger, in its initiative folder, where each side appends whole entries.
_DW_LEDGER_REL = (initiative_dir(Path(), "pyforge-marshal") / "deferred-work-ledger.md").as_posix()


def _ledger_yaml(*pairs: tuple[str, str]) -> str:
    return "".join(f"### DW-{key}: {status}\n" for key, status in pairs)


class HealCapableVcs(FakeVcs):
    def __init__(
        self,
        *,
        conflict_paths: tuple[str, ...],
        main_ledger: str,
        branch_ledger: str,
    ) -> None:
        super().__init__(merged=False, conflict_paths=conflict_paths)
        self.main_ledger = main_ledger
        self.branch_ledger = branch_ledger
        self.commits: list[tuple[Path, tuple[Path, ...], str]] = []
        self.merges: list[tuple[Path, str, dict[str, str]]] = []
        self.probed: list[str] = []
        self._head_sha = "abc123"

    def merge_tree_conflict_paths(self, repo_root: Path, base: str, branch: str):
        self.probed.append(base)
        return super().merge_tree_conflict_paths(repo_root, base, branch)

    def merge_base(self, repo_root: Path, a: str, b: str) -> str:
        return "base000"

    def file_text_at_ref(self, repo_root: Path, ref: str, path: str):
        if path == _DW_LEDGER_REL:
            if ref == "base000":
                return ""
            if ref == "refs/remotes/origin/main":
                return self.main_ledger
            return self.branch_ledger
        return None

    def commit_paths(self, repo_root: Path, paths: tuple[Path, ...], message: Redacted):
        self.commits.append((repo_root, paths, message.text))
        self._head_sha = "healed222"
        return self._head_sha

    def merge_ref_resolving(self, worktree_path: Path, ref: VcsRef, *, resolutions, message: Redacted) -> str:
        self.merges.append((worktree_path, ref.value, dict(resolutions)))
        for rel, text in resolutions.items():
            (worktree_path / rel).parent.mkdir(parents=True, exist_ok=True)
            (worktree_path / rel).write_text(text, encoding="utf-8")
        self._head_sha = "healed222"
        return self._head_sha

    def resolve_ref(self, repo_root: Path, ref: str) -> str:
        return self._head_sha


class HealRetryForge(BrokenForge):
    def __init__(self) -> None:
        self.merge_calls = 0

    def merge_pr(self, repo, number, strategy, *, expected_head_sha, delete_branch, subject):
        self.merge_calls += 1
        if self.merge_calls == 1:
            raise ForgeCommandError("pull request is not mergeable")


class DirtyHealVcs(FakeVcs):
    def __init__(self) -> None:
        super().__init__(merged=False, conflict_paths=())
        self.merged: list[tuple[str, str, str]] = []
        self.deleted: list[str] = []

    def merge_branch(self, repo_root: Path, branch: str, *, into: str, subject: str) -> str:
        self.merged.append((branch, into, subject))
        return "localmerge999"

    def delete_branch(self, repo_root: Path, branch: str, *, force: bool = False) -> None:
        self.deleted.append(branch)


class DirtyHealForge(BrokenForge):
    def __init__(self) -> None:
        super().__init__()
        self.closed: list[int] = []

    def pr_merge_state(self, repo, number: int) -> str:
        return "DIRTY"

    def close_pr(self, repo, number: int) -> None:
        self.closed.append(number)


def test_execute_dispatch_land_advances_main_when_merge_tree_clean_and_github_dirty(
    tmp_path: Path,
) -> None:
    worktree = tmp_path / "wt"
    worktree.mkdir()
    vcs = DirtyHealVcs()
    forge = DirtyHealForge()
    result, envelope = execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key="28-20-example",
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        vcs=vcs,
        forge=forge,
        process=FakeProcess(),
    )
    assert result.verdict == DispatchLandingVerdict.LANDED
    assert envelope.data.get("local_main_advance") is True
    assert vcs.merged == [("refs/heads/dispatch/pyforge-marshal/28.20", "main", result.subject)]
    assert "main" in vcs.pushed
    assert forge.closed == [42]


def test_execute_dispatch_land_heals_ledger_only_conflict(tmp_path: Path) -> None:
    worktree = tmp_path / "wt"
    worktree.mkdir()
    ledger_rel = _DW_LEDGER_REL
    vcs = HealCapableVcs(
        conflict_paths=(ledger_rel,),
        main_ledger=_ledger_yaml(("28-19-x", "done")),
        branch_ledger=_ledger_yaml(("28-20-y", "backlog")),
    )
    forge = HealRetryForge()
    result, envelope = execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key="28-20-example",
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        vcs=vcs,
        forge=forge,
        process=FakeProcess(),
    )
    assert result.verdict == DispatchLandingVerdict.LANDED
    assert envelope.data.get("ledger_union_heal") is True
    assert forge.merge_calls == 2
    # Story 59.1 (CAP-269): probed and merged against the fetched full refname, as a merge.
    assert vcs.probed == ["refs/remotes/origin/main"]
    assert vcs.commits == []
    assert [(wt, ref) for wt, ref, _ in vcs.merges] == [(worktree, "refs/remotes/origin/main")]
    written = (worktree / ledger_rel).read_text(encoding="utf-8")
    assert "28-19-x: done" in written
    assert "28-20-y: backlog" in written


_MEMLOG_REL = "/".join(
    ("_bmad-output", "projects", "pyforge-marshal", "planning-artifacts", "specs", "spec-pyforge-marshal", ".memlog.md")
)


def _memlog_text(*entries: str, updated: str) -> str:
    return "---\ntopic: Marshal\nupdated: " + updated + "\n---\n\n" + "\n".join(entries) + "\n"


class _MemlogHealVcs(HealCapableVcs):
    """Story 78.1: a memlog conflicts beside the ledger; the merge base has one entry, `main` a
    second and the branch a third, each restamped."""

    def file_text_at_ref(self, repo_root: Path, ref: str, path: str):
        if path != _MEMLOG_REL:
            return super().file_text_at_ref(repo_root, ref, path)
        if ref == "base000":
            return _memlog_text("- (event) a", updated="2026-09-30T10:00")
        if ref == "refs/remotes/origin/main":
            return _memlog_text("- (event) a", "- (event) from main", updated="2026-09-30T12:00")
        return _memlog_text("- (event) a", "- (event) from branch", updated="2026-09-30T11:00")


def test_execute_dispatch_land_records_the_healed_memlog_paths(tmp_path: Path) -> None:
    """Story 78.1 (CAP-283): a landing whose conflicts are a ledger and a memlog heals both in the
    one merge, and its record names the memlog beside `ledger_union_heal`."""
    worktree = tmp_path / "wt"
    worktree.mkdir()
    ledger_rel = _DW_LEDGER_REL
    vcs = _MemlogHealVcs(
        conflict_paths=(ledger_rel, _MEMLOG_REL),
        main_ledger=_ledger_yaml(("28-19-x", "done")),
        branch_ledger=_ledger_yaml(("28-20-y", "backlog")),
    )
    forge = HealRetryForge()
    result, envelope = execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key="28-20-example",
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        vcs=vcs,
        forge=forge,
        process=FakeProcess(),
    )
    assert result.verdict == DispatchLandingVerdict.LANDED
    assert envelope.data.get("ledger_union_heal") is True
    assert envelope.data.get("memlog_union_heal") == [_MEMLOG_REL]
    assert forge.merge_calls == 2
    assert [(ref, sorted(res)) for _, ref, res in vcs.merges] == [
        ("refs/remotes/origin/main", sorted([ledger_rel, _MEMLOG_REL]))
    ]
    assert (worktree / _MEMLOG_REL).read_text(encoding="utf-8") == _memlog_text(
        "- (event) a", "- (event) from main", "- (event) from branch", updated="2026-09-30T12:00"
    )


def test_execute_dispatch_land_records_no_memlog_paths_for_a_ledger_only_heal(tmp_path: Path) -> None:
    worktree = tmp_path / "wt"
    worktree.mkdir()
    ledger_rel = _DW_LEDGER_REL
    vcs = HealCapableVcs(
        conflict_paths=(ledger_rel,),
        main_ledger=_ledger_yaml(("28-19-x", "done")),
        branch_ledger=_ledger_yaml(("28-20-y", "backlog")),
    )
    _result, envelope = execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key="28-20-example",
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        vcs=vcs,
        forge=HealRetryForge(),
        process=FakeProcess(),
    )
    assert envelope.data.get("ledger_union_heal") is True
    assert "memlog_union_heal" not in envelope.data


class _HealFetchFailsVcs(HealCapableVcs):
    """The landing's first two fetches (the ALREADY_LANDED read's, Story 72.1, then the 51.1 preview
    gate's) succeed; the heal's fetch fails."""

    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        self.fetches = 0

    def fetch(self, repo_root: Path, remote: str, ref: str) -> None:
        self.fetches += 1
        if self.fetches > 2:
            raise VcsCommandError("could not read from remote repository")


def test_execute_dispatch_land_skips_the_heal_when_its_fetch_fails(tmp_path: Path) -> None:
    """Story 59.1 (CAP-269): the heal never measures against a ref it could not refresh -- the
    landing refuses with MRS-DISP-020 as it would have without a heal."""
    worktree = tmp_path / "wt"
    worktree.mkdir()
    ledger_rel = _DW_LEDGER_REL
    vcs = _HealFetchFailsVcs(
        conflict_paths=(ledger_rel,),
        main_ledger=_ledger_yaml(("28-19-x", "done")),
        branch_ledger=_ledger_yaml(("28-20-y", "backlog")),
    )
    forge = HealRetryForge()
    result, envelope = execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key="28-20-example",
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        vcs=vcs,
        forge=forge,
        process=FakeProcess(),
    )
    assert result.verdict == DispatchLandingVerdict.REFUSED
    refusal = [f for f in envelope.findings if f.code == "MRS-DISP-020"]
    assert refusal and "heal skipped: could not fetch origin/main" in refusal[0].message
    assert vcs.fetches == 3
    assert vcs.probed == [] and vcs.merges == []
    assert forge.merge_calls == 1


def test_execute_dispatch_land_skips_when_already_on_main(tmp_path: Path) -> None:
    worktree = tmp_path / "wt"
    worktree.mkdir()
    result, envelope = execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key="22-4-example",
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        vcs=FakeVcs(merged=True),
        forge=FakeForge(),
        process=FakeProcess(),
    )
    assert result.verdict == DispatchLandingVerdict.ALREADY_LANDED
    assert envelope.data.get("already_landed") is True


class _CreatePrSpyForge(FakeForge):
    def __init__(self) -> None:
        super().__init__()
        self.created: list[str] = []

    def create_pr(self, repo, base, head_branch, title, body, *, draft: bool = False):
        self.created.append(head_branch)
        return super().create_pr(repo, base, head_branch, title, body, draft=draft)


def _land_example(tmp_path: Path, vcs: FakeVcs, forge: FakeForge | None = None):
    from ticket_dispatch_fixture import copy_store_into_worktree, seed_ticket

    worktree = tmp_path / "wt"
    worktree.mkdir()
    seed_ticket(tmp_path, "pyforge-marshal", "22-4-example", status="built")
    copy_store_into_worktree(tmp_path, worktree)
    return execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key="22-4-example",
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        vcs=vcs,
        forge=forge if forge is not None else FakeForge(),
        process=FakeProcess(),
    )


def test_execute_dispatch_land_answers_already_landed_from_origin_main_while_local_main_lags(tmp_path: Path) -> None:
    """Story 72.1 (CAP-280): a story merged on GitHub reads landed from `origin/main`, after a fetch,
    though local `main` (the primary checkout, not yet fast-forwarded) lacks the merge -- no push, no PR."""
    vcs = FakeVcs(merged_at=frozenset({ORIGIN_MAIN}))
    forge = _CreatePrSpyForge()

    result, envelope = _land_example(tmp_path, vcs, forge)

    assert result.verdict == DispatchLandingVerdict.ALREADY_LANDED
    assert envelope.data.get("already_landed") is True
    assert vcs.pushed == []
    assert forge.created == []
    assert vcs.calls.index(("fetch", "origin", "main")) < vcs.calls.index(("commit_subjects", ORIGIN_MAIN))
    assert ("commit_subjects", local_branch_ref("main")) not in vcs.calls


def test_execute_dispatch_land_does_not_read_a_merge_only_local_main_carries_as_landed(tmp_path: Path) -> None:
    """The reverse: a merge at `refs/heads/main` alone is no merge on `origin/main`, so the landing proceeds."""
    vcs = FakeVcs(merged_at=frozenset({local_branch_ref("main")}))

    result, envelope = _land_example(tmp_path, vcs)

    assert result.verdict == DispatchLandingVerdict.LANDED
    assert envelope.data.get("already_landed") is not True
    assert vcs.pushed == ["dispatch/pyforge-marshal/22.4"]


def test_execute_dispatch_land_still_reads_origin_main_when_its_fetch_fails(tmp_path: Path) -> None:
    vcs = FakeVcs(merged_at=frozenset({ORIGIN_MAIN}), fetch_fails=True)

    result, _envelope = _land_example(tmp_path, vcs)

    assert result.verdict == DispatchLandingVerdict.ALREADY_LANDED
    assert ("fetch", "origin", "main") in vcs.calls
    assert ("commit_subjects", ORIGIN_MAIN) in vcs.calls
    assert vcs.pushed == []


def test_execute_dispatch_land_refuses_naming_origin_main_when_its_history_is_unreadable(tmp_path: Path) -> None:
    # Local `main` carries the merge: an unreadable `origin/main` is neither landed nor read from local.
    vcs = FakeVcs(merged_at=frozenset({local_branch_ref("main")}), unreadable_refs=frozenset({ORIGIN_MAIN}))
    forge = _CreatePrSpyForge()

    result, envelope = _land_example(tmp_path, vcs, forge)

    assert result.verdict == DispatchLandingVerdict.REFUSED
    refusal = [finding for finding in envelope.findings if finding.code == "MRS-DISP-016"]
    assert len(refusal) == 1
    assert ORIGIN_MAIN_SHORT in refusal[0].message
    assert "'main' history" not in refusal[0].message
    assert vcs.pushed == []
    assert forge.created == []


# -- Story 73.1 (CAP-281): a follow-up review run is landed by its own head ---------------------------


class _OwnHeadVcs(FakeVcs):
    """``FakeVcs`` plus the ancestry read a follow-up landing makes: the run's own head (``resolve_ref``'s
    ``abc123``) is an ancestor of ``origin/main`` exactly when ``own_head_on_origin_main``. ``merge_base``
    answers the head itself when it is (``git merge-base head origin/main == head``), another commit when
    it is not."""

    def __init__(self, *, own_head_on_origin_main: bool, merge_base_fails: bool = False, **kwargs) -> None:
        super().__init__(**kwargs)
        self.own_head_on_origin_main = own_head_on_origin_main
        self.merge_base_fails = merge_base_fails

    def merge_base(self, repo_root: Path, a: str, b: str) -> str:
        self.calls.append(("merge_base", a, b))
        if self.merge_base_fails:
            raise VcsCommandError("git merge-base failed (test double)")
        return a if self.own_head_on_origin_main else "0ldbase"


class _RecordingProcess(FakeProcess):
    """``FakeProcess`` that the finalize subprocess's argv can be read back from."""

    @property
    def finalize_argv(self) -> list[str]:
        [(tokens, _cwd)] = self.calls
        return tokens


def _land_followup(
    tmp_path: Path,
    vcs: FakeVcs,
    *,
    followup_review: FollowupReview | None,
    forge: FakeForge | None = None,
    process: FakeProcess | None = None,
):
    worktree = tmp_path / "wt"
    worktree.mkdir(exist_ok=True)
    kwargs = {"followup_review": followup_review} if followup_review is not None else {}
    return execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key="22-4-example",
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        vcs=vcs,
        forge=forge if forge is not None else FakeForge(),
        process=process if process is not None else FakeProcess(),
        **kwargs,
    )


def _example_merge_subject() -> str:
    effective, _ = policy.compose(project_slug="pyforge-marshal", project={}, flags={})
    return render_merge_subject(normalize("22-4-example"), effective.merge_subject_template.value, "pyforge-marshal")


def test_a_follow_up_run_merges_its_branch_though_the_stories_first_merge_is_on_origin_main(tmp_path: Path) -> None:
    """The story's merge subject is on `origin/main` (its first landing); the run's own head is not."""
    vcs = _OwnHeadVcs(merged_at=frozenset({ORIGIN_MAIN}), own_head_on_origin_main=False)
    forge = _CreatePrSpyForge()
    process = _RecordingProcess()

    result, envelope = _land_followup(
        tmp_path, vcs, followup_review=FollowupReview(dw_id="DW-FRR-22-4"), forge=forge, process=process
    )

    assert result.verdict == DispatchLandingVerdict.LANDED
    assert envelope.data.get("already_landed") is not True
    assert vcs.pushed == ["dispatch/pyforge-marshal/22.4"]
    assert [ref.value for ref in forge.created] == ["dispatch/pyforge-marshal/22.4"]
    assert result.subject == _example_merge_subject()
    # The run's own head is what is judged -- against the full `origin/main` ref.
    assert ("merge_base", "abc123", ORIGIN_MAIN) in vcs.calls


def test_a_follow_up_run_whose_head_is_on_origin_main_is_already_landed(tmp_path: Path) -> None:
    # The story's key is on NO merge subject here: the head's ancestry alone answers.
    vcs = _OwnHeadVcs(merged=False, own_head_on_origin_main=True)
    forge = _CreatePrSpyForge()
    process = _RecordingProcess()

    result, envelope = _land_followup(
        tmp_path, vcs, followup_review=FollowupReview(dw_id="DW-FRR-22-4"), forge=forge, process=process
    )

    assert result.verdict == DispatchLandingVerdict.ALREADY_LANDED
    assert envelope.data.get("already_landed") is True
    assert vcs.pushed == []
    assert forge.created == []
    assert process.calls == []


def test_a_follow_up_run_is_judged_by_its_head_even_when_the_stories_merge_is_on_origin_main_and_the_head_is_too(
    tmp_path: Path,
) -> None:
    vcs = _OwnHeadVcs(merged_at=frozenset({ORIGIN_MAIN}), own_head_on_origin_main=True)

    result, _envelope = _land_followup(tmp_path, vcs, followup_review=FollowupReview(dw_id=None))

    assert result.verdict == DispatchLandingVerdict.ALREADY_LANDED
    assert vcs.pushed == []


def test_a_follow_up_landing_names_the_row_and_the_merge_subject_to_finalize(tmp_path: Path) -> None:
    process = _RecordingProcess()

    result, _envelope = _land_followup(
        tmp_path,
        _OwnHeadVcs(merged_at=frozenset({ORIGIN_MAIN}), own_head_on_origin_main=False),
        followup_review=FollowupReview(dw_id="DW-FRR-22-4"),
        process=process,
    )

    assert result.verdict == DispatchLandingVerdict.LANDED
    argv = process.finalize_argv
    assert argv[-5:] == [
        str(tmp_path / "wt"),
        "--followup-review-id",
        "DW-FRR-22-4",
        "--landing-subject",
        _example_merge_subject(),
    ]


def test_a_follow_up_landing_with_no_row_passes_finalize_neither_flag(tmp_path: Path) -> None:
    process = _RecordingProcess()

    result, _envelope = _land_followup(
        tmp_path,
        _OwnHeadVcs(merged_at=frozenset({ORIGIN_MAIN}), own_head_on_origin_main=False),
        followup_review=FollowupReview(dw_id=None),
        process=process,
    )

    assert result.verdict == DispatchLandingVerdict.LANDED
    assert process.finalize_argv[-1] == str(tmp_path / "wt")
    assert "--followup-review-id" not in process.finalize_argv
    assert "--landing-subject" not in process.finalize_argv


def test_a_follow_up_landing_refuses_when_it_cannot_read_its_own_ancestry(tmp_path: Path) -> None:
    vcs = _OwnHeadVcs(merged_at=frozenset({ORIGIN_MAIN}), own_head_on_origin_main=False, merge_base_fails=True)
    forge = _CreatePrSpyForge()

    result, envelope = _land_followup(tmp_path, vcs, followup_review=FollowupReview(dw_id="DW-FRR-22-4"), forge=forge)

    assert result.verdict == DispatchLandingVerdict.REFUSED
    [refusal] = [finding for finding in envelope.findings if finding.code == "MRS-DISP-017"]
    assert ORIGIN_MAIN_SHORT in refusal.message
    assert vcs.pushed == []
    assert forge.created == []


def test_a_normal_run_is_still_already_landed_from_the_stories_merge_and_never_reads_ancestry(tmp_path: Path) -> None:
    """The normal run on the very repository the follow-up tests use: judged by the key, as today."""
    vcs = _OwnHeadVcs(merged_at=frozenset({ORIGIN_MAIN}), own_head_on_origin_main=False)

    result, envelope = _land_followup(tmp_path, vcs, followup_review=None)

    assert result.verdict == DispatchLandingVerdict.ALREADY_LANDED
    assert envelope.data.get("already_landed") is True
    assert not any(call[0] == "merge_base" for call in vcs.calls)
    assert vcs.pushed == []


def test_a_normal_landing_hands_finalize_the_same_argv_as_before(tmp_path: Path) -> None:
    process = _RecordingProcess()

    result, envelope = _land_followup(tmp_path, FakeVcs(merged=False), followup_review=None, process=process)

    assert result.verdict == DispatchLandingVerdict.LANDED
    assert process.finalize_argv[1:] == [
        "-m",
        "pyforge.marshal.dispatch_land_finalize",
        "pyforge-marshal",
        "22.4",
        str(tmp_path / "wt"),
    ]
    assert "followup_review" not in envelope.data


# -- Story 22.21 (CAP-275): carry ``DW-FRR-<story>`` on the branch before push ------------------------


_FRR_STORY_KEY = "51-2-the-landing-record"
_FRR_LEDGER_REL = _DW_LEDGER_REL
_FRR_SPEC_REL = "_bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-51-2-the-landing-record.md"
_FRR_SPEC_TEXT = "---\nstatus: built\nfollowup_review_recommended: true\n---\n\nbody\n"
_FRR_ROW_ID = "DW-FRR-51-2"


class _FollowupCarryVcs(_OwnHeadVcs):
    def __init__(self, *, own_head_on_origin_main: bool = False, **kwargs) -> None:
        super().__init__(merged=False, own_head_on_origin_main=own_head_on_origin_main, **kwargs)
        self.ledger_commits: list[tuple[Path, tuple[Path, ...], str]] = []
        self.events: list[str] = []

    def commit_paths(self, worktree: Path, paths: tuple[Path, ...], message: Redacted) -> str:
        self.ledger_commits.append((worktree, paths, message.text))
        self.events.append("commit")
        return "frr-carry-sha"

    def push(self, repo_root: Path, branch: str) -> None:
        super().push(repo_root, branch)
        self.events.append("push")


def _write_frr_branch_fixture(worktree: Path, *, ledger_text: str) -> None:
    spec_path = worktree / _FRR_SPEC_REL
    spec_path.parent.mkdir(parents=True, exist_ok=True)
    spec_path.write_text(_FRR_SPEC_TEXT, encoding="utf-8")
    ledger_path = worktree / _FRR_LEDGER_REL
    ledger_path.parent.mkdir(parents=True, exist_ok=True)
    ledger_path.write_text(ledger_text, encoding="utf-8")


def _land_frr_story(tmp_path: Path, vcs: FakeVcs, *, ledger_text: str = "# deferred\n"):
    worktree = tmp_path / "wt"
    worktree.mkdir(exist_ok=True)
    _write_frr_branch_fixture(worktree, ledger_text=ledger_text)
    return execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key=_FRR_STORY_KEY,
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        vcs=vcs,
        forge=FakeForge(),
        process=FakeProcess(),
    )


def test_a_done_flagged_landing_commits_one_followup_row_before_push(tmp_path: Path) -> None:
    vcs = _FollowupCarryVcs()

    result, _envelope = _land_frr_story(tmp_path, vcs)

    assert result.verdict == DispatchLandingVerdict.LANDED
    assert len(vcs.ledger_commits) == 1
    _worktree, paths, message = vcs.ledger_commits[0]
    assert paths == (Path(_FRR_LEDGER_REL),)
    assert _FRR_ROW_ID in message
    assert vcs.events.index("commit") < vcs.events.index("push")
    ledger_text = (tmp_path / "wt" / _FRR_LEDGER_REL).read_text(encoding="utf-8")
    assert f"### {_FRR_ROW_ID}:" in ledger_text
    assert "origin: dispatch-followup-review" in ledger_text
    plan_rel = next((tmp_path / "wt").rglob("*-plan.md")).relative_to(tmp_path / "wt").as_posix()
    assert f"location: {plan_rel}" in ledger_text
    assert "promoted:" in ledger_text and "dispatch land" in ledger_text
    spec_name = Path(plan_rel).name
    assert spec_name in deferred_work.parse_followup_review_carried_source_specs(ledger_text)


def test_a_done_flagged_re_landing_does_not_duplicate_the_row(tmp_path: Path) -> None:
    vcs = _FollowupCarryVcs()
    worktree = tmp_path / "wt"
    worktree.mkdir()
    _write_frr_branch_fixture(worktree, ledger_text="# deferred\n")

    result, _envelope = _land_frr_story(tmp_path, vcs)
    assert result.verdict == DispatchLandingVerdict.LANDED
    assert len(vcs.ledger_commits) == 1
    ledger_text = (worktree / _FRR_LEDGER_REL).read_text(encoding="utf-8")
    assert ledger_text.count(f"### {_FRR_ROW_ID}:") == 1

    result2, _envelope2 = execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key=_FRR_STORY_KEY,
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        vcs=vcs,
        forge=FakeForge(),
        process=FakeProcess(),
    )
    assert result2.verdict == DispatchLandingVerdict.LANDED
    assert len(vcs.ledger_commits) == 1
    assert (worktree / _FRR_LEDGER_REL).read_text(encoding="utf-8").count(f"### {_FRR_ROW_ID}:") == 1


def test_a_done_flagged_landing_with_no_ledger_warns_and_continues(tmp_path: Path) -> None:
    worktree = tmp_path / "wt"
    worktree.mkdir()
    spec_path = worktree / _FRR_SPEC_REL
    spec_path.parent.mkdir(parents=True, exist_ok=True)
    spec_path.write_text(_FRR_SPEC_TEXT, encoding="utf-8")
    vcs = FakeVcs(merged=False)

    result, envelope = execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key=_FRR_STORY_KEY,
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        vcs=vcs,
        forge=FakeForge(),
        process=FakeProcess(),
    )

    assert result.verdict == DispatchLandingVerdict.LANDED
    ledger_warns = [f for f in envelope.findings if f.code == "MRS-DISP-047" and f.path == _FRR_LEDGER_REL]
    assert len(ledger_warns) == 1
    assert _FRR_ROW_ID in ledger_warns[0].message
    assert vcs.pushed == ["dispatch/pyforge-marshal/51.2"]


def test_a_follow_up_review_landing_does_not_carry_again(tmp_path: Path) -> None:
    open_row = deferred_work.render_followup_review_entry(
        deferred_work.followup_review_candidate(
            _FRR_SPEC_TEXT.replace("status: built", "status: done"),
            normalize("51.2"),
            _FRR_SPEC_REL,
        ),
        promoted_date="2026-10-08",
    )
    vcs = _FollowupCarryVcs(merged_at=frozenset({ORIGIN_MAIN}), own_head_on_origin_main=False)
    worktree = tmp_path / "wt"
    worktree.mkdir()
    _write_frr_branch_fixture(worktree, ledger_text=f"# ledger\n\n{open_row}")

    result, _envelope = execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key=_FRR_STORY_KEY,
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        vcs=vcs,
        forge=FakeForge(),
        process=FakeProcess(),
        followup_review=FollowupReview(dw_id=_FRR_ROW_ID),
    )

    assert result.verdict == DispatchLandingVerdict.LANDED
    assert vcs.ledger_commits == []


def test_execute_dispatch_land_pushes_branch_when_verified(tmp_path: Path) -> None:
    worktree = tmp_path / "wt"
    worktree.mkdir()
    vcs = FakeVcs(merged=False)
    process = FakeProcess()
    result, envelope = execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key="22-4-example",
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        vcs=vcs,
        forge=FakeForge(),
        process=process,
    )
    assert vcs.pushed == ["dispatch/pyforge-marshal/22.4"]
    assert result.verdict == DispatchLandingVerdict.LANDED
    assert result.marshal_native is True
    assert result.pr_number == 42
    # Story 51.2 / Verification Gap: the dispatch_land_finalize subprocess
    # boundary must actually receive the worktree it was given.
    assert len(process.calls) == 1
    assert process.calls[0][0][-1] == str(worktree)


def test_execute_dispatch_land_refused_result_keeps_pr_facts_after_merge(
    tmp_path: Path,
) -> None:
    """Story 51.2: when the PR is already merged (``data["merged"] = True``)
    but the ``dispatch_land_finalize`` subprocess then raises
    ``ProcessError``, the REFUSED result must still carry the ``pr_number``
    and ``subject`` that were already known at that point in execution, and
    ``marshal_native=True`` (the check that gates ``merge_pr`` already
    passed) -- not the dataclass's ``None``/``False`` defaults."""
    worktree = tmp_path / "wt"
    worktree.mkdir()
    vcs = FakeVcs(merged=False)
    result, envelope = execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key="22-4-example",
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        vcs=vcs,
        forge=FakeForge(),
        process=BrokenProcess(),
    )
    assert result.verdict == DispatchLandingVerdict.REFUSED
    assert result.pr_number == 42
    effective, _ = policy.compose(project_slug="pyforge-marshal", project={}, flags={})
    expected_subject = render_merge_subject(
        normalize("22-4-example"), effective.merge_subject_template.value, "pyforge-marshal"
    )
    assert result.subject == expected_subject
    assert result.marshal_native is True
    assert any(f.code == "MRS-DISP-020" for f in envelope.findings)
    assert envelope.data.get("merged") is True


class ExitingProcess:
    """Story 68.1: a ``ProcessPort`` whose ``.run()`` returns a finalize that EXITED non-zero -- the
    real ``PosixProcess.run`` does not raise on a non-zero exit, it returns the ``ProcessResult``."""

    def __init__(self, *, returncode: int = 1, stdout: str = "", stderr: str = "") -> None:
        self.returncode = returncode
        self.stdout = stdout
        self.stderr = stderr
        self.calls: list[list[str]] = []
        self.doctor_calls: list[tuple[list[str], Path, float | None]] = []

    def run(self, tokens, *, cwd, timeout_s: float | None = None):
        doctor = _doctor_answer(self.doctor_calls, tokens, cwd, timeout_s)
        if doctor is not None:
            return doctor
        self.calls.append(list(tokens))
        return ProcessResult(returncode=self.returncode, stdout=self.stdout, stderr=self.stderr)


_FINALIZE_STDERR = "finding MRS-DISP-071: ticket 64.1 could not be marked done on origin/main: the push was rejected"


def _land_with(tmp_path: Path, process):
    worktree = tmp_path / "wt"
    worktree.mkdir()
    return execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key="22-4-example",
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        vcs=FakeVcs(merged=False),
        forge=FakeForge(),
        process=process,
    )


def test_execute_dispatch_land_refuses_when_finalize_exits_non_zero(tmp_path: Path) -> None:
    """Story 68.1 AC 7 (CAP-277): finalize exiting 1 (an ERROR finding -- `MRS-DISP-071` since marshal Story
    139.6: the ticket's plan not marked `done` on `origin/main`) is REFUSED with the PR facts and `MRS-DISP-020`
    naming the exit code and finalize's stderr -- the result a finalize launch failure already produces. The
    finding names the promote and the plan mark finalize owes, never a ledger. Removing the exit-code read lands
    it `landed` and fails this test (mutation)."""
    process = ExitingProcess(returncode=1, stderr=_FINALIZE_STDERR)

    result, envelope = _land_with(tmp_path, process)

    assert len(process.calls) == 1
    assert result.verdict == DispatchLandingVerdict.REFUSED
    assert result.pr_number == 42
    assert result.marshal_native is True
    effective, _ = policy.compose(project_slug="pyforge-marshal", project={}, flags={})
    assert result.subject == render_merge_subject(
        normalize("22-4-example"), effective.merge_subject_template.value, "pyforge-marshal"
    )
    assert envelope.data.get("merged") is True
    [finding] = [f for f in envelope.findings if f.code == "MRS-DISP-020"]
    assert finding.severity.name == "ERROR"
    assert "exited with code 1" in finding.message
    assert _FINALIZE_STDERR in finding.message
    assert "22.4" in finding.message
    assert finding.message.startswith("dispatch land finalize (promote + plan mark) failed for 22.4: ")
    assert status_for(envelope.verdict) is not Status.OK


def test_execute_dispatch_land_names_finalize_stdout_when_it_wrote_no_stderr(tmp_path: Path) -> None:
    _result, envelope = _land_with(tmp_path, ExitingProcess(returncode=3, stdout="promotion refused"))

    [finding] = [f for f in envelope.findings if f.code == "MRS-DISP-020"]
    assert "exited with code 3" in finding.message
    assert "promotion refused" in finding.message


def test_execute_dispatch_land_names_only_the_exit_code_when_finalize_wrote_nothing(tmp_path: Path) -> None:
    _result, envelope = _land_with(tmp_path, ExitingProcess(returncode=70))

    [finding] = [f for f in envelope.findings if f.code == "MRS-DISP-020"]
    assert finding.message.endswith("finalize exited with code 70")


def test_execute_dispatch_land_keeps_the_tail_of_a_crashed_finalizes_traceback(tmp_path: Path) -> None:
    """A crashed finalize's traceback can run to kilobytes; the finding keeps its tail (the exception)."""
    traceback = "Traceback (most recent call last):\n" + ('  File "x.py", line 1, in f\n' * 400) + "ValueError: boom"
    _result, envelope = _land_with(tmp_path, ExitingProcess(returncode=1, stderr=traceback))

    [finding] = [f for f in envelope.findings if f.code == "MRS-DISP-020"]
    assert finding.message.endswith("ValueError: boom")
    assert "..." in finding.message
    assert len(finding.message) < 2_000


def test_execute_dispatch_land_is_landed_and_clean_when_finalize_exits_zero(tmp_path: Path) -> None:
    """Story 68.1 AC 9: a promotion that reaches `origin/main` leaves finalize at exit 0 and the landing
    `landed`, with no ERROR finding."""
    result, envelope = _land_with(tmp_path, ExitingProcess(returncode=0))

    assert result.verdict == DispatchLandingVerdict.LANDED
    assert result.merge_sha == "abc123"
    # (A WARN such as MRS-DISP-047 -- no doctor source tree in this env -- never refuses a landing.)
    assert [f for f in envelope.findings if f.severity is Severity.ERROR] == []
    assert not any(f.code == "MRS-DISP-020" for f in envelope.findings)
    assert status_for(envelope.verdict) is Status.OK


def test_execute_dispatch_land_refused_result_keeps_pr_facts_before_merge_native_check(
    tmp_path: Path, monkeypatch
) -> None:
    """Story 51.2: when the rendered merge subject fails the marshal-native
    check (``MRS-DISP-019``, before any merge is attempted), the REFUSED
    result must still carry the ``pr_number``/``subject`` already known at
    that point -- but ``marshal_native`` stays the dataclass default
    ``False``, since that's the check's real (failed) outcome here, not a
    guess."""
    monkeypatch.setattr(
        "pyforge.marshal.dispatch_land.merge_subject_is_marshal_native",
        lambda *args, **kwargs: False,
    )
    worktree = tmp_path / "wt"
    worktree.mkdir()
    result, envelope = execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key="22-4-example",
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        vcs=FakeVcs(merged=False),
        forge=FakeForge(),
        process=FakeProcess(),
    )
    assert result.verdict == DispatchLandingVerdict.REFUSED
    assert result.pr_number == 42
    effective, _ = policy.compose(project_slug="pyforge-marshal", project={}, flags={})
    expected_subject = render_merge_subject(
        normalize("22-4-example"), effective.merge_subject_template.value, "pyforge-marshal"
    )
    assert result.subject == expected_subject
    assert result.marshal_native is False
    assert any(f.code == "MRS-DISP-019" for f in envelope.findings)


def test_unverified_never_lands(tmp_path: Path) -> None:
    worktree = tmp_path / "wt"
    worktree.mkdir()
    result, _ = execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key="22-4-example",
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.REFUSED,
        vcs=FakeVcs(),
        forge=BrokenForge(),
        process=FakeProcess(),
    )
    assert result.verdict != DispatchLandingVerdict.LANDED
    assert result.pr_number is None


# --------------------------------------------------------------------------
# Story 22.9: landing resolves the station-scoped branch, and still finds an
# in-flight run left on the pre-22.9 `marshal/<key>` name.
# --------------------------------------------------------------------------


def test_execute_dispatch_land_lands_an_in_flight_legacy_branch(tmp_path: Path) -> None:
    """A run that started before 22.9 lands from `marshal/<key>` -- git has
    that branch checked out at THIS run's worktree, so it is attributable."""
    worktree = tmp_path / "wt"
    worktree.mkdir()
    vcs = FakeVcs(merged=False, worktrees={"marshal/22.4": worktree})
    result, envelope = execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key="22-4-example",
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        vcs=vcs,
        forge=FakeForge(),
        process=FakeProcess(),
    )
    assert vcs.pushed == ["marshal/22.4"]
    assert envelope.data["branch"] == "marshal/22.4"
    assert result.verdict == DispatchLandingVerdict.LANDED


def test_execute_dispatch_land_refuses_another_stations_legacy_branch(
    tmp_path: Path,
) -> None:
    """A legacy branch checked out somewhere that is NOT this run's worktree
    is never pushed and merged under this station's story key."""
    worktree = tmp_path / "wt"
    worktree.mkdir()
    theirs = tmp_path / "someone-elses-tree"
    theirs.mkdir()
    vcs = FakeVcs(merged=False, worktrees={"marshal/22.4": theirs})
    result, envelope = execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key="22-4-example",
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        vcs=vcs,
        forge=FakeForge(),
        process=FakeProcess(),
    )
    assert vcs.pushed == []
    assert result.verdict == DispatchLandingVerdict.REFUSED
    refusals = [f for f in envelope.findings if f.code == "MRS-DISP-030"]
    assert len(refusals) == 1
    assert "marshal/22.4" in refusals[0].message
    assert "Land that branch first" in refusals[0].message


def test_execute_dispatch_land_refuses_an_unattributable_preserved_branch(
    tmp_path: Path,
) -> None:
    """A preserved legacy branch with no worktree cannot be attributed, so
    landing refuses rather than pushing a branch it did not verify."""
    worktree = tmp_path / "wt"
    worktree.mkdir()
    vcs = FakeVcs(merged=False, branches={"marshal/22.4"})
    result, envelope = execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key="22-4-example",
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        vcs=vcs,
        forge=FakeForge(),
        process=FakeProcess(),
    )
    assert vcs.pushed == []
    assert result.verdict == DispatchLandingVerdict.REFUSED
    assert any(f.code == "MRS-DISP-030" for f in envelope.findings)


# --------------------------------------------------------------------------
# Story 51.1: verification sees the merge result -- `dispatch land` re-runs
# `verify_commands` against the tree `git merge-tree --write-tree` would
# actually produce whenever the branch is behind `origin/main`, catching a
# break the branch's own tree never exposes (the 2026-09-18 50.4/27.5
# incident: an operator-composed merge commit called `bare_merge.py` with 2
# args against a rewired 3-arg signature, and no verification pass -- every
# one of which only ever ran against the branch's own tree -- ever saw it).
# --------------------------------------------------------------------------


class MergeTreePreviewVcs(FakeVcs):
    """Layers Story 51.1's four merge-tree-preview primitives on top of
    ``FakeVcs`` -- mirrors ``HealCapableVcs``'s own pattern of adding
    fixture-specific behavior in a subclass rather than widening the shared
    ``FakeVcs`` construction every other test in this file already relies
    on."""

    def __init__(
        self,
        *,
        behind: int = 1,
        tree_oid: str | None = "preview-tree-oid",
        fetch_raises: bool = False,
        add_worktree_raises: bool = False,
        remove_worktree_raises: bool = False,
        preview_diff_raises: bool = False,
        story_changed_raises: bool = False,
    ) -> None:
        super().__init__(merged=False)
        self.behind = behind
        self.tree_oid = tree_oid
        self.fetch_raises = fetch_raises
        self.add_worktree_raises = add_worktree_raises
        self.remove_worktree_raises = remove_worktree_raises
        self.preview_diff_raises = preview_diff_raises
        self.story_changed_raises = story_changed_raises
        self.fetch_calls: list[tuple[str, str]] = []
        self.merge_tree_write_calls: list[tuple[str, str]] = []
        self.add_worktree_for_tree_calls: list[tuple[Path, str, str, str | None]] = []
        self.removed_worktrees: list[Path] = []
        self.pruned_repo_roots: list[Path] = []
        self.preview_home: Path | None = None
        self.story_changed: tuple[str, ...] = ()
        self.preview_changed: tuple[str, ...] | None = None

    def changed_files(self, repo_root: Path, worktree: Path, *, base: str) -> tuple[str, ...]:
        if self.preview_home is not None and worktree == self.preview_home:
            if self.preview_diff_raises:
                raise VcsCommandError("preview diff failed")
            if self.preview_changed is not None:
                return self.preview_changed
        if self.story_changed_raises:
            raise VcsCommandError("story diff failed")
        return self.story_changed

    def fetch(self, repo_root: Path, remote: str, ref: str) -> None:
        self.fetch_calls.append((remote, ref))
        if self.fetch_raises:
            raise VcsCommandError("network unreachable")

    def commits_behind(self, worktree_path: Path, tip_ref: str) -> int:
        return self.behind

    def merge_tree_write(self, repo_root: Path, base: str, branch: str) -> str | None:
        self.merge_tree_write_calls.append((base, branch))
        return self.tree_oid

    def add_worktree_for_tree(
        self,
        repo_root: Path,
        home: Path,
        tree_oid: str,
        *,
        parent: str,
        second_parent: str | None = None,
    ) -> None:
        self.add_worktree_for_tree_calls.append((home, tree_oid, parent, second_parent))
        self.preview_home = home
        if self.add_worktree_raises:
            raise VcsCommandError("git worktree add --detach failed: disk full")

    def remove_worktree(self, repo_root: Path, home: Path, *, force: bool = False) -> None:
        self.removed_worktrees.append(home)
        if self.remove_worktree_raises:
            raise VcsCommandError("git worktree remove failed: resource busy")

    def prune_worktrees(self, repo_root: Path) -> None:
        self.pruned_repo_roots.append(repo_root)


class PreviewAwareProcess(FakeProcess):
    """A ``ProcessPort`` that fails only when ``cwd`` is the merge-tree
    preview worktree -- ``vcs.preview_home`` is set by
    ``add_worktree_for_tree`` before ``run_verify_commands_only`` ever calls
    ``process.run(..., cwd=preview_home)`` (Story 51.1's execution order),
    so this reproduces the 50.4/27.5 incident precisely: the branch's own
    verification (a different ``cwd``) stays green, and only the merge-tree
    preview's own run breaks."""

    def __init__(self, *, vcs: MergeTreePreviewVcs, stderr: str) -> None:
        super().__init__()
        self._vcs = vcs
        self._stderr = stderr

    def run(self, tokens, *, cwd: Path, timeout_s: float | None = None):
        doctor = _doctor_answer(self.doctor_calls, tokens, cwd, timeout_s)
        if doctor is not None:
            return doctor
        self.calls.append((list(tokens), cwd))
        if self._vcs.preview_home is not None and cwd == self._vcs.preview_home:
            return ProcessResult(returncode=1, stdout="", stderr=self._stderr)
        return ProcessResult(returncode=0, stdout="ok", stderr="")


def test_execute_dispatch_land_refuses_when_merge_tree_preview_is_red(
    tmp_path: Path,
) -> None:
    """The 50.4/27.5 fixture: branch verification is already green
    (``verification_verdict=VERIFIED``) and the merge itself is git-clean,
    but the tree ``git merge-tree --write-tree origin/main <head>`` would
    actually produce breaks a verify command with a runtime error no
    branch-only verification pass ever saw."""
    worktree = tmp_path / "wt"
    worktree.mkdir()
    vcs = MergeTreePreviewVcs(behind=2, tree_oid="preview-tree-oid")
    process = PreviewAwareProcess(
        vcs=vcs,
        stderr="TypeError: bare_merge() takes 2 positional arguments but 3 were given",
    )
    effective, _ = policy.compose(
        project_slug="pyforge-marshal",
        project={"verify_commands": ["pixi run pyforge-marshal-test"]},
        flags={},
    )
    result, envelope = execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key="51-1-example",
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        effective=effective,
        vcs=vcs,
        forge=FakeForge(),
        process=process,
    )
    assert result.verdict == DispatchLandingVerdict.REFUSED
    disp044 = [f for f in envelope.findings if f.code == "MRS-DISP-044"]
    assert len(disp044) == 1
    assert "TypeError: bare_merge()" in disp044[0].message
    assert "pixi run pyforge-marshal-test" in disp044[0].message
    assert result.pr_number == 42
    assert result.marshal_native is True
    # the throwaway worktree is always removed, even though it refused.
    assert vcs.removed_worktrees == [vcs.preview_home]


MARSHAL_COVERAGE_GATE = "pixi run --frozen -e pyforge-marshal pyforge-marshal-coverage-gate"
_MARSHAL_SRC_TOUCH = "src/shared/packages/pyforge-marshal/src/pyforge/marshal/preview_gate_probe.py"


def test_execute_dispatch_land_runs_coverage_gate_in_preview_from_story_fallback(
    tmp_path: Path,
) -> None:
    """Story 83.12: preview wiring must pass repo_root/vcs/story_changed_files -- dropping
    them would skip gates while every test here still passes."""
    worktree = tmp_path / "wt"
    worktree.mkdir()
    vcs = MergeTreePreviewVcs(behind=2, tree_oid="preview-tree-oid", preview_diff_raises=True)
    vcs.story_changed = (_MARSHAL_SRC_TOUCH,)
    process = FakeProcess()
    effective, _ = policy.compose(
        project_slug="pyforge-marshal",
        project={"verify_commands": ["true"]},
        flags={},
    )
    result, envelope = execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key="83-12-example",
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        effective=effective,
        vcs=vcs,
        forge=FakeForge(),
        process=process,
    )
    assert result.verdict == DispatchLandingVerdict.LANDED
    assert not any(f.code == "MRS-DISP-044" for f in envelope.findings)
    assert vcs.preview_home is not None
    preview_commands = [" ".join(tokens) for tokens, cwd in process.calls if cwd == vcs.preview_home]
    assert MARSHAL_COVERAGE_GATE in preview_commands


def test_execute_dispatch_land_refuses_when_preview_scope_unresolvable(
    tmp_path: Path,
) -> None:
    worktree = tmp_path / "wt"
    worktree.mkdir()
    vcs = MergeTreePreviewVcs(
        behind=2,
        tree_oid="preview-tree-oid",
        preview_diff_raises=True,
        story_changed_raises=True,
    )
    effective, _ = policy.compose(
        project_slug="pyforge-marshal",
        project={"verify_commands": ["true"]},
        flags={},
    )
    result, envelope = execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key="83-12-example",
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        effective=effective,
        vcs=vcs,
        forge=FakeForge(),
        process=FakeProcess(),
    )
    assert result.verdict == DispatchLandingVerdict.REFUSED
    disp044 = [f for f in envelope.findings if f.code == "MRS-DISP-044"]
    assert len(disp044) == 1
    assert "could not derive verification scope" in disp044[0].message


def test_execute_dispatch_land_lands_when_merge_tree_preview_is_clean(
    tmp_path: Path,
) -> None:
    worktree = tmp_path / "wt"
    worktree.mkdir()
    vcs = MergeTreePreviewVcs(behind=3, tree_oid="preview-tree-oid")
    process = FakeProcess()
    effective, _ = policy.compose(project_slug="pyforge-marshal", project={"verify_commands": ["true"]}, flags={})
    result, envelope = execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key="51-1-example",
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        effective=effective,
        vcs=vcs,
        forge=FakeForge(),
        process=process,
    )
    assert result.verdict == DispatchLandingVerdict.LANDED
    assert not any(f.code == "MRS-DISP-044" for f in envelope.findings)
    assert len(vcs.add_worktree_for_tree_calls) == 1
    _home, _tree, parent, second_parent = vcs.add_worktree_for_tree_calls[0]
    assert parent == "refs/remotes/origin/main"
    assert second_parent == "abc123"
    assert vcs.removed_worktrees == [vcs.preview_home]


def test_execute_dispatch_land_skips_merge_tree_check_when_even_with_origin_main(
    tmp_path: Path,
) -> None:
    """``commits_behind == 0`` must verify exactly once, byte-identical to
    pre-51.1 behavior -- no ``merge_tree_write``/``add_worktree_for_tree``
    calls at all."""
    worktree = tmp_path / "wt"
    worktree.mkdir()
    vcs = MergeTreePreviewVcs(behind=0)
    result, envelope = execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key="51-1-example",
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        vcs=vcs,
        forge=FakeForge(),
        process=FakeProcess(),
    )
    assert result.verdict == DispatchLandingVerdict.LANDED
    assert vcs.merge_tree_write_calls == []
    assert vcs.add_worktree_for_tree_calls == []
    assert vcs.removed_worktrees == []
    # The ALREADY_LANDED read's fetch (Story 72.1), then the preview gate's own.
    assert vcs.fetch_calls == [("origin", "main"), ("origin", "main")]
    assert not any(f.code == "MRS-DISP-044" for f in envelope.findings)


def test_execute_dispatch_land_falls_through_on_a_real_merge_tree_conflict(
    tmp_path: Path,
) -> None:
    """``merge_tree_write`` returning ``None`` is a real git-detected
    conflict -- already owned by the existing ``MRS-DISP-038``/heal path,
    not this story's concern. Lands normally here because the forge merge
    itself succeeds without ever needing to heal anything."""
    worktree = tmp_path / "wt"
    worktree.mkdir()
    vcs = MergeTreePreviewVcs(behind=1, tree_oid=None)
    result, envelope = execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key="51-1-example",
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        vcs=vcs,
        forge=FakeForge(),
        process=FakeProcess(),
    )
    assert result.verdict == DispatchLandingVerdict.LANDED
    assert vcs.add_worktree_for_tree_calls == []
    assert not any(f.code == "MRS-DISP-044" for f in envelope.findings)


def test_execute_dispatch_land_refuses_when_behind_check_is_unevaluable(
    tmp_path: Path,
) -> None:
    worktree = tmp_path / "wt"
    worktree.mkdir()
    vcs = MergeTreePreviewVcs(fetch_raises=True)
    result, envelope = execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key="51-1-example",
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        vcs=vcs,
        forge=FakeForge(),
        process=FakeProcess(),
    )
    assert result.verdict == DispatchLandingVerdict.REFUSED
    disp044 = [f for f in envelope.findings if f.code == "MRS-DISP-044"]
    assert len(disp044) == 1
    assert result.pr_number == 42
    assert result.marshal_native is True


def test_execute_dispatch_land_refuses_when_merge_tree_write_raises(
    tmp_path: Path,
) -> None:
    """Review finding (2026-09-19): the ``merge_tree_write``-raises branch
    had no orchestration-level test at all -- unlike the ``fetch``-raises
    branch, which shares its ``except`` block with ``commits_behind``."""
    worktree = tmp_path / "wt"
    worktree.mkdir()

    class RaisingMergeTreeWriteVcs(MergeTreePreviewVcs):
        def merge_tree_write(self, repo_root: Path, base: str, branch: str) -> str | None:
            self.merge_tree_write_calls.append((base, branch))
            raise VcsCommandError("git merge-tree crashed")

    vcs = RaisingMergeTreeWriteVcs(behind=1)
    result, envelope = execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key="51-1-example",
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        vcs=vcs,
        forge=FakeForge(),
        process=FakeProcess(),
    )
    assert result.verdict == DispatchLandingVerdict.REFUSED
    disp044 = [f for f in envelope.findings if f.code == "MRS-DISP-044"]
    assert len(disp044) == 1
    assert "cannot preview the merge" in disp044[0].message
    assert vcs.add_worktree_for_tree_calls == []


def test_execute_dispatch_land_cleans_up_when_add_worktree_for_tree_raises(
    tmp_path: Path,
) -> None:
    """Review finding (2026-09-19): the ORIGINAL code returned immediately
    when ``add_worktree_for_tree`` raised, with no cleanup attempt at all --
    violating the spec's own "always removed (best-effort)" acceptance
    criterion. Cleanup must now be attempted on this path too."""
    worktree = tmp_path / "wt"
    worktree.mkdir()
    vcs = MergeTreePreviewVcs(behind=1, tree_oid="preview-tree-oid", add_worktree_raises=True)
    result, envelope = execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key="51-1-example",
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        vcs=vcs,
        forge=FakeForge(),
        process=FakeProcess(),
    )
    assert result.verdict == DispatchLandingVerdict.REFUSED
    disp044 = [f for f in envelope.findings if f.code == "MRS-DISP-044"]
    assert len(disp044) == 1
    assert "cannot materialize the merge-tree preview" in disp044[0].message
    assert vcs.removed_worktrees == [vcs.preview_home]


def test_execute_dispatch_land_falls_back_to_rmtree_when_remove_worktree_raises(
    tmp_path: Path,
) -> None:
    """Review finding (2026-09-19): a failed ``remove_worktree`` was
    swallowed with no fallback, unlike ``merge_branch``'s own precedent
    (``adapters/vcs_git.py``), which falls back to a raw ``shutil.rmtree``
    plus ``git worktree prune`` -- otherwise the preview worktree is
    permanently orphaned rather than just invisible."""
    worktree = tmp_path / "wt"
    worktree.mkdir()
    vcs = MergeTreePreviewVcs(behind=3, tree_oid="preview-tree-oid", remove_worktree_raises=True)
    process = FakeProcess()
    effective, _ = policy.compose(project_slug="pyforge-marshal", project={"verify_commands": ["true"]}, flags={})
    result, envelope = execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key="51-1-example",
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        effective=effective,
        vcs=vcs,
        forge=FakeForge(),
        process=process,
    )
    assert result.verdict == DispatchLandingVerdict.LANDED
    assert vcs.removed_worktrees == [vcs.preview_home]
    assert vcs.pruned_repo_roots == [tmp_path]


def test_execute_dispatch_land_mutation_without_merge_tree_check_lands_green(tmp_path: Path, monkeypatch) -> None:
    """Mutation test: stubbing the merge-tree-preview check to a no-op makes
    the 50.4/27.5 fixture land GREEN -- proving THIS check, not some other
    mechanism, is what refuses it."""
    worktree = tmp_path / "wt"
    worktree.mkdir()
    vcs = MergeTreePreviewVcs(behind=2, tree_oid="preview-tree-oid")
    process = PreviewAwareProcess(
        vcs=vcs,
        stderr="TypeError: bare_merge() takes 2 positional arguments but 3 were given",
    )
    monkeypatch.setattr(
        "pyforge.marshal.dispatch_land._refuse_via_merge_tree_preview",
        lambda **_kwargs: None,
    )
    effective, _ = policy.compose(
        project_slug="pyforge-marshal",
        project={"verify_commands": ["pixi run pyforge-marshal-test"]},
        flags={},
    )
    result, envelope = execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key="51-1-example",
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        effective=effective,
        vcs=vcs,
        forge=FakeForge(),
        process=process,
    )
    assert result.verdict == DispatchLandingVerdict.LANDED
    assert not any(f.code == "MRS-DISP-044" for f in envelope.findings)


# --------------------------------------------------------------------------
# The landing waits for its PR head's check runs (Story 80.1, CAP-284)
# --------------------------------------------------------------------------
#
# `main` has no branch protection and the landing never evaluated `landing_rules`, so on 2026-10-01
# doctor 38.3 merged over a failing `Detectors / scripts-suite` and steward 80.1 merged with Platform
# CI and Detectors still pending. Every test below drives the real `execute_dispatch_land` with a
# fake clock (`sleep` advances it, nothing ever really sleeps) and a forge whose `check_runs`
# answers one scripted step per read.


class _FakeClock:
    """``monotonic`` reads ``now``; ``sleep`` records the request and advances ``now`` by it."""

    def __init__(self) -> None:
        self.now = 5_000.0
        self.sleeps: list[float] = []

    def monotonic(self) -> float:
        return self.now

    def sleep(self, seconds: float) -> None:
        self.sleeps.append(seconds)
        self.now += seconds


class _ChecksForge(FakeForge):
    """``check_runs`` answers ``steps`` in order, the last one repeating: a tuple of ``CheckRun`` is
    the forge's answer, an ``Exception`` is raised. Records every read, merge and close."""

    def __init__(self, *steps: object) -> None:
        self.steps: list[object] = list(steps)
        self.reads: list[str] = []
        self.merge_calls: list[str] = []
        self.closed: list[int] = []

    def check_runs(self, repo, ref):
        self.reads.append(ref.value)
        step = self.steps.pop(0) if len(self.steps) > 1 else self.steps[0]
        if isinstance(step, Exception):
            raise step
        return step

    def merge_pr(self, repo, number, strategy, *, expected_head_sha, delete_branch, subject):
        self.merge_calls.append(expected_head_sha.value)

    def close_pr(self, repo, number):
        self.closed.append(number)


def _run(name: str, status: str = "completed", conclusion: str | None = "success") -> CheckRun:
    return CheckRun(name=name, status=status, conclusion=conclusion)


_GREEN = (_run("Lint / ruff"), _run("Station tests / marshal"))
_PENDING = (_run("Lint / ruff"), _run("Platform CI / platform-ci", "in_progress", None))


def _land_waiting(
    tmp_path: Path,
    forge: FakeForge,
    clock: _FakeClock,
    monkeypatch,
    *,
    dispatch: dict | None = None,
    vcs=None,
    surface: tuple = (),
    on_wait_tick=None,
    seams: bool = True,
):
    """Run the real landing. Doctor's spec-surface command is scripted (``surface``, clean by default):
    unscripted, it prints no verdict, so the reconcile adds a WARN MRS-DISP-047 to every landing --
    noise these tests' exact finding-code assertions must not depend on."""
    process = FakeProcess()
    _install_fake_spec_surface(monkeypatch, surface, process=process)
    worktree = tmp_path / "wt"
    worktree.mkdir(exist_ok=True)
    effective, findings = policy.compose(
        project_slug="pyforge-marshal", project={"dispatch": dispatch} if dispatch is not None else {}, flags={}
    )
    assert findings == ()
    return execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key="80-1-example",
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        effective=effective,
        vcs=vcs if vcs is not None else FakeVcs(merged=False),
        forge=forge,
        process=process,
        **({"sleep": clock.sleep, "monotonic": clock.monotonic} if seams else {}),
        on_wait_tick=on_wait_tick,
    )


def _codes(envelope) -> list[str]:
    return [f.code for f in envelope.findings]


def test_landing_merges_when_every_check_run_is_green_and_journals_the_runs(tmp_path: Path, monkeypatch) -> None:
    """AC1: every run `success`/`skipped`/`neutral` -> it merges and the record lists the runs."""
    runs = (_run("Lint / ruff"), _run("Docs", conclusion="skipped"), _run("Optional", conclusion="neutral"))
    forge, clock = _ChecksForge(runs), _FakeClock()
    result, envelope = _land_waiting(tmp_path, forge, clock, monkeypatch)
    assert result.verdict == DispatchLandingVerdict.LANDED
    assert forge.merge_calls == ["abc123"]
    assert forge.reads == ["abc123"]
    assert clock.sleeps == []
    assert _codes(envelope) == []
    assert envelope.data["landing_checks"] == {
        "head_sha": "abc123",
        "outcome": "green",
        "polls": 1,
        "waited_seconds": 0.0,
        "runs": [
            {"name": "Lint / ruff", "status": "completed", "conclusion": "success"},
            {"name": "Docs", "status": "completed", "conclusion": "skipped"},
            {"name": "Optional", "status": "completed", "conclusion": "neutral"},
        ],
    }


@pytest.mark.parametrize("conclusion", ["failure", "cancelled", "timed_out", "action_required"])
def test_landing_refuses_on_a_red_run_names_it_and_leaves_the_pr_open(
    tmp_path: Path, monkeypatch, conclusion: str
) -> None:
    """AC2: a red run refuses with a finding naming it, merges nothing, and leaves the PR open."""
    forge = _ChecksForge((_run("Lint / ruff"), _run("Detectors / scripts-suite", conclusion=conclusion)))
    clock = _FakeClock()
    result, envelope = _land_waiting(tmp_path, forge, clock, monkeypatch)
    assert result.verdict == DispatchLandingVerdict.REFUSED
    assert result.merge_sha is None
    assert result.pr_number == 42
    assert forge.merge_calls == []
    assert forge.closed == []
    assert clock.sleeps == []
    assert _codes(envelope) == ["MRS-DISP-056"]
    (finding,) = envelope.findings
    assert finding.severity is Severity.ERROR
    assert f"Detectors / scripts-suite ({conclusion})" in finding.message
    assert "Lint / ruff" not in finding.message
    assert "PR #42" in finding.message and "abc123" in finding.message
    assert envelope.data["landing_checks"]["outcome"] == "red"
    assert "merged" not in envelope.data


def test_landing_refuses_on_a_red_run_at_once_even_with_other_runs_still_pending(tmp_path: Path, monkeypatch) -> None:
    forge = _ChecksForge(_PENDING + (_run("Detectors / scripts-suite", conclusion="failure"),))
    clock = _FakeClock()
    result, envelope = _land_waiting(tmp_path, forge, clock, monkeypatch)
    assert result.verdict == DispatchLandingVerdict.REFUSED
    assert _codes(envelope) == ["MRS-DISP-056"]
    assert clock.sleeps == []
    assert forge.reads == ["abc123"]


def test_landing_refuses_when_runs_are_still_pending_at_the_timeout_and_names_them(tmp_path: Path, monkeypatch) -> None:
    """AC3: still in progress at `landing_check_timeout_minutes` -> refuse naming the pending runs;
    the defaults poll every 60s for 45 minutes (46 reads, 45 sleeps of 60s)."""
    forge, clock = _ChecksForge(_PENDING), _FakeClock()
    result, envelope = _land_waiting(tmp_path, forge, clock, monkeypatch)
    assert result.verdict == DispatchLandingVerdict.REFUSED
    assert forge.merge_calls == []
    assert forge.closed == []
    assert len(forge.reads) == 46
    assert clock.sleeps == [60.0] * 45
    assert _codes(envelope) == ["MRS-DISP-057"]
    (finding,) = envelope.findings
    assert finding.severity is Severity.ERROR
    assert "Platform CI / platform-ci (in_progress)" in finding.message
    assert "Lint / ruff" not in finding.message
    assert "45 minute(s)" in finding.message
    record = envelope.data["landing_checks"]
    assert (record["outcome"], record["polls"], record["waited_seconds"]) == ("timeout", 46, 2700.0)
    assert [r["status"] for r in record["runs"]] == ["completed", "in_progress"]


def test_the_last_sleep_is_clipped_to_the_time_left(tmp_path: Path, monkeypatch) -> None:
    """A timeout that is not a multiple of the poll: the wait never overshoots it (60 + 30 = 90s)."""
    forge, clock = _ChecksForge(_PENDING), _FakeClock()
    result, envelope = _land_waiting(
        tmp_path, forge, clock, monkeypatch, dispatch={"landing_check_timeout_minutes": 1.5}
    )
    assert result.verdict == DispatchLandingVerdict.REFUSED
    assert clock.sleeps == [60.0, 30.0]
    assert _codes(envelope) == ["MRS-DISP-057"]


def test_landing_merges_on_the_next_poll_once_the_runs_go_green(tmp_path: Path, monkeypatch) -> None:
    """AC4: runs that conclude green between two polls -> merge on the next poll."""
    forge, clock = _ChecksForge(_PENDING, _PENDING, _GREEN), _FakeClock()
    result, envelope = _land_waiting(tmp_path, forge, clock, monkeypatch)
    assert result.verdict == DispatchLandingVerdict.LANDED
    assert forge.merge_calls == ["abc123"]
    assert len(forge.reads) == 3
    assert clock.sleeps == [60.0, 60.0]
    assert _codes(envelope) == []
    record = envelope.data["landing_checks"]
    assert (record["outcome"], record["polls"], record["waited_seconds"]) == ("green", 3, 120.0)
    assert [r["conclusion"] for r in record["runs"]] == ["success", "success"]


def test_landing_refuses_when_a_pending_run_turns_red_while_waiting(tmp_path: Path, monkeypatch) -> None:
    red = (_run("Lint / ruff"), _run("Platform CI / platform-ci", conclusion="failure"))
    forge, clock = _ChecksForge(_PENDING, red), _FakeClock()
    result, envelope = _land_waiting(tmp_path, forge, clock, monkeypatch)
    assert result.verdict == DispatchLandingVerdict.REFUSED
    assert _codes(envelope) == ["MRS-DISP-056"]
    assert clock.sleeps == [60.0]
    assert forge.merge_calls == []


def test_an_empty_head_keeps_waiting_through_the_grace_then_counts_as_green(tmp_path: Path, monkeypatch) -> None:
    """AC5: no runs and less than `landing_check_grace_seconds` (120) elapsed -> keep waiting; at the
    grace the empty set counts as green (the polls land at 0s, 60s, 120s)."""
    forge, clock = _ChecksForge(()), _FakeClock()
    result, envelope = _land_waiting(tmp_path, forge, clock, monkeypatch)
    assert result.verdict == DispatchLandingVerdict.LANDED
    assert len(forge.reads) == 3
    assert clock.sleeps == [60.0, 60.0]
    assert forge.merge_calls == ["abc123"]
    assert envelope.data["landing_checks"] == {
        "head_sha": "abc123",
        "outcome": "no-runs",
        "polls": 3,
        "waited_seconds": 120.0,
        "runs": [],
    }


def test_an_empty_head_inside_the_grace_never_merges(tmp_path: Path, monkeypatch) -> None:
    """The grace is a floor: with a timeout shorter than it, the empty set refuses at the timeout
    (the timeout wins over a grace that outlasts it -- an empty set never merges past it)."""
    forge, clock = _ChecksForge(()), _FakeClock()
    result, envelope = _land_waiting(
        tmp_path,
        forge,
        clock,
        monkeypatch,
        dispatch={"landing_check_grace_seconds": 600, "landing_check_timeout_minutes": 2},
    )
    assert result.verdict == DispatchLandingVerdict.REFUSED
    assert forge.merge_calls == []
    assert clock.sleeps == [60.0, 60.0]
    assert _codes(envelope) == ["MRS-DISP-057"]
    assert "no check run was reported" in envelope.findings[0].message
    assert envelope.data["landing_checks"]["outcome"] == "timeout"


def test_a_held_draft_still_pending_at_timeout_does_not_mark_the_pr_ready(tmp_path: Path, monkeypatch) -> None:
    class _Pending(_HeldDraftForge):
        def check_runs(self, repo, ref):
            self.call_log.append(("check_runs", getattr(ref, "value", ref)))
            return _PENDING

    forge = _Pending()
    clock = _FakeClock()
    result, envelope = _land_waiting(tmp_path, forge, clock, monkeypatch, dispatch={"landing_check_timeout_minutes": 1})
    assert result.verdict == DispatchLandingVerdict.REFUSED
    assert "MRS-DISP-057" in _codes(envelope)
    assert _set_pr_draft_calls(forge) == []


def test_a_zero_grace_merges_an_empty_head_on_the_first_poll(tmp_path: Path, monkeypatch) -> None:
    forge, clock = _ChecksForge(()), _FakeClock()
    result, _ = _land_waiting(tmp_path, forge, clock, monkeypatch, dispatch={"landing_check_grace_seconds": 0})
    assert result.verdict == DispatchLandingVerdict.LANDED
    assert clock.sleeps == []
    assert len(forge.reads) == 1


def test_runs_registering_during_the_grace_are_judged_not_waved_through(tmp_path: Path, monkeypatch) -> None:
    """An empty first read then a red run: the grace never turns a head with real checks into a pass."""
    red = (_run("Detectors / scripts-suite", conclusion="failure"),)
    forge, clock = _ChecksForge((), red), _FakeClock()
    result, envelope = _land_waiting(tmp_path, forge, clock, monkeypatch)
    assert result.verdict == DispatchLandingVerdict.REFUSED
    assert _codes(envelope) == ["MRS-DISP-056"]
    assert forge.merge_calls == []


def test_landing_refuses_when_the_forge_read_fails_and_never_merges(tmp_path: Path, monkeypatch) -> None:
    """AC6: an unreadable head is not a green head. Reuses MRS-DISP-018, the landing's own forge refusal."""
    forge = _ChecksForge(ForgeCommandError("gh api ... failed: HTTP 502"))
    clock = _FakeClock()
    result, envelope = _land_waiting(tmp_path, forge, clock, monkeypatch)
    assert result.verdict == DispatchLandingVerdict.REFUSED
    assert result.pr_number == 42
    assert forge.merge_calls == []
    assert forge.closed == []
    assert _codes(envelope) == ["MRS-DISP-018"]
    assert "HTTP 502" in envelope.findings[0].message
    record = envelope.data["landing_checks"]
    assert (record["outcome"], record["polls"], record["runs"]) == ("read-error", 1, [])
    assert "HTTP 502" in record["error"]


def test_landing_refuses_when_the_forge_read_fails_mid_wait(tmp_path: Path, monkeypatch) -> None:
    forge = _ChecksForge(_PENDING, ForgeCommandError("rate limited"))
    clock = _FakeClock()
    result, envelope = _land_waiting(tmp_path, forge, clock, monkeypatch)
    assert result.verdict == DispatchLandingVerdict.REFUSED
    assert _codes(envelope) == ["MRS-DISP-018"]
    assert forge.merge_calls == []
    assert clock.sleeps == [60.0]
    record = envelope.data["landing_checks"]
    assert (record["outcome"], record["polls"]) == ("read-error", 2)
    assert [r["name"] for r in record["runs"]] == ["Lint / ruff", "Platform CI / platform-ci"]


def test_a_refused_landing_merges_when_rerun_once_its_ci_is_green(tmp_path: Path, monkeypatch) -> None:
    """AC7: a refusal leaves the PR open, so re-running the landing merges once CI is green."""
    forge = _ChecksForge((_run("Detectors / scripts-suite", conclusion="failure"),))
    first, first_envelope = _land_waiting(tmp_path, forge, _FakeClock(), monkeypatch)
    assert first.verdict == DispatchLandingVerdict.REFUSED
    assert forge.merge_calls == [] and forge.closed == []

    forge.steps = [(_run("Detectors / scripts-suite"),)]
    second, second_envelope = _land_waiting(tmp_path, forge, _FakeClock(), monkeypatch)
    assert second.verdict == DispatchLandingVerdict.LANDED
    assert forge.merge_calls == ["abc123"]
    assert _codes(first_envelope) == ["MRS-DISP-056"]
    assert _codes(second_envelope) == []


def test_the_wait_uses_the_policy_declared_bounds(tmp_path: Path, monkeypatch) -> None:
    forge, clock = _ChecksForge(_PENDING), _FakeClock()
    result, envelope = _land_waiting(
        tmp_path,
        forge,
        clock,
        monkeypatch,
        dispatch={"landing_check_poll_seconds": 5, "landing_check_timeout_minutes": 0.25},
    )
    assert result.verdict == DispatchLandingVerdict.REFUSED
    assert clock.sleeps == [5.0] * 3
    assert len(forge.reads) == 4
    assert "0.25 minute(s)" in envelope.findings[0].message


def test_the_wait_reads_the_post_reconcile_head_not_the_stale_one(tmp_path: Path, monkeypatch) -> None:
    """The spec-surface reconcile pushes a new commit, so the head whose checks gate the merge is the
    POST-reconcile tip -- the wait must read that sha, the one `forge.merge_pr` is pinned to."""
    forge, clock = _ChecksForge(_GREEN), _FakeClock()
    result, envelope = _land_waiting(
        tmp_path,
        forge,
        clock,
        monkeypatch,
        vcs=_ReconcileVcs(merged=False, changed=("src/a.py",)),
        surface=(_SurfaceFinding("drift", "--write-baseline --spec pyforge-marshal/spec-alpha", "src/a.py"),),
    )
    assert result.verdict == DispatchLandingVerdict.LANDED
    assert _codes(envelope) == ["MRS-DISP-047"]  # the reconcile ran: it pushed the commit whose checks gate the merge
    assert forge.reads == ["post-reconcile-sha"]
    assert forge.merge_calls == ["post-reconcile-sha"]


def test_the_wait_runs_after_the_other_pre_merge_refusals_not_before(tmp_path: Path, monkeypatch) -> None:
    """The wait sits immediately before `forge.merge_pr`: a landing the spec-surface reconcile already
    refuses (MRS-DISP-048) never polls the forge for checks."""
    forge, clock = _ChecksForge(_GREEN), _FakeClock()
    result, envelope = _land_waiting(
        tmp_path,
        forge,
        clock,
        monkeypatch,
        vcs=_ReconcileVcs(merged=False, changed=("src/mine.py",)),
        surface=(
            _SurfaceFinding("drift", "--write-baseline --spec pyforge-marshal/spec-shared", "src/mine.py"),
            _SurfaceFinding("drift", "--write-baseline --spec pyforge-marshal/spec-shared", "src/not-mine.py"),
        ),
    )
    assert result.verdict == DispatchLandingVerdict.REFUSED
    assert _codes(envelope) == ["MRS-DISP-048"]
    assert forge.reads == []
    assert "landing_checks" not in envelope.data


def test_the_checks_record_survives_a_failed_merge(tmp_path: Path, monkeypatch) -> None:
    """A merge that fails AFTER a green wait (MRS-DISP-020) still reports what was waited on."""
    forge = _BrokenChecksForge(_GREEN)
    result, envelope = _land_waiting(tmp_path, forge, _FakeClock(), monkeypatch)
    assert result.verdict == DispatchLandingVerdict.REFUSED
    assert "MRS-DISP-020" in _codes(envelope)
    assert envelope.data["landing_checks"]["outcome"] == "green"


class _BrokenChecksForge(_ChecksForge):
    def merge_pr(self, repo, number, strategy, *, expected_head_sha, delete_branch, subject):
        raise ForgeCommandError("merge blocked")


def test_default_clock_is_real_time_but_a_green_head_never_sleeps(tmp_path: Path, monkeypatch) -> None:
    """No injected clock: a green head returns on its first poll, never reaching `time.sleep`."""
    worktree = tmp_path / "wt"
    worktree.mkdir()
    result, envelope = execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key="80-1-example",
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        vcs=FakeVcs(merged=False),
        forge=FakeForge(),
        process=FakeProcess(),
    )
    assert result.verdict == DispatchLandingVerdict.LANDED
    assert envelope.data["landing_checks"]["outcome"] == "green"


def test_the_landing_checks_record_round_trips_through_the_journal_resolver(tmp_path: Path, monkeypatch) -> None:
    forge, clock = _ChecksForge(_PENDING, _GREEN), _FakeClock()
    _, envelope = _land_waiting(tmp_path, forge, clock, monkeypatch)
    payload = {"landing_checks": envelope.to_json_dict()["data"]["landing_checks"]}
    assert resolve_landing_checks_from_payload(payload) == envelope.data["landing_checks"]


def test_mutation_without_the_wait_a_red_head_lands_green(tmp_path: Path, monkeypatch) -> None:
    """Mutation test: stubbing the wait to a no-op lets the red fixture of
    `test_landing_refuses_on_a_red_run_names_it_and_leaves_the_pr_open` merge -- proving THIS wait,
    not some other mechanism, is what refuses it (and that the new tests above fail without it)."""
    from pyforge.marshal import dispatch_land

    monkeypatch.setattr(
        dispatch_land,
        "_wait_for_landing_checks",
        lambda **_kwargs: dispatch_land._LandingChecksOutcome(finding=None, record={}),
    )
    forge = _ChecksForge((_run("Detectors / scripts-suite", conclusion="failure"),))
    result, envelope = _land_waiting(tmp_path, forge, _FakeClock(), monkeypatch)
    assert result.verdict == DispatchLandingVerdict.LANDED
    assert forge.merge_calls == ["abc123"]
    assert "MRS-DISP-056" not in _codes(envelope)


# --------------------------------------------------------------------------
# Review loop 1 (Story 80.1): the real default clock, the wait tick, the union-healed head
# --------------------------------------------------------------------------


class _GuardedClock(_FakeClock):
    """A fake clock that fails loudly instead of hanging: a wait whose sleep does nothing never
    reaches its timeout, so a mutation of the sleep must read as a red test, not a stuck suite."""

    def monotonic(self) -> float:
        self.reads = getattr(self, "reads", 0) + 1
        if self.reads > 500:
            raise AssertionError("the check wait did not terminate -- nothing advanced the clock")
        return super().monotonic()


def test_without_clock_seams_the_real_time_sleep_receives_the_poll_interval(tmp_path: Path, monkeypatch) -> None:
    """No `sleep`/`monotonic` injected: the defaults are `time.sleep`/`time.monotonic`. The module's
    own clock functions are swapped for a fake for the duration, so a pending head waits through
    the DEFAULT sleep -- a default that sleeps nothing (the mutation) turns this red."""
    forge, clock = _ChecksForge(_PENDING), _GuardedClock()
    with monkeypatch.context() as patched:
        patched.setattr(time, "sleep", clock.sleep)
        patched.setattr(time, "monotonic", clock.monotonic)
        result, envelope = _land_waiting(
            tmp_path,
            forge,
            clock,
            monkeypatch,
            dispatch={"landing_check_poll_seconds": 20, "landing_check_timeout_minutes": 1},
            seams=False,
        )
    assert result.verdict == DispatchLandingVerdict.REFUSED
    assert clock.sleeps == [20.0, 20.0, 20.0]
    assert _codes(envelope) == ["MRS-DISP-057"]


def _ticking(clock: _FakeClock) -> tuple[list[float], object]:
    """``(ticks, on_wait_tick)``: every tick records the fake clock's reading."""
    ticks: list[float] = []
    return ticks, lambda: ticks.append(clock.now)


def test_the_wait_ticks_after_every_poll(tmp_path: Path, monkeypatch) -> None:
    """The supervisor's heartbeat rides this tick: with the default 60 s poll it fires once per
    poll -- after each read, none extra in between."""
    forge, clock = _ChecksForge(_PENDING), _FakeClock()
    ticks, on_wait_tick = _ticking(clock)
    _land_waiting(
        tmp_path, forge, clock, monkeypatch, dispatch={"landing_check_timeout_minutes": 3}, on_wait_tick=on_wait_tick
    )
    assert len(forge.reads) == 4
    assert ticks == [5_000.0, 5_060.0, 5_120.0, 5_180.0]


def test_a_poll_interval_shorter_than_a_minute_ticks_at_that_interval(tmp_path: Path, monkeypatch) -> None:
    forge, clock = _ChecksForge(_PENDING), _FakeClock()
    ticks, on_wait_tick = _ticking(clock)
    _land_waiting(
        tmp_path,
        forge,
        clock,
        monkeypatch,
        dispatch={"landing_check_poll_seconds": 20, "landing_check_timeout_minutes": 1},
        on_wait_tick=on_wait_tick,
    )
    assert [b - a for a, b in zip(ticks, ticks[1:])] == [20.0, 20.0, 20.0]


def test_a_long_poll_interval_is_sliced_so_the_wait_still_ticks_every_minute(tmp_path: Path, monkeypatch) -> None:
    """`landing_check_poll_seconds = 150` would sleep 150 s in one piece -- past the portal's 300 s
    heartbeat limit within two polls. The sleep is sliced and ticks between the slices: a tick at
    least every `min(poll_seconds, 60)` seconds, whatever the operator sets."""
    forge, clock = _ChecksForge(_PENDING), _FakeClock()
    ticks, on_wait_tick = _ticking(clock)
    result, _ = _land_waiting(
        tmp_path,
        forge,
        clock,
        monkeypatch,
        dispatch={"landing_check_poll_seconds": 150, "landing_check_timeout_minutes": 5},
        on_wait_tick=on_wait_tick,
    )
    assert result.verdict == DispatchLandingVerdict.REFUSED
    assert clock.sleeps == [60.0, 60.0, 30.0, 60.0, 60.0, 30.0]
    assert len(forge.reads) == 3  # the polls themselves still land every 150 s
    assert ticks == [5_000.0, 5_060.0, 5_120.0, 5_150.0, 5_210.0, 5_270.0, 5_300.0]
    assert max(b - a for a, b in zip(ticks, ticks[1:])) <= 60.0


def test_a_landing_driven_without_a_tick_waits_exactly_as_before(tmp_path: Path, monkeypatch) -> None:
    """The CLI landing path has no run to keep alive and passes no tick."""
    forge, clock = _ChecksForge(_PENDING, _GREEN), _FakeClock()
    result, envelope = _land_waiting(tmp_path, forge, clock, monkeypatch)
    assert result.verdict == DispatchLandingVerdict.LANDED
    assert clock.sleeps == [60.0]
    assert envelope.data["landing_checks"]["polls"] == 2


# --- the head a union heal pushes ---------------------------------------------------------------------

_LEDGER_REL = _DW_LEDGER_REL
_FAILED_SCRIPTS = (_run("Detectors / scripts-suite", conclusion="failure"),)


def _heal_vcs() -> HealCapableVcs:
    """`origin/main` and the branch each added a ledger row: the first merge fails, the union heal
    pushes `healed222` (a head CI has never seen) and retries the merge on it."""
    return HealCapableVcs(
        conflict_paths=(_LEDGER_REL,),
        main_ledger=_ledger_yaml(("28-19-x", "done")),
        branch_ledger=_ledger_yaml(("28-20-y", "backlog")),
    )


class _HealChecksForge(HealRetryForge):
    """The first merge fails (so the landing heals); `check_runs` answers per head sha, one scripted
    step per read, the last repeating. Records every read, merge and close."""

    def __init__(self, **by_head: list[object]) -> None:
        super().__init__()
        self.by_head = by_head
        self.reads: list[str] = []
        self.merged_heads: list[str] = []
        self.closed: list[int] = []

    def check_runs(self, repo, ref):
        self.reads.append(ref.value)
        steps = self.by_head[ref.value]
        step = steps.pop(0) if len(steps) > 1 else steps[0]
        if isinstance(step, Exception):
            raise step
        return step

    def merge_pr(self, repo, number, strategy, *, expected_head_sha, delete_branch, subject):
        self.merged_heads.append(expected_head_sha.value)
        super().merge_pr(
            repo, number, strategy, expected_head_sha=expected_head_sha, delete_branch=delete_branch, subject=subject
        )

    def close_pr(self, repo, number):
        self.closed.append(number)


def test_the_union_healed_head_is_waited_on_before_the_retried_merge(tmp_path: Path, monkeypatch) -> None:
    """The head the heal pushes is a new commit: its runs are read (here pending, then green) and
    only then does the retried merge run -- on THAT sha. The journal records both heads."""
    forge = _HealChecksForge(abc123=[_GREEN], healed222=[_PENDING, _GREEN])
    clock = _FakeClock()
    ticks, on_wait_tick = _ticking(clock)
    result, envelope = _land_waiting(tmp_path, forge, clock, monkeypatch, vcs=_heal_vcs(), on_wait_tick=on_wait_tick)
    assert result.verdict == DispatchLandingVerdict.LANDED
    assert _codes(envelope) == []
    assert envelope.data["ledger_union_heal"] is True
    assert forge.reads == ["abc123", "healed222", "healed222"]
    assert forge.merged_heads == ["abc123", "healed222"]
    assert clock.sleeps == [60.0]
    assert len(ticks) == 3  # one per poll, across both heads
    record = envelope.data["landing_checks"]
    assert (record["head_sha"], record["outcome"], record["polls"]) == ("abc123", "green", 1)
    heal = record["heal"]
    assert (heal["head_sha"], heal["outcome"], heal["polls"], heal["waited_seconds"]) == ("healed222", "green", 2, 60.0)
    assert [run["conclusion"] for run in heal["runs"]] == ["success", "success"]


def test_a_union_healed_landing_reports_the_healed_head_not_the_pre_heal_one(tmp_path: Path, monkeypatch) -> None:
    """The retried merge landed the head the heal pushed (`healed222`), so `merge_sha` and
    `data["head_sha"]` name it -- the pre-heal head (`abc123`) is not what is on `main`."""
    forge = _HealChecksForge(abc123=[_GREEN], healed222=[_GREEN])
    result, envelope = _land_waiting(tmp_path, forge, _FakeClock(), monkeypatch, vcs=_heal_vcs())
    assert result.verdict == DispatchLandingVerdict.LANDED
    assert forge.merged_heads == ["abc123", "healed222"]
    assert result.merge_sha == "healed222"
    assert envelope.data["head_sha"] == "healed222"
    assert envelope.data["landing_checks"]["head_sha"] == "abc123"  # the first wait still names its own head


def test_a_local_main_advance_still_reports_the_pre_heal_head(tmp_path: Path, monkeypatch) -> None:
    """The local-`main` advance merges the head the pre-merge wait cleared: nothing to re-point."""
    result, envelope = _land_waiting(tmp_path, _DirtyChecksForge(), _FakeClock(), monkeypatch, vcs=DirtyHealVcs())
    assert result.verdict == DispatchLandingVerdict.LANDED
    assert envelope.data["local_main_advance"] is True
    assert result.merge_sha == "abc123"
    assert envelope.data["head_sha"] == "abc123"


@pytest.mark.parametrize("conclusion", ["failure", "cancelled", "timed_out", "action_required"])
def test_a_red_union_healed_head_refuses_with_the_checks_finding_and_never_retries_the_merge(
    tmp_path: Path, monkeypatch, conclusion: str
) -> None:
    forge = _HealChecksForge(abc123=[_GREEN], healed222=[(_run("Detectors / scripts-suite", conclusion=conclusion),)])
    result, envelope = _land_waiting(tmp_path, forge, _FakeClock(), monkeypatch, vcs=_heal_vcs())
    assert result.verdict == DispatchLandingVerdict.REFUSED
    assert result.pr_number == 42
    assert _codes(envelope) == ["MRS-DISP-056"]  # not MRS-DISP-020: the first merge's failure is not the story
    assert f"Detectors / scripts-suite ({conclusion})" in envelope.findings[0].message
    assert "healed222" in envelope.findings[0].message
    assert forge.merged_heads == ["abc123"]  # the retried merge never ran
    assert forge.closed == []
    assert "merged" not in envelope.data
    record = envelope.data["landing_checks"]
    assert (record["outcome"], record["heal"]["outcome"]) == ("green", "red")


def test_a_union_healed_head_still_pending_at_the_timeout_refuses_and_never_retries_the_merge(
    tmp_path: Path, monkeypatch
) -> None:
    forge = _HealChecksForge(abc123=[_GREEN], healed222=[_PENDING])
    clock = _FakeClock()
    result, envelope = _land_waiting(
        tmp_path, forge, clock, monkeypatch, vcs=_heal_vcs(), dispatch={"landing_check_timeout_minutes": 2}
    )
    assert result.verdict == DispatchLandingVerdict.REFUSED
    assert _codes(envelope) == ["MRS-DISP-057"]
    assert "Platform CI / platform-ci (in_progress)" in envelope.findings[0].message
    assert forge.merged_heads == ["abc123"]
    assert forge.closed == []
    assert clock.sleeps == [60.0, 60.0]  # the healed head's own 2-minute timeout
    assert envelope.data["landing_checks"]["heal"]["outcome"] == "timeout"


def test_a_union_healed_head_whose_checks_cannot_be_read_refuses_and_never_retries_the_merge(
    tmp_path: Path, monkeypatch
) -> None:
    forge = _HealChecksForge(abc123=[_GREEN], healed222=[ForgeCommandError("HTTP 502")])
    result, envelope = _land_waiting(tmp_path, forge, _FakeClock(), monkeypatch, vcs=_heal_vcs())
    assert result.verdict == DispatchLandingVerdict.REFUSED
    assert _codes(envelope) == ["MRS-DISP-018"]
    assert forge.merged_heads == ["abc123"]
    assert envelope.data["landing_checks"]["heal"]["outcome"] == "read-error"


class _DirtyChecksForge(DirtyHealForge):
    """The merge always fails and GitHub reads DIRTY: the heal advances `main` locally with the head
    the pre-merge wait already cleared. Counts the check reads."""

    def __init__(self) -> None:
        super().__init__()
        self.reads: list[str] = []

    def check_runs(self, repo, ref):
        self.reads.append(ref.value)
        return _GREEN_RUNS


def test_the_local_main_advance_merges_the_head_already_cleared_and_waits_no_second_time(
    tmp_path: Path, monkeypatch
) -> None:
    forge = _DirtyChecksForge()
    result, envelope = _land_waiting(tmp_path, forge, _FakeClock(), monkeypatch, vcs=DirtyHealVcs())
    assert result.verdict == DispatchLandingVerdict.LANDED
    assert envelope.data["local_main_advance"] is True
    assert forge.reads == ["abc123"]  # one wait: the pre-merge one
    assert "heal" not in envelope.data["landing_checks"]


def test_mutation_without_the_heals_wait_a_red_union_head_lands(tmp_path: Path, monkeypatch) -> None:
    """Mutation test: the heal's `await_checks` hook is what gates the retried merge. Handing the
    heal no hook (the pre-review code) lets the red union head merge."""
    from pyforge.marshal import dispatch_land

    real_heal = dispatch_land.try_heal_dispatch_land_merge
    monkeypatch.setattr(
        dispatch_land,
        "try_heal_dispatch_land_merge",
        lambda **kwargs: real_heal(**{**kwargs, "await_checks": None}),
    )
    forge = _HealChecksForge(abc123=[_GREEN], healed222=[_FAILED_SCRIPTS])
    result, envelope = _land_waiting(tmp_path, forge, _FakeClock(), monkeypatch, vcs=_heal_vcs())
    assert result.verdict == DispatchLandingVerdict.LANDED
    assert forge.merged_heads == ["abc123", "healed222"]
    assert "MRS-DISP-056" not in _codes(envelope)


def _seed_hold_spec(worktree: Path, *, landing_review: str = "required") -> None:
    specs = worktree / "_bmad-output/projects/pyforge-marshal/planning-artifacts/specs"
    specs.mkdir(parents=True)
    (specs / "spec-83-18-hold-fixture.md").write_text(
        f"---\nlanding_review: {landing_review}\nstatus: built\n---\n\nbody\n",
        encoding="utf-8",
    )


_HOLD_STORY_KEY = "83-18-hold-fixture"


class _HeldDraftForge(FakeForge):
    """Story 94.2: simulates a draft PR an earlier held landing left open."""

    def __init__(
        self,
        *,
        open_is_draft: bool = True,
        pr_number: int = 2111,
        ready_raises: ForgeCommandError | None = None,
        ready_still_draft: bool = False,
    ) -> None:
        super().__init__()
        self.open_is_draft = open_is_draft
        self.pr_number = pr_number
        self.ready_raises = ready_raises
        self.ready_still_draft = ready_still_draft
        self.call_log: list[tuple[str, object]] = []
        self.merge_count = 0
        self.pr_is_draft = open_is_draft

    def find_open_pr(self, repo, head_branch):
        self.call_log.append(("find_open_pr", head_branch.value))
        if not self.open_is_draft and self.pr_number == 0:
            return None
        return PrInfo(
            number=self.pr_number,
            url=f"https://example/pr/{self.pr_number}",
            state="open",
            base="main",
            is_draft=self.open_is_draft,
        )

    def check_runs(self, repo, ref):
        self.call_log.append(("check_runs", ref.value))
        return _GREEN_RUNS

    def set_pr_draft(self, repo, number, *, draft: bool):
        self.call_log.append(("set_pr_draft", draft))
        if not draft and self.ready_raises is not None:
            raise self.ready_raises
        if not draft and self.ready_still_draft:
            return PrInfo(
                number=number,
                url=f"https://example/pr/{number}",
                state="open",
                base="main",
                is_draft=True,
            )
        return super().set_pr_draft(repo, number, draft=draft)

    def merge_pr(self, repo, number, strategy, *, expected_head_sha, delete_branch, subject):
        self.call_log.append(("merge_pr", expected_head_sha.value))
        if self.pr_is_draft:
            raise ForgeCommandError("cannot merge draft pull request")
        self.merge_count += 1
        return None


def _hold_land(
    tmp_path: Path,
    forge: FakeForge,
    *,
    landing_review: str = "required",
    hold_landing_cli: bool = False,
    spec_body: str | None = None,
    worktree_name: str = "wt",
) -> tuple:
    worktree = tmp_path / worktree_name
    worktree.mkdir()
    if spec_body is None:
        _seed_hold_spec(worktree, landing_review=landing_review)
    else:
        specs = worktree / "_bmad-output/projects/pyforge-marshal/planning-artifacts/specs"
        specs.mkdir(parents=True)
        (specs / "spec-83-18-hold-fixture.md").write_text(spec_body, encoding="utf-8")
    return execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key=_HOLD_STORY_KEY,
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        vcs=FakeVcs(merged=False),
        forge=forge,
        process=FakeProcess(),
        hold_landing_cli=hold_landing_cli,
    )


def _set_pr_draft_calls(forge: _HeldDraftForge) -> list[bool]:
    return [draft for name, draft in forge.call_log if name == "set_pr_draft"]


def test_execute_dispatch_land_marks_held_draft_ready_when_landing_review_passed(tmp_path: Path) -> None:
    forge = _HeldDraftForge()
    result, envelope = _hold_land(tmp_path, forge, landing_review="passed")

    assert result.verdict == DispatchLandingVerdict.LANDED
    assert forge.merge_count == 1
    assert _set_pr_draft_calls(forge) == [False]
    check_idx = max(i for i, (n, _) in enumerate(forge.call_log) if n == "check_runs")
    ready_idx = next(i for i, (n, _) in enumerate(forge.call_log) if n == "set_pr_draft")
    merge_idx = next(i for i, (n, _) in enumerate(forge.call_log) if n == "merge_pr")
    assert check_idx < ready_idx < merge_idx
    assert envelope.data.get("marked_ready_for_review") is True
    assert "MRS-DISP-018" not in _codes(envelope)
    assert "MRS-DISP-020" not in _codes(envelope)


def test_execute_dispatch_land_marks_ready_for_quoted_passed_and_hold_cli(tmp_path: Path) -> None:
    quoted = "---\nlanding_review: 'passed'\nstatus: in-progress\n---\n\nbody\n"
    forge = _HeldDraftForge()
    result, envelope = _hold_land(tmp_path, forge, spec_body=quoted)
    assert result.verdict == DispatchLandingVerdict.LANDED
    assert envelope.data.get("marked_ready_for_review") is True

    forge2 = _HeldDraftForge()
    result2, envelope2 = _hold_land(
        tmp_path, forge2, landing_review="passed", hold_landing_cli=True, worktree_name="wt-hold-cli"
    )
    assert result2.verdict == DispatchLandingVerdict.LANDED
    assert envelope2.data.get("marked_ready_for_review") is True


def test_execute_dispatch_land_refuses_merge_on_draft_without_passed_review(tmp_path: Path) -> None:
    forge = _HeldDraftForge()
    no_key = "---\nstatus: in-progress\n---\n\nbody\n"
    result, envelope = _hold_land(tmp_path, forge, spec_body=no_key)

    assert result.verdict == DispatchLandingVerdict.REFUSED
    assert False not in _set_pr_draft_calls(forge)
    assert "MRS-DISP-020" in _codes(envelope)
    assert envelope.data.get("marked_ready_for_review") is None


def test_execute_dispatch_land_skips_ready_when_pr_not_draft(tmp_path: Path) -> None:
    forge = _HeldDraftForge(open_is_draft=False)
    result, envelope = _hold_land(tmp_path, forge, landing_review="passed")

    assert result.verdict == DispatchLandingVerdict.LANDED
    assert _set_pr_draft_calls(forge) == []
    assert envelope.data.get("marked_ready_for_review") is None


def test_execute_dispatch_land_refuses_when_mark_ready_fails(tmp_path: Path) -> None:
    forge = _HeldDraftForge(ready_raises=ForgeCommandError("gh pr ready failed"))
    result, envelope = _hold_land(tmp_path, forge, landing_review="passed")

    assert result.verdict == DispatchLandingVerdict.REFUSED
    assert forge.merge_count == 0
    assert envelope.data.get("marked_ready_for_review") is None
    assert any(f.code == "MRS-DISP-018" for f in envelope.findings)
    assert any("2111" in f.message for f in envelope.findings if f.code == "MRS-DISP-018")

    forge2 = _HeldDraftForge(ready_still_draft=True)
    result2, envelope2 = _hold_land(tmp_path, forge2, landing_review="passed", worktree_name="wt-still-draft")
    assert result2.verdict == DispatchLandingVerdict.REFUSED
    assert forge2.merge_count == 0
    assert "MRS-DISP-018" in _codes(envelope2)


def test_execute_dispatch_land_never_marks_ready_before_green_checks(tmp_path: Path) -> None:
    class _RedChecksForge(_HeldDraftForge):
        def check_runs(self, repo, ref):
            self.call_log.append(("check_runs", ref.value))
            return (_run("Lint / ruff", conclusion="failure"),)

    forge = _RedChecksForge()
    result, envelope = _hold_land(tmp_path, forge, landing_review="passed")
    assert result.verdict == DispatchLandingVerdict.REFUSED
    assert "MRS-DISP-056" in _codes(envelope)
    assert False not in _set_pr_draft_calls(forge)
    assert forge.pr_is_draft is True


def test_execute_dispatch_land_holds_required_ready_pr_marks_draft_not_ready(tmp_path: Path) -> None:
    forge = _HeldDraftForge(open_is_draft=False)
    result, envelope = _hold_land(tmp_path, forge, landing_review="required")

    assert result.verdict == DispatchLandingVerdict.HELD_FOR_REVIEW
    assert _set_pr_draft_calls(forge) == [True]
    assert False not in _set_pr_draft_calls(forge)
    assert envelope.data.get("marked_ready_for_review") is None


def test_execute_dispatch_land_holds_required_existing_draft_without_set_pr_draft(tmp_path: Path) -> None:
    forge = _HeldDraftForge(open_is_draft=True)
    result, envelope = _hold_land(tmp_path, forge, landing_review="required")

    assert result.verdict == DispatchLandingVerdict.HELD_FOR_REVIEW
    assert _set_pr_draft_calls(forge) == []
    assert envelope.data.get("held_for_review") is True


def test_execute_dispatch_land_holds_with_draft_pr_when_landing_review_required(tmp_path: Path) -> None:
    worktree = tmp_path / "wt"
    worktree.mkdir()
    _seed_hold_spec(worktree)
    forge = FakeForge()
    process = FakeProcess()

    result, envelope = execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key=_HOLD_STORY_KEY,
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        vcs=FakeVcs(merged=False),
        forge=forge,
        process=process,
    )

    assert result.verdict == DispatchLandingVerdict.HELD_FOR_REVIEW
    assert result.pr_number == 42
    assert forge.create_draft is True
    assert envelope.data.get("held_for_review") is True
    assert status_for(envelope.verdict) is Status.OK
    assert not landing_was_refused(tuple(f.to_json_dict() for f in envelope.findings))
    assert not any(f.code == "MRS-DISP-020" for f in envelope.findings)


def test_execute_dispatch_land_holds_when_hold_landing_cli_set(tmp_path: Path) -> None:
    worktree = tmp_path / "wt"
    worktree.mkdir()
    forge = FakeForge()

    result, envelope = execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key="22-4-example",
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        vcs=FakeVcs(merged=False),
        forge=forge,
        process=FakeProcess(),
        hold_landing_cli=True,
    )

    assert result.verdict == DispatchLandingVerdict.HELD_FOR_REVIEW
    assert forge.create_draft is True
    assert status_for(envelope.verdict) is Status.OK


def test_execute_dispatch_land_merges_after_landing_review_passed(tmp_path: Path) -> None:
    worktree = tmp_path / "wt"
    worktree.mkdir()
    _seed_hold_spec(worktree, landing_review="passed")
    forge = FakeForge()

    result, envelope = execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key=_HOLD_STORY_KEY,
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        vcs=FakeVcs(merged=False),
        forge=forge,
        process=FakeProcess(),
    )

    assert result.verdict == DispatchLandingVerdict.LANDED
    assert forge.create_draft is False


def test_mutation_without_hold_path_merges_when_landing_review_required(tmp_path: Path, monkeypatch) -> None:
    """Mutation guard (Story 83.18): hold rule removed → landing merges."""
    import pyforge.marshal.dispatch_land as dispatch_land_mod

    monkeypatch.setattr(dispatch_land_mod, "resolve_hold_dispatch_landing", lambda **kwargs: False)
    worktree = tmp_path / "wt"
    worktree.mkdir()
    _seed_hold_spec(worktree)
    forge = FakeForge()

    result, _ = execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key=_HOLD_STORY_KEY,
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        vcs=FakeVcs(merged=False),
        forge=forge,
        process=FakeProcess(),
    )

    assert result.verdict == DispatchLandingVerdict.LANDED


# --- Story 22.19: the landing builds and passes the flag-registry healed-tree check -------------------

_FLAG_PATHS = (
    "/".join(("src", "platform", "config", "flag-overlays.json")),
    "/".join(("src", "platform", "config", "flags.json")),
)


def _flags_doc(*keys: str, story: str = "s") -> str:
    import json

    entry = {
        "state": "ENABLED",
        "variants": {"on": True, "off": False},
        "defaultVariant": "off",
        "metadata": {"story": story},
    }
    return json.dumps({"flags": {k: dict(entry) for k in keys}}, indent=2) + "\n"


class _FlagRegistryVcs(HealCapableVcs):
    """Main added one flag key and the branch another (or the same one, differently): the two JSON
    registry files conflict. Story 96.3 dropped the Python tables from the mechanical set."""

    def __init__(self, *, main_story: str = "s", branch_story: str = "s", same_key: bool = False) -> None:
        super().__init__(conflict_paths=_FLAG_PATHS, main_ledger="", branch_ledger="")
        self.main_story, self.branch_story, self.same_key = main_story, branch_story, same_key

    def file_text_at_ref(self, repo_root: Path, ref: str, path: str):
        if path != "/".join(("src", "platform", "config", "flags.json")):
            if path == "/".join(("src", "platform", "config", "flag-overlays.json")):
                import json

                keys = {"base000": [], "refs/remotes/origin/main": ["k1"]}.get(ref, ["k1" if self.same_key else "k2"])
                return (
                    json.dumps({e: {k: "on" for k in keys} for e in ("dev", "staging", "production")}, indent=2) + "\n"
                )
            return ""
        if ref == "base000":
            return _flags_doc()
        if ref == "refs/remotes/origin/main":
            return _flags_doc("k1", story=self.main_story)
        return _flags_doc("k1" if self.same_key else "k2", story=self.branch_story)

    def merge_file_diff3(self, repo_root: Path, base_text: str, main_text: str, branch_text: str) -> str:
        return "_SHIPPED_BOOLEANS = {\n    'k1': True,\n    'k2': True,\n}\nexpected = {}\n"


class _FlagCheckProcess:
    """Records every command with its cwd; ``fail_on`` makes the command whose argv holds that word exit 1."""

    def __init__(self, *, fail_on: str | None = None) -> None:
        self.calls: list[tuple[list[str], Path, float | None]] = []
        self.fail_on = fail_on

    def run(self, tokens, *, cwd: Path, timeout_s: float | None = None):
        self.calls.append((list(tokens), cwd, timeout_s))
        if self.fail_on is not None and self.fail_on in tokens:
            return ProcessResult(returncode=1, stdout="FAIL flag-gate: pyforge.k2 has no owner\n", stderr="")
        return ProcessResult(returncode=0, stdout="", stderr="")


def _flag_land(tmp_path: Path, vcs: _FlagRegistryVcs, process: _FlagCheckProcess):
    worktree = tmp_path / "wt"
    worktree.mkdir()
    forge = HealRetryForge()
    result, envelope = execute_dispatch_land(
        project_slug="pyforge-marshal",
        story_key="22-19-example",
        worktree=worktree,
        repo_root=tmp_path,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        vcs=vcs,
        forge=forge,
        process=process,
    )
    return result, envelope, forge, worktree


def test_execute_dispatch_land_heals_the_flag_registry_and_runs_the_three_checks_before_the_push(
    tmp_path: Path,
) -> None:
    vcs, process = _FlagRegistryVcs(), _FlagCheckProcess()
    pushes_at_check: list[list[str]] = []
    run = process.run

    def recording_run(tokens, *, cwd, timeout_s=None):
        if tokens[0] == "pixi":
            pushes_at_check.append(list(vcs.pushed))
        return run(tokens, cwd=cwd, timeout_s=timeout_s)

    process.run = recording_run  # type: ignore[method-assign]

    result, envelope, forge, worktree = _flag_land(tmp_path, vcs, process)

    assert result.verdict == DispatchLandingVerdict.LANDED
    assert not any(f.code == "MRS-DISP-038" for f in envelope.findings)
    assert forge.merge_calls == 2
    assert [sorted(res) for _, _, res in vcs.merges] == [sorted(_FLAG_PATHS)]  # one merge resolves both JSON files
    pixi = [(argv, cwd) for argv, cwd, _t in process.calls if argv[0] == "pixi"]
    assert [argv[4:] for argv, _ in pixi] == [
        ["pyforge-guild", "flag-gate-check"],
        [
            "pyforge-core",
            "pytest",
            "/".join(("src", "shared", "packages", "pyforge-core", "tests", "unit", "test_flags.py")),
            "-q",
        ],
        [
            "platform-ci-test",
            "env",
            "-u",
            "PYTHONSAFEPATH",
            "python",
            "-m",
            "pytest",
            "tests/test_openfeature_file_flags.py",
            "-q",
            "-p",
            "no:cacheprovider",
        ],
    ]
    assert [cwd for _, cwd in pixi] == [worktree, worktree, worktree / "src" / "platform"]
    branch = "dispatch/pyforge-marshal/22.19"
    # the landing's own pre-merge push is the only one when each check runs; the heal's push comes after
    assert pushes_at_check == [[branch]] * 3
    assert vcs.pushed == [branch, branch]


def test_execute_dispatch_land_refuses_with_mrs_disp_038_when_a_flag_check_fails(tmp_path: Path) -> None:
    vcs, process = _FlagRegistryVcs(), _FlagCheckProcess(fail_on="flag-gate-check")

    result, envelope, forge, _worktree = _flag_land(tmp_path, vcs, process)

    assert result.verdict == DispatchLandingVerdict.REFUSED
    finding = next(f for f in envelope.findings if f.code == "MRS-DISP-038")
    assert "flag-gate-check" in finding.message and "exited 1" in finding.message
    assert "FAIL flag-gate: pyforge.k2 has no owner" in finding.message
    assert forge.merge_calls == 1  # the first merge only: the heal never retried
    assert vcs.pushed == [
        "dispatch/pyforge-marshal/22.19"
    ]  # only the landing's own pre-merge push: the heal pushed nothing
    assert len([c for c in process.calls if c[0][0] == "pixi"]) == 1  # the first failure stopped the check


def test_execute_dispatch_land_names_the_registry_file_and_key_it_cannot_union(tmp_path: Path) -> None:
    vcs = _FlagRegistryVcs(main_story="main's", branch_story="branch's", same_key=True)
    process = _FlagCheckProcess()

    result, envelope, forge, _worktree = _flag_land(tmp_path, vcs, process)

    assert result.verdict == DispatchLandingVerdict.REFUSED
    finding = next(f for f in envelope.findings if f.code == "MRS-DISP-038")
    assert "src/platform/config/flags.json (key flags.k1)" in finding.message
    assert forge.merge_calls == 1 and vcs.merges == []
    assert vcs.pushed == ["dispatch/pyforge-marshal/22.19"]  # the landing's own pre-merge push only
    assert [c for c in process.calls if c[0][0] == "pixi"] == []
