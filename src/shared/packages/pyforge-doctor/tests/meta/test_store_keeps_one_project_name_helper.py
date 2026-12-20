"""Doctor Story 83.17 (DOCTOR-CAP-104): the store adapter keeps one project-name helper.

``sources/store.py`` named an initiative's project in three functions that agreed on the nine initiatives and differed
on a name that is none: one validated nothing, two raised ``PlanningStoreError``. A source could take the spelling that
validates its argument, or the one that does not, by chance. ``store.project_slug`` is the one kept (the most callers;
it now raises for a name no initiative has), and the two it absorbed are gone. This guard reads every module of
Doctor's package and of its tests, and fails on an identifier, an imported name, a definition or a string constant that
is a removed name, naming file and line. It reads nothing outside the package, so it runs in the package half; the
callers outside it (``scripts/deferred_work_baseline.py``, ``tests/scripts/test_detectors_blocking_steps.py``) are
held by the Story's ``grep -rnw`` check.

The removed names are spelled here in parts, so that ``grep -rnw`` for either over ``src/``, ``scripts/`` and
``tests/`` (the Story's check) finds no line, this file included.
"""

from __future__ import annotations

import ast
from collections.abc import Iterable
from pathlib import Path

import pytest

import pyforge.doctor
from pyforge.doctor.sources import store

KEPT = "project_slug"
REMOVED = frozenset("_".join(parts) for parts in (("initiative", "project"), ("deferred", "work", "project")))

_PACKAGE_FILE = pyforge.doctor.__file__
if _PACKAGE_FILE is None:
    raise ValueError("installed package has no __file__")
PACKAGE_DIR = Path(_PACKAGE_FILE).resolve().parent
TESTS_DIR = Path(__file__).resolve().parents[1]


def _names(node: ast.AST) -> Iterable[str]:
    if isinstance(node, ast.Attribute):
        yield node.attr
    elif isinstance(node, ast.Name):
        yield node.id
    elif isinstance(node, ast.alias):
        yield node.name.rpartition(".")[2]
        if node.asname:
            yield node.asname
    elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
        yield node.name
    elif isinstance(node, ast.Constant) and isinstance(node.value, str):
        yield node.value


def offenders(paths: Iterable[Path], root: Path) -> list[str]:
    """``<file>:<line>: <name>`` for each use of a removed name in ``paths``, the file relative to ``root``."""
    found: list[str] = []
    for path in sorted(paths):
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        for node in ast.walk(tree):
            for name in _names(node):
                if name in REMOVED:
                    line = getattr(node, "lineno", 0)
                    found.append(
                        f"{path.relative_to(root).as_posix()}:{line}: names the removed store helper {name}; "
                        f"call store.{KEPT}"
                    )
    return found


def test_the_kept_helper_is_there_and_the_removed_ones_are_not() -> None:
    assert callable(getattr(store, KEPT))
    assert not [name for name in REMOVED if hasattr(store, name)]


def test_no_module_of_doctors_package_or_its_tests_names_a_removed_helper() -> None:
    modules = [*PACKAGE_DIR.rglob("*.py"), *TESTS_DIR.rglob("*.py")]
    assert offenders(modules, PACKAGE_DIR.parents[2]) == []


@pytest.mark.parametrize("removed", sorted(REMOVED))
def test_a_planted_caller_of_a_removed_name_fails_naming_file_and_line(tmp_path: Path, removed: str) -> None:
    planted = tmp_path / "sources" / "planted.py"
    planted.parent.mkdir()
    planted.write_text(
        f"from pyforge.doctor.sources import store\n\n\ndef project(name):\n    return store.{removed}(name)\n",
        encoding="utf-8",
    )

    assert offenders([planted], tmp_path) == [
        f"sources/planted.py:5: names the removed store helper {removed}; call store.{KEPT}"
    ]

    planted.write_text(planted.read_text(encoding="utf-8").replace(removed, KEPT), encoding="utf-8")
    assert offenders([planted], tmp_path) == []


def test_an_import_or_a_patched_name_is_a_use_too(tmp_path: Path) -> None:
    removed = sorted(REMOVED)[0]
    planted = tmp_path / "planted.py"
    planted.write_text(
        f"from pyforge.doctor.sources.store import {removed}\n\n\ndef patch(monkeypatch, s):\n"
        f'    monkeypatch.setattr(s, "{removed}", len)\n',
        encoding="utf-8",
    )

    assert [line.split(":")[1] for line in offenders([planted], tmp_path)] == ["1", "5"]


def test_a_definition_of_a_removed_name_is_a_use_too(tmp_path: Path) -> None:
    """A function, a coroutine or a class that takes a removed name back is named by its line."""
    first, second = sorted(REMOVED)
    planted = tmp_path / "planted.py"
    planted.write_text(
        f"def {first}(name):\n    return name\n\n\nasync def {second}(name):\n    return name\n\n\n"
        f"class {first.title().replace('_', '')}:\n    pass\n\n\nclass {second}:\n    pass\n",
        encoding="utf-8",
    )

    assert [line.split(":")[1] for line in offenders([planted], tmp_path)] == ["1", "5", "13"]
