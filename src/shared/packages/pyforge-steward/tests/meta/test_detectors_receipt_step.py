"""steward Story 156.2 (spec-pyforge-steward CAP-159, amended 2026-11-29; operator ruling D3): the Detectors job's last
step waits for the full preflight's receipt on the pull request's head.

``.github/workflows/detectors.yml`` pins the step's shape: it is the ``detectors`` job's last step, runs only on a pull
request, runs ``scripts/preflight_receipt_check.py`` with the workflow's token and a bounded wait, and nothing lets its
exit code pass (``continue-on-error``, ``|| true``). The job may read commit statuses, and its timeout leaves room for
the wait. The script's own behaviour is ``tests/scripts/test_preflight_receipt_check.py``.
"""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

# This module reads the live tree outside its package, so it runs in the station's live-tree half.
pytestmark = pytest.mark.live_tree

_COMMAND = "python3 scripts/preflight_receipt_check.py"


def _job() -> dict:
    root = Path(__file__).resolve().parents[6]
    workflow = yaml.safe_load((root / ".github" / "workflows" / "detectors.yml").read_text(encoding="utf-8"))
    return workflow["jobs"]["detectors"]


def test_detectors_receipt_step_is_the_last_step_and_its_exit_code_stands() -> None:
    step = _job()["steps"][-1]

    assert str(step.get("run", "")).strip() == _COMMAND, step
    assert "ruling D3" in step.get("name", ""), step.get("name")
    assert step.get("if") == "github.event_name == 'pull_request'", step
    assert "continue-on-error" not in step and "|| true" not in str(step["run"]), step


def test_detectors_receipt_step_has_a_token_and_a_bounded_wait_the_job_timeout_covers() -> None:
    job = _job()
    env = job["steps"][-1].get("env") or {}

    assert env.get("GH_TOKEN") == "${{ github.token }}", env
    wait_s = int(env["PREFLIGHT_RECEIPT_WAIT"])
    assert 0 < wait_s <= 900, wait_s
    assert int(job["timeout-minutes"]) * 60 >= 12 * 60 + wait_s, job["timeout-minutes"]
    assert (job.get("permissions") or {}).get("statuses") == "read", job.get("permissions")
