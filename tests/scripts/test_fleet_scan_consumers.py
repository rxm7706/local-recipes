"""``scripts/fleet_scan.py`` keeps every name its importers use (marshal Story 86.5).

The script's live importers are Doctor's chain-layers audit (``sources/board.py``, which loads it as ``gen``) and
every ``from fleet_scan import ...`` under ``scripts/`` and in scribe's tests. The names they reach are read from
their source here, not listed by hand, so a deletion that breaks one of them fails this test.

The script is loaded inline, because this directory runs in the ``pyforge-ci`` env, where ``pyforge.doctor`` is not
importable.
"""

from __future__ import annotations

import ast
import importlib.util
import sys
from pathlib import Path
from types import ModuleType

import pytest

_REPO_ROOT = Path(__file__).resolve().parents[2]
_SCAN = _REPO_ROOT / "scripts" / "fleet_scan.py"
_ROSTER = _REPO_ROOT / "docs" / "governance" / "guild-roster.json"
_PACKAGES = _REPO_ROOT / "src" / "shared" / "packages"
# The importer that holds the loaded script in a variable named `gen`.
_GEN_IMPORTER = _PACKAGES / "pyforge-doctor/src/pyforge/doctor/sources/board.py"
# Its names a checkout may lack: Doctor asks with `hasattr` before it points one at the tree it judges.
_ASKED_FIRST = "hasattr"

pytestmark = pytest.mark.skipif(
    not (_SCAN.is_file() and _ROSTER.is_file() and _GEN_IMPORTER.is_file()),
    reason="scripts/fleet_scan.py, its importers and docs/governance/guild-roster.json required",
)


def _load(monkeypatch: pytest.MonkeyPatch) -> ModuleType:
    name = "_fleet_scan_consumers"
    spec = importlib.util.spec_from_file_location(name, _SCAN)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    # The script prepends its own scripts/ dir to sys.path at import time.
    monkeypatch.setattr(sys, "path", list(sys.path))
    monkeypatch.setitem(sys.modules, name, module)
    spec.loader.exec_module(module)
    return module


def _asked(node: ast.AST) -> str | None:
    """The name of a ``getattr(gen, "<name>", ...)`` or ``hasattr(gen, "<name>")`` call, else None."""
    if (
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id in {"getattr", _ASKED_FIRST}
        and len(node.args) >= 2
        and isinstance(node.args[0], ast.Name)
        and node.args[0].id == "gen"
        and isinstance(node.args[1], ast.Constant)
        and isinstance(node.args[1].value, str)
    ):
        return node.args[1].value
    return None


def _gen_names(path: Path) -> set[str]:
    """Every ``gen.<name>`` in ``path`` that no ``getattr``/``hasattr`` asks for first."""
    tree = ast.parse(path.read_text(encoding="utf-8"))
    asked = {name for node in ast.walk(tree) if (name := _asked(node))}
    return {
        node.attr
        for node in ast.walk(tree)
        if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id == "gen"
    } - asked


def _imported_names() -> dict[str, set[str]]:
    """``{importer: names}`` for every ``from fleet_scan import ...`` under ``scripts/`` and in scribe's tests."""
    out: dict[str, set[str]] = {}
    for path in [*sorted((_REPO_ROOT / "scripts").glob("*.py")), *sorted((_PACKAGES / "pyforge-scribe/tests").rglob("*.py"))]:
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            if isinstance(node, ast.ImportFrom) and node.module == "fleet_scan":
                out.setdefault(path.name, set()).update(alias.name for alias in node.names)
    return out


def test_every_name_an_importer_reaches_exists(monkeypatch: pytest.MonkeyPatch) -> None:
    fs = _load(monkeypatch)
    used = {_GEN_IMPORTER.name: _gen_names(_GEN_IMPORTER)} | _imported_names()
    # The scan really found the importers' reach (an empty set would pass vacuously).
    assert {"scan_fleet", "_stage_globs", "_resolve", "_chain_audit_verdict"} <= used["board.py"]
    assert {"_memlog_entry_is_bookkeeping", "_parse_memlog_body"} <= used["test_spec_not_behind_memlog.py"]
    missing = {importer: sorted(n for n in names if not hasattr(fs, n)) for importer, names in used.items()}
    assert not any(missing.values()), missing
