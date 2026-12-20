"""Every page's declared controls agree with DESIGN.md's own per-page Layout bullet.

Story 27.3, closing DW-FU-20-5 / DW-FU-20-8. Before this, ``PageDef`` carried no
notion of a filter or a chart at all: every DESIGN.md page whose Layout names a
``Filter`` or a ``Graph`` rendered as a Card + AgGrid and nothing else, and no
gate noticed. ``PageDef.filters`` / ``PageDef.chart`` now declare them and
``app._declared_filters`` / ``app._declared_chart`` render them.

This gate PARSES DESIGN.md rather than restating its table, so it reds on drift
from either side — a Layout bullet that grows a ``Graph`` with no ``ChartDef``,
or a ``ChartDef`` on a page whose Layout never asked for one.
"""

from __future__ import annotations

import re
import shutil
from pathlib import Path

import pandas as pd
import pytest
from pyforge.core import planning_store
from vizro import Vizro
from vizro.managers import model_manager

from pyforge.atlas.dashboard import app

# Story 48.1 (a relay of STEWRD-CAP-175): this module reads the live tree outside its package (atlas's
# DESIGN.md under _bmad-output), so it runs in atlas's live-tree half and fires on what it reads, not on every edit of
# the package.
pytestmark = pytest.mark.live_tree

# DESIGN.md sits in atlas's initiative folder since the conversion; the one resolver names it (steward Story 165.6).
_DESIGN_RELPATH = planning_store.initiative_dir(Path(), "atlas") / "DESIGN.md"


def _design_md() -> Path | None:
    """Walk up to the repo root rather than counting ``parents[n]`` -- the package
    sits seven levels down and a move would silently re-point the constant.
    ``None`` when no planning tree is reachable: an exported copy of the package has none, and its half deselects this
    module (``live_tree``); the live half fails on it (``test_design_md_is_reachable_in_the_live_half``), where a
    module-level skip would have hidden every test below."""
    for parent in Path(__file__).resolve().parents:
        candidate = parent / _DESIGN_RELPATH
        if candidate.is_file():
            return candidate
    return None


DESIGN_MD = _design_md()

# A DESIGN.md page section header: "### 3.1 `cve-watcher` — CVE Watch".
_SECTION = re.compile(r"^#{3}\s+\d+\.\d+\s+`([a-z0-9-]+)`", re.MULTILINE)
_LAYOUT = re.compile(r"^-\s+\*\*Layout:?\*\*:?\s*(.*?)(?=^-\s+\*\*)", re.MULTILINE | re.DOTALL)

# The live-scan pages (§ 3.6, § 3.7) take their input as a path field + Run
# button, not a vm.Filter over an already-materialized frame: the frame does not
# exist until the scan runs. DESIGN.md § 3.6 says so itself ("an upload/path
# `Filter`"), so a Layout Filter on one of these pages is satisfied by that
# control -- see app._scan_page and dashboard/scan_submit.py.
_PATH_INPUT_PAGES = frozenset({"scan-project", "env-inspect"})


def _design_controls() -> dict[str, dict[str, bool]]:
    """Per page id, whether DESIGN.md's Layout bullet names a Filter and a Graph."""
    if DESIGN_MD is None:
        return {}  # collection still finishes; the reachability test below fails and names the path
    text = DESIGN_MD.read_text(encoding="utf-8")
    sections: dict[str, dict[str, bool]] = {}
    matches = list(_SECTION.finditer(text))
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        body = text[match.start() : end]
        layout = _LAYOUT.search(body)
        assert layout is not None, f"DESIGN.md § for {match.group(1)!r} has no Layout bullet"
        bullet = layout.group(1)
        sections[match.group(1)] = {
            "filter": "`Filter`" in bullet,
            "graph": "`Graph`" in bullet,
        }
    return sections


DESIGN_CONTROLS = _design_controls()
INVENTORY = {page.id: page for page in app.PAGE_INVENTORY}


def _reachable_design_md() -> Path:
    assert DESIGN_MD is not None, (
        f"{_DESIGN_RELPATH} is not reachable above {Path(__file__).parent}: this module runs in the live half, "
        "which holds the planning tree, and a missing page would leave every test below unrun"
    )
    return DESIGN_MD


def test_design_md_is_reachable_in_the_live_half() -> None:
    assert _reachable_design_md().is_file()


def test_a_missing_design_md_fails_naming_its_path(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setitem(globals(), "DESIGN_MD", None)
    with pytest.raises(AssertionError, match=re.escape(str(_DESIGN_RELPATH))):
        _reachable_design_md()


def test_design_md_parses_into_the_nineteen_page_sections() -> None:
    """A parse that silently matched nothing would make every case below vacuous."""
    assert len(DESIGN_CONTROLS) == 19, sorted(DESIGN_CONTROLS)
    assert set(DESIGN_CONTROLS) <= set(INVENTORY), sorted(set(DESIGN_CONTROLS) - set(INVENTORY))
    assert any(spec["filter"] for spec in DESIGN_CONTROLS.values())
    assert any(spec["graph"] for spec in DESIGN_CONTROLS.values())


@pytest.mark.parametrize("page_id", sorted(DESIGN_CONTROLS))
def test_declared_filters_match_the_design_layout_bullet(page_id: str) -> None:
    page = INVENTORY[page_id]
    wants_filter = DESIGN_CONTROLS[page_id]["filter"]
    has_control = bool(page.filters) or (page_id in _PATH_INPUT_PAGES and wants_filter)
    assert has_control == wants_filter, (
        f"{page_id}: DESIGN.md Layout {'names' if wants_filter else 'does not name'} a Filter "
        f"but PageDef.filters is {page.filters!r}"
    )


@pytest.mark.parametrize("page_id", sorted(DESIGN_CONTROLS))
def test_declared_chart_matches_the_design_layout_bullet(page_id: str) -> None:
    page = INVENTORY[page_id]
    wants_graph = DESIGN_CONTROLS[page_id]["graph"]
    assert (page.chart is not None) == wants_graph, (
        f"{page_id}: DESIGN.md Layout {'names' if wants_graph else 'does not name'} a Graph "
        f"but PageDef.chart is {page.chart!r}"
    )


def test_a_declared_filter_column_the_loader_never_projects_refuses_loudly() -> None:
    """The one way a typo in ``PageDef.filters`` could hide: ``_declared_filters``
    skips a column with no non-null values (vizro cannot build a Filter over one),
    so an absent column must be told apart from an empty one and refused."""
    page = app.PageDef("probe", "Probe", "probe", "bsl-shell", filters=("facet",))

    # An honest-empty frame still projects its declared column -> no Filter, no raise.
    assert app._declared_filters(page, lambda: pd.DataFrame({"facet": []})) == []

    # A frame missing the column altogether is a declaration bug.
    with pytest.raises(ValueError, match="does not project"):
        app._declared_filters(page, lambda: pd.DataFrame({"other": [1]}))

    # And with rows, the Filter really is built.
    built = app._declared_filters(page, lambda: pd.DataFrame({"facet": ["platform"]}))
    assert [f.id for f in built] == ["probe--filter-facet"]


_FIXTURE_DATA_ROOT = Path(__file__).resolve().parents[2] / "fixtures" / "data"


def test_distribution_breakdown_facet_filter_builds_against_fixture_rows(tmp_path: Path) -> None:
    """Story 27.5 / DW-atlas-27-3-1: the facet filter must not be ``_dynamic`` — Vizro
    hides dynamic filter selectors until a clientside reload, which e2e saw as an empty
    ``#distribution-breakdown--filter-facet`` container."""
    data_root = tmp_path / "data"
    shutil.copytree(
        _FIXTURE_DATA_ROOT,
        data_root,
        ignore=shutil.ignore_patterns("*.py", "*.md", "__pycache__"),
    )
    dashboard = app.build_dashboard(
        build_stamp="2026-07-18T12:00:00Z",
        data_root=data_root,
        now=1_700_000_000,
        reset=True,
    )
    Vizro().build(dashboard)
    filt = model_manager["distribution-breakdown--filter-facet"]
    assert filt._dynamic is False
    assert sorted(filt.selector.options) == ["platform", "python-version"]


def test_the_two_live_scan_pages_declare_no_vizro_filter() -> None:
    """Their input is a path field, not a selector over an existing frame."""
    for page_id in _PATH_INPUT_PAGES:
        page = INVENTORY[page_id]
        assert page.kind == "live-scan-artifact"
        assert page.filters == ()
        assert page.chart is None
