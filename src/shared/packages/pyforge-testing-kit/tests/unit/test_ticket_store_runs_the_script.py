"""The ticket tree's own script reads a store the kit built (marshal Story 139.3, TEST-CAP-8).

Live-tree half: each case copies the installed ``_bmad/method/scripts/tickets.py`` (with its folder) from this
checkout into a built store with ``install_tickets_script`` and runs it through ``pyforge.core.ticket_tree``, so the
module carries ``pytestmark = pytest.mark.live_tree``. It holds that ``status`` exits 0 for the program and for each
initiative built, a station's and the guild's, that ``find`` resolves each reference, that the script's rows give the
statuses the reader gives, and that a story file carrying ``surface``, ``difficulty`` and a flag block in its
frontmatter, and a plan carrying them, do not make ``status`` fail (operator ruling 2026-12-07 (ag): 'Story file
frontmatter (Recommended)'). Were the script to refuse those keys, the last case reds naming the script's error: the
Story stops there and reports it, since (ag) rules the home.

The script runs through ``uv`` as its own header asks; a machine without ``uv`` on ``PATH`` fails these cases with
``TicketTreeError`` ("could not run"), never a skip.
"""

from __future__ import annotations

from pathlib import Path

import pytest
from pyforge.core import planning_store, ticket_tree

from pyforge.testing_kit.ticket_store import Entry, Epic, Initiative, Plan, build_store, install_tickets_script

pytestmark = pytest.mark.live_tree


def _repo_root() -> Path:
    here = Path(__file__).resolve()
    for candidate in here.parents:
        if (candidate / "pixi.toml").is_file() and (candidate / ".claude").is_dir():
            return candidate
    raise AssertionError("could not locate repo root (pixi.toml + .claude)")


FLAG = {
    "key": "pyforge.marshal.example",
    "provider": "openfeature-file",
    "default": {"production": "off", "staging": "on", "dev": "on"},
    "scope": "global",
    "fallback": "the verb is listed and refuses",
}
DECLARED = {"surface": ["src/a.py", "src/b.py"], "difficulty": "high", "flag": FLAG}

INITIATIVES = [
    Initiative(
        "marshal",
        epics=(
            Epic(
                1,
                "The resolver",
                entries=(
                    Entry(1, "Build the resolver", v6_key="1-1-a", story=DECLARED, plan=Plan("done", DECLARED)),
                    Entry(2, "Build the reader", after=(1,), risk="medium", v6_key="1-2-b", story=DECLARED),
                    Entry(3, "Wire the guard", after=(1, "2.1"), notes=("needs: doctor:1.1",)),
                ),
            ),
            Epic(
                2,
                "The loop homes",
                entries=(
                    Entry(1, "Park the loop homes", story={}, plan=Plan("in-review", DECLARED)),
                    Entry(
                        2,
                        "Refuse by name",
                        plan=Plan("blocked", {"blocked_at": "2026-12-12", "blocked_reason": "waits"}),
                    ),
                ),
            ),
        ),
    ),
    Initiative("pyforge-doctor", epics=(Epic(1, "Readers", entries=(Entry(1, "Read the tree", story=DECLARED),)),)),
    Initiative("guild"),
]


@pytest.fixture(scope="module")
def built(tmp_path_factory):
    root = tmp_path_factory.mktemp("store")
    store = build_store(root, INITIATIVES)
    install_tickets_script(root, _repo_root())
    return store


def test_status_exits_0_for_the_program_and_lists_each_initiative(built):
    payload = ticket_tree.program_status(built.root)
    assert {row["folder"] for row in payload["initiatives"]} == {folder.name for folder in built.initiatives.values()}


@pytest.mark.parametrize("name", ["marshal", "doctor", "guild"])
def test_status_exits_0_for_each_initiative(built, name):
    payload = ticket_tree.status(built.root, name)
    assert payload["folder"] == planning_store.initiative_dir(built.root, name).name


@pytest.mark.parametrize("name", ["marshal", "doctor"])
def test_find_resolves_each_reference(built, name):
    refs = [row.ref for row in ticket_tree.read_statuses(built.root, name)]
    assert refs
    for ref in refs:
        assert ticket_tree.find(built.root, name, ref)["ref"] == ref


@pytest.mark.parametrize("name", ["marshal", "doctor", "guild"])
def test_the_scripts_rows_give_the_statuses_the_reader_gives(built, name):
    script = {row["ref"]: row["status"] or row["state"] for row in ticket_tree.status(built.root, name)["tickets"]}
    assert script == {row.ref: row.status for row in ticket_tree.read_statuses(built.root, name)}


def test_a_story_file_and_a_plan_carrying_surface_difficulty_and_a_flag_block_do_not_fail_status(built):
    payload = ticket_tree.status(built.root, "marshal")
    rows = {row["ref"]: row for row in payload["tickets"]}
    assert (rows["1.1"]["status"], rows["1.2"]["state"], rows["2.1"]["status"]) == ("done", "backlog", "in-review")
    assert rows["2.2"]["status"] == "blocked"
    assert not payload.get("problems"), payload.get("problems")


# -- marshal Story 139.23: a store that uses every field a reader's fixture needs ----------------------------------

DEFERRED = [
    {"summary": "a finding", "evidence": "`src/a.py:1` reads it", "location": "src/a.py:1", "severity": "minor"}
]
DOCTOR_TICKET = {
    "parent": "program-pyforge",
    "status": "in-progress",
    "surface": {"spec-pyforge-doctor": ["src/doctor/"]},
    "surface-drift-exclude": {"spec-pyforge-doctor": []},
    "owner-dream": {"spec-pyforge-doctor": "docs/dreams/pyforge-example.md"},
    "covers-dreams": {"spec-pyforge-doctor": ["2026-12-06"]},
}
DOCTOR_REQUIREMENTS = (
    "## Requirements\n\n"
    "- DOCTOR-CAP-1: the adapter hands a source the initiative's folder\n"
    "  verified: 2026-12-12 `src/a.py:1` holds it\n"
    "- DOCTOR-CAP-2: the guard names every retired path\n"
    "- DOCTOR-REQ-1 (FR-37): every source reaches the store through one adapter\n"
)

PRD = "prd-pyforge-doctor-2026-07-17"

READER_INITIATIVES = [
    Initiative(
        "doctor",
        frontmatter=DOCTOR_TICKET,
        body=DOCTOR_REQUIREMENTS,
        memlog="---\ntopic: pyforge-doctor\n---\n\n- (decision) 2026-12-12: one adapter.\n",
        deferred_work="# Deferred Work\n\n## DW-1-1-1 — a row\n",
        files={
            "archive-v6/epics.md": "# v6 epics\n",
            "archive-v6/.memlog.md": "- (decision) 2026-07-25: the v6 memlog.\n",
            "archive-v6/retros/epic-1-retro-2026-07-25.md": "# Epic 1 retrospective\n",
            "spec-pyforge-doctor/contract.md": "# Contract\n",
            "research-readers/research-readers.md": "---\ntype: research\n---\n\n# Research\n",
            f"{PRD}/{PRD}.md": "---\ntype: prd\nstatus: final\n---\n\n# PRD\n\nThe readers' requirements.\n",
        },
        epics=(
            Epic(
                1,
                "Readers",
                covers=("DOCTOR-CAP-1", "DOCTOR-REQ-1"),
                frontmatter={"parent": "initiative-pyforge-doctor", "status": "in-progress", "risk": "low"},
                body="## Description\n\nThe readers.\n",
                files={
                    ".memlog.md": "- (decision) 2026-12-12: the epic's memlog.\n",
                    "epic-readers-retrospective.md": "---\nepic: epic-readers\n---\n\n# Retrospective\n",
                    "tickets/story-read-the-plans-plan.patch": "diff --git a/x b/x\n",
                    "ux-readers/ux-readers.md": "---\ntype: ux\n---\n\n# UX\n",
                },
                entries=(
                    Entry(
                        1,
                        "Read the ticket",
                        covers=("DOCTOR-CAP-1",),
                        description="the adapter reads the ticket",
                        verify="the unit test exits 0",
                        story=DECLARED,
                        plan=Plan("done", {"deferred": DEFERRED}, body="## Intent\n\nDOCTOR-CAP-1 is read.\n"),
                    ),
                    Entry(
                        2,
                        "Read the plans",
                        after=(1,),
                        covers=("DOCTOR-REQ-1",),
                        description="the reader reads each plan",
                        verify="`tickets.py find` gives both",
                        plan=Plan("built", body="## Intent\n\nDOCTOR-REQ-1 is read.\n"),
                    ),
                    Entry(3, "A leaf no table lists", story={}, listed=False),
                ),
            ),
            Epic(
                2,
                "The guard",
                covers=("DOCTOR-CAP-2",),
                entries=(
                    Entry(
                        1,
                        "Name the paths",
                        covers=("DOCTOR-CAP-2",),
                        plan=Plan(
                            "blocked",
                            {"blocked_at": "2026-12-12", "blocked_reason": "waits"},
                            body="DOCTOR-CAP-2 waits.",
                        ),
                    ),
                ),
            ),
        ),
    ),
    Initiative(
        "guild",
        frontmatter={"surface": {"spec-one-chain-per-station": ["docs/example/"], "spec-pyforge-charter": []}},
        body="## Requirements\n\n- CHNSTN-CAP-1: one chain per station\n- GLDCHR-CAP-1: the charter holds\n",
    ),
]


@pytest.fixture(scope="module")
def reader_built(tmp_path_factory):
    root = tmp_path_factory.mktemp("reader-store")
    store = build_store(root, READER_INITIATIVES, files={"migration-v6-v7/migration-v6-v7.md": "# Migration\n"})
    install_tickets_script(root, _repo_root())
    return store


def test_status_reports_no_problem_on_a_store_that_uses_every_reader_field(reader_built):
    assert not ticket_tree.program_status(reader_built.root).get("problems")
    for name in ("doctor", "guild"):
        payload = ticket_tree.status(reader_built.root, name)
        assert payload["folder"] == planning_store.initiative_dir(reader_built.root, name).name
        assert not payload.get("problems"), payload.get("problems")


def test_status_lists_a_run_folder_by_its_main_file_and_reads_past_the_memlogs_and_the_archive(reader_built):
    payload = ticket_tree.status(reader_built.root, "doctor")
    run = {"path": f"{PRD}/{PRD}.md", "template": "prd", "status": "final"}
    assert run in payload["unadopted_runs"], payload["unadopted_runs"]
    folder = reader_built.epics["doctor:1"]
    assert (folder / ".memlog.md").is_file() and (folder / f"{folder.name}-retrospective.md").is_file()
    archive = reader_built.initiatives["doctor"] / "archive-v6"
    assert (archive / ".memlog.md").is_file() and (archive / "retros" / "epic-1-retro-2026-07-25.md").is_file()


def test_trace_declares_each_requirement_id_written_and_reads_each_cover_given(reader_built):
    doctor = ticket_tree.trace(reader_built.root, "doctor")
    assert doctor["declared_ids"] == ["DOCTOR-CAP-1", "DOCTOR-CAP-2", "DOCTOR-REQ-1"]
    assert (doctor["uncovered_ids"], doctor["dangling_covers"], doctor["covers_drift"]) == ([], [], [])
    assert [plan["missing_ids"] for epic in doctor["epics"] for plan in epic["plan_coverage"]] == [[], [], []]
    guild = ticket_tree.trace(reader_built.root, "guild")
    assert guild["declared_ids"] == ["CHNSTN-CAP-1", "GLDCHR-CAP-1"]
    assert guild["uncovered_ids"] == ["CHNSTN-CAP-1", "GLDCHR-CAP-1"]


def test_find_still_resolves_each_reference_of_a_store_that_uses_every_reader_field(reader_built):
    refs = [row.ref for row in ticket_tree.read_statuses(reader_built.root, "doctor")]
    assert refs == ["1.1", "1.2", "1.3", "2.1"]
    for ref in refs:
        assert ticket_tree.find(reader_built.root, "doctor", ref)["ref"] == ref


def test_find_gives_an_entrys_description_and_verify_as_written(reader_built):
    # The script reads the entry's copy only while no story file holds the text: 1.2 has none, 1.1 has one.
    found = ticket_tree.find(reader_built.root, "doctor", "1.2")
    assert (found["description"], found["verify"]) == ("the reader reads each plan", "`tickets.py find` gives both")
    found = ticket_tree.find(reader_built.root, "doctor", "1.1")
    assert (found["description"], found["verify"]) == ("", "")


def test_the_scripts_rows_give_the_reader_statuses_on_a_store_that_uses_every_reader_field(reader_built):
    script = {
        row["ref"]: row["status"] or row["state"] for row in ticket_tree.status(reader_built.root, "doctor")["tickets"]
    }
    assert script == {row.ref: row.status for row in ticket_tree.read_statuses(reader_built.root, "doctor")}
    assert script == {"1.1": "done", "1.2": "built", "1.3": "backlog", "2.1": "blocked"}


# A plan no entry names and covers that disagree: the script reports each, which is what a reader's test plants them
# for; the store is built apart so the store above stays free of problems.

PLANTED = [
    Initiative(
        "marshal",
        body="## Requirements\n\n- MARSHL-CAP-1: the builder writes it\n",
        epics=(
            Epic(
                1,
                "Planted",
                covers=("MARSHL-CAP-1",),
                frontmatter={"covers": ["MARSHL-CAP-9"]},
                entries=(
                    Entry(1, "Kept", covers=("MARSHL-CAP-1",), plan=Plan("done", body="MARSHL-CAP-1 is built.")),
                    Entry(7, "Gone", plan=Plan("done"), listed=False),
                ),
            ),
        ),
    ),
]


@pytest.fixture(scope="module")
def planted_built(tmp_path_factory):
    root = tmp_path_factory.mktemp("planted-store")
    store = build_store(root, PLANTED)
    install_tickets_script(root, _repo_root())
    return store


def test_a_plan_no_entry_names_is_the_one_problem_status_lists(planted_built):
    payload = ticket_tree.status(planted_built.root, "marshal")
    assert payload["problems"] == [
        "epic-planted/tickets/story-gone-plan.md: ticket 7 names no entry or leaf file in epic-planted/tickets; skipped"
    ]
    assert [row["ref"] for row in payload["tickets"]] == ["1.1"]


def test_trace_reports_a_cover_no_requirement_declares_and_the_epics_two_places_disagreeing(planted_built):
    payload = ticket_tree.trace(planted_built.root, "marshal")
    assert payload["declared_ids"] == ["MARSHL-CAP-1"]
    assert payload["dangling_covers"] == [{"ref": "epic-planted", "missing": ["MARSHL-CAP-9"]}]
    assert payload["covers_drift"] == [
        {
            "ref": "epic-planted",
            "file": "epic-planted/epic-planted.md",
            "entry": ["MARSHL-CAP-1"],
            "leaf": ["MARSHL-CAP-9"],
        }
    ]
