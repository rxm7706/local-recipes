"""The builder writes what a reader's fixture needs (marshal Story 139.23, TEST-CAP-8).

Package half: each case builds a store under ``tmp_path`` with the fields Story 139.23 adds and holds what was written
by its shape, read back with ``tomllib`` and the text of each file. The fields are the ones the reader Stories need
(doctor's Epic 83, scribe's Story 44.1, herald's Epic 74, steward's Epic 165): the initiative ticket's frontmatter
(the mappings by Spec slug among it) and body (its requirement lines, a ``verified:`` line under one), ``covers`` on
an epic and an entry, an entry table's other keys, a plan's body, frontmatter values that are lists of mappings (a
plan's ``deferred:`` list), the initiative's ``.memlog.md`` and ``deferred-work-ledger.md``; then an epic file's
frontmatter and body, an entry no ``[[entry]]`` table lists (a plan no entry names), and files by a path relative to
the program's folder, an initiative or an epic's folder (a retrospective, a plan's patch, companion and run folders,
``archive-v6/``, ``migration-v6-v7/``), a path that leaves its folder refused. The module imports nothing but the
standard library, ``pytest``, the kit and ``pyforge-core``.
"""

from __future__ import annotations

import re
import subprocess
import tomllib
from dataclasses import MISSING, fields
from pathlib import Path

import pytest
from pyforge.core import planning_store, ticket_tree

from pyforge.testing_kit.ticket_store import BuiltStore, Entry, Epic, Initiative, Plan, build_store

SURFACE = {
    "spec-pyforge-doctor": ["src/doctor/", "docs/example/doctor.md"],
    "spec-pyforge-doctor-extra": [],
}
TICKET_FRONTMATTER = {
    "parent": "program-pyforge",
    "status": "in-progress",
    "surface": SURFACE,
    "surface-drift-exclude": {"spec-pyforge-doctor": ["docs/generated/**"]},
    "owner-dream": {"spec-pyforge-doctor": "docs/dreams/pyforge-example.md"},
    "covers-dreams": {"spec-pyforge-doctor": ["2026-12-06"]},
}
REQUIREMENTS = """
## Requirements

- DOCTOR-CAP-1: the adapter hands a source the initiative's folder
  verified: 2026-12-12 `src/a.py:1` holds it
- DOCTOR-CAP-2: the guard names every retired path
- DOCTOR-REQ-1 (FR-37): every source reaches the store through one adapter

"""
DEFERRED = [
    {
        "summary": "a finding outside the Surface",
        "evidence": "`src/a.py:1` reads it\non two lines",
        "location": "src/a.py:1",
        "severity": "minor",
    }
]
MEMLOG = "---\ntopic: pyforge-doctor\n---\n\n- (decision) 2026-12-12: the adapter is one module.\n"
LEDGER = "# Deferred Work\n\n## DW-1-1-1 — a row\n\n- summary: a row\n"


def _doctor() -> Initiative:
    return Initiative(
        "doctor",
        epics=(
            Epic(
                1,
                "Readers",
                covers=("DOCTOR-CAP-1", "DOCTOR-REQ-1"),
                entries=(
                    Entry(
                        1,
                        "Read the ticket",
                        risk="low",
                        v6_key="83-1-read-the-ticket",
                        covers=("DOCTOR-CAP-1",),
                        description="the adapter reads the ticket",
                        verify="the unit test exits 0",
                        table={"hitl": False},
                        plan=Plan("done", {"deferred": DEFERRED}, body="## Intent\n\nRead the ticket.\n"),
                    ),
                    Entry(2, "Read the plans", after=(1,), covers=("DOCTOR-REQ-1",), story={}),
                ),
            ),
        ),
        frontmatter=TICKET_FRONTMATTER,
        body=REQUIREMENTS,
        memlog=MEMLOG,
        deferred_work=LEDGER,
    )


def _toml(path: Path) -> dict:
    return tomllib.loads(path.read_text(encoding="utf-8"))


def _frontmatter(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    assert text.startswith("---\n"), path
    return text[4:].split("\n---\n", 1)[0].splitlines()


def _ticket(folder: Path) -> Path:
    return folder / f"{folder.name}.md"


@pytest.fixture
def no_process(monkeypatch):
    def refuse(*args, **kwargs):
        raise AssertionError("the builder started a process")

    monkeypatch.setattr(subprocess, "run", refuse)
    monkeypatch.setattr(subprocess, "Popen", refuse)


@pytest.fixture
def built(tmp_path, no_process) -> BuiltStore:
    return build_store(tmp_path, [_doctor(), Initiative("guild")])


def test_the_initiative_ticket_carries_its_frontmatter_after_type_and_title(built):
    assert _frontmatter(_ticket(built.initiatives["doctor"])) == [
        "type: initiative",
        'title: "Doctor (kit)"',
        'parent: "program-pyforge"',
        'status: "in-progress"',
        "surface:",
        '  spec-pyforge-doctor: ["src/doctor/", "docs/example/doctor.md"]',
        "  spec-pyforge-doctor-extra: []",
        "surface-drift-exclude:",
        '  spec-pyforge-doctor: ["docs/generated/**"]',
        "owner-dream:",
        '  spec-pyforge-doctor: "docs/dreams/pyforge-example.md"',
        "covers-dreams:",
        '  spec-pyforge-doctor: ["2026-12-06"]',
    ]


def test_the_initiative_body_follows_its_heading_with_the_requirement_lines_as_written(built):
    text = _ticket(built.initiatives["doctor"]).read_text(encoding="utf-8")
    assert text.endswith(
        "---\n\n# Doctor (kit)\n\n## Requirements\n\n"
        "- DOCTOR-CAP-1: the adapter hands a source the initiative's folder\n"
        "  verified: 2026-12-12 `src/a.py:1` holds it\n"
        "- DOCTOR-CAP-2: the guard names every retired path\n"
        "- DOCTOR-REQ-1 (FR-37): every source reaches the store through one adapter\n"
    )


def test_an_initiative_with_no_new_field_holds_type_title_and_heading_only(built):
    assert _ticket(built.initiatives["guild"]).read_text(encoding="utf-8") == (
        '---\ntype: initiative\ntitle: "Guild (kit)"\n---\n\n# Guild (kit)\n'
    )


def test_a_frontmatter_key_named_type_or_title_replaces_it_in_its_place(tmp_path, no_process):
    initiative = Initiative("marshal", title="Marshal", frontmatter={"risk": "low", "title": "Other", "type": "epic"})
    built = build_store(tmp_path, [initiative])
    assert _frontmatter(_ticket(built.initiatives["marshal"])) == ['type: "epic"', 'title: "Other"', 'risk: "low"']


def test_an_epic_covers_are_written_in_its_table_and_in_its_file(built):
    folder = built.initiatives["doctor"]
    (table,) = _toml(folder / "tickets" / "tickets.toml")["epic"]
    assert table["covers"] == ["DOCTOR-CAP-1", "DOCTOR-REQ-1"]
    epic = folder / "tickets" / table["slug"]
    assert _frontmatter(epic / f"{table['slug']}.md") == [
        "type: epic",
        'title: "Readers"',
        'covers: ["DOCTOR-CAP-1", "DOCTOR-REQ-1"]',
    ]


def test_an_entry_carries_its_covers_description_verify_and_the_chosen_table_keys(built):
    folder = built.initiatives["doctor"] / "tickets" / "epic-readers" / "tickets"
    first, second = _toml(folder / "tickets.toml")["entry"]
    assert first == {
        "id": 1,
        "type": "story",
        "title": "Read the ticket",
        "description": "the adapter reads the ticket",
        "verify": "the unit test exits 0",
        "risk": "low",
        "v6_key": "83-1-read-the-ticket",
        "covers": ["DOCTOR-CAP-1"],
        "hitl": False,
    }
    assert (second["after"], second["covers"]) == ([1], ["DOCTOR-REQ-1"])


# The converted store's `tickets.toml` writes `description` and `verify` as strings right after `title`.
@pytest.mark.parametrize(
    ("chosen", "lines"),
    [
        ({}, []),
        (
            {"description": "`answer()` skips that node", "verify": "the unit test exits 0"},
            ['description = "`answer()` skips that node"', 'verify = "the unit test exits 0"'],
        ),
        ({"verify": "the unit test exits 0"}, ['verify = "the unit test exits 0"']),
        ({"description": "", "verify": ""}, ['description = ""', 'verify = ""']),
    ],
    ids=["neither", "both", "verify-only", "empty-strings"],
)
def test_an_entrys_description_and_verify_follow_its_title_and_none_writes_neither(tmp_path, no_process, chosen, lines):
    entry = Entry(1, "A", after=(2,), risk="low", covers=("MARSHL-CAP-1",), **chosen)
    build_store(tmp_path, [Initiative("marshal", epics=(Epic(1, "One", entries=(entry,)),))])
    path = planning_store.initiative_dir(tmp_path, "marshal") / "tickets" / "epic-one" / "tickets" / "tickets.toml"
    assert path.read_text(encoding="utf-8").splitlines() == [
        "[[entry]]",
        "id = 1",
        'type = "story"',
        'title = "A"',
        *lines,
        "after = [2]",
        'risk = "low"',
        'covers = ["MARSHL-CAP-1"]',
    ]


def test_a_chosen_table_key_replaces_one_the_builder_writes_in_its_place(tmp_path, no_process):
    epic = Epic(1, "One", entries=(Entry(1, "A", risk="low", table={"risk": "high", "hitl": True}),))
    build_store(tmp_path, [Initiative("marshal", epics=(epic,))])
    path = planning_store.initiative_dir(tmp_path, "marshal") / "tickets" / "epic-one" / "tickets" / "tickets.toml"
    assert path.read_text(encoding="utf-8") == (
        '[[entry]]\nid = 1\ntype = "story"\ntitle = "A"\nrisk = "high"\nhitl = true\n'
    )


def test_a_plan_writes_a_list_of_mappings_as_a_block_list_then_its_body(built):
    path = built.plans["doctor:1.1"]
    assert _frontmatter(path) == [
        'title: "Read the ticket"',
        "ticket: 1",
        'status: "done"',
        "deferred:",
        '  - summary: "a finding outside the Surface"',
        '    evidence: "`src/a.py:1` reads it\\non two lines"',
        '    location: "src/a.py:1"',
        '    severity: "minor"',
    ]
    assert path.read_text(encoding="utf-8").endswith('    severity: "minor"\n---\n\n## Intent\n\nRead the ticket.\n')


def test_a_list_that_holds_a_mapping_is_a_block_list_at_any_depth(tmp_path, no_process):
    value = [{"a": {"b": 1}, "c": [{"d": True}], "e": ["x", "y"]}, {}, [{"f": None}], "plain"]
    epic = Epic(1, "One", entries=(Entry(1, "A", plan=Plan("draft", {"items": value, "flat": ["p", 2, False]})),))
    built = build_store(tmp_path, [Initiative("marshal", epics=(epic,))])
    assert _frontmatter(built.plans["marshal:1.1"])[3:] == [
        "items:",
        "  - a:",
        "      b: 1",
        "    c:",
        "      - d: true",
        '    e: ["x", "y"]',
        "  - {}",
        "  -",
        "    - f: null",
        '  - "plain"',
        'flat: ["p", 2, false]',
    ]


def test_a_plan_with_no_body_ends_at_its_frontmatter(built):
    assert built.plans["doctor:1.1"].read_text(encoding="utf-8").count("---\n") == 2
    epic = Epic(1, "One", entries=(Entry(1, "A", plan=Plan("done")),))
    plain = build_store(built.root / "plain", [Initiative("marshal", epics=(epic,))])
    assert plain.plans["marshal:1.1"].read_text(encoding="utf-8").endswith('status: "done"\n---\n')


def test_the_memlog_and_the_deferred_work_ledger_sit_beside_the_initiative_ticket(built):
    folder = built.initiatives["doctor"]
    assert (folder / ".memlog.md").read_text(encoding="utf-8") == MEMLOG
    assert (folder / "deferred-work-ledger.md").read_text(encoding="utf-8") == LEDGER
    guild = built.initiatives["guild"]
    assert not (guild / ".memlog.md").exists() and not (guild / "deferred-work-ledger.md").exists()


def test_the_core_reader_reads_a_store_that_uses_the_new_fields(built, tmp_path):
    rows = ticket_tree.read_statuses(tmp_path, "doctor")
    assert [(r.ref, r.status, r.v6_key) for r in rows] == [
        ("1.1", "done", "83-1-read-the-ticket"),
        ("1.2", "backlog", None),
    ]


@pytest.mark.parametrize(
    ("initiative", "message"),
    [
        (lambda: Initiative("marshal", frontmatter={"no key": 1}), "plain name"),
        (lambda: Initiative("marshal", frontmatter={"surface": {"spec-a": 1.5}}), "is not a string"),
        (lambda: Initiative("marshal", frontmatter={"deferred": [{"bad key": "x"}]}), "plain name"),
        (
            lambda: Initiative("marshal", epics=(Epic(1, "A", entries=(Entry(1, "x", table={"no key": 1}),)),)),
            "plain name",
        ),
        (
            lambda: Initiative("marshal", epics=(Epic(1, "A", entries=(Entry(1, "x", table={"k": {"a": 1}}),)),)),
            "not a string",
        ),
    ],
)
def test_a_new_field_the_script_would_refuse_is_refused_before_it_is_written(tmp_path, initiative, message):
    with pytest.raises(ValueError, match=message):
        build_store(tmp_path, [initiative()])


_FIELDS_OF_139_3 = {
    Plan: ["status", "frontmatter"],
    Entry: ["id", "title", "type", "after", "risk", "notes", "v6_key", "story", "body", "plan"],
    Epic: ["id", "title", "entries", "slug", "description"],
    Initiative: ["name", "epics", "title"],
    BuiltStore: ["root", "store", "initiatives", "story_files", "plans"],
}


@pytest.mark.parametrize("cls", list(_FIELDS_OF_139_3), ids=lambda cls: cls.__name__)
def test_story_139_3s_fields_keep_their_order_and_each_new_one_has_a_default(cls):
    names = [f.name for f in fields(cls)]
    old = _FIELDS_OF_139_3[cls]
    assert names[: len(old)] == old
    new = [f for f in fields(cls)[len(old) :]]
    assert all(f.default is not MISSING or f.default_factory is not MISSING for f in new), [f.name for f in new]


# -- the second set: an epic file's frontmatter and body, a plan no entry names, files by relative path ---------------

RETRO = "---\nepic: epic-one\ndate: 2026-12-12\n---\n\n# Retrospective\n"
PATCH = "diff --git a/x b/x\n"


def _epic_with_files() -> Epic:
    return Epic(
        1,
        "One",
        slug="epic-one",
        covers=("R1",),
        frontmatter={"parent": "initiative-pyforge-doctor", "status": "in-progress", "risk": "low"},
        body="## Description\n\nThe readers.\n\n## Requirements\n\n- R1: one\n",
        entries=(
            Entry(1, "A", covers=("R1",), plan=Plan("in-review")),
            Entry(7, "Gone", plan=Plan("done", {"deferred": []}), listed=False),
            Entry(8, "Loose", story={}, listed=False),
        ),
        files={"epic-one-retrospective.md": RETRO, "tickets/story-a-plan.patch": PATCH, "ux-one/ux-one.md": "# UX\n"},
    )


@pytest.fixture
def with_files(tmp_path, no_process) -> BuiltStore:
    doctor = Initiative(
        "doctor",
        epics=(_epic_with_files(),),
        files={
            "archive-v6/epics.md": "# v6 epics\n",
            "spec-pyforge-doctor/contract.md": "# Contract\n",
            "research-one/research-one.md": "---\ntype: research\n---\n",
        },
    )
    return build_store(tmp_path, [doctor], files={"migration-v6-v7/migration-v6-v7.md": "# Migration\n"})


def test_an_epic_file_carries_its_frontmatter_after_its_covers_and_its_body_after_its_heading(with_files):
    path = with_files.epics["doctor:1"] / "epic-one.md"
    assert _frontmatter(path) == [
        "type: epic",
        'title: "One"',
        'covers: ["R1"]',
        'parent: "initiative-pyforge-doctor"',
        'status: "in-progress"',
        'risk: "low"',
    ]
    assert path.read_text(encoding="utf-8").endswith(
        "---\n\n# One\n\n## Description\n\nThe readers.\n\n## Requirements\n\n- R1: one\n"
    )


def test_a_covers_key_of_the_epic_frontmatter_replaces_the_written_one_in_its_place(tmp_path, no_process):
    built = build_store(
        tmp_path, [Initiative("marshal", epics=(Epic(1, "A", covers=("R1",), frontmatter={"covers": ["R2"]}),))]
    )
    (table,) = _toml(built.initiatives["marshal"] / "tickets" / "tickets.toml")["epic"]
    assert table["covers"] == ["R1"]
    assert _frontmatter(built.epics["marshal:1"] / "epic-a.md") == ["type: epic", 'title: "A"', 'covers: ["R2"]']


def test_the_built_store_maps_each_epic_to_its_folder(with_files, tmp_path):
    assert dict(with_files.epics) == {
        "doctor:1": planning_store.initiative_dir(tmp_path, "doctor") / "tickets" / "epic-one",
    }


def test_an_unlisted_entry_writes_its_plan_and_its_story_file_and_no_table(with_files, tmp_path):
    folder = with_files.epics["doctor:1"] / "tickets"
    assert [table["id"] for table in _toml(folder / "tickets.toml")["entry"]] == [1]
    assert _frontmatter(with_files.plans["doctor:1.7"])[:3] == ['title: "Gone"', "ticket: 7", 'status: "done"']
    assert with_files.story_files["doctor:1.8"].name == "story-loose.md"
    rows = ticket_tree.read_statuses(tmp_path, "doctor")
    assert [(r.ref, r.status) for r in rows] == [("1.1", "in-review"), ("1.8", "backlog")]


def test_an_epic_whose_every_entry_is_unlisted_has_no_breakdown(tmp_path, no_process):
    epic = Epic(1, "One", entries=(Entry(1, "A", plan=Plan("done"), listed=False),))
    built = build_store(tmp_path, [Initiative("marshal", epics=(epic,))])
    folder = built.epics["marshal:1"] / "tickets"
    assert sorted(p.name for p in folder.iterdir()) == ["story-a-plan.md"]


def test_files_are_written_with_their_text_beside_the_program_an_initiative_and_an_epic(with_files, tmp_path):
    store = planning_store.store_root(tmp_path)
    folder = planning_store.initiative_dir(tmp_path, "doctor")
    epic = folder / "tickets" / "epic-one"
    written = {
        store / "migration-v6-v7" / "migration-v6-v7.md": "# Migration\n",
        folder / "archive-v6" / "epics.md": "# v6 epics\n",
        folder / "spec-pyforge-doctor" / "contract.md": "# Contract\n",
        folder / "research-one" / "research-one.md": "---\ntype: research\n---\n",
        epic / "epic-one-retrospective.md": RETRO,
        epic / "tickets" / "story-a-plan.patch": PATCH,
        epic / "ux-one" / "ux-one.md": "# UX\n",
    }
    assert {path: path.read_text(encoding="utf-8") for path in written} == written


def test_a_file_path_that_names_a_file_the_builder_writes_replaces_it(tmp_path, no_process):
    epic = Epic(1, "One", entries=(Entry(1, "A"),), files={"tickets/tickets.toml": "[[entry]]\nid = 9\n"})
    built = build_store(tmp_path, [Initiative("marshal", epics=(epic,))])
    assert (built.epics["marshal:1"] / "tickets" / "tickets.toml").read_text(encoding="utf-8") == "[[entry]]\nid = 9\n"


_LEAVING = ["../outside.md", "a/../../outside.md", "<absolute>", "", ".", "a/.."]


@pytest.mark.parametrize("path", _LEAVING)
@pytest.mark.parametrize("level", ["program", "initiative", "epic"])
def test_a_file_path_that_leaves_its_folder_is_refused_naming_the_path(tmp_path, no_process, level, path):
    path = str(tmp_path / "outside.md") if path == "<absolute>" else path
    initiative = Initiative("marshal", files={path: "x\n"} if level == "initiative" else {})
    if level == "epic":
        initiative = Initiative("marshal", epics=(Epic(1, "One", files={path: "x\n"}),))
    with pytest.raises(ValueError, match=re.escape(repr(path))):
        build_store(tmp_path / "root", [initiative], files={path: "x\n"} if level == "program" else None)
    assert not list(tmp_path.rglob("outside.md"))


def test_a_file_whose_text_is_not_a_string_is_refused(tmp_path, no_process):
    with pytest.raises(ValueError, match="'a.md'"):
        build_store(tmp_path, [Initiative("marshal", files={"a.md": b"bytes"})])  # type: ignore[dict-item]
