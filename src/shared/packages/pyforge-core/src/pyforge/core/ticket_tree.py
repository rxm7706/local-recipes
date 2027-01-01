"""The one reader of the ticket tree (CORE-CAP-17; marshal Story 139.1).

Two ways in. Without a process, ``read_statuses`` and ``v6_keys`` read an initiative's ``tickets.toml`` files with
``tomllib`` and a few top-level lines of each story file's and plan's frontmatter, so a caller that has neither ``uv``
nor an installed ``pyforge-core`` (herald's page and deck scripts, in the ``site`` environment or a blobless clone)
loads this module from the tree with ``src/shared/packages/pyforge-core/src`` on ``sys.path`` and reads statuses.
Through the script v7 ships, ``status``, ``next_tickets``, ``find``, ``trace``, ``mark`` and ``program_status`` each run
``_bmad/method/scripts/tickets.py`` once and return the one JSON object it prints.

How the script runs depends on the command and on the flag ``pyforge.marshal.parallel_dispatch`` (marshal Story 146.1).
``mark`` always runs as a process through the leaf's process seam, as ``<runner> <script> --project-root <repo_root>
<command> <folder> ...``, and so does every command while the flag is off; the script then takes its exclusive lock on
the store, a read too, so readers queue. While the flag is on, the five read-only commands run the script's own
``main`` in this process, on the same arguments, with its lock left out (``_run_in_process``): a read starts no process,
waits for no other process, and returns the same object or raises the same error. A read without the lock can see the store
between two files of one ``tickets.py move``; every single file is replaced whole, so no file is read half written. The
flag is read from the tree ``PYFORGE_FLAGS_PATH`` names, else from ``repo_root``'s own; a root with no flag tree reads
as off.

The runner is the running interpreter (``sys.executable``, the pixi environment's Python, whose PyYAML comes from
conda-forge) unless ``PYFORGE_TICKETS_RUNNER`` is ``uv``, which runs the script the way BMAD ships it, ``uv run``, with
``uv`` resolving the script's inline PyYAML; any other value is refused (``runner_argv``), in both states of the flag.
A read in process always uses the running interpreter. Every call passes the project root and the folder, so no answer
depends on the working directory, on ``core.active_initiative`` or on which ``_bmad/`` a linked worktree resolves.

What the script judges stays the script's: which ticket is next, what a prerequisite holds back, drift and trace are
never re-derived here, and the one write, ``mark``, always goes through the script. ``read_statuses`` follows the
script's reading of a status: a plan's ``status`` where a plan joins the ticket, else the story file's own, else
``backlog`` when a story file exists and ``planned`` when none does. The reader does not decide who may write: a
station calls ``mark`` only where one of its own capabilities names the write. Paths come from
``pyforge.core.planning_store``; the leaf gains no import: ``pyyaml`` is the script's own dependency, which the
environment declares for the default runner and ``uv`` resolves for the ``uv`` runner.
"""

from __future__ import annotations

import argparse
import contextlib
import io
import json
import os
import re
import sys
import threading
import tomllib
import traceback
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field
from pathlib import Path
from types import ModuleType
from typing import IO, Any

from pyforge.core import cutover_root, flags
from pyforge.core.errors import PyforgeError
from pyforge.core.planning_store import initiative_dir, store_root, tickets_script
from pyforge.core.process import PosixProcess, ProcessError, ProcessPort, ProcessResult

_UV = "uv"
#: The environment variable that picks how the script runs, and its two values.
RUNNER_ENV = "PYFORGE_TICKETS_RUNNER"
_RUNNER_PYTHON = "python"
_RUNNER_UV = "uv"
_RUNNERS = (_RUNNER_PYTHON, _RUNNER_UV)
_EXIT_REFUSED = 2
#: While it is on, a read-only command runs in this process and takes no lock (MARSHL-CAP-319).
_PARALLEL_DISPATCH_FLAG = "pyforge.marshal.parallel_dispatch"
#: The script's commands that write nothing. Any other runs as a process, with the lock, in both states of the flag.
_READ_ONLY = frozenset({"status", "next", "find", "trace"})
#: The names of the script a read in process replaces or calls. A script without one of them is refused.
_SCRIPT_NAMES = ("argparse", "main", "store_locks")
#: One read in process at a time: the script sets interpreter-wide values, which are put back before the next.
_IN_PROCESS = threading.Lock()
_TICKETS = "tickets"
_BREAKDOWN = "tickets.toml"
_LEAF_TYPES = frozenset({"story", "spike", "bug"})
_STATUSES = frozenset({"draft", "ready-for-dev", "in-progress", "in-review", "built", "done", "blocked", "dropped"})
_LEAF_NAME = re.compile(r"^(story|spike|bug)-(.+)\.md$")
_ID = re.compile(r"^[0-9A-Za-z]+$")
_FENCE = re.compile(r"^---[ \t]*(?:\r?\n|\Z)", re.MULTILINE)
_LINE = re.compile(r"^([A-Za-z_][A-Za-z0-9_-]*)[ \t]*:(?:[ \t]+(.*?))?[ \t]*$")


class TicketTreeError(PyforgeError):
    """The ticket tree could not be read, or its script failed (any exit but 0 and 2), could not be started, or
    printed something other than one JSON object. The message is the script's ``error`` text where it gave one."""

    def __init__(self, message: str, *, returncode: int | None = None) -> None:
        super().__init__(message)
        self.returncode = returncode


class TicketStoreRefused(PyforgeError):
    """The script exited 2: the store forbids the operation. The message is the script's ``error`` text."""

    def __init__(self, message: str, *, returncode: int = _EXIT_REFUSED) -> None:
        super().__init__(message)
        self.returncode = returncode


@dataclass(frozen=True)
class TicketRow:
    """One ticket as ``read_statuses`` reads it.

    ``ref`` is what ``find`` resolves on the initiative (``<epic id>.<entry id>`` for an entry of a listed epic),
    ``v6_key`` the entry's ``v6_key`` or ``None``, and ``status`` the plan's status, else the story file's, else
    ``backlog`` (a story file exists) or ``planned`` (none does). ``story`` is the path of the ticket's own file
    (``story-``, ``spike-`` or ``bug-<slug>.md``) and ``plan`` the path of the plan the reader joined to it, each
    ``None`` when there is none; both come from the one join that sets ``status``, and both are built on the
    ``repo_root`` the caller gave, as every ``pyforge.core.planning_store`` path is (absolute when that root is).

    ``notes``, ``after`` and ``description`` are the entry's own, from its table in ``tickets.toml`` (marshal Story
    139.27), read as the script reads them: each note as text, each ``after`` item as written (an integer stays an
    integer, a dotted or named id stays a string; the script refuses any other item, and this reader passes it on
    for its caller to judge), the description as text. A ticket no entry lists, and an entry that sets none of
    them, has the defaults. Once a story file exists the script reads the ticket's text from that file and not from
    the entry; a caller that wants the script's reading checks ``story``."""

    ref: str
    title: str
    type: str
    v6_key: str | None
    status: str
    story: Path | None = None
    plan: Path | None = None
    notes: tuple[str, ...] = ()
    # Out of the hash: the reader passes an item the script refuses (a nested list) through for its caller to judge,
    # and the row must still hash. Equality still compares it.
    after: tuple[int | str, ...] = field(default=(), hash=False)
    description: str = ""


# -- without a process ---------------------------------------------------------------------------------------------


def _id(value: object) -> str | None:
    """An id as the tree compares it, in one spelling: digits alone are the number (``6``, ``"6"`` and ``"06"`` are
    one id), letters and digits are themselves, anything else is no id."""
    if isinstance(value, bool):
        return None
    if isinstance(value, int):
        return str(value)
    if isinstance(value, str) and _ID.match(value) and value not in ("true", "false"):
        return str(int(value)) if value.isdigit() else value
    return None


def _scalar(raw: str | None) -> str:
    """A frontmatter scalar as text: quotes removed, a trailing comment dropped, null read as empty."""
    if raw is None:
        return ""
    value = raw.strip()
    if value[:1] == '"':
        try:
            decoded = json.loads(value)
        except ValueError:
            end = value.rfind('"')
            return value[1:end] if end > 0 else value[1:]
        return decoded if isinstance(decoded, str) else str(decoded)
    if value[:1] == "'":
        end = value.rfind("'")
        return (value[1:end] if end > 0 else value[1:]).replace("''", "'")
    value = re.split(r"[ \t]#", value, maxsplit=1)[0].strip()
    return "" if value in ("", "~", "null", "Null", "NULL") else value


def _frontmatter(path: Path, where: str) -> dict[str, str] | None:
    """The top-level scalar lines of the file's frontmatter, or ``None`` when it has none. A story file whose
    frontmatter opens and never closes raises, as the script refuses it."""
    text = path.read_text(encoding="utf-8-sig")
    opening = _FENCE.match(text)
    if opening is None:
        return None
    closing = _FENCE.search(text, opening.end())
    if closing is None:
        if _LEAF_NAME.match(path.name):
            raise TicketTreeError(f"{where}: frontmatter does not close")
        return None
    fields: dict[str, str] = {}
    for line in text[opening.end() : closing.start()].splitlines():
        if not line or line[0] in " \t#-":
            continue
        match = _LINE.match(line)
        if match:
            fields[match.group(1)] = _scalar(match.group(2))
    return fields


def _breakdown(folder: Path) -> dict[str, Any]:
    path = folder / _TICKETS / _BREAKDOWN
    if not path.is_file():
        return {}
    try:
        return tomllib.loads(path.read_text(encoding="utf-8-sig"))
    except tomllib.TOMLDecodeError as exc:
        raise TicketTreeError(f"{folder.name}/{_TICKETS}/{_BREAKDOWN}: {exc}") from exc


def _tables(breakdown: Mapping[str, Any], kind: str, where: str) -> list[Mapping[str, Any]]:
    rows = breakdown.get(kind, [])
    if not isinstance(rows, list) or not all(isinstance(row, dict) for row in rows):
        raise TicketTreeError(f"{where}: write `[[{kind}]]` tables, one per {kind}")
    return rows


@dataclass
class _Ticket:
    folder: str
    id: str | None
    file: str | None
    type: str
    title: str
    v6_key: str | None
    status: str = ""
    plan: str | None = None
    notes: tuple[str, ...] = ()
    after: tuple[int | str, ...] = ()
    description: str = ""


def _entry_list(entry: Mapping[str, Any], key: str) -> list[Any]:
    """An entry's list as written; a key it does not set, or one that is no list (which the script refuses), is
    empty."""
    value = entry.get(key)
    return value if isinstance(value, list) else []


def _read_folder(folder: Path) -> list[_Ticket]:
    """Every ticket of one folder in build order: its entries, then story files no entry lists (by id, then those
    with none); plans then set the status of the ticket their ``ticket`` names."""
    where = f"{folder.name}/{_TICKETS}"
    tickets: dict[str, _Ticket] = {}
    for entry in _tables(_breakdown(folder), "entry", f"{where}/{_BREAKDOWN}"):
        number = _id(entry.get("id"))
        if number is None:
            raise TicketTreeError(f"{where}/{_BREAKDOWN}: every entry needs an `id`: a number, or letters and digits")
        if number in tickets:
            raise TicketTreeError(f"{where}/{_BREAKDOWN}: two entries with id {number}")
        v6_key = entry.get("v6_key")
        tickets[number] = _Ticket(
            folder=folder.name,
            id=number,
            file=None,
            type=str(entry.get("type", "")),
            title=str(entry.get("title", "")),
            v6_key=str(v6_key) if v6_key not in (None, "") else None,
            notes=tuple(str(note) for note in _entry_list(entry, "notes")),
            after=tuple(_entry_list(entry, "after")),
            description=str(entry.get("description", "")),
        )
    unlisted: dict[str, _Ticket] = {}
    stray: list[_Ticket] = []
    plans: list[tuple[str, dict[str, str]]] = []
    seen: dict[str, str] = {}
    directory = folder / _TICKETS
    for path in sorted(directory.glob("*.md")) if directory.is_dir() else []:
        fields = _frontmatter(path, f"{where}/{path.name}")
        if fields is None:
            continue
        if fields.get("type") not in _LEAF_TYPES:
            if "ticket" in fields:
                plans.append((path.name, fields))
            continue
        status = fields.get("status", "")
        if status and status not in _STATUSES:
            raise TicketTreeError(f"{where}/{path.name}: status {status!r} is not a ticket status")
        number = _id(fields.get("id"))
        if number is not None:
            if number in seen:
                raise TicketTreeError(f"{seen[number]} and {path.name} share the id {number}")
            seen[number] = path.name
        ticket = tickets.get(number) if number is not None else None
        if ticket is None:
            ticket = _Ticket(folder=folder.name, id=number, file=None, type="", title="", v6_key=None)
            if number is None:
                stray.append(ticket)
            else:
                unlisted[number] = ticket
        ticket.file = path.name
        ticket.type = fields["type"]
        ticket.title = fields.get("title") or ticket.title
        ticket.status = status
    ordered = [
        *tickets.values(),
        *(unlisted[n] for n in sorted(unlisted, key=lambda n: (not n.isdigit(), int(n) if n.isdigit() else 0, n))),
        *stray,
    ]
    for name, fields in plans:
        ticket_id = _id(fields["ticket"])
        joined = next((t for t in ordered if ticket_id is not None and t.id == ticket_id), None)
        if joined is None and fields["ticket"]:
            joined = next((t for t in ordered if t.file == f"{fields['ticket']}.md"), None)
        if joined is None:
            continue  # the script lists a plan that names nothing as a problem and skips it
        if joined.plan is not None:
            raise TicketTreeError(f"{where}/{joined.plan} and {name} are both plans for ticket {fields['ticket']!r}")
        joined.plan = name
        status = fields.get("status", "")
        # The script reads a plan with an unknown status as blocking its ticket.
        joined.status = status if not status or status in _STATUSES else "blocked"
    return ordered


def _epic_folders(initiative: Path) -> list[Path]:
    directory = initiative / _TICKETS
    if not directory.is_dir():
        return []
    return sorted(
        d
        for d in directory.glob("epic-*")
        if d.is_dir() and ((d / f"{d.name}.md").is_file() or (d / _TICKETS / _BREAKDOWN).is_file())
    )


def _tickets(repo_root: Path, station: str) -> list[tuple[str, _Ticket, Path]]:
    """``(ref, ticket, folder)`` for every ticket of the initiative, in build order, the reference as ``find``
    resolves it and the folder the ticket's files sit in."""
    initiative = initiative_dir(repo_root, station)
    if not initiative.is_dir():
        raise TicketTreeError(f"not a folder: {initiative}")
    breakdown = _breakdown(initiative)
    listed = _tables(breakdown, "epic", f"{initiative.name}/{_TICKETS}/{_BREAKDOWN}")
    epic_ids: dict[str, str] = {}
    for epic in listed:
        slug, number = epic.get("slug"), _id(epic.get("id"))
        if isinstance(slug, str) and number is not None:
            epic_ids[slug] = number
    order = [epic.get("slug") for epic in listed]
    epics = sorted(
        _epic_folders(initiative), key=lambda d: (order.index(d.name) if d.name in order else len(order), d.name)
    )
    scope = None if epics or listed else initiative.name
    rows: list[tuple[str, _Ticket, Path]] = []
    for folder in [*epics, initiative]:
        for ticket in _read_folder(folder):
            if ticket.id is not None and ticket.folder in epic_ids:
                ref = f"{epic_ids[ticket.folder]}.{ticket.id}"
            elif ticket.id is not None and ticket.folder == scope:
                ref = ticket.id
            else:
                ref = ticket.file or f"{ticket.folder}/{ticket.id}"
            rows.append((ref, ticket, folder / _TICKETS))
    return rows


def read_statuses(repo_root: Path, station: str) -> list[TicketRow]:
    """One row for every ticket of ``station``'s initiative, in build order; starts no process.

    ``station`` is any name ``pyforge.core.planning_store.initiative_dir`` answers. A folder that is missing or a
    ``tickets.toml`` that does not parse raises ``TicketTreeError``."""
    out: list[TicketRow] = []
    for ref, ticket, directory in _tickets(Path(repo_root), station):
        status = ticket.status or ("backlog" if ticket.file or ticket.plan else "planned")
        out.append(
            TicketRow(
                ref=ref,
                title=ticket.title,
                type=ticket.type,
                v6_key=ticket.v6_key,
                status=status,
                story=directory / ticket.file if ticket.file else None,
                plan=directory / ticket.plan if ticket.plan else None,
                notes=ticket.notes,
                after=ticket.after,
                description=ticket.description,
            )
        )
    return out


def v6_keys(repo_root: Path, station: str) -> dict[str, str]:
    """Each entry's ``v6_key`` mapped to its reference, read as ``read_statuses`` reads; the script's rows do not
    carry the key. A ticket with no key (none written, an empty one, or a story file no entry lists) has no old key
    to resolve and is left out. A key two entries share raises ``TicketTreeError`` naming both."""
    keys: dict[str, str] = {}
    for row in read_statuses(repo_root, station):
        if row.v6_key is None:
            continue
        if row.v6_key in keys:
            raise TicketTreeError(f"v6_key {row.v6_key!r} is on two entries: {keys[row.v6_key]} and {row.ref}")
        keys[row.v6_key] = row.ref
    return keys


# -- through the script, as a process or in this one ----------------------------------------------------------------


def _error_text(stderr: str) -> str:
    """The script's ``error`` text: the last line of standard error that is a JSON object with one, else the
    whole of standard error."""
    for line in reversed(stderr.splitlines()):
        try:
            payload = json.loads(line)
        except ValueError:
            continue
        error = payload.get("error") if isinstance(payload, dict) else None
        if isinstance(error, str):
            return error
    return stderr.strip()


def runner_argv(script: Path, environ: Mapping[str, str] | None = None) -> list[str]:
    """The head of the argv that runs ``script``: ``[sys.executable, script]`` by default (the pixi environment's
    Python), ``["uv", "run", script]`` when ``PYFORGE_TICKETS_RUNNER`` is ``uv`` (BMAD's own form). An empty value
    reads as unset; any other value raises ``TicketTreeError`` naming the two it takes."""
    chosen = (os.environ if environ is None else environ).get(RUNNER_ENV, "").strip() or _RUNNER_PYTHON
    if chosen == _RUNNER_PYTHON:
        return [sys.executable, str(script)]
    if chosen == _RUNNER_UV:
        return [_UV, "run", str(script)]
    raise TicketTreeError(f"{RUNNER_ENV}={chosen!r} is not one of {', '.join(_RUNNERS)}")


def _reads_in_process(root: Path) -> bool:
    """Whether ``pyforge.marshal.parallel_dispatch`` is on in the tree ``PYFORGE_FLAGS_PATH`` names, else in
    ``root``'s own; never in the working directory's. With neither tree the answer is off, the locked read."""
    named = os.environ.get(cutover_root.ENV_FLAGS_PATH)
    tree = Path(named) if named and Path(named).is_file() else root / cutover_root.LOCAL_DEV_RELATIVE
    return tree.is_file() and flags.read_boolean(_PARALLEL_DISPATCH_FLAG, default=False, flags_path=tree)


def _load_script(script: Path, argv: Sequence[str], out: IO[str], err: IO[str]) -> ModuleType:
    """``script`` as a module of its own, never in ``sys.modules`` and with no cache written, whose ``main`` parses
    ``argv``, prints to ``out`` and ``err``, and takes no store lock."""

    class Parser(argparse.ArgumentParser):
        """The script's parser on ``argv`` in place of ``sys.argv``; its subcommands' parsers are of this class too."""

        def __init__(self, *args: Any, **kwargs: Any) -> None:
            super().__init__(*args, **{"prog": script.name, "color": False, **kwargs})

        def parse_args(self, args: Any = None, namespace: Any = None) -> Any:
            return super().parse_args(list(argv) if args is None else args, namespace)

        def _print_message(self, message: str, file: Any = None) -> None:
            (err if file is sys.stderr else out).write(message or "")

    def script_print(*values: object, sep: str = " ", end: str = "\n", file: Any = None, flush: bool = False) -> None:
        print(*values, sep=sep, end=end, file=err if file is sys.stderr else out, flush=flush)

    module = ModuleType("pyforge_core_tickets_script")
    module.__file__ = str(script)
    exec(compile(script.read_bytes(), str(script), "exec"), module.__dict__)
    lost = [name for name in _SCRIPT_NAMES if not hasattr(module, name)]
    if lost:
        raise TicketTreeError(f"{script} has no {', '.join(lost)}: it cannot be read in process without its lock")
    parsing = ModuleType("argparse")
    parsing.__dict__.update({**vars(argparse), "ArgumentParser": Parser})
    replaced = {
        "argparse": parsing,
        "print": script_print,
        "store_locks": lambda *_args, **_kwargs: contextlib.nullcontext(),
    }
    module.__dict__.update(replaced)
    return module


def _run_in_process(script: Path, argv: Sequence[str]) -> ProcessResult:
    """Run ``script``'s ``main`` on ``argv`` in this process without its store lock, and return what the process
    would: the exit code and the text of each stream. For a read-only command alone: a write needs the lock."""
    out, err = io.StringIO(), io.StringIO()
    with _IN_PROCESS:
        writes_no_cache, recursion_limit = sys.dont_write_bytecode, sys.getrecursionlimit()
        try:
            if not script.is_file():  # the interpreter's own answer for a script that is not there
                return ProcessResult(_EXIT_REFUSED, "", f"can't open file {str(script)!r}: No such file or directory")
            returncode = _load_script(script, argv, out, err).main()
        except TicketTreeError:
            raise
        except SystemExit as exc:  # the script's parser, on arguments it refuses or a request for help
            returncode = exc.code if isinstance(exc.code, int) else int(exc.code is not None)
        except Exception:  # as the interpreter ends a process whose script raised
            err.write(traceback.format_exc())
            returncode = 1
        finally:
            sys.dont_write_bytecode = writes_no_cache
            sys.setrecursionlimit(recursion_limit)
    return ProcessResult(returncode, out.getvalue(), err.getvalue())


def _run(
    repo_root: Path, command: str, folder: Path, extra: Sequence[str], runner: ProcessPort | None
) -> dict[str, Any]:
    root = Path(repo_root)
    script = tickets_script(root)
    head = runner_argv(script)
    argv = ["--project-root", str(root), command, str(folder), *extra]
    if command in _READ_ONLY and _reads_in_process(root):
        result = _run_in_process(script, argv)
    else:
        try:
            result = (runner if runner is not None else PosixProcess()).run([*head, *argv], cwd=root)
        except ProcessError as exc:
            raise TicketTreeError(f"tickets.py {command} could not run: {exc}") from exc
    if result.returncode != 0:
        text = _error_text(result.stderr) or result.stdout.strip() or f"tickets.py {command} exited {result.returncode}"
        if result.returncode == _EXIT_REFUSED:
            raise TicketStoreRefused(text)
        raise TicketTreeError(text, returncode=result.returncode)
    try:
        payload = json.loads(result.stdout)
    except ValueError as exc:
        raise TicketTreeError(f"tickets.py {command} printed no JSON object: {result.stdout[:200]!r}") from exc
    if not isinstance(payload, dict):
        raise TicketTreeError(f"tickets.py {command} printed {type(payload).__name__}, not one JSON object")
    return payload


def status(repo_root: Path, station: str, *, runner: ProcessPort | None = None) -> dict[str, Any]:
    """``tickets.py status`` on ``station``'s initiative: every ticket resolved, with the script's counts."""
    return _run(repo_root, "status", initiative_dir(repo_root, station), (), runner)


def next_tickets(repo_root: Path, station: str, *, runner: ProcessPort | None = None) -> dict[str, Any]:
    """``tickets.py next`` on ``station``'s initiative: the tickets grouped by what can happen next."""
    return _run(repo_root, "next", initiative_dir(repo_root, station), (), runner)


def find(repo_root: Path, station: str, ref: str, *, runner: ProcessPort | None = None) -> dict[str, Any]:
    """``tickets.py find`` on ``station``'s initiative: the one ticket ``ref`` names, with its files' paths."""
    return _run(repo_root, "find", initiative_dir(repo_root, station), (ref,), runner)


def trace(repo_root: Path, station: str, *, runner: ProcessPort | None = None) -> dict[str, Any]:
    """``tickets.py trace`` on ``station``'s initiative: requirement, OKR, context and plan traceability."""
    return _run(repo_root, "trace", initiative_dir(repo_root, station), (), runner)


def mark(
    repo_root: Path,
    station: str,
    ref: str,
    status: str,
    *,
    blocked_reason: str | None = None,
    assignee: str | None = None,
    runner: ProcessPort | None = None,
) -> dict[str, Any]:
    """``tickets.py mark``: set ``ref``'s status in its plan, the tree's one write. ``blocked_reason`` passes as
    ``--blocked`` (without it the script clears the reason), ``assignee`` as ``--assignee``."""
    extra = [ref, status]
    if blocked_reason is not None:
        extra += ["--blocked", blocked_reason]
    if assignee is not None:
        extra += ["--assignee", assignee]
    return _run(repo_root, "mark", initiative_dir(repo_root, station), extra, runner)


def program_status(repo_root: Path, *, runner: ProcessPort | None = None) -> dict[str, Any]:
    """``tickets.py status`` on the program folder: each initiative with its counts."""
    return _run(repo_root, "status", store_root(repo_root), (), runner)
