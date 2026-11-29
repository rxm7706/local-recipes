"""Meta-test: Story 28.19 missing-spec escalation naming in fleet_picture.py.

``MRS-DISP-005`` refuse with remaining backlog must surface the expected
tracked spec glob in the state column (and not the generic bmad-loop confirm
remedy). Same importlib harness as conda-forge-expert's
``test_fleet_picture_awaiting_operator.py`` — lives here so marshal changes
do not touch ``conda-forge-expert`` (``test_skf_domain_skill`` guard).
"""

from __future__ import annotations

import importlib.util
import subprocess
import sys
from pathlib import Path

import pytest

# Story 116.2 (spec-pyforge-marshal:CAP-305): this module reads the repository outside this package, so it runs in
# the live-tree half; it finds the repository root when a test runs, never at import, so the module imports off
# the tree (the package half collects it before the marker deselects it).
pytestmark = pytest.mark.live_tree


def _fleet_picture_path() -> Path:
    # tests/meta -> tests -> pyforge-marshal -> packages -> shared -> src -> repo root
    return Path(__file__).resolve().parents[6] / "scripts" / "fleet_picture.py"


AWAITING_LABEL = "awaiting-operator (run bmad-loop confirm)"


def _load_fleet_picture():
    spec = importlib.util.spec_from_file_location("fleet_picture_missing_spec_test", _fleet_picture_path())
    mod = importlib.util.module_from_spec(spec)
    sys.modules["fleet_picture_missing_spec_test"] = mod
    spec.loader.exec_module(mod)
    return mod


def test_missing_spec_awaiting_operator_uses_the_spec_path_remedy():
    """Story 28.19: MRS-DISP-005 refuse names the expected spec glob."""
    mod = _load_fleet_picture()
    remedy = (
        "missing tracked spec: author _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-39-4-*.md"
    )
    cell = mod.station_state(
        running=False,
        story="39.4",
        hstate="awaiting-operator",
        done=10,
        total=11,
        backlog=1,
        awaiting_operator_remedy=remedy,
    )
    assert cell == f"awaiting-operator ({remedy})"
    assert "spec-39-4-*.md" in cell
    assert AWAITING_LABEL not in cell


def test_main_attention_names_a_missing_tracked_spec(monkeypatch, capsys, tmp_path: Path) -> None:
    """DW-FU-28-19: main()'s ATTENTION line names the glob on a live awaiting-operator row."""
    fleet = _load_fleet_picture()
    story = "28-19-missing-tracked-spec"
    spec_glob = "planning-artifacts/specs/spec-28-19-*.md"
    repo = tmp_path / "repo"
    ledger = repo / "_bmad-output" / "projects" / "pyforge-marshal" / "planning-artifacts"
    ledger.mkdir(parents=True)
    (ledger / "sprint-status-ledger.yaml").write_text(
        "development_status:\n  epic-28: backlog\n  28-19-x: backlog\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(fleet, "REPO", repo)
    for name in (
        "loop_home_staleness",
        "bmad_core_drift_findings",
        "verification_staleness_findings",
        "dream_chain_gap_findings",
        "sibling_dreams_drift_findings",
        "capability_effect_findings",
        "baseline_drift_findings",
    ):
        monkeypatch.setattr(fleet, name, lambda: [])
    monkeypatch.setattr(fleet, "_open_prs_by_head_ref", lambda: {})
    monkeypatch.setattr(
        fleet.subprocess, "run", lambda cmd, **kwargs: subprocess.CompletedProcess(cmd, 0, stdout="", stderr="")
    )
    monkeypatch.setattr(
        fleet,
        "running_stations",
        lambda: (
            set(),
            {
                "marshal": {
                    "state": "awaiting-operator",
                    "story": story,
                    "dispatch_phase": None,
                    "dispatch_verification_verdict": None,
                    "missing_spec_escalation_glob": spec_glob,
                }
            },
        ),
    )

    assert fleet.main() == 0
    out = capsys.readouterr().out
    assert f"marshal: missing tracked spec for {story} — author {spec_glob} (MRS-DISP-005 refuse, not idle)" in out
