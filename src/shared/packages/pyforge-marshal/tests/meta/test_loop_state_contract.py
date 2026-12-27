"""DW-FU-3-6-17: ``_prior_attempt_keys`` reads a state document bmad_loop itself serialized."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from bmad_loop.model import Phase, RunState, StoryTask

from pyforge.marshal.cli.loop_run import _prior_attempt_keys
from pyforge.marshal.core.identity import normalize


def test_prior_attempt_keys_reads_a_deferred_story_from_bmad_loop_state(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    def _down(_slug: str) -> None:
        raise RuntimeError("published plane down")

    monkeypatch.setattr("pyforge.core.published_loop.fetch_story_tasks", _down)
    home = tmp_path / "pyforge-marshal"
    run = home / ".bmad-loop" / "runs" / "run-1"
    run.mkdir(parents=True)
    state = RunState(
        run_id="run-1",
        project="pyforge-marshal",
        started_at="2026-11-29T18:00:00Z",
        tasks={
            "3-6-budget-ceilings": StoryTask(story_key="3.6", epic=3, phase=Phase.DEFERRED, attempt=1),
        },
    )
    (run / "state.json").write_text(json.dumps(state.to_dict()), encoding="utf-8")

    assert normalize("3.6") in _prior_attempt_keys(home)
