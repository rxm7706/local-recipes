"""Story 17.2: the herald portal reaches herald through ``PortalClient`` only.

The portal's home used to invoke ``herald deck status pyforge-herald``; that verb retired with the Claude Design
bridge on 2026-11-28 (spec-pyforge-herald CAP-4, herald Story 67.3), and steward Story 152.2 takes the call and its
``herald-deck-status`` section off the home. What stays true here before and after that story: the portal imports no
``pyforge.*`` and no raw HTTP client outside its deck-export projection, the deck-export refresh reaches herald through
``PortalClient``, the home is a chrome projection, and no herald portal test under ``src/platform`` imports ``pyforge``.
"""

from __future__ import annotations

import ast
from pathlib import Path

import pytest

# Story 52.1 (spec-pyforge-steward:CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree

STATION = "herald"
_HTTP_TOPLEVEL = frozenset({"httpx", "requests", "http.client"})


def _repo_root() -> Path:
    here = Path(__file__).resolve()
    for candidate in here.parents:
        if (candidate / "pixi.toml").is_file() and (
            candidate / "src" / "shared" / "packages" / "django-herald"
        ).is_dir():
            return candidate
    raise AssertionError("could not locate repo root")


def _portal_root(root: Path) -> Path:
    return root / "src" / "shared" / "packages" / "django-herald" / "src" / "django_herald_portal"


def _iter_py(tree: Path) -> list[Path]:
    return sorted(path for path in tree.rglob("*.py") if path.is_file())


def _raw_http_imports(tree: ast.AST) -> list[str]:
    found: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                top = alias.name.split(".")[0]
                if (
                    top in _HTTP_TOPLEVEL
                    or alias.name in _HTTP_TOPLEVEL
                    or alias.name.startswith("http.client")
                    or alias.name == "urllib.request"
                ):
                    found.append(f"import {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            module = node.module or ""
            top = module.split(".")[0]
            if (
                top in _HTTP_TOPLEVEL
                or module in _HTTP_TOPLEVEL
                or module.startswith(("urllib.request", "http.client"))
            ):
                found.append(f"from {module} import ...")
    return found


def _pyforge_imports(tree: ast.AST) -> list[str]:
    found: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            found.extend(
                f"import {alias.name}"
                for alias in node.names
                if alias.name == "pyforge" or alias.name.startswith("pyforge.")
            )
        elif isinstance(node, ast.ImportFrom):
            module = node.module or ""
            if module == "pyforge" or module.startswith("pyforge."):
                found.append(f"from {module} import ...")
    return found


# Story 29.2 (CAP-54): station API wiring may import ``pyforge.herald.*``; chrome home may not.
_PORTAL_PYFORGE_IMPORT_ALLOWED = frozenset(
    {
        "deck_export_routes.py",
        "deck_export_sync.py",
        "deck_twin_routes.py",
        "deck_viewer.py",
    }
)


def test_portal_uses_portal_client_invoke_only() -> None:
    root = _repo_root()
    refresh = (_portal_root(root) / "management" / "commands" / "refresh_deck_exports.py").read_text(encoding="utf-8")
    assert "client.invoke(" in refresh
    assert "PortalClient()" in refresh
    assert "deck_exports_json_runner" in refresh
    offenders: list[str] = []
    for path in _iter_py(_portal_root(root)):
        if path.name in _PORTAL_PYFORGE_IMPORT_ALLOWED:
            continue
        tree = ast.parse(path.read_text(encoding="utf-8"))
        offenders.extend(f"{path}: {hit}" for hit in _pyforge_imports(tree))
        offenders.extend(f"{path}: {hit}" for hit in _raw_http_imports(tree))
    assert offenders == []


def test_home_template_is_chrome_projection() -> None:
    root = _repo_root()
    html = (_portal_root(root) / "templates" / "herald_portal" / "home.html").read_text(encoding="utf-8")
    assert '{% extends "django_pyforge/base.html" %}' in html
    assert 'id="herald-body"' in html
    assert "<html" not in html.lower()


def test_the_portal_home_offers_no_retired_design_verb() -> None:
    """spec-pyforge-herald CAP-4: no portal view or template asks for a Design verb (``deck seed``, ``pull``,
    ``push`` or ``watch``); steward Story 152.2 takes ``deck status`` off the home."""
    root = _repo_root()
    portal = _portal_root(root)
    texts = [path.read_text(encoding="utf-8") for path in [*_iter_py(portal), *sorted(portal.rglob("*.html"))]]
    for verb in ("seed", "pull", "push", "watch"):
        assert not any(f'"deck", "{verb}"' in text or f"herald deck {verb}" in text for text in texts), verb


def test_the_herald_portal_platform_tests_do_not_import_pyforge() -> None:
    root = _repo_root()
    paths = sorted((root / "src" / "platform" / "tests").glob("test_herald_portal*.py"))
    assert paths, "expected at least one src/platform/tests/test_herald_portal*.py"
    for path in paths:
        tree = ast.parse(path.read_text(encoding="utf-8"))
        assert _pyforge_imports(tree) == [], path.name
