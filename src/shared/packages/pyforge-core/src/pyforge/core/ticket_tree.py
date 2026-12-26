"""The one reader of the ticket tree (CORE-CAP-17; marshal Story 139.1).

Two ways in. Without a process, ``read_statuses`` and ``ledger_keys`` read an initiative's ``tickets.toml`` files with
``tomllib`` and a few top-level lines of each story file's and plan's frontmatter, so a caller that has neither ``uv``
nor an installed ``pyforge-core`` (herald's page and deck scripts, in the ``site`` environment or a blobless clone)
loads this module from the tree with ``src/shared/packages/pyforge-core/src`` on ``sys.path`` and reads statuses.
Through the script v7 ships, ``status``, ``next_tickets``, ``find``, ``trace``, ``mark`` and ``program_status`` each run
``_bmad/method/scripts/tickets.py`` once through the leaf's process seam, as ``<runner> <script> --project-root
<repo_root> <command> <folder> ...``, and return the one JSON object it prints. The runner is the running
interpreter (``sys.executable``, the pixi environment's Python, whose PyYAML comes from conda-forge) unless
``PYFORGE_TICKETS_RUNNER`` is ``uv``, which runs the script the way BMAD ships it, ``uv run``, with ``uv`` resolving
the script's inline PyYAML; any other value is refused (``runner_argv``). Every call passes the project root and
the folder, so no answer depends on the working directory, on ``core.active_initiative`` or on which ``_bmad/`` a
linked worktree resolves.

What the script judges stays the script's: which ticket is next, what a prerequisite holds back, drift and trace are
never re-derived here, and the one write, ``mark``, always goes through the script. ``read_statuses`` follows the
script's reading of a status: a plan's ``status`` where a plan joins the ticket, else the story file's own, else
``backlog`` when a story file exists and ``planned`` when none does. The reader does not decide who may write: a
station calls ``mark`` only where one of its own capabilities names the write. Paths come from
``pyforge.core.planning_store``; the leaf gains no import: ``pyyaml`` is the script's own dependency, which the
environment declares for the default runner and ``uv`` resolves for the ``uv`` runner.
"""

from __future__ import annotations

import json
import os
import re
import sys
import tomllib
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from pyforge.core.errors import PyforgeError
from pyforge.core.planning_store import initiative_dir, store_root, tickets_script
from pyforge.core.process import PosixProcess, ProcessError, ProcessPort

_UV = "uv"
#: The environment variable that picks how the script runs, and its two values.
RUNNER_ENV = "PYFORGE_TICKETS_RUNNER"
_RUNNER_PYTHON = "python"
_RUNNER_UV = "uv"
_RUNNERS = (_RUNNER_PYTHON, _RUNNER_UV)
_EXIT_REFUSED = 2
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
    ``ledger_key`` the entry's ``ledger_key`` or ``None``, and ``status`` the plan's status, else the story file's, else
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
    ledger_key: str | None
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
    ledger_key: str | None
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
        ledger_key = entry.get("ledger_key")
        tickets[number] = _Ticket(
            folder=folder.name,
            id=number,
            file=None,
            type=str(entry.get("type", "")),
            title=str(entry.get("title", "")),
            ledger_key=str(ledger_key) if ledger_key not in (None, "") else None,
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
            ticket = _Ticket(folder=folder.name, id=number, file=None, type="", title="", ledger_key=None)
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
                ledger_key=ticket.ledger_key,
                status=status,
                story=directory / ticket.file if ticket.file else None,
                plan=directory / ticket.plan if ticket.plan else None,
                notes=ticket.notes,
                after=ticket.after,
                description=ticket.description,
            )
        )
    return out


def ledger_keys(repo_root: Path, station: str) -> dict[str, str]:
    """Each entry's ``ledger_key`` mapped to its reference, read as ``read_statuses`` reads; the script's rows do not
    carry the key. A ticket with no key (none written, an empty one, or a story file no entry lists) has no old key
    to resolve and is left out. A key two entries share raises ``TicketTreeError`` naming both."""
    keys: dict[str, str] = {}
    for row in read_statuses(repo_root, station):
        if row.ledger_key is None:
            continue
        if row.ledger_key in keys:
            raise TicketTreeError(
                f"ledger_key {row.ledger_key!r} is on two entries: {keys[row.ledger_key]} and {row.ref}"
            )
        keys[row.ledger_key] = row.ref
    return keys


# -- through the script --------------------------------------------------------------------------------------------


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


def _run(
    repo_root: Path, command: str, folder: Path, extra: Sequence[str], runner: ProcessPort | None
) -> dict[str, Any]:
    root = Path(repo_root)
    argv = [*runner_argv(tickets_script(root)), "--project-root", str(root), command, str(folder), *extra]
    try:
        result = (runner if runner is not None else PosixProcess()).run(argv, cwd=root)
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
