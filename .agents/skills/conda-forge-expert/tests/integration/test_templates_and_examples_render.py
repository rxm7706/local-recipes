"""Every v1 template and example of the skill renders with the estate's rattler-build.

An agent starts a recipe from `templates/` or reads one in `examples/`. On 2026-12-23
twenty of the twenty-nine did not render with rattler-build 0.81.0: keys the v1
format does not have (`build.run_exports`, `build.rpaths`, `package_contents.share`,
the top-level `cache:`) and names no recipe defines (`${{ executable_ext }}`,
`${{ name }}` with no `context.name`).

Each file is rendered as `recipe-generator.py template` would leave it, with its
`REPLACE_*` placeholders filled, for the three platforms a template branches on and
with the variant files a local build passes (`native-build.sh`: the platform file of
`.ci_support/` and the conda-forge pinning). `rattler-build build --render-only`
parses the recipe and evaluates every expression; it solves nothing and needs no
network.
"""
from __future__ import annotations

import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

SKILL_DIR = Path(__file__).resolve().parents[2]
REPO_ROOT = Path(__file__).resolve().parents[5]

# One value per placeholder a template may carry. A template that gains a new
# placeholder gains its row here, so a render never sees a bare `REPLACE_*`.
PLACEHOLDERS = {
    "REPLACE_AUTHOR_PATH": "E/EX/EXAMPLE",
    "REPLACE_DESCRIPTION": "An example package used to render this template.",
    "REPLACE_DOCS_URL": "https://example.org/docs",
    "REPLACE_FIRST_LETTER": "e",
    "REPLACE_HOMEPAGE": "https://example.org",
    "REPLACE_IMPORT_NAME": "example_pkg",
    "REPLACE_LICENSE": "MIT",
    "REPLACE_LICENSE_FAMILY": "MIT",
    "REPLACE_MAINTAINER": "example-maintainer",
    "REPLACE_NAME": "example-pkg",
    "REPLACE_ORG": "example-org",
    "REPLACE_REPO_URL": "https://github.com/example-org/example-pkg",
    "REPLACE_SDIST_STEM": "example_pkg",
    "REPLACE_SHA": "0" * 64,
    "REPLACE_SHA256": "0" * 64,
    "REPLACE_SUMMARY": "An example package",
    "REPLACE_VERSION": "1.2.3",
}
_PLACEHOLDER_RE = re.compile(r"REPLACE_[A-Z0-9_]+")

# Target platform -> its variant file under `.ci_support/`.
PLATFORMS = {"linux-64": "linux64", "osx-arm64": "osxarm64", "win-64": "win64"}


def v1_recipes() -> list[Path]:
    """The v1 recipes an agent copies or reads: templates first, then examples."""
    return sorted((SKILL_DIR / "templates").glob("*/*-recipe.yaml")) + sorted(
        (SKILL_DIR / "examples").glob("*/recipe.yaml")
    )


def fill_placeholders(text: str) -> str:
    return _PLACEHOLDER_RE.sub(lambda match: PLACEHOLDERS[match.group(0)], text)


def _rattler_build() -> str:
    found = shutil.which("rattler-build") or shutil.which(
        "rattler-build", path=str(Path(sys.executable).parent)
    )
    assert found, "rattler-build is not installed in this environment (the cfe env carries it)"
    return found


def _pinning() -> Path:
    """The running environment's conda-forge pinning, else the repository's copy."""
    installed = Path(sys.prefix) / "conda_build_config.yaml"
    return installed if installed.is_file() else REPO_ROOT / "conda_build_config.yaml"


def render(
    recipe: Path, platform: str, workdir: Path, variant_files: list[Path] | None = None
) -> subprocess.CompletedProcess[str]:
    """Render one recipe. `variant_files` replaces the platform file and the pinning; the last one wins."""
    if variant_files is None:
        variant_files = [REPO_ROOT / ".ci_support" / f"{PLATFORMS[platform]}.yaml", _pinning()]
    workdir.mkdir(parents=True, exist_ok=True)
    (workdir / "recipe.yaml").write_text(
        fill_placeholders(recipe.read_text(encoding="utf-8")), encoding="utf-8"
    )
    return subprocess.run(
        [
            _rattler_build(), "build", "--render-only",
            "--recipe", str(workdir / "recipe.yaml"),
            "--target-platform", platform,
            *(arg for path in variant_files for arg in ("--variant-config", str(path))),
            "--output-dir", str(workdir / "output"),
            "--log-style", "plain",
        ],
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )


def test_the_skill_ships_the_templates_and_examples_this_test_reads():
    recipes = v1_recipes()

    assert len([path for path in recipes if "templates" in path.parts]) >= 24
    assert len([path for path in recipes if "examples" in path.parts]) >= 5


def test_every_placeholder_a_template_carries_has_a_value():
    carried = {
        name
        for path in v1_recipes()
        for name in _PLACEHOLDER_RE.findall(path.read_text(encoding="utf-8"))
    }

    assert carried - set(PLACEHOLDERS) == set()


@pytest.mark.integration
@pytest.mark.parametrize("platform", PLATFORMS)
@pytest.mark.parametrize(
    "recipe", v1_recipes(), ids=lambda path: f"{path.parent.name}/{path.name}"
)
def test_the_recipe_renders(recipe: Path, platform: str, tmp_path: Path):
    result = render(recipe, platform, tmp_path)

    assert result.returncode == 0, (
        f"{recipe.relative_to(SKILL_DIR)} does not render for {platform}:\n"
        f"{result.stderr[-2000:]}"
    )


@pytest.mark.integration
def test_the_cuda_template_renders_when_a_cuda_variant_applies(tmp_path: Path):
    """The three-platform render leaves the template's CUDA branches off.

    With a CUDA variant file passed last, `cuda_compiler_version` is a version and
    every `if: cuda_compiler_version != "None"` branch is evaluated. Until 2026-12-23
    one of them read `cuda-version ${{ cuda_compiler_version }}`, which rattler-build
    refuses as a match spec with no range (`cuda-version 12.9`).
    """
    recipe = SKILL_DIR / "templates" / "multi-output" / "cuda-variant-recipe.yaml"
    cuda_variant = sorted((REPO_ROOT / ".ci_support").glob("linux64_cuda*.yaml"))[-1]

    result = render(recipe, "linux-64", tmp_path, variant_files=[_pinning(), cuda_variant])

    assert result.returncode == 0, (
        f"{recipe.relative_to(SKILL_DIR)} does not render with {cuda_variant.name}:\n"
        f"{result.stderr[-2000:]}"
    )
    assert "cuda-version" in result.stdout
