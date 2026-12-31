"""The capability ledger's generator (Story 121.1; CUTOVR-CAP-9, CAPBLT-CAP-1; re-pointed to the v7 store by steward
Story 165.7, STEWRD-CAP-198).

Derives the rows of ``docs/foundry/capability-ledger.yaml`` from the live capabilities and keeps every decided field.
The inventory is ``extract.md`` and the shape is ``modes.md`` section *Schema v1*, both companions of the
capability-ledger Spec in the steward initiative; this module restates neither, it follows them:

* ``live_specs(root)`` reads the nine initiative tickets (``pyforge.core.planning_store``), parses each frontmatter as
  YAML (so ``status: ready   # note`` is ``ready``) and keeps status ``ready`` or ``in-progress``. Nothing archived is
  read: the v6 ``SPEC.md`` files the fold archived are history, not capabilities.
* ``requirement_ids(text)`` takes the requirement lines (``- <PREFIX>-CAP-<n>:``) of a ticket's ``## Requirements``;
  ``id_map(root)`` reads ``docs/foundry/capability-id-map.yaml``, which gives each prefixed id its Spec, number,
  handle, dated marker and the ledger id it was written with before the move (``ledger``). ``live_caps(root)`` joins
  the two: a row's id is the map's prefixed id, its ``path`` the ticket, its ``heading`` the handle normalised the way
  doctor's ``extract_caps`` normalises a heading. ``unmapped(root)`` names a requirement line the map lacks and a map
  row no live ticket holds.
* ``extract_caps(text)`` still reads the v6 heading forms (``**CAP-n — title**``, ``**CAP-n** — title``,
  ``**pap:CAP-n — title**``, ``### `daf:CAP-n` — title``) of an archived Spec, and ``cap_id(spec, n, prefix)`` the id
  rule of before the move: the ledger id an archived Story's FR/AD line names. ``marker(text)`` reads a status token.
* ``regenerate(root, ledger)`` rewrites the derived fields and keeps the decided ones, re-modes a row to ``retire``
  where its capability's marker reads retired, drops a row with no live capability, adds a missing row as
  ``rebuild``, ``planned``, ``defaulted: <today>``, and keeps ``cells:``. A row written before the move (its id the
  map's ``ledger``) is the row of its prefixed id: it keeps its decided fields and only its id is written anew.
  ``append(root, ledger)`` only adds missing rows, the same way. Both write deterministic YAML and leave the file
  byte-identical when nothing changed.

The functions take no flag: ``steward cutover plan`` (Story 121.2) reads the kill switch
``pyforge.steward.cutover_ledger_write`` before it calls either write mode. The written rules and ``check()`` are Story
121.6's module (``cutover_ledger_check.py``).
"""

from __future__ import annotations

import re
from collections.abc import Iterable, Iterator, Mapping
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Any

import yaml
from pyforge.core import planning_store
from pyforge.core.atomic_write import atomic_write_text
from pyforge.core.process import PosixProcess, ProcessError

__all__ = (
    "CUTOVER_PREFIXES",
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
    "CapHeading",
    "CutoverLedgerError",
    "LedgerReport",
    "LiveCap",
    "LiveSpec",
    "MapRow",
    "append",
    "cap_id",
    "extract_caps",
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
#: The capability id map (steward Story 164.4): each prefixed id's Spec, number, handle, marker and ledger id before
#: the move.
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
# The guild's initiative holds the four governance Specs; their rows keep the station they read before the move.
_GUILD = "guild"
_GOVERNANCE_STATION = "governance"
_STATION_PREFIX = "pyforge-"
# A ticket's requirement section, its end, and a requirement line: `- <PREFIX>-CAP-<n>:` (the form the fold writes).
_REQUIREMENTS_RE = re.compile(r"^##[ \t]+Requirements[ \t]*$")
_LEVEL_TWO_RE = re.compile(r"^##[ \t]")
_REQUIREMENT_RE = re.compile(r"^-[ \t]+(?P<id>(?P<prefix>[A-Z][A-Z0-9]*)-CAP-\d+):")

# extract.md § Id rule: the three cutover Specs carry a short prefix; `pap` only for a prefixed heading.
CUTOVER_PREFIXES: Mapping[str, str] = {
    "python-foundry-cutover": "fnd",
    "foundry-regenerate-not-fold": "fnr",
    "foundry-capability-ledger": "fcl",
}
_HEADING_PREFIX = "pap"
# extract.md § Heading forms: `daf` only for the heading form the unifying-strategy Spec writes `daf:CAP-1` in
# (steward Story 164.4, operator ruling 2026-12-10 (bn)).
_DAF_PREFIX = "daf"
_HEADING_PREFIXES = (_HEADING_PREFIX, _DAF_PREFIX)

# Report codes (CAPBLT-CAP-1): what the generator did to a row.
DEFAULTED_ROW = "defaulted-row"
ORPHAN_DROPPED = "orphan-dropped"
REMODED_BY_MARKER = "remoded-by-marker"

# extract.md § Heading forms. One `-` or `*` bullet after optional indentation, then the bold capability number:
# `**CAP-n — title**` / `**pap:CAP-n — title**` (title inside the bold) or `**CAP-n**` (title after the dash).
_HEADING_RE = re.compile(
    r"^[ \t]*(?:[-*][ \t]+)?\*\*(?:(?P<prefix>pap):)?CAP-(?P<n>\d+)"
    r"(?:[ \t]+[—–-][ \t]*(?P<title>.+?)\*\*(?P<tail>.*)|\*\*(?P<rest>.*))$"
)
# ``### `daf:CAP-n` — title``: a Markdown heading, the id in a code span, the title after the dash.
_DAF_HEADING_RE = re.compile(
    r"^###[ \t]+`(?P<prefix>daf):CAP-(?P<n>\d+)`[ \t]+[—–-][ \t]*(?P<title>.+?)(?P<tail>)[ \t]*(?P<rest>(?!x)x)?$"
)
_PLAIN_DASH_RE = re.compile(r"^[ \t]*[—–-][ \t]*(?P<title>.*)$")
_SECTION_RE = re.compile(r"^#{1,6}[ \t]")
_INTENT_RE = re.compile(r"^\s*[-*]?\s*\*\*intent:\*\*\s*(.+)$", re.IGNORECASE)
_SUCCESS_RE = re.compile(r"^\s*[-*]?\s*\*\*success:\*\*\s*(.+)$", re.IGNORECASE)

# modes.md § Marker tokens: the pinned forms, and the legacy retired form inside the bold title (CUTOVR-CAP-7).
_PINNED_RE = re.compile(r"\((?P<word>ready|shipped|retired) (?P<date>\d{4}-\d{2}-\d{2})(?!\d)")
_LEGACY_RETIRED_RE = re.compile(r"\bRETIRED (?P<date>\d{4}-\d{2}-\d{2})(?!\d)")
# Any other parenthesised status word on a heading line is unknown (Story 121.6's `unknown-marker`).
STATUS_WORDS: tuple[str, ...] = ("ready", "shipped", "retired", "minted", "unbuilt", "deleted", "never built")
_STATUS_PAREN_RE = re.compile(
    r"\(\s*(?:" + "|".join(re.escape(word) for word in STATUS_WORDS) + r")\b[^)]*\)?",
    re.IGNORECASE,
)
_PLAIN_TITLE_END_RE = re.compile(r"←|" + _STATUS_PAREN_RE.pattern, re.IGNORECASE)
_ID_NUMBER_RE = re.compile(r"CAP-(\d+)$")


class CutoverLedgerError(ValueError):
    """A Spec frontmatter or the ledger cannot be read as the generator needs it; nothing was written."""


@dataclass(frozen=True)
class CapHeading:
    """One capability heading of a Spec (extract.md § What is taken): never the Why or the body."""

    n: int
    prefix: str
    heading: str
    line: str
    tail: str
    intent: str
    success: str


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
    id and the ledger id it was written with before the move (``ledger``, empty where the map gives none)."""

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
    # extract.md § Heading forms: doctor's normalisation, byte for byte.
    return title.strip().rstrip(".").rstrip("*").strip()


def _plain_title(rest: str) -> str:
    dash = _PLAIN_DASH_RE.match(rest)
    if dash is None:
        return ""
    title = dash.group("title")
    end = _PLAIN_TITLE_END_RE.search(title)
    return _normalise(title[: end.start()] if end else title)


def _first(rx: re.Pattern[str], lines: Iterable[str]) -> str:
    for line in lines:
        hit = rx.match(line)
        if hit:
            return hit.group(1).strip()
    return ""


def extract_caps(text: str) -> tuple[CapHeading, ...]:
    """The capability headings of a Spec's text, in file order; the first heading of a number wins."""
    lines = text.splitlines()
    hits: list[tuple[int, re.Match[str]]] = []
    for idx, line in enumerate(lines):
        hit = _HEADING_RE.match(line) or _DAF_HEADING_RE.match(line)
        if hit:
            hits.append((idx, hit))
    caps: list[CapHeading] = []
    seen: set[tuple[str, int]] = set()
    for pos, (idx, hit) in enumerate(hits):
        prefix = hit.group("prefix") or ""
        n = int(hit.group("n"))
        end = hits[pos + 1][0] if pos + 1 < len(hits) else len(lines)
        block = lines[idx + 1 : end]
        for offset, line in enumerate(block):
            if _SECTION_RE.match(line):
                block = block[:offset]
                break
        if (prefix, n) in seen:
            continue
        seen.add((prefix, n))
        if hit.group("title") is not None:
            heading = _normalise(hit.group("title"))
            tail = hit.group("tail")
        else:
            heading = _plain_title(hit.group("rest"))
            tail = hit.group("rest")
        caps.append(
            CapHeading(
                n=n,
                prefix=prefix,
                heading=heading,
                line=lines[idx],
                tail=tail,
                intent=_first(_INTENT_RE, block),
                success=_first(_SUCCESS_RE, block),
            )
        )
    return tuple(caps)


def cap_id(spec: str, n: int, prefix: str = "") -> str:
    """extract.md § Id rule: ``fnd``/``fnr``/``fcl`` for the cutover Specs, ``pap`` only for a prefixed heading, else
    ``<spec>:CAP-n``."""
    if prefix not in ("", *_HEADING_PREFIXES):
        raise ValueError(f"no short prefix {prefix!r}: only a {_HEADING_PREFIX}: or {_DAF_PREFIX}: heading carries one")
    if spec in CUTOVER_PREFIXES:
        return f"{CUTOVER_PREFIXES[spec]}:CAP-{n}"
    if prefix:
        return f"{prefix}:CAP-{n}"
    return f"{spec}:CAP-{n}"


def marker(line: str) -> tuple[str, str] | None:
    """The status a heading line carries (modes.md § Marker tokens).

    ``('ready'|'shipped'|'retired', date)`` for a pinned form after the bold title (or the legacy ``RETIRED date``
    inside it); ``('unknown', text)`` for any other parenthesised status word; ``None`` when the line carries none.
    A pinned form anywhere on the line wins over an unknown one before it.
    """
    hit = _HEADING_RE.match(line)
    tail = line if hit is None else (hit.group("tail") if hit.group("title") is not None else hit.group("rest"))
    found: list[tuple[int, str, str]] = []
    pinned = _PINNED_RE.search(tail)
    if pinned:
        found.append((line.find(pinned.group(0)), pinned.group("word"), pinned.group("date")))
    legacy = _LEGACY_RETIRED_RE.search(line)
    if legacy:
        found.append((legacy.start(), "retired", legacy.group("date")))
    if found:
        _, word, when = min(found)
        return (word, when)
    unknown = _STATUS_PAREN_RE.search(tail)
    if unknown:
        return ("unknown", _parenthesised(tail, unknown.start()))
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
    from .capability_registries import overlay_id_map

    return overlay_id_map(root, rows)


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

    A capability keeps the first row of its prefixed id, else the first row of the ledger id the map gives it before
    the move (Story 165.7: a row keeps its Spec and its number, and only the written form of its id changes)."""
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
    from .capability_registries import flag_on, land_ledger_rows

    if flag_on():
        from .capability_registries import refresh_assembled_map

        added, dropped, remoded = land_ledger_rows(root, caps, day.isoformat())
        existing, _dropped_shared = _existing(data.get("capabilities") or [], caps)
        rows: list[dict[str, Any]] = []
        for row_id, cap in caps.items():
            held = existing.get(row_id) or _new_row(cap, day)
            row = {**held, **cap.derived()}
            _remode(row, cap)
            rows.append(row)
        changed = _write(root, path, old_text, data, rows, today=day, source_sha=source_sha)
        map_changed = refresh_assembled_map(root)
        return LedgerReport(
            changed=changed or map_changed or bool(added or dropped or remoded),
            added=tuple(added),
            dropped=tuple(dropped),
            remoded=tuple(remoded),
        )
    existing, dropped = _existing(data.get("capabilities") or [], caps)
    rows = []
    added = []
    remoded = []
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
    from .capability_registries import flag_on, mint_ledger_rows

    caps_now = live_caps(root)
    if flag_on():
        mint_ledger_rows(root, {cap.id: cap for cap in caps_now}, day.isoformat())
    rows = [dict(row) for row in data.get("capabilities") or []]
    held = {row["id"] for row in rows}
    caps = caps_now
    held |= {cap.id for cap in caps if cap.ledger in held}
    added = []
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
