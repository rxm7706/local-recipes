"""Story 241.2: the Detectors job runs prove-rows, and the full preflight keeps the lane."""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

pytestmark = pytest.mark.live_tree

REPO_ROOT = Path(__file__).resolve().parents[6]


def _detectors_steps() -> list[dict]:
    workflow = yaml.safe_load((REPO_ROOT / ".github" / "workflows" / "detectors.yml").read_text(encoding="utf-8"))
    steps = workflow["jobs"]["detectors"]["steps"]
    assert isinstance(steps, list) and steps, "the detectors job has no steps"
    return steps


def test_detectors_job_runs_prove_rows_on_a_pull_request() -> None:
    steps = _detectors_steps()
    matches = [
        step
        for step in steps
        if "prove-rows" in str(step.get("run", "")) or "prove_rows_gate" in str(step.get("run", ""))
    ]
    assert matches, "the Detectors job has no prove-rows step"
    step = matches[0]
    assert "continue-on-error" not in step, step
    assert "|| true" not in str(step.get("run", "")), step
    condition = str(step.get("if", "github.event_name == 'pull_request'"))
    assert "pull_request" in condition


def test_full_preflight_keeps_the_prove_rows_lane() -> None:
    pixi = (REPO_ROOT / "pixi.toml").read_text(encoding="utf-8")
    assert "[feature.guild-tasks.tasks.preflight-prove-rows]" in pixi
    assert "preflight-prove-rows" in pixi
    lanes = pixi.split("[feature.guild-tasks.tasks.pr-preflight-lanes]", 1)[1]
    assert "preflight-prove-rows" in lanes.split("[feature.", 1)[0]
    task = pixi.split("[feature.guild-tasks.tasks.preflight-prove-rows]", 1)[1].split("[feature.", 1)[0]
    assert "--per-hunk" not in task
