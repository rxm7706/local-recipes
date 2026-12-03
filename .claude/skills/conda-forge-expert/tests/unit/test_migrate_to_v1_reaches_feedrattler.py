"""`migrate_to_v1` reaches feedrattler from the `cfe` environment (steward Story 159.4).

The recipe MCP server runs in `cfe`, and feedrattler ships in the `crm` feature, which only the `grayskull`
environment composes (its click cap keeps it out of the estate solve-group). With no feedrattler on PATH the tool
runs it through `pixi run --frozen -e grayskull`, the way `generate_recipe_from_pypi` runs grayskull, instead of
returning "not found". A feedrattler on PATH is still used directly.
"""

from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import pytest


def _load_cfs():
    if "cfs_under_test" in sys.modules:
        return sys.modules["cfs_under_test"]
    # parents[0]=unit, [1]=tests, [2]=conda-forge-expert, [3]=skills, [4]=.claude
    path = Path(__file__).resolve().parents[4] / "tools" / "conda_forge_server.py"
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


def _fake_run(calls: list[list[str]], recipe_dir: Path):
    def run(argv, **_kwargs):
        calls.append(list(argv))
        (recipe_dir / "recipe.yaml").write_text("schema_version: 1\n", encoding="utf-8")
        return subprocess.CompletedProcess(argv, 0, stdout="", stderr="")

    return run


def test_without_feedrattler_on_path_it_runs_in_the_grayskull_env(monkeypatch, recipe_dir: Path) -> None:
    cfs = _load_cfs()
    calls: list[list[str]] = []
    monkeypatch.setattr(cfs.shutil, "which", lambda name: None)
    monkeypatch.setattr(cfs.subprocess, "run", _fake_run(calls, recipe_dir))
    out = json.loads(cfs.migrate_to_v1(str(recipe_dir)))
    assert out["success"] is True, out
    assert calls == [["pixi", "run", "--frozen", "-e", "grayskull", "feedrattler", str(recipe_dir)]]


def test_a_feedrattler_on_path_is_run_directly(monkeypatch, recipe_dir: Path) -> None:
    cfs = _load_cfs()
    calls: list[list[str]] = []
    monkeypatch.setattr(cfs.shutil, "which", lambda name: "/opt/bin/feedrattler" if name == "feedrattler" else None)
    monkeypatch.setattr(cfs.subprocess, "run", _fake_run(calls, recipe_dir))
    out = json.loads(cfs.migrate_to_v1(str(recipe_dir)))
    assert out["success"] is True, out
    assert calls == [["/opt/bin/feedrattler", str(recipe_dir)]]
