"""The capability ledger's check (Story 121.6; CAPBLT-CAP-1 and CAPBLT-CAP-2; steward Story 165.7, STEWRD-CAP-198).

``check(root, ledger)`` judges ``docs/foundry/capability-ledger.yaml`` against the live capabilities and the written
rules of ``modes.md`` (the capability-ledger Spec's companion in the steward initiative: section *Schema v1*,
*Expiry*, *Marker tokens* and *The rules of 2026-11-10*) and writes nothing. It returns ``.findings``, each of which refuses the ledger, and
``.warnings``, each reported and never refused; every one is a ``(code, id, message)`` triple. The inventory is the
generator's (``cutover_ledger.live_caps``, Story 121.1), so the generator and the check read one extract.

* A capability's covering Stories are the entries of the ticket tree, of any initiative, whose ``covers`` names it or a
  requirement whose line names it after its arrow, each with the status the tree gives it (``covering_stories``).
* ``rebuild-never-built`` is ruling 3 as ``modes.md`` rule 7 writes it: a ``rebuild`` row whose marker reads
  ``(ready`` and none of whose covering Stories reads ``done``. The message names how the second addendum settles the
  row.
* ``stale-ready-marker`` (steward Story 179.1, STEWRD-REQ-87) is a live capability whose id-map marker reads
  ``(ready`` while each of its covering Stories reads ``done``; a capability with none is not reported, nor is one
  whose marker says ``not met`` or ``operator act open``. ``why_not_shipped`` is the rule, and
  ``scripts/capability_id_map.py --ship`` moves a marker by the same function.
* A row's id is the map's prefixed id: a row written with its unprefixed ledger id is ``unprefixed-id``, a
  requirement line the map lacks and a map row no ticket holds are ``unmapped-capability``, and a row whose ``path``
  is not the ticket that holds its capability is ``path-drift``.
* An expiry is judged by its form only (``"<station>:<E>.<S>"``, ``"YYYY-MM-DD"`` or ``"flip"``): dates and Story keys
  are doctor's clock (``DOCTOR-CAP-95``). A ``flip`` expiry lapses when
  ``pyforge.core.cutover_root.root_of_record()`` answers ``foundry``.
* Case ids are the first column of ``case-list.md`` (the regenerate-not-fold Spec's companion), read with the rule
  doctor's ``capability-ledger`` source uses.

The module imports no other station; ``steward cutover plan --check`` (Story 121.2) is its caller.
"""

from __future__ import annotations

import re
import tomllib
from collections import Counter
from collections.abc import Iterator, Mapping, Sequence
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Any

import yaml
from pyforge.core import planning_store, ticket_tree
from pyforge.core.cutover_root import root_of_record
from pyforge.core.roster import STATIONS

from .cutover_ledger import (
    DEFAULT_LEDGER,
    EXTRACT_PATH,
    FROZEN_STATES,
    GENERATED_BY,
    HEADER_KEYS,
    MODES,
    SCHEMA,
    STATES,
    CutoverLedgerError,
    LiveCap,
    MapRow,
    id_map,
    live_caps,
    marker,
    requirement_lines,
    unmapped,
)

# Each finding refuses the ledger; each warning is reported every run and refuses nothing.
FINDING_CODES: tuple[str, ...] = (
    "rebuild-never-built",
    "stale-ready-marker",
    "unclassified",
    "orphan-row",
    "heading-drift",
    "duplicate-cap-id",
    "bad-header",
    "bad-mode",
    "bad-state",
    "a-only-without-expiry",
    "bad-expiry-form",
    "flip-expiry-lapsed",
    "rebuild-without-state",
    "verified-without-case",
    "unknown-case",
    "rebuilding-without-frozen-paths",
    "unresolved-dependency",
    "dependency-cycle",
    "launch-not-rebuild",
    "pending-without-question",
    "retire-without-marker",
    "marker-contradicts-mode",
    "unknown-marker",
    "cell-without-expiry",
    "unprefixed-id",
    "unmapped-capability",
    "path-drift",
)
WARNING_CODES: tuple[str, ...] = (
    "mode-pending",
    "defaulted-row",
    "no-marker",
)

__all__ = (
    "CASE_LIST",
    "FINDING_CODES",
    "FLIP",
    "WARNING_CODES",
    "CheckReport",
    "Issue",
    "case_ids",
    "check",
    "covering_stories",
    "expiry_form_problem",
    "why_not_shipped",
)

Issue = tuple[str, str, str]

#: The case list, a companion of the regenerate-not-fold Spec in the steward initiative (relative to a checkout root).
CASE_LIST = planning_store.initiative_dir(Path(), "steward") / "foundry-regenerate-not-fold" / "case-list.md"
FLIP = "flip"
_FOUNDRY = "foundry"
_HEADER_ID = "header"
_TICKETS = "tickets"
_BREAKDOWN = "tickets.toml"
_DONE = "done"
_LIVE_STORY = frozenset({"blocked", "backlog", "planned"})
_RETIRED = "retired"
_READY = "ready"
_UNKNOWN = "unknown"

# modes.md § Header: the values every v1 header carries.
_HEADER_VALUES: Mapping[str, Any] = {
    "schema": SCHEMA,
    "generated_by": GENERATED_BY,
    "extract": EXTRACT_PATH,
    "modes": list(MODES),
    "states": list(STATES),
    "frozen_states": list(FROZEN_STATES),
}

# Doctor's first-column rule for case-list.md (its capability-ledger source).
_CASE_ID_RE = re.compile(r"^\|\s*(k-[a-z0-9-]+)\s*\|", re.MULTILINE)

# modes.md § Expiry: the three forms; the station is the short key.
_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
_STORY_EXPIRY_RE = re.compile(r"^(?P<station>[a-z]+):\d+\.\d+$")

# What a ready marker says when a clause of the success, or an act of the operator, is still open (chain standard § 4).
_STILL_OPEN_RE = re.compile(r"\b(?:not met|operator act open)\b", re.IGNORECASE)
_NO_TICKET = "no ticket"
# A requirement line and what follows its last arrow, `- STEWRD-REQ-45 (FR-45): ... ← STEWRD-CAP-172`; doctor's
# chain-completeness reads the same trace (`_traced_capabilities`), every capability id after that arrow.
_TRACE_RE = re.compile(r"^-[ \t]+(?P<id>[A-Z][A-Z0-9]*-REQ-\d+)\b.*(?:←|<-)(?P<trace>.*)$")
_CAPABILITY_RE = re.compile(r"\b[A-Z][A-Z0-9]*-CAP-\d+\b")


@dataclass(frozen=True)
class CheckReport:
    """What ``check`` found: findings refuse the ledger, warnings never do."""

    findings: tuple[Issue, ...] = ()
    warnings: tuple[Issue, ...] = ()

    @property
    def ok(self) -> bool:
        return not self.findings


class _Out:
    def __init__(self) -> None:
        self.findings: list[Issue] = []
        self.warnings: list[Issue] = []

    def find(self, code: str, item: str, message: str) -> None:
        self.findings.append((code, item, message))

    def warn(self, code: str, item: str, message: str) -> None:
        self.warnings.append((code, item, message))

    def report(self) -> CheckReport:
        return CheckReport(findings=tuple(sorted(self.findings)), warnings=tuple(sorted(self.warnings)))


# ---------------------------------------------------------------------------
# Inputs
# ---------------------------------------------------------------------------


def case_ids(root: Path) -> frozenset[str]:
    """The case-list ids under ``root``: the first column of ``case-list.md``; empty when the file is absent."""
    path = root / CASE_LIST
    if not path.is_file():
        return frozenset()
    return frozenset(_CASE_ID_RE.findall(path.read_text(encoding="utf-8", errors="replace")))


def _load(path: Path) -> dict[str, Any]:
    if not path.is_file():
        raise CutoverLedgerError(f"{path}: no capability ledger to check")
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        raise CutoverLedgerError(f"{path}: not YAML ({exc})") from exc
    if not isinstance(data, dict):
        raise CutoverLedgerError(f"{path}: the ledger is not a mapping")
    return data


def _read_toml(path: Path) -> dict[str, Any]:
    try:
        return tomllib.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
    except tomllib.TOMLDecodeError as exc:
        raise CutoverLedgerError(f"{path}: not TOML ({exc})") from exc


def _covers(folder: Path) -> dict[str, list[str]]:
    """Each capability an entry's ``covers`` names, mapped to the citing references (``<epic id>.<entry id>``)."""
    cites: dict[str, list[str]] = {}
    for epic in _read_toml(folder / _TICKETS / _BREAKDOWN).get("epic", []):
        slug, epic_id = epic.get("slug"), epic.get("id")
        if not isinstance(slug, str) or epic_id is None:
            continue
        for entry in _read_toml(folder / _TICKETS / slug / _TICKETS / _BREAKDOWN).get("entry", []):
            ref = f"{epic_id}.{entry.get('id')}"
            for cap in entry.get("covers") or []:
                keys = cites.setdefault(str(cap), [])
                if ref not in keys:
                    keys.append(ref)
    return cites


def _traces(folder: Path) -> Iterator[tuple[str, list[str]]]:
    """Each requirement of the initiative ticket with the capabilities its line names after its arrow."""
    path = folder / f"{folder.name}.md"
    text = path.read_text(encoding="utf-8") if path.is_file() else ""
    for line in requirement_lines(text):
        hit = _TRACE_RE.match(line)
        if hit:
            yield hit.group("id"), _CAPABILITY_RE.findall(hit.group("trace"))


def _ticket_rows(root: Path, initiative: str) -> list[ticket_tree.TicketRow]:
    try:
        return ticket_tree.read_statuses(root, initiative)
    except ticket_tree.TicketTreeError as exc:
        name = planning_store.initiative_dir(root, initiative).name
        raise CutoverLedgerError(f"{name}: the ticket tree cannot be read ({exc})") from exc


def covering_stories(root: Path) -> dict[str, tuple[tuple[str, str], ...]]:
    """Each id the ``covers`` of an entry of the live ticket tree names, a capability's or a requirement's, mapped to
    its covering Stories: a ``(reference, status)`` for each, the reference ``<initiative> <epic id>.<entry id>`` and
    the status the ticket tree gives that reference. A Story that covers a requirement covers each capability the
    requirement's line names after its arrow too. An entry of any initiative counts, since a Story of one station may
    build part of another's capability. Three covers are not read: one a story file alone holds, one of an entry at
    initiative level, and one in an epic folder the initiative's ``tickets.toml`` does not list."""
    found: dict[str, list[tuple[str, str]]] = {}
    traces: list[tuple[str, list[str]]] = []
    for initiative in planning_store.initiatives():
        folder = planning_store.initiative_dir(root, initiative)
        if not folder.is_dir():
            continue
        covers = _covers(folder)
        statuses = {row.ref: row.status for row in _ticket_rows(root, initiative)}
        for cap, refs in covers.items():
            held = found.setdefault(cap, [])
            held.extend((f"{initiative} {ref}", statuses.get(ref, _NO_TICKET)) for ref in refs)
        traces.extend(_traces(folder))
    for requirement, caps in traces:
        for story in found.get(requirement, ()):
            for cap in caps:
                held = found.setdefault(cap, [])
                if story not in held:
                    held.append(story)
    return {cap: tuple(stories) for cap, stories in found.items()}


def why_not_shipped(marker_text: str, stories: Sequence[tuple[str, str]]) -> str | None:
    """Why a capability's id-map marker does not move from ``ready`` to ``shipped``, or ``None`` when it does.

    ``stories`` are its covering Stories (``covering_stories``). This is the one rule of the ``stale-ready-marker``
    finding, which reports a marker this gives ``None`` for, and of ``scripts/capability_id_map.py --ship``, which
    moves one and refuses any other with the reason given here."""
    read = marker(marker_text)
    if read is None:
        return "its row carries no marker"
    if read[0] != _READY:
        return f"its marker reads {read[0]}, not ready: {marker_text}"
    said = _STILL_OPEN_RE.search(marker_text)
    if said:
        return f"its marker says {said.group(0)}: {marker_text}"
    if not stories:
        return "no Story of the live ticket tree covers it"
    left = [f"{story} ({status})" for story, status in stories if status != _DONE]
    return f"covering Story not done: {', '.join(left)}" if left else None


# ---------------------------------------------------------------------------
# The rules
# ---------------------------------------------------------------------------


def expiry_form_problem(value: Any) -> str | None:
    """Why an expiry is not one of modes.md § Expiry's three quoted forms, or ``None`` when it is one of them."""
    if not isinstance(value, str):
        return f"expiry {value!r} is not a quoted string"
    if value == FLIP:
        return None
    if _DATE_RE.match(value):
        try:
            date.fromisoformat(value)
        except ValueError:
            return f"expiry {value!r} is not a calendar date"
        return None
    story = _STORY_EXPIRY_RE.match(value)
    if story is not None and story.group("station") in STATIONS:
        return None
    return f'expiry {value!r} is none of "<station>:<E>.<S>" (a short station key), "YYYY-MM-DD" or "flip"'


def _judge_header(data: Mapping[str, Any], out: _Out) -> None:
    for key in data:
        if key not in HEADER_KEYS:
            out.find("bad-header", _HEADER_ID, f"key {key!r} is not in schema v1")
    for key in HEADER_KEYS:
        if key not in data:
            out.find("bad-header", _HEADER_ID, f"key {key!r} is missing")
    present = [key for key in data if key in HEADER_KEYS]
    if present != [key for key in HEADER_KEYS if key in data]:
        out.find("bad-header", _HEADER_ID, f"keys out of the schema v1 order: {present}")
    for key, want in _HEADER_VALUES.items():
        if key in data and data[key] != want:
            out.find("bad-header", _HEADER_ID, f"{key} is {data[key]!r}, schema v1 has {want!r}")
    updated = data.get("updated")
    if "updated" in data and not (isinstance(updated, str) and _DATE_RE.match(updated)):
        out.find("bad-header", _HEADER_ID, f"updated {updated!r} is not a quoted YYYY-MM-DD")
    if "source_sha" in data and not isinstance(data["source_sha"], str):
        out.find("bad-header", _HEADER_ID, f"source_sha {data['source_sha']!r} is not a quoted string")


def _items(data: Mapping[str, Any], key: str, out: _Out) -> list[dict[str, Any]]:
    raw = data.get(key)
    if raw is None:
        return []
    if not isinstance(raw, list):
        out.find("bad-header", _HEADER_ID, f"{key} is not a list")
        return []
    items: list[dict[str, Any]] = []
    for idx, item in enumerate(raw):
        if not isinstance(item, dict) or not isinstance(item.get("id"), str) or not item["id"]:
            out.find("bad-header", f"{key}[{idx}]", "not a mapping with an id")
            continue
        items.append(item)
    return items


def _text(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _judge_expiry(item_id: str, mode: Any, item: Mapping[str, Any], out: _Out, flips: list[str]) -> None:
    if "expiry" not in item or item["expiry"] in (None, ""):
        if mode == "A-only":
            out.find("a-only-without-expiry", item_id, "an A-only row carries an expiry (modes.md § Expiry)")
        return
    expiry = item["expiry"]
    problem = expiry_form_problem(expiry)
    if problem is not None:
        out.find("bad-expiry-form", item_id, problem)
    elif mode != "A-only":
        out.find("bad-expiry-form", item_id, f"expiry {expiry!r} on a {mode!r} row: an expiry is for A-only rows only")
    if expiry == FLIP:
        flips.append(item_id)


def _judge_decided(row: Mapping[str, Any], case_list: frozenset[str], out: _Out, flips: list[str]) -> None:
    row_id = row["id"]
    mode = row.get("mode")
    if mode not in MODES:
        out.find("bad-mode", row_id, f"mode {mode!r} is not one of {list(MODES)}")
    state = row.get("state")
    if state is None:
        if mode == "rebuild":
            out.find("rebuild-without-state", row_id, "a rebuild row carries a state (planned until B starts)")
    elif state not in STATES:
        out.find("bad-state", row_id, f"state {state!r} is not one of {list(STATES)}")
    elif mode != "rebuild":
        out.find("bad-state", row_id, f"state {state!r} on a {mode!r} row: a state is for rebuild rows only")
    case = row.get("case_id")
    if state == "verified-in-foundry" and not _text(case):
        out.find("verified-without-case", row_id, "verified-in-foundry names no case_id (fcl:CAP-3)")
    elif case is not None and (not _text(case) or str(case).strip() not in case_list):
        out.find("unknown-case", row_id, f"case_id {case!r} is not a case-list.md id")
    if state in FROZEN_STATES:
        frozen = row.get("frozen_paths")
        if not (isinstance(frozen, list) and frozen and all(_text(path) for path in frozen)):
            out.find("rebuilding-without-frozen-paths", row_id, f"state {state!r} names no frozen_paths")
    _judge_expiry(row_id, mode, row, out, flips)
    if row.get("launch") and mode != "rebuild":
        out.find("launch-not-rebuild", row_id, f"launch on a {mode!r} row: the Launch slice rebuilds")
    if mode == "pending":
        if _text(row.get("pending_on")):
            out.warn("mode-pending", row_id, f"waits on the operator question {row['pending_on']!r}")
        else:
            out.find("pending-without-question", row_id, "a pending row names its operator question (pending_on)")
    if row.get("defaulted") is not None:
        out.warn("defaulted-row", row_id, f"added without a decision on {row['defaulted']}; decide its mode")


def _judge_cells(cells: list[dict[str, Any]], out: _Out, flips: list[str]) -> None:
    for cell in cells:
        cell_id = cell["id"]
        mode = cell.get("mode")
        if mode != "A-only":
            out.find("bad-mode", cell_id, f"cell mode {mode!r}: a cell is A-only")
        if cell.get("expiry") in (None, ""):
            out.find("cell-without-expiry", cell_id, "a cell carries an expiry (modes.md § Rows)")
            continue
        _judge_expiry(cell_id, "A-only", cell, out, flips)


def _judge_markers(caps: Mapping[str, LiveCap], out: _Out) -> None:
    for cap in caps.values():
        if cap.marker is None:
            out.warn("no-marker", cap.id, f"{cap.path}: the capability carries no status marker in the id map")
        elif cap.marker[0] == _UNKNOWN:
            out.find("unknown-marker", cap.id, f"{cap.path}: {cap.marker[1]} is not a pinned marker form")


def _judge_stale_ready(
    ready: Sequence[LiveCap],
    covering: Mapping[str, Sequence[tuple[str, str]]],
    table: Mapping[str, MapRow],
    out: _Out,
) -> None:
    for cap in ready:
        stories = covering.get(cap.id, ())
        if why_not_shipped(table[cap.id].marker, stories) is None:
            done = ", ".join(story for story, _ in stories)
            out.find(
                "stale-ready-marker",
                cap.id,
                f"reads (ready and its covering Stories are done ({done}): "
                f"python scripts/capability_id_map.py --root . --ship {cap.id} moves it, "
                "or its marker says what is not met with the DW row (modes.md § Marker tokens)",
            )


def _never_built(row_id: str, stories: Sequence[tuple[str, str]], out: _Out) -> None:
    if any(status == _DONE for _, status in stories):
        return
    live = [story for story, status in stories if status in _LIVE_STORY]
    settles = f"B-only (carried by {', '.join(live)})" if live else "retire, marker (retired <date>: never built)"
    named = ", ".join(f"{story} ({status})" for story, status in stories) or "none"
    out.find(
        "rebuild-never-built",
        row_id,
        f"reads (ready and no covering Story is done (covering: {named}); rule 7 settles it {settles}",
    )


def _judge_spec_rows(
    rows: list[dict[str, Any]],
    caps: Mapping[str, LiveCap],
    covering: Mapping[str, Sequence[tuple[str, str]]],
    out: _Out,
) -> None:
    prefixed = {cap.ledger: cap.id for cap in caps.values() if cap.ledger}
    for row in rows:
        row_id = row["id"]
        mode = row.get("mode")
        cap = caps.get(row_id)
        if cap is None and row_id in prefixed:
            out.find(
                "unprefixed-id",
                row_id,
                f"written without its prefix: the capability id map gives {prefixed[row_id]}",
            )
            continue
        if cap is None:
            out.find("orphan-row", row_id, "no live capability holds this id")
            continue
        if row.get("heading") != cap.heading:
            out.find("heading-drift", row_id, f"heading {row.get('heading')!r}, the map reads {cap.heading!r}")
        if row.get("path") != cap.path:
            out.find("path-drift", row_id, f"path {row.get('path')!r}, the requirement line is in {cap.path}")
        retired = cap.marker is not None and cap.marker[0] == _RETIRED
        if mode == "retire" and not retired:
            out.find("retire-without-marker", row_id, f"{cap.path}: a retire row's heading carries (retired <date>)")
        if mode != "retire" and retired:
            out.find("marker-contradicts-mode", row_id, f"{cap.path}: the heading reads retired, the row {mode!r}")
        if mode == "rebuild" and cap.marker is not None and cap.marker[0] == _READY:
            _never_built(row_id, covering.get(row_id, ()), out)


def _cycles(graph: Mapping[str, list[str]]) -> list[tuple[str, ...]]:
    seen: dict[str, int] = {}
    found: dict[tuple[str, ...], None] = {}
    for start in sorted(graph):
        if seen.get(start):
            continue
        seen[start] = 1
        path = [start]
        stack = [iter(graph.get(start, []))]
        while stack:
            nxt = next(stack[-1], None)
            if nxt is None:
                stack.pop()
                seen[path.pop()] = 2
                continue
            mark = seen.get(nxt, 0)
            if mark == 1:
                cycle = path[path.index(nxt) :]
                first = cycle.index(min(cycle))
                found.setdefault(tuple(cycle[first:] + cycle[:first]))
            elif mark == 0:
                seen[nxt] = 1
                path.append(nxt)
                stack.append(iter(graph.get(nxt, [])))
    return list(found)


def _judge_dependencies(rows: list[dict[str, Any]], known: set[str], out: _Out) -> None:
    graph: dict[str, list[str]] = {}
    for row in rows:
        deps = row.get("depends_on")
        if deps is None:
            continue
        if not isinstance(deps, list):
            out.find("unresolved-dependency", row["id"], f"depends_on {deps!r} is not a list of ledger ids")
            continue
        resolved: list[str] = []
        for dep in deps:
            if isinstance(dep, str) and dep in known:
                resolved.append(dep)
            else:
                out.find("unresolved-dependency", row["id"], f"depends_on {dep!r} names no ledger id")
        graph[row["id"]] = resolved
    for cycle in _cycles(graph):
        out.find("dependency-cycle", cycle[0], " -> ".join((*cycle, cycle[0])))


def check(root: Path, ledger: Path = DEFAULT_LEDGER, *, flags_path: Path | str | None = None) -> CheckReport:
    """Judge the capability ledger under ``root`` against the live Specs and ``modes.md``'s rules; write nothing.

    ``flags_path`` is the flag tree ``root_of_record`` reads, only when a row's expiry is ``flip``; ``None`` resolves
    it the way the core reader does. A ledger that is missing, not YAML or not a mapping is a
    :class:`~pyforge.steward.cutover_ledger.CutoverLedgerError`, never a report.
    """
    path = ledger if ledger.is_absolute() else root / ledger
    data = _load(path)
    out = _Out()
    _judge_header(data, out)
    rows = _items(data, "capabilities", out)
    cells = _items(data, "cells", out)
    counts = Counter(item["id"] for item in (*rows, *cells))
    for item_id, count in counts.items():
        if count > 1:
            out.find("duplicate-cap-id", item_id, f"{count} ledger entries hold this id")
    caps = {cap.id: cap for cap in live_caps(root)}
    for cap_id_ in caps:
        if cap_id_ not in counts:
            out.find("unclassified", cap_id_, f"{caps[cap_id_].path}: a live capability with no ledger row")
    for item_id, why in unmapped(root):
        out.find("unmapped-capability", item_id, why)
    _judge_markers(caps, out)
    ready = [cap for cap in caps.values() if cap.marker is not None and cap.marker[0] == _READY]
    covering = covering_stories(root) if ready else {}
    _judge_stale_ready(ready, covering, id_map(root), out)
    _judge_spec_rows(rows, caps, covering, out)
    flips: list[str] = []
    case_list = case_ids(root)
    for row in rows:
        _judge_decided(row, case_list, out, flips)
    _judge_cells(cells, out, flips)
    _judge_dependencies(rows, set(counts), out)
    if flips and root_of_record(flags_path).root == _FOUNDRY:
        for item_id in flips:
            out.find("flip-expiry-lapsed", item_id, "the root of record is foundry: a flip expiry has lapsed")
    return out.report()
