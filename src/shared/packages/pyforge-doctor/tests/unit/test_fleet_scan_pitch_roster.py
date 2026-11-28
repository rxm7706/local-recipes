"""``scripts/fleet_scan.py::scan_pitch`` must never score a documented
non-pipeline presentation twin against the 6-artifact deck-family standard,
must not ask for the retired Design-wrapped infographic head, and must never
read a deck under ``archive/presentations/``.

Regression for Story 23.2 (spec-design-sync-loop CAP-2): local twins that do
not follow the deck-family build pipeline (per each one's own README) made
``scan_pitch()`` walk into them and report a permanent, meaningless partial
score -- exactly the problem ``_NOT_A_DECK`` was introduced to prevent for
``presentations/_design-systems/``. Two twins are left in the list:
``_design-systems`` (a library home) and ``llm-knowledge-bases`` (a local twin
with no build pipeline). ``six-quarter-roadmap`` left it with its deck, retired
to ``archive/presentations/`` by herald Epic 67; ``scan_pitch()`` reads
``presentations/`` only, so a retired deck needs no name in the code
(marshal Story 132.1, ``spec-pyforge-marshal`` CAP-60).

The first two cases load the real ``scripts/fleet_scan.py`` the same way
``test_fleet_scan_currency_feeds.py`` does and run ``scan_pitch()`` against
this repo's real, tracked ``presentations/`` tree. The rest repoint
``REPO_ROOT`` at a synthetic tree (as the conda-forge-expert
``test_dashboard_resolve_project.py`` does), so they hold on a tree that still
carries the heads and on one that no longer does.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from pyforge.doctor.sources import board

try:
    _REPO_ROOT: Path | None = Path(__file__).resolve().parents[6]
except IndexError:
    _REPO_ROOT = None
_SCAN = (_REPO_ROOT / "scripts" / "fleet_scan.py") if _REPO_ROOT else None

pytestmark = [
    pytest.mark.live_tree,
    pytest.mark.skipif(not (_SCAN and _SCAN.is_file()), reason="scripts/fleet_scan.py required"),
]


@pytest.fixture(scope="module")
def fleet_scan():
    assert _SCAN is not None
    return board._load_foreign_module(_SCAN, "_fleet_scan_pitch_roster")


# A library home and a local twin with no build pipeline; a retired deck is not a twin
# (it left presentations/, so the scan never sees it).
_NON_PIPELINE_TWINS = frozenset({"_design-systems", "llm-knowledge-bases"})


def test_not_a_deck_covers_every_documented_non_pipeline_twin(fleet_scan) -> None:
    assert _NON_PIPELINE_TWINS <= fleet_scan._NOT_A_DECK


def test_scan_pitch_never_scores_a_non_pipeline_twin(fleet_scan) -> None:
    slugs = {card["slug"] for card in fleet_scan.scan_pitch()}
    assert slugs.isdisjoint(_NON_PIPELINE_TWINS)


# ---- synthetic tree: the infographic is the deck plus its poster, never the head ----

_NAME = "Demo"


def _touch(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("", encoding="utf-8")


def _make_deck(
    root: Path,
    slug: str,
    *,
    base: str = "presentations",
    head: bool = False,
    infographic_deck: bool = True,
    poster: bool = True,
) -> None:
    """A full six-artifact deck under ``<root>/<base>/<slug>/``; flags drop or add the infographic files."""
    deck = root / base / slug
    project = deck / "project"
    _touch(project / f"{_NAME}.dc.html")
    _touch(project / f"{_NAME} - Executive Summary.dc.html")
    if infographic_deck:
        _touch(project / f"{_NAME} - Infographic Deck.dc.html")
    if poster:
        _touch(project / f"{_NAME} Infographic standalone.html")
    if head:
        _touch(project / f"{_NAME} - Infographic.dc.html")
    for n in ("a", "b", "c"):
        _touch(deck / "src" / "marp" / f"{n}.md")
    _touch(deck / "src" / "marp" / "demo-standalone.html")
    _touch(deck / "src" / "pptx" / "demo-2026-11-28.pptx")
    _touch(deck / "src" / "pptx" / "demo-2026-11-27.pptx")


@pytest.fixture
def tree(fleet_scan, tmp_path, monkeypatch):
    """An empty synthetic repo (``presentations/`` present) that ``scan_pitch()`` reads."""
    (tmp_path / "presentations").mkdir()
    monkeypatch.setattr(fleet_scan, "REPO_ROOT", tmp_path)
    return tmp_path


def _cards(fleet_scan) -> dict[str, dict]:
    return {card["slug"]: card for card in fleet_scan.scan_pitch()}


def test_a_deck_with_no_head_scores_six_of_six(fleet_scan, tree) -> None:
    _make_deck(tree, "headless")
    card = _cards(fleet_scan)["headless"]
    assert card["have"]["infographic"] is True
    assert card["n"] == card["of"] == 6


def test_a_deck_still_carrying_a_head_scores_the_same(fleet_scan, tree) -> None:
    _make_deck(tree, "headless")
    _make_deck(tree, "headed", head=True)
    cards = _cards(fleet_scan)
    assert cards["headed"]["have"] == cards["headless"]["have"]
    assert cards["headed"]["n"] == cards["headed"]["of"] == 6


@pytest.mark.parametrize(
    "missing",
    [{"infographic_deck": False}, {"poster": False}],
    ids=["no-infographic-deck", "no-poster"],
)
def test_a_head_alone_does_not_make_the_infographic(fleet_scan, tree, missing) -> None:
    _make_deck(tree, "partial", head=True, **missing)
    card = _cards(fleet_scan)["partial"]
    assert card["have"]["infographic"] is False
    assert card["n"] == 5


def test_a_deck_under_archive_presentations_is_never_a_card(fleet_scan, tree) -> None:
    _make_deck(tree, "live")
    _make_deck(tree, "retired", base="archive/presentations")
    slugs = set(_cards(fleet_scan))
    assert "live" in slugs
    assert "retired" not in slugs


def test_a_non_pipeline_twin_in_a_synthetic_tree_is_never_a_card(fleet_scan, tree) -> None:
    _make_deck(tree, "live")
    for twin in _NON_PIPELINE_TWINS:
        _make_deck(tree, twin)
    slugs = set(_cards(fleet_scan))
    assert slugs == {"live"}
