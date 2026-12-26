"""Doctor Story 83.1 (DOCTOR-CAP-104): the store adapter hands a source the ticket tree.

The package half: every tree here is built under ``tmp_path`` by the testing kit's builder (marshal Stories 139.3 and
139.23), from the fixture program (``tests/fixtures/ticket_tree/program.py``) or from a variant of it a test makes
with ``dataclasses.replace``. Two tests then damage a file the kit wrote (a ticket whose frontmatter does not parse,
a ``tickets.toml`` that does not parse), since the kit writes only what parses.
"""

from __future__ import annotations

import dataclasses
import hashlib
import importlib.util
import shutil
from pathlib import Path
from types import ModuleType

import pytest
from pyforge.core import planning_store, ticket_tree
from pyforge.testing_kit import ticket_store as kit

from pyforge.doctor.models import UNEVALUABLE_EVIDENCE_KEY, DoctorStatus, Source, is_gather_failure
from pyforge.doctor.sources import store

_PROGRAM = Path(__file__).resolve().parents[1] / "fixtures" / "ticket_tree" / "program.py"


def _fixture() -> ModuleType:
    spec = importlib.util.spec_from_file_location("doctor_ticket_tree_program", _PROGRAM)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture
def program(tmp_path: Path) -> Path:
    """A checkout root holding Doctor's fixture program."""
    _fixture().build(tmp_path)
    return tmp_path


def _guild_variant(root: Path, **changes: object) -> Path:
    """Build the fixture program under ``root`` with the guild's initiative changed by ``changes``, through the kit."""
    fixture = _fixture()
    initiatives = tuple(
        dataclasses.replace(initiative, **changes) if initiative.name == "guild" else initiative
        for initiative in fixture.PROGRAM
    )
    kit.build_store(root, initiatives, title="PyForge (Doctor's fixture, a variant)")
    return root


# -- over the fixture program ---------------------------------------------------------------------------------------


def test_each_initiative_folder_is_the_one_the_resolver_names(program: Path) -> None:
    assert store.initiatives(program) == ("doctor", "guild")
    for name in ("doctor", "guild"):
        folder = store.initiative_folder(program, name)
        assert folder == planning_store.initiative_dir(program, name)
        assert folder.is_dir()
    assert store.initiative_folder(program, "pyforge-doctor") == store.initiative_folder(program, "doctor")


def test_the_four_entries_read_done_built_blocked_and_no_plan(program: Path) -> None:
    entries = [e for e in store.entries(program, "doctor") if e.epic.id == "1"]
    assert [(e.ref, e.status) for e in entries] == [
        ("1.1", "done"),
        ("1.2", "built"),
        ("1.3", "blocked"),
        ("1.4", "backlog"),
    ]
    assert [e.plan is not None for e in entries] == [True, True, True, False]
    assert [e.ledger_key for e in entries] == [
        "1-1-a-story-that-is-done",
        "1-2-a-story-that-is-built",
        "1-3-a-story-that-is-blocked",
        "1-4-a-story-with-no-plan",
    ]
    assert entries[2].table["after"] == [2]


def test_each_plan_and_story_file_comes_with_its_frontmatter(program: Path) -> None:
    done, built, _, unplanned, _ = store.entries(program, "doctor")
    assert done.plan is not None and done.plan.name == "story-a-story-that-is-done-plan.md"
    assert done.plan_frontmatter is not None
    assert done.plan_frontmatter["status"] == "done"
    assert done.plan_frontmatter["surface"] == ["src/done.py"]
    assert done.story_file is not None and done.story_file.name == "story-a-story-that-is-done.md"
    assert built.story_file is None and built.story_frontmatter is None
    assert built.plan_frontmatter is not None and built.plan_frontmatter["status"] == "built"
    assert unplanned.plan is None and unplanned.plan_frontmatter is None
    assert unplanned.story_frontmatter is not None
    assert unplanned.story_frontmatter["surface"] == ["src/unstarted.py", "tests/test_unstarted.py"]
    assert unplanned.story_frontmatter["difficulty"] == "medium"


def test_the_epic_tables_come_as_written_with_their_folders(program: Path) -> None:
    epic, _ = store.epics(program, "doctor")
    assert (epic.id, epic.slug, epic.title) == (
        "1",
        "epic-the-store-adapter-s-fixture-epic",
        "The store adapter's fixture epic",
    )
    assert epic.folder == store.initiative_folder(program, "doctor") / "tickets" / epic.slug
    assert epic.folder.is_dir()
    assert [entry.epic == epic for entry in store.entries(program, "doctor")] == [True] * 4 + [False]


def test_the_guild_initiative_has_no_epic_and_no_entry(program: Path) -> None:
    assert store.epics(program, "guild") == ()
    assert store.entries(program, "guild") == ()


def test_a_stations_tier3_folder_may_be_absent(program: Path) -> None:
    folder = store.tier3_folder(program, "doctor")
    assert folder == planning_store.execution_dir(program, "doctor")
    assert not folder.exists()
    folder.mkdir(parents=True)
    assert store.tier3_folder(program, "pyforge-doctor") == folder
    with pytest.raises(planning_store.PlanningStoreError):
        store.tier3_folder(program, "guild")


def test_the_tier3_folder_name_is_the_resolvers_for_every_station() -> None:
    """Doctor Story 83.12: a source that recognises a recorded path under Tier 3 takes the folder's name from here,
    never spelling it; every station's Tier-3 folder bears the one name."""
    names = {planning_store.execution_dir(Path(), station).name for station in store.initiative_names()[:-1]}
    assert names == {store.tier3_folder_name()}


def test_the_initiative_ticket_is_the_file_named_for_its_folder(program: Path) -> None:
    for name in ("doctor", "guild"):
        folder = store.initiative_folder(program, name)
        ticket = store.initiative_ticket(program, name)
        assert ticket.path == folder / f"{folder.name}.md"
        assert ticket.initiative == name
        assert ticket.frontmatter["type"] == "initiative"


# -- the initiative tickets and the ledger of the fixture (the kit's fields of marshal Story 139.23) -------------


def test_every_requirement_id_of_the_fixture_is_handed_as_written(program: Path) -> None:
    guild = store.initiative_ticket(program, "guild")
    assert [(r.id, r.provenance, r.text) for r in guild.requirements] == [
        ("CHNSTN-CAP-1", None, "Every station's planning reads as one chain"),
        ("FTFLAG-CAP-1", None, "Every capability ships behind a flag"),
    ]
    doctor = store.initiative_ticket(program, "doctor")
    assert [(r.id, r.provenance, r.text) for r in doctor.requirements] == [
        ("DOCTOR-CAP-104", None, "Every Doctor source reads the planning store through one adapter"),
        ("DOCTOR-REQ-3", "FR-3", "A PRD-derived requirement keeps its FR number as its provenance"),
        ("R4", "FR-4", "A requirement the fold left in its fall-back form"),
    ]
    assert [r.detail for r in doctor.requirements] == [(), ("verified: 2026-12-12 `lib/adapter.py:1` holds it",), ()]
    for ticket in (guild, doctor):
        lines = ticket.path.read_text(encoding="utf-8").split("\n")
        assert [lines[r.line - 1].split(":")[0].split(" (")[0] for r in ticket.requirements] == [
            f"- {r.id}" for r in ticket.requirements
        ]


def test_the_fixture_surface_mapping_comes_by_spec_slug(program: Path) -> None:
    guild = store.initiative_ticket(program, "guild")
    assert dict(guild.by_spec("surface")) == {
        "spec-one-chain-per-station": ["lib/chain_rule.py", "lib/chain-baseline.json"],
        "spec-feature-flag-governance": ["lib/flag_rule.py"],
    }
    assert dict(guild.by_spec("owner-dream")) == {
        "spec-one-chain-per-station": "dreams/guild.md",
        "spec-feature-flag-governance": "dreams/guild.md",
    }
    assert guild.by_spec("covers-dreams") == {}
    assert store.initiative_ticket(program, "doctor").by_spec("surface") == {}


def test_the_fixture_ledger_is_handed(program: Path) -> None:
    ledger = store.deferred_work_ledger(program, "doctor")
    assert ledger == store.initiative_folder(program, "doctor") / "deferred-work-ledger.md"
    assert ledger.read_text(encoding="utf-8") == _fixture().DEFERRED_WORK
    assert store.deferred_work_ledger(program, "guild") is None


def test_a_line_outside_a_requirement_section_or_inside_a_fence_is_no_requirement(tmp_path: Path) -> None:
    fixture = _fixture()
    body = (
        fixture.GUILD_REQUIREMENTS
        + "\n```text\n- FENCED-CAP-9: in a fence\n```\n\nNot a list item: NOTREQ-CAP-8: prose.\n"
        + "\n## Notes\n\n- NOTES-CAP-7: not a requirement section\n"
        + "\n## Capabilities\n\n- GATCOV-CAP-2: a capability section is read too\n"
    )
    root = _guild_variant(tmp_path, body=body)
    assert [r.id for r in store.initiative_ticket(root, "guild").requirements] == [
        "CHNSTN-CAP-1",
        "FTFLAG-CAP-1",
        "GATCOV-CAP-2",
    ]


def test_a_surface_that_is_no_mapping_is_unavailable(tmp_path: Path) -> None:
    root = _guild_variant(tmp_path, frontmatter={"surface": ["lib/x.py"]})
    ticket = store.initiative_ticket(root, "guild")
    with pytest.raises(store.StoreUnavailable, match="`surface` is not a mapping by Spec slug"):
        ticket.by_spec("surface")


# -- a store that cannot be read --------------------------------------------------------------------------------------


def test_a_tree_with_no_tickets_folder_is_one_unevaluable_warn(tmp_path: Path) -> None:
    for read in (store.initiatives, lambda root: store.entries(root, "doctor")):
        with pytest.raises(store.StoreUnavailable) as caught:
            read(tmp_path)
        finding = store.unevaluable(Source.CHAIN_COMPLETENESS, str(caught.value))
        assert finding.check == "chain-completeness-unevaluable"
        assert finding.status is DoctorStatus.WARN
        assert finding.evidence[UNEVALUABLE_EVIDENCE_KEY] is True
        assert finding.evidence["reason"] == str(caught.value)
        assert is_gather_failure(finding)


def test_an_initiative_the_store_does_not_hold_is_unavailable(program: Path) -> None:
    with pytest.raises(store.StoreUnavailable, match="no initiative folder for 'marshal'"):
        store.entries(program, "marshal")
    with pytest.raises(planning_store.PlanningStoreError):
        store.initiative_folder(program, "pyforge-guild")


def test_a_breakdown_that_does_not_parse_is_unavailable(program: Path) -> None:
    breakdown = store.initiative_folder(program, "doctor") / "tickets" / "tickets.toml"
    breakdown.write_text("[[epic]\nid = 1\n", encoding="utf-8")
    with pytest.raises(store.StoreUnavailable, match="tickets.toml"):
        store.epics(program, "doctor")


def test_entries_without_their_joins_and_epic_statuses_read_no_plan_or_story_file(
    program: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A source that needs an entry's status and table, never its files, skips reading every plan's and story
    file's frontmatter (doctor Story 83.5: three quarters of a full read on the converted tree)."""
    joined = store.entries(program, "doctor")
    expected = store.epic_statuses(program, "doctor")

    def _never(*_args: object) -> None:
        raise AssertionError("a plan or story file was read")

    monkeypatch.setattr(store, "_frontmatter_of", _never)
    bare = store.entries(program, "doctor", joins=False)
    assert [(e.ref, e.status, e.ledger_key) for e in bare] == [(e.ref, e.status, e.ledger_key) for e in joined]
    assert all(e.plan is None and e.story_file is None for e in bare)
    assert store.epic_statuses(program, "doctor") == expected
    assert store.epic_statuses(program, "doctor", listed=bare) == expected


def test_an_epic_breakdown_that_is_not_utf8_is_unavailable_to_entries(program: Path) -> None:
    """``ticket_tree.read_statuses`` lets an undecodable ``tickets.toml`` escape as a ``UnicodeDecodeError``; the
    adapter hands it as ``StoreUnavailable`` like every other unreadable tree (doctor Story 83.5)."""
    epic = store.epics(program, "doctor")[0]
    (epic.folder / "tickets" / "tickets.toml").write_bytes(b'[[entry]]\nid = 1\ntitle = "f\xe9o"\n')
    with pytest.raises(store.StoreUnavailable, match="tickets.toml"):
        store.entries(program, "doctor")


def test_a_plan_whose_frontmatter_cannot_be_read_is_unavailable(program: Path) -> None:
    (done, *_) = store.entries(program, "doctor")
    assert done.plan is not None
    done.plan.write_text("---\ntitle: [unclosed\nticket: 1\n---\n", encoding="utf-8")
    with pytest.raises(store.StoreUnavailable, match="frontmatter cannot be read"):
        store.entries(program, "doctor")


def test_an_initiative_ticket_that_cannot_be_read_is_unavailable(program: Path) -> None:
    path = store.initiative_ticket(program, "doctor").path
    path.write_text("---\ntitle: [unclosed\n---\n# doctor\n", encoding="utf-8")
    with pytest.raises(store.StoreUnavailable, match="frontmatter cannot be read"):
        store.initiative_ticket(program, "doctor")
    path.unlink()
    with pytest.raises(store.StoreUnavailable, match="no initiative ticket"):
        store.initiative_ticket(program, "doctor")


# -- the plans and story files of an initiative, unread (doctor Story 83.6) ------------------------------------------


def test_ticket_files_lists_every_plan_and_story_file_of_each_epic(program: Path) -> None:
    """The fixture's two epics, the second listed after the first and its folder sorting before it: every file of
    both is listed, in path order, not in the order the epics are listed."""
    first_epic, second_epic = store.epics(program, "doctor")
    assert second_epic.slug < first_epic.slug
    files = store.ticket_files(program, "doctor")
    assert [(path.parent.parent.name, path.name) for path in files] == [
        (second_epic.slug, "story-a-plan-of-the-second-epic-plan.md"),
        (first_epic.slug, "story-a-story-that-is-blocked-plan.md"),
        (first_epic.slug, "story-a-story-that-is-built-plan.md"),
        (first_epic.slug, "story-a-story-that-is-done-plan.md"),
        (first_epic.slug, "story-a-story-that-is-done.md"),
        (first_epic.slug, "story-a-story-with-no-plan.md"),
    ]
    assert list(files) == sorted(files)
    assert {path.parent for path in files} == {first_epic.folder / "tickets", second_epic.folder / "tickets"}
    assert store.ticket_files(program, "guild") == ()


def test_ticket_files_reads_no_file_so_one_that_cannot_be_read_hides_no_neighbour(program: Path) -> None:
    (done, *_) = store.entries(program, "doctor")
    assert done.plan is not None
    done.plan.write_text("---\ntitle: [unclosed\nticket: 1\n---\n", encoding="utf-8")
    with pytest.raises(store.StoreUnavailable):
        store.entries(program, "doctor")
    assert done.plan in store.ticket_files(program, "doctor")
    assert len(store.ticket_files(program, "doctor")) == 6


def test_ticket_files_of_a_tree_with_no_tickets_folder_is_unavailable(tmp_path: Path) -> None:
    with pytest.raises(store.StoreUnavailable):
        store.ticket_files(tmp_path, "doctor")


# -- what the ledger and status detectors need (doctor Story 83.5) --------------------------------------------------


def _git(root: Path, *args: str) -> str:
    import subprocess

    env = {"GIT_CONFIG_GLOBAL": "/dev/null", "GIT_CONFIG_NOSYSTEM": "1", "HOME": str(root), "PATH": "/usr/bin:/bin"}
    done = subprocess.run(["git", *args], cwd=root, capture_output=True, text=True, check=True, env=env)
    return done.stdout


def _commit_all(root: Path, message: str) -> None:
    _git(root, "add", "-A")
    _git(
        root,
        "-c",
        "user.email=d@example.com",
        "-c",
        "user.name=D",
        "-c",
        "commit.gpgsign=false",
        "commit",
        "-qm",
        message,
    )


def test_a_project_slug_names_a_station_and_the_guild() -> None:
    """Doctor Story 83.17: the one project-name helper answers ``guild`` for the guild's initiative and
    ``pyforge-<station>`` for each station's, in both spellings."""
    for name in store.initiative_names():
        expected = "guild" if name == "guild" else f"pyforge-{name}"
        assert store.project_slug(name) == expected
        if name != "guild":
            assert store.project_slug(f"pyforge-{name}") == expected


@pytest.mark.parametrize("name", ["nobody", "pyforge-nobody", "pyforge-guild", ""])
def test_a_project_slug_raises_for_a_name_no_initiative_has(name: str) -> None:
    """Doctor Story 83.17: the helper validates its argument, as the two it absorbed did."""
    with pytest.raises(planning_store.PlanningStoreError):
        store.project_slug(name)


def test_initiative_prefixes_are_the_resolvers_folders_relative_to_the_root(tmp_path: Path) -> None:
    prefixes = store.initiative_prefixes(tmp_path)
    assert sorted(prefixes.values()) == sorted(planning_store.initiatives())
    for rel, name in prefixes.items():
        assert tmp_path / rel == planning_store.initiative_dir(tmp_path, name)


def test_each_initiatives_folder_in_initiative_prefixes_is_the_one_initiative_rel_gives(tmp_path: Path) -> None:
    """Doctor Story 83.17: one folder per initiative, named in one place."""
    prefixes = store.initiative_prefixes(tmp_path)
    assert {name: rel for rel, name in prefixes.items()} == {
        name: store.initiative_rel(name) for name in store.initiative_names()
    }


def test_initiative_prefixes_is_derived_from_initiative_rel(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Doctor Story 83.17: a change of where an initiative's folder is reaches ``initiative_prefixes`` through
    ``initiative_rel``, never through a second derivation."""
    monkeypatch.setattr(store, "initiative_rel", lambda name: f"moved/{name}")
    assert dict(store.initiative_prefixes(tmp_path)) == {f"moved/{name}": name for name in store.initiative_names()}


def test_the_files_beside_an_initiative_ticket_are_handed(tmp_path: Path) -> None:
    """The re-key maps, the memlog and the marshal policy beside the ticket: a ``rekey-<date>.md`` is a map and a file
    of another name is not; the policy's and the memlog's paths are handed whether the file is there or not (the
    memlog's since doctor Story 83.4, whose scoped stamp creates it)."""
    folders = kit.build_store(
        tmp_path,
        (
            kit.Initiative(
                name="doctor",
                memlog="- (decision) one\n",
                files={"rekey-2026-09-17.md": "a -> b\n", "rekey-notes.txt": "", "marshal-policy.toml": "x = 1\n"},
            ),
            kit.Initiative(name="guild"),
        ),
    ).initiatives
    doctor = folders["doctor"]
    assert store.rekey_maps(tmp_path) == {"doctor": (doctor / "rekey-2026-09-17.md",)}
    assert store.initiative_memlog(tmp_path, "doctor") == doctor / ".memlog.md"
    assert store.initiative_memlog(tmp_path, "guild") == folders["guild"] / ".memlog.md"
    assert not store.initiative_memlog(tmp_path, "guild").exists()
    assert store.marshal_policy(tmp_path, "doctor") == doctor / "marshal-policy.toml"
    assert store.marshal_policy(tmp_path, "guild") == folders["guild"] / "marshal-policy.toml"
    assert store.initiative_ticket_path(tmp_path, "doctor") == doctor / f"{doctor.name}.md"
    assert store.initiative_ticket_path(tmp_path, "atlas") is None
    listing = [(doctor / name).relative_to(tmp_path).as_posix() for name in ("rekey-2026-09-17.md", "rekey-notes.txt")]
    assert store.tracked_rekey_maps(tmp_path, [*listing, "docs/rekey-2026-09-17.md"]) == {"doctor": (listing[0],)}


def test_the_retirement_maps_of_a_tree_listing_are_handed_by_initiative(tmp_path: Path) -> None:
    """A ``retired-<date>.md`` beside an initiative's ticket is a retirement map. A file of another name, one with no
    date, one below the initiative's folder and one outside the store are not, and a re-key map is no retirement map."""
    doctor = kit.build_store(tmp_path, (kit.Initiative(name="doctor"),)).initiatives["doctor"].relative_to(tmp_path)
    names = (
        "retired-2026-12-27.md",
        "retired-2026-12-26.md",
        "retired-notes.md",
        "retired-2026-12-26.txt",
        "tickets/retired-2026-12-26.md",
        "rekey-2026-12-26.md",
    )
    listing = [(doctor / name).as_posix() for name in names]

    found = store.tracked_retirement_maps(tmp_path, [*listing, "docs/retired-2026-12-26.md"])

    assert found == {"doctor": (listing[1], listing[0])}
    assert store.tracked_rekey_maps(tmp_path, listing) == {"doctor": (listing[5],)}


def test_the_plans_git_records_under_a_new_path_are_read_from_one_diff(tmp_path: Path) -> None:
    """The one ``git diff`` lists plans and result files only, with rename detection on and unlimited whatever the
    repository's settings say, and its NUL-separated output reads as ``{path at base: path at head}``."""
    kit.build_store(tmp_path, (kit.Initiative(name="doctor"),))
    argv = store.plan_rename_argv(tmp_path, "base-rev", "head-rev")

    assert argv[:8] == ["diff", "-M", "-l0", "-z", "--name-status", "--diff-filter=R", "base-rev", "head-rev"]
    assert argv[8] == "--"
    assert argv[9:] == store.plan_grep_argv(tmp_path, "head-rev")[-2:]
    assert [spec.rsplit("*", 1)[1] for spec in argv[9:]] == list(store.PLAN_SUFFIXES)
    output = "R092\0a/story-x-result.md\0b/story-y-result.md\0R100\0c/story-z-plan.md\0d/story-z-plan.md\0"
    assert store.renamed_plans(output) == {
        "a/story-x-result.md": "b/story-y-result.md",
        "c/story-z-plan.md": "d/story-z-plan.md",
    }
    assert store.renamed_plans("") == {}


def test_an_epic_status_is_its_ticket_s_else_read_from_its_entries(tmp_path: Path) -> None:
    def epic(number: int, *statuses: str | None, declared: str | None = None) -> kit.Epic:
        return kit.Epic(
            id=number,
            title=f"Epic {number}",
            frontmatter={"status": declared} if declared else {},
            entries=tuple(
                kit.Entry(id=i, title=f"Story {number} {i}", plan=None if s is None else kit.Plan(status=s))
                for i, s in enumerate(statuses, start=1)
            ),
        )

    kit.build_store(
        tmp_path,
        (
            kit.Initiative(
                name="doctor",
                epics=(
                    epic(1, "done", "dropped"),
                    epic(2, "done", "in-review"),
                    epic(3, None, "blocked"),
                    epic(4, "in-review", declared="done"),
                    epic(5),
                ),
            ),
        ),
    )
    assert store.epic_statuses(tmp_path, "doctor") == {
        "1": "done",
        "2": "in-progress",
        "3": "backlog",
        "4": "done",
        "5": "backlog",
    }


def test_the_plans_a_revision_holds_are_read_from_one_grep(tmp_path: Path) -> None:
    """Each plan's frontmatter ``status``, ``story`` and ``ticket`` at a revision, read from the frontmatter only: a
    ``status:`` line in a plan's body is not its status, a plan with no frontmatter has none, and a story file or a
    file outside an epic's ``tickets/`` folder is no plan."""
    from pyforge.doctor.cli_bridge import run_git

    built = kit.build_store(
        tmp_path,
        (
            kit.Initiative(
                name="doctor",
                epics=(
                    kit.Epic(
                        id=7,
                        title="Seven",
                        entries=(
                            kit.Entry(
                                id=1,
                                title="Done one",
                                story={},
                                plan=kit.Plan(status="done", frontmatter={"story": "7-1-done-one"}, body="status: x\n"),
                            ),
                            kit.Entry(id=2, title="Built two", plan=kit.Plan(status="built")),
                        ),
                    ),
                ),
                files={"notes-plan.md": "---\nstatus: done\n---\n"},
            ),
        ),
    )
    bare = built.plans["doctor:7.2"].with_name("story-bare-plan.md")
    bare.write_text("status: done\n", encoding="utf-8")
    _git(tmp_path, "init", "-q")
    _commit_all(tmp_path, "one")
    output = run_git(tmp_path, store.plan_grep_argv(tmp_path, "HEAD"), ok_exit_codes=frozenset({0, 1}))
    plans = store.plans_at_revision(tmp_path, "HEAD", output)
    assert list(plans) == ["doctor"]
    by_name = {Path(plan.path).name: plan for plan in plans["doctor"]}
    rel = built.plans["doctor:7.1"].relative_to(tmp_path).as_posix()
    assert by_name[Path(rel).name] == store.PlanAtRevision(
        initiative="doctor",
        path=rel,
        epic_slug=built.plans["doctor:7.1"].parent.parent.name,
        status="done",
        story="7-1-done-one",
        ticket="1",
    )
    assert by_name[built.plans["doctor:7.2"].name].status == "built"
    assert by_name["story-bare-plan.md"].status is None
    assert len(by_name) == 3
    assert store.plans_at_revision(tmp_path, "HEAD", "") == {}
    built.plans["doctor:7.2"].write_text("---\nstatus: done\n---\n", encoding="utf-8")
    (built.plans["doctor:7.2"].parent / "story-new-plan.md").write_text("---\nstatus: built\n---\n", encoding="utf-8")
    worktree = run_git(tmp_path, store.plan_grep_argv(tmp_path, None), ok_exit_codes=frozenset({0, 1}))
    now = {Path(plan.path).name: plan.status for plan in store.plans_at_revision(tmp_path, None, worktree)["doctor"]}
    assert now == {
        Path(rel).name: "done",
        built.plans["doctor:7.2"].name: "done",
        "story-bare-plan.md": None,
        "story-new-plan.md": "built",
    }


def test_a_story_file_whose_slug_ends_in_result_is_no_result_file(tmp_path: Path) -> None:
    """Doctor Story 88.1: a result file is read as a plan is, and it names its ``ticket``. A Story file's slug can end
    in ``-result`` too (Story 88.1's own does): it names no ``ticket``, so it is no result file, whatever ``status`` it
    holds, and the result file beside it is the one row."""
    from pyforge.doctor.cli_bridge import run_git

    entry = kit.Entry(id=1, title="Read the result", story={"status": "ready-for-dev"}, plan=kit.Plan(status="done"))
    epic = kit.Epic(id=7, title="Seven", entries=(entry,))
    built = kit.build_store(tmp_path, (kit.Initiative(name="doctor", epics=(epic,)),))
    plan = built.plans["doctor:7.1"]
    result = plan.rename(plan.with_name("story-read-the-result-result.md"))
    assert (result.parent / "story-read-the-result.md").is_file()

    _git(tmp_path, "init", "-q")
    _commit_all(tmp_path, "one")

    for rev in ("HEAD", None):
        output = run_git(tmp_path, store.plan_grep_argv(tmp_path, rev), ok_exit_codes=frozenset({0, 1}))
        plans = store.plans_at_revision(tmp_path, rev, output)
        assert {name: [(Path(p.path).name, p.status, p.ticket) for p in found] for name, found in plans.items()} == {
            "doctor": [("story-read-the-result-result.md", "done", "1")]
        }


#: The four patterns each read of the plans handed git before doctor Story 6.14 joined them into one.
_FOUR_PATTERNS = ("-e", "^---", "-e", "^status:", "-e", "^story:", "-e", "^ticket:")


def test_the_plans_are_read_by_one_extended_pattern_that_matches_the_lines_the_four_did(tmp_path: Path) -> None:
    """Doctor Story 6.14: each read of the plans hands git one extended pattern, not four. With one pattern ``git grep``
    finds a file's next matching line in one search of the file; with four it tries each line against every pattern,
    and on the folded tree (2,263 plans, 39 MB) each of the check's two reads spent about 1.2 s of CPU that way on an
    idle host. The one pattern matches exactly the lines the four did, at a revision and in the working tree, body
    lines that look like a key or a fence among them, so no plan reads differently."""
    from pyforge.doctor.cli_bridge import run_git

    body = (
        "---\nstatus: in the body\n status: indented\nstatuses: no\nstoryline: no\nticket:\n----\nx---\nstory: 7\n"
        "status:\nstory:\nstatus:\tin-review\nstory:\t7-2\n"
    )
    entries = (
        kit.Entry(id=1, title="One", plan=kit.Plan(status="done", frontmatter={"story": "7-1-one"}, body=body)),
        kit.Entry(id=2, title="Two", plan=kit.Plan(status="built")),
    )
    epic = kit.Epic(id=7, title="Seven", entries=entries)
    built = kit.build_store(tmp_path, (kit.Initiative(name="doctor", epics=(epic,)),))
    _git(tmp_path, "init", "-q")
    _commit_all(tmp_path, "one")
    untracked = built.plans["doctor:7.2"].with_name("story-new-plan.md")
    untracked.write_text("---\nstatus: built\nticket: 3\n---\nstatus: body\n", encoding="utf-8")

    for rev in ("HEAD", None):
        argv = store.plan_grep_argv(tmp_path, rev)
        assert argv.count("-e") == 1 and "-E" in argv, argv
        at = argv.index("-e")
        four = [arg for arg in argv[:at] if arg != "-E"] + list(_FOUR_PATTERNS) + argv[at + 2 :]
        one = run_git(tmp_path, argv, ok_exit_codes=frozenset({0, 1}))
        assert one == run_git(tmp_path, four, ok_exit_codes=frozenset({0, 1}))
        assert "\0status: in the body\n" in one and "\0----\n" in one and "statuses" not in one
    assert "story-new-plan.md" in one


def test_a_plan_value_is_read_without_its_quotes_and_its_trailing_comment(tmp_path: Path) -> None:
    """A YAML scalar's trailing ``# comment`` ends before its quotes are taken off: ``status: "done"  # c`` reads
    ``done`` (it read ``"done"``, a status no check knows, so the plan was neither done nor regressed), and a ``#``
    inside the quotes is the value's own."""
    from pyforge.doctor.cli_bridge import run_git

    entries = (kit.Entry(id=1, title="One", plan=kit.Plan(status="done")), kit.Entry(id=2, title="Two"))
    epic = kit.Epic(id=7, title="Seven", entries=entries)
    built = kit.build_store(tmp_path, (kit.Initiative(name="doctor", epics=(epic,)),))
    built.plans["doctor:7.1"].write_text(
        "---\nstatus: \"done\"  # c\nstory: '7-1-a' # note\nticket: 1 # the ticket\n---\n", encoding="utf-8"
    )
    other = built.plans["doctor:7.1"].with_name("story-two-plan.md")
    other.write_text('---\nstatus: built # not yet\nstory: "7-2 # b" # c\nticket: "2"\n---\n', encoding="utf-8")
    other.with_name("story-three-plan.md").write_text("---\nstatus: # not set yet\nstory: x\n---\n", encoding="utf-8")
    _git(tmp_path, "init", "-q")
    _commit_all(tmp_path, "one")

    output = run_git(tmp_path, store.plan_grep_argv(tmp_path, "HEAD"), ok_exit_codes=frozenset({0, 1}))
    plans = store.plans_at_revision(tmp_path, "HEAD", output)["doctor"]
    read = {Path(plan.path).name: (plan.status, plan.story, plan.ticket) for plan in plans}

    assert read == {
        built.plans["doctor:7.1"].name: ("done", "7-1-a", "1"),
        "story-two-plan.md": ("built", "7-2 # b", "2"),
        "story-three-plan.md": (None, "x", None),  # a value that is only a comment is no value
    }


def test_a_blob_s_frontmatter_is_read_and_one_that_cannot_be_read_is_unavailable() -> None:
    assert store.frontmatter_of("---\nstatus: done\n---\nbody\n", "a-plan.md") == {"status": "done"}
    assert store.frontmatter_of("no frontmatter\n", "a-plan.md") == {}
    with pytest.raises(store.StoreUnavailable, match="a-plan.md"):
        store.frontmatter_of("---\ntitle: [unclosed\n---\n", "a-plan.md")


# -- what the review of Story 83.1 left for doctor Story 83.2 ---------------------------------------------------------


def test_the_epics_and_their_entries_come_in_the_order_tickets_toml_lists_them(program: Path) -> None:
    """Build order is the order ``tickets.toml`` lists the epics in, not the order their folders sort in: the
    fixture's second epic sorts first by folder name and comes second."""
    first, second = store.epics(program, "doctor")
    assert (first.id, second.id) == ("1", "2")
    assert second.slug < first.slug
    assert [e.ref for e in store.entries(program, "doctor")] == ["1.1", "1.2", "1.3", "1.4", "2.1"]


def test_an_initiative_the_program_lists_whose_folder_is_missing_is_unavailable(program: Path) -> None:
    """The program's ``tickets.toml`` lists the guild's initiative; with its folder gone the adapter says the store
    cannot be read rather than answering for the doctor initiative alone."""
    shutil.rmtree(store.initiative_folder(program, "guild"))
    with pytest.raises(store.StoreUnavailable, match="initiative-pyforge-guild"):
        store.initiatives(program)


def test_an_entry_core_s_reader_does_not_read_is_unavailable_not_planned(tmp_path: Path) -> None:
    """An epic whose slug does not start ``epic-`` is a folder core's reader never reads; its entries are no entries
    core gives a status, so the adapter refuses instead of answering ``planned``."""
    stray = kit.Epic(
        id=3,
        title="An epic core's reader skips",
        slug="first-not-an-epic-folder",
        entries=(kit.Entry(id=1, title="An entry in that epic", plan=kit.Plan(status="done")),),
    )
    initiatives = tuple(
        dataclasses.replace(initiative, epics=(*initiative.epics, stray)) if initiative.name == "doctor" else initiative
        for initiative in _fixture().PROGRAM
    )
    kit.build_store(tmp_path, initiatives, title="PyForge (Doctor's fixture, a stray epic)")
    with pytest.raises(store.StoreUnavailable, match="3.1"):
        store.entries(tmp_path, "doctor")


def test_the_plan_is_the_one_core_s_reader_joins(program: Path) -> None:
    """A plan whose ``ticket`` sits on a continuation line is joined by the adapter's YAML reader and not by core's
    line reader, which gives the entry no plan: the adapter hands the plan core joined, so the plan and the status
    agree."""
    built = store.entries(program, "doctor")[1]
    assert built.plan is not None
    built.plan.write_text("---\ntitle: A story that is built\nticket:\n  2\nstatus: built\n---\n", encoding="utf-8")
    again = store.entries(program, "doctor")[1]
    rows = {row.ref: row for row in ticket_tree.read_statuses(program, "doctor")}
    assert (again.plan, again.status) == (rows["1.2"].plan, rows["1.2"].status) == (None, "planned")
    assert again.plan_frontmatter is None
    for entry in store.entries(program, "doctor"):
        assert (entry.story_file, entry.plan) == (rows[entry.ref].story, rows[entry.ref].plan)


@pytest.mark.parametrize("damage", ["bytes", "folder"])
def test_a_ticket_file_that_cannot_be_read_is_unavailable_not_a_crash(program: Path, damage: str) -> None:
    """A ticket file that is not UTF-8, or a folder whose name reads as one, makes the store unreadable: one
    ``StoreUnavailable``, never a ``UnicodeDecodeError`` or an ``OSError`` out of the adapter."""
    tickets = store.epics(program, "doctor")[0].folder / "tickets"
    if damage == "bytes":
        (tickets / "story-a-story-that-is-done.md").write_bytes(b"---\nid: 1\ntype: story\n---\n\xff\xfe broken\n")
    else:
        (tickets / "story-a-folder.md").mkdir()
    with pytest.raises(store.StoreUnavailable):
        store.entries(program, "doctor")


# -- doctor Story 83.7: what the deferred-work readers and writers take from the adapter ------------------------------


def test_the_ledger_path_is_handed_whether_or_not_the_ledger_is_there(program: Path) -> None:
    """A writer (intake, promotion, the verdict applier) creates the ledger where the adapter says it is."""
    for name in ("doctor", "guild"):
        path = store.deferred_work_ledger_path(program, name)
        assert path == store.initiative_folder(program, name) / "deferred-work-ledger.md"
    assert store.deferred_work_ledger_path(program, "doctor").is_file()
    assert not store.deferred_work_ledger_path(program, "guild").exists()
    with pytest.raises(store.StoreUnavailable):
        store.deferred_work_ledger_path(program, "atlas")  # the fixture program holds no atlas initiative


def test_the_memlog_path_is_handed_whether_or_not_the_memlog_is_there(tmp_path: Path) -> None:
    """Doctor Story 83.4: ``spec-surface`` reads a Spec's reconcile lines from its initiative's ``.memlog.md``, and the
    scoped stamp appends one there, creating it when it is absent."""
    kit.build_store(tmp_path, [kit.Initiative(name="doctor", memlog="- (note) one\n"), kit.Initiative(name="guild")])
    for name in ("doctor", "guild"):
        assert store.initiative_memlog(tmp_path, name) == store.initiative_folder(tmp_path, name) / ".memlog.md"
    assert store.initiative_memlog(tmp_path, "doctor").read_text(encoding="utf-8") == "- (note) one\n"
    assert not store.initiative_memlog(tmp_path, "guild").exists()
    with pytest.raises(store.StoreUnavailable):
        store.initiative_memlog(tmp_path, "atlas")  # the tree holds no atlas initiative


def test_a_stations_tier3_ledger_is_in_its_tier3_folder_and_named_by_its_project(program: Path) -> None:
    path = store.tier3_deferred_work(program, "pyforge-doctor")
    assert path == planning_store.execution_dir(program, "doctor") / "deferred-work.md"
    assert not path.exists()
    assert store.project_slug("doctor") == planning_store.execution_dir(program, "doctor").parent.name
    assert store.project_slug("guild") == "guild"
    with pytest.raises(planning_store.PlanningStoreError):
        store.tier3_deferred_work(program, "guild")
    with pytest.raises(planning_store.PlanningStoreError):
        store.project_slug("pyforge-guild")


def test_the_nine_initiatives_are_named_without_a_checkout() -> None:
    assert store.initiative_names() == planning_store.initiatives()
    assert store.initiative_names()[-1] == "guild"


def test_the_store_and_each_ledger_are_named_relative_to_a_checkout_root(program: Path) -> None:
    """A source that reads git trees (``hunk-survival``) matches paths, so it takes them relative to the root."""
    assert program / store.store_rel() == planning_store.store_root(program)
    for name in planning_store.initiatives():
        folder = planning_store.initiative_dir(program, name)
        assert program / store.initiative_rel(name) == folder
        assert program / store.deferred_work_ledger_rel(name) == folder / "deferred-work-ledger.md"
        assert not store.initiative_rel(name).startswith(("/", "./"))
    assert (
        store.deferred_work_ledger_rel("doctor")
        == store.deferred_work_ledger(program, "doctor").relative_to(program).as_posix()
    )
    with pytest.raises(planning_store.PlanningStoreError):
        store.initiative_rel("pyforge-guild")


# -- doctor Story 83.3: the requirement grammar of tickets.py, the id map, the PRDs and the companion folders ---------

#: A two-row id map in the tracked map's shape (steward Story 164.4): a station's Spec and a cutover Spec whose
#: ledger rows carry a short prefix and whose companions sit in a folder of their own.
_ID_MAP = """\
schema: "pyforge.capability-id-map/v1"
prefixes:
  - prefix: "DOCTOR"
    spec: "pyforge-doctor"
    space: "CAP"
    initiative: "{doctor}"
    companions: "."
    cited_by: ["spec-pyforge-doctor", "pyforge-doctor"]
    ledger_prefix: "pyforge-doctor"
  - prefix: "CHNSTN"
    spec: "one-chain-per-station"
    space: "CAP"
    initiative: "{guild}"
    companions: "one-chain-per-station"
    cited_by: ["spec-one-chain-per-station", "fnd"]
    ledger_prefix: "fnd"
capabilities:
  - id: "DOCTOR-CAP-104"
    spec: "pyforge-doctor"
    n: "104"
    ledger: "pyforge-doctor:CAP-104"
    handle: "one adapter for the store"
"""


def _with_id_map(root: Path) -> Path:
    path = root / "docs" / "foundry" / "capability-id-map.yaml"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        _ID_MAP.format(
            doctor=planning_store.initiative_dir(root, "doctor").name,
            guild=planning_store.initiative_dir(root, "guild").name,
        ),
        encoding="utf-8",
    )
    return root


def test_a_requirement_line_is_read_by_the_grammar_tickets_py_declares(tmp_path: Path) -> None:
    """Story 83.3's And: the adapter follows ``tickets.py`` on a numbered item, a table row, a dash separator, a
    lower-case id and an id inside an HTML comment."""
    body = (
        "## Requirements\n\n"
        "1. CHNSTN-CAP-1: a numbered item is a requirement\n"
        "- FTFLAG-CAP-1 — a dash separates the id from its text\n"
        "- lower-cap-3: a lower-case id is none\n"
        "- A-CAP-5 - a hyphen and a space separate the id from its text\n"
        "- B-CAP-6 -- a double hyphen separates the id from its text\n"
        "<!--\n- CMNT-CAP-4: an id inside an HTML comment is none\n-->\n"
        "\n| id | text |\n|---|---|\n| GATCOV-CAP-2 | a table row is a requirement |\n"
    )
    root = _guild_variant(tmp_path, body=body)
    ticket = store.initiative_ticket(root, "guild")
    assert [(r.id, r.text) for r in ticket.requirements] == [
        ("CHNSTN-CAP-1", "a numbered item is a requirement"),
        ("FTFLAG-CAP-1", "a dash separates the id from its text"),
        ("A-CAP-5", "a hyphen and a space separate the id from its text"),
        ("B-CAP-6", "a double hyphen separates the id from its text"),
        ("GATCOV-CAP-2", "a table row is a requirement"),
    ]
    lines = ticket.path.read_text(encoding="utf-8").split("\n")
    assert [lines[r.line - 1].count(r.id) for r in ticket.requirements] == [1] * 5


def test_an_item_indented_by_one_space_and_an_indented_table_row_are_requirements(tmp_path: Path) -> None:
    """Doctor Story 84.5 (DW-doctor-83-3-5): ``tickets.py`` takes a line as detail only at two spaces or a tab, and
    trims a table row before it reads it, so a list item indented by one space and an indented table row are each a
    requirement line; the adapter reads them the same."""
    body = (
        "## Requirements\n\n"
        "- A-CAP-1: first\n"
        " - B-CAP-2: an item indented by one space is a requirement\n"
        "  - a line indented by two spaces is detail\n"
        "\n| id | text |\n|---|---|\n"
        "  | C-CAP-3 | an indented table row is a requirement |\n"
    )
    root = _guild_variant(tmp_path, body=body)
    requirements = store.initiative_ticket(root, "guild").requirements
    assert [r.id for r in requirements] == ["A-CAP-1", "B-CAP-2", "C-CAP-3"]
    assert requirements[1].detail == ("- a line indented by two spaces is detail",)


def test_a_line_with_no_list_marker_is_a_requirement_as_tickets_py_declares_it(tmp_path: Path) -> None:
    """Doctor Story 84.5 (DW-doctor-83-3-6): ``tickets.py`` strips a list marker when there is one and declares a
    marker-less ``ID: text`` line of a requirement section too; prose that opens with no id stays none."""
    body = (
        "## Requirements\n\n"
        "- A-CAP-1: a listed line\n"
        "D-CAP-4: a line with no list marker is a requirement\n"
        "Not a list item: NOTREQ-CAP-8: prose.\n"
    )
    root = _guild_variant(tmp_path, body=body)
    requirements = store.initiative_ticket(root, "guild").requirements
    assert [(r.id, r.text) for r in requirements] == [
        ("A-CAP-1", "a listed line"),
        ("D-CAP-4", "a line with no list marker is a requirement"),
    ]


def test_a_capabilities_matrix_section_is_a_requirement_section(tmp_path: Path) -> None:
    """Doctor Story 84.5 (DW-doctor-83-1-8): ``## Capabilities Matrix`` is one of the three sections ``tickets.py``
    reads requirement lines from (its ``SPEC_SECTIONS``), beside ``## Requirements`` and ``## Capabilities``."""
    body = "## Capabilities Matrix\n\n| id | text |\n|---|---|\n| MATRIX-CAP-1 | a matrix row is a requirement |\n"
    root = _guild_variant(tmp_path, body=body)
    assert [r.id for r in store.initiative_ticket(root, "guild").requirements] == ["MATRIX-CAP-1"]


def test_the_initiative_ticket_names_its_specs_by_slug(program: Path) -> None:
    assert store.initiative_ticket(program, "guild").specs == (
        "spec-one-chain-per-station",
        "spec-feature-flag-governance",
    )
    assert store.initiative_ticket(program, "doctor").specs == ()
    assert store.project_slug("doctor") == "pyforge-doctor"
    assert store.project_slug("guild") == "guild"


def test_the_capability_map_resolves_a_ledger_row_in_either_form(program: Path) -> None:
    mapping = store.capability_map(_with_id_map(program))
    assert mapping.resolve("pyforge-doctor:CAP-104") == "DOCTOR-CAP-104"
    assert mapping.resolve("DOCTOR-CAP-104") == "DOCTOR-CAP-104"
    assert mapping.resolve("fnd:CAP-7") == "CHNSTN-CAP-7"
    assert mapping.resolve("nowhere:CAP-1") is None
    assert mapping.resolve("CAP-1") is None
    assert mapping.headings["DOCTOR-CAP-104"] == "one adapter for the store"
    assert mapping.prefix_of("spec-pyforge-doctor") == "DOCTOR"
    row = mapping.row("CHNSTN")
    assert row is not None and row.initiative == "guild" and row.cited_by == ("spec-one-chain-per-station", "fnd")
    assert store.companion_folder(program, row) == store.initiative_folder(program, "guild") / "one-chain-per-station"
    doctor = mapping.row("DOCTOR")
    assert doctor is not None and store.companion_folder(program, doctor) == store.initiative_folder(program, "doctor")


def test_a_tree_with_no_capability_map_is_unavailable(program: Path) -> None:
    with pytest.raises(store.StoreUnavailable, match="no capability id map"):
        store.capability_map(program)


def test_the_prds_companion_folders_and_breakdown_are_handed(tmp_path: Path) -> None:
    fixture = _fixture()
    files = {
        "prd-doctor-2026-07-25/prd-doctor-2026-07-25.md": "# PRD\n",
        "prd-empty/notes.md": "no document named for its folder\n",
        "architecture-doctor-2026-07-25/architecture-doctor-2026-07-25.md": "# Architecture\n",
    }
    initiatives = tuple(
        dataclasses.replace(initiative, files=files) if initiative.name == "doctor" else initiative
        for initiative in fixture.PROGRAM
    )
    kit.build_store(tmp_path, initiatives)
    folder = store.initiative_folder(tmp_path, "doctor")
    assert store.prd_files(tmp_path, "doctor") == (folder / "prd-doctor-2026-07-25" / "prd-doctor-2026-07-25.md",)
    assert store.companion_folders(tmp_path, "doctor", "prd") == (
        folder / "prd-doctor-2026-07-25",
        folder / "prd-empty",
    )
    assert store.companion_folders(tmp_path, "doctor", "architecture") == (folder / "architecture-doctor-2026-07-25",)
    assert store.breakdown(tmp_path, "doctor") == folder / "tickets" / "tickets.toml"
    assert store.breakdown(tmp_path, "guild") is None
    assert store.prd_files(tmp_path, "guild") == ()
    with pytest.raises(ValueError, match="no companion kind"):
        store.companion_folders(tmp_path, "doctor", "brief")


def test_the_ticket_path_is_handed_whether_or_not_it_reads(program: Path) -> None:
    path = store.initiative_ticket_path(program, "doctor")
    assert path == store.initiative_ticket(program, "doctor").path
    path.write_text("---\n- not\n- a mapping\n---\n", encoding="utf-8")
    assert store.initiative_ticket_path(program, "doctor") == path
    with pytest.raises(store.StoreUnavailable):
        store.initiative_ticket(program, "doctor")


def test_the_ticket_tree_script_is_named_relative_to_a_checkout_root() -> None:
    """Doctor Story 83.8: the drift check cites the ticket tree's script as a writer; the adapter names it as the
    resolver does, relative to a checkout root, so no source spells its path."""
    rel = store.tickets_script_rel()

    assert rel == planning_store.tickets_script(Path()).as_posix()
    assert not Path(rel).is_absolute()
    assert rel.endswith(".py")


# -- what ticket-trace and spec-lint need (doctor Story 83.11) ------------------------------------------------------


def test_the_linter_is_handed_every_ticket_file_and_nothing_else_beside_the_ticket(tmp_path: Path) -> None:
    """The initiative ticket, each listed epic's ticket and each story file, whatever its status; no plan, no ledger,
    no memlog, no research and no companion folder."""
    fixture = _fixture()
    files = {
        "research/notes.md": "# Research\n",
        "prd-doctor-2026-07-25/prd-doctor-2026-07-25.md": "# PRD\n",
        "architecture-doctor-2026-07-25/architecture-doctor-2026-07-25.md": "# Architecture\n",
    }
    initiatives = tuple(
        dataclasses.replace(initiative, files=files, memlog="- 2026-12-16 (decision) a line\n")
        if initiative.name == "doctor"
        else initiative
        for initiative in fixture.PROGRAM
    )
    kit.build_store(tmp_path, initiatives)
    folder = store.initiative_folder(tmp_path, "doctor")
    first_epic, second_epic = store.epics(tmp_path, "doctor")

    handed = store.lint_tickets(tmp_path, "doctor")

    # The story file of the entry titled "A story with no plan" ends in `-plan.md` too: a ticket is known by what core's
    # reader joins, never by its file name.
    assert handed == (
        folder / f"{folder.name}.md",
        first_epic.folder / f"{first_epic.slug}.md",
        second_epic.folder / f"{second_epic.slug}.md",
        first_epic.folder / "tickets" / "story-a-story-that-is-done.md",
        first_epic.folder / "tickets" / "story-a-story-with-no-plan.md",
    )
    assert not set(handed) & {entry.plan for entry in store.entries(tmp_path, "doctor")}
    guild = store.initiative_folder(tmp_path, "guild")
    assert store.lint_tickets(tmp_path, "guild") == (guild / f"{guild.name}.md",)


def test_the_linter_of_a_tree_with_no_store_is_unavailable(tmp_path: Path) -> None:
    with pytest.raises(store.StoreUnavailable):
        store.lint_tickets(tmp_path, "doctor")


def test_the_ticket_tree_script_doctor_runs_is_its_own_checkout_s(tmp_path: Path) -> None:
    """Doctor runs the ticket tree's script from the checkout it lives in, found from the core resolver walking up
    from a start (its own file), never from the judged tree."""
    checkout = tmp_path / "checkout"
    script = planning_store.tickets_script(checkout)
    script.parent.mkdir(parents=True)
    script.write_text("# the ticket tree's script\n", encoding="utf-8")
    start = checkout / "src" / "pkg" / "module.py"

    assert store.checkout_tickets_script(start) == script
    with pytest.raises(FileNotFoundError, match="ticket tree"):
        store.checkout_tickets_script(tmp_path / "elsewhere" / "module.py")


def test_the_linter_doctor_runs_is_its_own_package_s() -> None:
    """Doctor Story 87.1 (DOCTOR-CAP-114): the linter is a module of ``pyforge.doctor``, with the ``frontmatter``
    module it imports and its upstream licence beside it, and no part of its path is the BMAD install."""
    linter = store.packaged_spec_lint_script()
    package = Path(store.__file__).resolve().parents[1]

    assert linter == package / "bmad_spec_lint" / "spec_lint.py"
    assert linter.is_file()
    assert (linter.parent / "frontmatter.py").is_file()
    assert "MIT License" in (linter.parent / "LICENSE").read_text(encoding="utf-8")
    assert "_bmad" not in linter.parts


def test_the_packaged_linter_is_upstreams_at_v7_2_1_byte_for_byte() -> None:
    """Doctor Story 87.1: the move changes no rule. The two files are BMAD-METHOD v7.2.1's
    ``skills/method/bmod-method/scripts/``, the last release that ships the linter; a formatter must never touch them."""
    folder = store.packaged_spec_lint_script().parent
    digests = {
        name: hashlib.sha256((folder / name).read_bytes()).hexdigest() for name in ("spec_lint.py", "frontmatter.py")
    }

    assert digests == {
        "spec_lint.py": "09b89ef6cd5e51ae918cca81533bcc079d64014b1f964b9f11a9ef87a1aceac4",
        "frontmatter.py": "8fde5bcdae46eb172a06face521b23b8cc883db1a56e71533efa5572154620ec",
    }


# -- doctor Story 86.1: the files that hold an id, read from a revision -------------------------------------------------


def test_the_files_that_hold_an_initiatives_ids_are_named_relative_to_a_checkout_root(program: Path) -> None:
    """``id-mint-collision`` reads git trees, so it takes the ticket, the Epics' table and an epic's entries by their
    path below a checkout root, the resolver's folders and the v7 layout's names."""
    for name in planning_store.initiatives():
        folder = planning_store.initiative_dir(program, name)
        assert program / store.initiative_ticket_rel(name) == folder / f"{folder.name}.md"
        assert program / store.breakdown_rel(name) == folder / "tickets" / "tickets.toml"
        assert (
            program / store.epic_breakdown_rel(name, "epic-x")
            == folder / "tickets" / "epic-x" / "tickets" / "tickets.toml"
        )
        assert not store.breakdown_rel(name).startswith(("/", "./"))
    with pytest.raises(planning_store.PlanningStoreError):
        store.breakdown_rel("pyforge-guild")


def test_a_path_is_classified_by_the_ids_it_holds() -> None:
    for name in planning_store.initiatives():
        assert store.id_bearing_file(store.initiative_ticket_rel(name)) == (name, "ticket", None)
        assert store.id_bearing_file(store.breakdown_rel(name)) == (name, "epics", None)
        assert store.id_bearing_file(store.epic_breakdown_rel(name, "epic-x")) == (name, "entries", "epic-x")
        folder = store.initiative_rel(name)
        for other in (
            f"{folder}/.memlog.md",
            f"{folder}/contract.md",
            f"{folder}/tickets/epic-x/epic-x.md",
            f"{folder}/tickets/epic-x/tickets/story-y-plan.md",
            f"{folder}/tickets/epic-x/tickets/deeper/tickets/tickets.toml",
            f"{folder}/capabilities-x/{folder.rsplit('/', 1)[-1]}.md",
        ):
            assert store.id_bearing_file(other) is None, other
    assert store.id_bearing_file("docs/dreams/pyforge-station-x.md") is None
    assert store.id_bearing_file("") is None


def test_requirement_lines_and_tables_read_from_text_are_the_ones_read_from_the_file(program: Path) -> None:
    """A source that judges a revision hands the blob's text: the grammar and the tables are the file readers'."""
    ticket = store.initiative_ticket(program, "doctor")
    assert ticket.requirements
    assert store.requirements_in_text(ticket.path.read_text(encoding="utf-8"), "a blob") == ticket.requirements

    breakdown = store.breakdown(program, "doctor")
    assert breakdown is not None
    tables = store.breakdown_tables(breakdown.read_text(encoding="utf-8"), "epic", "a blob")
    assert [store.tree_id(table.get("id")) for table in tables] == [epic.id for epic in store.epics(program, "doctor")]
    assert [table["title"] for table in tables] == [epic.title for epic in store.epics(program, "doctor")]


def test_text_that_is_no_store_file_raises_store_unavailable() -> None:
    with pytest.raises(store.StoreUnavailable, match="a blob"):
        store.breakdown_tables("[[epic]\nid = 1\n", "epic", "a blob")
    with pytest.raises(store.StoreUnavailable, match="a blob"):
        store.breakdown_tables("epic = 3\n", "epic", "a blob")
    with pytest.raises(store.StoreUnavailable, match="a blob"):
        store.requirements_in_text("---\n: : not a mapping\n  - [\n---\n## Requirements\n", "a blob")
    assert store.breakdown_tables("", "epic", "a blob") == ()


def test_a_table_id_is_the_one_the_tree_compares() -> None:
    assert store.tree_id(86) == "86"
    assert store.tree_id("86") == "86"
    assert store.tree_id("A1") == "A1"
    assert store.tree_id(True) is None
    assert store.tree_id("no way") is None
    assert store.tree_id(None) is None
