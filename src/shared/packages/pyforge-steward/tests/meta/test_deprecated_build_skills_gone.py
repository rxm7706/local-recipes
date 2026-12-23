"""Story 170.5 (STEWRD-CAP-211): the deprecated build skills leave the estate.

The operator ruled 2026-12-23 that no legacy surface stays. ``bmad-build`` and ``bmad-build-auto``
are dropped from the estate though the v7.3.0 method module still ships them. This module reads the
live tree and reds while either name is still in the module set, the lock, a skill folder (the real tree or a
harness folder of links, as ``pyforge.steward.skill_tree`` names them), a Cursor rule or ``_bmad/custom``.
"""

from __future__ import annotations

import functools
import json
import tomllib
from pathlib import Path

import pytest

from pyforge.steward import skill_tree

pytestmark = pytest.mark.live_tree

DROPPED = ("bmad-build", "bmad-build-auto")
#: The real tree and each harness folder of links, from the module that lays them (never a second list here).
SKILL_DIRS = (skill_tree.CANONICAL, *skill_tree.HARNESS_FOLDERS)
CURSOR_RULES = ".cursor/rules"


@functools.cache
def _repo_root() -> Path:
    for candidate in Path(__file__).resolve().parents:
        if (candidate / "pixi.toml").is_file() and (candidate / "pixi.lock").is_file():
            return candidate
    raise AssertionError("could not locate the repository root (pixi.toml beside pixi.lock)")


@pytest.mark.parametrize("name", DROPPED)
def test_not_in_module_set(name: str) -> None:
    data = tomllib.loads((_repo_root() / "docs/governance/bmad-module-set.toml").read_text(encoding="utf-8"))
    listed = {skill for source in data.get("source", []) for skill in source.get("skills", [])}
    assert name not in listed, f"{name} is still a module-set skill"


@pytest.mark.parametrize("name", DROPPED)
def test_not_in_skills_lock(name: str) -> None:
    lock = json.loads((_repo_root() / "skills-lock.json").read_text(encoding="utf-8"))
    assert name not in lock.get("skills", {}), f"{name} is still a skills-lock row"


@pytest.mark.parametrize("name", DROPPED)
def test_no_harness_skill_dir(name: str) -> None:
    root = _repo_root()
    assert len(SKILL_DIRS) == 3, SKILL_DIRS
    present = [d.as_posix() for d in SKILL_DIRS if (root / d / name).exists() or (root / d / name).is_symlink()]
    assert not present, f"{name} still has a skill folder or link: {present}"


@pytest.mark.parametrize("name", DROPPED)
def test_no_cursor_rule(name: str) -> None:
    rule = _repo_root() / CURSOR_RULES / f"{name}.mdc"
    assert not rule.exists(), f"{rule} still exists"


@pytest.mark.parametrize("name", DROPPED)
def test_no_bmad_custom_override(name: str) -> None:
    override = _repo_root() / "_bmad/custom" / f"{name}.toml"
    assert not override.exists(), f"{override} still exists"
