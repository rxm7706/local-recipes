"""Unit tests for ``cli/deploy.py`` (``marshal deploy land-story``, ``batch-pr`` and
``reconcile-completions``; marshal Story 139.25 retired ``promote``, ``recover-spec`` and
``refresh-feed``, AD-13/AD-24/AD-29/AD-33). ``VcsPort`` is faked (no real git process needed
to prove the CLI's own orchestration -- real ``git`` behavior is proven by
``test_vcs_git.py``); filesystem I/O runs against a REAL ``tmp_path`` via
the real ``LocalFs`` (matches ``test_vcs_git.py``'s own "real I/O, not
heavy mocking" convention -- directory enumeration in ``cli/deploy.py``
uses plain ``pathlib.glob`` with no ``FsPort`` counterpart, so a fake
filesystem would need to fake glob too).
"""

from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path

import pytest

from pyforge.marshal.adapters.fs_local import LocalFs
from pyforge.marshal.adapters.vcs_git import GitVcs, VcsCommandError
from pyforge.marshal.cli import deploy as deploy_module

_VALID_SPEC = "---\ntitle: 'x'\nstatus: 'shipped'\n---\n\nbody\n"


class _FakeVcs:
    """A minimal ``VcsPort`` stand-in exposing only ``commit_subjects``/
    ``commit_paths`` and the land-story reads -- the methods ``cli/deploy.py``
    calls."""

    def __init__(
        self,
        *,
        main_subjects: tuple[str, ...] = (),
        origin_subjects: tuple[str, ...] = (),
        origin_raises: bool = False,
        main_raises: bool = False,
        commit_raises: bool = False,
        existing_branches: frozenset = frozenset(),
        branch_exists_raises: bool = False,
        merge_base_sha: str = "base-sha",
        merge_base_raises: bool = False,
        merge_branch_sha: str = "merge-sha",
        merge_branch_raises: bool = False,
        window_subjects: tuple[str, ...] = (),
        window_subjects_raises: bool = False,
        resolve_ref_sha: str = "branch-tip-sha",
        resolve_ref_raises: bool = False,
        resolve_ref_sequence: list[str] | None = None,
        changed_paths: tuple[str, ...] = (),
        changed_files_raises: bool = False,
        worktree_head_sha: str | None = None,
        worktree_head_sha_raises: bool = False,
    ) -> None:
        self.main_subjects = main_subjects
        self.origin_subjects = origin_subjects
        self.origin_raises = origin_raises
        self.main_raises = main_raises
        self.commit_raises = commit_raises
        self.commit_calls: list[tuple[tuple, str]] = []
        # Every tracked path this fake reports as carrying uncommitted
        # state -- default empty, so a tracked file is "clean" (committed)
        # by default, matching real git's behavior for a file nobody has
        # touched since its own commit.
        self.existing_branches = existing_branches
        self.branch_exists_raises = branch_exists_raises
        self.merge_base_sha = merge_base_sha
        self.merge_base_raises = merge_base_raises
        self.merge_branch_sha = merge_branch_sha
        self.merge_branch_raises = merge_branch_raises
        self.merge_branch_calls: list[tuple[str, str, str]] = []
        self.window_subjects = window_subjects
        self.window_subjects_raises = window_subjects_raises
        self.resolve_ref_sha = resolve_ref_sha
        self.resolve_ref_raises = resolve_ref_raises
        self.resolve_ref_sequence = list(resolve_ref_sequence) if resolve_ref_sequence is not None else None
        self.resolve_ref_calls: list[str] = []
        self.changed_paths = changed_paths
        self.changed_files_raises = changed_files_raises
        # `None` (the default) mirrors `resolve_ref_sha` -- most batch-pr
        # tests don't care about this new P5 precondition, so the fake
        # answers "the worktree IS at the branch tip" by matching whatever
        # `resolve_ref` itself returns, unless a test explicitly wants a
        # mismatch.
        self._worktree_head_sha = worktree_head_sha
        self.worktree_head_sha_raises = worktree_head_sha_raises

    def worktree_head_sha(self, worktree_path):
        if self.worktree_head_sha_raises:
            raise VcsCommandError("git rev-parse HEAD failed")
        if self._worktree_head_sha is not None:
            return self._worktree_head_sha
        return self.resolve_ref_sha

    def changed_files(self, repo_root, worktree_path, *, base):
        if self.changed_files_raises:
            raise VcsCommandError("git diff --name-status failed")
        return self.changed_paths

    def commit_subjects(self, repo_root, ref):
        if ref == "refs/remotes/origin/main":
            if self.origin_raises:
                raise VcsCommandError("no origin remote configured")
            return self.origin_subjects
        if ref == "refs/heads/main":
            if self.main_raises:
                raise VcsCommandError("corrupted repo, no main")
            return self.main_subjects
        # Story 4.3's own land-story conformance audit calls with a git
        # revision-range ref ("<since>..<merge_sha>") -- any other ref
        # shape is this fixture's window-subjects case.
        if self.window_subjects_raises:
            raise VcsCommandError("cannot enumerate the conformance window")
        return self.window_subjects

    def commit_paths(self, repo_root, paths, message):
        if self.commit_raises:
            raise VcsCommandError("git commit failed")
        self.commit_calls.append((paths, message.text))
        return "deadbeef"

    # --- Story 4.3 (`marshal deploy land-story`) additions -----------------

    def repo_common_root(self, start):
        return Path("/fake-repo-root")

    def branch_exists(self, repo_root, branch):
        if self.branch_exists_raises:
            raise VcsCommandError("git rev-parse --verify failed")
        return branch in self.existing_branches

    def merge_base(self, repo_root, a, b):
        if self.merge_base_raises:
            raise VcsCommandError("cannot find a merge base")
        return self.merge_base_sha

    def merge_branch(self, repo_root, branch, *, into, subject):
        self.merge_branch_calls.append((branch, into, subject))
        if self.merge_branch_raises:
            raise VcsCommandError("merge conflict")
        return self.merge_branch_sha

    def resolve_ref(self, repo_root, ref):
        self.resolve_ref_calls.append(ref)
        if self.resolve_ref_raises:
            raise VcsCommandError("git rev-parse --verify failed")
        if self.resolve_ref_sequence is not None:
            index = len(self.resolve_ref_calls) - 1
            if index < len(self.resolve_ref_sequence):
                return self.resolve_ref_sequence[index]
            return self.resolve_ref_sequence[-1]
        return self.resolve_ref_sha


def _args(*, project: str = "acme", format: str = "json") -> argparse.Namespace:
    return argparse.Namespace(project=project, format=format)


def _write_tier3_spec(tmp_path, slug: str, filename_key: str, text: str) -> None:
    """A spec a pre-move session left in the station's Tier-3 folder: nothing under test reads it since marshal Story
    139.25, and a test writes one to show that it stays untouched."""
    tier3_dir = tmp_path / "_bmad-output" / "projects" / slug / "implementation-artifacts"
    tier3_dir.mkdir(parents=True, exist_ok=True)
    (tier3_dir / f"spec-{filename_key}.md").write_text(text, encoding="utf-8")


@pytest.fixture(autouse=True)
def _no_active_project_env(monkeypatch):
    monkeypatch.delenv("BMAD_ACTIVE_PROJECT", raising=False)


# =====================================================================
# Story 4.6 -- deploy idempotence and reconciliation of open intents
# (AD-6/AD-21/AD-28): a crashed prior run's lone intent, the shape each
# action's own pre-action reconciliation reads.
# =====================================================================


def _write_open_intent(
    tmp_path,
    slug: str,
    *,
    run_id: str,
    kind: str,
    story_keys: list[str],
    counter: int = 0,
    writer_id: str = "prior-crashed-run",
) -> dict:
    """Simulate a crashed prior invocation: a lone ``intent`` entry, with no
    matching ``outcome``, in its OWN run directory -- the exact shape a
    process killed between the irreversible action succeeding and this
    process journaling its own outcome would leave behind."""
    run_dir = tmp_path / "_bmad-output" / "projects" / slug / "implementation-artifacts" / "runs" / run_id
    run_dir.mkdir(parents=True, exist_ok=True)
    entry = {
        "id": {"writer_id": writer_id, "counter": counter},
        "ts": "2026-08-01T00:00:00.000Z",
        "run_id": run_id,
        "kind": kind,
        "phase": "intent",
        "payload": {"action": "prior-attempt", "story_keys": story_keys},
    }
    (run_dir / "journal.jsonl").write_text(json.dumps(entry) + "\n", encoding="utf-8")
    return entry


# =====================================================================
# ``marshal deploy land-story`` (Story 4.3, FR-27/AD-24/AD-34).
# =====================================================================

from pyforge.marshal.cli import gate as gate_module  # noqa: E402
from pyforge.marshal.core.identity import normalize, render_merge_subject  # noqa: E402
from pyforge.marshal.core.model import Verdict, build_envelope  # noqa: E402
from pyforge.marshal.core.policy import DEFAULT_POLICY  # noqa: E402

#: Story 50.4/FR-191 CAP-247: the repo default now carries a `{slug}`
#: placeholder ("Merge {slug}/{key} into main") -- every fixture below that
#: represents a conforming, already-rendered merge subject for the "acme"
#: project must include the "acme/" segment to still classify.
_DEFAULT_MERGE_SUBJECT_TEMPLATE = str(DEFAULT_POLICY["merge_subject_template"])


def _land_args(
    *,
    slug: str = "acme",
    key: str = "4.3",
    justification: str | None = "landed manually, review did not converge",
    since: str | None = None,
    format: str = "json",
) -> argparse.Namespace:
    return argparse.Namespace(slug=slug, key=key, justification=justification, since=since, format=format)


def _fake_evaluate_gate(*, verdict: Verdict, findings: tuple = ()):
    def _evaluate(args, *, process, vcs, fs, record=None, clock=None):
        return build_envelope(
            command="gate evaluate",
            verdict=verdict,
            data={"scope": "policy-seed-only"},
            findings=findings,
        )

    return _evaluate


def _must_not_be_called(*_args, **_kwargs):
    raise AssertionError("evaluate_gate must not be called")


def _find_land_journal_lines(tmp_path: Path, slug: str) -> list[dict]:
    runs_dir = tmp_path / "_bmad-output" / "projects" / slug / "implementation-artifacts" / "runs"
    lines: list[dict] = []
    for journal_path in sorted(runs_dir.glob("*/journal.jsonl")):
        for raw in journal_path.read_text(encoding="utf-8").splitlines():
            if raw.strip():
                lines.append(json.loads(raw))
    return lines


def test_land_story_refuses_missing_justification_before_any_gate_run(tmp_path, capsys, monkeypatch):
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    monkeypatch.setattr(gate_module, "evaluate_gate", _must_not_be_called)
    vcs = _FakeVcs()

    exit_code = deploy_module.run_land_story(_land_args(justification=None), vcs=vcs, fs=LocalFs())

    payload = json.loads(capsys.readouterr().out)
    codes = [finding["code"] for finding in payload["findings"]]
    assert "MRS-DEPLOY-006" in codes
    assert payload["verdict"] == "unevaluable"
    assert exit_code != 0
    assert vcs.merge_branch_calls == []


def test_land_story_refuses_empty_justification(tmp_path, capsys, monkeypatch):
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    monkeypatch.setattr(gate_module, "evaluate_gate", _must_not_be_called)
    vcs = _FakeVcs()

    exit_code = deploy_module.run_land_story(_land_args(justification="   "), vcs=vcs, fs=LocalFs())

    payload = json.loads(capsys.readouterr().out)
    codes = [finding["code"] for finding in payload["findings"]]
    assert "MRS-DEPLOY-006" in codes
    assert exit_code != 0


def test_land_story_refuses_when_the_station_branch_does_not_exist(tmp_path, capsys, monkeypatch):
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    monkeypatch.setattr(gate_module, "evaluate_gate", _must_not_be_called)
    vcs = _FakeVcs(existing_branches=frozenset())

    exit_code = deploy_module.run_land_story(_land_args(), vcs=vcs, fs=LocalFs())

    payload = json.loads(capsys.readouterr().out)
    codes = [finding["code"] for finding in payload["findings"]]
    assert "MRS-DEPLOY-007" in codes
    assert exit_code != 0
    assert vcs.merge_branch_calls == []


def test_land_story_refuses_when_gate_is_not_green(tmp_path, capsys, monkeypatch):
    """A gate-failed verdict must refuse the landing before any merge --
    no journal entry, no merge -- and the gate's own finding (naming which
    half failed) must be visible in this command's own report."""
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    gate_finding = {
        "code": "MRS-GATE-001",
        "severity": "error",
        "message": "verify command 'pytest -q' failed",
    }
    from pyforge.marshal.core.model import Finding, Severity

    monkeypatch.setattr(
        gate_module,
        "evaluate_gate",
        _fake_evaluate_gate(
            verdict=Verdict.GATE_FAILED,
            findings=(Finding(code="MRS-GATE-001", severity=Severity.ERROR, message=gate_finding["message"]),),
        ),
    )
    vcs = _FakeVcs(existing_branches=frozenset({"loop/acme"}))

    exit_code = deploy_module.run_land_story(_land_args(), vcs=vcs, fs=LocalFs())

    payload = json.loads(capsys.readouterr().out)
    codes = [finding["code"] for finding in payload["findings"]]
    assert "MRS-GATE-001" in codes
    assert payload["data"]["gate_verdict"] == "gate-failed"
    assert "merge_sha" not in payload["data"]
    assert exit_code != 0
    assert vcs.merge_branch_calls == []
    assert _find_land_journal_lines(tmp_path, "acme") == []


def test_land_story_merges_with_a_rendered_subject_and_journals_on_green(tmp_path, capsys, monkeypatch):
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    monkeypatch.setattr(gate_module, "evaluate_gate", _fake_evaluate_gate(verdict=Verdict.CLEAN))
    vcs = _FakeVcs(
        existing_branches=frozenset({"loop/acme"}),
        merge_base_sha="base-sha-123",
        merge_branch_sha="merge-sha-456",
        window_subjects=("Merge acme/4.3 into main",),
    )

    exit_code = deploy_module.run_land_story(_land_args(), vcs=vcs, fs=LocalFs())

    payload = json.loads(capsys.readouterr().out)
    assert exit_code == 0
    assert payload["verdict"] == "clean"
    expected_subject = render_merge_subject(normalize("4.3"), _DEFAULT_MERGE_SUBJECT_TEMPLATE, "acme")
    assert payload["data"]["subject"] == expected_subject
    assert payload["data"]["merge_sha"] == "merge-sha-456"
    assert payload["data"]["non_conforming_merges"] == []
    # merge_branch is handed branch's CAPTURED tip sha (P4), not the bare
    # branch name -- see `resolve_ref`'s default return above.
    assert vcs.merge_branch_calls == [("branch-tip-sha", "main", expected_subject)]

    # Story 4.6: `land-story` now also journals an intent/outcome pair
    # around `merge_branch` itself (AD-6), alongside the pre-existing
    # manual-landing observation entry -- three lines total, not one.
    journal_lines = _find_land_journal_lines(tmp_path, "acme")
    assert len(journal_lines) == 3
    observations = [line for line in journal_lines if line["phase"] == "observation"]
    assert len(observations) == 1
    payload_entry = observations[0]["payload"]
    assert payload_entry["story_key"] == "4.3"
    assert payload_entry["merge_sha"] == "merge-sha-456"
    assert payload_entry["gate_verdict"] == "clean"
    assert "landed manually" in payload_entry["justification"]
    assert observations[0]["kind"] == "manual-landing"

    merge_intents = [
        line for line in journal_lines if line["kind"] == "deploy-land-story-merge" and line["phase"] == "intent"
    ]
    merge_outcomes = [
        line for line in journal_lines if line["kind"] == "deploy-land-story-merge" and line["phase"] == "outcome"
    ]
    assert len(merge_intents) == 1
    assert merge_intents[0]["payload"]["story_keys"] == ["4.3"]
    assert merge_intents[0]["payload"]["action"] == "merge_branch"
    assert len(merge_outcomes) == 1
    assert merge_outcomes[0]["intent_id"] == merge_intents[0]["id"]
    assert merge_outcomes[0]["payload"]["merge_sha"] == "merge-sha-456"


# --- Story 82.9 (F-25): the in-process gate re-run writes the redacted gate record ------------------------


def _land_world(tmp_path, monkeypatch, *, provision_home: bool) -> Path:
    """A repo root with a policy declaring one verify command and a tracked spec that declares exactly it
    (so the real `evaluate_gate` is `clean`), and a loop-home root under `tmp_path` -- provisioned or not.
    Returns the loop home's Tier-3 path."""
    from pyforge.marshal.cli import config as config_module

    for module in (deploy_module, gate_module, config_module):
        monkeypatch.setattr(module, "repo_root", lambda: tmp_path)
    monkeypatch.setenv("BMAD_LOOP_HOME_ROOT", str(tmp_path / "loop-homes"))
    project_dir = tmp_path / "_bmad-output" / "projects" / "acme" / "planning-artifacts"
    (project_dir / "specs").mkdir(parents=True)
    (project_dir / "marshal-policy.toml").write_text('verify_commands = ["true"]\n', encoding="utf-8")
    (project_dir / "specs" / "spec-4-3.md").write_text(
        "---\ntitle: 'x'\n---\n\n<intent-contract>\n\n## Verification\n\n**Commands:**\n- `true` -- expected: ok.\n",
        encoding="utf-8",
    )
    tier3 = tmp_path / "loop-homes" / "acme" / "_bmad-output" / "projects" / "acme" / "implementation-artifacts"
    if provision_home:
        tier3.mkdir(parents=True)
    return tier3


class _GreenProcess:
    def run(self, argv, *, cwd, timeout_s=None):
        from pyforge.core.process import ProcessResult

        return ProcessResult(returncode=0, stdout="ok", stderr="")


def _land_clean(tmp_path, capsys, *, vcs=None, format: str = "json"):
    vcs = vcs if vcs is not None else _FakeVcs(existing_branches=frozenset({"loop/acme"}))
    exit_code = deploy_module.run_land_story(_land_args(format=format), vcs=vcs, fs=LocalFs(), process=_GreenProcess())
    return exit_code, capsys.readouterr().out


def test_land_story_rerun_writes_a_session_record_into_a_provisioned_loop_home(tmp_path, capsys, monkeypatch):
    import jsonschema

    tier3 = _land_world(tmp_path, monkeypatch, provision_home=True)

    exit_code, out = _land_clean(tmp_path, capsys)

    payload = json.loads(out)
    assert exit_code == 0
    assert payload["verdict"] == "clean"
    assert payload["data"]["gate_verdict"] == "clean"
    info = payload["data"]["gate_record"]
    assert info["written"] is True and info["namespace"] == "session" and info["run_id"] is None
    path = Path(info["path"])
    assert path.is_file() and path.is_relative_to(tier3 / "sessions")
    assert path.parent.name == "4-3" and path.parent.parent.name == "gate-records"
    record = json.loads(path.read_text(encoding="utf-8"))
    schema_path = Path(deploy_module.__file__).resolve().parents[1] / "schemas" / "gate-record.json"
    jsonschema.validate(instance=record, schema=json.loads(schema_path.read_text(encoding="utf-8")))
    assert record["story"] == "4.3"
    assert record["scope_check_verdict"] == "clean"
    assert "run_id" not in record
    assert [command["command"] for command in record["commands"]] == ["true"]
    assert "MRS-GATE-017" not in [finding["code"] for finding in payload["findings"]]


def test_land_story_without_a_loop_home_leaves_its_verdict_and_exit_code_unchanged(tmp_path, capsys, monkeypatch):
    _land_world(tmp_path, monkeypatch, provision_home=False)  # no loop home: the record cannot be written

    with_record_port = _land_clean(tmp_path, capsys)
    monkeypatch.setattr(gate_module, "_default_record_port", lambda fs: None)  # the same run, record port absent
    without_record_port = _land_clean(tmp_path, capsys)

    exit_with, out_with = with_record_port
    exit_without, out_without = without_record_port
    payload_with, payload_without = json.loads(out_with), json.loads(out_without)
    assert (exit_with, payload_with["verdict"]) == (exit_without, payload_without["verdict"]) == (0, "clean")
    assert "merge_sha" in payload_with["data"]  # the landing went through
    assert payload_with["data"]["gate_record"]["written"] is False
    assert "no loop home" in payload_with["data"]["gate_record"]["reason"]
    assert "gate_record" not in payload_without["data"]
    # MRS-GATE-017 is the gate's finding about its own record: it never enters the landing's own findings.
    codes_with = [finding["code"] for finding in payload_with["findings"]]
    assert "MRS-GATE-017" not in codes_with
    assert codes_with == [finding["code"] for finding in payload_without["findings"]]


def test_land_story_text_projection_names_the_gate_record(tmp_path, capsys, monkeypatch):
    _land_world(tmp_path, monkeypatch, provision_home=True)

    exit_code, out = _land_clean(tmp_path, capsys, format="text")

    assert exit_code == 0
    assert "gate record: " in out and "(session namespace)" in out


def test_land_story_resolves_the_record_port_through_the_one_helper_and_a_run_less_gate(tmp_path, capsys, monkeypatch):
    """`land-story` hands `evaluate_gate` the helper's record port and a clock, and `run_id=None` (a `--run` would
    route the fold branch). A fake gate that appends `MRS-GATE-017`, as the real one does for a failed record
    write, leaves the landing clean."""
    from pyforge.marshal.core.model import Finding, Severity

    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    sentinel = object()
    monkeypatch.setattr(gate_module, "_default_record_port", lambda fs: sentinel)
    seen: dict = {}

    def _gate(args, *, process, vcs, fs, record=None, clock=None):
        seen.update(args=args, record=record, clock=clock)
        return build_envelope(
            command="gate evaluate",
            verdict=Verdict.CLEAN,
            data={"scope": "policy-seed-only", "gate_record": {"written": False, "reason": "x", "run_id": None}},
            findings=(Finding(code="MRS-GATE-017", severity=Severity.WARN, message="no gate record"),),
        )

    monkeypatch.setattr(gate_module, "evaluate_gate", _gate)
    vcs = _FakeVcs(existing_branches=frozenset({"loop/acme"}), window_subjects=("Merge acme/4.3 into main",))

    exit_code = deploy_module.run_land_story(_land_args(), vcs=vcs, fs=LocalFs())

    payload = json.loads(capsys.readouterr().out)
    assert seen["record"] is sentinel
    assert callable(getattr(seen["clock"], "now", None))
    assert seen["args"].run_id is None and seen["args"].story == "4.3"
    assert exit_code == 0 and payload["verdict"] == "clean"
    assert payload["data"]["gate_record"]["written"] is False
    assert "MRS-GATE-017" not in [finding["code"] for finding in payload["findings"]]


def test_land_story_with_a_malformed_merge_subject_template_merges_with_the_default_subject(
    tmp_path, capsys, monkeypatch
):
    """Story 82.3 (DW-5-10-1): a project ``merge_subject_template`` without exactly one ``{key}`` is
    rejected at composition (``MRS-POLICY-002``); ``land-story`` renders the default template and never
    raises the bare ``ValueError`` it used to."""
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    monkeypatch.setattr(gate_module, "evaluate_gate", _fake_evaluate_gate(verdict=Verdict.CLEAN))
    policy_path = tmp_path / "bad-template-marshal-policy.toml"
    policy_path.write_text('merge_subject_template = "Merge {key} and {key}"\n', encoding="utf-8")
    monkeypatch.setattr(deploy_module, "conventional_project_policy_path", lambda slug: policy_path)
    vcs = _FakeVcs(
        existing_branches=frozenset({"loop/acme"}),
        window_subjects=("Merge acme/4.3 into main",),
    )

    exit_code = deploy_module.run_land_story(_land_args(), vcs=vcs, fs=LocalFs())

    payload = json.loads(capsys.readouterr().out)
    assert "MRS-POLICY-002" in [finding["code"] for finding in payload["findings"]]
    expected_subject = render_merge_subject(normalize("4.3"), _DEFAULT_MERGE_SUBJECT_TEMPLATE, "acme")
    assert payload["data"]["subject"] == expected_subject
    assert vcs.merge_branch_calls == [("branch-tip-sha", "main", expected_subject)]
    # The rejected layer is reported (an error-tier MRS-POLICY-002), so the envelope is not clean.
    assert payload["verdict"] == "unevaluable"
    assert exit_code == 1


def test_land_story_reports_non_conforming_merges_without_blocking(tmp_path, capsys, monkeypatch):
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    monkeypatch.setattr(gate_module, "evaluate_gate", _fake_evaluate_gate(verdict=Verdict.CLEAN))
    vcs = _FakeVcs(
        existing_branches=frozenset({"loop/acme"}),
        window_subjects=("Merge acme/4.3 into main", "Merge pull request #42 from acme/feature"),
    )

    exit_code = deploy_module.run_land_story(_land_args(), vcs=vcs, fs=LocalFs())

    payload = json.loads(capsys.readouterr().out)
    assert exit_code == 0
    assert payload["verdict"] == "clean"
    assert payload["data"]["non_conforming_merges"] == ["Merge pull request #42 from acme/feature"]
    assert payload["findings"] == []


def test_land_story_conformance_audit_read_failure_warns_but_does_not_block(tmp_path, capsys, monkeypatch):
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    monkeypatch.setattr(gate_module, "evaluate_gate", _fake_evaluate_gate(verdict=Verdict.CLEAN))
    vcs = _FakeVcs(
        existing_branches=frozenset({"loop/acme"}),
        window_subjects_raises=True,
    )

    exit_code = deploy_module.run_land_story(_land_args(), vcs=vcs, fs=LocalFs())

    payload = json.loads(capsys.readouterr().out)
    codes = [finding["code"] for finding in payload["findings"]]
    assert "MRS-DEPLOY-009" in codes
    assert payload["verdict"] == "warn"
    assert exit_code == 0
    assert payload["data"]["non_conforming_merges"] is None
    # The merge and its journal entry already happened -- an audit gap must
    # never undo it.
    assert vcs.merge_branch_calls != []
    assert _find_land_journal_lines(tmp_path, "acme") != []


def test_land_story_merge_failure_leaves_an_open_intent_with_no_outcome(tmp_path, capsys, monkeypatch):
    """Story 4.6 (AD-6): the intent is written BEFORE `merge_branch` is
    even attempted, so a merge failure leaves exactly ONE journal line --
    the open intent, with no outcome and no manual-landing observation
    (the landing itself never happened). This used to assert NO journal
    entry at all; that was the exact AD-6 gap Story 4.6 exists to close --
    see the story's own Spec Change Log for why this assertion changed."""
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    monkeypatch.setattr(gate_module, "evaluate_gate", _fake_evaluate_gate(verdict=Verdict.CLEAN))
    vcs = _FakeVcs(existing_branches=frozenset({"loop/acme"}), merge_branch_raises=True)

    exit_code = deploy_module.run_land_story(_land_args(), vcs=vcs, fs=LocalFs())

    payload = json.loads(capsys.readouterr().out)
    codes = [finding["code"] for finding in payload["findings"]]
    assert "MRS-DEPLOY-008" in codes
    assert exit_code != 0
    assert "merge_sha" not in payload["data"]
    journal_lines = _find_land_journal_lines(tmp_path, "acme")
    assert len(journal_lines) == 1
    assert journal_lines[0]["kind"] == "deploy-land-story-merge"
    assert journal_lines[0]["phase"] == "intent"
    assert "intent_id" not in journal_lines[0]


def test_land_story_uses_an_explicit_since_ref_over_the_computed_merge_base(tmp_path, capsys, monkeypatch):
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    monkeypatch.setattr(gate_module, "evaluate_gate", _fake_evaluate_gate(verdict=Verdict.CLEAN))

    class _RecordingVcs(_FakeVcs):
        def commit_subjects(self, repo_root, ref):
            self.last_ref = ref
            return super().commit_subjects(repo_root, ref)

    vcs = _RecordingVcs(existing_branches=frozenset({"loop/acme"}))

    exit_code = deploy_module.run_land_story(_land_args(since="explicit-ref"), vcs=vcs, fs=LocalFs())

    assert exit_code == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["data"]["since"] == "explicit-ref"
    assert vcs.last_ref == f"explicit-ref..{vcs.merge_branch_sha}"


# --- Code review (2026-08-06): P2/P3/P4/P6/P7 --------------------------


def test_land_story_refuses_a_warn_tier_gate_not_exactly_clean(tmp_path, capsys, monkeypatch):
    """P2 (Blind Hunter): `status_for` treats `warn` as 'ok', but FR-27
    requires a fully clean gate before a manual landing -- a warn-tier
    result (real findings exist, just non-blocking) must refuse, not merge."""
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    from pyforge.marshal.core.model import Finding, Severity

    monkeypatch.setattr(
        gate_module,
        "evaluate_gate",
        _fake_evaluate_gate(
            verdict=Verdict.WARN,
            findings=(
                Finding(
                    code="MRS-GATE-004",
                    severity=Severity.WARN,
                    message="no verify commands configured",
                ),
            ),
        ),
    )
    vcs = _FakeVcs(existing_branches=frozenset({"loop/acme"}))

    exit_code = deploy_module.run_land_story(_land_args(), vcs=vcs, fs=LocalFs())

    payload = json.loads(capsys.readouterr().out)
    codes = [finding["code"] for finding in payload["findings"]]
    assert "MRS-DEPLOY-010" in codes
    assert payload["verdict"] != "clean"
    assert exit_code != 0
    assert vcs.merge_branch_calls == []
    assert _find_land_journal_lines(tmp_path, "acme") == []


def test_land_story_policy_read_failure_is_a_hard_stop_no_merge_attempted(tmp_path, capsys, monkeypatch):
    """P3 (both reviewers independently): a `PolicyIOError` resolving the
    merge-subject template must refuse the landing outright -- never fall
    through and merge with a silently-defaulted template (AD-24)."""
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    monkeypatch.setattr(gate_module, "evaluate_gate", _must_not_be_called)
    fake_policy_path = tmp_path / "fake-marshal-policy.toml"
    fake_policy_path.write_text("not used -- _read_project_policy is patched", encoding="utf-8")
    monkeypatch.setattr(deploy_module, "conventional_project_policy_path", lambda slug: fake_policy_path)

    def _raise_policy_io_error(path):
        raise deploy_module.PolicyIOError(f"malformed policy TOML at {path}")

    monkeypatch.setattr(deploy_module, "_read_project_policy", _raise_policy_io_error)
    vcs = _FakeVcs(existing_branches=frozenset({"loop/acme"}))

    exit_code = deploy_module.run_land_story(_land_args(), vcs=vcs, fs=LocalFs())

    payload = json.loads(capsys.readouterr().out)
    codes = [finding["code"] for finding in payload["findings"]]
    assert "MRS-POLICY-004" in codes
    assert exit_code != 0
    assert vcs.merge_branch_calls == []
    assert _find_land_journal_lines(tmp_path, "acme") == []


def test_land_story_already_merged_is_a_clean_noop(tmp_path, capsys, monkeypatch):
    """P6: reuses Story 4.1's own durability-detection machinery
    (`core.promotion.merged_story_keys`) -- re-running `land-story` on an
    already-durably-merged key must be a clean no-op: no gate run, no
    merge attempt, no spurious empty merge commit, no duplicate journal
    entry."""
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    monkeypatch.setattr(gate_module, "evaluate_gate", _must_not_be_called)
    already_landed_subject = render_merge_subject(normalize("4.3"), _DEFAULT_MERGE_SUBJECT_TEMPLATE, "acme")
    vcs = _FakeVcs(
        existing_branches=frozenset({"loop/acme"}),
        main_subjects=(already_landed_subject,),
    )

    exit_code = deploy_module.run_land_story(_land_args(), vcs=vcs, fs=LocalFs())

    payload = json.loads(capsys.readouterr().out)
    assert exit_code == 0
    assert payload["verdict"] == "clean"
    assert payload["data"]["already_merged"] is True
    assert vcs.merge_branch_calls == []
    assert _find_land_journal_lines(tmp_path, "acme") == []


def test_land_story_refuses_when_branch_moves_during_the_gate_window(tmp_path, capsys, monkeypatch):
    """P4: the gate evaluates `branch` at one point in time; a commit
    landing on `branch` before the merge actually runs must not be merged
    as if the (now-stale) gate result still applied to it."""
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    monkeypatch.setattr(gate_module, "evaluate_gate", _fake_evaluate_gate(verdict=Verdict.CLEAN))
    vcs = _FakeVcs(
        existing_branches=frozenset({"loop/acme"}),
        resolve_ref_sequence=["tip-at-gate-time", "tip-after-a-new-commit"],
    )

    exit_code = deploy_module.run_land_story(_land_args(), vcs=vcs, fs=LocalFs())

    payload = json.loads(capsys.readouterr().out)
    codes = [finding["code"] for finding in payload["findings"]]
    assert "MRS-DEPLOY-011" in codes
    assert exit_code != 0
    assert vcs.merge_branch_calls == []
    assert _find_land_journal_lines(tmp_path, "acme") == []


def test_land_story_redaction_failure_warns_but_still_lands(tmp_path, capsys, monkeypatch):
    """P7 (both reviewers independently): a `--justification` redaction
    failure must register a visible WARN finding, not silently write
    `null` into the permanent journal record with no trace of the gap.
    The landing itself still proceeds -- this is a visibility fix only."""
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    monkeypatch.setattr(gate_module, "evaluate_gate", _fake_evaluate_gate(verdict=Verdict.CLEAN))
    monkeypatch.setattr(deploy_module, "_land_redact_text", lambda text: None)
    vcs = _FakeVcs(existing_branches=frozenset({"loop/acme"}))

    exit_code = deploy_module.run_land_story(_land_args(), vcs=vcs, fs=LocalFs())

    payload = json.loads(capsys.readouterr().out)
    codes = [finding["code"] for finding in payload["findings"]]
    assert "MRS-DEPLOY-012" in codes
    assert payload["verdict"] == "warn"
    assert exit_code == 0
    assert "merge_sha" in payload["data"]
    # Story 4.6: three lines total (merge intent + outcome, plus the
    # pre-existing manual-landing observation) -- not one.
    journal_lines = _find_land_journal_lines(tmp_path, "acme")
    assert len(journal_lines) == 3
    observations = [line for line in journal_lines if line["phase"] == "observation"]
    assert len(observations) == 1
    assert observations[0]["payload"]["justification"] is None


# =====================================================================
# Story 4.6 -- deploy idempotence and reconciliation of open intents
# (AD-6/AD-21/AD-28), ``land-story``'s own ``merge_branch`` intent/outcome
# pair and pre-action reconciliation.
# =====================================================================


def test_land_story_reconciles_a_prior_open_intent_when_evidence_confirms(tmp_path, capsys, monkeypatch):
    """A crashed prior `land-story` left an open intent for "4.3"; THIS
    run's own live evidence (the key is now reachable in main's own commit
    history) confirms it happened -- the intent is closed with a
    `reconciliation` outcome, and the already-merged short-circuit takes
    over (no fresh merge attempt)."""
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    monkeypatch.setattr(gate_module, "evaluate_gate", _must_not_be_called)
    already_landed_subject = render_merge_subject(normalize("4.3"), _DEFAULT_MERGE_SUBJECT_TEMPLATE, "acme")
    vcs = _FakeVcs(
        existing_branches=frozenset({"loop/acme"}),
        main_subjects=(already_landed_subject,),
    )
    prior_intent = _write_open_intent(
        tmp_path,
        "acme",
        run_id="prior-run-1",
        kind="deploy-land-story-merge",
        story_keys=["4.3"],
    )

    exit_code = deploy_module.run_land_story(_land_args(), vcs=vcs, fs=LocalFs())

    payload = json.loads(capsys.readouterr().out)
    assert exit_code == 0
    assert payload["data"]["already_merged"] is True
    assert vcs.merge_branch_calls == []
    journal_lines = _find_land_journal_lines(tmp_path, "acme")
    reconciliations = [line for line in journal_lines if line["phase"] == "outcome"]
    assert len(reconciliations) == 1
    assert reconciliations[0]["kind"] == "reconciliation"
    assert reconciliations[0]["intent_id"] == prior_intent["id"]


def test_land_story_reports_warn_for_an_open_intent_without_evidence(tmp_path, capsys, monkeypatch):
    """A crashed prior `land-story`'s open intent names a DIFFERENT key
    ("9.9") than the one this run is landing -- nothing confirms it. It
    stays open and is reported via MRS-DEPLOY-021 (WARN, never blocking),
    and this run's own landing of "4.3" proceeds normally."""
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    monkeypatch.setattr(gate_module, "evaluate_gate", _fake_evaluate_gate(verdict=Verdict.CLEAN))
    vcs = _FakeVcs(existing_branches=frozenset({"loop/acme"}))
    _write_open_intent(
        tmp_path,
        "acme",
        run_id="prior-run-1",
        kind="deploy-land-story-merge",
        story_keys=["9.9"],
    )

    exit_code = deploy_module.run_land_story(_land_args(), vcs=vcs, fs=LocalFs())

    payload = json.loads(capsys.readouterr().out)
    codes = [finding["code"] for finding in payload["findings"]]
    assert "MRS-DEPLOY-021" in codes
    assert payload["verdict"] == "warn"
    assert exit_code == 0
    assert vcs.merge_branch_calls != []


def test_land_story_rerun_against_a_converged_system_is_zero_changes(tmp_path, capsys, monkeypatch):
    """NFR-7: `land-story` on an already-merged key is already established
    (P6) as a clean no-op; this proves it stays that way with zero NEW
    journal entries once the first landing's own intent/outcome pair has
    already closed itself."""
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    monkeypatch.setattr(gate_module, "evaluate_gate", _fake_evaluate_gate(verdict=Verdict.CLEAN))
    vcs = _FakeVcs(
        existing_branches=frozenset({"loop/acme"}),
        merge_base_sha="base-sha-123",
        merge_branch_sha="merge-sha-456",
        window_subjects=("Merge acme/4.3 into main",),
    )
    first_exit = deploy_module.run_land_story(_land_args(), vcs=vcs, fs=LocalFs())
    capsys.readouterr()
    journal_lines_after_first = _find_land_journal_lines(tmp_path, "acme")

    # The second run's own `_FakeVcs.commit_subjects("refs/heads/main", ...)` must now
    # report the story as merged for the already-merged short-circuit to
    # fire -- exactly what a REAL git repo would show after a real merge.
    landed_subject = render_merge_subject(normalize("4.3"), _DEFAULT_MERGE_SUBJECT_TEMPLATE, "acme")
    vcs.main_subjects = (landed_subject,)

    second_exit = deploy_module.run_land_story(_land_args(), vcs=vcs, fs=LocalFs())
    payload = json.loads(capsys.readouterr().out)

    assert first_exit == 0
    assert second_exit == 0
    assert payload["data"]["already_merged"] is True
    assert len(vcs.merge_branch_calls) == 1  # unchanged from the first run
    assert payload["findings"] == []
    # No open intent survived the first (successful) run, so the second
    # run's own reconciliation pass finds nothing and writes nothing new.
    assert _find_land_journal_lines(tmp_path, "acme") == journal_lines_after_first


# =====================================================================
# ``marshal deploy batch-pr`` (Story 4.4, FR-29/NFR-2, AD-34).
# =====================================================================

from pyforge.marshal.ports.forge import ForgeCommandError, PrInfo  # noqa: E402

_BMADLOOP_WAVE_SUBJECT = "Merge bmad-loop/run-1/4-4-batch into loop/acme (bmad-loop)"


class _FakeForge:
    """A minimal ``ForgePort`` stand-in -- records every call for
    assertion, mirrors ``_FakeVcs``'s own configurable-raise shape."""

    def __init__(
        self,
        *,
        existing: PrInfo | None = None,
        create_result: PrInfo | None = None,
        update_result: PrInfo | None = None,
        find_raises: bool = False,
        create_raises: bool = False,
        update_raises: bool = False,
        add_labels_raises: bool = False,
        check_status_map: dict[str, str | None] | None = None,
        check_status_raises: bool = False,
    ) -> None:
        self.existing = existing
        self.create_result = create_result or PrInfo(number=1, url="https://example/pr/1", state="open", base="main")
        self.update_result = update_result or PrInfo(number=2, url="https://example/pr/2", state="open", base="main")
        self.find_raises = find_raises
        self.create_raises = create_raises
        self.update_raises = update_raises
        self.add_labels_raises = add_labels_raises
        self.check_status_map = check_status_map or {}
        self.check_status_raises = check_status_raises
        self.find_calls: list = []
        self.create_calls: list = []
        self.update_calls: list = []
        self.add_labels_calls: list = []
        self.check_calls: list = []

    def find_open_pr(self, repo, head_branch):
        self.find_calls.append((repo, head_branch))
        if self.find_raises:
            raise ForgeCommandError("gh pr list failed")
        return self.existing

    def create_pr(self, repo, base, head, title, body):
        if self.create_raises:
            raise ForgeCommandError("gh pr create failed")
        self.create_calls.append((repo, base, head, title, body))
        return self.create_result

    def update_pr(self, repo, number, title, body):
        if self.update_raises:
            raise ForgeCommandError("gh pr edit failed")
        self.update_calls.append((repo, number, title, body))
        return self.update_result

    def add_labels(self, repo, number, labels):
        self.add_labels_calls.append((repo, number, labels))
        if self.add_labels_raises:
            raise ForgeCommandError("gh pr edit --add-label failed")

    def check_run_status(self, repo, ref, check_name):
        self.check_calls.append((repo.value, ref.value, check_name.value))
        if self.check_status_raises:
            raise ForgeCommandError("gh api check-runs failed")
        return self.check_status_map.get(check_name.value)


def _batch_pr_args(*, slug: str = "acme", format: str = "json") -> argparse.Namespace:
    return argparse.Namespace(slug=slug, format=format)


def _write_batch_pr_project_policy(tmp_path: Path, text: str) -> Path:
    path = tmp_path / "batch-pr-marshal-policy.toml"
    path.write_text(text, encoding="utf-8")
    return path


def test_batch_pr_refuses_when_the_station_branch_does_not_exist(tmp_path, capsys, monkeypatch):
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    vcs = _FakeVcs(existing_branches=frozenset())
    forge = _FakeForge()

    exit_code = deploy_module.run_batch_pr(_batch_pr_args(), vcs=vcs, fs=LocalFs(), forge=forge)

    payload = json.loads(capsys.readouterr().out)
    codes = [finding["code"] for finding in payload["findings"]]
    assert "MRS-DEPLOY-007" in codes
    assert exit_code != 0
    assert forge.find_calls == []
    assert forge.create_calls == []


def test_batch_pr_empty_wave_is_a_clean_noop(tmp_path, capsys, monkeypatch):
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    vcs = _FakeVcs(
        existing_branches=frozenset({"loop/acme"}),
        merge_base_sha="base-sha",
        window_subjects=("an ordinary commit, not a story merge",),
    )
    forge = _FakeForge()

    exit_code = deploy_module.run_batch_pr(_batch_pr_args(), vcs=vcs, fs=LocalFs(), forge=forge)

    payload = json.loads(capsys.readouterr().out)
    assert payload["data"]["wave"] == []
    assert payload["data"]["opened"] is False
    assert payload["data"]["updated"] is False
    assert payload["verdict"] == "clean"
    assert exit_code == 0
    assert forge.find_calls == []
    assert forge.create_calls == []


def test_batch_pr_opens_a_new_pr_when_none_exists(tmp_path, capsys, monkeypatch):
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    vcs = _FakeVcs(
        existing_branches=frozenset({"loop/acme"}),
        merge_base_sha="base-sha",
        window_subjects=(_BMADLOOP_WAVE_SUBJECT,),
        resolve_ref_sha="head-sha-abc",
        changed_paths=("docs/notes.md",),
    )
    forge = _FakeForge(existing=None)

    exit_code = deploy_module.run_batch_pr(_batch_pr_args(), vcs=vcs, fs=LocalFs(), forge=forge)

    payload = json.loads(capsys.readouterr().out)
    assert payload["data"]["wave"] == ["4.4"]
    assert payload["data"]["opened"] is True
    assert payload["data"]["updated"] is False
    assert payload["data"]["pr_number"] == 1
    assert payload["verdict"] == "clean"
    assert exit_code == 0
    assert len(forge.create_calls) == 1
    assert forge.update_calls == []
    repo, base, head, title, body = forge.create_calls[0]
    assert repo.value == "rxm7706/local-recipes"
    assert base.value == "main"
    assert head.value == "loop/acme"
    assert "4.4" in title.text
    assert "4.4" in body.text
    # FR-35: no AI-attribution or courtesy preamble anywhere Marshal emits.
    for forbidden in ("Generated with", "Co-Authored-By", "🤖"):
        assert forbidden not in title.text
        assert forbidden not in body.text


def test_batch_pr_updates_an_existing_pr_instead_of_duplicating(tmp_path, capsys, monkeypatch):
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    vcs = _FakeVcs(
        existing_branches=frozenset({"loop/acme"}),
        merge_base_sha="base-sha",
        window_subjects=(_BMADLOOP_WAVE_SUBJECT,),
        resolve_ref_sha="head-sha-abc",
        changed_paths=("docs/notes.md",),
    )
    existing_pr = PrInfo(number=99, url="https://example/pr/99", state="open", base="main")
    forge = _FakeForge(existing=existing_pr, update_result=existing_pr)

    exit_code = deploy_module.run_batch_pr(_batch_pr_args(), vcs=vcs, fs=LocalFs(), forge=forge)

    payload = json.loads(capsys.readouterr().out)
    assert payload["data"]["opened"] is False
    assert payload["data"]["updated"] is True
    assert payload["data"]["pr_number"] == 99
    assert exit_code == 0
    assert forge.create_calls == []
    assert len(forge.update_calls) == 1
    assert forge.update_calls[0][1] == 99


def test_batch_pr_blocks_on_an_unsatisfied_required_check_and_writes_no_pr(tmp_path, capsys, monkeypatch):
    policy_path = _write_batch_pr_project_policy(
        tmp_path,
        """
[[landing_rules]]
name = "environment-yaml-sync"
trigger_path_glob = "pixi.toml"
trigger_mode = "include"
required_check = "environment-yaml-sync"
ungated = true
""",
    )
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    monkeypatch.setattr(deploy_module, "conventional_project_policy_path", lambda slug: policy_path)
    vcs = _FakeVcs(
        existing_branches=frozenset({"loop/acme"}),
        merge_base_sha="base-sha",
        window_subjects=(_BMADLOOP_WAVE_SUBJECT,),
        resolve_ref_sha="head-sha-abc",
        changed_paths=("pixi.toml",),
    )
    forge = _FakeForge(existing=None, check_status_map={"environment-yaml-sync": "failure"})

    exit_code = deploy_module.run_batch_pr(_batch_pr_args(), vcs=vcs, fs=LocalFs(), forge=forge)

    payload = json.loads(capsys.readouterr().out)
    codes = [finding["code"] for finding in payload["findings"]]
    assert "MRS-DEPLOY-013" in codes
    assert any("remediation" in finding["message"] for finding in payload["findings"])
    assert payload["data"]["opened"] is False
    assert payload["data"]["updated"] is False
    assert exit_code != 0
    assert forge.create_calls == []
    assert forge.update_calls == []


def test_batch_pr_a_satisfied_required_check_does_not_block(tmp_path, capsys, monkeypatch):
    policy_path = _write_batch_pr_project_policy(
        tmp_path,
        """
[[landing_rules]]
name = "environment-yaml-sync"
trigger_path_glob = "pixi.toml"
trigger_mode = "include"
required_check = "environment-yaml-sync"
ungated = true
""",
    )
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    monkeypatch.setattr(deploy_module, "conventional_project_policy_path", lambda slug: policy_path)
    vcs = _FakeVcs(
        existing_branches=frozenset({"loop/acme"}),
        merge_base_sha="base-sha",
        window_subjects=(_BMADLOOP_WAVE_SUBJECT,),
        resolve_ref_sha="head-sha-abc",
        changed_paths=("pixi.toml",),
    )
    forge = _FakeForge(existing=None, check_status_map={"environment-yaml-sync": "success"})

    exit_code = deploy_module.run_batch_pr(_batch_pr_args(), vcs=vcs, fs=LocalFs(), forge=forge)

    payload = json.loads(capsys.readouterr().out)
    assert payload["verdict"] == "clean"
    assert exit_code == 0
    assert len(forge.create_calls) == 1
    rule_report = payload["data"]["hygiene_rules"][0]
    assert rule_report["applies"] is True
    assert rule_report["satisfied"] is True


def test_batch_pr_applies_a_fired_label_after_opening_never_blocking(tmp_path, capsys, monkeypatch):
    policy_path = _write_batch_pr_project_policy(
        tmp_path,
        """
[[landing_rules]]
name = "maintenance-label"
trigger_path_glob = "recipes/**"
trigger_mode = "exclude"
label = "maintenance"
""",
    )
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    monkeypatch.setattr(deploy_module, "conventional_project_policy_path", lambda slug: policy_path)
    vcs = _FakeVcs(
        existing_branches=frozenset({"loop/acme"}),
        merge_base_sha="base-sha",
        window_subjects=(_BMADLOOP_WAVE_SUBJECT,),
        resolve_ref_sha="head-sha-abc",
        changed_paths=("docs/notes.md",),
    )
    forge = _FakeForge(existing=None)

    exit_code = deploy_module.run_batch_pr(_batch_pr_args(), vcs=vcs, fs=LocalFs(), forge=forge)

    payload = json.loads(capsys.readouterr().out)
    assert exit_code == 0
    assert payload["data"]["opened"] is True
    assert payload["data"]["labels_applied"] == ["maintenance"]
    assert len(forge.add_labels_calls) == 1
    _repo, number, labels = forge.add_labels_calls[0]
    assert number == 1
    assert labels == ("maintenance",)


def test_batch_pr_reports_mrs_deploy_014_on_a_forge_command_failure(tmp_path, capsys, monkeypatch):
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    vcs = _FakeVcs(
        existing_branches=frozenset({"loop/acme"}),
        merge_base_sha="base-sha",
        window_subjects=(_BMADLOOP_WAVE_SUBJECT,),
        resolve_ref_sha="head-sha-abc",
        changed_paths=("docs/notes.md",),
    )
    forge = _FakeForge(existing=None, create_raises=True)

    exit_code = deploy_module.run_batch_pr(_batch_pr_args(), vcs=vcs, fs=LocalFs(), forge=forge)

    payload = json.loads(capsys.readouterr().out)
    codes = [finding["code"] for finding in payload["findings"]]
    assert "MRS-DEPLOY-014" in codes
    assert exit_code != 0


def test_batch_pr_body_lists_the_wave_with_gate_verdicts_from_the_journal(tmp_path, capsys, monkeypatch):
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    run_dir = tmp_path / "_bmad-output" / "projects" / "acme" / "implementation-artifacts" / "runs" / "acme-run-1"
    run_dir.mkdir(parents=True)
    entry = {
        "id": {"writer_id": "land-story-1", "counter": 0},
        "ts": "2026-08-06T00:00:00.000Z",
        "run_id": "acme-run-1",
        "kind": "manual-landing",
        "phase": "observation",
        "payload": {
            "story_key": "4.4",
            "justification": "landed manually",
            "merge_sha": "deadbeef",
            "gate_verdict": "clean",
        },
    }
    (run_dir / "journal.jsonl").write_text(json.dumps(entry) + "\n", encoding="utf-8")

    vcs = _FakeVcs(
        existing_branches=frozenset({"loop/acme"}),
        merge_base_sha="base-sha",
        window_subjects=(_BMADLOOP_WAVE_SUBJECT,),
        resolve_ref_sha="head-sha-abc",
        changed_paths=("docs/notes.md",),
    )
    forge = _FakeForge(existing=None)

    exit_code = deploy_module.run_batch_pr(_batch_pr_args(), vcs=vcs, fs=LocalFs(), forge=forge)

    assert exit_code == 0
    _repo, _base, _head, _title, body = forge.create_calls[0]
    assert "4.4" in body.text
    assert "clean" in body.text


# =====================================================================
# Code review (2026-08-06) fixes for `marshal deploy batch-pr`.
# =====================================================================


def test_batch_pr_p1_refuses_on_malformed_landing_rules_policy(tmp_path, capsys, monkeypatch):
    """P1 (HIGH, both reviewers' top finding): a malformed `landing_rules`
    policy layer must HARD REFUSE the whole invocation, never silently
    proceed with an empty rule set (which would silently disable the
    entire hygiene preflight over a config typo)."""
    policy_path = _write_batch_pr_project_policy(
        tmp_path,
        """
landing_rules = "not-a-list-of-rules"
""",
    )
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    monkeypatch.setattr(deploy_module, "conventional_project_policy_path", lambda slug: policy_path)
    vcs = _FakeVcs(existing_branches=frozenset({"loop/acme"}))
    forge = _FakeForge()

    exit_code = deploy_module.run_batch_pr(_batch_pr_args(), vcs=vcs, fs=LocalFs(), forge=forge)

    payload = json.loads(capsys.readouterr().out)
    codes = [finding["code"] for finding in payload["findings"]]
    assert "MRS-POLICY-002" in codes
    assert "MRS-DEPLOY-015" in codes
    assert payload["data"]["opened"] is False
    assert payload["data"]["updated"] is False
    assert exit_code != 0
    # Never even reached wave discovery/the forge -- refused before either.
    assert forge.find_calls == []
    assert forge.create_calls == []


@pytest.mark.parametrize("value", ["origin/release/2026", "refs/heads/release/2026"])
def test_batch_pr_refuses_on_a_malformed_landing_base_branch(tmp_path, capsys, monkeypatch, value):
    """Story 61.1 review 1: the refused value falls back to `main`, so proceeding opened the PR
    against a base nobody declared -- refused like a malformed `landing_rules` instead."""
    policy_path = _write_batch_pr_project_policy(tmp_path, f'landing_base_branch = "{value}"\n')
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    monkeypatch.setattr(deploy_module, "conventional_project_policy_path", lambda slug: policy_path)
    vcs = _FakeVcs(existing_branches=frozenset({"loop/acme"}))
    forge = _FakeForge()

    exit_code = deploy_module.run_batch_pr(_batch_pr_args(), vcs=vcs, fs=LocalFs(), forge=forge)

    payload = json.loads(capsys.readouterr().out)
    refusal = [f for f in payload["findings"] if f["code"] == "MRS-DEPLOY-015"]
    assert [f["code"] for f in payload["findings"]] == ["MRS-POLICY-002", "MRS-DEPLOY-015"]
    assert "'landing_base_branch'" in refusal[0]["message"] and "'main'" in refusal[0]["message"]
    assert exit_code != 0
    assert forge.find_calls == [] and forge.create_calls == []


def test_batch_pr_p2_add_labels_failure_does_not_claim_labels_applied(tmp_path, capsys, monkeypatch):
    """P2 (HIGH, Edge Case Hunter, CONFIRMED): `data["labels_applied"]` must
    never claim a label was applied when `add_labels` itself raised."""
    policy_path = _write_batch_pr_project_policy(
        tmp_path,
        """
[[landing_rules]]
name = "maintenance-label"
trigger_path_glob = "recipes/**"
trigger_mode = "exclude"
label = "maintenance"
""",
    )
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    monkeypatch.setattr(deploy_module, "conventional_project_policy_path", lambda slug: policy_path)
    vcs = _FakeVcs(
        existing_branches=frozenset({"loop/acme"}),
        merge_base_sha="base-sha",
        window_subjects=(_BMADLOOP_WAVE_SUBJECT,),
        resolve_ref_sha="head-sha-abc",
        changed_paths=("docs/notes.md",),
    )
    forge = _FakeForge(existing=None, add_labels_raises=True)

    exit_code = deploy_module.run_batch_pr(_batch_pr_args(), vcs=vcs, fs=LocalFs(), forge=forge)

    payload = json.loads(capsys.readouterr().out)
    assert payload["data"]["opened"] is True
    assert payload["data"]["labels_applied"] == []
    codes = [finding["code"] for finding in payload["findings"]]
    assert "MRS-DEPLOY-031" in codes
    assert exit_code == 0


def test_batch_pr_warns_when_the_branch_is_not_on_the_remote(tmp_path, capsys, monkeypatch):
    policy_path = _write_batch_pr_project_policy(tmp_path, "")
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    monkeypatch.setattr(deploy_module, "conventional_project_policy_path", lambda slug: policy_path)
    vcs = _FakeVcs(
        existing_branches=frozenset({"loop/acme"}),
        merge_base_sha="base-sha",
        window_subjects=(_BMADLOOP_WAVE_SUBJECT,),
        resolve_ref_sha="head-sha-abc",
        changed_paths=("docs/notes.md",),
    )
    vcs.remote_branch_exists = lambda _root, _branch, remote="origin": False
    forge = _FakeForge(existing=None)

    deploy_module.run_batch_pr(_batch_pr_args(), vcs=vcs, fs=LocalFs(), forge=forge)

    payload = json.loads(capsys.readouterr().out)
    assert "MRS-DEPLOY-030" in [finding["code"] for finding in payload["findings"]]
    assert "branch not pushed" in payload["findings"][0]["message"] or any(
        "branch not pushed" in finding["message"] for finding in payload["findings"]
    )


def test_batch_pr_p4_branch_moved_before_pr_write_refuses(tmp_path, capsys, monkeypatch):
    """P4 (HIGH, both reviewers): the hygiene preflight vets `head_sha`, a
    pinned SHA -- if `head_branch` advances before the PR write, the write
    must refuse rather than open/update a PR for unvetted content."""
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    vcs = _FakeVcs(
        existing_branches=frozenset({"loop/acme"}),
        merge_base_sha="base-sha",
        window_subjects=(_BMADLOOP_WAVE_SUBJECT,),
        changed_paths=("docs/notes.md",),
        # Two `resolve_ref` calls happen for `head_branch`: once to pin
        # `head_sha` before the hygiene preflight, once to reconfirm it
        # immediately before the PR write -- the branch "moves" between
        # them. `worktree_head_sha` is pinned to match the FIRST value so
        # the P5 precondition (checked first) passes cleanly.
        resolve_ref_sequence=["head-sha-abc", "moved-sha"],
        worktree_head_sha="head-sha-abc",
    )
    forge = _FakeForge(existing=None)

    exit_code = deploy_module.run_batch_pr(_batch_pr_args(), vcs=vcs, fs=LocalFs(), forge=forge)

    payload = json.loads(capsys.readouterr().out)
    codes = [finding["code"] for finding in payload["findings"]]
    assert "MRS-DEPLOY-016" in codes
    assert payload["data"]["opened"] is False
    assert payload["data"]["updated"] is False
    assert exit_code != 0
    assert forge.create_calls == []
    assert forge.update_calls == []


def test_batch_pr_p5_stale_worktree_refuses_before_changed_files(tmp_path, capsys, monkeypatch):
    """P5 (HIGH, Blind Hunter): `changed_files` diffs the LOCAL worktree --
    if it is not checked out at the same commit the hygiene preflight
    pins as the wave's head, the run must refuse rather than trust a
    possibly stale/under-reporting diff."""
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    vcs = _FakeVcs(
        existing_branches=frozenset({"loop/acme"}),
        merge_base_sha="base-sha",
        window_subjects=(_BMADLOOP_WAVE_SUBJECT,),
        resolve_ref_sha="head-sha-abc",
        changed_paths=("docs/notes.md",),
        worktree_head_sha="stale-sha",
    )
    forge = _FakeForge(existing=None)

    exit_code = deploy_module.run_batch_pr(_batch_pr_args(), vcs=vcs, fs=LocalFs(), forge=forge)

    payload = json.loads(capsys.readouterr().out)
    codes = [finding["code"] for finding in payload["findings"]]
    assert "MRS-DEPLOY-017" in codes
    assert payload["data"]["opened"] is False
    assert payload["data"]["updated"] is False
    assert exit_code != 0
    assert forge.find_calls == []
    assert forge.create_calls == []


def test_batch_pr_p5_worktree_head_sha_read_failure_refuses(tmp_path, capsys, monkeypatch):
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    vcs = _FakeVcs(
        existing_branches=frozenset({"loop/acme"}),
        merge_base_sha="base-sha",
        window_subjects=(_BMADLOOP_WAVE_SUBJECT,),
        resolve_ref_sha="head-sha-abc",
        changed_paths=("docs/notes.md",),
        worktree_head_sha_raises=True,
    )
    forge = _FakeForge(existing=None)

    exit_code = deploy_module.run_batch_pr(_batch_pr_args(), vcs=vcs, fs=LocalFs(), forge=forge)

    payload = json.loads(capsys.readouterr().out)
    codes = [finding["code"] for finding in payload["findings"]]
    assert "MRS-DEPLOY-017" in codes
    assert exit_code != 0


def test_batch_pr_p8_existing_pr_with_a_different_base_refuses(tmp_path, capsys, monkeypatch):
    """P8 (MEDIUM, Edge Case Hunter): an open PR for this head branch that
    targets a DIFFERENT base than policy declares must never be silently
    updated."""
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    vcs = _FakeVcs(
        existing_branches=frozenset({"loop/acme"}),
        merge_base_sha="base-sha",
        window_subjects=(_BMADLOOP_WAVE_SUBJECT,),
        resolve_ref_sha="head-sha-abc",
        changed_paths=("docs/notes.md",),
    )
    existing_pr = PrInfo(number=77, url="https://example/pr/77", state="open", base="release")
    forge = _FakeForge(existing=existing_pr)

    exit_code = deploy_module.run_batch_pr(_batch_pr_args(), vcs=vcs, fs=LocalFs(), forge=forge)

    payload = json.loads(capsys.readouterr().out)
    codes = [finding["code"] for finding in payload["findings"]]
    assert "MRS-DEPLOY-018" in codes
    assert payload["data"]["opened"] is False
    assert payload["data"]["updated"] is False
    assert exit_code != 0
    assert forge.update_calls == []
    assert forge.create_calls == []


def test_batch_pr_p10_already_landed_wave_is_a_noop(tmp_path, capsys, monkeypatch):
    """P10 (MEDIUM, Edge Case Hunter): `existing is None` must not be
    conflated with "already merged and closed" -- a wave whose every story
    key is already durably reachable from `base` must short-circuit to a
    clean no-op, never a fresh `create_pr`."""
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    vcs = _FakeVcs(
        existing_branches=frozenset({"loop/acme"}),
        merge_base_sha="base-sha",
        window_subjects=(_BMADLOOP_WAVE_SUBJECT,),
        main_subjects=(_BMADLOOP_WAVE_SUBJECT,),
    )
    forge = _FakeForge(existing=None)

    exit_code = deploy_module.run_batch_pr(_batch_pr_args(), vcs=vcs, fs=LocalFs(), forge=forge)

    payload = json.loads(capsys.readouterr().out)
    assert payload["data"]["opened"] is False
    assert payload["data"]["updated"] is False
    assert payload["data"]["already_landed"] is True
    assert payload["verdict"] == "clean"
    assert exit_code == 0
    assert forge.find_calls == []
    assert forge.create_calls == []


# =====================================================================
# Story 4.6 -- deploy idempotence and reconciliation of open intents
# (AD-6/AD-21/AD-28), ``batch-pr``'s own ``create_pr``/``update_pr``
# intent/outcome pair and pre-action reconciliation.
# =====================================================================


def test_batch_pr_writes_an_intent_outcome_pair_around_create_pr(tmp_path, capsys, monkeypatch):
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    vcs = _FakeVcs(
        existing_branches=frozenset({"loop/acme"}),
        merge_base_sha="base-sha",
        window_subjects=(_BMADLOOP_WAVE_SUBJECT,),
        resolve_ref_sha="head-sha-abc",
        changed_paths=("docs/notes.md",),
    )
    forge = _FakeForge(existing=None)

    exit_code = deploy_module.run_batch_pr(_batch_pr_args(), vcs=vcs, fs=LocalFs(), forge=forge)

    assert exit_code == 0
    journal_lines = _find_land_journal_lines(tmp_path, "acme")
    intents = [line for line in journal_lines if line["kind"] == "deploy-batch-pr-write" and line["phase"] == "intent"]
    outcomes = [
        line for line in journal_lines if line["kind"] == "deploy-batch-pr-write" and line["phase"] == "outcome"
    ]
    assert len(intents) == 1
    assert intents[0]["payload"]["action"] == "create_pr"
    assert intents[0]["payload"]["story_keys"] == ["4.4"]
    assert len(outcomes) == 1
    assert outcomes[0]["intent_id"] == intents[0]["id"]
    assert outcomes[0]["payload"]["pr_number"] == 1


def test_batch_pr_create_pr_failure_leaves_an_open_intent_with_no_outcome(tmp_path, capsys, monkeypatch):
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    vcs = _FakeVcs(
        existing_branches=frozenset({"loop/acme"}),
        merge_base_sha="base-sha",
        window_subjects=(_BMADLOOP_WAVE_SUBJECT,),
        resolve_ref_sha="head-sha-abc",
        changed_paths=("docs/notes.md",),
    )
    forge = _FakeForge(existing=None, create_raises=True)

    exit_code = deploy_module.run_batch_pr(_batch_pr_args(), vcs=vcs, fs=LocalFs(), forge=forge)

    assert exit_code != 0
    journal_lines = _find_land_journal_lines(tmp_path, "acme")
    assert len(journal_lines) == 1
    assert journal_lines[0]["kind"] == "deploy-batch-pr-write"
    assert journal_lines[0]["phase"] == "intent"
    assert "intent_id" not in journal_lines[0]


def test_batch_pr_never_auto_reconciles_on_bare_pr_existence_alone(tmp_path, capsys, monkeypatch):
    """Code review (2026-08-06, P2, both reviewers' independent top
    finding): a crashed prior `batch-pr` left an open intent for this
    wave. `find_open_pr` now shows SOME PR on the head branch -- but bare
    PR-existence does not confirm it is a PR reflecting THIS intent's own
    story keys (a stale PR from an earlier, differently-scoped wave, or a
    manually-opened PR, would satisfy the old check identically). `PrInfo`
    carries no content field this port can verify per-key coverage
    against, so this evidence is no longer treated as confirming --
    reconciliation never auto-closes a `batch-pr` intent on it alone: the
    intent stays open and is reported via MRS-DEPLOY-021, requiring the
    operator's own confirmation. This does not change which of
    create_pr/update_pr is called (that decision is `existing`'s own,
    unchanged) -- `existing is not None` still routes to `update_pr`."""
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    vcs = _FakeVcs(
        existing_branches=frozenset({"loop/acme"}),
        merge_base_sha="base-sha",
        window_subjects=(_BMADLOOP_WAVE_SUBJECT,),
        resolve_ref_sha="head-sha-abc",
        changed_paths=("docs/notes.md",),
    )
    existing_pr = PrInfo(number=7, url="https://example/pr/7", state="open", base="main")
    forge = _FakeForge(existing=existing_pr)
    prior_intent = _write_open_intent(
        tmp_path,
        "acme",
        run_id="prior-run-1",
        kind="deploy-batch-pr-write",
        story_keys=["4.4"],
    )

    exit_code = deploy_module.run_batch_pr(_batch_pr_args(), vcs=vcs, fs=LocalFs(), forge=forge)

    payload = json.loads(capsys.readouterr().out)
    assert exit_code == 0
    codes = [finding["code"] for finding in payload["findings"]]
    assert "MRS-DEPLOY-021" in codes
    assert len(forge.update_calls) == 1
    assert forge.create_calls == []

    journal_lines = _find_land_journal_lines(tmp_path, "acme")
    reconciliations = [
        line for line in journal_lines if line["phase"] == "outcome" and line["kind"] == "reconciliation"
    ]
    # The prior intent stays open -- NOT auto-closed by bare PR-existence.
    assert reconciliations == []
    still_open_intents = [
        line
        for line in journal_lines
        if line["kind"] == "deploy-batch-pr-write" and line["phase"] == "intent" and line["id"] == prior_intent["id"]
    ]
    assert len(still_open_intents) == 1


def test_batch_pr_reports_warn_for_an_open_intent_without_evidence(tmp_path, capsys, monkeypatch):
    """A crashed prior `batch-pr`'s open intent has NO confirming evidence
    yet (no PR exists for the head branch) -- it stays open and is
    reported via MRS-DEPLOY-021 (WARN, never blocking), and this run's own
    `create_pr` attempt proceeds normally."""
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    vcs = _FakeVcs(
        existing_branches=frozenset({"loop/acme"}),
        merge_base_sha="base-sha",
        window_subjects=(_BMADLOOP_WAVE_SUBJECT,),
        resolve_ref_sha="head-sha-abc",
        changed_paths=("docs/notes.md",),
    )
    forge = _FakeForge(existing=None)
    _write_open_intent(
        tmp_path,
        "acme",
        run_id="prior-run-1",
        kind="deploy-batch-pr-write",
        story_keys=["4.4"],
    )

    exit_code = deploy_module.run_batch_pr(_batch_pr_args(), vcs=vcs, fs=LocalFs(), forge=forge)

    payload = json.loads(capsys.readouterr().out)
    codes = [finding["code"] for finding in payload["findings"]]
    assert "MRS-DEPLOY-021" in codes
    assert payload["verdict"] == "warn"
    assert exit_code == 0
    assert len(forge.create_calls) == 1


def test_batch_pr_rerun_against_a_converged_system_is_zero_changes(tmp_path, capsys, monkeypatch):
    """NFR-7: once every wave key is already durably landed on `base`, a
    re-run is already established (P10) as a clean no-op -- this proves it
    stays that way with zero NEW journal entries and no forge writes at
    all across two consecutive runs."""
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    vcs = _FakeVcs(
        existing_branches=frozenset({"loop/acme"}),
        merge_base_sha="base-sha",
        window_subjects=(_BMADLOOP_WAVE_SUBJECT,),
        main_subjects=(_BMADLOOP_WAVE_SUBJECT,),
    )
    forge = _FakeForge(existing=None)

    first_exit = deploy_module.run_batch_pr(_batch_pr_args(), vcs=vcs, fs=LocalFs(), forge=forge)
    capsys.readouterr()
    second_exit = deploy_module.run_batch_pr(_batch_pr_args(), vcs=vcs, fs=LocalFs(), forge=forge)
    payload = json.loads(capsys.readouterr().out)

    assert first_exit == 0
    assert second_exit == 0
    assert payload["data"]["already_landed"] is True
    assert payload["findings"] == []
    assert forge.create_calls == []
    assert forge.update_calls == []
    assert _find_land_journal_lines(tmp_path, "acme") == []


def test_evaluate_hygiene_p9_label_does_not_fire_when_check_raises():
    """P9 (MEDIUM, Edge Case Hunter): a rule's label must not fire when its
    own required_check could not be determined (raised)."""
    from pyforge.marshal.core.landing import LandingRule
    from pyforge.marshal.ports.forge import ForgeRef

    rule = LandingRule(
        name="gated-label",
        trigger_path_glob="**",
        trigger_mode="include",
        required_check="ci",
        label="urgent",
    )
    forge = _FakeForge(check_status_raises=True)

    report, blocking, fired_labels = deploy_module._evaluate_hygiene(
        (rule,), ("a.txt",), forge, ForgeRef("acme/widgets"), "sha"
    )

    assert fired_labels == ()
    assert blocking  # still blocks, unaffected by the label fix


def test_evaluate_hygiene_p9_label_does_not_fire_when_check_resolves_failure():
    """P9, the other half: a check that resolved to a real non-success
    conclusion must suppress the label identically to a raised check."""
    from pyforge.marshal.core.landing import LandingRule
    from pyforge.marshal.ports.forge import ForgeRef

    rule = LandingRule(
        name="gated-label",
        trigger_path_glob="**",
        trigger_mode="include",
        required_check="ci",
        label="urgent",
    )
    forge = _FakeForge(check_status_map={"ci": "failure"})

    report, blocking, fired_labels = deploy_module._evaluate_hygiene(
        (rule,), ("a.txt",), forge, ForgeRef("acme/widgets"), "sha"
    )

    assert fired_labels == ()
    assert blocking


def test_evaluate_hygiene_p9_label_still_fires_when_check_succeeds():
    """P9 regression guard: a satisfied required_check must still let the
    SAME rule's label fire (the pre-existing, correct half of this
    behavior)."""
    from pyforge.marshal.core.landing import LandingRule
    from pyforge.marshal.ports.forge import ForgeRef

    rule = LandingRule(
        name="gated-label",
        trigger_path_glob="**",
        trigger_mode="include",
        required_check="ci",
        label="urgent",
    )
    forge = _FakeForge(check_status_map={"ci": "success"})

    report, blocking, fired_labels = deploy_module._evaluate_hygiene(
        (rule,), ("a.txt",), forge, ForgeRef("acme/widgets"), "sha"
    )

    assert fired_labels == ("urgent",)
    assert blocking == []


def test_gather_gate_verdicts_p6_skips_a_run_dir_whose_fold_raises_non_typeerror(tmp_path, monkeypatch):
    """P6 (MEDIUM, both reviewers): a run directory whose journal content
    makes `fold` raise something other than TypeError (e.g. ValueError)
    must be skipped, never crash the whole gather."""
    good_dir = tmp_path / "_bmad-output" / "projects" / "acme" / "implementation-artifacts" / "runs" / "good"
    bad_dir = tmp_path / "_bmad-output" / "projects" / "acme" / "implementation-artifacts" / "runs" / "bad"
    good_dir.mkdir(parents=True)
    bad_dir.mkdir(parents=True)

    class _StubFoldResult:
        def __init__(self, entries):
            self.entries = entries

    class _StubEntry:
        def __init__(self, kind, payload):
            self.kind = kind
            self.payload = payload

    def _stub_fold(lines, *, sidecars=None):
        text = "\n".join(lines)
        if "bad-marker" in text:
            raise ValueError("simulated malformed journal content")
        if "good-marker" in text:
            return _StubFoldResult([_StubEntry("manual-landing", {"story_key": "4.4", "gate_verdict": "clean"})])
        return _StubFoldResult([])

    (good_dir / "journal.jsonl").write_text("good-marker\n", encoding="utf-8")
    (bad_dir / "journal.jsonl").write_text("bad-marker\n", encoding="utf-8")

    monkeypatch.setattr(deploy_module, "fold", _stub_fold)

    verdicts = deploy_module._gather_gate_verdicts(LocalFs(), tmp_path, "acme")

    assert verdicts == {"4.4": "clean"}


def test_gather_gate_verdicts_p7_orders_by_mtime_not_directory_name(tmp_path, monkeypatch):
    """P7 (MEDIUM, both reviewers): run directory NAMES are not reliably
    chronologically sortable ("run-10" sorts before "run-2" lexically) --
    the most recently-landed verdict (by mtime) must win, regardless of
    directory-name order."""
    import os
    import time

    runs_dir = tmp_path / "_bmad-output" / "projects" / "acme" / "implementation-artifacts" / "runs"
    older_dir = runs_dir / "acme-run-10"  # lexicographically FIRST
    newer_dir = runs_dir / "acme-run-2"  # lexicographically LAST
    older_dir.mkdir(parents=True)
    newer_dir.mkdir(parents=True)

    def _entry(verdict: str) -> str:
        return (
            json.dumps(
                {
                    "id": {"writer_id": "land-story-1", "counter": 0},
                    "ts": "2026-08-06T00:00:00.000Z",
                    "run_id": "run",
                    "kind": "manual-landing",
                    "phase": "observation",
                    "payload": {
                        "story_key": "4.4",
                        "justification": None,
                        "merge_sha": "deadbeef",
                        "gate_verdict": verdict,
                    },
                }
            )
            + "\n"
        )

    (older_dir / "journal.jsonl").write_text(_entry("gate-failed"), encoding="utf-8")
    (newer_dir / "journal.jsonl").write_text(_entry("clean"), encoding="utf-8")

    # `older_dir` really is older by mtime, despite sorting lexicographically
    # BEFORE `newer_dir` by name.
    now = time.time()
    os.utime(older_dir, (now - 100, now - 100))
    os.utime(newer_dir, (now, now))

    verdicts = deploy_module._gather_gate_verdicts(LocalFs(), tmp_path, "acme")

    assert verdicts == {"4.4": "clean"}


def test_batch_pr_redact_p11_returns_none_on_any_redaction_failure(monkeypatch):
    """P11 (LOW, Blind Hunter): the redaction net must fail closed on ANY
    exception `to_redacted`/its callees raise, not only the hardcoded
    ValueError/LookupError/TypeError allowlist it used to catch."""

    def _raising_to_redacted(payload):
        raise RecursionError("simulated: an exception type outside the old allowlist")

    monkeypatch.setattr(deploy_module, "to_redacted", _raising_to_redacted)

    assert deploy_module._batch_pr_redact("some text") is None


# =====================================================================
# Code review (2026-08-06), remediation pass: P1/P3/P5. Marshal Story 139.25 moved the P3 and P5 cases from the
# retired ``deploy promote`` onto ``reconcile-completions``, the one deploy action left that reconciles on a fold.
# =====================================================================

from pyforge.marshal.core.journal import JournalEntryId  # noqa: E402


def test_deploy_writer_id_p1_unique_across_pid_reuse(monkeypatch):
    """Code review, 2026-08-06, P1 (both reviewers' independent top
    finding, CRITICAL): OS process ids are reused over time. Before this
    fix, `_deploy_writer_id` minted a bare `f"deploy-{action}-{pid}"`, with
    the per-invocation counter always restarting at 0 -- so a crashed
    invocation and a LATER, completely unrelated invocation of the same
    action could mint the IDENTICAL `(writer_id, counter=0)`
    `JournalEntryId` once `_fold_deploy_journal`'s GLOBAL fold combines
    every run directory together (a hazard this diff itself introduced),
    letting the fold mis-pair an outcome from one invocation against an
    intent from a different, unrelated one -- corrupting AD-28's own
    intent/outcome pairing guarantee. Two writer-id mints under the SAME
    mocked pid must now be distinct."""
    monkeypatch.setattr(deploy_module.os, "getpid", lambda: 4242)

    first = deploy_module._deploy_writer_id("promote")
    second = deploy_module._deploy_writer_id("promote")

    assert first != second
    # Both remain valid, filesystem-safe JournalEntryId writer ids.
    JournalEntryId(first, 0)
    JournalEntryId(second, 0)


def test_deploy_writer_id_p1_pid_reuse_does_not_mispair_a_global_fold(tmp_path, monkeypatch):
    """The end-to-end consequence of the P1 fix above: two SEPARATE
    `_DeployRun` invocations of the SAME action, minted under the SAME
    (mocked, reused) pid, produce DISTINCT writer ids -- so
    `_fold_deploy_journal`'s GLOBAL fold across both run directories never
    mis-pairs one invocation's own outcome against the other's own,
    unrelated intent. Run A "crashes" (an open intent for "1.1", no
    outcome); Run B, under the same pid, confirms and closes its own
    disjoint "2.2" intent. Without the fix, both `JournalEntryId`s could
    collide at `(writer_id, counter=0)`, and Run B's own outcome
    (`intent_id` matching that shared id) would incorrectly also close
    Run A's own still-open "1.1" intent in the fold."""
    monkeypatch.setattr(deploy_module.os, "getpid", lambda: 4242)
    fs = LocalFs()

    findings_a: list = []
    run_a = deploy_module._DeployRun(fs, tmp_path, "acme", deploy_module._deploy_writer_id("reconcile-completions"))
    intent_a = run_a.write(
        findings_a,
        kind="deploy-reconcile-plan-mark",
        phase=deploy_module.Phase.INTENT,
        payload={"action": "mark_plan_done", "story_keys": ["1.1"]},
    )
    # Run A "crashes" here -- no outcome is ever written for intent_a.

    findings_b: list = []
    run_b = deploy_module._DeployRun(fs, tmp_path, "acme", deploy_module._deploy_writer_id("reconcile-completions"))
    intent_b = run_b.write(
        findings_b,
        kind="deploy-reconcile-plan-mark",
        phase=deploy_module.Phase.INTENT,
        payload={"action": "mark_plan_done", "story_keys": ["2.2"]},
    )
    run_b.write(
        findings_b,
        kind="deploy-reconcile-plan-mark",
        phase=deploy_module.Phase.OUTCOME,
        payload={"action": "mark_plan_done", "story_keys": ["2.2"]},
        intent_id=intent_b,
    )

    assert intent_a.writer_id != intent_b.writer_id

    fold_findings: list = []
    fold_result = deploy_module._fold_deploy_journal(fs, tmp_path, "acme", fold_findings)
    open_ids = {entry.id for entry in fold_result.open_intents}

    assert intent_a in open_ids  # "1.1" correctly still open -- never crashed
    assert intent_b not in open_ids  # "2.2" correctly closed by its own outcome
    assert fold_findings == []


def test_fold_deploy_journal_p3_reports_a_finding_on_blanket_fold_failure(tmp_path, capsys, monkeypatch):
    """Code review (2026-08-06, P3, Blind Hunter, HIGH): `_fold_deploy_journal`'s
    outer `fold()` call can itself fail on a shape `fold` does not
    tolerate. That used to degrade SILENTLY to an empty `FoldResult` --
    indistinguishable, to every caller, from "confirmed: no open intents
    anywhere" -- making every genuinely open intent across every run
    directory invisible in one shot with zero signal. It must now emit a
    registered MRS-DEPLOY-022 finding naming the failure instead, and the
    guarded action must still proceed normally (never blocking)."""
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    _rc_store(tmp_path, (9, "5-9-title", "in-review"))
    _write_open_intent(
        tmp_path,
        _RC_SLUG,
        run_id="prior-run-1",
        kind="deploy-reconcile-plan-mark",
        story_keys=["9.9"],
    )

    real_fold = deploy_module.fold

    def _raising_fold(lines, *, sidecars=None):
        # Raise only for the REAL cross-run fold attempt (non-empty
        # lines); the fallback `fold((), sidecars={})` this function's own
        # except-clause makes must still succeed, exactly like the real
        # `core.journal.fold` does for an empty input.
        if lines:
            raise ValueError("simulated malformed cross-run journal content")
        return real_fold(lines, sidecars=sidecars or {})

    monkeypatch.setattr(deploy_module, "fold", _raising_fold)

    vcs = _FakeVcs()
    exit_code = deploy_module.run_reconcile_completions(
        _args(project=_RC_SLUG), vcs=vcs, fs=LocalFs(), harness=_NoHarness()
    )
    payload = json.loads(capsys.readouterr().out)

    codes = [finding["code"] for finding in payload["findings"]]
    assert "MRS-DEPLOY-022" in codes
    finding = next(f for f in payload["findings"] if f["code"] == "MRS-DEPLOY-022")
    assert finding["severity"] == "warn"
    # The fold failure means reconciliation could not run at all -- the
    # prior "9.9" open intent is therefore neither reconciled NOR reported
    # as MRS-DEPLOY-021 this run (it is invisible to this fold, exactly
    # the gap MRS-DEPLOY-022 exists to surface instead of hiding).
    assert "MRS-DEPLOY-021" not in codes
    # Never blocking -- the action this run guards still proceeds normally.
    assert exit_code == 0


def test_reconcile_completions_reconciles_one_open_intent_while_leaving_a_disjoint_one_open(
    tmp_path, capsys, monkeypatch
):
    """P5 (MEDIUM, Edge Case Hunter): two DISTINCT open intents of the same
    kind, from two different crashed runs, each naming a disjoint
    story-key subset -- `_reconcile_open_intents`'s loop must reconcile
    the one this run's own live evidence confirms (ticket 5.8's plan reads
    `done`) while INDEPENDENTLY leaving the other open and reporting
    MRS-DEPLOY-021 for it alone."""
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    _rc_store(tmp_path, (8, "5-8-title", "done"))
    vcs = _FakeVcs()

    confirmed_intent = _write_open_intent(
        tmp_path,
        _RC_SLUG,
        run_id="prior-run-confirmed",
        kind="deploy-reconcile-plan-mark",
        story_keys=["5.8"],
        writer_id="prior-crashed-run-a",
    )
    unconfirmed_intent = _write_open_intent(
        tmp_path,
        _RC_SLUG,
        run_id="prior-run-unconfirmed",
        kind="deploy-reconcile-plan-mark",
        story_keys=["9.9"],
        writer_id="prior-crashed-run-b",
    )

    exit_code = deploy_module.run_reconcile_completions(
        _args(project=_RC_SLUG), vcs=vcs, fs=LocalFs(), harness=_NoHarness()
    )

    payload = json.loads(capsys.readouterr().out)
    assert exit_code == 0
    codes = [finding["code"] for finding in payload["findings"]]
    assert codes.count("MRS-DEPLOY-021") == 1
    warn_finding = next(f for f in payload["findings"] if f["code"] == "MRS-DEPLOY-021")
    assert "9.9" in warn_finding["message"]
    assert "5.8" not in warn_finding["message"]

    journal_lines = _find_land_journal_lines(tmp_path, _RC_SLUG)
    reconciliations = [
        line for line in journal_lines if line["phase"] == "outcome" and line["kind"] == "reconciliation"
    ]
    assert len(reconciliations) == 1
    assert reconciliations[0]["intent_id"] == confirmed_intent["id"]
    assert reconciliations[0]["intent_id"] != unconfirmed_intent["id"]


# =====================================================================
# ``marshal deploy reconcile-completions`` (Story 5.9, read on the ticket tree by marshal Stories 139.6 and 139.25):
# a ticket landed by hand is marked done through the landing's one status write, and no spec is promoted.
# ``VcsPort`` is faked and the mark (``dispatch_land.mark_plan_done_on_origin_main``) is recorded; the
# station's tickets are a kit-built store
# (``pyforge.testing_kit.ticket_store``) under ``tmp_path``, read through ``pyforge.core.ticket_tree``.
# Reported completion-path label is ``"not-loop-native"`` (Spec Change Log, 2026-08-12).
# =====================================================================

from _landing_store_support import scratch_landing, stand_in_ticket_mark  # noqa: E402
from pyforge.testing_kit.ticket_store import Entry, Epic, Initiative, Plan, build_store  # noqa: E402

from pyforge.marshal.core.model import Finding, Severity  # noqa: E402

_RC_SLUG = "pyforge-marshal"


class _NoHarness:
    """``run_reconcile_completions`` reads no run journal, no ``state.json`` and no ledger (AD-5; marshal Story
    139.6): any ``HarnessPort`` call at all fails the test from inside the system under test."""

    def __getattr__(self, name):
        def _forbidden(*args, **kwargs):
            raise AssertionError(f"run_reconcile_completions must never call HarnessPort.{name!r}")

        return _forbidden


def _rc_store(tmp_path: Path, *tickets: tuple[int, str, str | None]) -> None:
    """The marshal initiative with epic 5 holding ``(entry id, v6_key, plan status)`` tickets, ``None`` = no plan."""
    entries = tuple(
        Entry(n, f"Ticket {key}", v6_key=key, plan=None if status is None else Plan(status))
        for n, key, status in tickets
    )
    build_store(tmp_path, [Initiative("marshal", epics=(Epic(5, "Hand-landed work", entries=entries),))])


def _record_marks(monkeypatch, result=None) -> list[tuple[Path, str, str]]:
    calls: list[tuple[Path, str, str]] = []

    def mark(vcs, git_root, project_slug, ref, **_kwargs):
        calls.append((Path(git_root), project_slug, ref))
        return result

    monkeypatch.setattr(deploy_module, "mark_plan_done_on_origin_main", mark, raising=False)
    return calls


def _not_loop_native_subject(branch_segment: str, pr: int = 500) -> str:
    """A real GitHub PR-merge commit-subject shape -- the route this command exists to detect: a story landed via a
    route Marshal itself did not drive (see ``core.promotion.marshal_native_merged_keys``)."""
    return f"Merge pull request #{pr} from rxm7706/marshal/{branch_segment}"  # the station's branch, short name


def _rc_run(tmp_path, capsys, monkeypatch, *, subjects, fmt="json"):
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    vcs = _FakeVcs(main_subjects=subjects)
    exit_code = deploy_module.run_reconcile_completions(
        _args(project=_RC_SLUG, format=fmt), vcs=vcs, fs=LocalFs(), harness=_NoHarness()
    )
    out = capsys.readouterr().out
    return exit_code, (json.loads(out) if fmt == "json" else out), vcs


@pytest.mark.parametrize("status", ["in-review", "built"])
def test_reconcile_completions_marks_a_hand_landed_ticket_done_and_writes_no_ledger(
    tmp_path, capsys, monkeypatch, status
):
    _rc_store(tmp_path, (9, "5-9-title", status))
    marks = _record_marks(monkeypatch)

    exit_code, payload, _vcs = _rc_run(tmp_path, capsys, monkeypatch, subjects=(_not_loop_native_subject("5-9-title"),))

    assert exit_code == 0, payload["findings"]
    assert marks == [(tmp_path, _RC_SLUG, "5.9")]
    assert payload["data"]["advanced"] == ["5.9"]
    assert "promoted" not in payload["data"]
    assert payload["data"]["missing_from_ledger"] == []
    projects = tmp_path / "_bmad-output" / "projects" / _RC_SLUG
    assert not (projects / "planning-artifacts" / "sprint-status-ledger.yaml").exists()
    assert not (projects / "implementation-artifacts" / "sprint-status.yaml").exists()
    entries = _find_land_journal_lines(tmp_path, _RC_SLUG)
    marks_journaled = [e for e in entries if e["kind"] == "deploy-reconcile-plan-mark"]
    assert [e["phase"] for e in marks_journaled] == ["intent", "outcome"]
    assert marks_journaled[0]["payload"]["story_keys"] == ["5.9"]


class _RecordingFs(LocalFs):
    """A ``LocalFs`` that records the path of every write it is asked for (a copy records its destination)."""

    def __init__(self) -> None:
        super().__init__()
        self.written: list[Path] = []

    def write_text_atomic(self, path, content):
        self.written.append(Path(path))
        return super().write_text_atomic(path, content)

    def copy_file(self, src, dst):
        self.written.append(Path(dst))
        return super().copy_file(src, dst)

    def ensure_dir(self, path):
        self.written.append(Path(path))
        return super().ensure_dir(path)

    def append_line(self, path, line, *, fsync):
        self.written.append(Path(path))
        return super().append_line(path, line, fsync=fsync)

    def create_dir_exclusive(self, path):
        self.written.append(Path(path))
        return super().create_dir_exclusive(path)

    def acquire_advisory_lock(self, path, *, timeout_s):
        self.written.append(Path(path))
        return super().acquire_advisory_lock(path, timeout_s=timeout_s)


@pytest.mark.parametrize("status", ["in-review", "built"])
def test_reconcile_completions_marks_the_plan_and_promotes_no_tier3_spec(tmp_path, capsys, monkeypatch, status):
    """Marshal Story 139.25: a ticket landed by hand whose Tier-3 spec still exists is marked ``done`` through the
    landing's one status write, and the run makes no write and no commit under ``planning-artifacts``: the plan is
    tracked in the ticket tree, so there is no second commit that promotes a spec."""
    _rc_store(tmp_path, (9, "5-9-title", status))
    _write_tier3_spec(tmp_path, _RC_SLUG, "5-9-title", _VALID_SPEC)
    marks = _record_marks(monkeypatch)
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    fs = _RecordingFs()
    vcs = _FakeVcs(main_subjects=(_not_loop_native_subject("5-9-title"),))

    exit_code = deploy_module.run_reconcile_completions(_args(project=_RC_SLUG), vcs=vcs, fs=fs, harness=_NoHarness())

    payload = json.loads(capsys.readouterr().out)
    assert exit_code == 0, payload["findings"]
    assert marks == [(tmp_path, _RC_SLUG, "5.9")]
    assert payload["data"]["advanced"] == ["5.9"]
    assert [path for path in fs.written if "planning-artifacts" in path.parts] == []
    assert vcs.commit_calls == []


@pytest.mark.parametrize("status", ["done", "blocked", "dropped", "in-progress", "ready-for-dev"])
def test_reconcile_completions_never_marks_a_ticket_a_landing_would_not_mark(tmp_path, capsys, monkeypatch, status):
    _rc_store(tmp_path, (9, "5-9-title", status))
    marks = _record_marks(monkeypatch)

    exit_code, payload, _vcs = _rc_run(tmp_path, capsys, monkeypatch, subjects=(_not_loop_native_subject("5-9-title"),))

    assert exit_code == 0, payload["findings"]
    assert marks == []
    assert payload["data"]["advanced"] == []
    assert [f for f in payload["findings"] if f["code"] != "MRS-DEPLOY-026"] == []


def test_reconcile_completions_reports_a_hand_landed_ticket_with_no_plan(tmp_path, capsys, monkeypatch):
    _rc_store(tmp_path, (9, "5-9-title", None))
    marks = _record_marks(monkeypatch)

    exit_code, payload, _vcs = _rc_run(tmp_path, capsys, monkeypatch, subjects=(_not_loop_native_subject("5-9-title"),))

    assert exit_code == 0
    assert marks == []
    assert payload["data"]["missing_from_ledger"] == ["5.9"]
    [finding] = [f for f in payload["findings"] if f["code"] == "MRS-DEPLOY-026"]
    assert "5.9" in finding["message"] and "no plan" in finding["message"]


def test_reconcile_completions_reports_a_failed_mark(tmp_path, capsys, monkeypatch):
    _rc_store(tmp_path, (9, "5-9-title", "in-review"))
    failed = Finding(code="MRS-DISP-071", severity=Severity.ERROR, message="ticket 5.9 could not be marked")
    marks = _record_marks(monkeypatch, failed)

    exit_code, payload, _vcs = _rc_run(tmp_path, capsys, monkeypatch, subjects=(_not_loop_native_subject("5-9-title"),))

    assert exit_code == 4  # the ERROR verdict's exit code
    assert len(marks) == 1
    assert payload["data"]["advanced"] == []
    assert [f["code"] for f in payload["findings"]] == ["MRS-DISP-071"]
    entries = [e for e in _find_land_journal_lines(tmp_path, _RC_SLUG) if e["kind"] == "deploy-reconcile-plan-mark"]
    assert [e["phase"] for e in entries] == ["intent"], "a failed mark leaves its intent open for a later run"


def test_reconcile_completions_closes_an_open_mark_intent_once_the_plan_reads_done(tmp_path, capsys, monkeypatch):
    _rc_store(tmp_path, (9, "5-9-title", "in-review"))
    _record_marks(monkeypatch, Finding(code="MRS-DISP-071", severity=Severity.ERROR, message="push refused"))
    _rc_run(tmp_path, capsys, monkeypatch, subjects=(_not_loop_native_subject("5-9-title"),))
    _rc_store(tmp_path, (9, "5-9-title", "done"))
    marks = _record_marks(monkeypatch)

    exit_code, payload, _vcs = _rc_run(tmp_path, capsys, monkeypatch, subjects=(_not_loop_native_subject("5-9-title"),))

    assert exit_code == 0, payload["findings"]
    assert marks == []
    reconciliations = [
        e
        for e in _find_land_journal_lines(tmp_path, _RC_SLUG)
        if e["kind"] == "reconciliation" and e["phase"] == "outcome"
    ]
    assert len(reconciliations) == 1


def test_reconcile_completions_run_again_before_a_pull_leaves_no_open_intent(tmp_path, capsys, monkeypatch):
    """The checkout reads the ticket ``in-review``; ``origin/main`` (a bare remote with the real mark) already reads it
    ``done``. Each run marks it, finds nothing to change, reads ``done`` on a fresh ``origin/main`` and closes its intent,
    so the second run before a pull leaves nothing open (the retired ledger promotion was as idempotent)."""
    root = tmp_path / "checkout"
    root.mkdir()
    _rc_store(root, (9, "5-9-title", "in-review"))
    scratch = tmp_path / "scratch"
    scratch.mkdir()
    remote, clone = scratch_landing(scratch, [None] * 8 + ["done"], epic_id=5)
    stand_in_ticket_mark(monkeypatch, "done")
    real_mark = deploy_module.mark_plan_done_on_origin_main

    def mark_on_the_scratch_remote(_vcs, _git_root, project_slug, ref, **kwargs):
        return real_mark(GitVcs(), clone, project_slug, ref, **kwargs)

    monkeypatch.setattr(deploy_module, "mark_plan_done_on_origin_main", mark_on_the_scratch_remote)
    tip_before = subprocess.run(
        ["git", "-C", str(remote), "rev-parse", "refs/heads/main"], capture_output=True, text=True, check=True
    ).stdout

    for _run in range(2):
        exit_code, payload, _vcs = _rc_run(root, capsys, monkeypatch, subjects=(_not_loop_native_subject("5-9-title"),))

        assert exit_code == 0, payload["findings"]
        assert payload["data"]["advanced"] == ["5.9"]
        assert [f for f in payload["findings"] if f["code"] in ("MRS-DISP-071", "MRS-DEPLOY-021")] == []

    entries = [e for e in _find_land_journal_lines(root, _RC_SLUG) if e["kind"] == "deploy-reconcile-plan-mark"]
    assert [e["phase"] for e in entries] == ["intent", "outcome", "intent", "outcome"]
    open_intents = deploy_module._fold_deploy_journal(LocalFs(), root, _RC_SLUG, []).open_intents
    assert [i for i in open_intents if i.kind == "deploy-reconcile-plan-mark"] == []
    tip_after = subprocess.run(
        ["git", "-C", str(remote), "rev-parse", "refs/heads/main"], capture_output=True, text=True, check=True
    ).stdout
    assert tip_after == tip_before


def test_reconcile_completions_reports_a_project_with_no_ticket_tree(tmp_path, capsys, monkeypatch):
    monkeypatch.setattr(deploy_module, "repo_root", lambda: tmp_path)
    marks = _record_marks(monkeypatch)
    vcs = _FakeVcs(main_subjects=("Merge pull request #500 from rxm7706/acme/5-9-title",))

    exit_code = deploy_module.run_reconcile_completions(_args(), vcs=vcs, fs=LocalFs(), harness=_NoHarness())

    payload = json.loads(capsys.readouterr().out)
    assert exit_code == 0
    assert marks == []
    assert payload["data"]["advanced"] == []
    [finding] = [f for f in payload["findings"] if f["code"] == "MRS-DEPLOY-024"]
    assert "'acme'" in finding["message"] and "ticket tree" in finding["message"]
    assert vcs.commit_calls == []


def test_reconcile_completions_excludes_a_marshal_native_landed_key(tmp_path, capsys, monkeypatch):
    """A story merged via the AD-24 templated form (what ``deploy land-story`` renders) is Marshal-driven, and
    reconcile-completions leaves it alone entirely."""
    _rc_store(tmp_path, (3, "5-3-title", "in-review"))
    marks = _record_marks(monkeypatch)

    exit_code, payload, vcs = _rc_run(tmp_path, capsys, monkeypatch, subjects=(f"Merge {_RC_SLUG}/5-3 into main",))

    assert exit_code == 0
    assert marks == []
    assert payload["data"]["advanced"] == []
    assert payload["findings"] == []
    assert vcs.commit_calls == []


def test_reconcile_completions_git_match_for_a_key_no_ticket_carries_is_silent(tmp_path, capsys, monkeypatch):
    """Marshal Story 139.25: the plan's join corroborates a merge; a merged key that no ticket of the station
    carries (another station's, or history from before the move) is neither marked nor reported."""
    _rc_store(tmp_path, (1, "5-1-title", "in-review"))
    marks = _record_marks(monkeypatch)

    exit_code, payload, vcs = _rc_run(tmp_path, capsys, monkeypatch, subjects=(_not_loop_native_subject("5-9-title"),))

    assert exit_code == 0
    assert marks == []
    assert payload["data"]["advanced"] == [] and payload["data"]["missing_from_ledger"] == []
    assert payload["findings"] == []
    assert vcs.commit_calls == []


def test_reconcile_completions_a_plan_alone_with_no_merge_evidence_never_marks(tmp_path, capsys, monkeypatch):
    _rc_store(tmp_path, (9, "5-9-title", "in-review"))
    marks = _record_marks(monkeypatch)

    exit_code, payload, _vcs = _rc_run(tmp_path, capsys, monkeypatch, subjects=())

    assert exit_code == 0
    assert marks == []
    assert payload["data"]["advanced"] == []


def test_reconcile_completions_text_format_smoke(tmp_path, capsys, monkeypatch):
    _rc_store(tmp_path, (9, "5-9-title", "in-review"))
    _record_marks(monkeypatch)

    exit_code, out, _vcs = _rc_run(
        tmp_path, capsys, monkeypatch, subjects=(_not_loop_native_subject("5-9-title"),), fmt="text"
    )

    assert "deploy reconcile-completions" in out
    assert "advanced: 1 (5.9)" in out
    assert "promoted" not in out
    assert exit_code == 0


def test_reconcile_completions_subparser_is_registered():
    """The new ``reconcile-completions`` action parses without error and
    dispatches to ``run_reconcile_completions`` -- mirrors this module's
    own convention of a bare parser-wiring smoke test."""
    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(dest="command")
    deploy_module.add_deploy_subparser(subparsers)

    args = parser.parse_args(["deploy", "reconcile-completions", "--project", "acme", "--format", "json"])
    assert args.handler is deploy_module.run_reconcile_completions
    assert args.project == "acme"
    assert args.format == "json"


@pytest.mark.parametrize(
    "argv",
    [["promote", "--project", "acme"], ["recover-spec", "acme", "4.2"], ["refresh-feed", "--project", "acme"]],
    ids=["promote", "recover-spec", "refresh-feed"],
)
def test_a_retired_deploy_verb_is_refused_as_an_unknown_verb(argv, monkeypatch, capsys):
    """Marshal Story 139.25: ``promote``, ``recover-spec`` and ``refresh-feed`` are gone, so ``marshal deploy``
    refuses each the way it refuses any verb it never had -- marshal's usage exit code, before any handler runs.
    (On a tree that still has them the stubs below stand in for their handlers, so the run touches nothing.)"""
    from pyforge.marshal.cli.main import main
    from pyforge.marshal.core.verdict import EXIT_USAGE

    for name in ("run_promote", "run_recover_spec", "run_refresh_feed"):
        monkeypatch.setattr(deploy_module, name, lambda *_args, **_kwargs: 0, raising=False)

    exit_code = main(["deploy", *argv])

    assert exit_code == EXIT_USAGE
    assert "invalid choice" in capsys.readouterr().err


def test_unreachable_promotions_for_slug_reads_nothing_unreachable(tmp_path):
    """Marshal Story 139.25: teardown's AD-29 seam answers ``()`` -- a plan is tracked in the ticket tree, so a
    merged story whose pre-move Tier-3 spec was never promoted is not a paper trail a teardown can lose -- and it
    makes no git call to say so."""
    _write_tier3_spec(tmp_path, "acme", "1-2-title", _VALID_SPEC)
    vcs = _FakeVcs(main_subjects=("Merge acme/1-2 into main",), main_raises=True)

    assert deploy_module.unreachable_promotions_for_slug(tmp_path, "acme", vcs=vcs, fs=LocalFs()) == ()
    assert vcs.commit_calls == []


def test_a_configured_origin_that_cannot_be_read_notes_the_skipped_push_route():
    class _Origin:
        def has_remote(self, root, name):
            return name == "origin"

    findings = []
    deploy_module._note_push_route_skipped(_Origin(), Path("."), findings, deploy_module.VcsCommandError("boom"))
    assert findings[0].code == "MRS-DEPLOY-029"
    assert findings[0].message.startswith("push route skipped:")


def test_a_missing_origin_stays_silent():
    findings = []
    deploy_module._note_push_route_skipped(object(), Path("."), findings, deploy_module.VcsCommandError("boom"))
    assert findings == []
