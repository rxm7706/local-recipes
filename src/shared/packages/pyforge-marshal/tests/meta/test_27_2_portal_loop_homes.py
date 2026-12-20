"""Story 27.2: station-owned gates for the marshal portal loop-home list."""

from __future__ import annotations

import ast
import importlib.util
import sys
from pathlib import Path

import pytest
from pyforge.testing_kit import changed_paths_since, pyforge_import_offenders

# Story 116.2 (MARSHL-CAP-305): this module reads the repository outside this package, so it runs in
# the live-tree half; it finds the repository root when a test runs, never at import, so the module imports off
# the tree (the package half collects it before the marker deselects it).
pytestmark = pytest.mark.live_tree

_HTTP_TOPLEVEL = frozenset({"httpx", "requests", "http.client"})
_INGEST_MARKERS = ("supervisor ingest", "bmad-loop ingest")

_ADDED_TEXT_PATH = Path(__file__).resolve().parents[1] / "_support" / "branch_added_text.py"
_ADDED_TEXT_MODULE = "pyforge_marshal_tests_support_branch_added_text"


def _added_text_since(root: Path) -> dict[str, str]:
    """The text the branch adds to each path, a moved file followed (``tests/_support/branch_added_text.py``).

    ``tests/_support`` is not a package on ``sys.path``; load the module by path, once per process."""
    module = sys.modules.get(_ADDED_TEXT_MODULE)
    if module is None:
        spec = importlib.util.spec_from_file_location(_ADDED_TEXT_MODULE, _ADDED_TEXT_PATH)
        assert spec is not None and spec.loader is not None, f"cannot load {_ADDED_TEXT_PATH}"
        module = importlib.util.module_from_spec(spec)
        sys.modules[_ADDED_TEXT_MODULE] = module
        spec.loader.exec_module(module)
    return module.added_text_since(root)


def _repo_root() -> Path:
    here = Path(__file__).resolve()
    for candidate in here.parents:
        if (candidate / "pixi.toml").is_file() and (candidate / ".agents" / "skills").is_dir():
            return candidate
    raise AssertionError("could not locate repo root (pixi.toml + .agents/skills)")


def _portal_tree(root: Path) -> Path:
    return root / "src" / "shared" / "packages" / "django-marshal" / "src" / "django_marshal_portal"


def _iter_py(tree: Path) -> list[Path]:
    return sorted(path for path in tree.rglob("*.py") if path.is_file())


def test_marshal_portal_lists_via_portal_client_only():
    views = _portal_tree(_repo_root()) / "views.py"
    text = views.read_text(encoding="utf-8")
    assert "from django_pyforge.assertion.client import PortalClient" in text
    assert "PortalClient().list_loop_homes()" in text
    assert "urllib.request" not in text
    assert "httpx" not in text
    assert "requests" not in text


def test_marshal_portal_does_not_import_pyforge_or_raw_http():
    offenders: list[str] = []
    for path in _iter_py(_portal_tree(_repo_root())):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    top = alias.name.split(".")[0]
                    if (
                        top in _HTTP_TOPLEVEL
                        or alias.name.startswith("http.client")
                        or alias.name == "urllib.request"
                        or alias.name == "pyforge"
                        or alias.name.startswith("pyforge.")
                    ):
                        offenders.append(f"{path}: import {alias.name}")
            elif isinstance(node, ast.ImportFrom):
                module = node.module or ""
                top = module.split(".")[0]
                if top in _HTTP_TOPLEVEL or top == "pyforge" or module.startswith(("urllib.request", "http.client")):
                    offenders.append(f"{path}: from {module}")
    assert offenders == []


def test_marshal_portal_does_not_copy_chrome():
    home = _portal_tree(_repo_root()) / "templates" / "marshal_portal" / "home.html"
    text = home.read_text(encoding="utf-8")
    assert '{% extends "django_pyforge/base.html" %}' in text
    assert 'id="pyforge-chrome"' not in text
    assert "django_pyforge/switcher.html" not in text


def test_diff_does_not_add_bmad_loop_ingest():
    """The diff adds no ingest text. A file the branch only moved (the v7 conversion moved the planning documents)
    adds none of the text it had, so the markers are looked for in the lines the diff adds (green-fix g7)."""
    root = _repo_root()
    changed = changed_paths_since(root)
    added = _added_text_since(root)
    offenders: list[str] = []
    for rel in changed:
        path = root / rel
        if not path.is_file() or path.suffix not in {".py", ".md"}:
            continue
        if "test_" in rel:
            continue
        text = path.read_text(encoding="utf-8")
        lowered = text.lower()
        prohibits = "do not implement" in lowered or "never" in lowered or "no bmad-loop ingest" in lowered
        if any(marker in added.get(rel, "") for marker in _INGEST_MARKERS) and not prohibits:
            offenders.append(rel)
        if rel.endswith(".py") and "supervisor" in rel and "src/platform" in rel:
            offenders.append(rel)
    assert not offenders, f"bmad-loop ingest appeared: {offenders}"


def test_src_platform_diff_has_no_pyforge_import():
    root = _repo_root()
    changed = changed_paths_since(root, pathspec="src/platform")
    assert not pyforge_import_offenders(changed, root)
