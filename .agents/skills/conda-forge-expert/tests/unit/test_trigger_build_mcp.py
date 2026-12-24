"""The rattler-build command the MCP server's `trigger_build` starts, and two tool texts.

The process is never started: `subprocess.Popen` is a stand-in that keeps the argv.
"""
from __future__ import annotations

import asyncio
import json
from pathlib import Path
from unittest import mock

import pytest

from test_download_pr_artifacts_mcp import _load_cfs


@pytest.fixture
def server():
    return _load_cfs()


@pytest.fixture
def build(server, monkeypatch, tmp_path):
    """Run `trigger_build` on a scratch recipe; return the argv it handed to Popen."""
    recipe = tmp_path / "recipes" / "widget" / "recipe.yaml"
    recipe.parent.mkdir(parents=True)
    recipe.write_text("package:\n  name: widget\n  version: 1.0.0\n", encoding="utf-8")
    pinning = tmp_path / "pinning.yaml"
    pinning.write_text("python_min:\n  - '3.11'\n", encoding="utf-8")
    monkeypatch.setenv("CFE_RECIPES_ROOT", str(tmp_path / "recipes"))
    monkeypatch.delenv("CFE_RATTLER_NO_CONFIG", raising=False)
    monkeypatch.setattr(server, "_pinning_config_path", lambda: pinning)
    monkeypatch.setattr(server, "_active_build", None)
    monkeypatch.setattr(server, "SUMMARY_FILE", tmp_path / "summary.json")
    monkeypatch.setattr(server, "BUILD_PID_FILE", tmp_path / "build.pid")

    def run() -> list[str]:
        monkeypatch.setattr(server, "_active_build", None)
        with mock.patch.object(server.subprocess, "Popen", return_value=mock.Mock(pid=1)) as popen:
            answer = json.loads(asyncio.run(server.trigger_build(config="linux64", recipe=str(recipe))))
        assert answer.get("status") == "Build triggered", answer
        return popen.call_args.args[0]

    run.recipe = recipe
    run.pinning = pinning
    return run


def _variant_configs(argv: list[str]) -> list[str]:
    return [argv[i + 1] for i, arg in enumerate(argv) if arg == "--variant-config"]


def test_the_recipes_own_variant_file_comes_last(build):
    """rattler-build ranks the file it finds by itself below every `--variant-config`,
    so without this argument the pinning overrides the recipe's `python_min`."""
    own = build.recipe.parent / "conda_build_config.yaml"
    own.write_text("python_min:\n  - '3.13'\n", encoding="utf-8")

    configs = _variant_configs(build())

    assert [Path(path).name for path in configs] == ["linux64.yaml", "pinning.yaml", "conda_build_config.yaml"]
    assert configs[-1] == str(own)


def test_a_recipe_without_one_gets_the_platform_file_and_the_pinning(build):
    assert _variant_configs(build())[1:] == [str(build.pinning)]


@pytest.mark.parametrize(("value", "passes_flag"), [(None, False), ("0", False), ("1", True)])
def test_the_no_config_switch_reaches_the_build(build, monkeypatch, value, passes_flag):
    if value is not None:
        monkeypatch.setenv("CFE_RATTLER_NO_CONFIG", value)

    assert ("--no-config" in build()) is passes_flag


def test_the_analyzer_tool_names_the_categories_the_analyzer_has(server, load_module):
    text = server.analyze_build_failure.__doc__
    categories = {pattern.category for pattern in load_module("failure_analyzer.py").ERROR_LIBRARY}

    assert {name for name in categories if name not in text} == set()


def test_the_optimizer_tool_text_names_the_v1_key_and_the_real_symptom(server):
    text = server.optimize_recipe.__doc__

    assert "instead of run_constraints" in text
    assert "run_constrained" not in text
    assert "license_family" not in text
    assert "silently ignores them" not in text
