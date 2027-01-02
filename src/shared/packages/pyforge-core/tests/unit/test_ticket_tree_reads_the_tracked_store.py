"""``pyforge.core.ticket_tree`` on the tracked store (marshal Story 139.1, CORE-CAP-17).

Live-tree half: these cases run the installed ``_bmad/method/scripts/tickets.py`` through ``uv`` on the repository's
own program store, so the module carries ``pytestmark = pytest.mark.live_tree``. They hold that ``program_status``
and ``status`` exit 0 for the program and each of the nine initiatives, that ``find`` resolves one reference in each
initiative that holds an entry, and that for every ticket of every initiative ``read_statuses`` gives the status the
script's ``status`` row gives (its ``status``, else its ``state``, which is ``backlog`` or ``planned``) and the story
file that row names, and that each story file and plan a row gives is a file.

Each of those holds with ``pyforge.marshal.parallel_dispatch`` off, where a read-only command runs the script as a
process, and on, where it runs in this process and starts none (marshal Story 146.1). Two more cases hold what the
flag changes and what it does not: a read-only command returns the same JSON object, or raises the same error, in both
states, and while another process holds the store's exclusive lock it returns with the flag on and waits with it off.

The store is tracked since steward Story 164.3 converted the eight projects, so nothing here skips: on a tree without
it every case fails, and the ``root`` fixture names the missing folder. The guild initiative holds its tickets since
steward Story 166.4 gave it four epics, so every case covers all nine initiatives.
"""

from __future__ import annotations

import json
import subprocess
import sys
import time
from collections.abc import Callable, Iterator, Sequence
from concurrent.futures import ThreadPoolExecutor, TimeoutError
from contextlib import contextmanager
from pathlib import Path
from typing import Any

import pytest

from pyforge.core import planning_store, ticket_tree
from pyforge.core.process import PosixProcess, ProcessResult
from pyforge.core.ticket_tree import TicketStoreRefused, TicketTreeError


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


FLAG = "pyforge.marshal.parallel_dispatch"


class CountingProcess(PosixProcess):
    """The real process seam, counting what it runs."""

    def __init__(self) -> None:
        self.runs = 0

    def run(self, argv: Sequence[str], *, cwd: Path, timeout_s: float | None = None) -> ProcessResult:
        self.runs += 1
        return super().run(argv, cwd=cwd, timeout_s=timeout_s)


def _set_flag(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, *, on: bool) -> None:
    tree = tmp_path / f"flags-{on}.json"
    flag = {"state": "ENABLED", "variants": {"on": True, "off": False}, "defaultVariant": "on" if on else "off"}
    tree.write_text(json.dumps({"flags": {FLAG: flag}}), encoding="utf-8")
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(tree))
    monkeypatch.delenv("PYFORGE_TICKETS_RUNNER", raising=False)


@pytest.fixture(params=[False, True], ids=["flag-off", "flag-on"])
def seam(request, tmp_path, monkeypatch) -> Iterator[CountingProcess]:
    """The process seam with the flag in one state; afterwards, a read ran a process with it off and none with it on."""
    _set_flag(tmp_path, monkeypatch, on=request.param)
    counting = CountingProcess()
    yield counting
    assert (counting.runs == 0) is request.param


def test_program_status_exits_0_and_lists_the_nine_initiatives(root, seam):
    payload = ticket_tree.program_status(root, runner=seam)
    listed = {row["folder"] for row in payload["initiatives"]}
    assert listed == {planning_store.initiative_dir(root, name).name for name in INITIATIVES}


@pytest.mark.parametrize("name", INITIATIVES)
def test_status_exits_0_for_each_initiative(root, name, seam):
    payload = ticket_tree.status(root, name, runner=seam)
    assert payload["folder"] == planning_store.initiative_dir(root, name).name


@pytest.mark.parametrize("name", INITIATIVES)
def test_find_resolves_one_reference_in_each_initiative_that_holds_an_entry(root, name, seam):
    rows = ticket_tree.read_statuses(root, name)
    assert rows, f"the {name} initiative holds no ticket"
    assert ticket_tree.find(root, name, rows[0].ref, runner=seam)["ref"] == rows[0].ref


@pytest.mark.parametrize("name", INITIATIVES)
def test_read_statuses_gives_the_status_the_scripts_row_gives_for_every_ticket(root, name, seam):
    """And the story file the script's row names (its ``file``), which ``TicketRow.story`` gives as a path."""
    tickets = ticket_tree.status(root, name, runner=seam)["tickets"]
    script = {row["ref"]: (row["status"] or row["state"], row["file"]) for row in tickets}
    rows = ticket_tree.read_statuses(root, name)
    ours = {row.ref: (row.status, row.story.name if row.story else None) for row in rows}
    assert ours == script
    assert all(path.is_file() for row in rows for path in (row.story, row.plan) if path is not None)


@pytest.mark.parametrize("name", INITIATIVES)
def test_a_row_carries_the_entry_text_find_gives(root, name, seam):
    """Marshal Story 139.27: for a ticket whose text is still its entry's (no story file holds it), the row's
    ``description`` and ``notes`` are what the script's ``find`` gives."""
    rows = [
        row for row in ticket_tree.read_statuses(root, name) if row.story is None and (row.description or row.notes)
    ]
    assert rows, f"no ticket of the {name} initiative carries an entry's text"
    found = ticket_tree.find(root, name, rows[0].ref, runner=seam)
    assert (rows[0].description, list(rows[0].notes)) == (found["description"], found["notes"])


# -- both states of pyforge.marshal.parallel_dispatch (marshal Story 146.1) --------------------------------------------


def _reads(root: Path, name: str) -> dict[str, Callable[[], dict[str, Any]]]:
    ref = ticket_tree.read_statuses(root, name)[0].ref
    return {
        "status": lambda: ticket_tree.status(root, name),
        "next_tickets": lambda: ticket_tree.next_tickets(root, name),
        "find": lambda: ticket_tree.find(root, name, ref),
        "trace": lambda: ticket_tree.trace(root, name),
    }


@pytest.mark.parametrize("name", INITIATIVES)
def test_each_read_returns_the_same_object_in_both_states(root, name, tmp_path, monkeypatch):
    answers = []
    for on in (False, True):
        _set_flag(tmp_path, monkeypatch, on=on)
        answers.append({command: json.dumps(read()) for command, read in _reads(root, name).items()})
    assert answers[0] == answers[1]


def test_program_status_returns_the_same_object_in_both_states(root, tmp_path, monkeypatch):
    answers = []
    for on in (False, True):
        _set_flag(tmp_path, monkeypatch, on=on)
        answers.append(json.dumps(ticket_tree.program_status(root)))
    assert answers[0] == answers[1]


@pytest.mark.parametrize("ref", ["99999.1", "no such ticket", "", "-x"])
def test_a_reference_the_script_refuses_raises_the_same_error_in_both_states(root, ref, tmp_path, monkeypatch):
    raised = []
    for on in (False, True):
        _set_flag(tmp_path, monkeypatch, on=on)
        with pytest.raises((TicketTreeError, TicketStoreRefused)) as caught:
            ticket_tree.find(root, "marshal", ref)
        raised.append((type(caught.value), str(caught.value), caught.value.returncode))
    assert raised[0] == raised[1]


#: Holds the store's exclusive lock the way ``tickets.py`` takes it, until its standard input closes.
HOLDER = """
import fcntl, os, sys
fd = os.open(sys.argv[1], os.O_RDONLY | os.O_DIRECTORY)
fcntl.flock(fd, fcntl.LOCK_EX)
print("held", flush=True)
sys.stdin.read()
"""


@contextmanager
def _lock_held(root: Path) -> Iterator[subprocess.Popen[str]]:
    """The folder that holds the program folder is the one the script locks (its ``physical_store``)."""
    store = planning_store.store_root(root).parent
    argv = [sys.executable, "-c", HOLDER, str(store)]
    with subprocess.Popen(argv, stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True) as holder:
        assert holder.stdin is not None and holder.stdout is not None
        try:
            assert holder.stdout.readline() == "held\n"
            yield holder
        finally:
            if not holder.stdin.closed:
                holder.stdin.close()


def test_with_the_flag_on_every_read_returns_while_another_process_holds_the_lock(root, tmp_path, monkeypatch):
    """On one small initiative: whoever else runs the script waits for as long as this case holds the
    lock. ``program_status`` is left out for its length; it takes the same path, which the package half holds."""
    _set_flag(tmp_path, monkeypatch, on=True)
    reads = _reads(root, "mason").values()
    with _lock_held(root) as holder, ThreadPoolExecutor(max_workers=4) as pool:
        answers = list(pool.map(lambda read: read(), reads))
        assert holder.poll() is None
    assert all(answers)


def test_with_the_flag_off_a_read_waits_for_the_lock_another_process_holds(root, tmp_path, monkeypatch):
    _set_flag(tmp_path, monkeypatch, on=False)
    started = time.monotonic()
    ticket_tree.status(root, "mason")
    free = time.monotonic() - started
    with ThreadPoolExecutor(max_workers=1) as pool, _lock_held(root) as holder:
        waiting = pool.submit(ticket_tree.status, root, "mason")
        with pytest.raises(TimeoutError):
            waiting.result(timeout=min(max(3 * free, 2.0), 15.0))
        assert holder.stdin is not None
        holder.stdin.close()
        assert waiting.result(timeout=60)["folder"] == planning_store.initiative_dir(root, "mason").name
