"""The ticket-store family: the kit writes a small BMAD v7 planning store a test can read (marshal Story 139.3,
TEST-CAP-8).

A test describes the store it needs with ``Initiative``, ``Epic``, ``Entry`` and ``Plan`` and writes it under a
directory it gives with ``build_store``: the program file and its ``tickets.toml``, one initiative for each name
given (a station's, in its short or its ``pyforge-`` form, or the guild's), each initiative's file and its
``tickets.toml`` of ``[[epic]]`` tables, each epic's file and its ``tickets.toml`` of ``[[entry]]`` tables (an entry
with a chosen ``after``, ``risk``, ``notes`` and ``ledger_key``), a story file for each entry that asks for one, with a
chosen frontmatter (``surface``, ``difficulty`` and a flag block among its keys), and a plan with a chosen ``status``
and frontmatter. Every path comes from ``pyforge.core.planning_store``, so a change of the layout is one change of
that resolver and of this module, never of a station's tests.

``install_tickets_script`` copies the ticket tree's own script, with the folder it sits in, from a checkout into the
built root, so ``pyforge.core.ticket_tree`` can run it there; a test that only reads statuses
(``pyforge.core.ticket_tree.read_statuses``) needs no script and starts no process.

The module imports nothing but the standard library and ``pyforge.core``.
"""

from __future__ import annotations

import json
import re
import shutil
import unicodedata
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass, field
from pathlib import Path

from pyforge.core import planning_store

_TICKETS = "tickets"
_BREAKDOWN = "tickets.toml"
_KEY = re.compile(r"^[A-Za-z_][A-Za-z0-9_-]*$")
_STORY_KEYS = ("id", "type", "title", "parent", "after", "hitl")
_PLAN_KEYS = ("title", "ticket", "status")


@dataclass(frozen=True)
class Plan:
    """A ticket's plan, ``<story file stem>-plan.md`` beside the story file: its ``status`` and any other frontmatter
    keys. A key of ``frontmatter`` that is also one the builder writes (``title``, ``ticket``, ``status``) replaces it."""

    status: str = "ready-for-dev"
    frontmatter: Mapping[str, object] = field(default_factory=dict)


@dataclass(frozen=True)
class Entry:
    """One ``[[entry]]`` of an epic's ``tickets.toml``, and its story file and plan when it asks for them.

    ``story`` is ``None`` for an entry with no story file yet (the script reads it as ``planned``), else the extra
    frontmatter keys of its story file, written after the keys ``pull`` writes (``id``, ``type``, ``title``,
    ``parent``, ``after``, ``hitl``); a key that is also one of those replaces it. ``body`` follows the story file's
    title heading. ``ledger_key`` is written to the entry table: the Story's ``<epic>-<seq>-<slug>`` key."""

    id: int
    title: str
    type: str = "story"
    after: Sequence[int | str] = ()
    risk: str | None = None
    notes: Sequence[str] = ()
    ledger_key: str | None = None
    story: Mapping[str, object] | None = None
    body: str = ""
    plan: Plan | None = None


@dataclass(frozen=True)
class Epic:
    """One ``[[epic]]`` of an initiative's ``tickets.toml`` and its folder; ``slug`` defaults to ``epic-<title>``."""

    id: int
    title: str
    entries: Sequence[Entry] = ()
    slug: str | None = None
    description: str = ""


@dataclass(frozen=True)
class Initiative:
    """One initiative of the program: a station's (short or ``pyforge-`` form) or ``guild``, and its epics."""

    name: str
    epics: Sequence[Epic] = ()
    title: str | None = None


@dataclass(frozen=True)
class BuiltStore:
    """What ``build_store`` wrote. ``initiatives`` maps each initiative's short name (``marshal``, ``guild``) to its
    folder; ``story_files`` and ``plans`` map ``<name>:<epic id>.<entry id>`` to the file written for that ticket."""

    root: Path
    store: Path
    initiatives: Mapping[str, Path]
    story_files: Mapping[str, Path]
    plans: Mapping[str, Path]


def _slug(title: str) -> str:
    """A title as a file name, as the script's ``pull`` names one with an ASCII letter or digit: folded to ASCII and
    lowercase, each run of anything else one ``-``, at most 60 characters."""
    folded = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode("ascii")
    slug = re.sub(r"[^a-z0-9]+", "-", folded.lower()).strip("-")[:60].rstrip("-")
    return slug or "untitled"


def _quoted(text: str) -> str:
    """A double-quoted string both TOML and YAML read back as ``text``."""
    return json.dumps(text, ensure_ascii=False).replace("\x7f", "\\u007f")


def _toml_value(value: object, where: str) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, int):
        return str(value)
    if isinstance(value, str):
        return _quoted(value)
    if isinstance(value, (list, tuple)):
        return "[" + ", ".join(_toml_value(item, where) for item in value) + "]"
    raise ValueError(f"{where}: {value!r} is not a string, an integer, a boolean or a list of them")


def _toml_tables(kind: str, tables: Sequence[Mapping[str, object]]) -> str:
    blocks = []
    for table in tables:
        lines = [f"[[{kind}]]"]
        lines.extend(
            f"{key} = {_toml_value(value, f'{kind} {key}')}" for key, value in table.items() if value is not None
        )
        blocks.append("\n".join(lines))
    return "\n\n".join(blocks) + "\n"


def _yaml_lines(mapping: Mapping[str, object], indent: str, where: str) -> list[str]:
    lines = []
    for key, value in mapping.items():
        if not isinstance(key, str) or not _KEY.match(key):
            raise ValueError(f"{where}: frontmatter key {key!r} is not a plain name")
        if isinstance(value, Mapping):
            lines.append(f"{indent}{key}:")
            lines.extend(_yaml_lines(value, indent + "  ", where))
        else:
            lines.append(f"{indent}{key}: {_yaml_value(value, where)}")
    return lines


def _yaml_value(value: object, where: str) -> str:
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, int):
        return str(value)
    if isinstance(value, str):
        return _quoted(value)
    if isinstance(value, (list, tuple)):
        return "[" + ", ".join(_yaml_value(item, where) for item in value) + "]"
    raise ValueError(
        f"{where}: frontmatter value {value!r} is not a string, an integer, a boolean, a list or a mapping"
    )


def _document(frontmatter: Mapping[str, object], body: str, where: str) -> str:
    return "---\n" + "\n".join(_yaml_lines(frontmatter, "", where)) + "\n---\n" + body


def _container(kind: str, title: str) -> str:
    return f"---\ntype: {kind}\ntitle: {_quoted(title)}\n---\n\n# {title}\n"


def _short(root: Path, name: str) -> str:
    folder = planning_store.initiative_dir(root, name)
    return next(short for short in planning_store.initiatives() if planning_store.initiative_dir(root, short) == folder)


def _unique(values: Iterable[object], what: str, where: str) -> None:
    seen: set[object] = set()
    for value in values:
        if value in seen:
            raise ValueError(f"{where}: two {what} are {value!r}")
        seen.add(value)


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _write_epic(epic: Epic, folder: Path, name: str, story_files: dict[str, Path], plans: dict[str, Path]) -> None:
    where = f"{name} epic {epic.id}"
    _unique((entry.id for entry in epic.entries), "entry ids", where)
    _write(folder / f"{folder.name}.md", _container("epic", epic.title))
    tables = [
        {
            "id": entry.id,
            "type": entry.type,
            "title": entry.title,
            "after": list(entry.after) if entry.after else None,
            "risk": entry.risk,
            "notes": list(entry.notes) if entry.notes else None,
            "ledger_key": entry.ledger_key,
        }
        for entry in epic.entries
    ]
    tickets = folder / _TICKETS
    tickets.mkdir(parents=True, exist_ok=True)
    if tables:
        _write(tickets / _BREAKDOWN, _toml_tables("entry", tables))
    stems = [f"{entry.type}-{_slug(entry.title)}" for entry in epic.entries]
    _unique(stems, "story file names", where)
    for entry, stem in zip(epic.entries, stems, strict=True):
        ref = f"{name}:{epic.id}.{entry.id}"
        if entry.story is not None:
            base: dict[str, object] = {
                "id": entry.id,
                "type": entry.type,
                "title": entry.title,
                "parent": folder.name,
                "after": list(entry.after),
                "hitl": False,
            }
            path = tickets / f"{stem}.md"
            body = f"\n# {entry.title}\n" + (f"\n{entry.body.strip()}\n" if entry.body.strip() else "")
            _write(path, _document({**base, **entry.story}, body, f"{ref} story file"))
            story_files[ref] = path
        if entry.plan is not None:
            fields: dict[str, object] = {"title": entry.title, "ticket": entry.id, "status": entry.plan.status}
            path = tickets / f"{stem}-plan.md"
            _write(path, _document({**fields, **entry.plan.frontmatter}, "", f"{ref} plan"))
            plans[ref] = path


def build_store(root: Path, initiatives: Iterable[Initiative], *, title: str = "PyForge (kit)") -> BuiltStore:
    """Write the program store under ``root`` and return what was written.

    ``root`` stands for a checkout's root: the store lands where ``pyforge.core.planning_store.store_root(root)``
    says, and each initiative where ``initiative_dir(root, name)`` says. A name that is no initiative raises
    ``pyforge.core.planning_store.PlanningStoreError``; two initiatives with one name, two epics of an initiative
    with one id or one slug, and two entries of an epic with one id or one story file name raise ``ValueError``, as
    does a frontmatter key that is not a plain name or a value that is not a string, an integer, a boolean, a list or
    a mapping. The program's ``tickets.toml`` lists the initiatives in the order given."""
    root = Path(root)
    given = list(initiatives)
    shorts = [_short(root, initiative.name) for initiative in given]
    _unique(shorts, "initiatives", "the program")
    store = planning_store.store_root(root)
    _write(store / f"{store.name}.md", _container("program", title))
    program_tables = []
    folders: dict[str, Path] = {}
    story_files: dict[str, Path] = {}
    plans: dict[str, Path] = {}
    for number, (initiative, short) in enumerate(zip(given, shorts, strict=True), start=1):
        folder = planning_store.initiative_dir(root, short)
        heading = initiative.title or f"{short.capitalize()} (kit)"
        program_tables.append({"id": number, "slug": folder.name, "title": heading, "description": ""})
        _write(folder / f"{folder.name}.md", _container("initiative", heading))
        (folder / _TICKETS).mkdir(parents=True, exist_ok=True)
        epics = list(initiative.epics)
        _unique((epic.id for epic in epics), "epic ids", short)
        slugs = [epic.slug or f"epic-{_slug(epic.title)}" for epic in epics]
        _unique(slugs, "epic slugs", short)
        if epics:
            epic_tables = [
                {"id": epic.id, "slug": slug, "title": epic.title, "description": epic.description}
                for epic, slug in zip(epics, slugs, strict=True)
            ]
            _write(folder / _TICKETS / _BREAKDOWN, _toml_tables("epic", epic_tables))
        for epic, slug in zip(epics, slugs, strict=True):
            _write_epic(epic, folder / _TICKETS / slug, short, story_files, plans)
        folders[short] = folder
    if program_tables:
        _write(store / _TICKETS / _BREAKDOWN, _toml_tables("initiative", program_tables))
    return BuiltStore(root=root, store=store, initiatives=folders, story_files=story_files, plans=plans)


def install_tickets_script(root: Path, source_root: Path) -> Path:
    """Copy the ticket tree's script, with the folder it sits in, from the checkout at ``source_root`` to where
    ``pyforge.core.planning_store.tickets_script(root)`` says, and return that path. A checkout without the script
    raises ``FileNotFoundError``."""
    source = planning_store.tickets_script(Path(source_root))
    if not source.is_file():
        raise FileNotFoundError(f"{source}: no ticket-tree script to install")
    target = planning_store.tickets_script(Path(root))
    shutil.copytree(source.parent, target.parent, dirs_exist_ok=True)
    return target
