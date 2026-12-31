"""Story 241.3 (STEWRD-CAP-218): a detector whose switch is off is listed as skipped."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "scripts" / "detectors.py"


def _load():
    spec = importlib.util.spec_from_file_location("detectors_under_test", SCRIPT)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_a_detector_whose_switch_is_off_is_listed_as_skipped(
    monkeypatch, capsys
) -> None:
    detectors = _load()
    target = "flag_gate_check"
    monkeypatch.setattr(detectors, "_detector_enabled", lambda name: name != target)
    monkeypatch.setattr(
        detectors,
        "_run_detectors_and_sources",
        lambda selected, timeout, jobs, scope: [
            {
                "name": item["name"],
                "path": item["path"],
                "status": "pass",
                "rc": 0,
                "secs": 0.0,
                "summary": "ok",
                "output": "",
            }
            for item in selected
        ],
    )
    monkeypatch.setattr("sys.argv", ["detectors.py", "--scope", "repo", "--json"])
    code = detectors.main()
    payload = json.loads(capsys.readouterr().out)
    skipped = [row for row in payload["results"] if row["name"] == target]
    assert skipped, payload["results"]
    assert skipped[0]["status"] == "skipped"
    ran = [row["name"] for row in payload["results"] if row["status"] != "skipped"]
    assert target not in ran
    assert code == 0
