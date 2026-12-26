"""The store adapter: every Doctor source reaches the BMAD v7 planning store through this module
(``DOCTOR-CAP-104``, doctor Story 83.1).

The planning store is one program of nine initiatives: one for each of the eight
stations and the guild's, which holds the four governance Specs and no station. Where the store is, and where each
initiative and each station's Tier-3 folder sit, is answered by ``pyforge.core.planning_store`` alone, and what a
ticket's status is by ``pyforge.core.ticket_tree.read_statuses`` (marshal Story 139.1). This module wraps the two
and builds no store path from a pattern of its own: every path below an initiative is composed from the folder the
resolver hands back, by the names the v7 layout gives (``tickets/``, ``tickets.toml``, an epic's folder by the
``slug`` its ``[[epic]]`` table names).

What it hands a source, for one initiative:

* ``initiative_folder``: the initiative's folder;
* ``initiative_ticket``: the initiative ticket, its frontmatter (``InitiativeTicket.by_spec`` reads a key the fold
  keeps as a mapping by Spec slug, ``surface`` among them) and its requirement lines, each id as its line writes it
  (``<PREFIX>-CAP-<n>``, ``<PREFIX>-REQ-<n>`` with ``FR-<n>`` as its provenance, or ``R<n>``);
* ``epics``: the ``[[epic]]`` tables, each with its folder;
* ``entries``: every ``[[entry]]`` of those epics, with the status, the story file and the plan of the row
  ``read_statuses`` gives it (core's one join, ``TicketRow.story`` and ``TicketRow.plan``), each file with its
  frontmatter; an entry the reader gives no row is a disagreement and raises (doctor Story 83.2);
* ``unjoined_plans``: each plan of those epics that the reader joins to no ticket, and ``unlisted_epic_folders``,
  each epic folder no ``[[epic]]`` table lists (doctor Story 83.2); ``ticket_rows``, the reader's rows read once, which
  ``entries`` and ``unjoined_plans`` both take (doctor Story 84.5);
* ``ticket_files``: every plan and story file of those epics, unread, for a source that judges each file on its own
  (doctor Story 83.6);
* ``deferred_work_ledger``: the initiative's ledger, when it has one, and ``deferred_work_ledger_path``: where it is,
  for a writer that creates it (doctor Story 83.7); ``initiative_deferred_work``: the ``deferred-work.md`` beside it,
  whose every bullet is a deferral (marshal Story 142.2);
* ``initiative_memlog``: where the initiative's ``.memlog.md`` is, which every Spec of the initiative shares (doctor
  Story 83.4);
* ``tier3_folder``: a station's gitignored Tier-3 folder, which may be absent (operator ruling 2026-12-07 (ae)), and
  ``tier3_deferred_work``: the Tier-3 deferred-work file in it (doctor Story 83.7);
* ``project_slug``: the project a finding names an initiative by, ``pyforge-<station>`` or ``guild``; a name that is
  no initiative raises (doctor Story 83.17 kept it as the one project-name helper of three);
* ``prd_files``, ``companion_folders`` and ``breakdown``: the initiative's PRDs, its ``prd-*`` and ``architecture-*``
  companion folders and its ``tickets.toml`` (doctor Story 83.3);
* ``capability_map``: the prefix table and the capability rows of the tracked id map
  (``docs/foundry/capability-id-map.yaml``, steward Story 164.4), which resolves a capability-ledger row id in
  either form to a prefixed id and keeps each capability's heading, and ``companion_folder``, where a Spec's
  companions sit (doctor Story 83.3);
* ``capability_companion`` and ``capability_sections``: a capability's former text, ``<intent>. Success:
  <success>``, and the lines after it (its ``verified:`` records), from the initiative's capabilities companion,
  ``capabilities-<slug>/capabilities-<slug>.md`` beside its ticket (doctor Story 84.6, operator ruling 2026-12-18
  (dm); STEWRD-CAP-200).

A requirement line is read as v7's ``tickets.py`` declares one (doctor Story 83.3): a top-level list item, a numbered
item or a table row of a requirement section whose first token is an upper-case id, followed by ``:``, ``(``, a dash
or ``--``; a line inside an HTML comment or fenced code is none.

A source that reads git trees rather than the working tree matches paths: ``tracked_rekey_maps`` and
``tracked_retirement_maps`` pick an initiative's re-key maps and retirement maps out of a tree listing;
``plan_rename_argv`` and ``renamed_plans`` read the plans a revision holds under another path than an earlier one
does; ``initiative_names`` lists the nine
initiatives whether or not a checkout holds them, and ``store_rel``, ``initiative_rel`` and ``deferred_work_ledger_rel``
name the store, an initiative's folder and its ledger relative to a checkout root (doctor Story 83.7,
``hunk-survival``); ``initiative_prefixes`` maps each ``initiative_rel`` back to its initiative (doctor Story 83.17:
an initiative's folder is named in one place). A source that reads the ids a branch mints from a revision's blobs
(``id-mint-collision``, doctor Story 86.1) names the three files that hold them, ``initiative_ticket_rel``,
``breakdown_rel`` and ``epic_breakdown_rel``, classifies a changed path with ``id_bearing_file``, and reads the text it
gets through ``requirements_in_text`` and ``breakdown_tables``, the grammar and the tables the file readers use.

For a source that runs v7's own tools (doctor Story 83.11): ``lint_tickets``, the ticket files of an initiative a
linter is handed, ``checkout_tickets_script``, the copy of the ticket tree's script in the checkout Doctor itself
lives in, found through the resolver, and ``packaged_spec_lint_script``, the linter Doctor carries in its own package
(doctor Story 87.1, DOCTOR-CAP-114). The judged tree supplies data, never code (Charter §5), so a source runs these
and never the judged tree's copies.

A store that cannot be read raises ``StoreUnavailable``: no program ``tickets/`` folder, an initiative folder that is not there (one the program's ``tickets.toml`` lists among them), a
``tickets.toml`` that does not parse, a ticket file that cannot be read or whose frontmatter cannot be, or an entry
core's reader gives no row. A source turns it into one ``<source>-unevaluable`` WARN with ``unevaluable``
(``spec-pyforge-doctor:AD-15``), never a pass and never a crash. The module reads files only: it spawns nothing
(``spec-pyforge-doctor:AD-5``) and imports no station package (``spec-pyforge-doctor:AD-11``).
"""

from __future__ import annotations

import re
import tomllib
from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from pathlib import Path
from types import MappingProxyType
from typing import Any

from pyforge.core import planning_store, ticket_tree
from pyforge.core.errors import PyforgeError

from ..models import UNEVALUABLE_EVIDENCE_KEY, DoctorStatus, Finding, Source

#: The folder that holds a container's children, and the breakdown file in it (the v7 layout's names).
_TICKETS = "tickets"
_BREAKDOWN = "tickets.toml"
#: The initiative's tracked deferred-work ledger, beside its ticket.
_LEDGER = "deferred-work-ledger.md"
#: Beside an initiative's ticket (doctor Story 83.5): its memlog, a station's marshal policy, the re-key maps a
#: fold shipped (``rekey-<date>.md``) and the retirement maps (``retired-<YYYY-MM-DD>.md``), each of which lists the
#: ``done`` Stories a pull request removed.
_MEMLOG = ".memlog.md"
_MARSHAL_POLICY = "marshal-policy.toml"
_REKEY = re.compile(r"^rekey-[^/]+\.md$")
_RETIRED = re.compile(r"^retired-\d{4}-\d{2}-\d{2}\.md$")
#: A result file's name (``tickets.py`` names it ``<leaf stem>-result.md``): the file a build of BMAD v7.3.0 writes in a
#: plan's place, with the same ``status`` and ``ticket`` keys (doctor Story 88.1).
RESULT_SUFFIX = "-result.md"
#: How the name of a file that holds a Story's status ends: its plan's, ``<leaf stem>-plan.md``, or its result file's.
PLAN_SUFFIXES = ("-plan.md", RESULT_SUFFIX)
#: The frontmatter keys a revision's plans are read for by one ``git grep`` (``plan_grep_argv``).
_PLAN_GREP_KEYS = ("status", "story", "ticket")
#: Statuses a ticket ends in: ``done``, and ``dropped``, which is terminal (operator ruling 2026-12-07 (af)).
_ENTRY_TERMINAL = frozenset({"done", "dropped"})
#: Entry statuses that are no start: an epic none of whose entries has moved past these reads ``backlog``.
_ENTRY_UNSTARTED = frozenset({"planned", "backlog", "blocked"})
#: The companion folders an initiative keeps beside its ticket, by the kind each name opens with.
_COMPANION_KINDS = frozenset({"prd", "architecture"})
#: The capabilities companion (doctor Story 84.6): ``capabilities-<slug>/capabilities-<slug>.md``, ``<slug>`` the
#: initiative folder's name without ``initiative-``; each section is a ``## <PREFIX>-CAP-<n>`` heading and, below it,
#: the paragraph that holds the capability's former text.
_CAPABILITIES_COMPANION = "capabilities"
_INITIATIVE_PREFIX = "initiative-"
#: The tracked capability id map (steward Story 164.4): the prefix table and one row per capability the fold carried.
_CAPABILITY_ID_MAP = Path("docs") / "foundry" / "capability-id-map.yaml"
#: A capability's id in the prefixed form (``DOCTOR-CAP-104``) and in the ledger's form (``pyforge-doctor:CAP-104``).
_PREFIXED_CAPABILITY = re.compile(r"^(?P<prefix>[A-Z][A-Z0-9]{0,5})-CAP-(?P<n>[0-9]+)$")
_LEDGER_CAPABILITY = re.compile(r"^(?P<prefix>[a-z][a-z0-9-]*):CAP-(?P<n>[0-9]+)$")
#: The deferred-work file BMAD's skills append to: gitignored in a station's Tier-3 folder, tracked beside an
#: initiative's ticket.
_DEFERRED_WORK = "deferred-work.md"
#: The ninth initiative's name, the one with no station and no Tier-3 folder.
_GUILD = "guild"
#: A leaf ticket's ``type``; a file of another type that names a ``ticket`` is that ticket's plan.
_LEAF_TYPES = frozenset({"story", "spike", "bug"})
#: The specification linter's file name.
_SPEC_LINT = "spec_lint.py"
#: The folder of Doctor's package that carries the linter and the module it imports (doctor Story 87.1).
_SPEC_LINT_PACKAGE = "bmad_spec_lint"
#: The level-two sections v7 reads requirement lines from (``tickets.py``'s ``SPEC_SECTIONS``).
_REQUIREMENT_SECTIONS = frozenset({"requirements", "capabilities", "capabilities matrix"})
#: A declared id, as ``tickets.py``'s ``DECLARED_ID_RE`` reads one (doctor Story 83.3 follows v7's tool): an upper-case
#: prefix and hyphenated parts holding a digit, ``R<n>`` or ``E<n>``, with an optional ``.<n>``.
_DECLARED_ID = re.compile(
    r"^(?=[A-Z0-9.-]*[0-9])(?:[A-Z][A-Z0-9]{0,5}(?:-[A-Z0-9]+)+|R[0-9]+[A-Za-z]?|(?!E2E\b)E[0-9]+[A-Za-z]?)"
    r"(?:\.[0-9]+)?(?![0-9A-Za-z_-]|\.[0-9A-Za-z])"
)
#: What follows a declared id (``tickets.py``'s ``DECL_SEP_RE``): ``:``, ``(``, a dash, or ``--``.
_DECLARED_SEPARATOR = re.compile(r"^[`*]*[ \t]*(?:[:(—–]|--(?![A-Za-z0-9])|-[ \t])")
#: A list marker, bulleted or numbered, that opens a requirement line.
_ITEM_MARKER = re.compile(r"^(?:[-*+]|\d+[.)])[ \t]+")
#: The separator before a requirement's text, once the id and its provenance are read.
_TEXT_SEPARATOR = re.compile(r"^[`*]*[ \t]*(?::|—|–|--|-(?=[ \t]))?[ \t]*")
_TABLE_SEPARATOR = re.compile(r"^\|[\s:\-|]+\|?$")
_COMMENT = re.compile(r"<!--.*?-->", re.S)
_HEADING = re.compile(r"^(#{1,6})[ \t]+(.+?)[ \t]*$")
_FENCE_OPEN = re.compile(r"^[ ]{0,3}(`{3,}|~{3,})")
_FENCE_CLOSE = re.compile(r"^[ ]{0,3}(`{3,}|~{3,})[ \t]*$")
_FRONTMATTER_FENCE = "---"


class StoreUnavailable(PyforgeError):
    """The planning store, or the part of it a source asked for, cannot be read. The message says what and where."""


@dataclass(frozen=True)
class Requirement:
    """One requirement line of an initiative ticket, as written.

    ``id`` is the line's id (``DOCTOR-CAP-104``, ``DOCTOR-REQ-3``, ``R3``), ``provenance`` the parenthetical after it
    (``FR-3``) or ``None``, ``text`` the rest of the line after the ``:``, ``line`` its 1-based number in the file,
    and ``detail`` the indented lines under it (a ``verified:`` line among them), stripped."""

    id: str
    provenance: str | None
    text: str
    line: int
    detail: tuple[str, ...] = ()


@dataclass(frozen=True)
class InitiativeTicket:
    """An initiative's ticket: its file, its frontmatter and its requirement lines in file order."""

    initiative: str
    path: Path
    frontmatter: Mapping[str, Any]
    requirements: tuple[Requirement, ...]

    def by_spec(self, key: str) -> Mapping[str, Any]:
        """The frontmatter ``key`` the fold keeps as a mapping from Spec slug to that Spec's value (``surface``,
        ``surface-drift-exclude``, ``owner-dream``, ``covers-dreams``); empty when the key is absent. A value that
        is not a mapping raises ``StoreUnavailable``."""
        value = self.frontmatter.get(key)
        if value is None:
            return MappingProxyType({})
        if not isinstance(value, Mapping):
            raise StoreUnavailable(f"{self.path}: frontmatter `{key}` is not a mapping by Spec slug")
        return MappingProxyType(dict(value))

    @property
    def specs(self) -> tuple[str, ...]:
        """The Spec slugs the ticket's frontmatter names, as written: the keys of ``owner-dream``, then those of
        ``surface`` it does not name (doctor Story 83.3). A key that is no mapping raises ``StoreUnavailable``."""
        slugs: dict[str, None] = {}
        for key in ("owner-dream", "surface"):
            slugs.update(dict.fromkeys(str(slug) for slug in self.by_spec(key)))
        return tuple(slugs)


@dataclass(frozen=True)
class EpicTable:
    """One ``[[epic]]`` table of an initiative: its ``id`` and ``slug`` as the tree compares them, its ``title``, the
    epic's folder (which may be absent) and the table as written."""

    id: str
    slug: str
    title: str
    folder: Path
    table: Mapping[str, Any]


@dataclass(frozen=True)
class EntryTicket:
    """One ``[[entry]]`` of an epic, with what joins it.

    ``ref`` is ``<epic id>.<entry id>`` as ``pyforge.core.ticket_tree`` resolves it, and ``status`` the status
    ``read_statuses`` gives it: the plan's, else the story file's, else ``backlog`` (a story file exists) or
    ``planned``. ``story_file`` and ``plan`` are the files that join the entry, each with its frontmatter, or
    ``None``. ``after`` and ``description`` are the entry's, as that row gives them (``TicketRow.after``, each item as
    written, and ``TicketRow.description``; marshal Story 139.27), so no reader takes them from ``table``."""

    initiative: str
    epic: EpicTable
    id: str
    ref: str
    table: Mapping[str, Any]
    status: str
    story_file: Path | None
    story_frontmatter: Mapping[str, Any] | None
    plan: Path | None
    plan_frontmatter: Mapping[str, Any] | None
    after: tuple[int | str, ...] = ()
    description: str = ""

    @property
    def ledger_key(self) -> str | None:
        """The entry's ``ledger_key``, the Story's ``<epic>-<seq>-<slug>`` key, or ``None``."""
        value = self.table.get("ledger_key")
        return str(value) if value not in (None, "") else None


def unevaluable(source: Source, reason: str) -> Finding:
    """The one ``<source>-unevaluable`` WARN a source reports when the store cannot be read (``spec-pyforge-doctor:
    AD-15``): ``evidence`` carries ``unevaluable: true`` and the reason, so ``models.is_gather_failure`` reads it as
    a gather that did not complete."""
    return Finding(
        source=source,
        check=f"{source.value}-unevaluable",
        status=DoctorStatus.WARN,
        message=f"{source.value}: the planning store cannot be read: {reason}",
        evidence={UNEVALUABLE_EVIDENCE_KEY: True, "reason": reason},
    )


def _require_store(repo_root: Path) -> None:
    """Raise ``StoreUnavailable`` unless the program's ``tickets/`` folder, the parent of every initiative folder the
    resolver names, is there."""
    folder = planning_store.initiative_dir(repo_root, "guild").parent
    if not folder.is_dir():
        raise StoreUnavailable(f"no planning store under {repo_root}: {folder} is not a folder")


def initiatives(repo_root: Path) -> tuple[str, ...]:
    """The initiatives the store at ``repo_root`` holds, by short name, in the resolver's order (the eight stations,
    then ``guild``). Raises ``StoreUnavailable`` when the program's ``tickets/`` folder is absent, and when the
    program's ``tickets.toml`` lists an initiative whose folder is missing (doctor Story 83.2: an initiative the
    program names is never dropped in silence). A program with no ``tickets.toml`` holds the initiatives whose
    folders are there."""
    root = Path(repo_root)
    _require_store(root)
    listed = {table.get("slug") for table in _breakdown(planning_store.store_root(root), "initiative")}
    held: list[str] = []
    for name in planning_store.initiatives():
        folder = planning_store.initiative_dir(root, name)
        if folder.name in listed and not folder.is_dir():
            raise StoreUnavailable(
                f"the program's tickets.toml lists {folder.name}, and its folder is missing: {folder}"
            )
        if folder.is_dir():
            held.append(name)
    return tuple(held)


def initiative_folder(repo_root: Path, initiative: str) -> Path:
    """The folder of ``initiative`` (a station in its short or ``pyforge-`` form, or ``guild``). Raises
    ``StoreUnavailable`` when the store or the folder is absent; a name that is no initiative raises
    ``pyforge.core.planning_store.PlanningStoreError``."""
    root = Path(repo_root)
    folder = planning_store.initiative_dir(root, initiative)
    _require_store(root)
    if not folder.is_dir():
        raise StoreUnavailable(f"no initiative folder for {initiative!r}: {folder}")
    return folder


def _read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeDecodeError) as exc:
        raise StoreUnavailable(f"{path}: {exc}") from exc


def _split(path: Path, text: str) -> tuple[dict[str, Any], int]:
    """The frontmatter of ``text`` (``{}`` when it has none) and the index of the body's first line."""
    from .chain import _frontmatter_parse_text  # function-local: chain re-points to this module in a later Story

    frontmatter, malformed = _frontmatter_parse_text(text)
    if malformed:
        raise StoreUnavailable(f"{path}: frontmatter cannot be read")
    lines = text.split("\n")
    if not lines or lines[0].strip() != _FRONTMATTER_FENCE:
        return frontmatter, 0
    for index in range(1, len(lines)):
        if lines[index].strip() == _FRONTMATTER_FENCE:
            return frontmatter, index + 1
    return frontmatter, len(lines)


def _without_comments(text: str) -> str:
    """``text`` with each HTML comment blanked, its line breaks kept, so a line number still names its line."""
    return _COMMENT.sub(lambda match: "\n" * match.group(0).count("\n"), text)


def _declared(item: str, *, cell: bool = False) -> tuple[str, str | None, str] | None:
    """``(id, provenance, text)`` when ``item`` (a list item without its marker, or a table row's first ``cell``)
    opens with a declared id that ``tickets.py`` reads as one; else ``None``. A list item needs a separator after
    the id; a table cell is the id's own."""
    bare = re.sub(r"^[`*]+", "", item)
    match = _DECLARED_ID.match(bare)
    if match is None or not (cell or _DECLARED_SEPARATOR.match(bare[match.end() :])):
        return None
    rest = bare[match.end() :].lstrip("`*").strip()
    provenance: str | None = None
    if rest.startswith("("):
        close = rest.find(")")
        if close > 0:
            provenance, rest = rest[1:close].strip(), rest[close + 1 :].lstrip("`*")
    text = _TEXT_SEPARATOR.sub("", rest, count=1).strip()
    return match.group(0), provenance, text


def _requirements(lines: list[str], start: int) -> tuple[Requirement, ...]:
    """The requirement lines of the sections v7 reads them from, outside fenced code and HTML comments, from line
    ``start`` on, by ``tickets.py``'s grammar: a list item, numbered or not, a line with no list marker that opens with
    an id, or a table row that is no header."""
    found: list[Requirement] = []
    inside = False
    fence: str | None = None
    current: tuple[str, str | None, str, int, list[str]] | None = None

    def close() -> None:
        nonlocal current
        if current is not None:
            ident, provenance, text, number, detail = current
            found.append(Requirement(ident, provenance, text, number, tuple(detail)))
            current = None

    for index in range(start, len(lines)):
        line = lines[index].rstrip("\r")
        if fence is not None:
            closing = _FENCE_CLOSE.match(line)
            if closing and closing.group(1)[0] == fence[0] and len(closing.group(1)) >= len(fence):
                fence = None
            continue
        opened = _FENCE_OPEN.match(line)
        if opened:
            close()
            fence = opened.group(1)
            continue
        heading = _HEADING.match(line)
        if heading:
            close()
            if len(heading.group(1)) <= 2:
                inside = len(heading.group(1)) == 2 and heading.group(2).strip().lower() in _REQUIREMENT_SECTIONS
            continue
        if not inside or not line.strip():
            continue
        stripped = line.strip()
        table = stripped.startswith("|")
        # ``tickets.py`` trims a table row before it reads it, and takes any other line as detail only when it is
        # indented by two spaces or a tab (doctor Story 84.5): a list item indented by one space is a requirement.
        indented = line[:1] in (" ", "\t")
        if indented and not table and (line[:1] == "\t" or line[:2] == "  "):
            if current is not None:
                current[4].append(stripped)
            continue
        declared: tuple[str, str | None, str] | None = None
        if table:
            following = lines[index + 1].strip() if index + 1 < len(lines) else ""
            if not (_TABLE_SEPARATOR.match(stripped) or _TABLE_SEPARATOR.match(following)):
                cells = [cell.strip() for cell in stripped.strip("|").split("|")]
                declared = _declared(cells[0], cell=True)
                if declared is not None:
                    declared = (declared[0], declared[1], " | ".join([declared[2], *cells[1:]]).strip(" |"))
        else:
            # ``tickets.py`` strips a list marker when there is one and declares a marker-less ``ID: text`` line too.
            marker = _ITEM_MARKER.match(stripped)
            declared = _declared(stripped[marker.end() :] if marker else stripped)
        if declared is None and indented:
            if current is not None:
                current[4].append(stripped)
            continue
        close()
        if declared is not None:
            current = (*declared, index + 1, [])
    close()
    return tuple(found)


def initiative_ticket(repo_root: Path, initiative: str) -> InitiativeTicket:
    """The initiative ticket of ``initiative``: ``<folder>/<folder name>.md``, its frontmatter and its requirement
    lines. Raises ``StoreUnavailable`` when the ticket is absent or its frontmatter cannot be read."""
    folder = initiative_folder(repo_root, initiative)
    path = folder / f"{folder.name}.md"
    if not path.is_file():
        raise StoreUnavailable(f"no initiative ticket: {path}")
    text = _read_text(path)
    frontmatter, body = _split(path, text)
    return InitiativeTicket(
        initiative=initiative,
        path=path,
        frontmatter=MappingProxyType(frontmatter),
        requirements=_requirements(_without_comments(text).split("\n"), body),
    )


def _id(value: object) -> str | None:
    """An id as the tree compares it (``pyforge.core.ticket_tree``'s reading): an integer, or digits, is the number;
    letters and digits are themselves; anything else is no id."""
    if isinstance(value, bool):
        return None
    if isinstance(value, int):
        return str(value)
    if isinstance(value, str) and value.isalnum() and value.isascii() and value not in ("true", "false"):
        return str(int(value)) if value.isdigit() else value
    return None


def tree_id(value: object) -> str | None:
    """A table's ``id`` as the ticket tree compares it: ``86`` and ``"86"`` are one id, ``"A1"`` is itself, anything else
    is none (``None``). The reading ``epics`` and ``entries`` give each table, for a source that reads a breakdown
    from a revision (doctor Story 86.1)."""
    return _id(value)


def _breakdown(folder: Path, kind: str) -> list[Mapping[str, Any]]:
    path = folder / _TICKETS / _BREAKDOWN
    if not path.is_file():
        return []
    return list(breakdown_tables(_read_text(path), kind, str(path)))


def breakdown_tables(text: str, kind: str, where: str) -> tuple[Mapping[str, Any], ...]:
    """The ``[[kind]]`` tables (``epic`` or ``entry``) of a ``tickets.toml``'s text, as written, in file order: the one
    reading of a breakdown, for a file on disk and for a blob at a revision alike (doctor Story 86.1). ``where`` names
    the file in the ``StoreUnavailable`` that text which does not parse, or a ``kind`` that is no list of tables,
    raises. Text with no such table gives ``()``."""
    try:
        data = tomllib.loads(text)
    except tomllib.TOMLDecodeError as exc:
        raise StoreUnavailable(f"{where}: {exc}") from exc
    rows = data.get(kind, [])
    if not isinstance(rows, list) or not all(isinstance(row, dict) for row in rows):
        raise StoreUnavailable(f"{where}: `[[{kind}]]` is not a list of tables")
    return tuple(rows)


def epics(repo_root: Path, initiative: str) -> tuple[EpicTable, ...]:
    """The ``[[epic]]`` tables of ``initiative``'s ``tickets.toml`` in the order written, each with its folder; an
    initiative with no ``tickets.toml`` (the guild's has no epic) has none. A table with no usable ``id`` or ``slug``
    raises ``StoreUnavailable``."""
    folder = initiative_folder(repo_root, initiative)
    out: list[EpicTable] = []
    for table in _breakdown(folder, "epic"):
        number, slug = _id(table.get("id")), table.get("slug")
        if number is None or not isinstance(slug, str) or not slug or "/" in slug or slug.startswith("."):
            raise StoreUnavailable(f"{folder.name}: an `[[epic]]` table needs an `id` and a `slug`: {dict(table)}")
        out.append(
            EpicTable(
                id=number,
                slug=slug,
                title=str(table.get("title", "")),
                folder=folder / _TICKETS / slug,
                table=MappingProxyType(dict(table)),
            )
        )
    return tuple(out)


def _rows(root: Path, initiative: str) -> list[ticket_tree.TicketRow]:
    """``pyforge.core.ticket_tree.read_statuses`` over ``initiative``; a tree it refuses, or a ``tickets.toml`` or
    ticket file it cannot read (not UTF-8, or a folder named as a file), raises ``StoreUnavailable``, never the
    reader's own error (doctor Stories 83.2 and 83.5: the core reader lets an undecodable or unreadable file escape
    as itself, and a ``UnicodeDecodeError`` is a ``ValueError``)."""
    try:
        return ticket_tree.read_statuses(root, initiative)
    except (ticket_tree.TicketTreeError, OSError, ValueError) as exc:
        raise StoreUnavailable(f"{initiative}: a tickets.toml or ticket file cannot be read: {exc}") from exc


def ticket_rows(repo_root: Path, initiative: str) -> tuple[ticket_tree.TicketRow, ...]:
    """Core's rows for ``initiative`` (``_rows``), read once, for a source that hands them to both ``entries`` and
    ``unjoined_plans`` (doctor Story 84.5: chain-completeness read each initiative's tickets twice). Raises
    ``StoreUnavailable`` as ``_rows`` does."""
    return tuple(_rows(Path(repo_root), initiative))


def _frontmatter_of(path: Path | None) -> Mapping[str, Any] | None:
    if path is None:
        return None
    frontmatter, _ = _split(path, _read_text(path))
    return MappingProxyType(frontmatter)


def entries(
    repo_root: Path,
    initiative: str,
    *,
    joins: bool = True,
    rows: Iterable[ticket_tree.TicketRow] | None = None,
) -> tuple[EntryTicket, ...]:
    """Every ``[[entry]]`` of ``initiative``'s epics, in build order (epics as listed, entries as written), each with
    the status, story file and plan of the row ``pyforge.core.ticket_tree.read_statuses`` gives it (``TicketRow.story``
    and ``TicketRow.plan``: the one join, marshal Story 139.1), each file with its frontmatter. Raises
    ``StoreUnavailable`` when the tree cannot be read, and when an entry is one the reader gives no row for (doctor
    Story 83.2): the two readers disagree, and no status is guessed. With ``joins`` false no plan or story file is
    read and none is joined (doctor Story 83.5): a source that needs only an entry's status and table skips the
    frontmatter reads. ``rows``, core's rows from ``ticket_rows``, saves a second read of the tree (doctor Story 84.5)."""
    root = Path(repo_root)
    listed = epics(root, initiative)
    by_ref = {row.ref: row for row in (_rows(root, initiative) if rows is None else rows)}
    out: list[EntryTicket] = []
    for epic in listed:
        for table in _breakdown(epic.folder, "entry"):
            number = _id(table.get("id"))
            if number is None:
                raise StoreUnavailable(f"{epic.slug}: an `[[entry]]` table needs an `id`: {dict(table)}")
            ref = f"{epic.id}.{number}"
            row = by_ref.get(ref)
            if row is None:
                raise StoreUnavailable(
                    f"{epic.slug}: entry {ref} is listed in its tickets.toml and pyforge.core.ticket_tree reads no "
                    "ticket for it"
                )
            story = row.story if joins else None
            plan = row.plan if joins else None
            out.append(
                EntryTicket(
                    initiative=initiative,
                    epic=epic,
                    id=number,
                    ref=ref,
                    table=MappingProxyType(dict(table)),
                    status=row.status,
                    story_file=story,
                    story_frontmatter=_frontmatter_of(story) if joins else None,
                    plan=plan,
                    plan_frontmatter=_frontmatter_of(plan) if joins else None,
                    after=row.after,
                    description=row.description,
                )
            )
    return tuple(out)


def unjoined_plans(
    repo_root: Path, initiative: str, *, rows: Iterable[ticket_tree.TicketRow] | None = None
) -> tuple[tuple[Path, Mapping[str, Any]], ...]:
    """Each plan in the ``tickets/`` folder of ``initiative``'s listed epics that ``pyforge.core.ticket_tree`` joins
    to no ticket, with its frontmatter, sorted (doctor Story 83.2: the plan no entry names). A plan is a file of no
    leaf ``type`` whose frontmatter names a ``ticket``. Raises ``StoreUnavailable`` as ``entries`` does; ``rows`` as
    ``entries`` takes them."""
    root = Path(repo_root)
    joined = {row.plan for row in (_rows(root, initiative) if rows is None else rows) if row.plan is not None}
    out: list[tuple[Path, Mapping[str, Any]]] = []
    for path in ticket_files(root, initiative):
        frontmatter, _ = _split(path, _read_text(path))
        if frontmatter.get("type") not in _LEAF_TYPES and "ticket" in frontmatter and path not in joined:
            out.append((path, MappingProxyType(frontmatter)))
    return tuple(out)


def unlisted_epic_folders(repo_root: Path, initiative: str) -> tuple[Path, ...]:
    """Each epic folder of ``initiative`` that no ``[[epic]]`` table lists, sorted (doctor Story 83.2): a folder under
    the initiative's ``tickets/`` named ``epic-*`` that holds its epic file or a ``tickets.toml``, the folders
    ``pyforge.core.ticket_tree`` reads as epics. Raises ``StoreUnavailable`` as ``epics`` does."""
    folder = initiative_folder(repo_root, initiative)
    listed = {epic.folder for epic in epics(repo_root, initiative)}
    directory = folder / _TICKETS
    if not directory.is_dir():
        return ()
    return tuple(
        sorted(
            path
            for path in directory.glob("epic-*")
            if path.is_dir()
            and path not in listed
            and ((path / f"{path.name}.md").is_file() or (path / _TICKETS / _BREAKDOWN).is_file())
        )
    )


def ticket_files(repo_root: Path, initiative: str) -> tuple[Path, ...]:
    """Every Markdown file in the ``tickets/`` folder of each of ``initiative``'s listed epics, the plans and the story
    files, sorted (doctor Story 83.6). No file is read, so one whose frontmatter cannot be read hides none of its
    neighbours: a source that judges each file on its own reads each itself. Raises ``StoreUnavailable`` as ``epics``
    does; an epic with no ``tickets/`` folder has none."""
    out: list[Path] = []
    for epic in epics(repo_root, initiative):
        directory = epic.folder / _TICKETS
        if directory.is_dir():
            out.extend(path for path in directory.glob("*.md") if path.is_file())
    return tuple(sorted(out))


def lint_tickets(
    repo_root: Path, initiative: str, *, rows: Iterable[ticket_tree.TicketRow] | None = None
) -> tuple[Path, ...]:
    """The ticket files of ``initiative`` a linter is handed (doctor Story 83.11): the initiative ticket, each epic's
    ticket (the listed epics in order, then each epic folder no ``[[epic]]`` table lists), then every story, spike and
    bug file ``pyforge.core.ticket_tree`` reads as a ticket (core's one join), sorted, whatever its status. No plan,
    no result file, and nothing else beside the ticket: no deferred-work ledger, memlog, research
    or companion folder. A ticket file that is not there is left out. ``rows``, core's rows from ``ticket_rows``, saves a
    second read of the tree (doctor Story 88.2). Raises ``StoreUnavailable`` as ``entries`` does."""
    root = Path(repo_root)
    ticket = initiative_ticket_path(root, initiative)
    out: list[Path] = [ticket] if ticket is not None else []
    folders = [epic.folder for epic in epics(root, initiative)] + list(unlisted_epic_folders(root, initiative))
    out.extend(own for folder in folders if (own := folder / f"{folder.name}.md").is_file())
    joined = _rows(root, initiative) if rows is None else rows
    out.extend(sorted(row.story for row in joined if row.story is not None))
    return tuple(out)


def finished_by_result(rows: Iterable[ticket_tree.TicketRow]) -> frozenset[Path]:
    """The story, spike and bug files among ``rows``, core's rows from ``ticket_rows``, whose status sits in a result
    file and reads ``done`` or ``dropped`` (doctor Story 88.2, DOCTOR-CAP-115). The specification linter skips such a
    ticket when a plan holds that status, and reads no result file. The status and the file that holds it are core's
    one join, so a Story file whose own slug ends in ``-result`` is not taken for a result file."""
    return frozenset(
        row.story
        for row in rows
        if row.story is not None
        and row.plan is not None
        and row.plan.name.endswith(RESULT_SUFFIX)
        and row.status in _ENTRY_TERMINAL
    )


def checkout_tickets_script(start: Path | None = None) -> Path:
    """The ticket tree's script in the checkout Doctor itself lives in (doctor Story 83.11): the first folder above
    ``start`` (by default this file) where ``pyforge.core.planning_store.tickets_script`` names a file. A source runs
    this copy and never the judged tree's. Outside a checkout (an installed wheel) raises ``FileNotFoundError``."""
    here = Path(start if start is not None else __file__).resolve()
    for ancestor in here.parents:
        script = planning_store.tickets_script(ancestor)
        if script.is_file():
            return script
    raise FileNotFoundError(f"no ticket tree script in a checkout above {here}")


def packaged_spec_lint_script() -> Path:
    """The specification linter Doctor carries, ``bmad_spec_lint/spec_lint.py`` in its own package (doctor Story 87.1,
    DOCTOR-CAP-114): BMAD-METHOD v7.2.1's, the last release that ships one. It is never read from the BMAD install,
    so a release that ships no linter leaves the gate judging. Raises ``FileNotFoundError`` when it is not there."""
    script = Path(__file__).resolve().parents[1] / _SPEC_LINT_PACKAGE / _SPEC_LINT
    if not script.is_file():
        raise FileNotFoundError(f"no {_SPEC_LINT} in Doctor's package: {script}")
    return script


def deferred_work_ledger(repo_root: Path, initiative: str) -> Path | None:
    """The tracked deferred-work ledger of ``initiative``, beside its ticket, or ``None`` when it has none."""
    path = initiative_folder(repo_root, initiative) / _LEDGER
    return path if path.is_file() else None


def initiative_memlog(repo_root: Path, initiative: str) -> Path:
    """Where ``initiative``'s ``.memlog.md`` is, beside its ticket, whether or not it is there yet: the file a Spec's
    ``Surface reconcile`` lines are read from and the scoped stamp appends one to (doctor Story 83.4). Every Spec of the
    initiative shares it, and it is among the files beside the ticket a source is handed (doctor Story 83.5). Raises
    ``StoreUnavailable`` as ``initiative_folder`` does."""
    return initiative_folder(repo_root, initiative) / _MEMLOG


def tier3_folder(repo_root: Path, station: str) -> Path:
    """A station's gitignored Tier-3 folder, as ``pyforge.core.planning_store.execution_dir`` gives it (operator ruling
    2026-12-07 (ae)). It may be absent, as on a fresh clone: a source raises
    no finding for that. ``guild`` has no Tier-3 folder (``PlanningStoreError``)."""
    return planning_store.execution_dir(Path(repo_root), station)


def tier3_folder_name() -> str:
    """The name every station's Tier-3 folder bears, as the resolver gives it (doctor Story 83.12): for a source that
    recognises a recorded path under Tier 3 without spelling the folder's name."""
    return planning_store.execution_dir(Path(), "doctor").name


def project_slug(initiative: str) -> str:
    """The project a finding names ``initiative`` by, the one project-name helper (doctor Stories 83.3, 83.5, 83.7 and
    83.17): for a station's initiative, in its short or its ``pyforge-`` form, its Tier-3 project, the folder
    ``tier3_folder`` sits in (``pyforge-<station>``, the key
    ``scripts/.deferred-work-baseline.json`` is stamped by); for the guild's, which has no Tier 3, ``guild``. A name
    that is no initiative (``pyforge-guild`` among them) raises ``PlanningStoreError``."""
    planning_store.initiative_dir(Path(), initiative)
    if initiative == _GUILD:
        return initiative
    return planning_store.execution_dir(Path(), initiative).parent.name


def initiative_prefixes(repo_root: Path) -> Mapping[str, str]:
    """Each of the nine initiatives' folders relative to a checkout root, as ``initiative_rel`` names it (``/``, as
    ``git`` writes a path), mapped to the initiative's short name (doctor Story 83.5; derived from ``initiative_rel``
    since doctor Story 83.17, so an initiative's folder is named in one place). A folder that is not there is listed
    too: a revision may hold an initiative the working tree does not. The folders are the same under every root;
    ``repo_root`` is kept for the callers that hand it."""
    return MappingProxyType({initiative_rel(name): name for name in initiative_names()})


def _initiative_of(prefixes: Mapping[str, str], rel: str) -> tuple[str, str] | None:
    """``(initiative, the rest of rel below its folder)`` for a repository-relative path, else ``None``."""
    for prefix, name in prefixes.items():
        if rel.startswith(f"{prefix}/"):
            return name, rel[len(prefix) + 1 :]
    return None


def _plan_epic(rest: str) -> str | None:
    """The epic folder of a path below an initiative folder that is named as a plan or a result file is,
    ``tickets/<epic>/tickets/<name>-plan.md`` or ``<name>-result.md``, else ``None``."""
    parts = rest.split("/")
    if len(parts) == 4 and parts[0] == _TICKETS and parts[2] == _TICKETS and parts[3].endswith(PLAN_SUFFIXES):
        return parts[1]
    return None


def _tracked_beside_tickets(
    repo_root: Path, paths: Iterable[str], name: re.Pattern[str]
) -> Mapping[str, tuple[str, ...]]:
    """From repository-relative paths, those of the files beside an initiative's ticket that ``name`` matches,
    sorted, by initiative."""
    prefixes = initiative_prefixes(repo_root)
    out: dict[str, list[str]] = {}
    for rel in paths:
        hit = _initiative_of(prefixes, rel)
        if hit is not None and name.match(hit[1]):
            out.setdefault(hit[0], []).append(rel)
    return MappingProxyType({initiative: tuple(sorted(found)) for initiative, found in out.items()})


def tracked_rekey_maps(repo_root: Path, paths: Iterable[str]) -> Mapping[str, tuple[str, ...]]:
    """From repository-relative paths (a ``git ls-tree`` listing), the re-key maps beside each initiative's ticket
    (``<initiative>/rekey-<date>.md``), sorted, by initiative (doctor Story 83.5)."""
    return _tracked_beside_tickets(repo_root, paths, _REKEY)


def tracked_retirement_maps(repo_root: Path, paths: Iterable[str]) -> Mapping[str, tuple[str, ...]]:
    """From repository-relative paths (a ``git ls-tree`` listing), the retirement maps beside each initiative's ticket
    (``<initiative>/retired-<YYYY-MM-DD>.md``), sorted, by initiative. A file of that folder named otherwise is no
    retirement map, and ``ledger-regression`` retires nothing by it."""
    return _tracked_beside_tickets(repo_root, paths, _RETIRED)


def rekey_maps(repo_root: Path) -> Mapping[str, tuple[Path, ...]]:
    """The working tree's re-key maps beside each initiative's ticket, sorted, by initiative; an initiative with none
    is left out, and so is every initiative of a tree with no store (doctor Story 83.5)."""
    root = Path(repo_root)
    out: dict[str, tuple[Path, ...]] = {}
    for name in planning_store.initiatives():
        folder = planning_store.initiative_dir(root, name)
        if folder.is_dir():
            found = tuple(sorted(p for p in folder.iterdir() if p.is_file() and _REKEY.match(p.name)))
            if found:
                out[name] = found
    return MappingProxyType(out)


def marshal_policy(repo_root: Path, initiative: str) -> Path:
    """The station's marshal policy beside its initiative's ticket, which may be absent (doctor Story 83.5)."""
    return planning_store.initiative_dir(Path(repo_root), initiative) / _MARSHAL_POLICY


def initiative_ticket_path(repo_root: Path, initiative: str) -> Path | None:
    """``initiative``'s ticket file, unread, or ``None`` when the store or the ticket is absent (doctor Story 83.5):
    for a source that reads each document's text itself, and for one that names a ticket it could not read, which is
    handed whether or not it reads (doctor Story 83.3)."""
    folder = planning_store.initiative_dir(Path(repo_root), initiative)
    path = folder / f"{folder.name}.md"
    return path if path.is_file() else None


def frontmatter_of(text: str, where: str) -> Mapping[str, Any]:
    """The frontmatter of a ticket's text, read where it is not a file on disk (a blob at a revision), ``{}`` when it
    has none. ``where`` names it in the ``StoreUnavailable`` a frontmatter that cannot be read raises (doctor Story
    83.5)."""
    frontmatter, _ = _split(Path(where), text)
    return MappingProxyType(frontmatter)


def requirements_in_text(text: str, where: str) -> tuple[Requirement, ...]:
    """The requirement lines of an initiative ticket's text, read where it is not a file on disk (a blob at a revision):
    the grammar ``initiative_ticket`` reads a file by (doctor Story 86.1). ``where`` names it in the ``StoreUnavailable``
    that a frontmatter which cannot be read raises."""
    text = text.removeprefix("\ufeff")
    _frontmatter, body = _split(Path(where), text)
    return _requirements(_without_comments(text).split("\n"), body)


def epic_statuses(
    repo_root: Path, initiative: str, *, listed: Iterable[EntryTicket] | None = None
) -> Mapping[str, str]:
    """Each epic's status by its id (doctor Story 83.5): the epic ticket's frontmatter ``status``
    (``<epic folder>/<slug>.md``) when it holds one, else read from its entries: ``done`` when it has entries and
    every one is ``done`` or ``dropped``, ``in-progress`` when one has moved past ``planned``, ``backlog`` and
    ``blocked``, and ``backlog`` otherwise. ``listed`` hands in the initiative's entries a caller has already read.
    Raises ``StoreUnavailable`` as ``entries`` does."""
    by_epic: dict[str, list[str]] = {}
    for entry in listed if listed is not None else entries(repo_root, initiative, joins=False):
        by_epic.setdefault(entry.epic.id, []).append(entry.status)
    out: dict[str, str] = {}
    for epic in epics(repo_root, initiative):
        ticket = epic.folder / f"{epic.slug}.md"
        declared = _split(ticket, _read_text(ticket))[0].get("status") if ticket.is_file() else None
        if isinstance(declared, str) and declared.strip():
            out[epic.id] = declared.strip()
            continue
        statuses = by_epic.get(epic.id, [])
        if statuses and all(status in _ENTRY_TERMINAL for status in statuses):
            out[epic.id] = "done"
        elif any(status not in _ENTRY_UNSTARTED for status in statuses):
            out[epic.id] = "in-progress"
        else:
            out[epic.id] = "backlog"
    return MappingProxyType(out)


@dataclass(frozen=True)
class PlanAtRevision:
    """One plan, or one result file (doctor Story 88.1), as a revision holds it (doctor Story 83.5): its initiative,
    its repository-relative path, the folder name of its epic, and its frontmatter ``status``, ``story`` (the Story's
    ``<epic>-<seq>-<slug>`` key) and ``ticket``, each ``None`` when the frontmatter holds no such key."""

    initiative: str
    path: str
    epic_slug: str
    status: str | None
    story: str | None
    ticket: str | None


def plan_grep_argv(repo_root: Path, rev: str | None) -> list[str]:
    """The arguments, after ``git``, of the one ``git grep`` that reads every plan's and result file's frontmatter
    fences and keys at ``rev`` (doctor Story 83.5), or, with ``rev`` ``None``, in the working tree, untracked files
    among them and ignored files not. Each of ``PLAN_SUFFIXES`` is one pathspec of that one grep (doctor Story 88.1).
    The source runs it through ``cli_bridge.run_git``, where an exit of 1 means no match, and hands the output to
    ``plans_at_revision``.

    The fence and the keys go to git as ONE extended pattern, ``^(---|status:|story:|ticket:)``, not one ``-e`` each
    (doctor Story 6.14): with one pattern git searches a whole file for its next matching line at once, while with
    several it tries every line against each. The lines matched are the same; on the folded tree (2,263 plans, 39 MB)
    each read fell from about 1.2 s of CPU to about 0.4 s on an idle host. The fence and the keys hold no ERE
    metacharacter."""
    pattern = "^(" + "|".join([_FRONTMATTER_FENCE, *(f"{key}:" for key in _PLAN_GREP_KEYS)]) + ")"
    where = [rev] if rev is not None else ["--untracked"]
    return ["grep", "-n", "-z", "-I", "--no-color", "-E", "-e", pattern, *where, "--", *_plan_pathspecs(repo_root)]


def _plan_pathspecs(repo_root: Path) -> list[str]:
    """One pathspec for each of ``PLAN_SUFFIXES``: every plan and every result file of the store, and no other file."""
    root = Path(repo_root)
    store = planning_store.initiative_dir(root, "guild").parent.relative_to(root).as_posix()
    return [f":(glob){store}/*/{_TICKETS}/*/{_TICKETS}/*{suffix}" for suffix in PLAN_SUFFIXES]


def plan_rename_argv(repo_root: Path, base: str, head: str) -> list[str]:
    """The arguments, after ``git``, of the one ``git diff`` that lists each plan and result file ``head`` holds under
    another path than ``base`` does, as git's rename detection pairs them. The detection is on (``-M``) and its
    exhaustive part unlimited (``-l0``) whatever ``diff.renames`` and ``diff.renameLimit`` say, so every machine gets
    the same pairs; the plans' pathspecs keep a plan from being paired with a file that is no plan. The source runs it
    through ``cli_bridge.run_git`` and hands the output to ``renamed_plans``."""
    return [
        "diff",
        "-M",
        "-l0",
        "-z",
        "--name-status",
        "--diff-filter=R",
        base,
        head,
        "--",
        *_plan_pathspecs(repo_root),
    ]


def renamed_plans(output: str) -> Mapping[str, str]:
    """``{path at base: path at head}`` from the output of ``plan_rename_argv``: NUL-ended fields, three to a pair
    (``R<score>``, the path at ``base``, the path at ``head``)."""
    fields = output.split("\0")
    return MappingProxyType(
        {fields[at + 1]: fields[at + 2] for at in range(0, len(fields) - 2, 3) if fields[at].startswith("R")}
    )


def plans_at_revision(repo_root: Path, rev: str | None, output: str) -> Mapping[str, tuple[PlanAtRevision, ...]]:
    """The plans and result files ``rev`` holds (the working tree's with ``rev`` ``None``), by initiative, from the
    output of ``plan_grep_argv`` (doctor Story 83.5). A key is read from a file's frontmatter only: the lines between
    its first line, a fence, and the next fence. A plan whose first line is no fence has no frontmatter and so no
    status.

    A file named ``-result.md`` that names no ``ticket`` is left out (doctor Story 88.1): the slug of a Story file can
    end in ``-result``, and the ticket tree joins a result file to its Story by that key."""
    prefixes = initiative_prefixes(repo_root)
    head = f"{rev}:" if rev is not None else ""
    lines: dict[str, list[tuple[int, str]]] = {}
    for raw in output.split("\n"):
        parts = raw.split("\0", 2)
        if len(parts) != 3 or not parts[0].startswith(head) or not parts[1].isdigit():
            continue
        lines.setdefault(parts[0][len(head) :], []).append((int(parts[1]), parts[2]))
    out: dict[str, list[PlanAtRevision]] = {}
    for rel, found in sorted(lines.items()):
        hit = _initiative_of(prefixes, rel)
        epic_slug = _plan_epic(hit[1]) if hit is not None else None
        if hit is None or epic_slug is None:
            continue
        values: dict[str, str] = {}
        fences = sorted(number for number, text in found if text.strip() == _FRONTMATTER_FENCE)
        if fences and fences[0] == 1 and len(fences) > 1:
            for number, text in sorted(found):
                if 1 < number < fences[1]:
                    key, _, value = text.partition(":")
                    if key in _PLAN_GREP_KEYS and key not in values:
                        values[key] = _scalar(value)
        if rel.endswith(RESULT_SUFFIX) and not values.get("ticket"):
            continue
        out.setdefault(hit[0], []).append(
            PlanAtRevision(
                initiative=hit[0],
                path=rel,
                epic_slug=epic_slug,
                status=values.get("status") or None,
                story=values.get("story") or None,
                ticket=values.get("ticket") or None,
            )
        )
    return MappingProxyType({name: tuple(plans) for name, plans in out.items()})


def _scalar(value: str) -> str:
    """A one-line YAML scalar as written after its key: a trailing ``#`` comment dropped, then the quotes. A ``#``
    inside a quoted scalar is its own, so a quoted value's comment is what follows its closing quote."""
    text = value.strip()
    if text[:1] in ("'", '"'):
        close = text.find(text[0], 1)
        rest = text[close + 1 :] if close > 0 else ""
        if close > 0 and (not rest.strip() or (rest[0].isspace() and rest.lstrip().startswith("#"))):
            return text[1:close].strip()
    comment = re.search(r"(?:^|\s)#", text)
    text = (text[: comment.start()] if comment else text).strip()
    if len(text) >= 2 and text[0] == text[-1] and text[0] in "\"'":
        return text[1:-1].strip()
    return text


def deferred_work_ledger_path(repo_root: Path, initiative: str) -> Path:
    """Where ``initiative``'s tracked deferred-work ledger is, beside its ticket, whether or not it is there yet: the
    path a writer (intake, promotion, the verdict applier) creates (doctor Story 83.7). Raises ``StoreUnavailable``
    as ``initiative_folder`` does."""
    return initiative_folder(repo_root, initiative) / _LEDGER


def initiative_deferred_work(repo_root: Path, initiative: str) -> Path:
    """Where ``initiative``'s ``deferred-work.md`` is, beside its ticket, whether or not it is there: the file the
    intake carries each bullet of to the ledger (marshal Story 142.2). A BMAD v7.3.0 build or review writes there when
    ``core.active_initiative`` is set, which no tracked file of this repository does (``DW-marshal-142-2-1``). Raises
    ``StoreUnavailable`` as ``initiative_folder`` does."""
    return initiative_folder(repo_root, initiative) / _DEFERRED_WORK


def tier3_deferred_work(repo_root: Path, station: str) -> Path:
    """A station's gitignored Tier-3 deferred-work file, in ``tier3_folder``; it may be absent, and a source raises no
    finding for that (doctor Story 83.7). ``guild`` has no Tier-3 folder (``PlanningStoreError``)."""
    return tier3_folder(repo_root, station) / _DEFERRED_WORK


def initiative_names() -> tuple[str, ...]:
    """The nine initiatives by short name, in the resolver's order, whether or not a checkout holds them: for a source
    that reads git trees rather than the working tree (doctor Story 83.7)."""
    return planning_store.initiatives()


def store_rel() -> str:
    """The planning store's folder relative to a checkout root, in POSIX form (doctor Story 83.7)."""
    return planning_store.store_root(Path()).as_posix()


def tickets_script_rel() -> str:
    """The ticket tree's script relative to a checkout root, in POSIX form, as the resolver names it (doctor Story
    83.8: the writer the drift check cites for a breakdown, an epic ticket and a story file). Nothing is read."""
    return planning_store.tickets_script(Path()).as_posix()


def initiative_rel(initiative: str) -> str:
    """``initiative``'s folder relative to a checkout root, in POSIX form, whether or not it is there (doctor Story
    83.7). A name that is no initiative raises ``pyforge.core.planning_store.PlanningStoreError``."""
    return planning_store.initiative_dir(Path(), initiative).as_posix()


def deferred_work_ledger_rel(initiative: str) -> str:
    """``initiative``'s tracked deferred-work ledger relative to a checkout root, in POSIX form (doctor Story 83.7)."""
    return f"{initiative_rel(initiative)}/{_LEDGER}"


def initiative_ticket_rel(initiative: str) -> str:
    """``initiative``'s ticket, ``<folder>/<folder name>.md``, relative to a checkout root, in POSIX form, whether or not
    it is there (doctor Story 86.1, for a source that reads a revision's blobs: its requirement lines hold the
    capability and requirement ids). A name that is no initiative raises ``PlanningStoreError``."""
    folder = initiative_rel(initiative)
    return f"{folder}/{folder.rsplit('/', 1)[-1]}.md"


def breakdown_rel(initiative: str) -> str:
    """``initiative``'s ``tickets.toml``, which lists its epics, relative to a checkout root, in POSIX form (doctor
    Story 86.1)."""
    return f"{initiative_rel(initiative)}/{_TICKETS}/{_BREAKDOWN}"


def epic_breakdown_rel(initiative: str, slug: str) -> str:
    """The ``tickets.toml`` of the epic folder ``slug`` of ``initiative``, which lists its entries, relative to a
    checkout root, in POSIX form (doctor Story 86.1)."""
    return f"{initiative_rel(initiative)}/{_TICKETS}/{slug}/{_TICKETS}/{_BREAKDOWN}"


def id_bearing_file(path: str) -> tuple[str, str, str | None] | None:
    """What a repository-relative ``path`` holds of the ids a branch can mint, or ``None`` when it holds none: ``(the
    initiative's short name, "ticket", None)`` for an initiative's ticket (its requirement lines), ``(name, "epics",
    None)`` for its ``tickets.toml`` (its ``[[epic]]`` tables) and ``(name, "entries", <the epic folder's name>)`` for
    an epic's ``tickets.toml`` (its ``[[entry]]`` tables). The inverse of ``initiative_ticket_rel``, ``breakdown_rel``
    and ``epic_breakdown_rel`` (doctor Story 86.1)."""
    found = _initiative_of(initiative_prefixes(Path()), path)
    if found is None:
        return None
    name, rest = found
    if rest == f"{initiative_rel(name).rsplit('/', 1)[-1]}.md":
        return name, "ticket", None
    if rest == f"{_TICKETS}/{_BREAKDOWN}":
        return name, "epics", None
    parts = rest.split("/")
    if len(parts) == 4 and parts[0] == _TICKETS and parts[2] == _TICKETS and parts[3] == _BREAKDOWN:
        return name, "entries", parts[1]
    return None


def prd_files(repo_root: Path, initiative: str) -> tuple[Path, ...]:
    """The PRDs of ``initiative``: in each ``prd-*`` companion folder beside its ticket, the document named for the
    folder, sorted (doctor Story 83.3). Raises ``StoreUnavailable`` as ``initiative_folder`` does."""
    return tuple(
        document
        for folder in companion_folders(repo_root, initiative, "prd")
        if (document := folder / f"{folder.name}.md").is_file()
    )


def companion_folders(repo_root: Path, initiative: str, kind: str) -> tuple[Path, ...]:
    """The companion folders of ``kind`` (``prd`` or ``architecture``) beside ``initiative``'s ticket, each named
    ``<kind>-<slug>``, sorted (doctor Story 83.3). Raises ``StoreUnavailable`` as ``initiative_folder`` does."""
    if kind not in _COMPANION_KINDS:
        raise ValueError(f"no companion kind {kind!r}: one of {sorted(_COMPANION_KINDS)}")
    folder = initiative_folder(repo_root, initiative)
    return tuple(sorted(path for path in folder.glob(f"{kind}-*") if path.is_dir()))


def breakdown(repo_root: Path, initiative: str) -> Path | None:
    """``initiative``'s ``tickets.toml``, which lists its epics, or ``None`` when it has none (doctor Story 83.3)."""
    path = initiative_folder(repo_root, initiative) / _TICKETS / _BREAKDOWN
    return path if path.is_file() else None


@dataclass(frozen=True)
class PrefixRow:
    """One row of the id map's prefix table (steward Story 164.4): the Spec it gives a prefix (its slug, without
    ``spec-``), the id space (``CAP``, or ``pap``/``daf``), the initiative the Spec folds into by short name, the
    folder of its companions relative to that initiative (``.`` beside the ticket), the qualifiers it was cited by
    before the move and the prefix of its capability-ledger row ids."""

    prefix: str
    spec: str
    space: str
    initiative: str
    companions: str
    cited_by: tuple[str, ...]
    ledger_prefix: str


@dataclass(frozen=True)
class CapabilityMap:
    """The id map as a source reads it: the prefix table, and for each prefixed capability id the heading (``handle``)
    the fold kept for it."""

    prefixes: tuple[PrefixRow, ...]
    headings: Mapping[str, str]

    def resolve(self, row_id: str) -> str | None:
        """The prefixed id a capability-ledger row id names: a prefixed id as it is, ``<ledger_prefix>:CAP-<n>``
        through the prefix table; ``None`` for an id of neither form or a ledger prefix the table does not hold."""
        if _PREFIXED_CAPABILITY.match(row_id):
            return row_id
        match = _LEDGER_CAPABILITY.match(row_id)
        if match is None:
            return None
        for row in self.prefixes:
            if row.ledger_prefix == match["prefix"]:
                return f"{row.prefix}-CAP-{match['n']}"
        return None

    def prefix_of(self, spec: str, space: str = "CAP") -> str | None:
        """The prefix of ``spec`` (with or without ``spec-``) in ``space``, or ``None``."""
        slug = spec.removeprefix("spec-")
        return next((row.prefix for row in self.prefixes if row.spec == slug and row.space == space), None)

    def row(self, prefix: str) -> PrefixRow | None:
        """The prefix table's row for ``prefix``, or ``None``."""
        return next((row for row in self.prefixes if row.prefix == prefix), None)


def _initiative_named(folder_name: str) -> str:
    for name in planning_store.initiatives():
        if planning_store.initiative_dir(Path(), name).name == folder_name:
            return name
    raise StoreUnavailable(f"{_CAPABILITY_ID_MAP.as_posix()}: no initiative is named {folder_name!r}")


def capability_map(repo_root: Path) -> CapabilityMap:
    """The id map at ``repo_root`` (doctor Story 83.3). Raises ``StoreUnavailable`` when it is absent, does not parse,
    or holds a prefix row that names no initiative."""
    import yaml  # function-local: the other readers of this module need no YAML

    path = Path(repo_root) / _CAPABILITY_ID_MAP
    if not path.is_file():
        raise StoreUnavailable(f"no capability id map: {path}")
    loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
    try:
        data = yaml.load(_read_text(path), Loader=loader)  # noqa: S506 -- a safe loader, C or pure
    except yaml.YAMLError as exc:
        raise StoreUnavailable(f"{path}: {exc}") from exc
    rows = data.get("prefixes") if isinstance(data, dict) else None
    capabilities = data.get("capabilities") if isinstance(data, dict) else None
    if not isinstance(rows, list) or not isinstance(capabilities, list):
        raise StoreUnavailable(f"{path}: no `prefixes` and `capabilities` lists")
    prefixes = tuple(
        PrefixRow(
            prefix=str(row["prefix"]),
            spec=str(row["spec"]),
            space=str(row.get("space", "CAP")),
            initiative=_initiative_named(str(row["initiative"])),
            companions=str(row.get("companions", ".")),
            cited_by=tuple(str(name) for name in row.get("cited_by", ())),
            ledger_prefix=str(row.get("ledger_prefix", "")),
        )
        for row in rows
        if isinstance(row, dict) and row.get("prefix") and row.get("spec") and row.get("initiative")
    )
    headings = {
        str(row["id"]): str(row.get("handle", "")) for row in capabilities if isinstance(row, dict) and row.get("id")
    }
    return CapabilityMap(prefixes=prefixes, headings=MappingProxyType(headings))


def companion_folder(repo_root: Path, row: PrefixRow) -> Path:
    """Where the Spec of ``row`` keeps its companions: its initiative's folder, or the folder the table names in it
    (doctor Story 83.3). Raises ``StoreUnavailable`` as ``initiative_folder`` does."""
    folder = initiative_folder(repo_root, row.initiative)
    return folder if row.companions in ("", ".") else folder / row.companions


@dataclass(frozen=True)
class CapabilitySection:
    """One section of an initiative's capabilities companion (doctor Story 84.6): ``text`` is the first paragraph under
    the ``## <PREFIX>-CAP-<n>`` heading, the capability's former line text, and ``detail`` the lines after that
    paragraph, stripped and without blank lines, as ``Requirement.detail`` holds a line's indented sub-lines: the
    capability's ``verified:`` records, which move with it (operator ruling 2026-12-18 (dm))."""

    text: str
    detail: tuple[str, ...] = ()


def capability_sections(repo_root: Path, initiative: str) -> Mapping[str, CapabilitySection]:
    """Each section of ``initiative``'s capabilities companion by capability id (doctor Story 84.6): the first section
    of an id winning, and HTML comments and fenced code skipped; empty when the initiative has no companion. A heading
    is a level-two ``## <PREFIX>-CAP-<n>`` and nothing else. Raises ``StoreUnavailable`` as ``initiative_folder`` does,
    and when the companion cannot be read."""
    folder = initiative_folder(repo_root, initiative)
    slug = folder.name.removeprefix(_INITIATIVE_PREFIX)
    name = f"{_CAPABILITIES_COMPANION}-{slug}"
    path = folder / name / f"{name}.md"
    if not path.is_file():
        return MappingProxyType({})
    text = _read_text(path)
    _, start = _split(path, text)
    lines = _without_comments(text).split("\n")
    found: dict[str, CapabilitySection] = {}
    seen: set[str] = set()
    current: str | None = None  # the id whose section is read
    paragraph: list[str] = []  # the section's first paragraph
    detail: list[str] = []  # what follows it
    open_paragraph = False
    fence: str | None = None

    def close() -> None:
        if current is not None and paragraph:
            found[current] = CapabilitySection(" ".join(paragraph), tuple(detail))

    for index in range(start, len(lines)):
        line = lines[index].rstrip("\r")
        if fence is not None:
            closing = _FENCE_CLOSE.match(line)
            if closing and closing.group(1)[0] == fence[0] and len(closing.group(1)) >= len(fence):
                fence = None
            continue
        opened = _FENCE_OPEN.match(line)
        if opened:
            fence = opened.group(1)
            open_paragraph = False
            continue
        heading = _HEADING.match(line)
        if heading:
            close()
            current, paragraph, detail, open_paragraph = None, [], [], False
            ident = heading.group(2)
            if len(heading.group(1)) == 2 and _PREFIXED_CAPABILITY.match(ident) and ident not in seen:
                seen.add(ident)
                current = ident
            continue
        if current is None:
            continue
        if line.strip():
            if open_paragraph or not paragraph:
                paragraph.append(line.strip())
                open_paragraph = True
            else:
                detail.append(line.strip())
        else:
            open_paragraph = False
    close()
    return MappingProxyType(found)


def capability_companion(repo_root: Path, initiative: str) -> Mapping[str, str]:
    """A capability's former text by id, from ``initiative``'s capabilities companion (doctor Story 84.6): the first
    paragraph of each section ``capability_sections`` reads, its lines joined by one space; empty when the initiative
    has no companion. Raises ``StoreUnavailable`` as ``capability_sections`` does."""
    sections = capability_sections(repo_root, initiative)
    return MappingProxyType({ident: section.text for ident, section in sections.items()})
