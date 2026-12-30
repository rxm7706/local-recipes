"""Story 243.1 (STEWRD-CAP-220): the capability id map is derived from the initiative tickets, and
each capability-ledger decision lives in its own file.

Flag ``pyforge.steward.derived_registries`` (permanent, default on). OFF keeps the id map and the
ledger as one shared file each. ON:

* ``derived_map_rows`` builds the map's capability rows from the live initiative tickets, overlaying
  the hand-decided fields stored per capability under ``docs/foundry/capability-id-map/``;
* a mint writes ``docs/foundry/capability-ledger/<id>.yaml`` and refreshes the assembled ledger so
  Doctor and other direct readers still see the new row;
* a landing writes the derived row (``id``, ``spec``, ``station``, ``heading``, ``path``) onto that
  file, regenerates the shared ledger, and refreshes the assembled map;
* ``--ship`` moves the marker on the capability's map file and on the assembled map.

Per-capability files carry no ``updated`` or ``source_sha`` header.
"""

from __future__ import annotations

import json
import re
from collections.abc import Mapping
from pathlib import Path
from typing import Any

import yaml
from pyforge.core.atomic_write import atomic_write_text

from .cutover_ledger import (
    ID_MAP,
    CutoverLedgerError,
    live_specs,
    requirement_lines,
)

FLAG = "pyforge.steward.derived_registries"
MAP_DECISION_DIR = Path("docs/foundry/capability-id-map")
LEDGER_DECISION_DIR = Path("docs/foundry/capability-ledger")
_REQUIREMENT_RE = re.compile(r"^-[ \t]+(?P<id>(?P<prefix>[A-Z][A-Z0-9]*)-CAP-(?P<n>\d+)):[ \t]*(?P<text>\S.*)$")
_PINNED_RE = re.compile(r"\((?:ready|shipped|retired) \d{4}-\d{2}-\d{2}[^)]*\)")
MAP_DECIDED = ("handle", "marker", "cited_as", "ledger", "provenance")
LEDGER_DECIDED = (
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
LEDGER_DERIVED = ("id", "spec", "station", "heading", "path")
_HEADER_FORBIDDEN = ("updated", "source_sha")


def flag_on() -> bool:
    """Whether derived registries are on. A missing key reads OFF, the story's fallback."""
    from pyforge.core import flags as core_flags

    return core_flags.read_boolean(FLAG, default=False)


def map_decision_dir(root: Path) -> Path:
    return root / MAP_DECISION_DIR


def ledger_decision_dir(root: Path) -> Path:
    return root / LEDGER_DECISION_DIR


def map_decision_path(root: Path, cap_id: str) -> Path:
    return map_decision_dir(root) / f"{cap_id}.yaml"


def ledger_decision_path(root: Path, cap_id: str) -> Path:
    return ledger_decision_dir(root) / f"{cap_id}.yaml"


def _dump(row: Mapping[str, Any]) -> str:
    cleaned = {key: value for key, value in row.items() if key not in _HEADER_FORBIDDEN and value is not None}
    return yaml.safe_dump(cleaned, sort_keys=False, allow_unicode=True)


def _load_row(path: Path) -> dict[str, Any]:
    if not path.is_file():
        return {}
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        raise CutoverLedgerError(f"{path}: not YAML ({exc})") from exc
    if data is None:
        return {}
    if not isinstance(data, dict):
        raise CutoverLedgerError(f"{path}: the decision is not a mapping")
    for key in _HEADER_FORBIDDEN:
        data.pop(key, None)
    return data


def write_map_decision(root: Path, cap_id: str, fields: Mapping[str, Any]) -> Path:
    path = map_decision_path(root, cap_id)
    held = _load_row(path)
    held.update(dict(fields))
    held["id"] = cap_id
    path.parent.mkdir(parents=True, exist_ok=True)
    atomic_write_text(path, _dump(held))
    return path


def write_ledger_decision(root: Path, cap_id: str, fields: Mapping[str, Any]) -> Path:
    path = ledger_decision_path(root, cap_id)
    held = _load_row(path)
    held.update(dict(fields))
    held["id"] = cap_id
    for key in _HEADER_FORBIDDEN:
        held.pop(key, None)
    path.parent.mkdir(parents=True, exist_ok=True)
    atomic_write_text(path, _dump(held))
    return path


def _prefix_table(root: Path) -> dict[str, dict[str, Any]]:
    path = root / ID_MAP
    if not path.is_file():
        raise CutoverLedgerError(f"{ID_MAP}: no capability id map to join the requirement lines to")
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        raise CutoverLedgerError(f"{ID_MAP}: not YAML ({exc})") from exc
    rows = data.get("prefixes") if isinstance(data, dict) else None
    table: dict[str, dict[str, Any]] = {}
    if isinstance(rows, list):
        for item in rows:
            if isinstance(item, dict) and isinstance(item.get("prefix"), str):
                table[item["prefix"]] = item
    return table


def _assembled_map_rows(root: Path) -> dict[str, dict[str, Any]]:
    path = root / ID_MAP
    if not path.is_file():
        return {}
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError:
        return {}
    items = data.get("capabilities") if isinstance(data, dict) else None
    if not isinstance(items, list):
        return {}
    out: dict[str, dict[str, Any]] = {}
    for item in items:
        if isinstance(item, dict) and isinstance(item.get("id"), str):
            out.setdefault(item["id"], item)
    return out


def _handle_and_marker(text: str) -> tuple[str, str]:
    hit = _PINNED_RE.search(text)
    marker = hit.group(0) if hit else ""
    handle = text
    if marker:
        at = text.index(marker)
        handle = (text[:at] + text[at + len(marker) :]).strip()
    return handle.rstrip(".").strip(), marker


def derived_map_rows(root: Path) -> list[dict[str, Any]]:
    """One map row per live requirement line, derived from the initiative tickets.

    Hand-decided fields come from the capability's own map file when it exists, else from the
    assembled map (the compatibility view readers still consume).
    """
    prefixes = _prefix_table(root)
    assembled = _assembled_map_rows(root)
    rows: list[dict[str, Any]] = []
    seen: set[str] = set()
    for ticket in live_specs(root):
        for line in requirement_lines(ticket.text):
            hit = _REQUIREMENT_RE.match(line)
            if hit is None:
                continue
            cap_id = hit.group("id")
            if cap_id in seen:
                continue
            seen.add(cap_id)
            prefix = hit.group("prefix")
            n = hit.group("n")
            table = prefixes.get(prefix) or {}
            handle, marker = _handle_and_marker(hit.group("text").strip())
            held = _load_row(map_decision_path(root, cap_id))
            fallback = assembled.get(cap_id) or {}
            row = {
                "id": cap_id,
                "spec": str(table.get("spec") or fallback.get("spec") or ""),
                "n": str(n),
                "initiative": str(table.get("initiative") or fallback.get("initiative") or ""),
                "ledger": str(held.get("ledger") or fallback.get("ledger") or ""),
                "cited_as": held.get("cited_as") or fallback.get("cited_as") or [],
                "handle": str(held.get("handle") or fallback.get("handle") or handle),
                "marker": str(held.get("marker") or fallback.get("marker") or marker),
                "provenance": str(held.get("provenance") or fallback.get("provenance") or ""),
            }
            rows.append(row)
    return rows


def overlay_id_map(root: Path, rows: dict[str, Any]) -> dict[str, Any]:
    """When the flag is on, replace assembled map rows with the derived ones, keeping MapRow shape."""
    if not flag_on():
        return rows
    derived = {row["id"]: row for row in derived_map_rows(root)}
    if not derived:
        return rows
    from .cutover_ledger import MapRow

    out: dict[str, Any] = dict(rows)
    for cap_id, row in derived.items():
        number = str(row.get("n", ""))
        if not number.isdigit():
            continue
        out[cap_id] = MapRow(
            id=cap_id,
            spec=str(row.get("spec") or ""),
            n=int(number),
            initiative=str(row.get("initiative") or ""),
            ledger=str(row.get("ledger") or ""),
            handle=str(row.get("handle") or ""),
            marker=str(row.get("marker") or ""),
        )
    return out


def load_ledger_decisions(root: Path) -> dict[str, dict[str, Any]]:
    folder = ledger_decision_dir(root)
    if not folder.is_dir():
        return {}
    held: dict[str, dict[str, Any]] = {}
    for path in sorted(folder.glob("*.yaml")):
        row = _load_row(path)
        cap_id = str(row.get("id") or path.stem)
        held[cap_id] = row
    return held


def assemble_ledger_rows(root: Path, assembled: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """The ledger rows readers consume: assembled YAML overlaid with per-capability decisions."""
    if not flag_on():
        return assembled
    decisions = load_ledger_decisions(root)
    if not decisions:
        return assembled
    by_id = {str(row.get("id")): dict(row) for row in assembled if row.get("id")}
    for cap_id, decision in decisions.items():
        row = by_id.get(cap_id, {"id": cap_id})
        row.update(decision)
        by_id[cap_id] = row
    return list(by_id.values())


def mint_ledger_rows(root: Path, caps: Mapping[str, Any], today: str) -> list[str]:
    """Write a decision file for each live capability that lacks one. ``append`` then refreshes the assembled ledger."""
    added: list[str] = []
    for cap_id, cap in caps.items():
        path = ledger_decision_path(root, cap_id)
        if path.is_file():
            continue
        derived = cap.derived() if hasattr(cap, "derived") else {"id": cap_id}
        write_ledger_decision(
            root,
            cap_id,
            {**derived, "mode": "rebuild", "state": "planned", "defaulted": today},
        )
        added.append(cap_id)
    return added


def land_ledger_rows(root: Path, caps: Mapping[str, Any], today: str) -> tuple[list[str], list[str], list[str]]:
    """Write derived fields onto each live capability's decision file; keep decided fields."""
    added: list[str] = []
    dropped: list[str] = []
    remoded: list[str] = []
    held = load_ledger_decisions(root)
    for cap_id, cap in caps.items():
        derived = cap.derived() if hasattr(cap, "derived") else {"id": cap_id}
        existing = held.get(cap_id) or {}
        if not existing:
            added.append(cap_id)
            existing = {"mode": "rebuild", "state": "planned", "defaulted": today}
        row = {**existing, **derived}
        marker = getattr(cap, "marker", None)
        if marker is not None and marker[0] == "retired" and row.get("mode") != "retire":
            row["mode"] = "retire"
            for key in ("expiry", "state", "pending_on", "frozen_paths", "case_id"):
                row.pop(key, None)
            remoded.append(cap_id)
        write_ledger_decision(root, cap_id, row)
    for cap_id in held:
        if cap_id not in caps:
            path = ledger_decision_path(root, cap_id)
            if path.is_file():
                path.unlink()
            dropped.append(cap_id)
    return added, dropped, remoded


def ship_map_marker(root: Path, cap_id: str, marker: str) -> None:
    write_map_decision(root, cap_id, {"marker": marker})
    refresh_assembled_map(root)


def _quote_map(value: object) -> str:
    """A YAML double-quoted scalar, the form ``scripts/bmad_v7_fold.py`` ``q`` writes."""
    return json.dumps("" if value is None else str(value), ensure_ascii=False)


def _render_assembled_map(head: str, rows: list[dict[str, Any]]) -> str:
    """The fold map body: quoted ids, the same line shape ``write_map`` writes."""
    out = [head.rstrip("\n"), "", "capabilities:"]
    for row in rows:
        cited = row.get("cited_as") or []
        if not isinstance(cited, list):
            cited = [cited]
        out.append(f"  - id: {_quote_map(row['id'])}")
        for key in ("spec", "n", "initiative", "ledger"):
            out.append(f"    {key}: {_quote_map(row.get(key) or '')}")
        out.append("    cited_as: [" + ", ".join(_quote_map(item) for item in cited) + "]")
        for key in ("handle", "marker", "provenance"):
            out.append(f"    {key}: {_quote_map(row.get(key) or '')}")
    return "\n".join(out) + "\n"


def refresh_assembled_map(root: Path) -> bool:
    """Write derived map rows into ``docs/foundry/capability-id-map.yaml`` for readers of that file.

    The comment header, quoted ids and ``write_map`` line shape stay, so ``rewrite_markers`` and
    flag-off ``--ship`` still find each marker line.
    """
    path = root / ID_MAP
    if not path.is_file():
        return False
    text = path.read_text(encoding="utf-8")
    try:
        data = yaml.safe_load(text) or {}
    except yaml.YAMLError as exc:
        raise CutoverLedgerError(f"{ID_MAP}: not YAML ({exc})") from exc
    if not isinstance(data, dict):
        raise CutoverLedgerError(f"{ID_MAP}: the map is not a mapping")
    derived = {row["id"]: row for row in derived_map_rows(root)}
    held_rows = [dict(row) for row in data.get("capabilities") or [] if isinstance(row, dict) and row.get("id")]
    order = [str(row["id"]) for row in held_rows]
    by_id = {str(row["id"]): row for row in held_rows}
    fields = ("id", "spec", "n", "initiative", "ledger", "cited_as", "handle", "marker", "provenance")
    for cap_id, row in derived.items():
        current = by_id.get(cap_id, {"id": cap_id})
        for key in fields:
            if key in row:
                current[key] = row[key]
        by_id[cap_id] = current
        if cap_id not in order:
            order.append(cap_id)
    rows = [by_id[cap_id] for cap_id in order if cap_id in by_id]
    head = text.split("\ncapabilities:", 1)[0] if "\ncapabilities:" in text else text.rstrip("\n")
    rendered = _render_assembled_map(head, rows)
    if rendered == text:
        return False
    atomic_write_text(path, rendered)
    return True


def seed_from_assembled(root: Path) -> tuple[int, int]:
    """Write per-capability files from the assembled map and ledger. Used to split the live tree."""
    map_path = root / ID_MAP
    ledger_path = root / Path("docs/foundry/capability-ledger.yaml")
    map_n = 0
    ledger_n = 0
    if map_path.is_file():
        data = yaml.safe_load(map_path.read_text(encoding="utf-8")) or {}
        for row in data.get("capabilities") or []:
            if not isinstance(row, dict) or not row.get("id"):
                continue
            write_map_decision(
                root,
                str(row["id"]),
                {key: row[key] for key in MAP_DECIDED if key in row},
            )
            map_n += 1
    if ledger_path.is_file():
        data = yaml.safe_load(ledger_path.read_text(encoding="utf-8")) or {}
        for row in data.get("capabilities") or []:
            if not isinstance(row, dict) or not row.get("id"):
                continue
            write_ledger_decision(root, str(row["id"]), dict(row))
            ledger_n += 1
    return map_n, ledger_n
