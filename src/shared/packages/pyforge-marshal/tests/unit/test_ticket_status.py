"""Marshal Story 139.11 (MARSHL-CAP-312): one table maps every ticket status, ``built`` among them.

Package half: the table (``pyforge.marshal.core.ticket_status``) read alone, the readers that decide on a status read
through it, and a kit-built store (``pyforge.testing_kit.ticket_store``) read with ``pyforge.core.ticket_tree``'s
stdlib reader and shown through the board view ``marshal status`` and ``marshal watch`` are to call. The live-tree pin
of the plan statuses against the installed script is in ``test_bmad_loop_status_vocabulary.py``, beside the other
vocabulary pins; the meta-test that no other module compares a status literal is
``tests/meta/test_ticket_status_literals_stay_in_the_table.py``.
"""

from __future__ import annotations

import dataclasses
from pathlib import Path

import pytest
from pyforge.core import ticket_tree
from pyforge.testing_kit import ticket_store as kit

from pyforge.marshal.core import dispatch as dispatch_core
from pyforge.marshal.core import dispatch_harness_done, promotion, ticket_status
from pyforge.marshal.core import status as status_core
from pyforge.marshal.core.findings import REGISTERED_CODES
from pyforge.marshal.core.model import Verdict
from pyforge.marshal.core.verdict import classify, compute_verdict, exit_code_for

_TEN = (
    "planned",
    "backlog",
    "draft",
    "ready-for-dev",
    "in-progress",
    "in-review",
    "built",
    "done",
    "blocked",
    "dropped",
)


# -- the table ------------------------------------------------------------------------------------------------------


def test_each_plan_status_and_each_board_state_maps_to_one_row() -> None:
    assert tuple(ticket_status.TABLE) == _TEN
    assert ticket_status.PLAN_STATUSES == _TEN[2:]
    assert ticket_status.BOARD_STATES == _TEN[:2]
    for status, found in ticket_status.TABLE.items():
        assert found.status == status
        assert ticket_status.row(status) is found
        assert found.kind == ("board" if status in ticket_status.BOARD_STATES else "plan")


@pytest.mark.parametrize("unknown", ["shipped", "landed", "", "  ", "Done-ish", None, 3])
def test_an_unknown_status_yields_a_registered_finding_and_the_unevaluable_exit_code(unknown: object) -> None:
    found, findings = ticket_status.evaluate(unknown, where="steward:7.1")
    assert found is None
    [finding] = findings
    assert finding.code == ticket_status.UNKNOWN_STATUS_CODE == "MRS-STATUS-019"
    assert finding.code in REGISTERED_CODES
    assert classify(finding.code) is Verdict.UNEVALUABLE
    assert exit_code_for(compute_verdict(findings)) == 1
    assert "steward:7.1" in finding.message and repr(unknown) in finding.message


def test_a_known_status_yields_its_row_and_no_finding() -> None:
    for status in _TEN:
        assert ticket_status.evaluate(status) == (ticket_status.TABLE[status], ())
    assert ticket_status.evaluate(" Built ")[0] is ticket_status.TABLE["built"]


def test_built_awaits_its_landing_and_is_never_a_met_prerequisite() -> None:
    built = ticket_status.TABLE["built"]
    assert built.shows_as == "awaiting landing"
    assert built.count is ticket_status.Count.BUILT
    assert not built.meets_prerequisite
    assert not built.final
    assert [s for s in _TEN if ticket_status.meets_prerequisite(s)] == ["done"]
    assert not ticket_status.meets_prerequisite("superseded")
    assert not ticket_status.meets_prerequisite("unknown")


def test_every_total_holds_built_as_a_count_of_its_own_and_adds_it_to_no_done_figure() -> None:
    assert [s for s in _TEN if ticket_status.TABLE[s].count is ticket_status.Count.DONE] == ["done"]
    assert [s for s in _TEN if ticket_status.TABLE[s].count is ticket_status.Count.BUILT] == ["built"]
    totals = ticket_status.tally(["done", "built", "built", "in-review", "planned", "superseded", "shipped"])
    assert totals[ticket_status.Count.DONE] == 1
    assert totals[ticket_status.Count.BUILT] == 2
    assert totals[ticket_status.Count.IN_FLIGHT] == 1
    assert totals[ticket_status.Count.NOT_STARTED] == 1
    assert totals[ticket_status.Count.DROPPED] == 1
    assert totals.unknown == ("shipped",)
    assert totals.total == 7


def test_superseded_maps_to_the_row_of_dropped() -> None:
    assert ticket_status.row("superseded") is ticket_status.TABLE["dropped"]
    assert ticket_status.evaluate("superseded") == (ticket_status.TABLE["dropped"], ())


@pytest.mark.parametrize(
    ("v6", "row"),
    [("review", "in-review"), ("drafted", "draft"), ("contexted", "ready-for-dev"), ("ready", "ready-for-dev")],
)
def test_the_v6_words_the_records_still_hold_read_through_the_table(v6: str, row: str) -> None:
    assert ticket_status.row(v6) is ticket_status.TABLE[row]


def test_the_table_cannot_be_changed_in_place() -> None:
    with pytest.raises(TypeError):
        ticket_status.TABLE["shipped"] = ticket_status.TABLE["done"]  # type: ignore[index]
    with pytest.raises(dataclasses.FrozenInstanceError):
        ticket_status.TABLE["built"].meets_prerequisite = True  # type: ignore[misc]


# -- the readers read through the table -----------------------------------------------------------------------------


def _patched(monkeypatch: pytest.MonkeyPatch, status: str, **changes: object) -> None:
    rows = dict(ticket_status.TABLE)
    rows[status] = dataclasses.replace(rows[status], **changes)
    monkeypatch.setattr(ticket_status, "TABLE", rows)


def test_the_relaunch_gate_reads_build_finished_from_the_table(monkeypatch: pytest.MonkeyPatch) -> None:
    assert dispatch_harness_done.blocks_harness_relaunch("built", False)
    assert dispatch_harness_done.blocks_harness_relaunch("done", False)
    assert not dispatch_harness_done.blocks_harness_relaunch("in-review", False)
    _patched(monkeypatch, "built", build_finished=False)
    assert not dispatch_harness_done.blocks_harness_relaunch("built", False)


def test_the_land_only_gate_reads_land_only_from_the_table(monkeypatch: pytest.MonkeyPatch) -> None:
    def permitted(status: str) -> bool:
        return dispatch_harness_done.evaluate_land_only_spec_gate(spec_text="", spec_status=status, blame={}).permitted

    assert [s for s in _TEN if permitted(s)] == ["in-review", "built", "done"]
    assert not permitted("shipped")
    _patched(monkeypatch, "blocked", land_only=True)
    assert permitted("blocked")


def test_a_refused_landing_takes_land_only_only_while_the_plan_is_in_flight(monkeypatch: pytest.MonkeyPatch) -> None:
    def land_only(status: str) -> bool:
        return dispatch_harness_done.should_take_harness_done_land_only(status, False, latest_landing_verdict="refused")

    assert [s for s in _TEN if land_only(s)] == ["in-progress", "in-review", "built", "done"]
    _patched(monkeypatch, "in-progress", count=ticket_status.Count.NOT_STARTED)
    assert not land_only("in-progress")


def test_a_follow_up_review_is_a_landed_plan_whose_flag_asks_for_one() -> None:
    text = "---\nstatus: {s}\nfollowup_review_recommended: true\n---\n"
    assert dispatch_harness_done.is_followup_review_spec(text.format(s="done"))
    assert not dispatch_harness_done.is_followup_review_spec(text.format(s="built"))


def test_the_landing_s_status_sets_are_the_table_s(monkeypatch: pytest.MonkeyPatch) -> None:
    assert promotion.SPEC_STATUS_DONE == ticket_status.DONE
    assert {s for s in promotion.TERMINAL_SPEC_STATUSES if s in ticket_status.TABLE} == {"done", "blocked", "dropped"}
    assert "superseded" in promotion.TERMINAL_SPEC_STATUSES
    assert "built" in promotion.PRE_DONE_SPEC_STATUSES
    assert promotion.PRE_DONE_SPEC_STATUSES.isdisjoint(promotion.TERMINAL_SPEC_STATUSES)
    for status in (*ticket_status.TABLE, *ticket_status.V6_SPELLINGS):
        final = ticket_status.row(status).final  # type: ignore[union-attr]
        assert (status in promotion.TERMINAL_SPEC_STATUSES) is final
        assert (status in promotion.PRE_DONE_SPEC_STATUSES) is (not final)


def test_the_launch_rewrite_moves_backlog_to_ready_for_dev_by_the_table_s_names() -> None:
    text = "---\nstatus: backlog\n---\nbody\n"
    rewritten, journaled = dispatch_core.rewrite_worktree_spec_status_for_bmad_build_auto(text)
    assert rewritten == "---\nstatus: ready-for-dev\n---\nbody\n"
    assert journaled == {"from": ticket_status.BACKLOG, "to": ticket_status.READY_FOR_DEV}


# -- a kit-built store, shown as marshal status and marshal watch will show it ---------------------------------------


def _store(root: Path) -> kit.BuiltStore:
    surface = {"surface": ["src/steward/**"]}
    return kit.build_store(
        root,
        [
            kit.Initiative(
                "steward",
                [
                    kit.Epic(
                        7,
                        "Steward builds",
                        [
                            kit.Entry(1, "Landed", story=surface, plan=kit.Plan(status="done")),
                            kit.Entry(2, "Built", after=[1], story=surface, plan=kit.Plan(status="built")),
                            kit.Entry(3, "Waits on the built one", after=[2], story=surface),
                            kit.Entry(
                                4,
                                "Held",
                                story=surface,
                                plan=kit.Plan(status="blocked", frontmatter={"blocked_reason": "needs mason"}),
                            ),
                            kit.Entry(5, "Not written yet"),
                        ],
                    )
                ],
            )
        ],
    )


def test_a_built_ticket_shows_as_awaiting_landing_on_a_kit_built_store(tmp_path: Path) -> None:
    _store(tmp_path)
    board = status_core.ticket_board_view(ticket_tree.read_statuses(tmp_path, "steward"))
    by_ref = {row["ref"]: row for row in board.rows}
    assert by_ref["7.2"]["status"] == "built"
    assert by_ref["7.2"]["shows_as"] == "awaiting landing"
    assert by_ref["7.1"]["shows_as"] == "landed"
    assert by_ref["7.3"]["shows_as"] == "backlog"
    assert by_ref["7.4"]["shows_as"] == "blocked"
    assert by_ref["7.5"]["shows_as"] == "planned"
    assert board.totals == {
        "not-started": 2,
        "in-flight": 0,
        "built": 1,
        "done": 1,
        "blocked": 1,
        "dropped": 0,
        "unknown": 0,
    }
    assert board.findings == ()


def test_the_board_view_holds_a_status_the_table_lacks_unevaluable(tmp_path: Path) -> None:
    row = ticket_tree.TicketRow(ref="7.9", title="Odd", type="story", v6_key=None, status="shipped")
    board = status_core.ticket_board_view([row])
    assert board.rows[0]["shows_as"] is None
    assert board.totals["unknown"] == 1 and board.totals["done"] == 0
    [finding] = board.findings
    assert finding.code == "MRS-STATUS-019"
    assert exit_code_for(compute_verdict(board.findings)) == 1


def test_a_built_prerequisite_is_not_met_on_a_kit_built_store(tmp_path: Path) -> None:
    _store(tmp_path)
    rows = {row.ref: row for row in ticket_tree.read_statuses(tmp_path, "steward")}
    assert not ticket_status.meets_prerequisite(rows["7.2"].status)
    assert ticket_status.meets_prerequisite(rows["7.1"].status)
