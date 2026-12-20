"""Each moved runtime script reads the loop-home root from ``pyforge.core.loop_home`` (marshal Story 136.1, AC6).

Each script is imported fresh, after ``HOME`` and ``BMAD_LOOP_HOME_ROOT`` are set, since each binds its root at
import. With the variable set, each root reads it; ``seed_claude_consent.LOOP_ROOT`` still reads ``HOME/.bmad-loops``
(the operator decision of 2026-07-31: an override never widens what it pre-approves); with the variable unset, each
root reads ``HOME/.bmad-loops``. Listed in ``tests/scripts/scripts-lib-test.txt``: some of these scripts import a
library ``-e pyforge-ci`` does not carry.
"""

from __future__ import annotations

import importlib.util
import itertools
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]

#: Each moved script and the module-level name its root is bound to.
ROOTS = {
    "bmad_loop_baseline_drift_check": "LOOP_ROOT",
    "fleet_picture": "LOOP_ROOT",
    "index_freshness_check": "LOOP_ROOT",
    "loop_stall_check": "LOOP_ROOT",
    "missing_preserve_check": "LOOP_ROOT",
    "worktree_sweep": "LOOP_HOMES_ROOT",
}

_COUNTER = itertools.count()


def _load(name: str):
    spec = importlib.util.spec_from_file_location(f"_loop_home_{name}_{next(_COUNTER)}", REPO_ROOT / "scripts" / f"{name}.py")
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    # A dataclass resolves its string annotations through sys.modules[cls.__module__] on Python 3.14.
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


@pytest.fixture
def home(tmp_path, monkeypatch):
    home = tmp_path / "home"
    home.mkdir()
    monkeypatch.setenv("HOME", str(home))
    return home


@pytest.mark.parametrize("name", sorted(ROOTS))
def test_each_root_reads_the_override(name, home, tmp_path, monkeypatch):
    override = tmp_path / "homes"
    monkeypatch.setenv("BMAD_LOOP_HOME_ROOT", str(override))
    assert getattr(_load(name), ROOTS[name]) == override


@pytest.mark.parametrize("name", sorted(ROOTS))
def test_each_root_reads_home_when_the_override_is_unset(name, home, monkeypatch):
    monkeypatch.delenv("BMAD_LOOP_HOME_ROOT", raising=False)
    assert getattr(_load(name), ROOTS[name]) == home / ".bmad-loops"


def test_seed_claude_consent_keeps_the_default_root_under_an_override(home, tmp_path, monkeypatch):
    monkeypatch.setenv("BMAD_LOOP_HOME_ROOT", str(tmp_path / "homes"))
    assert _load("seed_claude_consent").LOOP_ROOT == home / ".bmad-loops"


def test_fleet_scan_discovers_a_home_under_the_override(home, tmp_path, monkeypatch):
    override = tmp_path / "homes"
    (override / "pyforge-zeta" / ".bmad-loop").mkdir(parents=True)
    monkeypatch.setenv("BMAD_LOOP_HOME_ROOT", str(override))
    homes = _load("fleet_scan")._discover_loop_homes()
    assert override / "pyforge-zeta" in homes.values()


def test_worktree_sweep_maps_a_home_under_the_resolved_root_to_its_station(home, tmp_path, monkeypatch):
    override = tmp_path / "homes"
    monkeypatch.setenv("BMAD_LOOP_HOME_ROOT", str(override))
    sweep = _load("worktree_sweep")
    assert sweep.station_of(f"{override}/pyforge-marshal/.worktrees/x", "") == "marshal"
    assert sweep.station_of(f"{home}/.bmad-loops/pyforge-marshal/.worktrees/x", "") is None
