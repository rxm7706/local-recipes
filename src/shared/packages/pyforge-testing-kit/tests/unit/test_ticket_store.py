"""``pyforge.testing_kit.ticket_store`` writes the layout the ticket tree's script reads (marshal Story 139.3,
TEST-CAP-8).

Package half: every case builds a store under ``tmp_path`` and holds what was written by its shape, read back with
``tomllib`` and the text of each frontmatter, and with ``pyforge.core.ticket_tree``'s reader, which starts no process.
The module imports nothing but the standard library, ``pytest``, the kit and ``pyforge-core``
(``tests/meta/test_ticket_store_imports.py`` holds that). The script itself runs on a built store in
``test_ticket_store_runs_the_script.py``, the live-tree half.
"""

from __future__ import annotations

import subprocess
import tomllib
from pathlib import Path

import pytest
from pyforge.core import planning_store, ticket_tree
from pyforge.core.planning_store import PlanningStoreError

from pyforge.testing_kit.ticket_store import (
    BuiltStore,
    Entry,
    Epic,
    Initiative,
    Plan,
    build_store,
    install_tickets_script,
)

FLAG = {
    "key": "pyforge.marshal.example",
    "provider": "openfeature-file",
    "default": {"production": "off", "staging": "on", "dev": "on"},
    "scope": "global",
}

MARSHAL = Initiative(
    "marshal",
    epics=(
        Epic(
            1,
            "The resolver",
            entries=(
                Entry(
                    1,
                    "Build the resolver",
                    ledger_key="1-1-build-the-resolver",
                    risk="low",
                    notes=("needs: doctor:1.1",),
                    story={"surface": ["src/a.py", "src/b.py"], "difficulty": "high", "flag": FLAG},
                    plan=Plan("done", {"surface": ["src/a.py"], "difficulty": "high", "flag": FLAG}),
                ),
                Entry(2, "Build the reader", after=(1,), ledger_key="1-2-build-the-reader", story={}),
                Entry(3, "Wire the guard", after=(1, "2.1")),
            ),
        ),
        Epic(
            2,
            "The loop homes",
            slug="epic-loop-homes",
            entries=(
                Entry(
                    1,
                    "Park the loop homes",
                    ledger_key="2-1-park-the-loop-homes",
                    plan=Plan("blocked", {"blocked_at": "2026-12-12", "blocked_reason": "waits on a ticket mode"}),
                ),
            ),
        ),
    ),
)


def _toml(path: Path) -> dict:
    return tomllib.loads(path.read_text(encoding="utf-8"))


def _frontmatter(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    assert text.startswith("---\n"), path
    return text[4:].split("\n---\n", 1)[0].splitlines()


@pytest.fixture
def no_process(monkeypatch):
    def refuse(*args, **kwargs):
        raise AssertionError("the builder started a process")

    monkeypatch.setattr(subprocess, "run", refuse)
    monkeypatch.setattr(subprocess, "Popen", refuse)


@pytest.fixture
def built(tmp_path, no_process) -> BuiltStore:
    return build_store(tmp_path, [MARSHAL, Initiative("guild")])


def test_the_program_file_and_its_tickets_toml_list_the_initiatives_in_order(built, tmp_path):
    store = planning_store.store_root(tmp_path)
    assert built.store == store
    assert _frontmatter(store / f"{store.name}.md")[0] == "type: program"
    tables = _toml(store / "tickets" / "tickets.toml")["initiative"]
    assert [(t["id"], t["slug"]) for t in tables] == [
        (1, planning_store.initiative_dir(tmp_path, "marshal").name),
        (2, planning_store.initiative_dir(tmp_path, "guild").name),
    ]


def test_each_initiative_is_where_the_resolver_says(built, tmp_path):
    assert dict(built.initiatives) == {
        "marshal": planning_store.initiative_dir(tmp_path, "marshal"),
        "guild": planning_store.initiative_dir(tmp_path, "guild"),
    }
    for folder in built.initiatives.values():
        assert _frontmatter(folder / f"{folder.name}.md")[0] == "type: initiative"
        assert (folder / "tickets").is_dir()


def test_an_initiative_lists_its_epics_and_each_epic_has_its_folder(built):
    folder = built.initiatives["marshal"]
    tables = _toml(folder / "tickets" / "tickets.toml")["epic"]
    assert [(t["id"], t["slug"], t["title"]) for t in tables] == [
        (1, "epic-the-resolver", "The resolver"),
        (2, "epic-loop-homes", "The loop homes"),
    ]
    for table in tables:
        epic = folder / "tickets" / table["slug"]
        assert _frontmatter(epic / f"{table['slug']}.md")[0] == "type: epic"


def test_an_initiative_with_no_epic_has_no_breakdown(built):
    assert not (built.initiatives["guild"] / "tickets" / "tickets.toml").exists()


def test_an_entry_carries_its_after_risk_notes_and_ledger_key(built):
    epic = built.initiatives["marshal"] / "tickets" / "epic-the-resolver"
    entries = _toml(epic / "tickets" / "tickets.toml")["entry"]
    assert entries[0] == {
        "id": 1,
        "type": "story",
        "title": "Build the resolver",
        "risk": "low",
        "notes": ["needs: doctor:1.1"],
        "ledger_key": "1-1-build-the-resolver",
    }
    assert entries[1]["after"] == [1]
    assert entries[2]["after"] == [1, "2.1"]
    assert "ledger_key" not in entries[2]


def test_a_story_file_carries_the_keys_pull_writes_then_the_chosen_ones(built):
    path = built.story_files["marshal:1.1"]
    assert path.name == "story-build-the-resolver.md"
    assert path.parent == built.initiatives["marshal"] / "tickets" / "epic-the-resolver" / "tickets"
    assert _frontmatter(path) == [
        "id: 1",
        'type: "story"',
        'title: "Build the resolver"',
        'parent: "epic-the-resolver"',
        "after: []",
        "hitl: false",
        'surface: ["src/a.py", "src/b.py"]',
        'difficulty: "high"',
        "flag:",
        '  key: "pyforge.marshal.example"',
        '  provider: "openfeature-file"',
        "  default:",
        '    production: "off"',
        '    staging: "on"',
        '    dev: "on"',
        '  scope: "global"',
    ]
    assert "# Build the resolver" in path.read_text(encoding="utf-8")


def test_a_plan_carries_its_status_then_the_chosen_keys(built):
    path = built.plans["marshal:1.1"]
    assert path.name == "story-build-the-resolver-plan.md"
    lines = _frontmatter(path)
    assert lines[:3] == ['title: "Build the resolver"', "ticket: 1", 'status: "done"']
    assert 'surface: ["src/a.py"]' in lines and 'difficulty: "high"' in lines and "flag:" in lines


def test_a_plan_needs_no_story_file(built):
    assert "marshal:2.1" not in built.story_files
    assert built.plans["marshal:2.1"].name == "story-park-the-loop-homes-plan.md"
    assert 'blocked_reason: "waits on a ticket mode"' in _frontmatter(built.plans["marshal:2.1"])


def test_only_the_files_asked_for_are_written(built):
    assert sorted(built.story_files) == ["marshal:1.1", "marshal:1.2"]
    assert sorted(built.plans) == ["marshal:1.1", "marshal:2.1"]
    epic = built.initiatives["marshal"] / "tickets" / "epic-the-resolver" / "tickets"
    assert sorted(p.name for p in epic.iterdir()) == [
        "story-build-the-reader.md",
        "story-build-the-resolver-plan.md",
        "story-build-the-resolver.md",
        "tickets.toml",
    ]


def test_the_core_reader_reads_the_built_store(built, tmp_path):
    rows = ticket_tree.read_statuses(tmp_path, "marshal")
    assert [(r.ref, r.status, r.ledger_key) for r in rows] == [
        ("1.1", "done", "1-1-build-the-resolver"),
        ("1.2", "backlog", "1-2-build-the-reader"),
        ("1.3", "planned", None),
        ("2.1", "blocked", "2-1-park-the-loop-homes"),
    ]
    assert ticket_tree.ledger_keys(tmp_path, "marshal")["1-2-build-the-reader"] == "1.2"
    assert ticket_tree.read_statuses(tmp_path, "guild") == []


def test_a_station_named_in_its_pyforge_form_is_the_same_initiative(tmp_path, no_process):
    built = build_store(tmp_path, [Initiative("pyforge-doctor", epics=(Epic(1, "One", entries=(Entry(1, "A"),)),))])
    assert dict(built.initiatives) == {"doctor": planning_store.initiative_dir(tmp_path, "doctor")}
    assert [r.ref for r in ticket_tree.read_statuses(tmp_path, "doctor")] == ["1.1"]


def test_a_chosen_key_replaces_one_the_builder_writes(tmp_path, no_process):
    epic = Epic(1, "One", entries=(Entry(1, "A", after=(2,), story={"after": [], "status": "in-review"}),))
    built = build_store(tmp_path, [Initiative("marshal", epics=(epic,))])
    lines = _frontmatter(built.story_files["marshal:1.1"])
    assert lines.count("after: []") == 1 and 'status: "in-review"' in lines
    assert ticket_tree.read_statuses(tmp_path, "marshal")[0].status == "in-review"


def test_a_story_file_is_named_as_pull_names_it(tmp_path, no_process):
    epic = Epic(1, "One", entries=(Entry(1, "Café: the *first* one!", story={}), Entry(2, "Fix", type="bug", story={})))
    built = build_store(tmp_path, [Initiative("marshal", epics=(epic,))])
    assert built.story_files["marshal:1.1"].name == "story-cafe-the-first-one.md"
    assert built.story_files["marshal:1.2"].name == "bug-fix.md"


def test_a_body_follows_the_heading(tmp_path, no_process):
    epic = Epic(1, "One", entries=(Entry(1, "A", story={}, body="Some prose.\n\nMore."),))
    built = build_store(tmp_path, [Initiative("marshal", epics=(epic,))])
    assert built.story_files["marshal:1.1"].read_text(encoding="utf-8").endswith("# A\n\nSome prose.\n\nMore.\n")


def test_a_name_that_is_no_initiative_raises_the_resolvers_error(tmp_path):
    with pytest.raises(PlanningStoreError, match="names no initiative"):
        build_store(tmp_path, [Initiative("pyforge-guild")])
    with pytest.raises(PlanningStoreError):
        build_store(tmp_path, [Initiative("nobody")])


@pytest.mark.parametrize(
    ("initiatives", "message"),
    [
        ([Initiative("marshal"), Initiative("pyforge-marshal")], "two initiatives are 'marshal'"),
        ([Initiative("marshal", epics=(Epic(1, "A"), Epic(1, "B")))], "two epic ids are 1"),
        ([Initiative("marshal", epics=(Epic(1, "A"), Epic(2, "A")))], "two epic slugs are 'epic-a'"),
        ([Initiative("marshal", epics=(Epic(1, "A", entries=(Entry(1, "x"), Entry(1, "y"))),))], "two entry ids are 1"),
        (
            [Initiative("marshal", epics=(Epic(1, "A", entries=(Entry(1, "Same"), Entry(2, "same"))),))],
            "two story file names are 'story-same'",
        ),
        ([Initiative("marshal", epics=(Epic(1, "A", entries=(Entry(1, "x", story={"no key": 1}),)),))], "plain name"),
        ([Initiative("marshal", epics=(Epic(1, "A", entries=(Entry(1, "x", story={"k": 1.5}),)),))], "is not a string"),
        ([Initiative("marshal", epics=(Epic(1, "A", entries=(Entry(1, "x", after=(1.5,)),)),))], "is not a string"),
    ],
)
def test_a_store_the_script_would_refuse_is_refused_before_it_is_written(tmp_path, initiatives, message):
    with pytest.raises(ValueError, match=message):
        build_store(tmp_path, initiatives)


def test_a_string_with_quotes_and_newlines_reads_back(tmp_path, no_process):
    title = 'A "quoted" title\\ with\ta tab and é'
    epic = Epic(1, "One", entries=(Entry(1, title, notes=("line one\nline two",), ledger_key="k\x7f"),))
    build_store(tmp_path, [Initiative("marshal", epics=(epic,))])
    folder = planning_store.initiative_dir(tmp_path, "marshal") / "tickets" / "epic-one" / "tickets"
    (entry,) = _toml(folder / "tickets.toml")["entry"]
    assert (entry["title"], entry["notes"], entry["ledger_key"]) == (title, ["line one\nline two"], "k\x7f")


def test_install_tickets_script_copies_the_script_and_its_folder(tmp_path):
    source = tmp_path / "source"
    script = planning_store.tickets_script(source)
    script.parent.mkdir(parents=True)
    script.write_text("print('tickets')\n", encoding="utf-8")
    (script.parent / "frontmatter.py").write_text("# a sibling the script loads\n", encoding="utf-8")
    target_root = tmp_path / "built"
    installed = install_tickets_script(target_root, source)
    assert installed == planning_store.tickets_script(target_root)
    assert installed.read_text(encoding="utf-8") == "print('tickets')\n"
    assert (installed.parent / "frontmatter.py").is_file()


def test_install_tickets_script_leaves_the_checkout_s_bytecode_behind(tmp_path):
    """A checkout where something has imported the script holds ``__pycache__`` beside it (running the script writes
    none). A built estate that commits its whole tree would track that bytecode, which ``skill-lock-check`` refuses
    under a module's laid scripts."""
    source = tmp_path / "source"
    script = planning_store.tickets_script(source)
    script.parent.mkdir(parents=True)
    script.write_text("print('tickets')\n", encoding="utf-8")
    cache = script.parent / "__pycache__"
    cache.mkdir()
    (cache / "tickets.cpython-314.pyc").write_bytes(b"bytecode of this machine")
    installed = install_tickets_script(tmp_path / "built", source)
    assert installed.is_file()
    assert not (installed.parent / "__pycache__").exists()


def test_install_tickets_script_refuses_a_checkout_without_the_script(tmp_path):
    with pytest.raises(FileNotFoundError, match="no ticket-tree script"):
        install_tickets_script(tmp_path / "built", tmp_path / "empty")


# The review of Story 139.3 (finding D5): three behaviours a mutant of each survived.


def test_a_plan_reads_ready_for_dev_unless_a_status_is_chosen(tmp_path, no_process):
    assert Plan().status == "ready-for-dev"
    epic = Epic(1, "One", entries=(Entry(1, "A", plan=Plan()),))
    built = build_store(tmp_path, [Initiative("marshal", epics=(epic,))])
    assert _frontmatter(built.plans["marshal:1.1"])[2] == 'status: "ready-for-dev"'
    assert ticket_tree.read_statuses(tmp_path, "marshal")[0].status == "ready-for-dev"


def test_an_entrys_after_is_mirrored_into_its_story_file(tmp_path, no_process):
    epic = Epic(1, "One", entries=(Entry(1, "A", story={}), Entry(2, "B", after=(1, "2.1"), story={})))
    built = build_store(tmp_path, [Initiative("marshal", epics=(epic,))])
    assert _frontmatter(built.story_files["marshal:1.2"])[4] == 'after: [1, "2.1"]'


def test_an_initiative_with_no_title_is_named_for_its_short_name(built, tmp_path):
    guild = built.initiatives["guild"]
    assert _frontmatter(guild / f"{guild.name}.md")[1] == 'title: "Guild (kit)"'
    assert (guild / f"{guild.name}.md").read_text(encoding="utf-8").endswith("\n# Guild (kit)\n")
    tables = _toml(planning_store.store_root(tmp_path) / "tickets" / "tickets.toml")["initiative"]
    assert [table["title"] for table in tables] == ["Marshal (kit)", "Guild (kit)"]
