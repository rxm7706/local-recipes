"""Meta test -- the promotion-lag check is a `pyforge-guild` task and an advisory one (scribe Story 46.2,
SCRIBE-CAP-40, AC6; operator ruling 2026-12-19 (ek) and (em): "At session close, advisory").

The pixi task `scribe-promotion-lag` runs the verb `scribe promotion-lag`; it is declared once, in the `guild-tasks`
feature that `pyforge-guild` composes, says in its description that it is advisory and never blocks, and no other task
depends on it, so no lane or suite can run it as a gate. That the pre-push hook runs it after a green `pr-preflight`
and ignores its exit code, and that no workflow or action names it, are held in
`tests/scripts/test_workflows_and_scripts_do_what_they_name.py`, which runs when the hook or a workflow changes.
"""

from __future__ import annotations

import tomllib
from pathlib import Path

import pytest

pytestmark = pytest.mark.live_tree

TASK = "scribe-promotion-lag"


def _repo_root() -> Path:
    here = Path(__file__).resolve()
    for candidate in here.parents:
        if (candidate / "pixi.toml").is_file() and (candidate / ".agents" / "skills").is_dir():
            return candidate
    raise AssertionError("could not locate repo root (pixi.toml + .agents/skills)")


def _tasks() -> dict[str, dict[str, object]]:
    data = tomllib.loads((_repo_root() / "pixi.toml").read_text(encoding="utf-8"))
    return {feature: body["tasks"] for feature, body in data["feature"].items() if body.get("tasks")}


def test_the_lag_task_is_declared_once_in_the_guild_tasks_feature_and_runs_the_verb() -> None:
    declared = {feature: tasks[TASK] for feature, tasks in _tasks().items() if TASK in tasks}

    assert list(declared) == ["guild-tasks"]
    task = declared["guild-tasks"]
    assert isinstance(task, dict)
    assert task["cmd"] == "scribe promotion-lag"
    assert "advisory" in str(task["description"])
    assert "never blocks" in str(task["description"])


def test_no_task_depends_on_the_lag_task() -> None:
    dependents = [
        f"{feature}.{name}"
        for feature, tasks in _tasks().items()
        for name, spec in tasks.items()
        if isinstance(spec, dict) and TASK in str(spec.get("depends-on", ""))
    ]

    assert dependents == []
