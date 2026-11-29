"""Meta-test: ``deck_currency_findings()`` in fleet_picture.py (doctor Stories 74.1 and 75.1, CAP-101).

The probe runs ``python -m pyforge.doctor.sources deck-currency --json`` with the subprocess discipline of
``pages_liveness_findings`` (``check=True``, WARN rows only); ``main()`` prints one ATTENTION watch line per WARN, so
one per drifted deck (Story 75.1), and ``could not check deck currency`` when the probe raises.
"""

from __future__ import annotations

import ast
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import pytest

# pyforge-ci is stdlib-only (steward Story 103.3; the definition is the comment above `pyforge-ci` in
# pixi.toml), so this file skips there and runs in scripts-lib-test, in pyforge-guild.
pytest.importorskip("yaml")

REPO_ROOT = Path(__file__).resolve().parents[2]
FLEET_PICTURE = REPO_ROOT / "scripts" / "fleet_picture.py"
DECK_CURRENCY_SOURCE = (
    REPO_ROOT / "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/deck_currency.py"
)

_DRIFT = {
    "source": "deck-currency",
    "check": "deck-currency-drift",
    "status": "warn",
    "message": (
        "herald-docs: 12 currency findings, first docs-site/README.md:3 (history-marker) "
        "(herald's outputs no longer match the tree; deck_currency.py --root /repo)"
    ),
    "evidence": {"deck": "herald-docs", "finding_count": 12},
}
_DRIFT_SECOND_DECK = {
    "source": "deck-currency",
    "check": "deck-currency-drift",
    "status": "warn",
    "message": (
        "pyforge-steward: 928 currency findings, first presentations/pyforge-steward/executive-summary.html:41 "
        "(cited-verb) (herald's outputs no longer match the tree; deck_currency.py --root /repo)"
    ),
    "evidence": {"deck": "pyforge-steward", "finding_count": 928},
}
_UNAVAILABLE = {
    "source": "deck-currency",
    "check": "deck-currency-unavailable",
    "status": "warn",
    "message": "deck currency could not be judged: deck_currency.py cannot run (exit 2): no presentations/ tree",
    "evidence": {"unevaluable": True},
}
_OK = {
    "source": "deck-currency",
    "check": "deck-currency",
    "status": "ok",
    "message": "herald's outputs are current",
    "evidence": {},
}


def _load_fleet_picture():
    spec = importlib.util.spec_from_file_location("fleet_picture_deck_currency_under_test", FLEET_PICTURE)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["fleet_picture_deck_currency_under_test"] = mod
    spec.loader.exec_module(mod)
    return mod


def _fake_run(findings: list[dict], seen: dict):
    def _run(cmd, **kwargs):
        seen["cmd"] = list(cmd)
        seen["kwargs"] = kwargs
        return subprocess.CompletedProcess(cmd, 0, stdout=json.dumps(findings), stderr="")

    return _run


def test_the_probe_runs_the_dispatcher_with_the_pages_liveness_discipline(monkeypatch):
    mod = _load_fleet_picture()
    seen: dict = {}
    monkeypatch.setattr(mod.subprocess, "run", _fake_run([_DRIFT], seen))
    assert mod.deck_currency_findings() == [_DRIFT]
    assert seen["cmd"] == [sys.executable, "-m", "pyforge.doctor.sources", "deck-currency", "--json"]
    assert seen["kwargs"]["timeout"] == 150
    assert seen["kwargs"]["check"] is True
    assert seen["kwargs"]["cwd"] == mod.REPO


def test_ok_findings_are_filtered_out(monkeypatch):
    mod = _load_fleet_picture()
    monkeypatch.setattr(mod.subprocess, "run", _fake_run([_OK], {}))
    assert mod.deck_currency_findings() == []


def test_subprocess_failure_raises(monkeypatch):
    mod = _load_fleet_picture()

    def _boom(cmd, **kwargs):
        raise subprocess.CalledProcessError(2, cmd)

    monkeypatch.setattr(mod.subprocess, "run", _boom)
    with pytest.raises(subprocess.CalledProcessError):
        mod.deck_currency_findings()


def _source_check_timeout() -> float:
    """The source's own bound, read from its file (no ``pyforge.doctor`` import in this lane)."""
    tree = ast.parse(DECK_CURRENCY_SOURCE.read_text(encoding="utf-8"))
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(
            isinstance(target, ast.Name) and target.id == "_CHECK_TIMEOUT" for target in node.targets
        ):
            return float(ast.literal_eval(node.value))
    raise AssertionError(f"_CHECK_TIMEOUT not found in {DECK_CURRENCY_SOURCE}")


def test_the_probe_outlasts_the_sources_own_bound(monkeypatch):
    """A hung script comes back as the source's timeout WARN, not as the probe timing out first."""
    mod = _load_fleet_picture()
    seen: dict = {}
    monkeypatch.setattr(mod.subprocess, "run", _fake_run([], seen))
    assert mod.deck_currency_findings() == []
    assert seen["kwargs"]["timeout"] > _source_check_timeout()


def _stub_fleet_main_ambient(fleet, monkeypatch, tmp_path):
    empty_repo = tmp_path / "empty-repo"
    empty_repo.mkdir()
    monkeypatch.setattr(fleet, "REPO", empty_repo)
    monkeypatch.setattr(fleet, "running_stations", lambda: (set(), {}))
    monkeypatch.setattr(fleet, "loop_home_staleness", lambda: [])
    monkeypatch.setattr(fleet, "bmad_core_drift_findings", lambda: [])
    monkeypatch.setattr(fleet, "verification_staleness_findings", lambda: [])
    monkeypatch.setattr(fleet, "dream_chain_gap_findings", lambda: [])
    monkeypatch.setattr(fleet, "ci_pause_drift_findings", lambda: [])
    monkeypatch.setattr(fleet, "pages_liveness_findings", lambda: [])
    monkeypatch.setattr(fleet, "sibling_dreams_drift_findings", lambda: [])
    monkeypatch.setattr(fleet, "capability_effect_findings", lambda: [])
    monkeypatch.setattr(fleet, "status_body_consistency_findings", lambda: [])
    monkeypatch.setattr(fleet, "baseline_drift_findings", lambda: [])
    monkeypatch.setattr(
        fleet.subprocess,
        "run",
        lambda cmd, **kwargs: subprocess.CompletedProcess(cmd, 0, stdout="", stderr=""),
    )


def test_main_prints_one_watch_line_per_warn(monkeypatch, capsys, tmp_path):
    mod = _load_fleet_picture()
    _stub_fleet_main_ambient(mod, monkeypatch, tmp_path)
    monkeypatch.setattr(mod, "deck_currency_findings", lambda: [_DRIFT, _DRIFT_SECOND_DECK, _UNAVAILABLE])
    mod.main()
    out = capsys.readouterr().out
    lines = [line.strip() for line in out.splitlines() if "deck-currency" in line]
    assert lines == [
        f"- deck-currency-drift: {_DRIFT['message'][:110]}",
        f"- deck-currency-drift: {_DRIFT_SECOND_DECK['message'][:110]}",
        f"- deck-currency-unavailable: {_UNAVAILABLE['message'][:110]}",
    ]
    assert "could not check deck currency" not in out
    # One line per drifted deck: the 110-character cut keeps the deck, its count and its first finding.
    for line, evidence in (
        (lines[0], ("herald-docs: 12 currency findings", "docs-site/README.md:3")),
        (
            lines[1],
            ("pyforge-steward: 928 currency findings", "presentations/pyforge-steward/executive-summary.html:41"),
        ),
    ):
        for needle in evidence:
            assert needle in line


def test_main_prints_no_deck_line_when_herald_is_current(monkeypatch, capsys, tmp_path):
    mod = _load_fleet_picture()
    _stub_fleet_main_ambient(mod, monkeypatch, tmp_path)
    monkeypatch.setattr(mod, "deck_currency_findings", lambda: [])
    mod.main()
    out = capsys.readouterr().out
    assert "deck-currency" not in out
    assert "deck currency" not in out


def test_main_degrades_when_the_probe_raises(monkeypatch, capsys, tmp_path):
    mod = _load_fleet_picture()
    _stub_fleet_main_ambient(mod, monkeypatch, tmp_path)

    def _boom(**kwargs):
        raise RuntimeError("probe failed")

    monkeypatch.setattr(mod, "deck_currency_findings", _boom)
    mod.main()
    out = capsys.readouterr().out
    assert "could not check deck currency" in out
