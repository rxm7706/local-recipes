"""Steward Story 164.11 (STEWRD-CAP-191): the conda-forge-expert matchers steward's lane owns take the surface from one
place.

The testing kit's ``cfe_surface.py`` defines the surface (Story 83.19); ``scripts/cfe_rebuild_guard_check.py``,
``scripts/mason_cfe_surface_check.py`` and ``scripts/commit_msg_hook.py`` load it from the tree. A script that spells a
skill folder of its own keys on a prefix nobody re-points, as each did on ``.claude/skills/conda-forge-expert/`` after
Story 164.9's move, so a planted one fails here.
"""

from __future__ import annotations

import ast
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
MATCHERS = ("cfe_rebuild_guard_check.py", "mason_cfe_surface_check.py", "commit_msg_hook.py")


def skill_folders_named(source: str) -> list[str]:
    """The string constants of ``source``, docstrings aside, that name a path under a skills folder."""
    tree = ast.parse(source)
    docstrings = {
        id(node.value)
        for node in ast.walk(tree)
        if isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant)
    }
    return [
        node.value
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant)
        and isinstance(node.value, str)
        and id(node) not in docstrings
        and "skills/" in node.value
    ]


@pytest.mark.parametrize("script", MATCHERS)
def test_the_matcher_names_no_skill_folder_of_its_own(script: str) -> None:
    assert skill_folders_named((REPO_ROOT / "scripts" / script).read_text(encoding="utf-8")) == []


@pytest.mark.parametrize(
    "planted",
    [
        'CFE_SURFACE_PREFIXES = (".claude/skills/conda-forge-expert/",)',
        'CFE_CHANGELOG = ".agents/skills/conda-forge-expert/CHANGELOG.md"',
        'print(f"clean (.claude/skills/conda-forge-expert/**)")',
    ],
)
def test_a_planted_skill_folder_is_found(planted: str) -> None:
    assert skill_folders_named(f'"""Docstring naming .claude/skills/x/ is prose."""\n{planted}\n') != []
