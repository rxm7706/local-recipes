"""Steward Story 164.11: the recipe build's copy step leaves out every tree that holds a recipe file outside recipes/.

``.scripts/build_steps.sh`` copies the checkout to ``~/staged-recipes-copy``, leaving out the top-level names its
``cp`` glob excludes, and ``.ci_support/build_all.py``'s ``check_recipes_in_correct_dir`` walks the copy and raises on a
``meta.yaml`` or ``recipe.yaml`` outside ``recipes/<name>/``. Since Story 164.9 the skills' worked examples and
fixtures are under ``.agents/skills/``, so the step leaves ``.agents`` out as it leaves ``.claude`` and ``src`` out.
This test lays what the step copies (each tracked recipe file under a copied top-level name, as an empty file) in a
scratch folder and runs the walker, compiled from ``build_all.py``'s own source, on it.
"""

from __future__ import annotations

import ast
import fnmatch
import re
import subprocess
from collections.abc import Callable
from pathlib import Path, PurePosixPath

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
BUILD_STEPS = REPO_ROOT / ".scripts" / "build_steps.sh"
BUILD_ALL = REPO_ROOT / ".ci_support" / "build_all.py"
_COPY = re.compile(r'^cp -r "\$\{FEEDSTOCK_ROOT\}"/!\(([^)]*)\) ~/staged-recipes-copy$', re.MULTILINE)
_HOME_OF_RECIPES = ("recipes", "broken-recipes")


def excluded_names(script: str) -> list[str]:
    (names,) = _COPY.findall(script)
    return names.split("|")


def walker() -> Callable[[str, str], None]:
    """``check_recipes_in_correct_dir``, compiled alone: ``build_all.py`` imports conda-build at its top."""
    tree = ast.parse(BUILD_ALL.read_text(encoding="utf-8"))
    (function,) = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "check_recipes_in_correct_dir"]
    namespace: dict[str, object] = {"Path": Path}
    exec(compile(ast.Module(body=[function], type_ignores=[]), str(BUILD_ALL), "exec"), namespace)  # noqa: S102
    return namespace["check_recipes_in_correct_dir"]  # type: ignore[return-value]


def stray_recipe_files() -> list[str]:
    """Every tracked ``meta.yaml`` or ``recipe.yaml`` outside the folders the walker accepts."""
    out = subprocess.run(
        ["git", "ls-files", "-z", "--", "*meta.yaml", "*recipe.yaml"], cwd=REPO_ROOT, capture_output=True, check=True
    ).stdout.decode()
    return [
        path
        for path in out.split("\0")
        if path and PurePosixPath(path).name in ("meta.yaml", "recipe.yaml") and path.split("/", 1)[0] not in _HOME_OF_RECIPES
    ]


def lay_copy(tmp: Path, excluded: list[str]) -> Path:
    """What the copy step copies of the stray recipe files: each whose top-level name no exclusion matches."""
    root = tmp / "staged-recipes-copy"
    (root / "recipes").mkdir(parents=True)
    for path in stray_recipe_files():
        if not any(fnmatch.fnmatchcase(path.split("/", 1)[0], pattern) for pattern in excluded):
            (root / path).parent.mkdir(parents=True, exist_ok=True)
            (root / path).touch()
    return root


def test_the_walker_passes_over_what_the_copy_step_copies(tmp_path: Path) -> None:
    assert len(stray_recipe_files()) > 1000, "the tracked recipe files went missing: the read went blind"
    walker()(str(lay_copy(tmp_path, excluded_names(BUILD_STEPS.read_text(encoding="utf-8")))), "recipes")


def test_without_the_agents_exclusion_the_walker_raises_on_a_skill_fixture(tmp_path: Path) -> None:
    excluded = [name for name in excluded_names(BUILD_STEPS.read_text(encoding="utf-8")) if name != ".agents"]
    with pytest.raises(RuntimeError, match=r"recipe \.agents/skills/\S+ in wrong directory"):
        walker()(str(lay_copy(tmp_path, excluded)), "recipes")
