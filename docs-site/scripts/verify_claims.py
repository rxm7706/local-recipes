#!/usr/bin/env python3
"""The dossier's one measurer (CAP-46; Stories 43.5, 43.7, 51.1, 55.1, 74.2): what the tree says each ``check:`` is.

The dossier states concrete figures -- lines of source and tests, file counts, Python floors, stories and epics done,
stories open and blocked, stories built and not yet accepted
-- and those are the claims that rot as the code grows. Every figure in a stats band and every row of the scale table
therefore carries ``check:`` and shows what this script counts, never a typed value: the Astro dossier loader
(``src/loaders/dossier-loader.ts``) runs ``--emit -`` at build and shows the result, and the content schema
(``src/content.config.ts``) refuses a stat with no ``check:`` (Story 51.1).

    python docs-site/scripts/verify_claims.py --emit -      # the measured values, as JSON

``--emit`` writes one JSON key per check key, one entry per section (``fleet`` for the hero's), and ``rows`` for a
table block carrying ``check: src_lines``, one entry per row's ``section:`` (a station id, or ``core``). The keys are
closed and structural, and every read is a static one under ``--root`` (no git call, no pattern a rename could zero).
An unknown key, a section with no package or initiative, or a checked table row with no ``section:`` exits 2
naming it, so a number the measurer cannot produce never reaches the page.

Story 74.2 (CAP-46): story figures are each initiative's plan statuses. ``stories_built`` counts the ``built`` stories,
never done nor open (ruling (aw)); a ``dropped`` one is in no figure (ruling (af)); an epic is closed when its own file
reads ``done``; ``fleet_stories_epics`` sums every initiative the program holds, nine with the guild's. The roadmap keys (``ROADMAP_CHECKS``, herald
Story 67.8, CAP-65) may sit in any section, the cutover's campaign verbs among them: each is counted from what
``scripts/docs_roadmap.py`` reads (``roadmap_data``), the data ``docs/reference/roadmap.md`` is generated from. Story 43.7 retired the typed-value compare
and its ``site-verify`` advisory with the second generator: with every figure measured, there is nothing left to drift.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import tomllib
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
# Steward Story 165.11 (STEWRD-CAP-197): a station's stories are counted from its initiative's ticket tree, reached
# through the store's one resolver; it and the tree's reader use only the standard library, so they load from the tree.
_CORE_SRC = ROOT / "src" / "shared" / "packages" / "pyforge-core" / "src"
if str(_CORE_SRC) not in sys.path:
    sys.path.insert(0, str(_CORE_SRC))
from pyforge.core import planning_store, ticket_tree  # noqa: E402

#: the dossier sections that are stations, each measured from ``src/shared/packages/pyforge-<id>`` and counted from
#: the station's initiative (``pyforge.core.ticket_tree.read_statuses``)
STATIONS = ("atlas", "doctor", "herald", "marshal", "mason", "scribe", "steward", "warden")
#: the one scale-table ``section:`` that is not a station: the shared leaf package, ``pyforge-core``
CORE = "core"
#: the check keys a section's stats may carry, the hero's, and a table block's
SECTION_CHECKS = ("src_lines", "test_lines", "python_floor", "stories_epics", "stories_open", "stories_built")
FLEET_CHECKS = ("fleet_src_lines", "fleet_test_lines", "fleet_stories_epics", "stations")
TABLE_CHECK = "src_lines"
#: fleet-wide figures any section's stats may carry, from the roadmap's data (Story 67.8)
ROADMAP_CHECKS = ("roadmap_shipped_latest", "roadmap_ready", "roadmap_epics", "roadmap_blocked")
#: the tickets that are stories (an epic is no ticket of its own: its own file carries its status)
LEAF_TYPES = frozenset({"story", "spike", "bug"})
#: what never counts as open: done, built (a figure of its own, ruling (aw)), blocked (its own side) and dropped
_NOT_OPEN = frozenset({"done", "built", "blocked", "dropped"})
_EPIC_STATUS = re.compile(r"^status:[ \t]*['\"]?([a-z-]+)", re.MULTILINE)  # an epic file's own status line


def measure(pkg_dir: Path) -> dict:
    """Count what the dossier claims to count, the way it counts it: ``*.py`` lines under ``src/`` and ``tests/``."""

    def files(root: Path) -> list[Path]:
        return list(root.rglob("*.py")) if root.exists() else []

    def lines(root: Path) -> int:
        return sum(len(p.read_bytes().splitlines()) for p in files(root))

    pyproject = pkg_dir / "pyproject.toml"
    floor = re.search(r'requires-python\s*=\s*"([^"]+)"', pyproject.read_text(encoding="utf-8")) if pyproject.exists() else None
    return {
        "src_lines": lines(pkg_dir / "src"),
        "src_files": len(files(pkg_dir / "src")),
        "test_lines": lines(pkg_dir / "tests"),
        "requires_python": floor.group(1) if floor else "",
    }


def epic_statuses(root: Path, initiative: str) -> list[str]:
    """Each ``[[epic]]`` of the initiative's breakdown at its own file's ``status`` ("" where none; [] with no breakdown)."""
    tickets = planning_store.initiative_dir(root, initiative) / "tickets"
    listed = tomllib.loads((tickets / "tickets.toml").read_text("utf-8")) if (tickets / "tickets.toml").is_file() else {}
    files = [tickets / f"{e.get('slug')}" / f"{e.get('slug')}.md" for e in listed.get("epic", [])]
    heads = [f.read_text("utf-8").split("\n---", 1)[0] if f.is_file() else "" for f in files]
    return [m.group(1) if (m := _EPIC_STATUS.search(head)) else "" for head in heads]


def counts(root: Path, initiative: str) -> dict[str, int]:
    """One initiative's ``done``, closed ``epics``, ``open``, ``blocked`` and ``built`` (a ``dropped`` story in none)."""
    leaves = [row.status for row in ticket_tree.read_statuses(root, initiative) if row.type in LEAF_TYPES]
    held = {key: leaves.count(key) for key in ("done", "blocked", "built")}
    held["open"] = sum(1 for status in leaves if status not in _NOT_OPEN)
    return held | {"epics": epic_statuses(root, initiative).count("done")}


def roadmap(root: Path) -> dict[str, dict]:
    """The ``ROADMAP_CHECKS`` values, counted by ``scripts/docs_roadmap.py`` (this checkout's) from ``root``."""
    sys.path.insert(0, str(ROOT / "scripts"))
    from docs_roadmap import roadmap_data

    data = roadmap_data(root)
    latest = data["quarters"][-1] if data["quarters"] else None
    shipped = sum(1 for row in data["shipped"] if row["quarter"] == latest)
    return {
        "roadmap_shipped_latest": {"value": f"{shipped:,} ({latest})" if latest else "0"},
        "roadmap_ready": {"value": f"{len(data['ready']):,}"},
        "roadmap_epics": {"value": f"{len(data['now']):,} / {len(data['next']):,}"},
        "roadmap_blocked": {"value": f"{len(data['blocked']):,}"},
    }


def emit(doc: dict, packages: Path, root: Path) -> dict[str, dict[str, dict]]:
    """The measured value of every ``check:`` figure, shaped as the dossier shows it: ``{check key: {section id:
    {"value": ..., "files": ...}}}`` (``fleet`` for the hero's; ``rows`` keyed by a checked table row's ``section:``).
    Raises ``ValueError`` naming an unknown key, a section whose package or initiative is missing, or an unnamed row."""
    memo: dict[str, dict] = {}
    roadmap_memo: dict[str, dict] = {}
    tallies: dict[str, dict[str, int]] = {}

    def facts(section_id: str, where: str, known: tuple[str, ...] = STATIONS) -> dict:
        pkg_dir = packages / f"pyforge-{section_id}"
        if section_id not in known or not pkg_dir.is_dir():
            raise ValueError(f"{where}: no package {pkg_dir} to measure")
        return memo.setdefault(section_id, measure(pkg_dir))

    def tally(initiative: str, where: str) -> dict[str, int]:
        if initiative not in tallies:
            try:
                tallies[initiative] = counts(root, initiative)
            except (ticket_tree.TicketTreeError, OSError, tomllib.TOMLDecodeError) as exc:
                raise ValueError(f"{where}: {exc}") from exc
        return tallies[initiative]

    def ledger(section_id: str, where: str) -> dict[str, int]:
        folder = planning_store.initiative_dir(root, section_id) if section_id in STATIONS else None
        if folder is None or not folder.is_dir():
            raise ValueError(f"{where}: no initiative {folder or section_id} to count")
        return tally(section_id, where)

    def shown(kind: str, section_id: str) -> dict:
        where = f"check {kind!r} in section {section_id!r}"
        if kind in ("stories_epics", "stories_open", "stories_built"):
            held = ledger(section_id, where)
            pair = {"stories_epics": ("done", "epics"), "stories_open": ("open", "blocked")}.get(kind, ("built",))
            return {"value": " / ".join(f"{held[key]:,}" for key in pair)}
        m = facts(section_id, where)
        if kind != "python_floor":
            return {"value": f"{m[kind]:,}", **({"files": m["src_files"]} if kind == "src_lines" else {})}
        floor = re.search(r"\d+\.\d+", m["requires_python"])
        return {"value": f"py{floor.group(0)}" if floor else m["requires_python"]}

    out: dict[str, dict[str, dict]] = {}
    for section in doc["sections"]:
        sid = section["id"]
        for block in section.get("blocks", []):
            if block.get("type") == "stats":
                for kind in [s["check"] for s in block.get("stats", []) if s.get("check")]:
                    if kind in ROADMAP_CHECKS:
                        roadmap_memo = roadmap_memo or roadmap(root)
                        out.setdefault(kind, {})[sid] = roadmap_memo[kind]
                        continue
                    if kind not in SECTION_CHECKS:
                        raise ValueError(f"unknown check {kind!r} in section {sid!r}")
                    out.setdefault(kind, {})[sid] = shown(kind, sid)
            elif block.get("type") == "table" and "check" in block:
                if block["check"] != TABLE_CHECK:
                    raise ValueError(f"unknown check {block['check']!r} on a table in section {sid!r}")
                for row in block.get("rows", []):
                    if not row.get("section"):
                        raise ValueError(f"checked table in section {sid!r}: row {row['cells'][0]!r} has no section:")
                    where = f"table row section {row['section']!r} in section {sid!r}"
                    m = facts(row["section"], where, (*STATIONS, CORE))
                    out.setdefault("rows", {})[row["section"]] = {"value": f"{m['src_lines']:,}", "files": m["src_files"]}
    stations = [s["id"] for s in doc["sections"] if s["id"] in STATIONS]
    for kind in [s["check"] for s in doc.get("stats", []) if s.get("check")]:
        if kind not in FLEET_CHECKS:
            raise ValueError(f"unknown check {kind!r} in the hero stats")
        if kind == "fleet_stories_epics":
            for sid in stations:  # a station section whose initiative is missing is refused, naming the section
                ledger(sid, f"check {kind!r} in section {sid!r}")
            names = [n for n in planning_store.initiatives() if planning_store.initiative_dir(root, n).is_dir()]
            held = [tally(name, f"check {kind!r} in initiative {name!r}") for name in names]
            value = f"{sum(c['done'] for c in held):,} / {sum(c['epics'] for c in held):,}"
        else:  # every station section is measured, so a missing package is refused before it is counted
            measured = [facts(sid, f"check {kind!r} in section {sid!r}") for sid in stations]
            if kind == "stations":
                value = str(len(measured))
            else:
                value = f"~{round(sum(m[kind.removeprefix('fleet_')] for m in measured) / 1000)}K"
        out[kind] = {"fleet": {"value": value}}
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--content", default=str(ROOT / "docs-site" / "src" / "content" / "dossier" / "dossier.yml"))
    ap.add_argument("--root", type=Path, default=ROOT, help="the tree to measure (default: this repository)")
    ap.add_argument("--emit", metavar="PATH", required=True, help="write the measured values as JSON to PATH ('-': stdout)")
    args = ap.parse_args(argv)
    doc = yaml.safe_load(Path(args.content).read_text(encoding="utf-8"))
    try:
        measured = emit(doc, args.root / "src" / "shared" / "packages", args.root)
    except ValueError as exc:
        print(f"verify_claims: {exc}", file=sys.stderr)
        return 2
    payload = json.dumps(measured, indent=2, sort_keys=True) + "\n"
    sys.stdout.write(payload) if args.emit == "-" else Path(args.emit).write_text(payload, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
