"""The capability ledger's generator (Story 121.1; CUTOVR-CAP-9, CAPBLT-CAP-1; steward Story 165.7, STEWRD-CAP-198).

Derives the rows of ``docs/foundry/capability-ledger.yaml`` from the live capabilities and keeps every decided field.
The inventory is ``extract.md`` and the shape is ``modes.md`` section *Schema v1*, both companions of the
capability-ledger Spec in the steward initiative; this module restates neither, it follows them:

* ``live_specs(root)`` reads the nine initiative tickets (``pyforge.core.planning_store``), parses each frontmatter as
  YAML (so ``status: ready   # note`` is ``ready``) and keeps status ``ready`` or ``in-progress``.
* ``requirement_ids(text)`` takes the requirement lines (``- <PREFIX>-CAP-<n>:``) of a ticket's ``## Requirements``;
  ``id_map(root)`` reads ``docs/foundry/capability-id-map.yaml``, which gives each prefixed id its Spec, number,
  handle, dated marker and unprefixed ledger id (``ledger``). ``live_caps(root)`` joins the two: a row's id is the
  map's prefixed id, its ``path`` the ticket, its ``heading`` the handle normalised (``_normalise``).
  ``unmapped(root)`` names a requirement line the map lacks and a map row no live ticket holds.
* ``marker(text)`` reads a status token.
* ``regenerate(root, ledger)`` rewrites the derived fields and keeps the decided ones, re-modes a row to ``retire``
  where its capability's marker reads retired, drops a row with no live capability, adds a missing row as
  ``rebuild``, ``planned``, ``defaulted: <today>``, and keeps ``cells:``. A row written with its unprefixed id (the
  map's ``ledger``) is the row of its prefixed id: it keeps its decided fields and only its id is written anew.
  ``append(root, ledger)`` only adds missing rows, the same way. Both write deterministic YAML and leave the file
  byte-identical when nothing changed.

The functions take no flag: ``steward cutover plan`` (Story 121.2) reads the kill switch
``pyforge.steward.cutover_ledger_write`` before it calls either write mode. The written rules and ``check()`` are Story
121.6's module (``cutover_ledger_check.py``).
"""

from __future__ import annotations

import re
from collections.abc import Iterator, Mapping
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Any

import yaml
from pyforge.core import planning_store
from pyforge.core.atomic_write import atomic_write_text
from pyforge.core.process import PosixProcess, ProcessError

__all__ = (
    "DEFAULTED_ROW",
    "DEFAULT_LEDGER",
    "EXTRACT_PATH",
    "FROZEN_STATES",
    "GENERATED_BY",
    "HEADER_KEYS",
    "ID_MAP",
    "LIVE_STATUSES",
    "MODES",
    "ORPHAN_DROPPED",
    "REMODED_BY_MARKER",
    "ROW_KEYS",
    "SCHEMA",
    "STATES",
    "STATUS_WORDS",
    "CutoverLedgerError",
    "LedgerReport",
    "LiveCap",
    "LiveSpec",
    "MapRow",
    "append",
    "id_map",
    "live_caps",
    "live_specs",
    "marker",
    "regenerate",
    "requirement_ids",
    "unmapped",
)

SCHEMA = "pyforge.capability-ledger/v1"
GENERATED_BY = "pyforge steward cutover plan"
DEFAULT_LEDGER = Path("docs/foundry/capability-ledger.yaml")
#: The extract's companion, beside the capability-ledger Spec's other companions in the steward initiative (the folder
#: the id map's prefix table gives that Spec).
EXTRACT_PATH = (
    planning_store.initiative_dir(Path(), "steward") / "foundry-capability-ledger" / "extract.md"
).as_posix()
#: The capability id map: each prefixed id's Spec, number, handle, marker and unprefixed ledger id.
ID_MAP = Path("docs/foundry/capability-id-map.yaml")
MODES: tuple[str, ...] = ("rebuild", "retire", "A-only", "B-only", "pending")
STATES: tuple[str, ...] = ("planned", "rebuilding", "verified-in-foundry", "cut")
FROZEN_STATES: tuple[str, ...] = ("rebuilding",)

# modes.md § Schema v1: the header, the row and the cell keys, in this order.
HEADER_KEYS: tuple[str, ...] = (
    "schema",
    "generated_by",
    "updated",
    "source_sha",
    "extract",
    "modes",
    "states",
    "frozen_states",
    "capabilities",
    "cells",
)
ROW_KEYS: tuple[str, ...] = (
    "id",
    "spec",
    "station",
    "heading",
    "path",
    "mode",
    "expiry",
    "state",
    "launch",
    "depends_on",
    "frozen_paths",
    "case_id",
    "pending_on",
    "defaulted",
    "note",
)
DERIVED_KEYS: tuple[str, ...] = ("id", "spec", "station", "heading", "path")
CELL_KEYS: tuple[str, ...] = ("id", "path", "mode", "expiry", "note")
# Decided keys bound to a mode other than retire, or to a state: a row the marker re-modes to retire loses them.
_NOT_RETIRE_KEYS: tuple[str, ...] = ("expiry", "state", "pending_on", "frozen_paths", "case_id")
# Written as double-quoted strings (an unquoted 44.10 would read back as the number 44.1, a bare date as a date).
_QUOTED_KEYS: frozenset[str] = frozenset({"updated", "source_sha", "expiry", "defaulted"})

# extract.md § Scope (Story 165.7): the initiative tickets whose status is one of these.
LIVE_STATUSES: frozenset[str] = frozenset({"ready", "in-progress"})
# The guild's initiative holds the four governance Specs; the station their rows read is `governance`.
_GUILD = "guild"
_GOVERNANCE_STATION = "governance"
_STATION_PREFIX = "pyforge-"
# A ticket's requirement section, its end, and a requirement line: `- <PREFIX>-CAP-<n>:`.
_REQUIREMENTS_RE = re.compile(r"^##[ \t]+Requirements[ \t]*$")
_LEVEL_TWO_RE = re.compile(r"^##[ \t]")
_REQUIREMENT_RE = re.compile(r"^-[ \t]+(?P<id>(?P<prefix>[A-Z][A-Z0-9]*)-CAP-\d+):")

# Report codes (CAPBLT-CAP-1): what the generator did to a row.
DEFAULTED_ROW = "defaulted-row"
ORPHAN_DROPPED = "orphan-dropped"
REMODED_BY_MARKER = "remoded-by-marker"

# modes.md § Marker tokens: the pinned forms, and the bare retired form (CUTOVR-CAP-7).
_PINNED_RE = re.compile(r"\((?P<word>ready|shipped|retired) (?P<date>\d{4}-\d{2}-\d{2})(?!\d)")
_LEGACY_RETIRED_RE = re.compile(r"\bRETIRED (?P<date>\d{4}-\d{2}-\d{2})(?!\d)")
# Any other parenthesised status word in a marker is unknown (Story 121.6's `unknown-marker`).
STATUS_WORDS: tuple[str, ...] = ("ready", "shipped", "retired", "minted", "unbuilt", "deleted", "never built")
_STATUS_PAREN_RE = re.compile(
    r"\(\s*(?:" + "|".join(re.escape(word) for word in STATUS_WORDS) + r")\b[^)]*\)?",
    re.IGNORECASE,
)
_ID_NUMBER_RE = re.compile(r"CAP-(\d+)$")


class CutoverLedgerError(ValueError):
    """A Spec frontmatter or the ledger cannot be read as the generator needs it; nothing was written."""


@dataclass(frozen=True)
class LiveSpec:
    """A live initiative ticket: its repository-relative path, its slug (``pyforge-<station>`` or ``pyforge-guild``),
    the station its rows read (``pyforge-<station>``, or ``governance`` for the guild's), its status and its text."""

    path: str
    slug: str
    station: str
    status: str
    text: str


@dataclass(frozen=True)
class LiveCap:
    """A live capability: the derived fields of its ledger row, the marker the map carries for it, the prefix of its
    id and its unprefixed ledger id (``ledger``, empty where the map gives none)."""

    id: str
    spec: str
    station: str
    heading: str
    path: str
    n: int
    prefix: str
    marker: tuple[str, str] | None
    ledger: str = ""

    def derived(self) -> dict[str, Any]:
        return {"id": self.id, "spec": self.spec, "station": self.station, "heading": self.heading, "path": self.path}


@dataclass(frozen=True)
class MapRow:
    """One row of the capability id map, as the extract reads it."""

    id: str
    spec: str
    n: int
    initiative: str
    ledger: str
    handle: str
    marker: str


@dataclass(frozen=True)
class LedgerReport:
    """What a write mode did. ``dropped`` holds the rows with no live capability of their own: orphans, and the second
    and later row of a repeated id."""

    changed: bool
    added: tuple[str, ...] = ()
    dropped: tuple[str, ...] = ()
    remoded: tuple[str, ...] = ()

    @property
    def events(self) -> tuple[tuple[str, str], ...]:
        return (
            tuple((DEFAULTED_ROW, row_id) for row_id in self.added)
            + tuple((ORPHAN_DROPPED, row_id) for row_id in self.dropped)
            + tuple((REMODED_BY_MARKER, row_id) for row_id in self.remoded)
        )

    def as_dict(self) -> dict[str, Any]:
        return {
            "changed": self.changed,
            "added": list(self.added),
            "dropped": list(self.dropped),
            "remoded": list(self.remoded),
        }


# ---------------------------------------------------------------------------
# The extract
# ---------------------------------------------------------------------------


def _normalise(title: str) -> str:
    return title.strip().rstrip(".").rstrip("*").strip()


def marker(text: str) -> tuple[str, str] | None:
    """The status a capability's marker carries (modes.md § Marker tokens).

    ``('ready'|'shipped'|'retired', date)`` for a pinned form (or the bare ``RETIRED date``); ``('unknown', text)`` for
    any other parenthesised status word; ``None`` when the text carries none. A pinned form anywhere wins over an
    unknown one before it.
    """
    found: list[tuple[int, str, str]] = []
    pinned = _PINNED_RE.search(text)
    if pinned:
        found.append((pinned.start(), pinned.group("word"), pinned.group("date")))
    legacy = _LEGACY_RETIRED_RE.search(text)
    if legacy:
        found.append((legacy.start(), "retired", legacy.group("date")))
    if found:
        _, word, when = min(found)
        return (word, when)
    unknown = _STATUS_PAREN_RE.search(text)
    if unknown:
        return ("unknown", _parenthesised(text, unknown.start()))
    return None


def _parenthesised(text: str, start: int) -> str:
    """The parenthesised group opening at ``text[start]``, nested groups included; to the end when it never closes."""
    depth = 0
    for idx in range(start, len(text)):
        if text[idx] == "(":
            depth += 1
        elif text[idx] == ")":
            depth -= 1
            if depth == 0:
                return text[start : idx + 1]
    return text[start:].strip()


def _frontmatter(text: str, rel: str) -> dict[str, Any]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    for idx in range(1, len(lines)):
        if lines[idx].rstrip() == "---":
            block = "\n".join(lines[1:idx])
            break
    else:
        return {}
    try:
        meta = yaml.safe_load(block)
    except yaml.YAMLError as exc:
        raise CutoverLedgerError(f"{rel}: frontmatter is not YAML ({exc})") from exc
    return meta if isinstance(meta, dict) else {}


def _ticket(root: Path, initiative: str) -> Path:
    folder = planning_store.initiative_dir(root, initiative)
    return folder / f"{folder.name}.md"


def _station_label(initiative: str) -> str:
    return _GOVERNANCE_STATION if initiative == _GUILD else f"{_STATION_PREFIX}{initiative}"


def live_specs(root: Path) -> tuple[LiveSpec, ...]:
    """The live initiative tickets under ``root`` (extract.md § Scope), in the order ``planning_store.initiatives``
    gives: each whose ticket exists and reads status ``ready`` or ``in-progress``."""
    found: list[LiveSpec] = []
    for initiative in planning_store.initiatives():
        path = _ticket(root, initiative)
        if not path.is_file():
            continue
        rel = path.relative_to(root).as_posix()
        text = path.read_text(encoding="utf-8")
        status = _frontmatter(text, rel).get("status")
        if not isinstance(status, str) or status.strip() not in LIVE_STATUSES:
            continue
        found.append(
            LiveSpec(
                path=rel,
                slug=path.parent.name.removeprefix("initiative-"),
                station=_station_label(initiative),
                status=status.strip(),
                text=text,
            )
        )
    return tuple(found)


def requirement_lines(text: str) -> Iterator[str]:
    """The lines a ticket holds under ``## Requirements``, up to its next level-two heading, in file order."""
    inside = False
    for line in text.splitlines():
        if _LEVEL_TWO_RE.match(line):
            inside = _REQUIREMENTS_RE.match(line) is not None
        elif inside:
            yield line


def requirement_ids(text: str) -> tuple[str, ...]:
    """The ids of a ticket's requirement lines (``- <PREFIX>-CAP-<n>:`` under ``## Requirements``), in file order;
    an id written twice is given once."""
    hits = (_REQUIREMENT_RE.match(line) for line in requirement_lines(text))
    return tuple(dict.fromkeys(hit.group("id") for hit in hits if hit))


def id_map(root: Path) -> dict[str, MapRow]:
    """The capability id map under ``root`` by prefixed id; the first row of an id wins. A map that is missing, not
    YAML or not rows with an id and a number is a :class:`CutoverLedgerError`."""
    path = root / ID_MAP
    if not path.is_file():
        raise CutoverLedgerError(f"{ID_MAP}: no capability id map to join the requirement lines to")
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        raise CutoverLedgerError(f"{ID_MAP}: not YAML ({exc})") from exc
    items = data.get("capabilities") if isinstance(data, dict) else None
    if not isinstance(items, list):
        raise CutoverLedgerError(f"{ID_MAP}: capabilities is not a list")
    rows: dict[str, MapRow] = {}
    for item in items:
        if not isinstance(item, dict) or not isinstance(item.get("id"), str) or not item["id"]:
            raise CutoverLedgerError(f"{ID_MAP}: a row has no id")
        number = str(item.get("n", ""))
        if not number.isdigit():
            raise CutoverLedgerError(f"{ID_MAP}: {item['id']}: n {item.get('n')!r} is not a number")
        rows.setdefault(
            item["id"],
            MapRow(
                id=item["id"],
                spec=str(item.get("spec") or ""),
                n=int(number),
                initiative=str(item.get("initiative") or ""),
                ledger=str(item.get("ledger") or ""),
                handle=str(item.get("handle") or ""),
                marker=str(item.get("marker") or ""),
            ),
        )
    return rows


def _held(root: Path) -> list[tuple[LiveSpec, str]]:
    return [(ticket, req) for ticket in live_specs(root) for req in requirement_ids(ticket.text)]


def live_caps(root: Path) -> tuple[LiveCap, ...]:
    """Every live capability under ``root``: each requirement line of a live ticket that the id map holds, ordered by
    ticket, prefix and number; the first holder of an id wins."""
    table = id_map(root)
    caps: dict[str, LiveCap] = {}
    for ticket, req in _held(root):
        row = table.get(req)
        if row is None or req in caps:
            continue
        caps[req] = LiveCap(
            id=req,
            spec=row.spec,
            station=ticket.station,
            heading=_normalise(row.handle),
            path=ticket.path,
            n=row.n,
            prefix=req.rsplit("-CAP-", 1)[0],
            marker=marker(row.marker),
            ledger=row.ledger,
        )
    return tuple(sorted(caps.values(), key=lambda cap: (cap.path, cap.prefix, cap.n, cap.id)))


def unmapped(root: Path) -> tuple[tuple[str, str], ...]:
    """``(id, why)`` for each requirement line of a live ticket the id map lacks, then each map row no live ticket
    holds as a requirement line; the check reports each."""
    table = id_map(root)
    held = _held(root)
    out: list[tuple[str, str]] = []
    seen: set[str] = set()
    for ticket, req in held:
        if req not in table and req not in seen:
            seen.add(req)
            name = ticket.path.rsplit("/", 1)[-1]
            out.append((req, f"a requirement line of {name} the capability id map lacks"))
    holders = {req for _, req in held}
    for row_id in table:
        if row_id not in holders:
            out.append((row_id, "a capability id map row no live initiative ticket holds as a requirement line"))
    return tuple(out)


# ---------------------------------------------------------------------------
# The ledger file
# ---------------------------------------------------------------------------


class _Quoted(str):
    pass


class _Flow(list[str]):
    pass


class _Dumper(yaml.SafeDumper):
    """Block style with indented sequences, quoted scalars where the schema asks for strings."""

    def increase_indent(self, flow: bool = False, indentless: bool = False) -> None:
        super().increase_indent(flow, False)


def _represent_quoted(dumper: yaml.SafeDumper, value: _Quoted) -> yaml.ScalarNode:
    return dumper.represent_scalar("tag:yaml.org,2002:str", str(value), style='"')


def _represent_flow(dumper: yaml.SafeDumper, value: _Flow) -> yaml.SequenceNode:
    return dumper.represent_sequence("tag:yaml.org,2002:seq", list(value), flow_style=True)


_Dumper.add_representer(_Quoted, _represent_quoted)
_Dumper.add_representer(_Flow, _represent_flow)


def _as_text(value: Any) -> str:
    return value.isoformat() if isinstance(value, date) else str(value)


def _ordered(item: Mapping[str, Any], keys: tuple[str, ...]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for key in (*keys, *sorted(k for k in item if k not in keys)):
        if key not in item or item[key] is None:
            continue
        value = item[key]
        out[key] = _Quoted(_as_text(value)) if key in _QUOTED_KEYS else value
    return out


def _row_sort_key(row: Mapping[str, Any]) -> tuple[str, str, int, str]:
    row_id = str(row.get("id", ""))
    number = _ID_NUMBER_RE.search(row_id)
    prefix = row_id.rsplit("-CAP-", 1)[0] if "-CAP-" in row_id else ""
    return (str(row.get("path", "")), prefix, int(number.group(1)) if number else -1, row_id)


def _comment_block(text: str | None) -> str:
    if not text:
        return ""
    kept: list[str] = []
    for line in text.splitlines(keepends=True):
        if not line.startswith("#"):
            break
        kept.append(line if line.endswith("\n") else line + "\n")
    return "".join(kept)


def _render(
    comments: str,
    rows: list[dict[str, Any]],
    cells: list[dict[str, Any]],
    *,
    updated: str,
    source_sha: str,
) -> str:
    doc = {
        "schema": SCHEMA,
        "generated_by": GENERATED_BY,
        "updated": updated,
        "source_sha": source_sha,
        "extract": EXTRACT_PATH,
        "modes": _Flow(MODES),
        "states": _Flow(STATES),
        "frozen_states": _Flow(FROZEN_STATES),
        "capabilities": [_ordered(row, ROW_KEYS) for row in sorted(rows, key=_row_sort_key)],
        "cells": [_ordered(cell, CELL_KEYS) for cell in cells],
    }
    body = yaml.dump(
        _ordered(doc, HEADER_KEYS),
        Dumper=_Dumper,
        sort_keys=False,
        allow_unicode=True,
        default_flow_style=False,
        width=1_000_000,
    )
    return comments + body


def _load(ledger: Path) -> tuple[str | None, dict[str, Any]]:
    if not ledger.is_file():
        return None, {}
    text = ledger.read_text(encoding="utf-8")
    try:
        data = yaml.safe_load(text)
    except yaml.YAMLError as exc:
        raise CutoverLedgerError(f"{ledger}: not YAML ({exc})") from exc
    if data is None:
        data = {}
    if not isinstance(data, dict):
        raise CutoverLedgerError(f"{ledger}: the ledger is not a mapping")
    for key in ("capabilities", "cells"):
        items = data.get(key) or []
        if not isinstance(items, list) or not all(isinstance(item, dict) for item in items):
            raise CutoverLedgerError(f"{ledger}: {key} is not a list of mappings")
        data[key] = items
    for row in data["capabilities"]:
        if not isinstance(row.get("id"), str) or not row["id"]:
            raise CutoverLedgerError(f"{ledger}: a capabilities row has no id")
    return text, data


def _head_sha(root: Path) -> str:
    """The HEAD the Specs were read at, or ``""`` where ``root`` is not a git checkout."""
    try:
        result = PosixProcess().run(["git", "-C", str(root), "rev-parse", "HEAD"], cwd=root)
    except ProcessError:
        return ""
    return result.stdout.strip() if result.returncode == 0 else ""


def _new_row(cap: LiveCap, today: date) -> dict[str, Any]:
    return {**cap.derived(), "mode": "rebuild", "state": "planned", "defaulted": today.isoformat()}


def _remode(row: dict[str, Any], cap: LiveCap) -> bool:
    if cap.marker is None or cap.marker[0] != "retired" or row.get("mode") == "retire":
        return False
    row["mode"] = "retire"
    for key in _NOT_RETIRE_KEYS:
        row.pop(key, None)
    return True


def _write(
    root: Path,
    ledger: Path,
    old_text: str | None,
    data: Mapping[str, Any],
    rows: list[dict[str, Any]],
    *,
    today: date | None,
    source_sha: str | None,
) -> bool:
    comments = _comment_block(old_text)
    cells = [dict(cell) for cell in data.get("cells") or []]
    if old_text is not None:
        same = _render(
            comments,
            rows,
            cells,
            updated=_as_text(data.get("updated", "")),
            source_sha=_as_text(data.get("source_sha", "")),
        )
        if same == old_text:
            return False
    text = _render(
        comments,
        rows,
        cells,
        updated=(today or date.today()).isoformat(),
        source_sha=_head_sha(root) if source_sha is None else source_sha,
    )
    ledger.parent.mkdir(parents=True, exist_ok=True)
    atomic_write_text(ledger, text)
    return True


def _existing(rows: list[dict[str, Any]], caps: Mapping[str, LiveCap]) -> tuple[dict[str, dict[str, Any]], list[str]]:
    """The ledger row each live capability keeps, by its prefixed id, and the ids of the rows none keeps.

    A capability keeps the first row of its prefixed id, else the first row of its unprefixed ledger id (Story 165.7:
    a row keeps its Spec and its number, and only the written form of its id changes)."""
    first: dict[str, int] = {}
    for idx, row in enumerate(rows):
        first.setdefault(row["id"], idx)
    used: set[int] = set()
    kept: dict[str, dict[str, Any]] = {}
    for cap_id_, cap in caps.items():
        at = first.get(cap_id_)
        if at is None and cap.ledger:
            at = first.get(cap.ledger)
        if at is not None and at not in used:
            used.add(at)
            kept[cap_id_] = {**rows[at], "id": cap_id_}
    return kept, [row["id"] for idx, row in enumerate(rows) if idx not in used]


def _resolve(root: Path, ledger: Path) -> Path:
    return ledger if ledger.is_absolute() else root / ledger


def regenerate(
    root: Path,
    ledger: Path = DEFAULT_LEDGER,
    *,
    today: date | None = None,
    source_sha: str | None = None,
) -> LedgerReport:
    """Rewrite the ledger from the live Specs under ``root`` (CUTOVR-CAP-9).

    Derived fields come from the Specs; decided fields are kept. A row whose Spec marker reads retired becomes
    ``retire`` (``remoded-by-marker``), a row with no live capability leaves (``orphan-dropped``), a missing row joins
    as ``rebuild``/``planned``/``defaulted`` (``defaulted-row``), and ``cells:`` stays as it is.
    """
    path = _resolve(root, ledger)
    old_text, data = _load(path)
    day = today or date.today()
    caps = {cap.id: cap for cap in live_caps(root)}
    existing, dropped = _existing(data.get("capabilities") or [], caps)
    rows: list[dict[str, Any]] = []
    added: list[str] = []
    remoded: list[str] = []
    for row_id, cap in caps.items():
        if row_id in existing:
            row = {**existing[row_id], **cap.derived()}
        else:
            row = _new_row(cap, day)
            added.append(row_id)
        if _remode(row, cap):
            remoded.append(row_id)
        rows.append(row)
    changed = _write(root, path, old_text, data, rows, today=day, source_sha=source_sha)
    return LedgerReport(changed=changed, added=tuple(added), dropped=tuple(dropped), remoded=tuple(remoded))


def append(
    root: Path,
    ledger: Path = DEFAULT_LEDGER,
    *,
    today: date | None = None,
    source_sha: str | None = None,
) -> LedgerReport:
    """Add the ledger rows the live Specs under ``root`` have and the ledger lacks; no other row changes.

    A new row joins as ``regenerate`` adds one; with nothing to add the file is not written.
    """
    path = _resolve(root, ledger)
    old_text, data = _load(path)
    day = today or date.today()
    rows = [dict(row) for row in data.get("capabilities") or []]
    held = {row["id"] for row in rows}
    caps = live_caps(root)
    held |= {cap.id for cap in caps if cap.ledger in held}
    added: list[str] = []
    remoded: list[str] = []
    for cap in caps:
        if cap.id in held:
            continue
        row = _new_row(cap, day)
        if _remode(row, cap):
            remoded.append(cap.id)
        rows.append(row)
        added.append(cap.id)
    if not added:
        return LedgerReport(changed=False)
    changed = _write(root, path, old_text, data, rows, today=day, source_sha=source_sha)
    return LedgerReport(changed=changed, added=tuple(added), remoded=tuple(remoded))
