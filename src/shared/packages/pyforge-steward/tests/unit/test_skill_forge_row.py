"""Steward Story 173.1 (STEWRD-REQ-83, STEWRD-REQ-66): Skill Forge is a row of the BMAD module set.

The operator ruled on 2026-12-24, 'Module-set row at v14 (Recommended)', which overturns ruling 2026-12-07 (y),
'Outside, from conda package': from version 13 on, Skill Forge's conda package holds its command line and no skill.
These tests read this repository's module set, its skills lock, its list of the estate's own skills and the folders
under ``.agents/skills/``. They read no conda package, so no test here depends on one being installed.
"""

from __future__ import annotations

import importlib.util
import json
import re
import sys
import tomllib
from pathlib import Path
from types import ModuleType

import pytest

from pyforge.steward import upgrade

pytestmark = pytest.mark.live_tree

# tests/unit -> tests -> pyforge-steward -> packages -> shared -> src -> repo root
REPO_ROOT = Path(__file__).resolve().parents[6]
CANONICAL = REPO_ROOT / ".agents" / "skills"
SKILL_FORGE_REPO = "armelhbobdad/bmad-module-skill-forge"
RECORD = "bmod-skf"


def _toml(rel: str) -> dict:
    return tomllib.loads((REPO_ROOT / rel).read_text(encoding="utf-8"))


def _row() -> dict:
    rows = [row for row in _toml("docs/governance/bmad-module-set.toml")["source"] if row["repo"] == SKILL_FORGE_REPO]
    assert len(rows) == 1, f"the module set holds {len(rows)} rows of {SKILL_FORGE_REPO}, not one"
    return rows[0]


def _lock() -> dict[str, dict]:
    return json.loads((REPO_ROOT / "skills-lock.json").read_text(encoding="utf-8"))["skills"]


def _lock_check() -> ModuleType:
    """``scripts/skill_lock_check.py``, whose functions compute the lock's content hash and the row's digest."""
    spec = importlib.util.spec_from_file_location("_skill_lock_check", REPO_ROOT / "scripts" / "skill_lock_check.py")
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module  # its dataclasses resolve their module through sys.modules
    try:
        spec.loader.exec_module(module)
    finally:
        sys.modules.pop(spec.name, None)
    return module


def test_the_module_set_holds_skill_forge_at_a_v14_release_tag() -> None:
    row = _row()

    assert re.fullmatch(r"v14\.\d+\.\d+", row["ref"]), row["ref"]
    assert (row["name"], row["path"]) == ("skf", "skills")


def test_the_lock_holds_each_skill_of_the_row_at_the_rows_ref() -> None:
    row, lock = _row(), _lock()

    held = {name: (e["source"], e["ref"], e["commit"]) for name, e in lock.items() if name in row["skills"]}

    assert held == dict.fromkeys(row["skills"], (SKILL_FORGE_REPO, row["ref"], row["commit"]))
    assert sorted(name for name, e in lock.items() if e["source"] == SKILL_FORGE_REPO) == sorted(row["skills"])


def test_the_row_names_the_record_and_each_skill_the_record_lists() -> None:
    row = _row()
    record = tomllib.loads((CANONICAL / RECORD / "bmod.toml").read_text(encoding="utf-8"))["bmod"]

    assert sorted(row["skills"]) == sorted([RECORD, *record["skills"]])
    assert row["ref"] == f"v{record['version']}"


def test_each_skf_folder_is_a_locked_skill_and_equals_what_the_lock_pins() -> None:
    lock = _lock()
    folders = {path.name: path for path in CANONICAL.iterdir() if path.name.startswith("skf-") or path.name == RECORD}

    assert sorted(folders) == sorted(_row()["skills"])
    check = _lock_check()
    assert {name: check.skill_folder_hash(path) for name, path in folders.items()} == {
        name: lock[name]["computedHash"] for name in folders
    }


def test_the_scripts_setup_laid_are_the_records_and_the_row_holds_their_digest() -> None:
    """Agent sessions run ``_bmad/skf/scripts/``, which is setup's copy of the record's ``scripts/``: the lock check
    holds the record to the lock and the copy to the row's digest, which the upgrade duty writes."""
    laid = REPO_ROOT / "_bmad" / "skf" / "scripts"
    check = _lock_check()

    assert (
        _row().get("scripts_digest")
        == check.scripts_digest(laid)
        == check.scripts_digest(CANONICAL / RECORD / "scripts")
    )


def test_the_estates_own_list_names_no_skill_forge_folder() -> None:
    groups = _toml("docs/governance/estate-skills.toml")["groups"]
    listed = {name for group in groups.values() for name in group}

    assert sorted(name for name in listed if name.startswith("skf-") or name in (RECORD, "shared", "knowledge")) == []
    assert [name for name in ("shared", "knowledge") if (CANONICAL / name).exists()] == []


def test_the_upgrade_dutys_spot_check_of_skill_forge_runs_the_laid_preflight() -> None:
    """The conda package's command is in no environment, so ``prove-landed`` checks Skill Forge from the tree: its own
    preflight resolves ``[modules.skf]`` through v7's resolver."""
    (entry,) = [item for item in upgrade.NATIVE_PATH_SPOT_CHECK_CATALOG if item.class_id == "own-npx"]
    assert entry.argv is not None
    assert (REPO_ROOT / entry.argv[1]).is_file(), entry.argv

    (result,) = upgrade.run_native_path_spot_checks(REPO_ROOT, catalog=[entry])

    assert (result.status, result.exit_code) == ("ok", 0), result.detail


def test_no_environment_carries_skill_forges_conda_package() -> None:
    """The row supplies the skills, so neither the manifest, the lock nor the pin policy names the package."""
    named = [
        f"{rel}:{number}"
        for rel in ("pixi.toml", "pixi.lock", "docs/governance/pin-policy.yaml")
        for number, line in enumerate((REPO_ROOT / rel).read_text(encoding="utf-8").splitlines(), 1)
        if "bmad-module-skill-forge" in line and not line.lstrip().startswith("#")
    ]

    assert named == []
