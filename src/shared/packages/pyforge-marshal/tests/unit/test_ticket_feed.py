"""The story feed and the story key come from the ticket tree (marshal Story 139.4, MARSHL-CAP-307).

Package half: kit-built stores (``pyforge.testing_kit.ticket_store``) read with ``pyforge.core.ticket_tree``'s
stdlib reader, and the pure feed builder of ``core/dispatch_fleet.py`` on the script's own row shapes (the rows
``tickets.py status`` and ``next`` print; ``test_drain_reads_the_ticket_tree.py`` runs the real script on a
kit-built store and holds the same answers end to end). No process starts here.
"""

from __future__ import annotations

from pathlib import Path

import pytest
from pyforge.core import planning_store, ticket_tree
from pyforge.testing_kit import ticket_store as kit

from pyforge.marshal.core import dispatch_fleet, dispatch_prelaunch, identity, spec_deps
from pyforge.marshal.core.findings import REGISTERED_CODES
from pyforge.marshal.core.identity import MalformedStoryKeyError, StoryKey, TicketKey

_SURFACE = {"surface": ["src/x/**"], "difficulty": "low"}


def _two_stations(root: Path) -> kit.BuiltStore:
    """Marshal's and steward's initiatives both hold ``1.1``, each with its own ``ledger_key``."""
    return kit.build_store(
        root,
        [
            kit.Initiative(
                "marshal",
                [
                    kit.Epic(
                        1, "Marshal epic", [kit.Entry(1, "Marshal one", ledger_key="1-1-marshal-one", story=_SURFACE)]
                    )
                ],
            ),
            kit.Initiative(
                "pyforge-steward",
                [
                    kit.Epic(
                        1,
                        "Steward epic",
                        [
                            kit.Entry(1, "Steward one", ledger_key="1-1-steward-one", story=_SURFACE),
                            kit.Entry(2, "Steward two", after=[1], ledger_key="1-2-steward-two"),
                        ],
                    )
                ],
            ),
        ],
    )


# -- the key -----------------------------------------------------------------------------------------------------


def test_two_initiatives_that_both_hold_1_1_resolve_to_two_stories(tmp_path: Path) -> None:
    _two_stations(tmp_path)
    marshal_refs = [row.ref for row in ticket_tree.read_statuses(tmp_path, "marshal")]
    steward_refs = [row.ref for row in ticket_tree.read_statuses(tmp_path, "steward")]
    assert "1.1" in marshal_refs and "1.1" in steward_refs

    marshal_story = identity.ticket_key("marshal", "1.1")
    steward_story = identity.ticket_key("pyforge-steward", "1.1")
    assert marshal_story != steward_story
    assert marshal_story.key == steward_story.key == StoryKey(1, 1)
    assert identity.render_ticket_key(marshal_story) == "marshal:1.1"
    assert identity.render_ticket_key(steward_story) == "steward:1.1"
    assert identity.parse_ticket_key("steward:1.1") == steward_story
    assert identity.parse_ticket_key("pyforge-steward:1.1") == steward_story


@pytest.mark.parametrize("raw", ["1.1", "1-1-steward-one", ":1.1", "Steward:1.1", "steward:", "steward:one"])
def test_no_call_resolves_a_reference_without_its_station(raw: str) -> None:
    with pytest.raises(MalformedStoryKeyError):
        identity.parse_ticket_key(raw)


def test_the_ticket_key_refuses_a_station_that_is_no_name() -> None:
    with pytest.raises(MalformedStoryKeyError):
        identity.ticket_key("", "1.1")
    with pytest.raises(ValueError):
        TicketKey("pyforge-steward", StoryKey(1, 1))


def test_a_sibling_after_names_an_entry_of_the_same_epic() -> None:
    assert identity.sibling_key(StoryKey(139, 4), 1) == StoryKey(139, 1)
    assert identity.sibling_key(StoryKey(139, 4), "6a") == StoryKey(139, 6, "a")
    with pytest.raises(MalformedStoryKeyError):
        identity.sibling_key(StoryKey(139, 4), "epic-x")


# -- ledger keys and the queue file---------------------------------------------------------------------------------


def test_a_ledger_key_resolves_and_an_unknown_one_is_a_registered_finding(tmp_path: Path) -> None:
    _two_stations(tmp_path)
    by_ledger_key = ticket_tree.ledger_keys(tmp_path, "steward")
    assert by_ledger_key == {"1-1-steward-one": "1.1", "1-2-steward-two": "1.2"}

    refs, findings = dispatch_fleet.resolve_queue_keys(
        "pyforge-steward",
        ("1-2-steward-two", "steward:1.1", "9-9-no-such-story", "marshal:1.1", "1.1"),
        by_ledger_key,
    )
    assert refs == ("1.2", "1.1")
    assert [f.code for f in findings] == ["MRS-IDENT-001"] * 3
    assert all(f.code in REGISTERED_CODES for f in findings)
    named = " ".join(f.message for f in findings)
    assert "9-9-no-such-story" in named and "marshal:1.1" in named and "'1.1'" in named


def test_a_skip_policy_written_with_a_ledger_key_resolves_to_its_ticket(tmp_path: Path) -> None:
    _two_stations(tmp_path)
    by_ledger_key = ticket_tree.ledger_keys(tmp_path, "steward")
    skips, findings = dispatch_fleet.resolve_station_skips(
        "pyforge-steward", {"1-2-steward-two": "parked", "steward:1.1": "held by hand"}, by_ledger_key
    )
    assert skips == {"1.2": "parked", "1.1": "held by hand"}
    assert findings == ()


def test_the_queue_file_sits_in_marshals_initiative_folder(tmp_path: Path) -> None:
    assert dispatch_fleet.queue_config_path(tmp_path) == (
        planning_store.initiative_dir(tmp_path, "marshal") / dispatch_fleet.QUEUE_CONFIG_FILENAME
    )


# -- the feed ------------------------------------------------------------------------------------------------------


def _row(ref: str, *, status: str = "", state: str = "backlog", after: tuple = (), file: str | None = "f.md") -> dict:
    epic_id = ref.split(".")[0]
    return {
        "epic": f"epic-{epic_id}",
        "id": int(ref.split(".")[1]) if ref.split(".")[1].isdigit() else ref.split(".")[1],
        "file": file,
        "ref": ref,
        "status": status,
        "state": state,
        "after": list(after),
    }


def _feed(
    rows: list[dict],
    *,
    ready: list[str],
    refine: list[str] = (),
    reader: tuple[str, ...] | None = None,
    declared: dict[str, tuple] | None = None,
    epics: dict[str, str] | None = None,
) -> dispatch_fleet.TicketFeed:
    by_ref = {row["ref"]: row for row in rows}
    declared = declared if declared is not None else {ref: (("src/x/**",), "low") for ref in ready}
    return dispatch_fleet.build_ticket_feed(
        station="steward",
        status_payload={
            "tickets": rows,
            "epics": [{"slug": slug, "status": status} for slug, status in (epics or {}).items()],
        },
        next_payload={
            "ready_to_start": [by_ref[ref] for ref in ready],
            "ready_to_refine": [by_ref[ref] for ref in refine],
        },
        reader_refs=reader if reader is not None else tuple(by_ref),
        ledger_keys={},
        declarations={
            ref: dispatch_fleet.TicketDeclaration(surface=value[0], difficulty=value[1])
            for ref, value in declared.items()
        },
    )


def test_the_start_set_is_ready_to_start_narrowed_to_done_prerequisites_in_the_scripts_order() -> None:
    rows = [
        _row("1.1", status="done", state="done"),
        _row("1.2", status="built", state="review"),
        _row("1.3", after=(1,)),
        _row("1.4", after=(2,)),
        _row("1.5", after=("1.2", 1)),
        _row("2.1", after=("1.1",)),
        _row("2.2", after=("epic-1",)),
        _row("2.3", after=("epic-2",)),
    ]
    feed = _feed(
        rows,
        ready=["2.1", "1.3", "1.4", "1.5", "2.2", "2.3"],
        epics={"epic-1": "done", "epic-2": "in-progress"},
    )
    assert feed.startable == ("2.1", "1.3", "2.2")
    assert dict(feed.held) == {"1.4": ("1.2",), "1.5": ("1.2",), "2.3": ("epic-2",)}
    assert feed.findings == ()
    assert ("1.2", "built") in feed.statuses
    assert feed.deps_graph["1.5"] == (StoryKey(1, 2), StoryKey(1, 1))


def test_a_ticket_under_ready_to_refine_is_named_and_never_startable() -> None:
    rows = [_row("1.1"), _row("1.2")]
    feed = _feed(rows, ready=["1.1"], refine=["1.2"])
    assert feed.ready_to_refine == ("1.2",)
    assert feed.startable == ("1.1",)


def test_a_startable_ticket_that_declares_no_surface_is_named_and_not_started() -> None:
    rows = [_row("1.1"), _row("1.2", file=None), _row("1.3")]
    feed = _feed(
        rows,
        ready=["1.1", "1.2", "1.3"],
        declared={"1.1": (None, "low"), "1.2": (None, None), "1.3": (("src/y/**",), "medium")},
    )
    assert feed.no_surface == ("1.1", "1.2")
    assert feed.startable == ("1.3",)
    assert feed.declarations["1.3"].difficulty == "medium"


def test_an_entry_the_readers_rows_lack_is_a_completeness_finding() -> None:
    rows = [_row("1.1"), _row("1.2"), _row("1.3")]
    feed = _feed(rows, ready=["1.1"], reader=("1.1", "1.2", "1.4"))
    assert feed.total == 3
    assert [f.code for f in feed.findings] == ["MRS-IDENT-001", "MRS-IDENT-001"]
    assert any("'1.3'" in f.message for f in feed.findings)
    assert any("'1.4'" in f.message for f in feed.findings)


def test_a_reference_that_is_no_story_key_is_named_not_dropped() -> None:
    rows = [_row("1.1"), {**_row("1.2"), "ref": "story-stray.md"}]
    feed = _feed(rows, ready=["1.1"], reader=("1.1", "story-stray.md"))
    assert [f.code for f in feed.findings] == ["MRS-IDENT-001"]
    assert "story-stray.md" in feed.findings[0].message
    assert [ref for ref, _status in feed.statuses] == ["1.1"]


def test_order_overrides_lead_and_the_rest_keep_the_scripts_order() -> None:
    assert dispatch_fleet.ticket_backlog(("2.1", "1.3", "1.4"), ("1.4", "9.9", "1.4")) == ("1.4", "2.1", "1.3")
    assert dispatch_fleet.ticket_backlog(("2.1", "1.3"), None) == ("2.1", "1.3")


# -- the pre-launch predicates -----------------------------------------------------------------------------------


def test_the_prose_park_scan_reads_the_story_file_and_the_entry() -> None:
    park = dispatch_prelaunch.find_ticket_prose_park(
        story="1.2",
        station_skips={},
        story_file_text="---\nid: 2\n---\n\n<intent-contract>\nDo not dispatch a closed row.\n</intent-contract>\n",
        entry_text="Parked 2026-09-13: do **not** dispatch as a tree copy.",
    )
    assert park is not None and park.source == "entry" and "dispatch as a tree copy" in park.excerpt
    file_park = dispatch_prelaunch.find_ticket_prose_park(
        story="1.2", station_skips={}, story_file_text="Parked until the move.", entry_text=None
    )
    assert file_park is not None and file_park.source == "story file"
    assert (
        dispatch_prelaunch.find_ticket_prose_park(
            story="1.2", station_skips={"1.2": "declared"}, story_file_text="Parked.", entry_text=None
        )
        is None
    )


def test_unmet_deps_and_inert_overrides_take_the_feeds_references() -> None:
    rows = [
        _row("1.1", status="done", state="done"),
        _row("1.2", status="built", state="review"),
        _row("1.3", after=(1, 2)),
    ]
    feed = _feed(rows, ready=[])
    assert dispatch_prelaunch.unmet_deps("1.3", feed.statuses, feed.deps_graph) == (StoryKey(1, 2),)
    assert dispatch_prelaunch.inert_override_keys(("1.1",), feed.statuses) == ("1.1",)
    assert dispatch_prelaunch.inert_override_keys(("1.1", "1.3"), feed.statuses) == ()


# -- a dependency on another station's ticket (marshal Story 139.5, MARSHL-CAP-308) -------------------


def _needs_feed(target_status: str, notes: dict[str, list[str]]) -> dispatch_fleet.TicketFeed:
    rows = [_row("7.1"), _row("7.2"), _row("7.3", after=(1,))]
    feed = _feed(rows, ready=["7.1", "7.2"])
    return dispatch_fleet.build_ticket_feed(
        station="steward",
        status_payload={"tickets": rows, "epics": []},
        next_payload={"ready_to_start": rows[:2], "ready_to_refine": []},
        reader_refs=("7.1", "7.2", "7.3"),
        ledger_keys={},
        declarations=dict(feed.declarations),
        needs=notes,
        station_statuses={"marshal": {"5.1": target_status}, "steward": {"7.1": "backlog"}},
    )


@pytest.mark.parametrize("target_status", ["in-review", "built"])
def test_a_ready_ticket_whose_needs_target_is_not_done_is_held_naming_the_target_and_its_status(
    target_status: str,
) -> None:
    feed = _needs_feed(target_status, {"7.1": ["needs: marshal:5.1"]})
    assert feed.startable == ("7.2",)
    assert dict(feed.held)["7.1"] == (f"marshal:5.1 ({target_status})",)
    assert dict(feed.needs_held)["7.1"] == (("marshal:5.1", target_status),)
    assert feed.findings == ()


def test_a_ready_ticket_whose_needs_target_is_done_starts() -> None:
    feed = _needs_feed("done", {"7.1": ["needs: marshal:5.1"]})
    assert feed.startable == ("7.1", "7.2")
    assert feed.held == () and feed.needs_held == ()


@pytest.mark.parametrize(
    ("line", "named", "why"),
    [
        ("needs: nowhere:5.1", "nowhere:5.1", "no initiative of the program is station 'nowhere'"),
        ("needs: marshal:5.9", "marshal:5.9", "marshal's initiative holds no ticket 5.9"),
        ("needs: marshal 5.1", "needs: marshal 5.1", "names no <station>:<epic>.<entry>"),
    ],
)
def test_a_needs_line_that_names_no_ticket_is_a_registered_finding_and_holds_its_ticket(
    line: str, named: str, why: str
) -> None:
    feed = _needs_feed("done", {"7.1": [line]})
    assert feed.startable == ("7.2",)
    assert dict(feed.needs_held)["7.1"] == ((named, spec_deps.UNRESOLVED_STATUS),)
    (finding,) = feed.findings
    assert finding.code == "MRS-IDENT-001" and finding.code in REGISTERED_CODES
    assert named in finding.message and "steward:7.1" in finding.message and why in finding.message


def test_the_feed_s_total_is_the_reader_s_row_count() -> None:
    """DW-marshal-139-4-2: ``total`` counts the reader's rows, not the script's, so a count that differs is seen."""
    feed = _feed([_row("1.1"), _row("1.2")], ready=["1.1"], reader=("1.1", "1.2", "1.3", "1.4", "1.5"))
    assert feed.total == 5
