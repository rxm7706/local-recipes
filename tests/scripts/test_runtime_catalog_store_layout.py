"""The platform's runtime catalog reads the BMAD v7 store the resolver lays (steward Story 165.11, STEWRD-CAP-197).

``src/platform/`` imports no ``pyforge.*`` (the import-linter contract in ``src/platform/pyproject.toml``), so
``platformapp/front_door/runtime_catalog.py`` holds the store's layout as data. This test is where that data meets
the one resolver: the testing kit builds a store whose every path comes from ``pyforge.core.planning_store``, the
fold's own archive folder name is read from ``scripts/bmad_v7_fold.py``, and the catalog must list what was built.
A change of the store's layout reds this test, never the console view in silence.

The module is loaded by its file path, so neither Django nor the platform's package is imported here.
"""

from __future__ import annotations

import ast
import importlib.util
import sys
from pathlib import Path
from types import ModuleType

# tests/scripts/conftest.py puts pyforge-core and the testing kit on sys.path
from pyforge.core import planning_store
from pyforge.testing_kit import ticket_store as kit

REPO_ROOT = Path(__file__).resolve().parents[2]
CATALOG = (
    REPO_ROOT / "src" / "platform" / "platformapp" / "front_door" / "runtime_catalog.py"
)
FOLD = REPO_ROOT / "scripts" / "bmad_v7_fold.py"


def _catalog() -> ModuleType:
    spec = importlib.util.spec_from_file_location("runtime_catalog_under_test", CATALOG)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules["runtime_catalog_under_test"] = module
    spec.loader.exec_module(module)
    return module


def _fold_constant(name: str) -> str:
    """A string constant of the fold script, read from its text (the script imports PyYAML; pyforge-ci has none)."""
    for node in ast.parse(FOLD.read_text(encoding="utf-8")).body:
        if isinstance(node, ast.Assign) and any(
            isinstance(t, ast.Name) and t.id == name for t in node.targets
        ):
            assert isinstance(node.value, ast.Constant) and isinstance(
                node.value.value, str
            )
            return node.value.value
    raise AssertionError(f"{FOLD.name} defines no {name}")


def test_each_initiative_folder_is_the_one_the_resolver_names(tmp_path: Path) -> None:
    catalog = _catalog()
    for name in planning_store.initiatives():
        assert catalog.initiative_dir(tmp_path, name) == planning_store.initiative_dir(
            tmp_path, name
        ), name


def test_the_catalog_lists_the_specs_ledgers_and_story_tickets_of_a_kit_built_store(
    tmp_path: Path,
) -> None:
    archive = _fold_constant("ARCHIVE")
    ledger = _fold_constant("DEFERRED")
    steward = kit.Initiative(
        "steward",
        epics=[
            kit.Epic(
                1,
                "The first epic",
                entries=[
                    kit.Entry(
                        1, "A story with a plan", story={}, plan=kit.Plan(status="done")
                    ),
                    kit.Entry(2, "A story with no plan", story={}),
                    kit.Entry(3, "A planned entry"),
                ],
            )
        ],
        deferred_work="# Deferred work\n",
        files={
            f"{archive}/specs/{name}/SPEC.md": "# Spec\n"
            for name in ("spec-pyforge-steward",)
        },
    )
    guild = kit.Initiative(
        "guild",
        files={
            f"{archive}/specs/{name}/SPEC.md": "# Spec\n"
            for name in ("spec-one-chain-per-station",)
        },
    )
    doctor = kit.Initiative(
        "doctor",
        epics=[
            kit.Epic(
                1, "Not steward's", entries=[kit.Entry(1, "A doctor story", story={})]
            )
        ],
        deferred_work="# Deferred work\n",
    )
    built = kit.build_store(tmp_path, [steward, guild, doctor])
    catalog = _catalog()

    assert catalog.catalog_entries("specs", tmp_path) == [
        "spec-one-chain-per-station",
        "spec-pyforge-steward",
    ]
    with_ledger = sorted(
        path.name for path in built.initiatives.values() if (path / ledger).is_file()
    )
    assert with_ledger == [
        planning_store.initiative_dir(tmp_path, s).name for s in ("doctor", "steward")
    ]
    assert catalog.catalog_entries("backlog", tmp_path) == with_ledger
    assert catalog.catalog_entries("open_work", tmp_path) == with_ledger
    written = [*built.story_files.items(), *built.plans.items()]
    stewards = [path for key, path in written if key.startswith("steward:")]
    assert len(stewards) == 3
    assert catalog.catalog_entries("story_specs", tmp_path) == sorted(
        path.stem for path in stewards
    )
