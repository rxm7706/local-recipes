"""The optimize/scan import floors are the ImportError blocks of the two scripts."""

from __future__ import annotations

import ast
from pathlib import Path

import pytest

from pyforge.mason.recipe import _OPTIMIZE_RELEVANT_FLOOR, _SCAN_RELEVANT_FLOOR

# The two scripts live outside this package. The module runs in the live-tree half, which fires on
# `.claude/skills` (mason_live_paths).
pytestmark = pytest.mark.live_tree

_PACKAGE_OF = {"yaml": "pyyaml", "ruamel.yaml": "ruamel.yaml", "requests": "requests"}


def _scripts() -> Path:
    return Path(__file__).resolve().parents[6] / ".claude" / "skills" / "conda-forge-expert" / "scripts"


def _importerror_packages(path: Path) -> set[str]:
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    found: set[str] = set()
    for node in ast.walk(tree):
        if not isinstance(node, ast.Try):
            continue
        if not any(
            isinstance(handler.type, ast.Name) and handler.type.id == "ImportError" for handler in node.handlers
        ):
            continue
        for stmt in node.body:
            names: list[str] = []
            if isinstance(stmt, ast.Import):
                names = [alias.name for alias in stmt.names]
            elif isinstance(stmt, ast.ImportFrom) and stmt.module:
                names = [stmt.module]
            found.update(_PACKAGE_OF[name] for name in names if name in _PACKAGE_OF)
    return found


def test_the_optimize_floor_matches_recipe_optimizer():
    assert _importerror_packages(_scripts() / "recipe_optimizer.py") == set(_OPTIMIZE_RELEVANT_FLOOR)


def test_the_scan_floor_matches_vulnerability_scanner():
    assert _importerror_packages(_scripts() / "vulnerability_scanner.py") == set(_SCAN_RELEVANT_FLOOR)
