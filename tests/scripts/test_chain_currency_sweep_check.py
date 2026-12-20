"""``scripts/chain_currency_sweep_check.py`` audits the eight stations in one process
(doctor Story 55.2) and, since doctor Story 69.1, in one library call over one fleet
scan: the gatherer is the batch form, its findings are filtered exactly as the subprocess
form filtered them, and an unimportable Doctor, a raising gatherer or a station the
gatherer left out is COULD NOT RUN for that station.

Since doctor Story 83.10 a red sweep names its runbook in its ``--json`` output as in its
text, and each station's retired feeds edges (an edge one of whose ends the ticket tree
merges into another stage, operator ruling 2026-12-07 (al)) are read from its staleness
checkpoint and named. The fixture-tree run of the sweep is in doctor's live-tree half
(``test_live_sources_board_chain_layers_audit.py``), where ``pyforge.doctor`` imports."""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

import pytest

SCRIPT = (
    Path(__file__).resolve().parents[2] / "scripts" / "chain_currency_sweep_check.py"
)


def _load():
    spec = importlib.util.spec_from_file_location("chain_currency_sweep_check", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


class _Finding:
    def __init__(self, check: str, status: str, message: str = "") -> None:
        self._row = {"check": check, "status": status, "message": message}

    def to_json_dict(self) -> dict[str, object]:
        return dict(self._row)


def test_audit_is_one_library_call_for_every_station_and_filters_currency_fails(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    module = _load()
    calls: list[tuple[Path, tuple[str, ...]]] = []

    def gather(target: Path, projects: tuple[str, ...]):
        calls.append((target, tuple(projects)))
        print("[fleet] WARN a human preamble that must not reach the script's stdout")
        return {
            "pyforge-doctor": (
                _Finding(
                    "chain-audit-checkpoint-staleness", "fail", "spec newer than PRD"
                ),
                _Finding("chain-audit-checkpoint-coherence", "pass"),
                _Finding(
                    "chain-audit-checkpoint-layers",
                    "fail",
                    "a layer gap, not a currency finding",
                ),
            ),
            "pyforge-marshal": (_Finding("chain-audit-checkpoint-staleness", "ok"),),
        }

    monkeypatch.setattr(module, "_load_gatherer", lambda: gather)
    audits = module._audit_all(("pyforge-doctor", "pyforge-marshal"))
    assert calls == [(module.REPO_ROOT, ("pyforge-doctor", "pyforge-marshal"))]
    assert audits == {
        "pyforge-doctor": (
            [
                {
                    "check": "chain-audit-checkpoint-staleness",
                    "status": "fail",
                    "message": "spec newer than PRD",
                    "project": "pyforge-doctor",
                }
            ],
            [],
            None,
        ),
        "pyforge-marshal": ([], [], None),
    }


def test_unimportable_doctor_is_could_not_run(monkeypatch: pytest.MonkeyPatch) -> None:
    module = _load()
    monkeypatch.setattr(module, "_load_gatherer", lambda: None)
    audits = module._audit_all(("pyforge-marshal", "pyforge-doctor"))
    for slug, (hits, retired, err) in audits.items():
        assert hits == [] and retired == []
        assert err is not None and err.startswith(f"{slug}:")


def test_a_raising_gatherer_is_could_not_run_for_every_station(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    module = _load()

    def gather(target: Path, projects: tuple[str, ...]):
        raise RuntimeError("boom")

    monkeypatch.setattr(module, "_load_gatherer", lambda: gather)
    audits = module._audit_all(("pyforge-marshal", "pyforge-doctor"))
    for slug, (hits, retired, err) in audits.items():
        assert hits == [] and retired == []
        assert err == f"{slug}: audit raised RuntimeError: boom"


def test_a_station_the_gatherer_left_out_is_could_not_run_never_green(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    module = _load()
    monkeypatch.setattr(
        module,
        "_load_gatherer",
        lambda: lambda target, projects: {"pyforge-doctor": ()},
    )
    audits = module._audit_all(("pyforge-doctor", "pyforge-marshal"))
    assert audits["pyforge-doctor"] == ([], [], None)
    hits, retired, err = audits["pyforge-marshal"]
    assert hits == [] and retired == []
    assert err is not None and err.startswith("pyforge-marshal:")


def test_main_json_envelope_and_exit_codes(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    module = _load()
    monkeypatch.setattr(
        module,
        "_load_gatherer",
        lambda: lambda target, projects: {p: () for p in projects},
    )
    monkeypatch.setattr(
        sys,
        "argv",
        ["chain_currency_sweep_check.py", "--json", "--project", "pyforge-steward"],
    )
    assert module.main() == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload == {"findings": [], "errors": [], "retired": []}

    monkeypatch.setattr(module, "_load_gatherer", lambda: None)
    assert module.main() == 2


# --- the runbook and the retired edges (doctor Story 83.10) ----------------------------------------------------------


def _staleness(status: str, retired: list[dict] | None = None) -> _Finding:
    finding = _Finding(
        "chain-audit-checkpoint-staleness", status, "brief newer than PRD"
    )
    finding._row["evidence"] = {"staleBy": [], "retiredEdges": retired or []}
    return finding


def test_a_red_sweep_names_the_runbook_in_its_json(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    module = _load()
    monkeypatch.setattr(
        module,
        "_load_gatherer",
        lambda: lambda target, projects: {p: (_staleness("fail"),) for p in projects},
    )
    monkeypatch.setattr(
        sys,
        "argv",
        ["chain_currency_sweep_check.py", "--json", "--project", "pyforge-doctor"],
    )
    assert module.main() == 1
    payload = json.loads(capsys.readouterr().out)
    assert payload["runbook"] == module.RUNBOOK
    assert (SCRIPT.parents[1] / module.RUNBOOK).is_file()


def test_a_red_sweep_names_the_runbook_in_its_text(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    module = _load()
    monkeypatch.setattr(
        module,
        "_load_gatherer",
        lambda: lambda target, projects: {p: (_staleness("fail"),) for p in projects},
    )
    monkeypatch.setattr(
        sys, "argv", ["chain_currency_sweep_check.py", "--project", "pyforge-doctor"]
    )
    assert module.main() == 1
    assert module.RUNBOOK in capsys.readouterr().out.splitlines()[-1]


def test_a_current_sweep_names_no_runbook(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    module = _load()
    monkeypatch.setattr(
        module,
        "_load_gatherer",
        lambda: lambda target, projects: {p: (_staleness("ok"),) for p in projects},
    )
    monkeypatch.setattr(
        sys,
        "argv",
        ["chain_currency_sweep_check.py", "--json", "--project", "pyforge-doctor"],
    )
    assert module.main() == 0
    assert "runbook" not in json.loads(capsys.readouterr().out)


def test_a_retired_edge_is_read_from_the_staleness_checkpoint_and_named(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    module = _load()
    edge = {"stage": "spec", "than": "prd", "end": "prd", "heldBy": "spec"}
    monkeypatch.setattr(
        module,
        "_load_gatherer",
        lambda: (
            lambda target, projects: {p: (_staleness("ok", [edge]),) for p in projects}
        ),
    )
    monkeypatch.setattr(
        sys,
        "argv",
        ["chain_currency_sweep_check.py", "--json", "--project", "pyforge-doctor"],
    )
    assert module.main() == 0
    assert json.loads(capsys.readouterr().out)["retired"] == [
        {"project": "pyforge-doctor", **edge}
    ]

    monkeypatch.setattr(
        sys, "argv", ["chain_currency_sweep_check.py", "--project", "pyforge-doctor"]
    )
    assert module.main() == 0
    out = capsys.readouterr().out
    assert "retired edge spec→prd: prd is no file of its own (held by spec)" in out
