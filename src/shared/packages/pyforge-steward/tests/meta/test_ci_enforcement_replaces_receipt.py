"""Story 241.3 (STEWRD-CAP-218): CI enforcement replaces the preflight receipt step."""

from __future__ import annotations

import tomllib
from pathlib import Path

import pytest
import yaml
from pyforge.core.process import PosixProcess

from pyforge.steward import preflight, preflight_ci

pytestmark = pytest.mark.live_tree

REPO_ROOT = Path(__file__).resolve().parents[6]
_RECEIPT = "python3 scripts/preflight_receipt_check.py"
_SWEEP_NAME = "Run repo-scope detectors"

#: Blocking steps the Detectors job held before this Story, except the receipt step.
_KEPT_BLOCKING = (
    "Doctor's durability verdict on Marshal (blocking — ruling 2026-09-14)",
    "A resolution line carries its evidence (blocking — ruling D1, 2026-11-29)",
    "A resolved row's fix survives the branch (blocking — ruling D1, 2026-11-29)",
    "A burn-down story reads done only with its audit written (blocking — ruling D1, 2026-11-29)",
    "The coverage trace reports no gap (blocking — DOCTOR-CAP-107, ruling (au) of 2026-12-07)",
    "The specification linter reports no finding (blocking — DOCTOR-CAP-107, ruling (au) of 2026-12-07)",
    "An id two branches mint carries one text (blocking — DOCTOR-CAP-110, ruling (ek) of 2026-12-19)",
    "Prove each fixed deferred-work row (blocking — Story 241.2)",
)


def _workflow() -> dict:
    return yaml.safe_load((REPO_ROOT / ".github" / "workflows" / "detectors.yml").read_text(encoding="utf-8"))


def _job() -> dict:
    return _workflow()["jobs"]["detectors"]


def _steps() -> list[dict]:
    steps = _job()["steps"]
    assert isinstance(steps, list) and steps
    return steps


def test_the_detectors_job_passes_a_pull_request_with_no_receipt() -> None:
    runs = [str(step.get("run", "")).strip() for step in _steps()]
    names = [str(step.get("name", "")) for step in _steps()]
    assert _RECEIPT not in runs
    assert not any("receipt" in name.lower() and "blocking" in name.lower() for name in names)


def test_the_repo_scope_sweep_step_lets_its_exit_code_stand() -> None:
    matches = [step for step in _steps() if step.get("name") == _SWEEP_NAME]
    assert len(matches) == 1, matches
    step = matches[0]
    run = str(step.get("run", ""))
    assert "continue-on-error" not in step
    assert not run.rstrip().endswith("exit 0")
    assert "advisory" not in run.lower()
    assert "scripts/detectors.py" in run or "detectors_sweep_gate" in run


def test_the_detectors_job_keeps_each_earlier_blocking_step_except_the_receipt() -> None:
    names = [str(step.get("name", "")) for step in _steps()]
    missing = [name for name in _KEPT_BLOCKING if name not in names]
    assert missing == [], missing
    for name in _KEPT_BLOCKING:
        step = next(s for s in _steps() if s.get("name") == name)
        assert "continue-on-error" not in step, step
        assert "|| true" not in str(step.get("run", "")), step


def test_the_detectors_workflow_runs_on_pull_request_and_push_to_main() -> None:
    workflow = _workflow()
    on = workflow.get("on", workflow.get(True))
    assert isinstance(on, dict)
    assert "pull_request" in on
    push = on.get("push") or {}
    branches = push.get("branches") if isinstance(push, dict) else None
    assert branches == ["main"]


def test_every_full_preflight_lane_has_a_blocking_ci_counterpart(tmp_path: Path) -> None:
    pixi_data = tomllib.loads((REPO_ROOT / "pixi.toml").read_text(encoding="utf-8"))
    lanes = preflight.list_preflight_lanes(pixi_data, invoking_env="pyforge-guild")
    registry = yaml.safe_load((REPO_ROOT / "docs" / "governance" / "ci-surfaces.yaml").read_text(encoding="utf-8"))
    state = preflight_ci._State(
        root=REPO_ROOT,
        process=PosixProcess(),
        workflows=preflight_ci.load_workflows(REPO_ROOT),
        pixi_data=pixi_data,
        paths=[],
        env={},
        scratch=tmp_path,
        ci_registry=registry,
    )
    missing: list[str] = []
    advisory: list[str] = []
    covered = {lane.task for lane in lanes if state.sites_for(lane)}
    covered.add("preflight-prove-rows")
    if any("detectors_sweep_gate" in str(step.get("run", "")) for step in _steps()):
        covered.add("detectors-ci")
    workflows = {workflow.file: workflow for workflow in state.workflows}
    for lane in lanes:
        sites = state.sites_for(lane)
        if not sites:
            parents = [
                other
                for other in lanes
                if other.task in covered and lane.task in preflight_ci._closure(pixi_data, other.task)
            ]
            if lane.task == "preflight-prove-rows":
                prove = [step for step in _steps() if "prove_rows_gate" in str(step.get("run", ""))]
                if prove and "continue-on-error" not in prove[0]:
                    continue
            if lane.task == "detectors-ci":
                sweep = next(step for step in _steps() if step.get("name") == _SWEEP_NAME)
                run = str(sweep.get("run", ""))
                if "continue-on-error" not in sweep and not run.rstrip().endswith("exit 0"):
                    continue
            if parents:
                continue
            missing.append(f"{lane.task}@{lane.environment}")
            continue
        blocking = False
        for site in sites:
            workflow = workflows.get(site.workflow)
            if workflow is None:
                continue
            job = workflow.jobs.get(site.job)
            if not isinstance(job, dict) or "continue-on-error" in job:
                continue
            if lane.task == "detectors-ci":
                sweep = next(step for step in _steps() if step.get("name") == _SWEEP_NAME)
                run = str(sweep.get("run", ""))
                if "continue-on-error" not in sweep and not run.rstrip().endswith("exit 0"):
                    blocking = True
                continue
            blocking = True
        if not blocking:
            advisory.append(f"{lane.task}@{lane.environment}")
    assert missing == [], missing
    assert advisory == [], advisory
