"""What `recipe-generator.py` writes renders to the variants the recipe is meant to build.

On 2026-12-23 the maturin generator marked an abi3 wheel `version_independent: true`
and stopped there: rendered with the conda-forge pinning, that recipe built the same
binary once for each Python of the matrix. The noarch generator wrote `if: win` with
no virtual-package guard, so the two noarch builds differed by a dependency only.
"""
from __future__ import annotations

import json
import subprocess
from pathlib import Path

import pytest

from test_templates_and_examples_render import PLATFORMS, REPO_ROOT, _pinning, _rattler_build


def _render(folder: Path, platform: str) -> list[dict]:
    """The rendered recipes, with the variant files `native-build.sh` passes, in its order."""
    variant_files = [REPO_ROOT / ".ci_support" / f"{PLATFORMS[platform]}.yaml", _pinning()]
    own = folder / "conda_build_config.yaml"
    if own.is_file():
        variant_files.append(own)
    result = subprocess.run(
        [
            _rattler_build(), "build", "--render-only",
            "--recipe", str(folder / "recipe.yaml"),
            "--target-platform", platform,
            *(arg for path in variant_files for arg in ("--variant-config", str(path))),
            "--output-dir", str(folder / "output"),
            "--log-style", "plain",
        ],
        capture_output=True, text=True, timeout=120, check=False,
    )
    assert result.returncode == 0, result.stderr[-2000:]
    return [output["recipe"] for output in json.loads(result.stdout)]


@pytest.mark.integration
@pytest.mark.parametrize("platform", PLATFORMS)
def test_the_local_builder_command_renders_python_min(load_module, monkeypatch, tmp_path, platform):
    """`python_min` comes from the conda-forge pinning; `.ci_support/` does not hold it."""
    builder = load_module("local_builder.py")
    monkeypatch.setattr(builder, "get_pinning_config", _pinning, raising=False)
    recipe = tmp_path / "recipe.yaml"
    recipe.write_text(
        "package:\n  name: demo\n  version: 1.0.0\n"
        "build:\n  noarch: python\n"
        "requirements:\n  host:\n    - python ${{ python_min }}.*\n",
        encoding="utf-8",
    )
    cmd = builder._build_command(recipe, platform, is_native=platform == "linux-64", output_dir=tmp_path / "out")
    result = subprocess.run(
        [_rattler_build(), cmd[1], "--render-only", *cmd[2:]],
        capture_output=True, text=True, timeout=120, check=False,
    )
    assert result.returncode == 0, result.stderr[-2000:]


def _info(rg, **kw):
    return rg.PackageInfo(
        name="demo", version="1.0", summary="An example package", license="MIT",
        homepage="https://example.org", source_url="https://example.org/demo.tar.gz",
        sha256="0" * 64, **kw,
    )


@pytest.mark.integration
@pytest.mark.parametrize("above_floor", [False, True])
@pytest.mark.parametrize("platform", PLATFORMS)
def test_an_abi3_recipe_builds_once_per_platform(load_module, tmp_path, platform, above_floor):
    rg = load_module("recipe-generator.py")
    major, minor = rg._CONDA_FORGE_PYTHON_FLOOR.split(".")
    floor = f"{major}.{int(minor) + above_floor}"
    rg.generate_recipe_yaml(
        _info(rg, build_backend="maturin", has_abi3=True, python_requires=f">={floor}"), tmp_path
    )
    rendered = _render(tmp_path, platform)
    assert len(rendered) == 1
    assert f"python {floor}.*" in rendered[0]["requirements"]["host"]
    assert f"python >={floor}" in rendered[0]["requirements"]["run"]


@pytest.mark.integration
@pytest.mark.parametrize(
    ("platform", "guard"), [("linux-64", "__unix"), ("osx-arm64", "__unix"), ("win-64", "__win")]
)
def test_a_noarch_recipe_with_windows_deps_guards_each_build(load_module, tmp_path, platform, guard):
    rg = load_module("recipe-generator.py")
    rg.generate_recipe_yaml(_info(rg, sys_platform_deps={"win": ["colorama"]}), tmp_path)
    (rendered,) = _render(tmp_path, platform)
    run = rendered["requirements"]["run"]
    assert guard in run
    assert ("colorama" in run) == (platform == "win-64")
