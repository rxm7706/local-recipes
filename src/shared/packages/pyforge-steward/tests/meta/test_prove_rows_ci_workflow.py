"""Story 241.2 (STEWRD-CAP-218): the Detectors job runs prove-rows, and the full preflight keeps the lane."""

from __future__ import annotations

import os
import stat
import subprocess
from pathlib import Path

import pytest
import yaml

pytestmark = pytest.mark.live_tree

REPO_ROOT = Path(__file__).resolve().parents[6]

_PIXI_STUB = """#!/usr/bin/env bash
set -euo pipefail
printf '%s\\n' "$*" >> "${PIXIE_STUB_LOG:?}"
if [[ "${1:-}" == "install" ]]; then
  exit 0
fi
if [[ "$*" == *"branch_environments"* ]]; then
  if [[ -n "${PIXIE_STUB_ENVS:-}" ]]; then
    printf '%s\\n' "${PIXIE_STUB_ENVS}"
  else
    printf '\\n'
  fi
  exit 0
fi
if [[ "$*" == *"prove_rows_gate"* ]]; then
  : > "${PIXIE_STUB_GATE:?}"
  exit 0
fi
echo "unexpected pixi invocation: $*" >&2
exit 2
"""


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


def _prove_rows_step_script() -> str:
    steps = _detectors_steps()
    matches = [
        step
        for step in steps
        if "prove-rows" in str(step.get("run", "")) or "prove_rows_gate" in str(step.get("run", ""))
    ]
    assert matches, "the Detectors job has no prove-rows step"
    script = str(matches[0].get("run", ""))
    assert script.strip(), "the prove-rows step has an empty run script"
    return script


def _run_prove_rows_step(tmp_path: Path, *, environments: str) -> subprocess.CompletedProcess[str]:
    stub_dir = tmp_path / "bin"
    stub_dir.mkdir()
    stub = stub_dir / "pixi"
    stub.write_text(_PIXI_STUB, encoding="utf-8")
    stub.chmod(stub.stat().st_mode | stat.S_IXUSR)
    log = tmp_path / "pixi.log"
    gate = tmp_path / "prove_rows_gate.ran"
    env = os.environ.copy()
    env["PATH"] = f"{stub_dir}{os.pathsep}{env.get('PATH', '')}"
    env["PIXIE_STUB_LOG"] = str(log)
    env["PIXIE_STUB_GATE"] = str(gate)
    env["PIXIE_STUB_ENVS"] = environments
    # GitHub Actions runs the step as bash -e; the script itself sets pipefail.
    return subprocess.run(
        ["bash", "-e", "-c", _prove_rows_step_script()],
        cwd=tmp_path,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )


def test_prove_rows_step_runs_the_gate_when_the_branch_names_no_environment(tmp_path: Path) -> None:
    done = _run_prove_rows_step(tmp_path, environments="")
    gate = tmp_path / "prove_rows_gate.ran"
    log = (tmp_path / "pixi.log").read_text(encoding="utf-8") if (tmp_path / "pixi.log").is_file() else ""

    assert done.returncode == 0, done.stderr or done.stdout
    assert gate.is_file(), f"prove_rows_gate never ran; pixi log:\\n{log}\\nstderr:\\n{done.stderr}"
    assert "prove_rows_gate" in log


def test_prove_rows_step_installs_each_named_environment_then_runs_the_gate(tmp_path: Path) -> None:
    done = _run_prove_rows_step(tmp_path, environments="pyforge-steward")
    gate = tmp_path / "prove_rows_gate.ran"
    log = (tmp_path / "pixi.log").read_text(encoding="utf-8") if (tmp_path / "pixi.log").is_file() else ""

    assert done.returncode == 0, done.stderr or done.stdout
    assert "install --frozen -e pyforge-steward" in log
    assert gate.is_file(), f"prove_rows_gate never ran; pixi log:\\n{log}\\nstderr:\\n{done.stderr}"
