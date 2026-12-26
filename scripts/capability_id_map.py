#!/usr/bin/env python3
"""Write a capability's row of the capability id map, ``docs/foundry/capability-id-map.yaml``.

The map gives each capability one row: its prefixed id, its Spec and number, its initiative, its capability-ledger id,
the forms a citation may name it by, its handle, its status marker and its provenance. This script is the row's one
writer (steward, STEWRD-CAP-201 and STEWRD-REQ-86). It appends the row of a capability that has none, and it moves a
marker from ready to shipped; no other byte of the map moves. The map's prefix table, ``prefixes``, is written by hand.

    python scripts/capability_id_map.py --root . --append-row <PREFIX>-CAP-<n> [--append-row <PREFIX>-CAP-<n> ...]
    python scripts/capability_id_map.py --root . --ship <PREFIX>-CAP-<n> [--ship <PREFIX>-CAP-<n> ...]

``--append-row`` reads the capability's line, ``- <PREFIX>-CAP-<n>: <text>``, under ``## Requirements`` of the
initiative ticket the prefix table names for its prefix. The row's marker is the line's own (``status_marker``) or
``(ready <today>)``, its handle the line's text without that marker. The row goes after the last row of its prefix
(after the last of its initiative when its prefix has none, else last).

``--ship`` moves a marker from ``(ready <date>`` to ``(shipped <today>``, the text after the date kept. The rule is
steward's (``pyforge.steward.cutover_ledger_check``: ``covering_stories`` and ``why_not_shipped``), the one by which
``steward cutover plan --check`` reports a ``stale-ready-marker``: the marker reads ready, it says neither ``not met``
nor ``operator act open``, and at least one Story of the ticket tree covers the capability (its ``covers`` names it, or
a requirement whose line names it after its arrow), each reading ``done``.

Every id named is judged before the map is written, so one refused id leaves the map as it was. Exit 0: every row
appended, or every marker moved (the ids go to stdout as JSON); 1: refused, the reason on stderr; 2: bad usage.
"""

from __future__ import annotations

import argparse
import datetime
import importlib
import json
import re
import sys
from pathlib import Path
from types import ModuleType

import yaml

# The script also runs where pyforge-core is not installed; the resolver uses only the standard library, so it is
# loaded from the tree.
_PACKAGES = Path(__file__).resolve().parents[1] / "src" / "shared" / "packages"
_CORE_SRC = _PACKAGES / "pyforge-core" / "src"
if _CORE_SRC.is_dir() and str(_CORE_SRC) not in sys.path:
    sys.path.insert(0, str(_CORE_SRC))

from pyforge.core import planning_store

MAP = "docs/foundry/capability-id-map.yaml"
#: The folder of an initiative is named for it, and holds its ticket under the same name.
INITIATIVES = planning_store.initiative_dir(Path(), "steward").parent
#: A capability's status marker (CHAIN-STANDARD § 4): the first ``(shipped|ready|retired) <date>`` group of its text,
#: to the parenthesis that closes it; a remark written after it is never the marker.
STATUS_MARKER = re.compile(r"\((?:shipped|ready|retired) \d{4}-\d{2}-\d{2}")
#: A capability id ``--append-row`` takes: a prefix of the table's form, then its Spec's number.
CAPABILITY_ID = re.compile(r"(?P<prefix>[A-Z][A-Z0-9]{0,5})-CAP-(?P<n>[1-9][0-9]*)")


class Refusal(Exception):
    """The map cannot be written as asked; the reason names the id or the file."""


def q(value: str) -> str:
    """A YAML double-quoted scalar (JSON's escaping is YAML's)."""
    return json.dumps(value, ensure_ascii=False)


def read(path: Path) -> str:
    return path.read_bytes().decode("utf-8")


def write(path: Path, text: str) -> None:
    path.write_bytes(text.encode("utf-8"))


# --------------------------------------------------------------------------- the prefix table


def load_table(root: Path) -> list[dict]:
    """The prefix table, read from the map (its one home), each row checked."""
    path = root / MAP
    if not path.is_file():
        raise Refusal(f"{MAP} is missing: its prefix table is written by hand first")
    rows = (yaml.safe_load(read(path)) or {}).get("prefixes") or []
    check_table(rows)
    return rows


def check_table(rows: list[dict]) -> None:
    """Each prefix is uppercase, at most six characters, starts with a letter and is given to one Spec."""
    seen: dict[str, str] = {}
    for row in rows:
        prefix = str(row.get("prefix", ""))
        key = f"{row.get('spec')}/{row.get('space', 'CAP')}"
        if not re.fullmatch(r"[A-Z][A-Z0-9]{0,5}", prefix):
            raise Refusal(
                f"prefix {prefix!r} of {key} is not uppercase, starts with no letter or is longer than six characters"
            )
        if prefix in seen:
            raise Refusal(
                f"prefix {prefix!r} is given to two Specs: {seen[prefix]} and {key}"
            )
        seen[prefix] = key


# --------------------------------------------------------------------------- a row


def status_marker(text: str) -> str:
    """The first ``STATUS_MARKER`` group of ``text``, to the parenthesis that closes it at any depth; "" when none
    closes."""
    if (start := STATUS_MARKER.search(text)) is None:
        return ""
    depth = 0
    for i in range(start.start(), len(text)):
        depth += {"(": 1, ")": -1}.get(text[i], 0)
        if depth == 0:
            return text[start.start() : i + 1]
    return ""


def requirement_lines(text: str) -> list[str]:
    """The top-level list lines under a ticket's ``## Requirements``, whatever their id."""
    out, on = [], False
    for line in text.split("\n"):
        if line.startswith("## "):
            on = line[3:].strip().lower() == "requirements"
        elif on and line.startswith("- "):
            out.append(line)
    return out


def ledger_id(row: dict, n: str) -> str:
    """The capability-ledger id of capability ``n`` of the prefix table's ``row``."""
    return f"{row.get('ledger_prefix') or row['spec']}:CAP-{n}"


def cited_forms(row: dict, n: str) -> list[str]:
    """The forms a citation may name capability ``n`` of the prefix table's ``row`` by: each ``cited_by`` word before
    the id, a Spec's name also with a space."""
    cited: list[str] = []
    for word in row.get("cited_by") or []:
        if str(word).startswith("spec-"):
            cited.append(f"{word} CAP-{n}")
        cited.append(f"{word}:CAP-{n}")
    return cited


def new_row(root: Path, table: list[dict], rid: str, today: str) -> dict:
    """The map row of capability ``rid``, read from its line on its initiative ticket. It has no provenance: no Spec
    absorbed it."""
    m = CAPABILITY_ID.fullmatch(rid)
    if m is None:
        raise Refusal(f"{rid} is not a capability id of the form <PREFIX>-CAP-<n>")
    row = next((r for r in table if str(r["prefix"]) == m["prefix"]), None)
    if row is None:
        raise Refusal(f"{rid}: the prefix table of {MAP} has no prefix {m['prefix']}")
    initiative = str(row["initiative"])
    rel = (INITIATIVES / initiative / f"{initiative}.md").as_posix()
    if not (root / rel).is_file():
        raise Refusal(f"{rid}: its initiative ticket {rel} is missing")
    line = re.compile(rf"^- {re.escape(rid)}:\s*(?P<text>\S.*)$")
    found = [
        hit["text"]
        for held in requirement_lines(read(root / rel))
        if (hit := line.match(held))
    ]
    if not found:
        raise Refusal(
            f"{rid}: {rel} holds no capability line `- {rid}: <text>` under `## Requirements`"
        )
    text = found[0].strip()
    marker = status_marker(text)
    if marker:
        at = text.index(marker)
        text = (text[:at].rstrip() + text[at + len(marker) :]).strip()
    return {
        "id": rid,
        "spec": str(row["spec"]),
        "n": m["n"],
        "initiative": initiative,
        "ledger": ledger_id(row, m["n"]),
        "cited_as": cited_forms(row, m["n"]),
        "handle": text,
        "marker": marker or f"(ready {today})",
        "provenance": "",
    }


def write_map(root: Path, rows: list[dict]) -> None:
    """The map with its rows as ``rows`` gives them, its head kept."""
    path = root / MAP
    head = read(path).split("\ncapabilities:", 1)[0].rstrip("\n")
    out = [head, "", "capabilities:"]
    for r in rows:
        out.append(f"  - id: {q(r['id'])}")
        out += [f"    {key}: {q(r[key])}" for key in ("spec", "n", "initiative")]
        out.append(f"    ledger: {q(r['ledger'])}")
        out.append("    cited_as: [" + ", ".join(q(c) for c in r["cited_as"]) + "]")
        out += [f"    {key}: {q(r[key])}" for key in ("handle", "marker", "provenance")]
    write(path, "\n".join(out) + "\n")


def append_rows(root: Path, ids: list[str], today: str | None = None) -> list[str]:
    """Append the map row of each capability of ``ids``. Every id is judged before the map is written."""
    table = load_table(root)
    rows = list((yaml.safe_load(read(root / MAP)) or {}).get("capabilities") or [])
    held = {str(r["id"]) for r in rows}
    day = today or datetime.date.today().isoformat()
    new: list[dict] = []
    for rid in ids:
        if rid in {r["id"] for r in new}:
            raise Refusal(f"{rid} is named twice")
        if rid in held:
            raise Refusal(f"{rid} already has a row in {MAP}")
        new.append(new_row(root, table, rid, day))
    for row in new:
        prefix = row["id"].rsplit("-CAP-", 1)[0]
        same_prefix = [
            i for i, r in enumerate(rows) if str(r["id"]).rsplit("-CAP-", 1)[0] == prefix
        ]
        same_initiative = [
            i for i, r in enumerate(rows) if r.get("initiative") == row["initiative"]
        ]
        after = (same_prefix or same_initiative or [len(rows) - 1])[-1]
        rows.insert(after + 1, row)
    write_map(root, rows)
    return [row["id"] for row in new]


# --------------------------------------------------------------------------- a marker


def cutover_check() -> ModuleType:
    """Steward's cutover check, which holds the rule ``--ship`` moves a marker by: from the packages of the checkout
    this script is in, or, where it is in none, as the environment installs them."""
    source = _PACKAGES / "pyforge-steward" / "src"
    if source.is_dir() and str(source) not in sys.path:
        sys.path.insert(0, str(source))
    try:
        return importlib.import_module("pyforge.steward.cutover_ledger_check")
    except ImportError as exc:
        raise Refusal(
            f"--ship reads its rule from steward's cutover check, which does not import: {exc}"
        ) from exc


def rewrite_markers(text: str, new: dict[str, str]) -> tuple[str, set[str]]:
    """``text``, the map, with the marker line of each row ``new`` names holding the marker it gives, and the ids whose
    line it rewrote. The other lines are copied."""
    lines = text.split("\n")
    changed: set[str] = set()
    rid = ""
    for i, line in enumerate(lines):
        if m := re.match(r'^  - id: "(.+)"$', line):
            rid = m.group(1)
        elif rid in new and line.startswith("    marker: "):
            lines[i] = f"    marker: {q(new[rid])}"
            changed.add(rid)
    return "\n".join(lines), changed


def ship_markers(root: Path, ids: list[str], today: str | None = None) -> list[str]:
    """Move the marker of each capability of ``ids`` from ready to ``(shipped <today>``, the text after its date kept,
    by the rule of ``cutover_check``. Every id is judged before the map is written, and a refusal names each id it
    refuses."""
    rule = cutover_check()
    try:
        rows, covering = rule.id_map(root), rule.covering_stories(root)
    except (rule.CutoverLedgerError, OSError, UnicodeDecodeError) as exc:
        raise Refusal(str(exc)) from exc
    day = today or datetime.date.today().isoformat()
    new: dict[str, str] = {}
    refused: list[str] = []
    for rid in ids:
        if rid in new:
            refused.append(f"{rid}: named twice")
        elif rid not in rows:
            refused.append(f"{rid}: has no row in {MAP}")
        elif (
            why := rule.why_not_shipped(rows[rid].marker, covering.get(rid, ()))
        ) is not None:
            refused.append(f"{rid}: {why}")
        else:
            new[rid] = re.sub(
                r"\(ready \d{4}-\d{2}-\d{2}", f"(shipped {day}", rows[rid].marker, count=1
            )
    if refused:
        raise Refusal("; ".join(refused))
    text, changed = rewrite_markers(read(root / MAP), new)
    if missed := sorted(set(new) - changed):
        raise Refusal(
            f"{MAP}: no marker line as `write_map` writes one for {', '.join(missed)}"
        )
    write(root / MAP, text)
    return list(new)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", default=".", help="the checkout whose map is written")
    verb = parser.add_mutually_exclusive_group(required=True)
    verb.add_argument(
        "--append-row",
        action="append",
        metavar="<PREFIX>-CAP-<n>",
        help="append the row of a capability that has none, read from its line on the initiative ticket its prefix "
        "names; repeatable; an id that has a row, has no line or whose prefix the table lacks is refused, and nothing "
        "is written",
    )
    verb.add_argument(
        "--ship",
        action="append",
        metavar="<PREFIX>-CAP-<n>",
        help="move a capability's marker from ready to shipped, today's date, once each Story that covers it is done; "
        "repeatable; an id with no row, with no covering Story, with one that is not done, or whose marker is not "
        "ready or says `not met` or `operator act open` is refused, and nothing is written",
    )
    args = parser.parse_args(argv)
    root = Path(args.root).resolve()
    try:
        if args.ship:
            done = {"shipped": ship_markers(root, args.ship)}
        else:
            done = {"appended": append_rows(root, args.append_row)}
    except Refusal as exc:
        print(f"refused: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(done, indent=1, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
