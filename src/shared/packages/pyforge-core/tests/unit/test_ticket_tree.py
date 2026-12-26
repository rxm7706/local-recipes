"""``pyforge.core.ticket_tree``: the one reader of the ticket tree (marshal Story 139.1, CORE-CAP-17).

Package half: every case runs on a fake process runner or on a tree written under ``tmp_path`` (and the by-path
case on the fixture tree tracked in this package), so the module runs from a copy of the package alone.
"""

from __future__ import annotations

import json
import subprocess
import sys
from collections.abc import Sequence
from pathlib import Path

import pytest

from pyforge.core import planning_store, ticket_tree
from pyforge.core.errors import PyforgeError
from pyforge.core.process import PosixProcess, ProcessError, ProcessResult
from pyforge.core.ticket_tree import TicketRow, TicketStoreRefused, TicketTreeError

PACKAGE_DIR = Path(__file__).resolve().parents[2]
BY_PATH_SCRIPT = PACKAGE_DIR / "tests" / "by_path" / "read_fixture_store.py"
FIXTURE_ROOT = PACKAGE_DIR / "tests" / "fixtures" / "ticket_store"


class FakeRunner:
    """A ``ProcessPort`` that records each call and answers with one result."""

    def __init__(self, result: ProcessResult | None = None, error: ProcessError | None = None) -> None:
        self.result = result if result is not None else ProcessResult(0, '{"ok": true}', "")
        self.error = error
        self.calls: list[tuple[list[str], Path]] = []

    def run(self, argv: Sequence[str], *, cwd: Path, timeout_s: float | None = None) -> ProcessResult:
        self.calls.append((list(argv), cwd))
        if self.error is not None:
            raise self.error
        return self.result

    def is_alive(self, pid: int) -> bool:  # pragma: no cover - not used here
        return False

    def process_start_time(self, pid: int) -> float | None:  # pragma: no cover - not used here
        return None

    def spawn_detached(self, argv: Sequence[str], *, cwd: Path, log_path: Path) -> int:  # pragma: no cover
        raise AssertionError("the reader never spawns")


ROOT = Path("/checkout")


@pytest.fixture(autouse=True)
def _default_runner(monkeypatch: pytest.MonkeyPatch) -> None:
    """Every case starts on the default runner, whatever the session's environment sets."""
    monkeypatch.delenv("PYFORGE_TICKETS_RUNNER", raising=False)


def _head(root: Path = ROOT) -> list[str]:
    return [sys.executable, str(planning_store.tickets_script(root)), "--project-root", str(root)]


# -- which runner starts the script --------------------------------------------------------------------------------


def test_the_default_runner_is_the_environments_own_python():
    script = planning_store.tickets_script(ROOT)
    assert ticket_tree.runner_argv(script, {}) == [sys.executable, str(script)]
    assert ticket_tree.runner_argv(script, {ticket_tree.RUNNER_ENV: ""}) == [sys.executable, str(script)]
    assert ticket_tree.runner_argv(script, {ticket_tree.RUNNER_ENV: "python"}) == [sys.executable, str(script)]


def test_the_uv_runner_runs_the_script_the_way_bmad_ships_it():
    script = planning_store.tickets_script(ROOT)
    assert ticket_tree.runner_argv(script, {ticket_tree.RUNNER_ENV: "uv"}) == ["uv", "run", str(script)]


def test_the_runner_is_read_from_the_environment_at_call_time(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv(ticket_tree.RUNNER_ENV, "uv")
    runner = FakeRunner()
    ticket_tree.status(ROOT, "marshal", runner=runner)
    assert runner.calls[0][0][:3] == ["uv", "run", str(planning_store.tickets_script(ROOT))]


def test_a_runner_the_reader_does_not_know_raises_before_any_call(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv(ticket_tree.RUNNER_ENV, "pip")
    runner = FakeRunner()
    with pytest.raises(TicketTreeError, match="PYFORGE_TICKETS_RUNNER='pip' is not one of python, uv"):
        ticket_tree.status(ROOT, "marshal", runner=runner)
    assert runner.calls == []


# -- through the script: the argv ----------------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("call", "tail"),
    [
        (lambda r: ticket_tree.status(ROOT, "marshal", runner=r), ["status", "{marshal}"]),
        (lambda r: ticket_tree.next_tickets(ROOT, "marshal", runner=r), ["next", "{marshal}"]),
        (lambda r: ticket_tree.find(ROOT, "marshal", "139.1", runner=r), ["find", "{marshal}", "139.1"]),
        (lambda r: ticket_tree.trace(ROOT, "marshal", runner=r), ["trace", "{marshal}"]),
        (
            lambda r: ticket_tree.mark(ROOT, "marshal", "139.1", "done", runner=r),
            ["mark", "{marshal}", "139.1", "done"],
        ),
        (lambda r: ticket_tree.program_status(ROOT, runner=r), ["status", "{program}"]),
    ],
    ids=["status", "next_tickets", "find", "trace", "mark", "program_status"],
)
def test_each_command_runs_the_script_once_with_the_project_root_and_the_folder(call, tail):
    runner = FakeRunner()
    assert call(runner) == {"ok": True}
    folders = {
        "{marshal}": str(planning_store.initiative_dir(ROOT, "marshal")),
        "{program}": str(planning_store.store_root(ROOT)),
    }
    assert runner.calls == [([*_head(), *(folders.get(part, part) for part in tail)], ROOT)]
    argv = runner.calls[0][0]
    assert argv[argv.index("--project-root") + 1] == str(ROOT)


def test_mark_passes_the_blocked_reason_and_the_assignee():
    runner = FakeRunner()
    ticket_tree.mark(
        ROOT, "pyforge-doctor", "83.1", "blocked", blocked_reason="waits on 164.3", assignee="me", runner=runner
    )
    folder = str(planning_store.initiative_dir(ROOT, "doctor"))
    assert runner.calls[0][0] == [
        *_head(),
        "mark",
        folder,
        "83.1",
        "blocked",
        "--blocked",
        "waits on 164.3",
        "--assignee",
        "me",
    ]


def test_a_command_takes_the_guild_initiative():
    runner = FakeRunner()
    ticket_tree.status(ROOT, "guild", runner=runner)
    assert runner.calls[0][0][-1] == str(planning_store.initiative_dir(ROOT, "guild"))


def test_a_name_that_is_no_initiative_raises_before_any_call():
    runner = FakeRunner()
    with pytest.raises(planning_store.PlanningStoreError):
        ticket_tree.status(ROOT, "nobody", runner=runner)
    assert runner.calls == []


def test_the_one_json_object_is_returned_whole():
    payload = {"tickets": [{"ref": "1.1", "status": "done"}], "counts": {"total": 1}}
    assert ticket_tree.status(ROOT, "marshal", runner=FakeRunner(ProcessResult(0, json.dumps(payload), ""))) == payload


# -- through the script: the failures ------------------------------------------------------------------------------


def test_exit_2_raises_ticket_store_refused_with_the_scripts_text():
    stderr = "Installed 1 package in 4ms\n" + json.dumps({"error": "mark is for a repo store"}) + "\n"
    with pytest.raises(TicketStoreRefused) as caught:
        ticket_tree.mark(ROOT, "marshal", "1.1", "done", runner=FakeRunner(ProcessResult(2, "", stderr)))
    assert str(caught.value) == "mark is for a repo store"
    assert caught.value.returncode == 2


def test_exit_1_raises_ticket_tree_error_with_the_scripts_text():
    stderr = json.dumps({"error": "no ticket matches '9.9'"}) + "\n"
    with pytest.raises(TicketTreeError) as caught:
        ticket_tree.find(ROOT, "marshal", "9.9", runner=FakeRunner(ProcessResult(1, "", stderr)))
    assert str(caught.value) == "no ticket matches '9.9'"
    assert caught.value.returncode == 1


def test_another_exit_raises_ticket_tree_error_with_the_raw_text():
    with pytest.raises(TicketTreeError, match="Traceback: boom"):
        ticket_tree.trace(ROOT, "marshal", runner=FakeRunner(ProcessResult(3, "", "Traceback: boom\n")))


@pytest.mark.parametrize("stdout", ["", "not json", "[1, 2]", '"text"', '{"a": 1}\n{"b": 2}'])
def test_output_that_is_not_one_json_object_raises_ticket_tree_error(stdout):
    with pytest.raises(TicketTreeError):
        ticket_tree.status(ROOT, "marshal", runner=FakeRunner(ProcessResult(0, stdout, "")))


def test_a_script_that_cannot_start_raises_ticket_tree_error():
    runner = FakeRunner(error=ProcessError("executable not found: 'uv'"))
    with pytest.raises(TicketTreeError, match="could not run"):
        ticket_tree.next_tickets(ROOT, "marshal", runner=runner)


def test_both_failures_are_pyforge_errors_and_distinct():
    assert issubclass(TicketStoreRefused, PyforgeError)
    assert issubclass(TicketTreeError, PyforgeError)
    assert not issubclass(TicketStoreRefused, TicketTreeError)
    assert not issubclass(TicketTreeError, TicketStoreRefused)


# -- without a process: a written tree -----------------------------------------------------------------------------


def _write(path: Path, text: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def _container(folder: Path, kind: str, title: str) -> Path:
    _write(folder / f"{folder.name}.md", f"---\ntype: {kind}\ntitle: {title}\n---\n# {title}\n")
    return folder


def _initiative(root: Path, station: str, epics: str = "") -> Path:
    store = planning_store.store_root(root)
    _container(store, "program", "PyForge")
    folder = _container(planning_store.initiative_dir(root, station), "initiative", station)
    if epics:
        _write(folder / "tickets" / "tickets.toml", epics)
    return folder


def _epic(initiative: Path, slug: str, entries: str) -> Path:
    folder = _container(initiative / "tickets" / slug, "epic", slug)
    _write(folder / "tickets" / "tickets.toml", entries)
    return folder / "tickets"


def _story(directory: Path, name: str, number: int | str | None, title: str, extra: str = "") -> None:
    id_line = "" if number is None else f"id: {number}\n"
    _write(directory / name, f'---\n{id_line}type: story\ntitle: "{title}"\n{extra}---\n\n# {title}\n')


def _plan(directory: Path, name: str, ticket: int | str, status: str, extra: str = "") -> None:
    _write(directory / name, f'---\ntitle: "plan"\nticket: {ticket}\nstatus: {status}\n{extra}---\n')


EPICS = """
[[epic]]
id = 1
slug = "epic-1-alpha"
title = "Alpha"

[[epic]]
id = 2
slug = "epic-2-beta"
title = "Beta"
"""

ALPHA = """
[[entry]]
id = 1
type = "story"
title = "Planned, a plan says done"
ledger_key = "1-1-done"

[[entry]]
id = 2
type = "story"
title = "A story file, no plan"
ledger_key = "1-2-backlog"

[[entry]]
id = 3
type = "story"
title = "Neither file"
ledger_key = "1-3-planned"
"""

BETA = """
[[entry]]
id = 1
type = "spike"
title = "Blocked by its plan"
ledger_key = "2-1-blocked"
"""


@pytest.fixture
def tree(tmp_path: Path) -> Path:
    initiative = _initiative(tmp_path, "marshal", EPICS)
    alpha = _epic(initiative, "epic-1-alpha", ALPHA)
    _story(alpha, "story-planned-a-plan-says-done.md", 1, "Planned, a plan says done")
    _plan(alpha, "story-planned-a-plan-says-done-plan.md", 1, "done", 'surface: ["src/a.py"]\ndifficulty: high\n')
    _story(alpha, "story-a-story-file-no-plan.md", 2, "A story file, no plan", "surface: [src/b.py]\ndifficulty: low\n")
    beta = _epic(initiative, "epic-2-beta", BETA)
    _plan(beta, "spike-blocked-by-its-plan-plan.md", 1, "blocked", 'blocked_reason: "waits"\n')
    _initiative(tmp_path, "guild")
    return tmp_path


@pytest.fixture
def no_process(monkeypatch: pytest.MonkeyPatch) -> FakeRunner:
    """Any process the reader would start is recorded here, and the real seams refuse to start one."""
    recorder = FakeRunner()
    monkeypatch.setattr(ticket_tree, "PosixProcess", lambda: recorder)

    def refuse(*args: object, **kwargs: object) -> None:
        raise AssertionError("read_statuses started a process")

    monkeypatch.setattr(subprocess, "run", refuse)
    monkeypatch.setattr(subprocess, "Popen", refuse)
    return recorder


def test_read_statuses_gives_one_row_per_ticket_with_the_plans_status_backlog_and_planned(tree, no_process):
    rows = ticket_tree.read_statuses(tree, "marshal")
    alpha = planning_store.initiative_dir(tree, "marshal") / "tickets" / "epic-1-alpha" / "tickets"
    beta = alpha.parent.parent / "epic-2-beta" / "tickets"
    assert rows == [
        TicketRow(
            ref="1.1",
            title="Planned, a plan says done",
            type="story",
            ledger_key="1-1-done",
            status="done",
            story=alpha / "story-planned-a-plan-says-done.md",
            plan=alpha / "story-planned-a-plan-says-done-plan.md",
        ),
        TicketRow(
            ref="1.2",
            title="A story file, no plan",
            type="story",
            ledger_key="1-2-backlog",
            status="backlog",
            story=alpha / "story-a-story-file-no-plan.md",
        ),
        TicketRow(ref="1.3", title="Neither file", type="story", ledger_key="1-3-planned", status="planned"),
        TicketRow(
            ref="2.1",
            title="Blocked by its plan",
            type="spike",
            ledger_key="2-1-blocked",
            status="blocked",
            plan=beta / "spike-blocked-by-its-plan-plan.md",
        ),
    ]
    assert no_process.calls == []


def test_read_statuses_takes_the_pyforge_form_and_the_guild(tree, no_process):
    assert ticket_tree.read_statuses(tree, "pyforge-marshal") == ticket_tree.read_statuses(tree, "marshal")
    assert ticket_tree.read_statuses(tree, "guild") == []
    assert no_process.calls == []


def test_read_statuses_follows_the_epic_order_the_initiative_lists(tmp_path, no_process):
    beta_first = "\n\n".join(reversed(EPICS.strip().split("\n\n")))
    initiative = _initiative(tmp_path, "doctor", beta_first)
    _epic(initiative, "epic-1-alpha", ALPHA)
    _epic(initiative, "epic-2-beta", BETA)
    assert [row.ref for row in ticket_tree.read_statuses(tmp_path, "doctor")] == ["2.1", "1.1", "1.2", "1.3"]


def test_a_story_files_own_status_counts_when_no_plan_joins(tree, no_process):
    alpha = planning_store.initiative_dir(tree, "marshal") / "tickets" / "epic-1-alpha" / "tickets"
    _story(alpha, "story-a-story-file-no-plan.md", 2, "A story file, no plan", "status: ready-for-dev\n")
    assert ticket_tree.read_statuses(tree, "marshal")[1].status == "ready-for-dev"


def test_a_plan_joins_by_the_story_files_stem_and_an_unknown_status_reads_blocked(tree, no_process):
    alpha = planning_store.initiative_dir(tree, "marshal") / "tickets" / "epic-1-alpha" / "tickets"
    _plan(alpha, "story-a-story-file-no-plan-plan.md", "story-a-story-file-no-plan", "half-done")
    assert ticket_tree.read_statuses(tree, "marshal")[1].status == "blocked"


def test_a_plan_that_names_nothing_is_skipped(tree, no_process):
    alpha = planning_store.initiative_dir(tree, "marshal") / "tickets" / "epic-1-alpha" / "tickets"
    _plan(alpha, "story-orphan-plan.md", 42, "done")
    assert [row.status for row in ticket_tree.read_statuses(tree, "marshal")] == [
        "done",
        "backlog",
        "planned",
        "blocked",
    ]


def test_two_plans_for_one_ticket_raise(tree, no_process):
    alpha = planning_store.initiative_dir(tree, "marshal") / "tickets" / "epic-1-alpha" / "tickets"
    _plan(alpha, "story-second-plan.md", 1, "in-progress")
    with pytest.raises(TicketTreeError, match="both plans for ticket"):
        ticket_tree.read_statuses(tree, "marshal")


def test_a_story_file_no_entry_lists_is_a_row_after_the_entries(tree, no_process):
    alpha = planning_store.initiative_dir(tree, "marshal") / "tickets" / "epic-1-alpha" / "tickets"
    _story(alpha, "story-unlisted.md", 7, "Unlisted")
    _story(alpha, "story-no-id.md", None, "No id")
    rows = ticket_tree.read_statuses(tree, "marshal")
    assert [(row.ref, row.ledger_key, row.status) for row in rows[3:5]] == [
        ("1.7", None, "backlog"),
        ("story-no-id.md", None, "backlog"),
    ]


def test_an_initiative_that_holds_its_entries_directly_names_them_by_id(tmp_path, no_process):
    initiative = _initiative(tmp_path, "scribe", ALPHA)
    _story(initiative / "tickets", "story-a-story-file-no-plan.md", 2, "A story file, no plan")
    assert [(row.ref, row.status) for row in ticket_tree.read_statuses(tmp_path, "scribe")] == [
        ("1", "planned"),
        ("2", "backlog"),
        ("3", "planned"),
    ]


def test_quoted_and_commented_frontmatter_values_read_as_text(tmp_path, no_process):
    initiative = _initiative(tmp_path, "herald", EPICS)
    alpha = _epic(initiative, "epic-1-alpha", ALPHA)
    _write(alpha / "p.md", "---\nticket: '1'\nstatus: in-review # set by the build\n---\n")
    _write(alpha / "s.md", '---\nid: "2"\ntype: story\ntitle: "Say \\"hi\\""\nstatus: \'draft\'\n---\n')
    rows = ticket_tree.read_statuses(tmp_path, "herald")
    assert [(row.status, row.title) for row in rows[:2]] == [
        ("in-review", "Planned, a plan says done"),
        ("draft", 'Say "hi"'),
    ]


def test_a_missing_initiative_folder_raises(tmp_path, no_process):
    with pytest.raises(TicketTreeError, match="not a folder"):
        ticket_tree.read_statuses(tmp_path, "atlas")


def test_a_breakdown_that_does_not_parse_raises(tree, no_process):
    _write(planning_store.initiative_dir(tree, "marshal") / "tickets" / "tickets.toml", "[[epic]\nid = ")
    with pytest.raises(TicketTreeError, match="tickets.toml"):
        ticket_tree.read_statuses(tree, "marshal")


def test_a_story_file_whose_frontmatter_does_not_close_raises(tree, no_process):
    alpha = planning_store.initiative_dir(tree, "marshal") / "tickets" / "epic-1-alpha" / "tickets"
    _write(alpha / "story-open.md", "---\nid: 9\ntype: story\n")
    with pytest.raises(TicketTreeError, match="does not close"):
        ticket_tree.read_statuses(tree, "marshal")


# -- without a process: the rules the reader shares with the script --------------------------------------------------


def _alpha(root: Path) -> Path:
    return planning_store.initiative_dir(root, "marshal") / "tickets" / "epic-1-alpha" / "tickets"


def test_a_story_files_unknown_status_raises(tree, no_process):
    _story(_alpha(tree), "story-a-story-file-no-plan.md", 2, "A story file, no plan", "status: half-done\n")
    with pytest.raises(TicketTreeError, match=r"story-a-story-file-no-plan\.md: status 'half-done' is not a ticket"):
        ticket_tree.read_statuses(tree, "marshal")


def test_two_entries_with_one_id_raise(tmp_path, no_process):
    _epic(_initiative(tmp_path, "marshal", EPICS), "epic-1-alpha", ALPHA.replace("id = 2", "id = 1"))
    with pytest.raises(TicketTreeError, match="two entries with id 1"):
        ticket_tree.read_statuses(tmp_path, "marshal")


def test_two_story_files_sharing_an_id_raise(tree, no_process):
    _story(_alpha(tree), "story-twin.md", 2, "Twin")
    with pytest.raises(TicketTreeError, match=r"story-a-story-file-no-plan\.md and story-twin\.md share the id 2"):
        ticket_tree.read_statuses(tree, "marshal")


def test_an_entry_without_an_id_raises(tmp_path, no_process):
    _epic(_initiative(tmp_path, "marshal", EPICS), "epic-1-alpha", '[[entry]]\ntype = "story"\ntitle = "No id"\n')
    with pytest.raises(TicketTreeError, match="every entry needs an `id`"):
        ticket_tree.read_statuses(tmp_path, "marshal")


def test_an_id_with_a_leading_zero_is_the_number(tree, no_process):
    _story(_alpha(tree), "story-neither-file.md", "03", "Neither file", "status: in-progress\n")
    assert [(row.ref, row.status) for row in ticket_tree.read_statuses(tree, "marshal")] == [
        ("1.1", "done"),
        ("1.2", "backlog"),
        ("1.3", "in-progress"),
        ("2.1", "blocked"),
    ]


def test_a_plan_with_no_status_and_no_story_file_reads_backlog(tree, no_process):
    _plan(_alpha(tree), "story-neither-file-plan.md", 3, "")
    assert ticket_tree.read_statuses(tree, "marshal")[2].status == "backlog"


def test_an_empty_ledger_key_reads_as_none(tmp_path, no_process):
    _epic(_initiative(tmp_path, "marshal", EPICS), "epic-1-alpha", ALPHA.replace('"1-2-backlog"', '""'))
    assert [row.ledger_key for row in ticket_tree.read_statuses(tmp_path, "marshal")] == [
        "1-1-done",
        None,
        "1-3-planned",
    ]


def test_a_single_quoted_value_reads_a_doubled_quote_as_one(tree, no_process):
    _write(_alpha(tree) / "story-a-story-file-no-plan.md", "---\nid: 2\ntype: story\ntitle: 'It''s done'\n---\n")
    assert ticket_tree.read_statuses(tree, "marshal")[1].title == "It's done"


# -- ledger_keys -------------------------------------------------------------------------------------------------------


def test_ledger_keys_maps_each_key_to_its_reference(tree, no_process):
    assert ticket_tree.ledger_keys(tree, "marshal") == {
        "1-1-done": "1.1",
        "1-2-backlog": "1.2",
        "1-3-planned": "1.3",
        "2-1-blocked": "2.1",
    }
    assert no_process.calls == []


def test_ledger_keys_raises_on_a_key_two_entries_share(tree, no_process):
    beta = planning_store.initiative_dir(tree, "marshal") / "tickets" / "epic-2-beta" / "tickets"
    _write(beta / "tickets.toml", BETA.replace('"2-1-blocked"', '"1-2-backlog"'))
    with pytest.raises(TicketTreeError, match=r"'1-2-backlog' is on two entries: 1\.2 and 2\.1"):
        ticket_tree.ledger_keys(tree, "marshal")


def test_ledger_keys_leaves_out_a_ticket_with_no_key(tmp_path, no_process):
    """An entry without ``ledger_key``, one whose key is empty and a story file no entry lists have no old key to
    resolve, so none is in the map, under ``None`` or any other text."""
    alpha = ALPHA.replace('ledger_key = "1-2-backlog"\n', "").replace('"1-3-planned"', '""')
    directory = _epic(_initiative(tmp_path, "marshal", EPICS), "epic-1-alpha", alpha)
    _story(directory, "story-unlisted.md", 7, "Unlisted")
    assert ticket_tree.ledger_keys(tmp_path, "marshal") == {"1-1-done": "1.1"}


# -- by path, with no installed package -----------------------------------------------------------------------------


def test_the_by_path_script_reads_the_fixture_store_under_python_s_i(tmp_path):
    """``python -S -I``: no site-packages and no environment, so the leaf can only come from the tree; the script
    runs from an empty folder, so nothing outside the package is read."""
    result = PosixProcess().run([sys.executable, "-S", "-I", str(BY_PATH_SCRIPT)], cwd=tmp_path)
    assert result.returncode == 0, result.stderr
    lines = result.stdout.splitlines()
    assert "marshal 1.1 done 1-1-build-the-resolver" in lines
    assert "marshal 1.2 backlog 1-2-build-the-reader" in lines
    assert "marshal 1.3 planned -" in lines
    assert "marshal 2.1 blocked 2-1-park-the-loop-homes" in lines
    assert "guild (no tickets)" in lines


def test_the_fixture_store_reads_the_same_in_process():
    rows = ticket_tree.read_statuses(FIXTURE_ROOT, "marshal")
    assert [(row.ref, row.status) for row in rows] == [
        ("1.1", "done"),
        ("1.2", "backlog"),
        ("1.3", "planned"),
        ("2.1", "blocked"),
    ]


# -- the paths of a ticket's files ----------------------------------------------------------------------------------

_RESOLVER = "epic-1-the-resolver/tickets"
_LOOP_HOMES = "epic-2-the-loop-homes/tickets"


@pytest.mark.parametrize(
    ("ref", "story", "plan"),
    [
        ("1.1", f"{_RESOLVER}/story-build-the-resolver.md", f"{_RESOLVER}/story-build-the-resolver-plan.md"),
        ("1.2", f"{_RESOLVER}/story-build-the-reader.md", None),
        ("2.1", None, f"{_LOOP_HOMES}/story-park-the-loop-homes-plan.md"),
        ("1.3", None, None),
    ],
    ids=["a-plan-and-a-story-file", "a-story-file-only", "a-plan-only", "neither"],
)
def test_a_row_gives_the_path_of_its_story_file_and_of_the_plan_joined_to_it(ref, story, plan):
    """Built on the root the caller gave, as ``planning_store`` builds every path; each one names a tracked file."""
    epics = planning_store.initiative_dir(FIXTURE_ROOT, "marshal") / "tickets"
    row = next(row for row in ticket_tree.read_statuses(FIXTURE_ROOT, "marshal") if row.ref == ref)
    assert (row.story, row.plan) == (epics / story if story else None, epics / plan if plan else None)
    assert all(path.is_file() for path in (row.story, row.plan) if path is not None)


def test_a_row_built_with_its_first_five_fields_has_no_story_and_no_plan():
    row = TicketRow("1.1", "Title", "story", None, "planned")
    assert (row.story, row.plan) == (None, None)
    assert row == TicketRow(ref="1.1", title="Title", type="story", ledger_key=None, status="planned", story=None)


# -- an entry's notes, after and description (marshal Story 139.27) ---------------------------------------------------

TEXTS = """
[[entry]]
id = 1
type = "story"
title = "Sets all three"
description = "**Effort:** S \\u2022 the entry's own text"
after = [2, "1.3", "epic-2-beta", "2.*"]
notes = ["needs: steward:7.1", "a note", 5]

[[entry]]
id = 2
type = "story"
title = "Sets none"
"""


def test_a_row_carries_its_entry_s_notes_after_and_description(tmp_path, no_process):
    """Each by value, an integer ``after`` item staying an integer and a note read as text, as the script reads
    them; an entry that sets none of the three has each one's default."""
    initiative = _initiative(tmp_path, "marshal", EPICS)
    _epic(initiative, "epic-1-alpha", TEXTS)
    sets_all, sets_none = ticket_tree.read_statuses(tmp_path, "marshal")
    assert sets_all.notes == ("needs: steward:7.1", "a note", "5")
    assert sets_all.after == (2, "1.3", "epic-2-beta", "2.*")
    assert [type(item) for item in sets_all.after] == [int, str, str, str]
    assert sets_all.description == "**Effort:** S • the entry's own text"
    assert (sets_none.notes, sets_none.after, sets_none.description) == ((), (), "")
    assert no_process.calls == []


def test_a_story_file_no_entry_lists_has_no_notes_after_or_description(tree, no_process):
    """The three are the entry's; a story file the breakdown does not list has none, whatever its frontmatter says."""
    alpha = planning_store.initiative_dir(tree, "marshal") / "tickets" / "epic-1-alpha" / "tickets"
    _story(alpha, "story-unlisted.md", 7, "Unlisted", 'after: [1]\ndescription: "its own"\n')
    unlisted = next(row for row in ticket_tree.read_statuses(tree, "marshal") if row.ref == "1.7")
    assert (unlisted.notes, unlisted.after, unlisted.description) == ((), (), "")


def test_a_row_whose_after_holds_an_item_the_script_refuses_still_hashes(tmp_path, no_process):
    """Integration of marshal 139.27: the reader passes an ``after`` item through for its caller to judge, a nested
    list included, and a row is still hashable (``after`` stays in equality, out of the hash)."""
    row = TicketRow("1.1", "Title", "story", None, "planned", after=(1, ["1.2", 3]))
    assert hash(row) == hash(TicketRow("1.1", "Title", "story", None, "planned", after=(1, ["1.2", 3])))
    assert {row} == {TicketRow("1.1", "Title", "story", None, "planned", after=(1, ["1.2", 3]))}
    assert row != TicketRow("1.1", "Title", "story", None, "planned", after=(1,))

    initiative = _initiative(tmp_path, "marshal", EPICS)
    _epic(initiative, "epic-1-alpha", '[[entry]]\nid = 1\ntype = "story"\ntitle = "Nested"\nafter = [[1, 2]]\n')
    (read,) = ticket_tree.read_statuses(tmp_path, "marshal")
    assert read.after == ([1, 2],)
    assert isinstance(hash(read), int)


def test_a_row_built_with_its_first_seven_fields_has_no_notes_after_or_description():
    row = TicketRow("1.1", "Title", "story", None, "planned", None, None)
    assert (row.notes, row.after, row.description) == ((), (), "")
    assert row == TicketRow(ref="1.1", title="Title", type="story", ledger_key=None, status="planned")
