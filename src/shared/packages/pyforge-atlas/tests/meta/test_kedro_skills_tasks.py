"""Story 59.2 (ATLAS-REQ-61, ATLAS-CAP-70): the kedro-skills tasks name what the installed package ships.

``kedro-skills`` 0.3.0 renamed its skills (each id now starts ``kedro-``) and ships seven of them, where the task
``kedro-skills-install`` still passed ``catalog-config``, an id of version 0.1.1. This module holds:

* the id the install task passes is an id of the registry the environment's ``kedro-skills`` ships;
* the tracked copies of the catalog skill are still the audited text: one text in both folders, with its section of
  Atlas overrides, recorded in ``.installed.json`` under the id and the version that wrote it. No text of a later
  version lands in atlas's skill folders without an audit (ATLAS-CAP-70).

The module reads the repository root's ``pixi.toml``, so it is a live-tree test.
"""

from __future__ import annotations

import json
import shlex
import tomllib
from pathlib import Path

import pytest

pytestmark = pytest.mark.live_tree

MEMBER_DIR = Path(__file__).resolve().parents[2]
AUDITED_ID = "catalog-config"
AUDITED_VERSION = "0.1.1"
OVERRIDES_HEADING = "## Atlas overrides"


def _repo_root() -> Path:
    for candidate in MEMBER_DIR.parents:
        if (candidate / "pixi.toml").is_file() and (candidate / "pixi.lock").is_file():
            return candidate
    raise AssertionError("could not locate the repository root (pixi.toml beside pixi.lock)")


def _task(name: str) -> dict:
    manifest = tomllib.loads((_repo_root() / "pixi.toml").read_text(encoding="utf-8"))
    return manifest["feature"]["pyforge-atlas"]["tasks"][name]


def test_the_install_task_passes_an_id_the_installed_registry_ships() -> None:
    from kedro_skills.registry import load_registry

    shipped = {skill.id for skill in load_registry()}
    command = shlex.split(_task("kedro-skills-install")["cmd"])
    assert command[:3] == ["kedro", "skills", "install"], command
    assert command[3] in shipped, f"the install task passes {command[3]!r}; the registry ships {sorted(shipped)}"
    assert "--force" not in command, "--force replaces the audited text and drops its Atlas overrides"


def test_the_audit_task_lists_the_registry() -> None:
    assert shlex.split(_task("kedro-skills-audit")["cmd"]) == ["kedro", "skills", "list"]


def test_the_tracked_skill_copies_are_the_audited_text_with_its_atlas_overrides() -> None:
    copies = [MEMBER_DIR / folder / "skills" / AUDITED_ID / "SKILL.md" for folder in (".agents", ".claude")]
    texts = {path.read_text(encoding="utf-8") for path in copies}
    assert len(texts) == 1, "the two tracked copies of the catalog skill differ"
    assert OVERRIDES_HEADING in next(iter(texts)), f"the tracked catalog skill lost its {OVERRIDES_HEADING!r} section"

    installed = json.loads((MEMBER_DIR / ".agents" / "skills" / ".installed.json").read_text(encoding="utf-8"))
    assert list(installed["skills"]) == [AUDITED_ID], "a skill beyond the audited one is recorded as installed"
    assert installed["skills"][AUDITED_ID]["version"] == AUDITED_VERSION
