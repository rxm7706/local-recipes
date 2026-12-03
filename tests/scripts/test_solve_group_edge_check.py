"""steward Story 159.5 (spec-pyforge-steward CAP-189): `scripts/solve_group_edge_check.py` holds
`docs/foundry/solve-group-edge.yaml` to the set of environments outside `estate` that pixi.toml derives."""

from __future__ import annotations

import importlib.util
import sys
import tomllib
from pathlib import Path

import pytest

pytest.importorskip("yaml")

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "scripts" / "solve_group_edge_check.py"


def _load():
    spec = importlib.util.spec_from_file_location("solve_group_edge_check", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    sys.modules["solve_group_edge_check"] = module
    spec.loader.exec_module(module)
    return module


MANIFEST = tomllib.loads(
    """
[environments]
inside = { features = ["x"], solve-group = "estate" }
lab = ["y"]
pair = { features = ["z"], solve-group = "platform" }
"""
)


def _row(env: str, **fields: object) -> dict:
    return {"env": env, "group": None, "reason": "a reason", "owner": "steward", "upstream": None, **fields}


def _edge(*rows: dict) -> dict:
    return {"group": "estate", "outside": list(rows)}


def test_the_live_edge_list_matches_pixi_toml() -> None:
    assert _load().main([]) == 0


def test_a_complete_edge_list_passes() -> None:
    findings = _load().edge_findings(MANIFEST, _edge(_row("lab"), _row("pair", group="platform")), set())
    assert findings == []


def test_an_environment_outside_with_no_row_fails() -> None:
    findings = _load().edge_findings(MANIFEST, _edge(_row("lab")), set())
    assert findings == [
        "pair: outside `estate` with no row (give its reason and owner, or put it in the group)"
    ]


def test_a_row_naming_an_environment_inside_fails() -> None:
    findings = _load().edge_findings(
        MANIFEST, _edge(_row("lab"), _row("pair", group="platform"), _row("inside", group="estate")), set()
    )
    assert "inside: a row for an environment inside `estate`" in findings


def test_a_row_without_a_reason_or_an_owner_fails() -> None:
    findings = _load().edge_findings(
        MANIFEST, _edge(_row("lab", reason=""), _row("pair", group="platform", owner=None)), set()
    )
    assert "lab: the row has no reason" in findings
    assert "pair: the row has no owner" in findings


def test_a_wrong_group_and_an_unknown_upstream_row_fail() -> None:
    findings = _load().edge_findings(
        MANIFEST, _edge(_row("lab", upstream="no-such-row"), _row("pair")), {"some-row"}
    )
    assert "pair: the row says group None, pixi.toml says 'platform'" in findings
    assert "lab: upstream 'no-such-row' is not a row of docs/foundry/upstream-todos.yaml" in findings
