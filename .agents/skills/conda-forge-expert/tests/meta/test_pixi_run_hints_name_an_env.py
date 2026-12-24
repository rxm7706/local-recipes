"""A command a script tells its user to run works as printed.

`pixi run <task>` without `-e` runs a task of the default environment. A task that
only other environments have, and more than one of them, stops at a prompt; with no
terminal pixi 0.87.0 exits 1 with "the task '<task>' is ambiguous". The factory's
tasks are of that kind, so a hint has to name the environment.
"""
from __future__ import annotations

import re
import tomllib
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[5]
SOURCES = sorted((REPO_ROOT / ".agents/skills/conda-forge-expert/scripts").glob("*.py")) + [
    REPO_ROOT / ".agents/mcp/conda_forge_server.py"
]
_HINT = re.compile(r"pixi run ([a-z][\w-]*)")


def _default_environment_tasks() -> set[str]:
    manifest = tomllib.loads((REPO_ROOT / "pixi.toml").read_text(encoding="utf-8"))
    default = manifest["environments"].get("default", [])
    if not isinstance(default, dict):
        default = {"features": default}
    tables = [manifest["feature"][name] for name in default.get("features", [])]
    if not default.get("no-default-feature"):
        tables.append(manifest)
    return {task for table in tables for task in table.get("tasks", {})}


@pytest.mark.meta
def test_every_hint_without_an_environment_names_a_task_of_the_default_one():
    tasks = _default_environment_tasks()
    assert tasks, "pixi.toml lists no task for the default environment"

    wrong = [
        f"{path.name}:{number}: pixi run {match.group(1)}"
        for path in SOURCES
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1)
        for match in _HINT.finditer(line)
        if match.group(1) not in tasks
    ]

    assert wrong == []
