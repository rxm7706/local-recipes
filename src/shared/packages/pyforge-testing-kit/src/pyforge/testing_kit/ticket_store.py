"""The ticket-store family: the kit writes a small BMAD v7 planning store a test can read (marshal Story 139.3,
TEST-CAP-8).

A test describes the store it needs with ``Initiative``, ``Epic``, ``Entry`` and ``Plan`` and writes it under a
directory it gives with ``build_store``: the program file and its ``tickets.toml``, one initiative for each name
given (a station's, in its short or its ``pyforge-`` form, or the guild's), each initiative's file and its
``tickets.toml`` of ``[[epic]]`` tables, each epic's file and its ``tickets.toml`` of ``[[entry]]`` tables (an entry
with a chosen ``after``, ``risk``, ``notes`` and ``v6_key``), a story file for each entry that asks for one, with a
chosen frontmatter (``surface``, ``difficulty`` and a flag block among its keys), and a plan with a chosen ``status``
and frontmatter. Every path comes from ``pyforge.core.planning_store``, so a change of the layout is one change of
that resolver and of this module, never of a station's tests.

``install_tickets_script`` copies the ticket tree's own script, with the folder it sits in, from a checkout into the
built root, so ``pyforge.core.ticket_tree`` can run it there; a test that only reads statuses
(``pyforge.core.ticket_tree.read_statuses``) needs no script and starts no process.

What a reader's fixture needs (marshal Story 139.23): the initiative ticket's frontmatter and body (its requirement
lines), ``covers`` on an epic (in its table and its file) and on an entry, other keys of an entry's table, a plan's
body, frontmatter values that are lists of mappings (written as block lists), and the text of the initiative's
``.memlog.md`` and ``deferred-work-ledger.md``; an epic file's frontmatter and body, an entry written with no
``[[entry]]`` table (a plan no entry names), and other files by a path relative to the program's folder, an initiative
or an epic's folder, each with its text (a retrospective, a plan's patch, companion and run folders, ``archive-v6/``,
``migration-v6-v7/``). Each is a field with a default that writes what Story 139.3 writes.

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
_MEMLOG = ".memlog.md"
_DEFERRED_WORK = "deferred-work-ledger.md"


@dataclass(frozen=True)
class Plan:
    """A ticket's plan, ``<story file stem>-plan.md`` beside the story file: its ``status`` and any other frontmatter
    keys. A key of ``frontmatter`` that is also one the builder writes (``title``, ``ticket``, ``status``) replaces it.
    ``body`` (Story 139.23) follows the frontmatter after one blank line; empty, the file ends at the frontmatter."""

    status: str = "ready-for-dev"
    frontmatter: Mapping[str, object] = field(default_factory=dict)
    body: str = ""


@dataclass(frozen=True)
class Entry:
    """One ``[[entry]]`` of an epic's ``tickets.toml``, and its story file and plan when it asks for them.

    ``story`` is ``None`` for an entry with no story file yet (the script reads it as ``planned``), else the extra
    frontmatter keys of its story file, written after the keys ``pull`` writes (``id``, ``type``, ``title``,
    ``parent``, ``after``, ``hitl``); a key that is also one of those replaces it. ``body`` follows the story file's
    title heading. ``v6_key`` is written to the entry table, where the conversion keeps a story's old ledger key.

    Story 139.23: ``covers`` is written to the entry table when given; ``table`` holds other keys of the entry table
    (``hitl``, ``references`` and the rest), written after the builder's, and a key that is also one of
    the builder's replaces it in its place. ``listed=False`` writes the entry's story file and plan and no table: a
    plan no entry names (the script lists it under ``problems`` and skips it) or a story file the breakdown does not
    list. ``description`` and ``verify`` are written to the entry table right after ``title``, as strings, in the
    form the converted store writes them; ``None`` writes neither key. The script reads an entry's copy only while
    no story file holds the text."""

    id: int
    title: str
    type: str = "story"
    after: Sequence[int | str] = ()
    risk: str | None = None
    notes: Sequence[str] = ()
    v6_key: str | None = None
    story: Mapping[str, object] | None = None
    body: str = ""
    plan: Plan | None = None
    covers: Sequence[str] = ()
    table: Mapping[str, object] = field(default_factory=dict)
    listed: bool = True
    description: str | None = None
    verify: str | None = None


@dataclass(frozen=True)
class Epic:
    """One ``[[epic]]`` of an initiative's ``tickets.toml`` and its folder; ``slug`` defaults to ``epic-<title>``.

    Story 139.23: ``covers`` is written in both of the epic's places, its ``[[epic]]`` table and its file's
    frontmatter (after ``type`` and ``title``), as the conversion writes it. ``frontmatter`` follows in the epic's
    file (a key that is ``type``, ``title`` or ``covers`` replaces it in its place) and ``body`` after its heading.
    ``files`` maps a path relative to the epic's folder to its text (``<slug>-retrospective.md``,
    ``tickets/<plan stem>.patch``, a run folder's main file), written last."""

    id: int
    title: str
    entries: Sequence[Entry] = ()
    slug: str | None = None
    description: str = ""
    covers: Sequence[str] = ()
    frontmatter: Mapping[str, object] = field(default_factory=dict)
    body: str = ""
    files: Mapping[str, str] = field(default_factory=dict)


@dataclass(frozen=True)
class Initiative:
    """One initiative of the program: a station's (short or ``pyforge-`` form) or ``guild``, and its epics.

    Story 139.23: ``frontmatter`` is written in the initiative ticket after ``type`` and ``title`` (a key that is one of
    those replaces it in its place; a mapping by Spec slug, such as ``surface``, is a block), and ``body`` after its
    heading (the requirement lines, ``- <PREFIX>-CAP-<n>: <text>``, under ``## Requirements``, as the test writes
    them). ``memlog`` and ``deferred_work`` are the text of ``.memlog.md`` and ``deferred-work-ledger.md`` beside the
    ticket; ``None`` writes no file. ``files`` maps a path relative to the initiative's folder to its text
    (``archive-v6/epics.md``, a Spec's companion, a run folder's main file), written after them."""

    name: str
    epics: Sequence[Epic] = ()
    title: str | None = None
    frontmatter: Mapping[str, object] = field(default_factory=dict)
    body: str = ""
    memlog: str | None = None
    deferred_work: str | None = None
    files: Mapping[str, str] = field(default_factory=dict)


@dataclass(frozen=True)
class BuiltStore:
    """What ``build_store`` wrote. ``initiatives`` maps each initiative's short name (``marshal``, ``guild``) to its
    folder; ``story_files`` and ``plans`` map ``<name>:<epic id>.<entry id>`` to the file written for that ticket.
    ``epics`` (Story 139.23) maps ``<name>:<epic id>`` to the epic's folder."""

    root: Path
    store: Path
    initiatives: Mapping[str, Path]
    story_files: Mapping[str, Path]
    plans: Mapping[str, Path]
    epics: Mapping[str, Path] = field(default_factory=dict)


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
        elif isinstance(value, (list, tuple)) and _holds_mapping(value):
            lines.append(f"{indent}{key}:")
            lines.extend(_yaml_items(value, indent + "  ", where))
        else:
            lines.append(f"{indent}{key}: {_yaml_value(value, where)}")
    return lines


def _holds_mapping(value: object) -> bool:
    """A list with a mapping in it, at any depth: YAML's flow style would hold it, but a converted plan holds its
    ``deferred:`` list as a block, so the builder writes one too (Story 139.23)."""
    return isinstance(value, (list, tuple)) and any(isinstance(i, Mapping) or _holds_mapping(i) for i in value)


def _yaml_items(items: Sequence[object], indent: str, where: str) -> list[str]:
    lines = []
    for item in items:
        if isinstance(item, Mapping) and item:
            inner = _yaml_lines(item, indent + "  ", where)
            lines.append(f"{indent}- {inner[0][len(indent) + 2 :]}")
            lines.extend(inner[1:])
        elif isinstance(item, Mapping):
            lines.append(f"{indent}- {{}}")
        elif isinstance(item, (list, tuple)) and _holds_mapping(item):
            lines.append(f"{indent}-")
            lines.extend(_yaml_items(item, indent + "  ", where))
        else:
            lines.append(f"{indent}- {_yaml_value(item, where)}")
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


def _ticket(kind: str, title: str, frontmatter: Mapping[str, object], body: str, where: str) -> str:
    """A container's file as ``_container`` writes it, then the chosen frontmatter keys (``type`` or ``title`` among
    them replaces that line in its place) and the body after the heading (Story 139.23)."""
    chosen = dict(frontmatter)
    head = []
    for key, line in (("type", f"type: {kind}"), ("title", f"title: {_quoted(title)}")):
        head.extend(_yaml_lines({key: chosen.pop(key)}, "", where) if key in chosen else [line])
    text = "---\n" + "\n".join([*head, *_yaml_lines(chosen, "", where)]) + f"\n---\n\n# {title}\n"
    return text + _body(body)


def _body(body: str) -> str:
    return f"\n{body.strip()}\n" if body.strip() else ""


def _plain_keys(mapping: Mapping[str, object], where: str) -> Mapping[str, object]:
    for key in mapping:
        if not isinstance(key, str) or not _KEY.match(key):
            raise ValueError(f"{where}: key {key!r} is not a plain name")
    return mapping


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


def _write_files(folder: Path, files: Mapping[str, str], where: str) -> None:
    """Each text at its path relative to ``folder``, after the builder's own files, so a path that names one of those
    replaces it (Story 139.23). A path that leaves ``folder`` or names the folder itself raises ``ValueError`` naming
    the path, and nothing is written for it."""
    base = folder.resolve()
    for relative, text in files.items():
        target = (base / relative).resolve() if isinstance(relative, str) else base
        if not isinstance(relative, str) or Path(relative).is_absolute() or not target.is_relative_to(base):
            raise ValueError(f"{where}: the file path {relative!r} leaves {folder.name}/")
        if target == base:
            raise ValueError(f"{where}: the file path {relative!r} names {folder.name}/ itself, not a file in it")
        if not isinstance(text, str):
            raise ValueError(f"{where}: the text of the file {relative!r} is not a string")
        _write(target, text)


def _write_epic(epic: Epic, folder: Path, name: str, story_files: dict[str, Path], plans: dict[str, Path]) -> None:
    where = f"{name} epic {epic.id}"
    _unique((entry.id for entry in epic.entries), "entry ids", where)
    covers: dict[str, object] = {"covers": list(epic.covers)} if epic.covers else {}
    _write(folder / f"{folder.name}.md", _ticket("epic", epic.title, {**covers, **epic.frontmatter}, epic.body, where))
    tables = [
        {
            "id": entry.id,
            "type": entry.type,
            "title": entry.title,
            "description": entry.description,
            "verify": entry.verify,
            "after": list(entry.after) if entry.after else None,
            "risk": entry.risk,
            "notes": list(entry.notes) if entry.notes else None,
            "v6_key": entry.v6_key,
            "covers": list(entry.covers) if entry.covers else None,
            **_plain_keys(entry.table, f"{where} entry {entry.id} table"),
        }
        for entry in epic.entries
        if entry.listed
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
            _write(path, _document({**fields, **entry.plan.frontmatter}, _body(entry.plan.body), f"{ref} plan"))
            plans[ref] = path
    _write_files(folder, epic.files, where)


def build_store(
    root: Path,
    initiatives: Iterable[Initiative],
    *,
    title: str = "PyForge (kit)",
    files: Mapping[str, str] | None = None,
) -> BuiltStore:
    """Write the program store under ``root`` and return what was written.

    ``root`` stands for a checkout's root: the store lands where ``pyforge.core.planning_store.store_root(root)``
    says, and each initiative where ``initiative_dir(root, name)`` says. A name that is no initiative raises
    ``pyforge.core.planning_store.PlanningStoreError``; two initiatives with one name, two epics of an initiative
    with one id or one slug, and two entries of an epic with one id or one story file name raise ``ValueError``, as
    does a frontmatter key that is not a plain name or a value that is not a string, an integer, a boolean, a list or
    a mapping. The program's ``tickets.toml`` lists the initiatives in the order given.

    ``files`` (Story 139.23) maps a path relative to the program's folder (``store``) to its text, such as
    ``migration-v6-v7/migration-v6-v7.md``, written last. A path of any level's ``files`` that leaves its folder, or
    names it, raises ``ValueError`` naming the path; a file's text that is not a string raises it too."""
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
    epic_folders: dict[str, Path] = {}
    for number, (initiative, short) in enumerate(zip(given, shorts, strict=True), start=1):
        folder = planning_store.initiative_dir(root, short)
        heading = initiative.title or f"{short.capitalize()} (kit)"
        program_tables.append({"id": number, "slug": folder.name, "title": heading, "description": ""})
        _write(
            folder / f"{folder.name}.md", _ticket("initiative", heading, initiative.frontmatter, initiative.body, short)
        )
        (folder / _TICKETS).mkdir(parents=True, exist_ok=True)
        epics = list(initiative.epics)
        _unique((epic.id for epic in epics), "epic ids", short)
        slugs = [epic.slug or f"epic-{_slug(epic.title)}" for epic in epics]
        _unique(slugs, "epic slugs", short)
        if epics:
            epic_tables = [
                {
                    "id": epic.id,
                    "slug": slug,
                    "title": epic.title,
                    "description": epic.description,
                    "covers": list(epic.covers) if epic.covers else None,
                }
                for epic, slug in zip(epics, slugs, strict=True)
            ]
            _write(folder / _TICKETS / _BREAKDOWN, _toml_tables("epic", epic_tables))
        for epic, slug in zip(epics, slugs, strict=True):
            _write_epic(epic, folder / _TICKETS / slug, short, story_files, plans)
            epic_folders[f"{short}:{epic.id}"] = folder / _TICKETS / slug
        for name, text in ((_MEMLOG, initiative.memlog), (_DEFERRED_WORK, initiative.deferred_work)):
            if text is not None:
                _write(folder / name, text)
        _write_files(folder, initiative.files, short)
        folders[short] = folder
    if program_tables:
        _write(store / _TICKETS / _BREAKDOWN, _toml_tables("initiative", program_tables))
    _write_files(store, files or {}, "the program")
    return BuiltStore(
        root=root, store=store, initiatives=folders, story_files=story_files, plans=plans, epics=epic_folders
    )


def install_tickets_script(root: Path, source_root: Path) -> Path:
    """Copy the ticket tree's script, with the folder it sits in, from the checkout at ``source_root`` to where
    ``pyforge.core.planning_store.tickets_script(root)`` says, and return that path. A checkout without the script
    raises ``FileNotFoundError``. The checkout's ``__pycache__`` folders stay behind: they hold this machine's
    bytecode, and an estate that commits its whole tree would track it."""
    source = planning_store.tickets_script(Path(source_root))
    if not source.is_file():
        raise FileNotFoundError(f"{source}: no ticket-tree script to install")
    target = planning_store.tickets_script(Path(root))
    shutil.copytree(source.parent, target.parent, dirs_exist_ok=True, ignore=shutil.ignore_patterns("__pycache__"))
    return target
