"""How ``track assemble`` reads a run directory whose files are partial, malformed or shaped the other way
(Story 53.3, STEWRD-CAP-54): each field comes from the record that holds it, and nothing is invented."""

from __future__ import annotations

import json
from pathlib import Path

from pyforge.steward.cli import build_parser
from pyforge.steward.track import TrackDuty, build_track


def _run_dir(tmp_path: Path, *, journal: list[object] | str | None = None, **files: object) -> Path:
    run = tmp_path / "run-7"
    run.mkdir()
    if journal is not None:
        text = journal if isinstance(journal, str) else "\n".join(json.dumps(e) for e in journal)
        (run / "journal.jsonl").write_text(text, encoding="utf-8")
    for name, content in files.items():
        path = run / f"{name.replace('_', '-')}.json"
        path.write_text(content if isinstance(content, str) else json.dumps(content), encoding="utf-8")
    return run


def test_malformed_files_read_as_absent_and_the_run_id_falls_back_to_the_directory(tmp_path: Path) -> None:
    run = _run_dir(tmp_path, journal='\n{"ts": "x"\n[1, 2]\n', gate_record="{not json", state="[1]")
    track = build_track(run)
    assert track["run_id"] == "run-7"
    assert track["tree_revision"] is None
    assert track["guards"] == [] and track["gates"] == []
    assert track["timestamps"] == {"started_at": None, "ended_at": None}


def test_the_state_names_the_run_its_times_its_revision_and_its_approvals(tmp_path: Path) -> None:
    state = {
        "id": "run-from-state",
        "ended_at": "2026-12-28T10:00:00Z",
        "git_sha": "abc123",
        "human_approvals_overrides": [{"by": "operator"}],
        "model_version": "m-1",
        "adapter_config": {"temperature": 0},
    }
    run = _run_dir(tmp_path, gate_record={"timestamp": "2026-12-28T09:00:00Z"}, state=state)
    track = build_track(run)
    assert track["run_id"] == "run-from-state"
    assert track["timestamps"] == {"started_at": "2026-12-28T09:00:00Z", "ended_at": "2026-12-28T10:00:00Z"}
    assert track["tree_revision"] == "abc123"
    assert track["human_approvals_overrides"] == [{"by": "operator"}]
    assert track["model_adapter"] == {"version": "m-1", "config": {"temperature": 0}}


def test_a_state_model_adapter_mapping_is_read_as_it_stands(tmp_path: Path) -> None:
    run = _run_dir(tmp_path, state={"model_adapter": {"version": "v2"}})
    assert build_track(run)["model_adapter"] == {"version": "v2", "config": None}


def test_the_journal_names_guards_gates_the_adapter_and_approvals(tmp_path: Path) -> None:
    journal = [
        {"kind": "guard.lint", "payload": {"name": "ruff", "stage": "build", "result": {"exit": 0}}},
        {"kind": "guard.types", "payload": {"verdict": "pass"}},
        {"kind": "guard.bare"},
        {"kind": "gate.confidence", "payload": {"rule": 3, "verdict": 0.5}},
        {"kind": 7},
        {"kind": "approval.merge", "payload": {"by": "operator"}},
        {"kind": "override.scope"},
        {"payload": {"model_adapter": {"config": {"seed": 1}}}},
    ]
    gate_record = {"commands": ["not a command", {"returncode": 0}], "scope_check_verdict": "clean"}
    track = build_track(_run_dir(tmp_path, journal=journal, gate_record=gate_record))
    assert track["guards"] == [
        {"stage": "build", "name": "ruff", "result": {"exit": 0}},
        {"stage": "unspecified", "name": "guard.types", "result": {"verdict": "pass"}},
        {"stage": "unspecified", "name": "guard.bare", "result": {}},
    ]
    assert track["gates"] == [
        {"name": "gate.confidence", "rule": None, "verdict": None},
        {"name": "scope_check", "rule": None, "verdict": "clean"},
    ]
    assert track["model_adapter"] == {"version": None, "config": {"seed": 1}}
    assert track["human_approvals_overrides"] == [{"by": "operator"}, {"kind": "override.scope"}]


def test_an_out_path_that_cannot_be_written_is_a_duty_failure(tmp_path: Path) -> None:
    run = _run_dir(tmp_path, journal=[{"run_id": "r-1"}])
    out = tmp_path / "taken"
    out.mkdir()
    ns = build_parser().parse_args(["track", "assemble", "--run-dir", str(run), "--out", str(out)])
    result = TrackDuty().run(ns)
    assert result.ok is False
    assert result.summary.startswith("track assemble: ")
