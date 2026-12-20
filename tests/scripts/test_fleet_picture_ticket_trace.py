"""Meta-test: ``ticket_trace_attention()`` in fleet_picture.py (doctor Stories 83.11 and 84.3, DOCTOR-CAP-105,
DOCTOR-CAP-107).

The probe runs ``python -m pyforge.doctor.sources ticket-trace --json`` and folds the source's FAILs and WARNs into ONE
ATTENTION watch line: the gaps it counts, in how many initiatives, how many reports disagree with their ticket and how
many initiatives it could not read. The source is a gate since Story 84.3 and exits 2 on a gap, so exit 2 is its answer
and the probe reads it (``check=False``); any other non-zero exit raises. No FAIL or WARN is no line; a probe that
raises is ``could not check the ticket trace``.
"""

from __future__ import annotations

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


def _row(check: str, initiative: str | None, status: str = "warn", **evidence: object) -> dict:
    return {
        "source": "ticket-trace",
        "check": check,
        "status": status,
        "message": f"{initiative}: a message",
        "evidence": {"initiative": initiative, **evidence},
    }


_ROWS = [
    _row("ticket-trace-uncovered", "pyforge-atlas", status="fail", count=95),
    _row("ticket-trace-plan-missing-id", "pyforge-atlas", status="fail", count=2),
    _row("ticket-trace-uncovered", "guild", status="fail", count=30),
    _row("ticket-trace-undeclared", "pyforge-warden", status="fail", declared=0, requirement_lines=3),
    _row("ticket-trace-unavailable", "pyforge-mason", unevaluable=True),
    _row("ticket-trace", "pyforge-scribe", status="ok", declared=12),
]


def _load_fleet_picture():
    spec = importlib.util.spec_from_file_location("fleet_picture_ticket_trace_under_test", FLEET_PICTURE)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["fleet_picture_ticket_trace_under_test"] = mod
    spec.loader.exec_module(mod)
    return mod


def _fake_run(rows: list[dict], seen: dict, returncode: int = 0):
    def _run(cmd, **kwargs):
        seen["cmd"] = list(cmd)
        seen["kwargs"] = kwargs
        return subprocess.CompletedProcess(cmd, returncode, stdout=json.dumps(rows), stderr="")

    return _run


def test_the_probe_runs_the_dispatcher_from_the_repo_it_is_given_at_call_time(monkeypatch, tmp_path):
    mod = _load_fleet_picture()
    seen: dict = {}
    monkeypatch.setattr(mod.subprocess, "run", _fake_run([], seen))
    monkeypatch.setattr(mod, "REPO", tmp_path)
    assert mod.ticket_trace_attention() is None
    assert seen["cmd"] == [sys.executable, "-m", "pyforge.doctor.sources", "ticket-trace", "--json"]
    assert seen["kwargs"]["check"] is False  # exit 2 is the gate's own answer, read here, never raised
    assert seen["kwargs"]["cwd"] == tmp_path
    # Four runs of the script at a time, each bounded at 120 s by the source: the probe outlasts a slow tree.
    assert seen["kwargs"]["timeout"] >= 300


def test_the_fails_fold_into_one_line_counting_gaps_undeclared_and_unread_on_the_gates_exit_2(monkeypatch):
    mod = _load_fleet_picture()
    monkeypatch.setattr(mod.subprocess, "run", _fake_run(_ROWS, {}, returncode=2))
    assert mod.ticket_trace_attention() == (
        "ticket-trace: 127 gaps in 2 initiatives, 1 undeclared, 1 could not be read (a gate: it fails a pull request)"
    )


def test_ok_rows_alone_are_no_line(monkeypatch):
    mod = _load_fleet_picture()
    monkeypatch.setattr(mod.subprocess, "run", _fake_run([_ROWS[-1]], {}))
    assert mod.ticket_trace_attention() is None


@pytest.mark.parametrize("returncode", [1, 130])
def test_an_exit_outside_the_gates_answers_raises(monkeypatch, returncode):
    mod = _load_fleet_picture()
    monkeypatch.setattr(mod.subprocess, "run", _fake_run([], {}, returncode=returncode))
    with pytest.raises(subprocess.CalledProcessError):
        mod.ticket_trace_attention()


def test_subprocess_failure_raises(monkeypatch):
    mod = _load_fleet_picture()

    def _boom(cmd, **kwargs):
        raise subprocess.CalledProcessError(2, cmd)

    monkeypatch.setattr(mod.subprocess, "run", _boom)
    with pytest.raises(subprocess.CalledProcessError):
        mod.ticket_trace_attention()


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
    monkeypatch.setattr(fleet, "deck_currency_findings", lambda: [])
    monkeypatch.setattr(fleet, "sibling_dreams_drift_findings", lambda: [])
    monkeypatch.setattr(fleet, "capability_effect_findings", lambda: [])
    monkeypatch.setattr(fleet, "status_body_consistency_findings", lambda: [])
    monkeypatch.setattr(fleet, "baseline_drift_findings", lambda: [])
    monkeypatch.setattr(
        fleet.subprocess,
        "run",
        lambda cmd, **kwargs: subprocess.CompletedProcess(cmd, 0, stdout="", stderr=""),
    )


def test_main_prints_the_one_line(monkeypatch, capsys, tmp_path):
    mod = _load_fleet_picture()
    _stub_fleet_main_ambient(mod, monkeypatch, tmp_path)
    monkeypatch.setattr(mod, "ticket_trace_attention", lambda: "ticket-trace: 127 gaps in 2 initiatives")
    mod.main()
    out = capsys.readouterr().out
    assert [line.strip() for line in out.splitlines() if "ticket-trace" in line] == [
        "- ticket-trace: 127 gaps in 2 initiatives"
    ]
    assert "could not check the ticket trace" not in out


def test_main_prints_no_line_when_the_trace_reports_no_warn(monkeypatch, capsys, tmp_path):
    mod = _load_fleet_picture()
    _stub_fleet_main_ambient(mod, monkeypatch, tmp_path)
    monkeypatch.setattr(mod, "ticket_trace_attention", lambda: None)
    mod.main()
    out = capsys.readouterr().out
    assert "ticket-trace" not in out
    assert "ticket trace" not in out


def test_main_degrades_when_the_probe_raises(monkeypatch, capsys, tmp_path):
    mod = _load_fleet_picture()
    _stub_fleet_main_ambient(mod, monkeypatch, tmp_path)

    def _boom(**kwargs):
        raise RuntimeError("probe failed")

    monkeypatch.setattr(mod, "ticket_trace_attention", _boom)
    mod.main()
    assert "could not check the ticket trace" in capsys.readouterr().out
