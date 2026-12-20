"""`migrate_to_v1` never starts feedrattler on a local recipe directory (gotcha G84; steward Story 159.4 review).

feedrattler's one positional argument is a conda-forge feedstock name: it clones that feedstock, forks it and opens a
pull request. It has no local-directory mode, so handing it a recipe path either fails with a GitHub 404 or, for a path
named like a real feedstock, acts on that feedstock outward. The tool therefore answers with G84's guidance and runs no
process.
"""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

import pytest


def _load_cfs():
    if "cfs_under_test" in sys.modules:
        return sys.modules["cfs_under_test"]
    # parents[0]=unit, [1]=tests, [2]=conda-forge-expert, [3]=skills, [4]=.agents, [5]=the repo root;
    # the server lives in .agents/mcp/ (steward Story 164.12: the skill's real folder is .agents/skills/).
    path = Path(__file__).resolve().parents[5] / ".agents" / "mcp" / "conda_forge_server.py"
    spec = importlib.util.spec_from_file_location("cfs_under_test", path)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["cfs_under_test"] = mod
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture
def recipe_dir(tmp_path: Path) -> Path:
    d = tmp_path / "recipes" / "demo"
    d.mkdir(parents=True)
    (d / "meta.yaml").write_text("package:\n  name: demo\n", encoding="utf-8")
    return d


def test_a_local_recipe_is_answered_with_g84_and_starts_no_process(
    monkeypatch: pytest.MonkeyPatch, recipe_dir: Path
) -> None:
    cfs = _load_cfs()
    started: list[object] = []
    monkeypatch.setattr(cfs.subprocess, "run", lambda *a, **k: started.append(a))
    monkeypatch.setattr(cfs.subprocess, "Popen", lambda *a, **k: started.append(a))

    out = json.loads(cfs.migrate_to_v1(str(recipe_dir)))

    assert started == []
    assert out["success"] is False
    assert out["gotcha"] == "G84"
    assert "feedstock" in out["error"] and "local" in out["error"]
    assert not (recipe_dir / "recipe.yaml").exists()


def test_the_existing_refusals_still_come_first(recipe_dir: Path) -> None:
    cfs = _load_cfs()
    (recipe_dir / "meta.yaml").unlink()
    assert "No meta.yaml" in json.loads(cfs.migrate_to_v1(str(recipe_dir)))["error"]
