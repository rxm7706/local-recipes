"""`CFE_RATTLER_NO_CONFIG=1` makes every build of the skill pass `--no-config`.

rattler-build loads the shared rattler configuration and its own unless it is told
not to (0.81.0: `~/.config/rattler/config.toml`, `~/.config/rattler-build/config.toml`
and the system files; not pixi's `~/.pixi/config.toml`), so a mirror or a default
channel there changes what a local build resolves against. Where that mirror is the
only route to conda-forge the configuration has to load, which is the reason the
switch is off by default (operator decision of 2026-12-23). A
build that has to match conda-forge, such as the one before a submission, sets the
switch, and the local builder's result names the configuration rattler-build
loaded.
"""
from __future__ import annotations

import os
import subprocess
from pathlib import Path
from unittest import mock

import pytest

SWITCH = "CFE_RATTLER_NO_CONFIG"
WRAPPERS = Path(__file__).resolve().parents[5] / ".agents" / "scripts" / "conda-forge-expert"

_RECIPE = "schema_version: 1\npackage:\n  name: widget\n  version: 1.0.0\n"


@pytest.mark.parametrize(
    ("value", "expected"),
    [(None, []), ("", []), ("0", []), ("false", []), ("yes", []), ("1", ["--no-config"])],
)
def test_the_switch_is_on_only_at_1(load_module, monkeypatch, value, expected):
    paths = load_module("_paths.py")
    if value is None:
        monkeypatch.delenv(SWITCH, raising=False)
    else:
        monkeypatch.setenv(SWITCH, value)

    assert paths.rattler_no_config_args() == expected


@pytest.mark.parametrize(("value", "passes_flag"), [(None, False), ("1", True)])
def test_the_local_builder_passes_the_flag_when_switched_on(
    load_module, monkeypatch, tmp_path, value, passes_flag
):
    builder = load_module("local_builder.py")
    recipe = tmp_path / "recipe.yaml"
    recipe.write_text(_RECIPE, encoding="utf-8")
    monkeypatch.delenv(SWITCH, raising=False)
    if value is not None:
        monkeypatch.setenv(SWITCH, value)

    cmd = builder._build_command(recipe, "linux-64", is_native=True)

    assert ("--no-config" in cmd) is passes_flag


@pytest.mark.parametrize(("value", "passes_flag"), [(None, False), ("1", True)])
def test_refresh_wave_passes_the_flag_when_switched_on(
    load_module, monkeypatch, tmp_path, value, passes_flag
):
    wave = load_module("refresh_wave.py")
    recipe = tmp_path / "recipes" / "widget" / "recipe.yaml"
    recipe.parent.mkdir(parents=True)
    recipe.write_text(_RECIPE, encoding="utf-8")
    monkeypatch.delenv(SWITCH, raising=False)
    if value is not None:
        monkeypatch.setenv(SWITCH, value)

    argv, _ = wave._build_argv(recipe, "widget")

    assert ("--no-config" in argv) is passes_flag


@pytest.mark.parametrize(
    ("stderr", "expected"),
    [
        ("rattler-build 0.81.0\nLoaded configuration from: /home/u/.pixi/config.toml\n", "/home/u/.pixi/config.toml"),
        ("rattler-build 0.81.0\nNo configuration file loaded\n", "none"),
        ("\x1b[2m INFO\x1b[0m Loaded configuration from: a.toml, b.toml\n", "a.toml, b.toml"),
        ("an older rattler-build says nothing about it\n", None),
    ],
)
def test_the_local_builder_result_names_the_configuration_rattler_build_loaded(
    load_module, monkeypatch, tmp_path, stderr, expected
):
    builder = load_module("local_builder.py")
    recipe = tmp_path / "recipe.yaml"
    recipe.write_text(_RECIPE, encoding="utf-8")
    monkeypatch.delenv(SWITCH, raising=False)
    finished = mock.Mock(returncode=0, stdout="", stderr=stderr)

    with mock.patch.object(builder.shutil, "which", return_value="/fake/rattler-build"), \
         mock.patch.object(builder.subprocess, "run", return_value=finished):
        result = builder.build_one_platform(recipe, "linux-64")

    assert result["rattler_config"] == expected


@pytest.mark.parametrize(("value", "passes_flag"), [(None, False), ("1", True)])
def test_the_native_build_script_passes_the_flag_when_switched_on(
    tmp_path, value, passes_flag
):
    island = tmp_path / "island"
    (island / ".ci_support").mkdir(parents=True)
    for stem in ("linux64", "linux_aarch64", "osxarm64", "osx64", "win64"):
        (island / ".ci_support" / f"{stem}.yaml").write_text("c_stdlib:\n  - sysroot\n", encoding="utf-8")
    recipe = island / "recipes" / "widget" / "recipe.yaml"
    recipe.parent.mkdir(parents=True)
    recipe.write_text(_RECIPE, encoding="utf-8")
    stub_dir = tmp_path / "stub-bin"
    stub_dir.mkdir()
    stub = stub_dir / "rattler-build"
    stub.write_text('#!/bin/sh\nprintf "ARGS %s\\n" "$*"\n', encoding="utf-8")
    stub.chmod(0o755)
    env = {
        key: val for key, val in os.environ.items()
        if key not in (SWITCH, "CONDA_PREFIX", "PIXI_PROJECT_ROOT")
    }
    env["PATH"] = f"{stub_dir}{os.pathsep}{env.get('PATH', '')}"
    env["MASON_FACTORY_ROOT"] = str(island)
    if value is not None:
        env[SWITCH] = value

    done = subprocess.run(
        ["bash", str(WRAPPERS / "native-build.sh"), str(recipe)],
        capture_output=True, text=True, env=env, cwd=str(island), timeout=60, check=False,
    )

    assert done.returncode == 0, done.stderr
    args_line = next(line for line in done.stdout.splitlines() if line.startswith("ARGS "))
    assert ("--no-config" in args_line.split()) is passes_flag


def test_the_cross_build_script_reads_the_same_switch():
    text = (WRAPPERS / "cross-build.sh").read_text(encoding="utf-8")

    assert f'"${{{SWITCH}:-}}" == "1"' in text
    assert "CMD+=(--no-config)" in text
