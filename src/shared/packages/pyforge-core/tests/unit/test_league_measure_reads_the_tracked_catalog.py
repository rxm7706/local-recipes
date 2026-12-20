"""Story 62.3 — the tracked measure catalog allows an ``on`` cite (spec-build-league-scorecard CAP-3).

Moved from ``test_league_measure.py`` with their names unchanged (Story 117.1,
CORE-CAP-14): both read steward's tracked ``measure-catalog.md``,
outside this package, so they run in the core suite's live-tree half. The root
comes from this file's own location, never ``Path.cwd()``, and the catalog is
read through its literal path, so steward's station-tests trigger map derives
the read; ``test_cite_on_allowed`` hands the root to ``validate_measure_cite``.
The module stays under ``tests/unit`` so the pip-install lane, which runs
``tests/unit`` whole, keeps running it.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from pyforge.core.league_measure import (
    MEASURE_CATALOG_RELATIVE,
    MeasureCiteVerdict,
    parse_measure_catalog,
    validate_measure_cite,
)

pytestmark = pytest.mark.live_tree

# tests/unit -> tests -> pyforge-core -> packages -> shared -> src -> repo root. A bare copy of the package can sit
# shallower than that; the module still imports (it holds path constants only) and its tests are live_tree.
try:
    REPO_ROOT: Path | None = Path(__file__).resolve().parents[6]
except IndexError:
    REPO_ROOT = None


def test_cite_on_allowed() -> None:
    verdict = validate_measure_cite("warden-verdict", repo_root=REPO_ROOT)
    assert verdict == MeasureCiteVerdict(allowed=True, measure_id="warden-verdict", state="on", reason=None)


def test_live_repo_catalog_has_eight_on_rows() -> None:
    catalog = REPO_ROOT / MEASURE_CATALOG_RELATIVE
    states = parse_measure_catalog(catalog.read_text(encoding="utf-8"))
    assert len(states) == 8  # noqa: PLR2004
    assert all(state == "on" for state in states.values())


def test_the_catalog_is_steward_s_companion_in_the_steward_initiative() -> None:
    """Steward Story 165.11 (STEWRD-CAP-197): the measure catalog is a companion of steward's Spec, which the fold left
    in the steward initiative. The module's constant comes from the store's resolver, so this test holds the folder
    literally: a resolver that moved the store, or a constant that named another folder, fails here."""
    literal = Path("_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/measure-catalog.md")
    assert MEASURE_CATALOG_RELATIVE == literal
    assert (REPO_ROOT / literal).is_file()
