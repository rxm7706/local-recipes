"""Story 241.3 (STEWRD-CAP-218): the detectors-sweep gate fails a red sweep and skips when off."""

from __future__ import annotations

from pathlib import Path

from pyforge.steward.detectors_sweep_gate import run_ci_step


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
