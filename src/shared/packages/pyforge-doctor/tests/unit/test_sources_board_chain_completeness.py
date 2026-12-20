"""Unit tests for ``pyforge.doctor.sources.board.gather_chain_completeness`` on the ticket tree (doctor Story 83.2,
DOCTOR-CAP-57 and DOCTOR-CAP-93).

Every tree here is a BMAD v7 program built under ``tmp_path`` by the testing kit's builder
(``pyforge.testing_kit.ticket_store``, marshal Stories 139.3 and 139.23), never written by hand; a few tests then
damage a file the kit wrote (a plan removed, a ``tickets.toml`` that does not parse), since the kit writes only what
parses. The four invariants, as the ticket tree holds them:

* INV-A: each capability line of the nine initiative tickets (``- <PREFIX>-CAP-<n>: ...``) is covered: an ``[[epic]]``
  or ``[[entry]]`` of any initiative names its id verbatim in ``covers``, or names a requirement line whose ``←``
  trace names it (the lead's decision (b) of 2026-12-12). Requirement lines are not judged on their own.
* INV-B: every entry against its plan: an entry with no plan reads ``planned`` or ``backlog``, and a plan no entry
  names is the orphan; with it, ``[[epic]]`` tables against epic folders.
* INV-C: the Guildhall's ``data.js`` line, where one exists, against each station's entries.
* INV-D: an epic whose ``tickets.toml`` lists no entry while its folder holds plans.

The helper test at the end pins the citation parser ``board`` keeps (doctor Story 83.15 removed the v6 parsers only
``scripts/flag_inventory.py``'s join reached).
"""

from __future__ import annotations

import dataclasses
import json
from pathlib import Path

import pytest
from pyforge.core import planning_store, ticket_tree
from pyforge.testing_kit import ticket_store as kit

from pyforge.doctor.models import UNEVALUABLE_EVIDENCE_KEY, DoctorStatus, Source, is_gather_failure
from pyforge.doctor.sources import board, store
from pyforge.doctor.verdict import exit_code_for

# --- fixture helpers ---------------------------------------------------------------------------------------------

#: The doctor initiative's requirement lines: one capability an entry covers by its id, one a covered requirement
#: line traces to, and that requirement line.
DOCTOR_TICKET = """\
## Requirements

- DOCTOR-CAP-1: A capability an entry covers by its id
- DOCTOR-CAP-2: A capability a covered requirement line traces to
- DOCTOR-REQ-1 (FR-1): A requirement an epic covers ← DOCTOR-CAP-2
- DOCTOR-REQ-2 (FR-2): A requirement no cover names is not judged on its own ← DOCTOR-CAP-1
"""

#: The guild's requirement line: a capability of an initiative with no epic, covered from the doctor's entry.
GUILD_TICKET = """\
## Requirements

- CHNSTN-CAP-1: A guild capability a station's entry covers
"""


def _epic(*entries: kit.Entry, covers: tuple[str, ...] = ("DOCTOR-REQ-1",)) -> kit.Epic:
    return kit.Epic(id=1, title="Covered work", covers=covers, entries=entries)


#: The passing tree's entries: a ``done`` one with its story file and plan, a ``backlog`` one (a story file, no plan)
#: and a ``planned`` one (neither).
DONE = kit.Entry(
    id=1,
    title="Done work",
    covers=("DOCTOR-CAP-1", "CHNSTN-CAP-1"),
    v6_key="1-1-done-work",
    story={},
    plan=kit.Plan(status="done"),
)
UNSTARTED = kit.Entry(id=2, title="Unstarted work", after=(1,), v6_key="1-2-unstarted-work", story={})
UNWRITTEN = kit.Entry(id=3, title="Unwritten work", v6_key="1-3-unwritten-work")


def _program(
    *,
    doctor_body: str = DOCTOR_TICKET,
    guild_body: str = GUILD_TICKET,
    epics: tuple[kit.Epic, ...] | None = None,
) -> tuple[kit.Initiative, ...]:
    return (
        kit.Initiative(
            name="doctor", epics=epics if epics is not None else (_epic(DONE, UNSTARTED, UNWRITTEN),), body=doctor_body
        ),
        kit.Initiative(name="guild", body=guild_body),
    )


def _build(root: Path, initiatives: tuple[kit.Initiative, ...] | None = None) -> kit.BuiltStore:
    return kit.build_store(root, initiatives if initiatives is not None else _program(), title="PyForge (83.2)")


def _write_data_js(path: Path, projects: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = json.dumps({"projects": projects})
    path.write_text(f"window.DASHBOARD_DATA = {payload};\n", encoding="utf-8")


def _data_js(root: Path) -> Path:
    return root / "docs" / "dashboard" / "data.js"


def _checks(findings: tuple) -> list[str]:
    return [f.check for f in findings]


def _one(findings: tuple, check: str):
    found = [f for f in findings if f.check == check]
    assert len(found) == 1, f"{check}: {[(f.check, f.message) for f in findings]}"
    return found[0]


# --- the Then of Story 83.2 -------------------------------------------------------------------------------------------


def test_a_tree_whose_every_capability_is_covered_passes(tmp_path: Path) -> None:
    """DOCTOR-CAP-1 by the entry's cover, DOCTOR-CAP-2 through the trace of DOCTOR-REQ-1, which the epic covers, and
    the guild's CHNSTN-CAP-1 from the doctor's entry; the entries with no plan read ``backlog`` and ``planned``."""
    _build(tmp_path)
    findings = board.gather_chain_completeness(tmp_path)
    assert _checks(findings) == ["chain-completeness"], [(f.check, f.message) for f in findings]
    (ok,) = findings
    assert ok.status is DoctorStatus.OK
    assert ok.evidence == {"projects": 2, "board_read": False}
    assert exit_code_for(findings) == 0


def test_an_uncovered_capability_line_fails_spec_not_decomposed(tmp_path: Path) -> None:
    _build(tmp_path, _program(doctor_body=DOCTOR_TICKET + "- DOCTOR-CAP-3: A capability no cover names\n"))
    findings = board.gather_chain_completeness(tmp_path)
    finding = _one(findings, "spec-not-decomposed")
    assert finding.status is DoctorStatus.FAIL
    assert finding.source is Source.CHAIN_COMPLETENESS
    assert finding.evidence["inv"] == "INV-A"
    assert finding.evidence["project"] == "pyforge-doctor"
    assert finding.evidence["subject"] == "DOCTOR"
    assert finding.evidence["ids"] == ["DOCTOR-CAP-3"]
    assert "DOCTOR-CAP-3" in finding.message
    assert _checks(findings) == ["spec-not-decomposed"]


def test_a_requirement_line_is_not_judged_on_its_own(tmp_path: Path) -> None:
    """DOCTOR-REQ-2 is named by no cover, and its trace does not cover DOCTOR-CAP-1 (only a covered requirement's
    trace covers); DOCTOR-CAP-1 is covered by its own id, so nothing fails."""
    _build(tmp_path)
    assert "DOCTOR-REQ-2" not in json.dumps([f.evidence for f in board.gather_chain_completeness(tmp_path)])


def test_the_trace_of_an_uncovered_requirement_covers_nothing(tmp_path: Path) -> None:
    epics = (_epic(DONE, UNSTARTED, UNWRITTEN, covers=()),)
    findings = board.gather_chain_completeness(_build(tmp_path, _program(epics=epics)).root)
    assert _one(findings, "spec-not-decomposed").evidence["ids"] == ["DOCTOR-CAP-2"]


def test_a_guild_capability_no_initiative_covers_fails(tmp_path: Path) -> None:
    _build(tmp_path, _program(guild_body=GUILD_TICKET + "- FTFLAG-CAP-1: A guild capability no cover names\n"))
    finding = _one(board.gather_chain_completeness(tmp_path), "spec-not-decomposed")
    assert (finding.evidence["project"], finding.evidence["subject"], finding.evidence["ids"]) == (
        "pyforge-guild",
        "FTFLAG",
        ["FTFLAG-CAP-1"],
    )


def test_the_same_guild_capability_covered_from_a_stations_epic_passes(tmp_path: Path) -> None:
    body = GUILD_TICKET + "- FTFLAG-CAP-1: A guild capability no cover names\n"
    epics = (_epic(DONE, UNSTARTED, UNWRITTEN, covers=("DOCTOR-REQ-1", "FTFLAG-CAP-1")),)
    _build(tmp_path, _program(guild_body=body, epics=epics))
    assert _checks(board.gather_chain_completeness(tmp_path)) == ["chain-completeness"]


def test_a_plan_no_entry_names_fails_ledger_key_without_story(tmp_path: Path) -> None:
    orphan = kit.Entry(id=9, title="A plan no entry names", listed=False, plan=kit.Plan(status="done"))
    built = _build(tmp_path, _program(epics=(_epic(DONE, UNSTARTED, UNWRITTEN, orphan),)))
    finding = _one(board.gather_chain_completeness(tmp_path), "ledger-key-without-story")
    assert finding.status is DoctorStatus.FAIL
    assert finding.evidence["inv"] == "INV-B"
    assert finding.evidence["ids"] == [built.plans["doctor:1.9"].relative_to(tmp_path).as_posix()]


def test_an_entry_whose_plan_file_is_missing_fails_story_without_ledger_key(tmp_path: Path) -> None:
    """The entry's story file reads ``done`` and its plan is gone: an entry with no plan reads ``planned`` or
    ``backlog``, so this one's plan is missing."""
    done = dataclasses.replace(DONE, story={"status": "done"})
    built = _build(tmp_path, _program(epics=(_epic(done, UNSTARTED, UNWRITTEN),)))
    assert _checks(board.gather_chain_completeness(tmp_path)) == ["chain-completeness"]
    built.plans["doctor:1.1"].unlink()
    finding = _one(board.gather_chain_completeness(tmp_path), "story-without-ledger-key")
    assert finding.status is DoctorStatus.FAIL
    assert finding.evidence["inv"] == "INV-B"
    assert finding.evidence["ids"] == ["1-1-done-work"]
    assert "1.1" in finding.evidence["status"]


# --- the rest of INV-B, and INV-D ------------------------------------------------------------------------------------


def test_a_plan_whose_ticket_is_no_id_fails_unparseable_ledger_key(tmp_path: Path) -> None:
    stray = kit.Entry(
        id=8, title="A plan naming no id", listed=False, plan=kit.Plan(status="done", frontmatter={"ticket": "a b!"})
    )
    _build(tmp_path, _program(epics=(_epic(DONE, UNSTARTED, UNWRITTEN, stray),)))
    findings = board.gather_chain_completeness(tmp_path)
    assert _one(findings, "unparseable-ledger-key").evidence["inv"] == "INV-B"
    assert "ledger-key-without-story" not in _checks(findings)


def test_an_epic_table_with_no_folder_and_a_folder_no_table_lists_fail_the_epic_arm(tmp_path: Path) -> None:
    built = _build(tmp_path)
    epic_folder = built.epics["doctor:1"]
    breakdown = epic_folder.parent / "tickets.toml"
    breakdown.write_text(
        breakdown.read_text(encoding="utf-8")
        + '\n[[epic]]\nid = 2\nslug = "epic-listed-with-no-folder"\ntitle = "Listed"\ndescription = ""\n',
        encoding="utf-8",
    )
    stray = epic_folder.parent / "epic-a-folder-no-table-lists"
    (stray / "tickets").mkdir(parents=True)
    (stray / "epic-a-folder-no-table-lists.md").write_text("---\ntype: epic\ntitle: Stray\n---\n", encoding="utf-8")
    findings = board.gather_chain_completeness(tmp_path)
    assert _one(findings, "epic-heading-without-ledger-key").evidence["ids"] == ["epic-listed-with-no-folder"]
    assert _one(findings, "ledger-epic-key-without-heading").evidence["ids"] == ["epic-a-folder-no-table-lists"]


def test_an_epic_that_lists_no_entry_while_its_folder_holds_plans_is_inv_d(tmp_path: Path) -> None:
    unlisted = kit.Entry(id=1, title="A plan of an empty epic", listed=False, plan=kit.Plan(status="done"))
    empty = kit.Epic(id=2, title="An epic with no entry", entries=(unlisted,))
    _build(tmp_path, _program(epics=(_epic(DONE, UNSTARTED, UNWRITTEN), empty)))
    findings = board.gather_chain_completeness(tmp_path)
    finding = _one(findings, "canonical-epics-declares-no-stories")
    assert finding.evidence["inv"] == "INV-D"
    assert finding.evidence["subject"] == "epic-an-epic-with-no-entry"
    assert "ledger-key-without-story" not in _checks(findings)


# --- cannot evaluate, and one initiative's failure ----------------------------------------------------------------


def test_a_tree_with_no_store_is_one_unevaluable_warn(tmp_path: Path) -> None:
    (finding,) = board.gather_chain_completeness(tmp_path)
    assert finding.check == "chain-completeness-unevaluable"
    assert finding.status is DoctorStatus.WARN
    assert finding.evidence[UNEVALUABLE_EVIDENCE_KEY] is True
    assert is_gather_failure(finding)


def test_an_unreadable_initiative_warns_and_hides_no_other_initiatives_finding(tmp_path: Path) -> None:
    built = _build(tmp_path, _program(guild_body=GUILD_TICKET + "- FTFLAG-CAP-1: A guild capability no cover names\n"))
    (built.epics["doctor:1"] / "tickets" / "tickets.toml").write_text("[[entry]\nid = 1\n", encoding="utf-8")
    findings = board.gather_chain_completeness(tmp_path)
    warn = _one(findings, "chain-completeness-unevaluable")
    assert warn.status is DoctorStatus.WARN
    assert warn.evidence["project"] == "pyforge-doctor"
    failed = {f.evidence["subject"]: f for f in findings if f.check == "spec-not-decomposed"}
    assert {f.evidence["project"] for f in failed.values()} == {"pyforge-guild"}
    assert failed["FTFLAG"].evidence["ids"] == ["FTFLAG-CAP-1"]
    assert "the covers of pyforge-doctor could not be read" in failed["FTFLAG"].message
    # CHNSTN-CAP-1 is covered only by the doctor's unread entry, so it reads as uncovered, and the message says why.
    assert failed["CHNSTN"].evidence["ids"] == ["CHNSTN-CAP-1"]
    assert exit_code_for(findings) != 0


def test_two_initiatives_are_reported_independently(tmp_path: Path) -> None:
    _build(
        tmp_path,
        _program(
            doctor_body=DOCTOR_TICKET + "- DOCTOR-CAP-3: uncovered\n",
            guild_body=GUILD_TICKET + "- FTFLAG-CAP-1: uncovered\n",
        ),
    )
    findings = board.gather_chain_completeness(tmp_path)
    assert sorted(f.evidence["project"] for f in findings if f.check == "spec-not-decomposed") == [
        "pyforge-doctor",
        "pyforge-guild",
    ]


# --- INV-C: the board line, where one exists ------------------------------------------------------------------------


def test_a_board_line_diverging_from_the_entries_fails(tmp_path: Path) -> None:
    _build(tmp_path)
    _write_data_js(_data_js(tmp_path), {"doctor": {"epics": [{"stories": [["1.1", "done"], ["1.2", "done"]]}]}})
    finding = _one(board.gather_chain_completeness(tmp_path), "board-diverges-from-ledger")
    assert finding.evidence["inv"] == "INV-C"
    assert finding.evidence["status"] == "board 2/2 vs ledger 1/3"


def test_a_board_line_matching_the_entries_passes_and_says_the_board_was_read(tmp_path: Path) -> None:
    _build(tmp_path)
    stories = [["1.1", "done"], ["1.2", "backlog"], ["1.3", "planned"]]
    _write_data_js(_data_js(tmp_path), {"doctor": {"epics": [{"stories": stories}]}})
    (ok,) = board.gather_chain_completeness(tmp_path)
    assert ok.check == "chain-completeness"
    assert ok.evidence["board_read"] is True
    assert "board agree" in ok.message


@pytest.mark.parametrize("text", ["not a board", "window.DASHBOARD_DATA = {not json};", ""])
def test_an_unreadable_board_is_never_reported_as_agreement(tmp_path: Path, text: str) -> None:
    _build(tmp_path)
    _data_js(tmp_path).parent.mkdir(parents=True)
    _data_js(tmp_path).write_text(text, encoding="utf-8")
    (ok,) = board.gather_chain_completeness(tmp_path)
    assert ok.evidence["board_read"] is False
    assert "INV-C was NOT evaluated" in ok.message


@pytest.mark.parametrize(
    "projects",
    [
        {"doctor": None},
        {"doctor": {"epics": "not a list"}},
        {"doctor": {"epics": [None]}},
        {"doctor": {"epics": [{"stories": 7}]}},
        {"doctor": {"epics": [{"stories": {"a": 1}}]}},
        {"doctor": {"epics": [{"stories": [None]}]}},
        ["not", "a", "mapping"],
    ],
)
def test_a_malformed_board_line_hides_no_real_finding_and_fabricates_no_divergence(
    tmp_path: Path, projects: object
) -> None:
    """Carried from the v6 port's adversarial reviews: ``_board_lines`` runs outside the per-initiative isolation, so
    a board shape it does not expect must drop that station's line, never collapse the gather into one WARN or
    report a 0/0 divergence."""
    _build(tmp_path, _program(guild_body=GUILD_TICKET + "- FTFLAG-CAP-1: uncovered\n"))
    _write_data_js(_data_js(tmp_path), projects)
    findings = board.gather_chain_completeness(tmp_path)
    assert _checks(findings) == ["spec-not-decomposed"], [(f.check, f.message) for f in findings]


def test_an_empty_epics_list_is_skipped_and_an_empty_story_slot_still_counts(tmp_path: Path) -> None:
    _build(tmp_path)
    _write_data_js(_data_js(tmp_path), {"doctor": {"epics": []}})
    assert _checks(board.gather_chain_completeness(tmp_path)) == ["chain-completeness"]
    _write_data_js(_data_js(tmp_path), {"doctor": {"epics": [{"stories": [["1.1", "done"], [], []]}]}})
    assert _checks(board.gather_chain_completeness(tmp_path)) == ["chain-completeness"]
    _write_data_js(_data_js(tmp_path), {"doctor": {"epics": [{"stories": [["1.1", "done"], []]}]}})
    assert _one(board.gather_chain_completeness(tmp_path), "board-diverges-from-ledger").evidence["status"] == (
        "board 1/2 vs ledger 1/3"
    )


def test_the_store_is_read_through_the_adapter(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """The gather asks ``sources/store.py`` for the initiatives; a store the adapter cannot read is the one
    unevaluable WARN the adapter writes."""
    _build(tmp_path)

    def _refuse(root: Path) -> tuple[str, ...]:
        raise store.StoreUnavailable("planted")

    monkeypatch.setattr(store, "initiatives", _refuse)
    (finding,) = board.gather_chain_completeness(tmp_path)
    assert finding.check == "chain-completeness-unevaluable"
    assert finding.evidence["reason"] == "planted"


def test_a_store_that_holds_no_initiative_is_one_unevaluable_warn_never_an_ok(tmp_path: Path) -> None:
    """Doctor Story 84.5 (DW-doctor-83-2-6): the program's ``tickets/`` folder with no initiative folder in it holds no
    subject, so the gather is one cannot-evaluate WARN, never an OK over nothing (Story 56.4, DOCTOR-CAP-93)."""
    planning_store.initiative_dir(tmp_path, "guild").parent.mkdir(parents=True)
    (finding,) = board.gather_chain_completeness(tmp_path)
    assert (finding.check, finding.status) == ("chain-completeness-unevaluable", DoctorStatus.WARN)
    assert finding.evidence[UNEVALUABLE_EVIDENCE_KEY] is True
    assert "holds no initiative" in finding.message


def test_each_initiative_s_tickets_are_read_once_per_run(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Doctor Story 84.5 (DW-doctor-83-2-8): ``entries`` and ``unjoined_plans`` share one read of an initiative's
    tickets through core's ``read_statuses``, which each ran again before; the findings do not move."""
    _build(tmp_path)
    before = _checks(board.gather_chain_completeness(tmp_path))
    assert "chain-completeness-unevaluable" not in before
    calls: list[str] = []
    real = ticket_tree.read_statuses

    def counting(root: Path, initiative: str):
        calls.append(initiative)
        return real(root, initiative)

    monkeypatch.setattr(ticket_tree, "read_statuses", counting)
    assert _checks(board.gather_chain_completeness(tmp_path)) == before
    assert sorted(calls) == ["doctor", "guild"]


# --- the v6 citation parsers are gone (doctor Story 84.5, DW-doctor-83-2-5 and DW-doctor-83-15) -----------------------


@pytest.mark.parametrize(
    "name",
    [
        "_cited_cap_ids_by_spec",
        "_spec_slug_anchor_pattern",
        "_expand_cap_token",
        "_CAP_CITATION_RE",
        "bisect",
    ],
)
def test_board_keeps_no_v6_citation_parser(name: str) -> None:
    """The v6 parsers that scoped a ``CAP-<n>`` citation in PRD or epics prose to its Spec had no caller after doctor
    Stories 83.2 and 83.3 (a cover names a prefixed id verbatim on the ticket tree), so board keeps none of them, nor
    ``bisect``, which only their citation window used; the constants ``capability_effect`` still imports from board
    stay."""
    assert not hasattr(board, name), f"board.{name} is a v6 citation parser no caller reaches"


# --- Parked and Dropped Notes lines (doctor Story 84.7, DOCTOR-CAP-108) ----------------------------------------------

#: The Notes an operator's parked or dropped ruling writes on an initiative's ticket.
PARKED_NOTES = "\n## Notes\n\n- Parked: DOCTOR-CAP-3 — operator ruling, a fixture\n"
DROPPED_NOTES = "\n## Notes\n\n- Dropped: DOCTOR-CAP-3 — operator ruling, a fixture\n"


def test_a_capability_line_the_initiative_parks_is_not_reported_uncovered(tmp_path: Path) -> None:
    """DOCTOR-CAP-108: a capability line no cover names, which the initiative's own Notes park, is no finding."""
    body = DOCTOR_TICKET + "- DOCTOR-CAP-3: A capability no cover names\n" + PARKED_NOTES
    _build(tmp_path, _program(doctor_body=body))
    findings = board.gather_chain_completeness(tmp_path)
    assert _checks(findings) == ["chain-completeness"], [(f.check, f.message) for f in findings]
    assert findings[0].status is DoctorStatus.OK


def test_a_capability_line_the_initiative_drops_is_not_reported_uncovered(tmp_path: Path) -> None:
    """DOCTOR-CAP-108: the same exemption for a ``Dropped:`` line, which tickets.py reads as a park."""
    body = DOCTOR_TICKET + "- DOCTOR-CAP-3: A capability no cover names\n" + DROPPED_NOTES
    _build(tmp_path, _program(doctor_body=body))
    assert _checks(board.gather_chain_completeness(tmp_path)) == ["chain-completeness"]


def test_a_parked_line_names_several_ids_as_tickets_py_reads_them(tmp_path: Path) -> None:
    """DOCTOR-CAP-108: a ``Parked:`` line names ids separated by commas and ``and``; each one is exempt and an id
    the line does not name is still reported."""
    notes = "\n## Notes\n\n- Parked: DOCTOR-CAP-3, DOCTOR-CAP-4 and DOCTOR-CAP-5 — operator ruling, a fixture\n"
    body = (
        DOCTOR_TICKET
        + "- DOCTOR-CAP-3: parked\n- DOCTOR-CAP-4: parked\n- DOCTOR-CAP-5: parked\n- DOCTOR-CAP-6: not parked\n"
        + notes
    )
    _build(tmp_path, _program(doctor_body=body))
    finding = _one(board.gather_chain_completeness(tmp_path), "spec-not-decomposed")
    assert finding.evidence["ids"] == ["DOCTOR-CAP-6"]


def test_a_line_parked_on_another_initiative_exempts_nothing(tmp_path: Path) -> None:
    """DOCTOR-CAP-108: a ``Parked:`` line on the guild's ticket names doctor's capability; the exemption is the
    ticket's own, as tickets.py's trace reads it, so doctor's line stays uncovered."""
    body = DOCTOR_TICKET + "- DOCTOR-CAP-3: A capability no cover names\n"
    _build(tmp_path, _program(doctor_body=body, guild_body=GUILD_TICKET + PARKED_NOTES))
    finding = _one(board.gather_chain_completeness(tmp_path), "spec-not-decomposed")
    assert finding.evidence["ids"] == ["DOCTOR-CAP-3"]
