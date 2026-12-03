"""A task name lives in one feature of an environment, and the retired `wiki-*` tasks stay gone (steward Stories 159.2
and 159.4, spec-pyforge-steward CAP-188).

The recipe factory's tasks moved by header rename from `[feature.local-recipes.tasks]` to `[feature.cfe-tasks.tasks]`,
the Guild-type ones to `guild-tasks` and the Kedro prototype's to `pyforge-atlas`. Two features composed into one
environment that define the same task name make `pixi run -e <env> <task>` ambiguous; the same name in two features
no environment composes together (`atlas-phase` in `cfe-tasks` and `vuln-db`) is allowed. The 15 `wiki-*` tasks
pointed at a `src/sentinel` that did not have most of their modules and were retired with it.
"""

from __future__ import annotations

import tomllib
from collections import defaultdict
from pathlib import Path

import pytest

pytestmark = pytest.mark.live_tree

_HERE = Path(__file__).resolve()
ROOT = next(p for p in _HERE.parents if (p / "pixi.toml").is_file() and (p / "AGENTS.md").is_file())


def _manifest() -> dict:
    return tomllib.loads((ROOT / "pixi.toml").read_text(encoding="utf-8"))


def _env_features(spec: object) -> tuple[list[str], bool]:
    if isinstance(spec, list):
        return list(spec), True
    if isinstance(spec, dict):
        return list(spec.get("features", [])), not spec.get("no-default-feature", False)
    return [], True


def duplicate_task_names(manifest: dict) -> list[str]:
    """``env: task (feature, feature)`` for every task name two composed features define."""
    features = manifest.get("feature", {})
    found: list[str] = []
    for env, spec in sorted(manifest.get("environments", {}).items()):
        names, with_default = _env_features(spec)
        owners: dict[str, list[str]] = defaultdict(list)
        if with_default:
            for task in manifest.get("tasks", {}):
                owners[task].append("<default>")
        for name in names:
            for task in features.get(name, {}).get("tasks", {}):
                owners[task].append(name)
        found += [f"{env}: {task} ({', '.join(feats)})" for task, feats in sorted(owners.items()) if len(feats) > 1]
    return found


def test_no_environment_composes_two_features_that_define_one_task() -> None:
    duplicates = duplicate_task_names(_manifest())
    assert not duplicates, "a task name is defined in two features of one environment:\n  " + "\n  ".join(duplicates)


def test_no_wiki_task_returns() -> None:
    manifest = _manifest()
    tasks = [
        f"{where}.{task}"
        for where, table in [("<default>", manifest.get("tasks", {}))]
        + [(name, feature.get("tasks", {})) for name, feature in manifest.get("feature", {}).items()]
        for task in table
        if task.startswith("wiki-")
    ]
    assert not tasks, f"the `wiki-*` tasks were retired with src/sentinel (steward Story 159.4): {tasks}"


def test_the_duplicate_check_sees_two_composed_features_and_not_two_separate_ones() -> None:
    manifest = {
        "feature": {
            "a": {"tasks": {"same": "x", "only-a": "x"}},
            "b": {"tasks": {"same": "y"}},
            "c": {"tasks": {"same": "z"}},
        },
        "environments": {
            "both": {"features": ["a", "b"], "no-default-feature": True},
            "apart": {"features": ["c"], "no-default-feature": True},
        },
    }
    assert duplicate_task_names(manifest) == ["both: same (a, b)"]
