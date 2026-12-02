"""Steward's loop-home readers follow ``pyforge.core.loop_home`` (marshal Story 136.1, AC5).

Each reader called without an explicit root reads ``BMAD_LOOP_HOME_ROOT`` when it is set and ``HOME/.bmad-loops`` when
it is not: ``running_loop_states``, ``_enumerate_loop_home_relays``, ``build_prove_landed_report`` and
``default_loop_homes``.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from pyforge.steward import cutover, estate_realize, upgrade


@pytest.fixture
def roots(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> tuple[Path, Path]:
    """``(home's default root, the override)``, each holding one loop home; ``HOME`` points at a scratch home."""
    home = tmp_path / "home"
    default = home / ".bmad-loops"
    override = tmp_path / "homes"
    for root, slug in ((default, "pyforge-default"), (override, "pyforge-override")):
        state = root / slug / ".bmad-loop" / "runs" / "r1" / "state.json"
        state.parent.mkdir(parents=True)
        state.write_text(json.dumps({"finished": False, "stopped": False, "crashed": False}), encoding="utf-8")
    monkeypatch.setenv("HOME", str(home))
    return default, override


@pytest.fixture(params=["override", "unset"])
def expected(request, roots, monkeypatch: pytest.MonkeyPatch) -> Path:
    default, override = roots
    if request.param == "override":
        monkeypatch.setenv("BMAD_LOOP_HOME_ROOT", str(override))
        return override / "pyforge-override"
    monkeypatch.delenv("BMAD_LOOP_HOME_ROOT", raising=False)
    return default / "pyforge-default"


def test_running_loop_states_loop_home_follows_the_resolver(expected: Path) -> None:
    assert [path.parents[3] for path in cutover.running_loop_states()] == [expected]


def test_enumerate_loop_home_relays_loop_home_follows_the_resolver(expected: Path, tmp_path: Path) -> None:
    rows = upgrade._enumerate_loop_home_relays(
        package="bmad-loop", loops_home=None, from_version="1.0", to_version="1.1", repo=tmp_path
    )
    assert [row.site_id for row in rows] == [f"loop-home-relay:{expected.name}"]


def test_prove_landed_report_loop_home_follows_the_resolver(expected: Path, tmp_path: Path) -> None:
    def _gate(name: str):
        return lambda: upgrade.GateResult(name=name, ok=True, detail="stub")

    seen: list[Path] = []

    def _loop_home(home: Path, refresh: bool) -> upgrade.GateResult:
        seen.append(home)
        return upgrade.GateResult(name=f"loop-home:{home.name}", ok=True, detail="stub")

    upgrade.build_prove_landed_report(
        repo=tmp_path,
        refresh_relays=False,
        drift_runner=_gate("drift"),
        cfe_runner=_gate("cfe"),
        loop_home_runner=_loop_home,
        skip_native_spot_checks=True,
    )
    assert seen == [expected]


def test_default_loop_homes_loop_home_follows_the_resolver(expected: Path) -> None:
    assert estate_realize.default_loop_homes() == [expected]
