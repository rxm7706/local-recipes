"""``pyforge.core.ticket_tree`` on the tracked store (marshal Story 139.1, CORE-CAP-17).

Live-tree half: these cases run the installed ``_bmad/method/scripts/tickets.py`` through ``uv`` on the repository's
own program store, so the module carries ``pytestmark = pytest.mark.live_tree``. They hold that ``program_status``
and ``status`` exit 0 for the program and each of the nine initiatives, that ``find`` resolves one reference in each
initiative that holds an entry, and that for every ticket of every initiative ``read_statuses`` gives the status the
script's ``status`` row gives (its ``status``, else its ``state``, which is ``backlog`` or ``planned``) and the story
file that row names, and that each story file and plan a row gives is a file.

The store is tracked since steward Story 164.3 converted the eight projects, so nothing here skips: on a tree without
it every case fails, and the ``root`` fixture names the missing folder. The guild initiative holds its tickets since
steward Story 166.4 gave it four epics, so every case covers all nine initiatives.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from pyforge.core import planning_store, ticket_tree


def _find_root() -> Path | None:
    here = Path(__file__).resolve()
    for candidate in here.parents:
        if (candidate / "pixi.toml").is_file() and (candidate / ".claude").is_dir():
            return candidate
    return None


#: Found at import without raising, so a copy of the package alone still collects the package half, which
#: deselects this module; the ``root`` fixture fails a case run where no checkout holds the package.
ROOT = _find_root()
INITIATIVES = planning_store.initiatives()

pytestmark = pytest.mark.live_tree


@pytest.fixture
def root() -> Path:
    assert ROOT is not None, "could not locate repo root (pixi.toml + .claude)"
    store = planning_store.store_root(ROOT)
    assert store.is_dir(), f"the tracked program store is missing: {store}"
    return ROOT


def test_program_status_exits_0_and_lists_the_nine_initiatives(root):
    payload = ticket_tree.program_status(root)
    listed = {row["folder"] for row in payload["initiatives"]}
    assert listed == {planning_store.initiative_dir(root, name).name for name in INITIATIVES}


@pytest.mark.parametrize("name", INITIATIVES)
def test_status_exits_0_for_each_initiative(root, name):
    payload = ticket_tree.status(root, name)
    assert payload["folder"] == planning_store.initiative_dir(root, name).name


@pytest.mark.parametrize("name", INITIATIVES)
def test_find_resolves_one_reference_in_each_initiative_that_holds_an_entry(root, name):
    rows = ticket_tree.read_statuses(root, name)
    assert rows, f"the {name} initiative holds no ticket"
    assert ticket_tree.find(root, name, rows[0].ref)["ref"] == rows[0].ref


@pytest.mark.parametrize("name", INITIATIVES)
def test_read_statuses_gives_the_status_the_scripts_row_gives_for_every_ticket(root, name):
    """And the story file the script's row names (its ``file``), which ``TicketRow.story`` gives as a path."""
    tickets = ticket_tree.status(root, name)["tickets"]
    script = {row["ref"]: (row["status"] or row["state"], row["file"]) for row in tickets}
    rows = ticket_tree.read_statuses(root, name)
    ours = {row.ref: (row.status, row.story.name if row.story else None) for row in rows}
    assert ours == script
    assert all(path.is_file() for row in rows for path in (row.story, row.plan) if path is not None)


@pytest.mark.parametrize("name", INITIATIVES)
def test_a_row_carries_the_entry_text_find_gives(root, name):
    """Marshal Story 139.27: for a ticket whose text is still its entry's (no story file holds it), the row's
    ``description`` and ``notes`` are what the script's ``find`` gives."""
    rows = [
        row for row in ticket_tree.read_statuses(root, name) if row.story is None and (row.description or row.notes)
    ]
    assert rows, f"no ticket of the {name} initiative carries an entry's text"
    found = ticket_tree.find(root, name, rows[0].ref)
    assert (rows[0].description, list(rows[0].notes)) == (found["description"], found["notes"])
