"""Story 72.1 / STEWRD-CAP-161 -- the Guild environment answers `pyforge mason`; Story 22.2 -- and `pyforge warden`.

`pyforge-guild` is the session default (STEWRD-CAP-5); until Story 72.1 it never installed
`pyforge-mason`, and until Story 22.2 never `pyforge-warden`, so each failed in the environment every harness runs.
"""

from __future__ import annotations

import tomllib
from pathlib import Path

import pytest
import yaml

# Story 117.4 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree


def _repo_root() -> Path:
    here = Path(__file__).resolve()
    for candidate in here.parents:
        if (candidate / "pixi.toml").is_file() and (candidate / ".agents" / "skills").is_dir():
            return candidate
    raise AssertionError("could not locate repo root (pixi.toml + .agents/skills)")


ROOT = _repo_root()


def _pixi() -> dict:
    return tomllib.loads((ROOT / "pixi.toml").read_text(encoding="utf-8"))


def test_mason_is_a_guild_feature_dependency() -> None:
    deps = _pixi()["feature"]["pyforge-guild"]["dependencies"]
    assert "pyforge-mason" in deps, "pyforge-mason must be a [feature.pyforge-guild.dependencies] member (CAP-161)"
    assert deps["pyforge-mason"] == {"path": "src/shared/packages/pyforge-mason"}


def test_warden_is_a_guild_feature_dependency() -> None:
    """Story 22.2 (UNIFY-CAP-5): `pyforge warden …` answers in the session default."""
    deps = _pixi()["feature"]["pyforge-guild"]["dependencies"]
    assert deps.get("pyforge-warden") == {"path": "src/shared/packages/pyforge-warden"}, (
        "pyforge-warden must be a [feature.pyforge-guild.dependencies] member (Story 22.2)"
    )


def test_guild_lock_carries_warden_and_its_scanner() -> None:
    """The lock agrees with the manifest: the guild's linux-64 packages hold warden and the engine it runs."""
    head = (ROOT / "pixi.lock").read_text(encoding="utf-8").split("\npackages:\n", 1)[0]
    entries = yaml.safe_load(head)["environments"]["pyforge-guild"]["packages"]["linux-64"]
    assert any(str(entry.get("conda_source", "")).startswith("pyforge-warden[") for entry in entries)
    assert any("/osv-scanner-" in str(entry.get("conda", "")) for entry in entries)


def test_guild_dependencies_comment_no_longer_excludes_warden() -> None:
    text = (ROOT / "pixi.toml").read_text(encoding="utf-8")
    guild_start = text.index("[feature.pyforge-guild.dependencies]")
    guild_block = text[guild_start : text.index("\n[feature.", guild_start + 1)]
    assert "pyforge-warden is deliberately NOT here" not in guild_block


def test_guild_dependencies_comment_documents_atlas_exclusion() -> None:
    text = (ROOT / "pixi.toml").read_text(encoding="utf-8")
    guild_start = text.index("[feature.pyforge-guild.dependencies]")
    guild_block = text[guild_start : text.index("\n[feature.", guild_start + 1)]
    assert "pyforge-atlas is deliberately NOT here" in guild_block
    assert "spec-pyforge-steward/.memlog.md" in guild_block
