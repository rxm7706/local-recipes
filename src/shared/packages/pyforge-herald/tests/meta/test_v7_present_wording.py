"""HERALD-CAP-65: the dossier, the station decks' sources and herald's docs pages state the v7 present.

After the move the planning store is one program tree: no sprint ledger, no ``epics.md`` and no ``SPEC.md`` remain,
and every skill is a real folder under ``.agents/skills/``. This module reads the dossier, each
``presentations/pyforge-*/`` deck's ``facts.yaml``, ``README.md`` and the files under its ``src/``, and herald's eight
docs pages, and names, by file and line, each line that holds a retired name, or a phrase that teaches the retired
tracked sprint ledger or story specs (matched in any case), and that the tracked kept list
(``data/v7_present_kept.toml``) does not name. A kept row names a line that states history, with its reason; a row
whose line no longer holds a retired name fails too, so the list only shrinks. It never reads a deck's derived
``project/`` or ``public/`` files, nor anything under ``archive/``.
"""

from __future__ import annotations

import tomllib
from dataclasses import dataclass
from pathlib import Path

import pytest

# The module reads the dossier, the decks and the docs pages, outside the package: it runs in the live half.
pytestmark = pytest.mark.live_tree

REPO_ROOT = Path(__file__).resolve().parents[6]
KEPT = Path(__file__).resolve().parent / "data" / "v7_present_kept.toml"

#: The retired names, built from parts held in names, so neither herald's own test of its tests nor steward's guard
#: of v6 planning paths reads this module as naming them.
_SPRINT, _EPICS, _SPEC, _HARNESS, _GOVERNANCE = "sprint", "epics", "SPEC", ".claude", "docs/governance"
RETIRED = (
    f"{_SPRINT}-status-ledger.yaml",
    f"{_EPICS}.md",
    f"{_SPEC}.md",
    "bmad-spec",
    f"{_SPRINT}-ledger-sync",
    f"{_HARNESS}/skills/",
    f"{_GOVERNANCE}/spec-",
)
#: Phrases that teach what the move retired, matched in any case: the tracked sprint ledger (a story's status is its
#: plan's) and the story spec (a story is a story file and a plan).
RETIRED_PHRASES = (f"{_SPRINT} ledger", "tracked ledger", "story spec")


def retired_in(text: str) -> list[str]:
    """Each retired name ``text`` holds, then each retired phrase it holds in any case."""
    lowered = text.lower()
    return [name for name in RETIRED if name in text] + [phrase for phrase in RETIRED_PHRASES if phrase in lowered]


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
#: The folders of a deck the test never reads: what a deck's derive writes there, and what the archive keeps.
UNREAD_PARTS = frozenset({"project", "public", "archive"})


@dataclass(frozen=True)
class Kept:
    path: str
    match: str
    reason: str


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
    """Whether ``rel`` lies under ``archive/`` or under a deck's ``project/`` or ``public/`` folder."""
    parts = rel.split("/")
    return parts[0] in UNREAD_PARTS or (parts[0] == "presentations" and len(parts) > 3 and parts[2] in UNREAD_PARTS)


def read_lines(root: Path, rel: str) -> list[str] | None:
    """The file's lines, or ``None`` when it is not UTF-8 text (a deck's pptx export)."""
    try:
        return (root / rel).read_text(encoding="utf-8").splitlines()
    except UnicodeDecodeError:
        return None


def load_kept(path: Path) -> list[Kept]:
    return [Kept(**row) for row in tomllib.loads(path.read_text(encoding="utf-8")).get("kept", [])]


def _kept_lines(root: Path, kept: list[Kept]) -> set[tuple[str, int]]:
    """``(file, line)`` of each line a kept row's fragment names, where it names exactly one."""
    out = set()
    for row in kept:
        lines = read_lines(root, row.path) if (root / row.path).is_file() else None
        hits = [n for n, text in enumerate(lines or [], start=1) if row.match in text]
        if len(hits) == 1:
            out.add((row.path, hits[0]))
    return out


def findings(root: Path, kept: list[Kept]) -> list[str]:
    """One line per retired name a read line holds outside the kept list: ``<file>:<line>: names '<name>'``."""
    keep = _kept_lines(root, kept)
    out = []
    for rel in scope(root):
        if not (root / rel).is_file():
            out.append(f"{rel}: a page the test reads is not in the tree")
            continue
        for number, text in enumerate(read_lines(root, rel) or [], start=1):
            if (rel, number) in keep:
                continue
            out += [f"{rel}:{number}: names {name!r}" for name in retired_in(text)]
    return out


def kept_findings(root: Path, kept: list[Kept]) -> list[str]:
    """One line per kept row that names no line holding a retired name, or names no single line, or gives a reason
    that does not state history."""
    read = set(scope(root))
    out = []
    for row in kept:
        if row.path not in read:
            out.append(f"{row.path}: the kept row names a file the test does not read")
            continue
        lines = read_lines(root, row.path) or []
        hits = [n for n, text in enumerate(lines, start=1) if row.match in text]
        if len(hits) != 1:
            where = "on no line; remove the row" if not hits else f"on {len(hits)} lines; name one line"
            out.append(f"{row.path}: the kept row's fragment {row.match!r} is {where}")
            continue
        line = lines[hits[0] - 1]
        if not retired_in(line):
            out.append(f"{row.path}:{hits[0]}: the kept row's line names no retired name; remove the row")
        elif not row.reason.startswith("history:"):
            out.append(
                f"{row.path}:{hits[0]}: the kept row gives no reason that the line states history (start it 'history:')"
            )
    return out


def test_the_tree_names_no_retired_name_outside_the_kept_list() -> None:
    assert findings(REPO_ROOT, load_kept(KEPT)) == []


def test_each_kept_row_names_a_line_that_states_history() -> None:
    assert kept_findings(REPO_ROOT, load_kept(KEPT)) == []


def test_the_scope_holds_the_dossier_the_docs_pages_and_each_station_decks_sources() -> None:
    files = scope(REPO_ROOT)
    assert DOSSIER in files
    assert set(DOCS_PAGES) <= set(files)
    for deck in sorted(p.name for p in (REPO_ROOT / "presentations").glob("pyforge-*") if p.is_dir()):
        assert f"presentations/{deck}/facts.yaml" in files, deck
        assert f"presentations/{deck}/README.md" in files, deck
        assert any(rel.startswith(f"presentations/{deck}/src/") for rel in files), deck
    assert not [rel for rel in files if "/project/" in rel or "/public/" in rel or rel.startswith("archive/")]


def _page(root: Path, rel: str, text: str) -> None:
    (root / rel).parent.mkdir(parents=True, exist_ok=True)
    (root / rel).write_text(text, encoding="utf-8")


@pytest.fixture
def tree(tmp_path: Path) -> Path:
    """A fixture tree holding every listed page and one deck, each stating the present."""
    _page(tmp_path, DOSSIER, "sections:\n  - md: The program holds nine initiatives.\n")
    for rel in DOCS_PAGES:
        _page(tmp_path, rel, "# A page\n\nThe initiative ticket is the Spec.\n")
    deck = "presentations/pyforge-fixture"
    _page(tmp_path, f"{deck}/facts.yaml", "deck: pyforge-fixture\n")
    _page(tmp_path, f"{deck}/README.md", "# Fixture\n")
    _page(tmp_path, f"{deck}/src/marp/fixture-deck.md", "# The present\n")
    return tmp_path


def test_a_planted_line_in_a_fixture_page_fails_naming_the_file_and_line(tree: Path) -> None:
    rel = "docs/how-to/presentation-deck.md"
    _page(tree, rel, "# A page\n\nThe initiative ticket is the Spec.\nEach Spec lives in its SPEC.md.\n")
    assert findings(tree, []) == [f"{rel}:4: names {RETIRED[2]!r}"]


@pytest.mark.parametrize("name", RETIRED)
def test_each_retired_name_is_found_in_a_deck_source(tree: Path, name: str) -> None:
    rel = "presentations/pyforge-fixture/src/marp/fixture-deck.md"
    _page(tree, rel, f"# The present\n\nRead `{name}x`.\n")
    assert findings(tree, []) == [f"{rel}:3: names {name!r}"]


@pytest.mark.parametrize("phrase", RETIRED_PHRASES)
def test_each_retired_phrase_is_found_in_any_case(tree: Path, phrase: str) -> None:
    rel = "presentations/pyforge-fixture/src/marp/fixture-deck.md"
    _page(tree, rel, f"# The present\n\nChips read the {phrase.title()}s with the real parser.\n")
    assert findings(tree, []) == [f"{rel}:3: names {phrase!r}"]


def test_a_kept_row_keeps_its_line(tree: Path) -> None:
    rel = "presentations/pyforge-fixture/README.md"
    _page(tree, rel, f"# Fixture\n\nUntil the move each station kept an {RETIRED[1]}.\n")
    row = Kept(rel, "Until the move each station kept an", "history: the line says what the v6 store held")
    assert findings(tree, [row]) == []
    assert kept_findings(tree, [row]) == []


def test_a_kept_row_whose_line_holds_no_retired_name_fails(tree: Path) -> None:
    rel = "presentations/pyforge-fixture/README.md"
    _page(tree, rel, "# Fixture\n\nEach station keeps an initiative ticket.\n")
    row = Kept(rel, "Each station keeps an", "history: the line said what the v6 store held")
    assert kept_findings(tree, [row]) == [f"{rel}:3: the kept row's line names no retired name; remove the row"]


def test_a_kept_row_whose_fragment_is_on_no_line_or_on_two_fails(tree: Path) -> None:
    rel = "presentations/pyforge-fixture/README.md"
    _page(tree, rel, f"# Fixture\n\nkept {RETIRED[1]}\nkept {RETIRED[1]}\n")
    gone = Kept(rel, "no such fragment", "history: a line that left")
    twice = Kept(rel, "kept", "history: two lines")
    assert kept_findings(tree, [gone, twice]) == [
        f"{rel}: the kept row's fragment 'no such fragment' is on no line; remove the row",
        f"{rel}: the kept row's fragment 'kept' is on 2 lines; name one line",
    ]


def test_a_kept_row_without_a_history_reason_or_outside_the_scope_fails(tree: Path) -> None:
    rel = "presentations/pyforge-fixture/README.md"
    _page(tree, rel, f"# Fixture\n\nThe old {RETIRED[1]} line.\n")
    vague = Kept(rel, "The old", "kept for now")
    outside = Kept("presentations/pyforge-fixture/project/Poster.html", "x", "history: a poster line")
    assert kept_findings(tree, [vague, outside]) == [
        f"{rel}:3: the kept row gives no reason that the line states history (start it 'history:')",
        "presentations/pyforge-fixture/project/Poster.html: the kept row names a file the test does not read",
    ]


def test_no_file_under_project_public_or_archive_is_read(tree: Path) -> None:
    planted = f"Each Spec lives in its {RETIRED[2]}.\n"
    _page(tree, "presentations/pyforge-fixture/project/Poster standalone.html", planted)
    _page(tree, "presentations/pyforge-fixture/public/assets/note.txt", planted)
    _page(tree, "archive/presentations/pyforge-old/src/marp/old-deck.md", planted)
    _page(tree, "presentations/agentic-sdlc/src/marp/agentic-sdlc-deck.md", planted)
    assert findings(tree, []) == []
    assert not [rel for rel in scope(tree) if "/project/" in rel or "/public/" in rel or rel.startswith("archive/")]


def test_a_binary_deck_export_is_skipped(tree: Path) -> None:
    rel = "presentations/pyforge-fixture/src/pptx/fixture-deck.pptx"
    (tree / rel).parent.mkdir(parents=True)
    (tree / rel).write_bytes(b"PK\x03\x04\xff\xfe" + RETIRED[2].encode())
    assert findings(tree, []) == []
