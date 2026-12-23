"""Story 170.5 (STEWRD-CAP-211): the deprecated build skills leave the estate.

The operator ruled 2026-12-23 that no legacy surface stays. ``bmad-build`` and ``bmad-build-auto``
are dropped from the estate though the v7.3.0 method module still ships them. This module reads the
live tree and reds while either name is still in the module set, the lock, a harness skill dir or
``_bmad/custom``.
"""

from __future__ import annotations

import functools
import json
import tomllib
from pathlib import Path

import pytest

pytestmark = pytest.mark.live_tree

DROPPED = ("bmad-build", "bmad-build-auto")
HARNESS_SKILL_DIRS = (".agents/skills", ".claude/skills", ".devin/skills")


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
    present = [d for d in HARNESS_SKILL_DIRS if (root / d / name).exists()]
    assert not present, f"{name} still has a harness skill dir: {present}"


@pytest.mark.parametrize("name", DROPPED)
def test_no_bmad_custom_override(name: str) -> None:
    override = _repo_root() / "_bmad/custom" / f"{name}.toml"
    assert not override.exists(), f"{override} still exists"
