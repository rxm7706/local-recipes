"""Story 165.5 (STEWRD-CAP-197): no steward module names a skill path under a harness folder.

The skill root is named once, in ``skill_tree`` (``CANONICAL``, the real tree, and ``HARNESS_FOLDERS``, the folders of
links its writers keep); every other module takes it from there. The check is the repository's own guard,
``scripts/v6_planning_path_check.py``, read through its ``python_findings``, so a comment or a docstring that names a
harness folder is prose, not a path, and a path built by a join is still a path.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from types import ModuleType

import pytest

import pyforge.steward
from pyforge.steward import skill_tree

# The guard is a script at the repository root, outside the package (Story 117.4's live-tree half).
pytestmark = pytest.mark.live_tree

GUARD = Path("scripts/v6_planning_path_check.py")
HARNESS_KIND = "skill path under a harness folder"
#: The one module that names the harness folders (steward Story 164.13): the writers keep links there.
THE_ONE_PLACE = "skill_tree.py"


def _repo_root() -> Path:
    for parent in Path(__file__).resolve().parents:
        if (parent / GUARD).is_file():
            return parent
    raise AssertionError(f"could not locate the repository root ({GUARD} above this test)")


def _guard() -> ModuleType:
    name = "v6_planning_path_check_under_steward_test"
    spec = importlib.util.spec_from_file_location(name, _repo_root() / GUARD)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module  # the guard's dataclasses resolve their module by name
    spec.loader.exec_module(module)
    return module


def harness_paths(source: Path) -> list[str]:
    """Each ``<module>:<line>`` under *source* that names a harness skill path, but the one place."""
    guard = _guard()
    found: list[str] = []
    for path in sorted(source.rglob("*.py")):
        rel = path.relative_to(source).as_posix()
        if rel == THE_ONE_PLACE:
            continue
        found += [
            f"{rel}:{f.line}"
            for f in guard.python_findings(rel, path.read_text(encoding="utf-8"))
            if f.what == HARNESS_KIND
        ]
    return found


def test_no_steward_module_but_skill_tree_names_a_harness_skill_path() -> None:
    source = Path(pyforge.steward.__file__).resolve().parent
    assert harness_paths(source) == [], "take the skill root from pyforge.steward.skill_tree"


def test_the_one_place_names_the_real_tree() -> None:
    assert skill_tree.CANONICAL == Path(".agents/skills")
    assert harness_paths(Path(skill_tree.__file__).resolve().parent) == []


def test_fires_on_a_module_that_builds_a_harness_skill_path(tmp_path: Path) -> None:
    (tmp_path / "planted.py").write_text('ROOT = repo / ".claude" / "skills"\n', encoding="utf-8")
    (tmp_path / THE_ONE_PLACE).write_text('HARNESS = repo / ".devin" / "skills"\n', encoding="utf-8")
    assert harness_paths(tmp_path) == ["planted.py:1"]
