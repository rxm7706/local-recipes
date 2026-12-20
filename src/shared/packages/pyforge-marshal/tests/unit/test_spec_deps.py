"""Unit tests for Story 28.12/28.16 dependency graph helpers."""

from __future__ import annotations

import pytest

from pyforge.marshal.core import spec_deps
from pyforge.marshal.core.identity import normalize, render_feed_key
from pyforge.marshal.core.spec_deps import (
    parse_deps_text,
    ready_backlog,
    story_deps_from_epics,
    story_transitively_depends_on,
)


def test_parse_deps_text_reads_bare_story_keys() -> None:
    assert parse_deps_text("28.12") == (normalize("28.12"),)
    assert parse_deps_text("S-28.12, 22.1") == (
        normalize("28.12"),
        normalize("22.1"),
    )
    assert parse_deps_text("—") == ()
    assert parse_deps_text("") == ()


def test_story_deps_from_epics_extracts_per_story_deps() -> None:
    epics = """
### Story 28.16: Parallel fan-out
**Type:** feature • **Effort:** M • **Deps:** 28.12

### Story 28.12: Ordering
**Type:** feature • **Effort:** M • **Deps:** —
"""
    graph = story_deps_from_epics(epics)
    key_28_16 = render_feed_key(normalize("28.16"))
    key_28_12 = render_feed_key(normalize("28.12"))
    assert graph[key_28_16] == (normalize("28.12"),)
    assert graph[key_28_12] == ()


def test_ready_backlog_filters_unmet_dependencies() -> None:
    graph = {
        render_feed_key(normalize("28.16")): (normalize("28.12"),),
        render_feed_key(normalize("28.12")): (),
    }
    statuses = (
        ("28-12-ordering", "backlog"),
        ("28-16-fanout", "backlog"),
    )
    assert ready_backlog(("28-16-fanout", "28-12-ordering"), statuses, graph) == ("28-12-ordering",)
    done_statuses = (
        ("28-12-ordering", "done"),
        ("28-16-fanout", "backlog"),
    )
    assert ready_backlog(("28-16-fanout", "28-12-ordering"), done_statuses, graph) == ("28-16-fanout", "28-12-ordering")


def test_story_transitively_depends_on() -> None:
    a = render_feed_key(normalize("28.12"))
    b = render_feed_key(normalize("28.16"))
    graph = {b: (normalize("28.12"),), a: ()}
    assert story_transitively_depends_on(b, a, graph)
    assert not story_transitively_depends_on(a, b, graph)


# -- a dependency on another station's ticket (marshal Story 139.5, MARSHL-CAP-308) -------------------

_STATUSES = {
    "marshal": {"5.1": "in-review", "5.2": "done", "6.1": "done", "6.2": "done"},
    "steward": {"164.3": "built", "164.4": "done"},
}


def test_a_needs_line_names_a_station_and_a_reference() -> None:
    need = spec_deps.parse_needs_line("needs: steward:164.3")
    assert (need.station, need.reference, need.target, need.whole_epic) == ("steward", "164.3", "steward:164.3", None)
    assert spec_deps.parse_needs_line("  needs:pyforge-steward:164.03 ").target == "steward:164.3"
    assert spec_deps.parse_needs_line("needs: marshal:139.*").whole_epic == "139"


@pytest.mark.parametrize(
    "line",
    [
        "needs: steward 164.3",
        "needs: 164.3",
        "needs: steward:",
        "needs: steward:164",
        "needs: :164.3",
        "needs: x:1.1 y",
    ],
)
def test_a_needs_line_that_names_no_ticket_raises(line: str) -> None:
    with pytest.raises(spec_deps.MalformedStoryKeyError):
        spec_deps.parse_needs_line(line)


def test_only_needs_lines_among_the_notes_are_dependencies_and_an_unreadable_one_is_kept() -> None:
    needs, unreadable = spec_deps.ticket_needs(
        ["v6 Deps names 21.7, which is no story of this station", "needs: steward:164.3", "needs: steward 1.1", 7]
    )
    assert [need.target for need in needs] == ["steward:164.3"]
    assert unreadable == ("needs: steward 1.1",)


def test_a_target_is_met_only_when_done_and_an_unknown_one_is_unresolved() -> None:
    def status(line: str) -> str:
        return spec_deps.need_status(spec_deps.parse_needs_line(line), _STATUSES)

    assert status("needs: steward:164.3") == "built"
    assert status("needs: steward:164.4") == "done"
    assert status("needs: nowhere:1.1") == spec_deps.UNRESOLVED_STATUS
    assert status("needs: steward:9.9") == spec_deps.UNRESOLVED_STATUS
    assert status("needs: marshal:5.*") == "1 of 2 done"
    assert status("needs: marshal:6.*") == "done"
    assert status("needs: marshal:7.*") == spec_deps.UNRESOLVED_STATUS
    needs = [spec_deps.parse_needs_line(line) for line in ("needs: steward:164.4", "needs: marshal:5.1")]
    assert [(need.target, got) for need, got in spec_deps.unmet_needs(needs, _STATUSES)] == [
        ("marshal:5.1", "in-review")
    ]


def test_a_needs_line_with_spaces_around_it_is_still_a_dependency() -> None:
    """DW-marshal-139-5-3: ``is_needs_line`` strips a note before it reads the prefix."""
    assert spec_deps.is_needs_line("   needs: steward:164.3  ")
    needs, unreadable = spec_deps.ticket_needs(["  needs: steward:164.3", "\tneeds: steward 1.1 "])
    assert [need.target for need in needs] == ["steward:164.3"]
    assert unreadable == ("needs: steward 1.1",)
