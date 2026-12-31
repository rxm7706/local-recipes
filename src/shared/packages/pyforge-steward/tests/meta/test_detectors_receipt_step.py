"""steward Story 241.3 (STEWRD-CAP-218): the Detectors job no longer waits for a preflight receipt.

The receipt stays optional evidence: a green full ``pr-preflight`` still posts
``pyforge/preflight-full``. The script's own behaviour remains
``tests/scripts/test_preflight_receipt_check.py``.
"""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

pytestmark = pytest.mark.live_tree

_COMMAND = "python3 scripts/preflight_receipt_check.py"


def _job() -> dict:
    root = Path(__file__).resolve().parents[6]
    workflow = yaml.safe_load((root / ".github" / "workflows" / "detectors.yml").read_text(encoding="utf-8"))
    return workflow["jobs"]["detectors"]


def test_detectors_receipt_step_is_gone() -> None:
    runs = [str(step.get("run", "")).strip() for step in _job()["steps"]]
    assert _COMMAND not in runs
