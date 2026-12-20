#!/usr/bin/env python3
"""Memlog fidelity: the foundry seed is whole (Epic 44.13; re-pointed to the v7 store by steward Story 165.7,
STEWRD-CAP-198).

The seed B is rebuilt from is the Dream, the station's initiative ticket and that ticket's `.memlog.md` (operator
ruling 2026-12-07 (as)), with the memlogs archived before the move (`archive/**/.memlog.md`), which stay in it as
they are; an archived `SPEC.md` is history, not seed. A Spec's capabilities are requirement lines of the ticket
since the fold (steward Story 164.4), so nothing is re-rendered from a memlog any more: a capability changes by its
decision on the initiative's `.memlog.md` first, then its requirement line through `bmad-agent-po` (operator ruling
2026-12-06 (n)).

This tool checks the deterministic half: for each of the nine initiatives (`pyforge.core.planning_store`) the ticket
exists, its `.memlog.md` sits beside it and every Dream its frontmatter's `owner-dream` names exists (a station's own
Dream, `docs/dreams/pyforge-<station>.md`, when it names none); and each dated architecture spine of an initiative
(`architecture-<name>-<YYYY-MM-DD>/`, the v6 spine folders the conversion carried) keeps its `.memlog.md`. With
`--compare` it diffs a scratch copy of each inventoried file against the live one. It does not judge currency or
capability coverage; those are scribe's and doctor's.

Usage:
  python scripts/memlog_fidelity_check.py              # inventory (default)
  python scripts/memlog_fidelity_check.py --json
  python scripts/memlog_fidelity_check.py --compare SCRATCH_ROOT
  python scripts/memlog_fidelity_check.py --invoke-hints
  python scripts/memlog_fidelity_check.py --root PATH --station steward

Exit codes: 0 = the seed is whole; 1 = findings, or byte drift under ``--compare``.
"""

from __future__ import annotations

import argparse
import difflib
import hashlib
import json
import re
import sys
from dataclasses import asdict, dataclass, field
from pathlib import Path

# The check runs where pyforge-core is not installed (pyforge-ci, where its test runs it); the resolver uses only the
# standard library, so it is loaded from the tree.
_CORE_SRC = (
    Path(__file__).resolve().parent.parent
    / "src"
    / "shared"
    / "packages"
    / "pyforge-core"
    / "src"
)
if str(_CORE_SRC) not in sys.path:
    sys.path.insert(0, str(_CORE_SRC))

from pyforge.core import planning_store

DETECTOR = {"scope": "repo"}

ROOT = Path(__file__).resolve().parent.parent
MEMLOG = ".memlog.md"
DREAMS = Path("docs/dreams")
#: A dated architecture folder: the v6 spine folders (`architecture/<name>-<date>/`) the conversion carried.
_SPINE_DIR = re.compile(r"^architecture-.+-\d{4}-\d{2}-\d{2}$")
_FENCE = "---"
_OWNER_DREAM = re.compile(r"^owner-dream:[ \t]*$")
_MAPPING_LINE = re.compile(r"^[ \t]+[^:#]+:[ \t]*(?P<value>.+?)[ \t]*$")


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


@dataclass
class ArtifactRow:
    kind: str  # "ticket" | "spine"
    initiative: str
    rel_dir: str
    live_path: str
    memlog_path: str | None
    memlog_present: bool
    live_present: bool = True
    dreams: list[str] = field(default_factory=list)
    missing_dreams: list[str] = field(default_factory=list)
    live_sha256: str | None = None
    scratch_path: str | None = None
    scratch_sha256: str | None = None
    byte_equivalent: bool | None = None
    diff_lines: int | None = None
    notes: list[str] = field(default_factory=list)


def _rel(root: Path, path: Path) -> str:
    return path.relative_to(root).as_posix()


def owner_dreams(text: str) -> list[str]:
    """The Dream paths a ticket's frontmatter names under `owner-dream` (a block mapping by Spec slug), in order."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != _FENCE:
        return []
    dreams: list[str] = []
    inside = False
    for line in lines[1:]:
        if line.strip() == _FENCE:
            break
        if _OWNER_DREAM.match(line):
            inside = True
            continue
        hit = _MAPPING_LINE.match(line) if inside else None
        if hit is None:
            inside = False
            continue
        value = hit.group("value").strip().strip("\"'")
        if value and value not in dreams:
            dreams.append(value)
    return dreams


def _row(root: Path, kind: str, initiative: str, live: Path) -> ArtifactRow:
    memlog = live.parent / MEMLOG
    return ArtifactRow(
        kind=kind,
        initiative=initiative,
        rel_dir=_rel(root, live.parent),
        live_path=_rel(root, live),
        memlog_path=_rel(root, memlog) if memlog.is_file() else None,
        memlog_present=memlog.is_file(),
        live_present=live.is_file(),
        live_sha256=_sha256(live) if live.is_file() else None,
    )


def discover(root: Path, initiatives: list[str]) -> list[ArtifactRow]:
    """Each initiative's ticket (with its Dreams) and each dated spine, in the resolver's initiative order; an
    initiative whose folder the store does not hold is not read (the live test holds that this checkout has nine)."""
    rows: list[ArtifactRow] = []
    for initiative in initiatives:
        folder = planning_store.initiative_dir(root, initiative)
        if not folder.is_dir():
            continue
        ticket = _row(root, "ticket", initiative, folder / f"{folder.name}.md")
        if ticket.live_present:
            named = owner_dreams(
                (folder / f"{folder.name}.md").read_text(encoding="utf-8")
            )
            if not named and initiative != "guild":
                named = [(DREAMS / f"pyforge-{initiative}.md").as_posix()]
            ticket.dreams = named
            ticket.missing_dreams = [
                dream for dream in named if not (root / dream).is_file()
            ]
        rows.append(ticket)
        for spine_dir in sorted(
            p
            for p in folder.glob("architecture-*")
            if p.is_dir() and _SPINE_DIR.match(p.name)
        ):
            rows.append(
                _row(root, "spine", initiative, spine_dir / f"{spine_dir.name}.md")
            )
    return rows


def _scratch_path(scratch_root: Path, live_rel: str) -> Path | None:
    """The scratch copy of a live file: its repository-relative path under the scratch root, else its basename."""
    for candidate in (scratch_root / live_rel, scratch_root / Path(live_rel).name):
        if candidate.is_file():
            return candidate
    return None


def _compare_rows(root: Path, rows: list[ArtifactRow], scratch_root: Path) -> None:
    for row in rows:
        scratch = (
            _scratch_path(scratch_root, row.live_path) if row.live_present else None
        )
        if scratch is None:
            row.notes.append("scratch copy missing")
            row.byte_equivalent = False
            continue
        row.scratch_path = scratch.as_posix()
        row.scratch_sha256 = _sha256(scratch)
        row.byte_equivalent = row.live_sha256 == row.scratch_sha256
        if not row.byte_equivalent:
            live_text = (
                (root / row.live_path)
                .read_text(encoding="utf-8")
                .splitlines(keepends=True)
            )
            scratch_text = scratch.read_text(encoding="utf-8").splitlines(keepends=True)
            row.diff_lines = sum(
                1
                for _ in difflib.unified_diff(
                    live_text, scratch_text, fromfile="live", tofile="scratch", n=0
                )
            )


def structural_findings(rows: list[ArtifactRow]) -> list[str]:
    findings: list[str] = []
    for row in rows:
        name = (
            row.initiative
            if row.kind == "ticket"
            else f"{row.initiative}/{Path(row.rel_dir).name}"
        )
        if not row.live_present:
            findings.append(f"missing-{row.kind}: {name} (live={row.live_path})")
            continue
        if not row.memlog_present:
            findings.append(f"missing-memlog: {row.kind} {name} (live={row.live_path})")
        findings.extend(
            f"missing-dream: ticket {name} names {dream}"
            for dream in row.missing_dreams
        )
    return findings


def _invoke_hints() -> str:
    folder = (
        planning_store.initiative_dir(Path(), "steward")
        .as_posix()
        .removesuffix("steward")
        + "<station>"
    )
    return "\n".join(
        [
            "# Change a capability on the v7 store (operator rulings 2026-12-06 (n) and 2026-12-07 (as)).",
            "# The seed is the Dream, the initiative ticket and its memlog; nothing is re-rendered from it.",
            "",
            "export BMAD_ACTIVE_PROJECT=pyforge-<station>",
            "",
            f"# 1. The decision first: append one dated line to {folder}/{MEMLOG} (append-only).",
            f"# 2. Then the requirement line `- <PREFIX>-CAP-<n>: ...` of {folder}/<ticket>.md, through bmad-agent-po.",
            "# 3. Check the seed is whole:",
            "python scripts/memlog_fidelity_check.py --station <station>",
            "",
            "# Compare a scratch copy of the tickets and spines with the live files:",
            'python scripts/memlog_fidelity_check.py --compare "$SCRATCH"',
        ]
    )


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    ap.add_argument("--json", action="store_true", help="machine-readable report")
    ap.add_argument(
        "--root",
        type=Path,
        default=ROOT,
        help="the checkout to read (default: this one)",
    )
    ap.add_argument(
        "--compare",
        metavar="SCRATCH_ROOT",
        type=Path,
        help="diff scratch copies of the tickets and spines against the live files",
    )
    ap.add_argument(
        "--invoke-hints",
        action="store_true",
        help="print the route a capability changes by on v7",
    )
    ap.add_argument(
        "--station",
        action="append",
        metavar="NAME",
        help="limit the inventory to one initiative (a station, short or pyforge- form, or guild; repeatable)",
    )
    args = ap.parse_args(argv)

    if args.invoke_hints:
        print(_invoke_hints())
        return 0

    root = args.root.resolve()
    wanted = set(planning_store.initiatives())
    if args.station:
        names = {
            "guild"
            if name == "guild"
            else planning_store.initiative_dir(root, name).name
            for name in args.station
        }
        wanted = {
            name
            for name in wanted
            if planning_store.initiative_dir(root, name).name in names or name in names
        }
    initiatives = [name for name in planning_store.initiatives() if name in wanted]
    rows = discover(root, initiatives)

    if args.compare:
        scratch = args.compare.resolve()
        if not scratch.is_dir():
            print(f"ERROR: scratch root not a directory: {scratch}", file=sys.stderr)
            return 1
        _compare_rows(root, rows, scratch)

    findings = structural_findings(rows)
    summary = {
        "initiatives": initiatives,
        "ticket_count": sum(1 for r in rows if r.kind == "ticket" and r.live_present),
        "spine_count": sum(1 for r in rows if r.kind == "spine"),
        "missing_memlog": sum(
            1 for r in rows if r.live_present and not r.memlog_present
        ),
        "compare_mode": args.compare is not None,
        "byte_equivalent": sum(1 for r in rows if r.byte_equivalent is True),
        "byte_drift": sum(1 for r in rows if r.byte_equivalent is False),
        "findings": findings,
        "artifacts": [asdict(r) for r in rows],
    }

    if args.json:
        print(json.dumps(summary, indent=2, sort_keys=True))
    else:
        print(
            f"memlog-fidelity: {summary['ticket_count']} initiative tickets, "
            f"{summary['spine_count']} dated spines across {len(initiatives)} initiative(s)"
        )
        print(f"  missing memlog: {summary['missing_memlog']}")
        if args.compare:
            print(
                f"  byte-equivalent: {summary['byte_equivalent']}, drift: {summary['byte_drift']}"
            )
        for msg in findings:
            print(f"  FINDING: {msg}")
        if args.compare:
            for row in rows:
                if row.byte_equivalent is False:
                    print(
                        f"  DRIFT: {row.live_path} (diff_lines={row.diff_lines}, scratch={row.scratch_path})"
                    )

    if findings or (args.compare and summary["byte_drift"]):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
