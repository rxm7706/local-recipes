"""Story 241.3 (STEWRD-CAP-218): the detectors-sweep gate fails a red sweep and skips when off."""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

import pytest
from pyforge.core.process import ProcessError

from pyforge.steward.detectors_sweep_gate import (
    FLAG_KEY,
    enabled,
    main,
    run_ci_step,
    skip_sweep,
    source_ref,
)

_FLAGS_REL = Path("src") / "platform" / "config" / "flags.json"
_OVERLAYS_REL = Path("src") / "platform" / "config" / "flag-overlays.json"


def _git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, check=True).stdout


def _flags_document(variant: object) -> str:
    return json.dumps(
        {
            "flags": {
                FLAG_KEY: {
                    "state": "ENABLED",
                    "variants": {"on": True, "off": False},
                    "defaultVariant": variant,
                }
            }
        }
    )


def _init_repo(path: Path) -> None:
    path.mkdir()
    _git(path, "init", "-q", "--initial-branch=main")
    for key, value in (("user.email", "t@example.com"), ("user.name", "T"), ("commit.gpgsign", "false")):
        _git(path, "config", key, value)
    _git(path, "config", "core.hooksPath", "/dev/null")


def _write(repo: Path, rel: Path | str, text: str) -> None:
    path = repo.joinpath(*Path(rel).parts)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _commit_origin_main(repo: Path, message: str = "seed") -> None:
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", message)
    _git(repo, "update-ref", "refs/remotes/origin/main", _git(repo, "rev-parse", "HEAD").strip())
    _git(repo, "checkout", "-q", "-b", "work")


def _switch_repo(
    tmp_path: Path,
    *,
    variant: object = "on",
    flags_text: str | None = None,
    overlays: object | None = None,
    overlays_text: str | None = None,
    omit_flags: bool = False,
) -> Path:
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write(repo, "README", "seed\n")
    if not omit_flags:
        _write(repo, _FLAGS_REL, flags_text if flags_text is not None else _flags_document(variant))
    if overlays_text is not None:
        _write(repo, _OVERLAYS_REL, overlays_text)
    elif overlays is not None:
        _write(repo, _OVERLAYS_REL, json.dumps(overlays))
    _commit_origin_main(repo)
    return repo


def _stub_sweep(repo: Path, exit_code: int) -> None:
    script = repo / "scripts" / "detectors.py"
    script.parent.mkdir(parents=True, exist_ok=True)
    script.write_text(f"import sys\nsys.exit({exit_code})\n", encoding="utf-8")


def test_a_planted_detector_failure_fails_the_sweep_step(tmp_path: Path) -> None:
    verdict = run_ci_step(sweep=lambda: 1, repo=tmp_path, force_on=True)
    assert verdict.ok is False
    assert verdict.exit_code == 1
    assert verdict.skipped is False


def test_a_green_sweep_passes_the_sweep_step(tmp_path: Path) -> None:
    verdict = run_ci_step(sweep=lambda: 0, repo=tmp_path, force_on=True)
    assert verdict.ok is True
    assert verdict.exit_code == 0
    assert verdict.skipped is False


def test_the_sweep_switch_off_records_the_skip_and_passes(tmp_path: Path) -> None:
    verdict = run_ci_step(sweep=lambda: 1, repo=tmp_path, force_on=False)
    assert verdict.ok is True
    assert verdict.exit_code == 0
    assert verdict.skipped is True
    assert "skip" in verdict.record.lower()


def test_the_origin_main_switch_on_reads_enabled(tmp_path: Path) -> None:
    repo = _switch_repo(tmp_path, variant="on")
    assert enabled(repo=repo) is True
    assert skip_sweep(repo=repo).skipped is False


def test_the_origin_main_switch_off_reads_disabled(tmp_path: Path) -> None:
    repo = _switch_repo(tmp_path, variant="off")
    assert enabled(repo=repo) is False
    skipped = skip_sweep(repo=repo)
    assert skipped.skipped is True
    assert skipped.exit_code == 0


def test_a_working_tree_switch_does_not_override_origin_main(tmp_path: Path) -> None:
    repo = _switch_repo(tmp_path, variant="on")
    _write(repo, _FLAGS_REL, _flags_document("off"))
    assert enabled(repo=repo) is True


def test_a_missing_switch_reads_on(tmp_path: Path) -> None:
    repo = _switch_repo(tmp_path, omit_flags=True)
    assert enabled(repo=repo) is True


def test_a_flags_document_without_the_switch_reads_on(tmp_path: Path) -> None:
    repo = _switch_repo(tmp_path, flags_text=json.dumps({"flags": {}}))
    assert enabled(repo=repo) is True


def test_an_unreadable_switch_reads_on(tmp_path: Path) -> None:
    repo = _switch_repo(tmp_path, flags_text="{not json")
    assert enabled(repo=repo) is True


def test_a_flags_document_that_is_not_an_object_reads_on(tmp_path: Path) -> None:
    repo = _switch_repo(tmp_path, flags_text="[]")
    assert enabled(repo=repo) is True


def test_a_switch_entry_that_is_not_a_mapping_reads_on(tmp_path: Path) -> None:
    repo = _switch_repo(tmp_path, flags_text=json.dumps({"flags": {FLAG_KEY: "off"}}))
    assert enabled(repo=repo) is True


def test_an_overlay_can_turn_the_origin_main_switch_off(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("PYFORGE_ENVIRONMENT", "dev")
    repo = _switch_repo(tmp_path, variant="on", overlays={"dev": {FLAG_KEY: "off"}})
    assert enabled(repo=repo) is False


def test_unreadable_overlays_leave_the_flags_document_in_force(tmp_path: Path) -> None:
    repo = _switch_repo(tmp_path, variant="off", overlays_text="{not json")
    assert enabled(repo=repo) is False


def test_overlays_that_are_not_an_object_leave_the_flags_document_in_force(tmp_path: Path) -> None:
    repo = _switch_repo(tmp_path, variant="on", overlays_text="[]")
    assert enabled(repo=repo) is True


def test_an_overlay_for_another_environment_leaves_the_switch_on(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("PYFORGE_ENVIRONMENT", "dev")
    repo = _switch_repo(tmp_path, variant="on", overlays={"production": {FLAG_KEY: "off"}})
    assert enabled(repo=repo) is True


def test_a_git_oserror_reads_the_switch_on(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    repo = _switch_repo(tmp_path, variant="off")

    def boom(*_a: object, **_k: object) -> None:
        raise ProcessError("git missing")

    monkeypatch.setattr("pyforge.steward.detectors_sweep_gate.PosixProcess.run", boom)
    assert enabled(repo=repo) is True


def test_enabled_finds_the_repository_from_the_working_directory(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    repo = _switch_repo(tmp_path, variant="off")
    monkeypatch.chdir(repo)
    assert enabled() is False


def test_enabled_without_a_git_checkout_reads_on(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    assert enabled() is True


def test_source_ref_uses_the_pull_request_base_sha(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    repo = _switch_repo(tmp_path, variant="on")
    sha = _git(repo, "rev-parse", "origin/main").strip()
    monkeypatch.setenv("GITHUB_EVENT_NAME", "pull_request")
    monkeypatch.setenv("GITHUB_BASE_SHA", sha)
    assert source_ref(repo) == sha
    assert enabled(repo=repo) is True


def test_source_ref_falls_back_to_the_pull_request_base_ref(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    repo = _switch_repo(tmp_path, variant="off")
    monkeypatch.setenv("GITHUB_EVENT_NAME", "pull_request")
    monkeypatch.setenv("GITHUB_BASE_SHA", "0" * 40)
    monkeypatch.setenv("GITHUB_BASE_REF", "main")
    assert source_ref(repo) == "refs/remotes/origin/main"
    assert enabled(repo=repo) is False


def test_run_ci_step_without_sweep_runs_the_repo_scope_script(tmp_path: Path) -> None:
    repo = _switch_repo(tmp_path, variant="on")
    _stub_sweep(repo, 0)
    verdict = run_ci_step(repo=repo)
    assert verdict.ok is True
    assert verdict.exit_code == 0
    assert verdict.skipped is False
    assert "passed" in verdict.record


def test_run_ci_step_reports_a_failed_sweep_script(tmp_path: Path) -> None:
    repo = _switch_repo(tmp_path, variant="on")
    _stub_sweep(repo, 1)
    verdict = run_ci_step(repo=repo)
    assert verdict.ok is False
    assert verdict.exit_code == 1
    assert "failed" in verdict.record


def test_run_sweep_process_error_reads_could_not_run(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    repo = _switch_repo(tmp_path, variant="on")

    def boom(*_a: object, **_k: object) -> None:
        raise ProcessError("python missing")

    monkeypatch.setattr("pyforge.steward.detectors_sweep_gate.PosixProcess.run", boom)
    verdict = run_ci_step(repo=repo)
    assert verdict.ok is False
    assert verdict.exit_code == 2


def test_main_prints_the_skip_and_exits_0(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    repo = _switch_repo(tmp_path, variant="off")
    monkeypatch.chdir(repo)
    code = main([])
    captured = capsys.readouterr()
    assert code == 0
    assert "skip" in captured.out.lower()


def test_main_prints_a_failed_sweep_on_stderr(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    repo = _switch_repo(tmp_path, variant="on")
    monkeypatch.chdir(repo)
    monkeypatch.setattr(
        "pyforge.steward.detectors_sweep_gate.run_ci_step",
        lambda: type("V", (), {"ok": False, "exit_code": 1, "record": "detectors sweep failed (exit 1)"})(),
    )
    code = main([])
    captured = capsys.readouterr()
    assert code == 1
    assert "failed" in captured.err


def test_main_prints_a_passed_sweep_on_stdout(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    repo = _switch_repo(tmp_path, variant="on")
    _stub_sweep(repo, 0)
    monkeypatch.chdir(repo)
    code = main([])
    captured = capsys.readouterr()
    assert code == 0
    assert "passed" in captured.out
