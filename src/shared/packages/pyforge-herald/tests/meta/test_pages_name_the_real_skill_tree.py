"""HERALD-CAP-65: the dossier, the station decks' sources and herald's docs pages name a skill where it is.

Every skill is a real folder under ``.agents/skills/`` (operator ruling 2026-12-07 (bd), "One real tree for
everything"); a harness folder holds links to it. This module reads the dossier, each ``presentations/pyforge-*/``
deck's ``facts.yaml``, ``README.md`` and the files under its ``src/``, and herald's eight docs pages, and names, by
file and line, each line that names a path under the harness folder. It never reads a deck's derived ``project/`` or
``public/`` files.
"""

from __future__ import annotations

from pathlib import Path

import pytest

# The module reads the dossier, the decks and the docs pages, outside the package: it runs in the live half.
pytestmark = pytest.mark.live_tree

REPO_ROOT = Path(__file__).resolve().parents[6]

#: The harness folder's skills, built from parts held in names, so herald's own test of its tests does not read this
#: module as naming a path below it.
_HARNESS = ".claude"
HARNESS_PATH = f"{_HARNESS}/skills/"

DOSSIER = "docs-site/src/content/dossier/dossier.yml"
#: Herald's docs pages the Story lists.
DOCS_PAGES = (
    "docs/how-to/presentation-deck.md",
    "docs/how-to/troubleshoot-herald-moments.md",
    "docs/reference/herald-web-dashboard.md",
    "docs/reference/herald-webhook-endpoint.md",
    "docs/explanation/herald-four-moments.md",
    "docs/how-to/run-herald-live-backend-locally.md",
    "docs/how-to/record-progress-claims-and-notices-with-herald.md",
    "docs/how-to/deploy-the-docs-site-to-github-enterprise-pages.md",
)
#: The folders of a deck the test never reads: what a deck's derive writes there.
UNREAD_PARTS = frozenset({"project", "public"})


def scope(root: Path) -> list[str]:
    """The files the test reads, relative to ``root``: the dossier, the docs pages, and each station deck's
    ``facts.yaml``, ``README.md`` and every file under its ``src/``."""
    files = [DOSSIER, *DOCS_PAGES]
    for deck in sorted((root / "presentations").glob("pyforge-*")):
        if not deck.is_dir():
            continue
        files += [
            f"presentations/{deck.name}/{name}" for name in ("facts.yaml", "README.md") if (deck / name).is_file()
        ]
        files += sorted(p.relative_to(root).as_posix() for p in (deck / "src").rglob("*") if p.is_file())
    return [rel for rel in files if not _unread(rel)]


def _unread(rel: str) -> bool:
    """Whether ``rel`` lies under a deck's ``project/`` or ``public/`` folder."""
    parts = rel.split("/")
    return parts[0] == "presentations" and len(parts) > 3 and parts[2] in UNREAD_PARTS


def read_lines(root: Path, rel: str) -> list[str] | None:
    """The file's lines, or ``None`` when it is not UTF-8 text (a deck's pptx export)."""
    try:
        return (root / rel).read_text(encoding="utf-8").splitlines()
    except UnicodeDecodeError:
        return None


def findings(root: Path) -> list[str]:
    """One line per read line that names a path under the harness folder: ``<file>:<line>: names '<path>'``."""
    out = []
    for rel in scope(root):
        if not (root / rel).is_file():
            out.append(f"{rel}: a page the test reads is not in the tree")
            continue
        for number, text in enumerate(read_lines(root, rel) or [], start=1):
            if HARNESS_PATH in text:
                out.append(f"{rel}:{number}: names {HARNESS_PATH!r}")
    return out


def test_the_tree_names_no_skill_under_the_harness_folder() -> None:
    assert findings(REPO_ROOT) == []


def test_the_scope_holds_the_dossier_the_docs_pages_and_each_station_decks_sources() -> None:
    files = scope(REPO_ROOT)
    assert DOSSIER in files
    assert set(DOCS_PAGES) <= set(files)
    for deck in sorted(p.name for p in (REPO_ROOT / "presentations").glob("pyforge-*") if p.is_dir()):
        assert f"presentations/{deck}/facts.yaml" in files, deck
        assert f"presentations/{deck}/README.md" in files, deck
        assert any(rel.startswith(f"presentations/{deck}/src/") for rel in files), deck
    assert not [rel for rel in files if "/project/" in rel or "/public/" in rel]


def _page(root: Path, rel: str, text: str) -> None:
    (root / rel).parent.mkdir(parents=True, exist_ok=True)
    (root / rel).write_text(text, encoding="utf-8")


@pytest.fixture
def tree(tmp_path: Path) -> Path:
    """A fixture tree holding every listed page and one deck, each naming the real skill tree."""
    _page(tmp_path, DOSSIER, "sections:\n  - md: The program holds nine initiatives.\n")
    for rel in DOCS_PAGES:
        _page(tmp_path, rel, "# A page\n\nRead `.agents/skills/pyforge-herald/`.\n")
    deck = "presentations/pyforge-fixture"
    _page(tmp_path, f"{deck}/facts.yaml", "deck: pyforge-fixture\n")
    _page(tmp_path, f"{deck}/README.md", "# Fixture\n")
    _page(tmp_path, f"{deck}/src/marp/fixture-deck.md", "# The present\n")
    return tmp_path


@pytest.mark.parametrize(
    "rel", ["docs/how-to/presentation-deck.md", "presentations/pyforge-fixture/src/marp/fixture-deck.md"]
)
def test_a_planted_line_fails_naming_the_file_and_line(tree: Path, rel: str) -> None:
    assert findings(tree) == []
    _page(tree, rel, f"# A page\n\nRead `{HARNESS_PATH}pyforge-herald/`.\n")
    assert findings(tree) == [f"{rel}:3: names {HARNESS_PATH!r}"]


def test_no_file_under_project_or_public_is_read(tree: Path) -> None:
    planted = f"Each skill lives in {HARNESS_PATH}.\n"
    _page(tree, "presentations/pyforge-fixture/project/Poster standalone.html", planted)
    _page(tree, "presentations/pyforge-fixture/public/assets/note.txt", planted)
    _page(tree, "presentations/agentic-sdlc/src/marp/agentic-sdlc-deck.md", planted)
    assert findings(tree) == []


def test_a_binary_deck_export_is_skipped(tree: Path) -> None:
    rel = "presentations/pyforge-fixture/src/pptx/fixture-deck.pptx"
    (tree / rel).parent.mkdir(parents=True)
    (tree / rel).write_bytes(b"PK\x03\x04\xff\xfe" + HARNESS_PATH.encode())
    assert findings(tree) == []
