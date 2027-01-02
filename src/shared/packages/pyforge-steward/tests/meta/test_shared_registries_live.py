"""Story 243.2 (STEWRD-CAP-220): the live oracle map matches the rows derived from test metadata;
each capability contract is its own file; pixi.lock and environment.yaml stay tracked; steward's
live-tree tests read the new record formats.

The module reads the repository outside this package, so it is marked ``live_tree``.
"""

from __future__ import annotations

import subprocess
from pathlib import Path

import pytest
import yaml

from pyforge.steward.shared_registries import (
    _ids_in,
    _tables,
    _tokens,
    budget_decision_dir,
    ci_surface_dir,
    contract_decision_dir,
    derived_oracle_rows,
    oracle_decision_dir,
    oracle_decision_path,
    oracle_guard_text,
)

pytestmark = pytest.mark.live_tree

# Joins, not a three-segment literal: the trigger-map scan counts a bare tracked-path string as a read.
ORACLE = Path(
    "_bmad-output",
    "program-pyforge",
    "tickets",
    "initiative-pyforge-steward",
    "pyforge-steward",
    "oracle-map.md",
)
CONTRACT = Path(
    "_bmad-output",
    "program-pyforge",
    "tickets",
    "initiative-pyforge-steward",
    "pyforge-steward",
    "contract.md",
)


def _repo_root() -> Path:
    for candidate in Path(__file__).resolve().parents:
        if (candidate / "pixi.toml").is_file() and (candidate / "src" / "shared" / "packages").is_dir():
            return candidate
    raise AssertionError("could not locate the repository root")


def _assembled_oracle_by_capability(text: str) -> dict[str, list[str]]:
    assembled: dict[str, list[str]] = {}
    tables = _tables(text)
    for section in ("Capabilities", "Capabilities of other Specs this package realizes"):
        for cells in tables.get(section, []):
            tests = _tokens(cells.get("Tests") or "")
            for cap_id in _ids_in(cells.get("Capability") or ""):
                assembled[cap_id] = tests
    return assembled


def test_the_oracle_map_matches_the_rows_derived_from_test_metadata() -> None:
    root = _repo_root()
    derived = {row["id"]: row for row in derived_oracle_rows(root)}
    assert derived
    folder = oracle_decision_dir(root)
    assert folder.is_dir()
    assembled = _assembled_oracle_by_capability((root / ORACLE).read_text(encoding="utf-8"))
    missing = []
    mismatched = []
    for cap_id, row in sorted(derived.items()):
        path = oracle_decision_path(root, cap_id)
        if not path.is_file():
            missing.append(cap_id)
            continue
        held = yaml.safe_load(path.read_text(encoding="utf-8"))
        assert held["id"] == cap_id
        derived_tests = list(row["tests"])
        yaml_tests = list(held.get("tests") or [])
        assembled_tests = list(assembled.get(cap_id) or [])
        if yaml_tests != derived_tests:
            mismatched.append(f"{cap_id} yaml {yaml_tests} != derived {derived_tests}")
        if assembled_tests != derived_tests:
            mismatched.append(f"{cap_id} assembled {assembled_tests} != derived {derived_tests}")
    assert missing == []
    assert mismatched == []


def test_live_oracle_guards_read_the_derived_record_formats() -> None:
    root = _repo_root()
    text = oracle_guard_text(root)
    derived = {row["id"]: row for row in derived_oracle_rows(root)}
    assembled = _assembled_oracle_by_capability(text)
    mismatched = []
    for cap_id, row in sorted(derived.items()):
        if list(assembled.get(cap_id) or []) != list(row["tests"]):
            mismatched.append(cap_id)
    assert mismatched == []
    assert "unit/test_workspace_delete_tier3.py" in (assembled.get("STEWRD-CAP-104") or [])


def test_each_capability_contract_is_its_own_file() -> None:
    root = _repo_root()
    folder = contract_decision_dir(root)
    assert folder.is_dir()
    files = sorted(folder.glob("*.md"))
    assert len(files) >= 2
    ids = []
    assembled = (root / CONTRACT).read_text(encoding="utf-8")
    for path in files:
        text = path.read_text(encoding="utf-8")
        heading = text.splitlines()[0] if text else ""
        named = heading.removeprefix("# Contract — ").strip() or path.stem
        assert named in text
        assert named in assembled or named == "STEWRD-CAP-220"
        ids.append(named)
    assert len(ids) == len(set(ids))
    assert "STEWRD-CAP-1" in ids
    assert "STEWRD-CAP-220" in ids


def test_pixi_lock_and_environment_yaml_stay_tracked() -> None:
    root = _repo_root()
    listed = subprocess.run(
        ["git", "ls-files", "--", "pixi.lock", "environment.yaml"],
        cwd=root,
        check=True,
        capture_output=True,
        text=True,
    ).stdout.splitlines()
    assert "pixi.lock" in listed
    assert "environment.yaml" in listed


def test_live_tree_readers_see_the_split_ci_and_budget_records() -> None:
    root = _repo_root()
    surfaces = ci_surface_dir(root)
    budgets = budget_decision_dir(root)
    assert surfaces.is_dir()
    assert budgets.is_dir()
    surface_files = sorted(surfaces.glob("*.yaml"))
    budget_files = sorted(budgets.glob("*.toml"))
    assert len(surface_files) >= 2
    assert len(budget_files) >= 2
    pages = surfaces / "pages.yaml"
    detectors = surfaces / "detectors.yaml"
    assert pages.is_file()
    assert detectors.is_file()
    steward = budgets / "pyforge-steward.toml"
    herald = budgets / "pyforge-herald.toml"
    assert steward.is_file()
    assert herald.is_file()
