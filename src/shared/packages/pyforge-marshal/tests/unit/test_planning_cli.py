"""``marshal planning chain-regenerate`` handler: argv in, envelope and exit code out.

The CAP-5 parameter and parser tests live in ``test_chain_regen.py`` and its live-tree sibling; this module drives
``run_planning_chain_regenerate`` end to end under ``tmp_path`` through the real parser: the orchestrated chain
with the plan invoker (text and JSON), every refusal and failure the handler turns into a finding, the
``--live``, ``--stage`` and ``--resume`` wiring, and a dead stdout. Nothing here reads outside the tree it builds.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

import pytest
from _chain_regen_support import RecordingInvoker, seed_project

from pyforge.marshal.adapters import skill_invoke_harness
from pyforge.marshal.adapters.skill_invoke_harness import HarnessSkillInvoker, SkillInvokeError
from pyforge.marshal.adapters.vcs_git import stage_index_paths
from pyforge.marshal.cli import planning as planning_cli
from pyforge.marshal.cli.main import _build_parser
from pyforge.marshal.core.chain_regen import FULL_CHAIN_PHASES, OrchestratedChainReport, cap5_defaults
from pyforge.marshal.core.model import Verdict
from pyforge.marshal.core.verdict import EXIT_OK, exit_code_for

_UNEVALUABLE = exit_code_for(Verdict.UNEVALUABLE)
_ERROR = exit_code_for(Verdict.ERROR)


def _args(tmp_path: Path, *extra: str, project: str = "acme", fmt: str = "json") -> argparse.Namespace:
    """Parse ``marshal planning chain-regenerate`` argv through the real parser, rooted at ``tmp_path``."""
    return _build_parser().parse_args(
        [
            "planning",
            "chain-regenerate",
            "--project",
            project,
            "--dream",
            "docs/dreams/demo.md",
            "--root",
            str(tmp_path),
            "--format",
            fmt,
            *extra,
        ]
    )


def _run_json(capsys: pytest.CaptureFixture[str], args: argparse.Namespace) -> tuple[int, dict[str, object]]:
    code = args.handler(args)
    return code, json.loads(capsys.readouterr().out)


def _regen(payload: dict[str, object]) -> dict[str, object]:
    data = payload["data"]
    assert isinstance(data, dict)
    regen = data["planning_chain_regeneration"]
    assert isinstance(regen, dict)
    return regen


def _phases(regen: dict[str, object]) -> list[dict[str, object]]:
    phases = regen["phases"]
    assert isinstance(phases, list)
    return phases


def _finding_codes(payload: dict[str, object]) -> list[str]:
    findings = payload["findings"]
    assert isinstance(findings, list)
    return [f["code"] for f in findings]


def _messages(payload: dict[str, object]) -> list[str]:
    findings = payload["findings"]
    assert isinstance(findings, list)
    return [f["message"] for f in findings]


def _plant_orphan_spec(tmp_path: Path) -> None:
    """A Spec folder whose ``owner-dream`` file does not exist: ``find_orphans`` reports it."""
    orphan = tmp_path / "_bmad-output" / "projects" / "acme" / "planning-artifacts" / "specs" / "spec-orphan"
    orphan.mkdir(parents=True)
    (orphan / "SPEC.md").write_text(
        "---\nowner-dream: docs/dreams/missing-forever.md\n---\n# Orphan\n",
        encoding="utf-8",
    )


# ---------------------------------------------------------------------------
# The default run: plan invoker, whole chain, one envelope
# ---------------------------------------------------------------------------


def test_default_run_completes_the_full_chain_and_reports_each_phase_as_json(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    seed_project(tmp_path, "acme")
    code, payload = _run_json(capsys, _args(tmp_path))

    assert code == EXIT_OK
    assert payload["command"] == "planning chain-regenerate"
    assert payload["verdict"] == Verdict.CLEAN.value
    assert payload["findings"] == []
    regen = _regen(payload)
    defaults = cap5_defaults()
    assert regen["project"] == "acme"
    assert regen["mode"] == defaults["mode"]
    assert regen["status"] == "complete"
    assert regen["auto_commit"] is False
    assert regen["preserve_code_status_hook"] is defaults["preserve_code_status"]
    assert regen["apply_orphans_hook"] is defaults["apply_orphans"]
    assert regen["stage_hook"] is defaults["stage"]
    assert regen["orphan_manifest_written"] is True
    assert regen["orphans"] == []
    phases = _phases(regen)
    assert [p["name"] for p in phases] == list(FULL_CHAIN_PHASES)
    assert {p["status"] for p in phases} == {"complete"}
    by_name = {p["name"]: p for p in phases}
    # The plan invoker only records intent: its detail names the skill and the phase it would have run.
    assert by_name["prd"]["skill"] == "bmad-prd"
    assert by_name["prd"]["detail"] == "planned: bmad-prd phase=prd project=acme"
    assert by_name["prd"]["attempts"] == 1
    run_dir = Path(str(regen["run_dir"]))
    assert run_dir.is_dir()
    assert (run_dir / "state.yaml").is_file()


def test_minimal_flag_skips_research_and_brief(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    seed_project(tmp_path, "acme")
    code, payload = _run_json(capsys, _args(tmp_path, "--minimal"))

    assert code == EXIT_OK
    regen = _regen(payload)
    assert regen["mode"] == "minimal"
    statuses = {p["name"]: p["status"] for p in _phases(regen)}
    assert statuses["research"] == "skipped"
    assert statuses["brief"] == "skipped"
    assert statuses["prd"] == "complete"


def test_absolute_dream_path_is_used_as_given(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    seed_project(tmp_path, "acme")
    args = _args(tmp_path)
    args.dream = str(tmp_path / "docs" / "dreams" / "demo.md")
    code, payload = _run_json(capsys, args)

    assert code == EXIT_OK
    assert _regen(payload)["dream"] == args.dream


def test_root_defaults_to_the_repository_root(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
):
    seed_project(tmp_path, "acme")
    monkeypatch.setattr(planning_cli, "repo_root", lambda: tmp_path)
    args = _args(tmp_path)
    args.root = None
    code, payload = _run_json(capsys, args)

    assert code == EXIT_OK
    assert Path(str(_regen(payload)["run_dir"])).is_relative_to(tmp_path)


def test_text_output_names_the_phases_the_hooks_and_no_findings(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    seed_project(tmp_path, "acme")
    args = _args(tmp_path, fmt="text")
    code = args.handler(args)
    lines = capsys.readouterr().out.splitlines()

    assert code == EXIT_OK
    assert lines[0] == (
        "planning chain-regenerate mode=full project=acme status=complete auto_commit=False verdict=clean"
    )
    assert lines[1].startswith("run_dir: ") and "acme" in lines[1]
    assert lines[2] == "phases:"
    assert lines[3] == "  - spec: complete (attempts=1; planned: bmad-spec phase=spec project=acme)"
    assert any(line.startswith("  - orphan_report: complete") for line in lines)
    assert lines[-1] == "hooks: preserve_code_status=True apply_orphans=False stage=False"
    assert not any("MRS-CHAIN" in line for line in lines)


def test_text_output_lists_orphans_as_not_deleted_and_the_opt_out_hooks(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    seed_project(tmp_path, "acme")
    _plant_orphan_spec(tmp_path)
    args = _args(tmp_path, "--no-preserve-code-status", fmt="text")
    code = args.handler(args)
    out = capsys.readouterr().out

    assert code == EXIT_OK
    assert "orphans (not deleted):" in out
    orphan_line = next(line for line in out.splitlines() if line.startswith("  - [spec]"))
    assert "spec-orphan" in orphan_line
    assert "hooks: preserve_code_status=False apply_orphans=False stage=False" in out
    # Listing an orphan is not deleting it.
    spec_dir = tmp_path / "_bmad-output" / "projects" / "acme" / "planning-artifacts" / "specs" / "spec-orphan"
    assert spec_dir.is_dir()


def test_json_output_carries_each_orphan_with_kind_path_and_reason(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    seed_project(tmp_path, "acme")
    _plant_orphan_spec(tmp_path)
    code, payload = _run_json(capsys, _args(tmp_path))

    assert code == EXIT_OK
    orphans = _regen(payload)["orphans"]
    assert isinstance(orphans, list) and orphans
    assert all(set(o) == {"kind", "path", "reason"} for o in orphans)
    assert any(o["kind"] == "spec" and "spec-orphan" in o["path"] for o in orphans)


# ---------------------------------------------------------------------------
# Refusals: a finding and no chain
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("slug", ["", "   ", "a/b", "a\\b", "..", "acme..x"])
def test_invalid_project_slug_is_refused_before_any_run(tmp_path: Path, capsys: pytest.CaptureFixture[str], slug: str):
    seed_project(tmp_path, "acme")
    code, payload = _run_json(capsys, _args(tmp_path, project=slug))

    assert code == _UNEVALUABLE
    assert _finding_codes(payload) == ["MRS-CHAIN-001"]
    assert _messages(payload) == [f"invalid project slug: {slug.strip()!r}"]
    assert payload["data"] == {}
    assert not (tmp_path / "_bmad-output" / "projects" / "acme" / "planning-artifacts" / ".chain-regen").exists()


def test_a_chain_mode_outside_full_and_minimal_is_refused_by_the_resolver():
    """argparse ``choices`` stop this at the parser; a hand-built namespace reaches the resolver's own guard."""
    with pytest.raises(ValueError, match="invalid chain_mode: 'turbo'"):
        planning_cli.resolve_chain_mode(argparse.Namespace(chain_mode="turbo", minimal=False))


def test_flag_conflict_prints_the_finding_in_text_form(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    seed_project(tmp_path, "acme")
    args = _args(tmp_path, "--minimal", "--chain-mode", "full", fmt="text")
    code = args.handler(args)
    lines = capsys.readouterr().out.splitlines()

    assert code == _UNEVALUABLE
    assert lines[0] == "planning chain-regenerate: verdict=unevaluable"
    assert lines[1].startswith("MRS-CHAIN-001 error: --minimal conflicts with --chain-mode 'full'")
    assert len(lines) == 2


def test_missing_planning_tree_is_a_finding_not_a_traceback(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    (tmp_path / "docs" / "dreams").mkdir(parents=True)
    (tmp_path / "docs" / "dreams" / "demo.md").write_text("# demo\n", encoding="utf-8")
    code, payload = _run_json(capsys, _args(tmp_path))

    assert code == _UNEVALUABLE
    assert _finding_codes(payload) == ["MRS-CHAIN-001"]
    assert _messages(payload)[0].startswith("planning-artifacts missing: ")
    assert payload["data"] == {}


def test_missing_dream_is_a_finding_naming_the_dream(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    seed_project(tmp_path, "acme")
    (tmp_path / "docs" / "dreams" / "demo.md").unlink()
    code, payload = _run_json(capsys, _args(tmp_path))

    assert code == _UNEVALUABLE
    assert _finding_codes(payload) == ["MRS-CHAIN-001"]
    assert "dream not found" in _messages(payload)[0]
    assert "demo.md" in _messages(payload)[0]


def test_resume_without_an_incomplete_journal_is_a_finding(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    seed_project(tmp_path, "acme")
    code, payload = _run_json(capsys, _args(tmp_path, "--resume"))

    assert code == _UNEVALUABLE
    assert _finding_codes(payload) == ["MRS-CHAIN-001"]
    assert _messages(payload)[0].startswith("no incomplete chain-regen journal under ")


def test_resume_against_another_projects_journal_is_refused(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
):
    """A journal under ``acme`` that names a different project: ``ValueError`` becomes a finding."""
    seed_project(tmp_path, "acme")
    monkeypatch.setattr(planning_cli, "PlanSkillInvoker", lambda: RecordingInvoker(blocked_at="prd"))
    code, payload = _run_json(capsys, _args(tmp_path))
    assert code == _ERROR  # the chain blocked mid-run, leaving an incomplete journal

    state = Path(str(_regen(payload)["run_dir"])) / "state.yaml"
    state.write_text(state.read_text(encoding="utf-8").replace("project: acme", "project: other", 1), encoding="utf-8")
    code, payload = _run_json(capsys, _args(tmp_path, "--resume"))

    assert code == _UNEVALUABLE
    assert _finding_codes(payload) == ["MRS-CHAIN-001"]
    assert "does not match --project 'acme'" in _messages(payload)[0]
    assert payload["data"] == {}


# ---------------------------------------------------------------------------
# A chain that halts: blocked, failed, resumed
# ---------------------------------------------------------------------------


def test_blocked_phase_halts_the_chain_with_a_blocked_finding_then_resume_finishes_it(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
):
    seed_project(tmp_path, "acme")
    invoker = RecordingInvoker(blocked_at="prd")
    with monkeypatch.context() as patched:
        patched.setattr(planning_cli, "PlanSkillInvoker", lambda: invoker)
        code, payload = _run_json(capsys, _args(tmp_path, "--minimal"))

    assert code == _ERROR
    assert _finding_codes(payload) == ["MRS-CHAIN-005"]
    regen = _regen(payload)
    assert regen["status"] == "blocked"
    assert f"chain blocked mid-run (journal at {regen['run_dir']})" in _messages(payload)[0]
    statuses = {p["name"]: p["status"] for p in _phases(regen)}
    assert statuses["prd"] == "blocked"
    assert "architecture" not in statuses  # nothing after the blocked phase ran
    assert invoker.calls == ["bmad-spec", "bmad-prd"]

    # The journal outlives the run: --resume (default invoker again) picks it up and finishes it.
    code, payload = _run_json(capsys, _args(tmp_path, "--resume"))

    assert code == EXIT_OK
    resumed = _regen(payload)
    assert resumed["status"] == "complete"
    assert resumed["run_id"] == regen["run_id"]
    # The resumed journal keeps the mode it started with, not the default.
    assert resumed["mode"] == "minimal"


def test_phase_that_keeps_failing_halts_the_chain_with_a_failed_finding(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
):
    seed_project(tmp_path, "acme")
    monkeypatch.setattr(planning_cli, "PlanSkillInvoker", lambda: RecordingInvoker(fail_times=99))
    code, payload = _run_json(capsys, _args(tmp_path))

    assert code == _ERROR
    assert _finding_codes(payload) == ["MRS-CHAIN-002"]
    regen = _regen(payload)
    assert regen["status"] == "failed"
    assert f"chain failed mid-run (journal at {regen['run_dir']})" in _messages(payload)[0]
    first = _phases(regen)[0]
    assert (first["name"], first["status"]) == ("spec", "failed")


# ---------------------------------------------------------------------------
# --live and the harness: errors become findings, a missing binary fails the phase
# ---------------------------------------------------------------------------


def test_live_flag_uses_the_harness_invoker_and_a_missing_binary_fails_the_phase(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
):
    seed_project(tmp_path, "acme")
    built: list[bool] = []
    real_init = HarnessSkillInvoker.__init__

    def recording_init(self: HarnessSkillInvoker, *, live: bool = False) -> None:
        built.append(live)
        real_init(self, live=live)

    monkeypatch.setattr(HarnessSkillInvoker, "__init__", recording_init)
    monkeypatch.setattr(HarnessSkillInvoker, "binary_present", lambda self: False)
    code, payload = _run_json(capsys, _args(tmp_path, "--live"))

    assert built == [True]
    assert code == _ERROR
    assert _finding_codes(payload) == ["MRS-CHAIN-002"]
    first = _phases(_regen(payload))[0]
    assert first["status"] == "failed"
    assert first["detail"] == "session harness binary not found on PATH (cursor)"


def test_without_live_the_plan_invoker_never_builds_a_harness(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
):
    seed_project(tmp_path, "acme")

    def refuse(*_a: object, **_k: object) -> None:
        raise AssertionError("the harness invoker is for --live only")

    monkeypatch.setattr(skill_invoke_harness, "HarnessSkillInvoker", refuse)
    code, _payload = _run_json(capsys, _args(tmp_path))

    assert code == EXIT_OK


@pytest.mark.parametrize("error", [SkillInvokeError("launch refused"), OSError("disk gone")])
def test_harness_and_os_errors_become_a_skill_harness_finding(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch, error: Exception
):
    seed_project(tmp_path, "acme")

    def boom(**_kwargs: object) -> OrchestratedChainReport:
        raise error

    monkeypatch.setattr(planning_cli, "run_orchestrated_chain", boom)
    code, payload = _run_json(capsys, _args(tmp_path))

    assert code == _ERROR
    assert _finding_codes(payload) == ["MRS-CHAIN-002"]
    assert _messages(payload) == [f"skill harness error: {error}"]
    assert payload["data"] == {}


def test_an_unrelated_exception_is_not_swallowed(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    seed_project(tmp_path, "acme")

    def boom(**_kwargs: object) -> OrchestratedChainReport:
        raise RuntimeError("a real bug")

    monkeypatch.setattr(planning_cli, "run_orchestrated_chain", boom)
    args = _args(tmp_path)

    with pytest.raises(RuntimeError, match="a real bug"):
        args.handler(args)


# ---------------------------------------------------------------------------
# Flag wiring into the orchestrator: auto_commit never, stager only with --stage
# ---------------------------------------------------------------------------


def _capture_orchestrator_call(monkeypatch: pytest.MonkeyPatch) -> dict[str, object]:
    seen: dict[str, object] = {}

    def fake(**kwargs: object) -> OrchestratedChainReport:
        seen.update(kwargs)
        return OrchestratedChainReport(
            project=str(kwargs["project"]),
            dream=str(kwargs["dream"]),
            mode="minimal" if kwargs["mode"] == "minimal" else "full",
            run_id="run-x",
            run_dir="/nowhere/run-x",
            status="complete",
            phases=(),
            orphans=(),
            orphan_manifest_written=False,
            auto_commit=False,
            preserve_code_status_hook=bool(kwargs["preserve_code_status"]),
            apply_orphans_hook=bool(kwargs["apply_orphans"]),
            stage_hook=bool(kwargs["stage"]),
        )

    monkeypatch.setattr(planning_cli, "run_orchestrated_chain", fake)
    return seen


def test_defaults_reach_the_orchestrator_without_a_stager_and_never_auto_commit(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
):
    seen = _capture_orchestrator_call(monkeypatch)
    code, _payload = _run_json(capsys, _args(tmp_path))

    assert code == EXIT_OK
    defaults = cap5_defaults()
    assert seen["mode"] == defaults["chain_mode"]
    assert seen["resume"] is defaults["resume"]
    assert seen["auto_commit"] is False
    assert seen["preserve_code_status"] is defaults["preserve_code_status"]
    assert seen["apply_orphans"] is defaults["apply_orphans"]
    assert seen["stage"] is defaults["stage"]
    assert seen["stager"] is None
    assert seen["root"] == tmp_path.resolve()
    assert seen["dream"] == (tmp_path / "docs" / "dreams" / "demo.md").resolve()


def test_every_opt_in_flag_reaches_the_orchestrator_and_stage_wires_the_git_stager(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
):
    seen = _capture_orchestrator_call(monkeypatch)
    args = _args(tmp_path, "--stage", "--apply-orphans", "--resume", "--no-preserve-code-status", "--minimal")
    code, payload = _run_json(capsys, args)

    assert code == EXIT_OK
    assert seen["mode"] == "minimal"
    assert seen["resume"] is True
    assert seen["auto_commit"] is False
    assert seen["preserve_code_status"] is False
    assert seen["apply_orphans"] is True
    assert seen["stage"] is True
    assert seen["stager"] is stage_index_paths
    regen = _regen(payload)
    assert (regen["preserve_code_status_hook"], regen["apply_orphans_hook"], regen["stage_hook"]) == (
        False,
        True,
        True,
    )


def _git(tmp_path: Path, *argv: str) -> str:
    done = subprocess.run(["git", *argv], cwd=tmp_path, check=True, capture_output=True, text=True)
    return done.stdout


def test_stage_flag_indexes_regenerated_planning_paths_without_committing(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    seed_project(tmp_path, "acme")
    _git(tmp_path, "init", "-q")
    _git(tmp_path, "config", "user.email", "test@example.com")
    _git(tmp_path, "config", "user.name", "test")
    _git(tmp_path, "add", "-A")
    _git(tmp_path, "commit", "-q", "-m", "seed")
    head = _git(tmp_path, "rev-parse", "HEAD")
    planning = tmp_path / "_bmad-output" / "projects" / "acme" / "planning-artifacts"
    (planning / "prd.md").write_text("# regenerated prd\n", encoding="utf-8")

    code, _payload = _run_json(capsys, _args(tmp_path))
    assert code == EXIT_OK
    assert _git(tmp_path, "diff", "--cached", "--name-only") == ""  # no --stage: nothing indexed

    code, _payload = _run_json(capsys, _args(tmp_path, "--stage"))

    assert code == EXIT_OK
    staged = _git(tmp_path, "diff", "--cached", "--name-only").splitlines()
    assert staged == ["_bmad-output/projects/acme/planning-artifacts/prd.md"]  # the journal is never staged
    assert _git(tmp_path, "rev-parse", "HEAD") == head  # staged, never committed


# ---------------------------------------------------------------------------
# A dead stdout is not a policy failure
# ---------------------------------------------------------------------------


class _DeadStdout:
    """A stdout whose pipe closed: every write raises ``BrokenPipeError`` (an ``OSError``)."""

    def write(self, _text: str) -> int:
        raise BrokenPipeError("downstream closed")

    def flush(self) -> None:
        raise BrokenPipeError("downstream closed")


@pytest.mark.parametrize("fmt", ["json", "text"])
def test_closed_stdout_keeps_the_verdict_exit_code_and_suppresses_the_pipe_close(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, fmt: str
):
    seed_project(tmp_path, "acme")
    suppressed: list[bool] = []
    monkeypatch.setattr(planning_cli, "_suppress_downstream_pipe_close", lambda: suppressed.append(True))
    monkeypatch.setattr(sys, "stdout", _DeadStdout())
    args = _args(tmp_path, fmt=fmt)

    code = args.handler(args)

    assert code == EXIT_OK
    assert suppressed == [True]
