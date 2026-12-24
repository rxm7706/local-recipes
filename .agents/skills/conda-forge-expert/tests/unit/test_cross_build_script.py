"""What `cross-build.sh` hands to rattler-build.

The recipe folder is a scratch copy, and rattler-build is a stub that prints the
recipe it was given and three variables of its environment.
"""
from __future__ import annotations

import os
import subprocess
from pathlib import Path

import pytest

WRAPPERS = Path(__file__).resolve().parents[5] / ".agents" / "scripts" / "conda-forge-expert"

_RECIPE = (
    "schema_version: 1\npackage:\n  name: widget\n  version: 1.0.0\n"
    "build:\n  number: 0\nrequirements:\n  build:\n    - make\n"
)
_STUB = '''#!/bin/sh
echo "SIGNER ${RATTLER_BUILD_BUILTIN_CODESIGN:-unset}"
echo "OVERRIDES osx=${CONDA_OVERRIDE_OSX:-unset} glibc=${CONDA_OVERRIDE_GLIBC:-unset}"
while [ "$#" -gt 0 ]; do
  if [ "$1" = "--recipe" ]; then cat "$2/recipe.yaml"; fi
  shift
done
'''


def _run(tmp_path, target, *, files=("build.sh",), system="Linux", variants="c_stdlib:\n  - x\n", environ=()):
    island = tmp_path / "island"
    (island / ".ci_support").mkdir(parents=True)
    for stem in ("linux64", "linux_aarch64", "osxarm64", "osx64", "win64"):
        (island / ".ci_support" / f"{stem}.yaml").write_text(variants, encoding="utf-8")
    recipe = island / "recipes" / "widget"
    recipe.mkdir(parents=True)
    (recipe / "recipe.yaml").write_text(_RECIPE, encoding="utf-8")
    for name in files:
        (recipe / name).write_text("echo hi\n", encoding="utf-8")
    stubs = tmp_path / "stub-bin"
    stubs.mkdir()
    for name, text in (
        ("rattler-build", _STUB),
        ("uname", f'#!/bin/sh\ncase "$1" in -m) echo x86_64;; *) echo {system};; esac\n'),
    ):
        (stubs / name).write_text(text, encoding="utf-8")
        (stubs / name).chmod(0o755)
    env = {
        key: value for key, value in os.environ.items()
        if key not in ("CONDA_PREFIX", "RATTLER_BUILD_BUILTIN_CODESIGN", "CFE_RATTLER_NO_CONFIG")
        and not key.startswith("CONDA_OVERRIDE_")
    }
    env.update(PATH=f"{stubs}{os.pathsep}{env.get('PATH', '')}", PIXI_PROJECT_ROOT=str(island))
    env.update(environ)
    return subprocess.run(
        ["bash", str(WRAPPERS / "cross-build.sh"), str(recipe), target],
        capture_output=True, text=True, env=env, cwd=str(island), timeout=60, check=False,
    )


def test_a_win_64_build_leaves_the_script_to_rattler_build(tmp_path):
    """On a Unix host rattler-build runs the recipe's build.sh by itself. An added
    `script: bash ./build.sh` fails: the work folder does not hold the recipe's files."""
    done = _run(tmp_path, "win-64")

    assert done.returncode == 0, done.stderr
    assert "name: widget" in done.stdout
    assert "script:" not in done.stdout


def test_a_win_64_build_with_only_build_bat_is_refused(tmp_path):
    done = _run(tmp_path, "win-64", files=("build.bat",))

    assert done.returncode == 1
    assert "ships only build.bat" in done.stderr
    assert "name: widget" not in done.stdout


@pytest.mark.parametrize(
    ("target", "system", "signer"),
    [("osx-arm64", "Linux", "1"), ("osx-arm64", "Darwin", "unset"), ("linux-aarch64", "Linux", "unset")],
)
def test_osx_builds_off_a_mac_use_the_built_in_signer(tmp_path, target, system, signer):
    done = _run(tmp_path, target, system=system)

    assert done.returncode == 0, done.stderr
    assert f"SIGNER {signer}" in done.stdout


def test_the_injected_cross_tools_are_conditioned_on_the_host_platform(tmp_path):
    done = _run(tmp_path, "osx-arm64")

    assert done.returncode == 0, done.stderr
    assert "    - if: build_platform != host_platform\n      then:\n        - cctools_osx-arm64\n" in done.stdout
    assert "target_platform" not in done.stdout


@pytest.mark.parametrize("variants", ["c_stdlib_version:\n- 12.3\n", "c_stdlib_version:  # [unix]\n  - '12.3'  # [x86_64]\n"])
@pytest.mark.parametrize(
    ("target", "overrides"),
    [
        ("osx-64", "osx=12.3 glibc=unset"),
        ("osx-arm64", "osx=12.3 glibc=unset"),
        ("linux-aarch64", "osx=unset glibc=12.3"),
        ("win-64", "osx=unset glibc=unset"),
    ],
)
def test_the_virtual_package_is_the_c_stdlib_version_of_the_variant_file(tmp_path, target, overrides, variants):
    done = _run(tmp_path, target, variants=f"c_stdlib:\n  - x\n{variants}target_platform:\n  - y\n")

    assert done.returncode == 0, done.stderr
    assert f"OVERRIDES {overrides}" in done.stdout


def test_a_virtual_package_the_caller_set_is_kept(tmp_path):
    done = _run(
        tmp_path, "osx-64", variants="c_stdlib_version:\n  - 12.3\n", environ={"CONDA_OVERRIDE_OSX": "14.0"}
    )

    assert "OVERRIDES osx=14.0 glibc=unset" in done.stdout


def test_a_variant_file_with_no_c_stdlib_version_sets_none_and_says_so(tmp_path):
    done = _run(tmp_path, "osx-64")

    assert done.returncode == 0, done.stderr
    assert "OVERRIDES osx=unset glibc=unset" in done.stdout
    assert "no c_stdlib_version" in done.stderr


def test_the_native_script_gives_the_real_reason_for_passing_the_recipes_own_file():
    text = (WRAPPERS / "native-build.sh").read_text(encoding="utf-8")

    assert "auto-discovery" not in text
    assert "ranks it below every --variant-config" in text
