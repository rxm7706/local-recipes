"""Generator: ``docs/reference/roadmap.md`` from the tracked Specs and ledgers
(herald Story 67.8, spec-pyforge-herald CAP-65 and FR-16.2; registered in
``docs/map.yaml`` by spec-pyforge-doctor Story 74.2, CAP-84).

The roadmap is the one herald output that shows progression (CAP-65's one
stated exception): the capabilities shipped per quarter, beside what is being
built now, what is next, what is blocked, the capabilities a Spec marks
``ready`` and the open deferred work. Every figure is counted from tracked
files when the page is generated; nothing below is typed by hand:

- **Shipped by quarter** -- each Spec's capability definition lines (a bold
  ``- **CAP-N`` bullet or a ``CAP-N`` / ``HER-N`` heading, ranges excluded,
  the rule of ``scripts/deck_facts.py``) whose first marker is
  ``(shipped <date>``, by the calendar quarter of that date. A Spec is a
  ``SPEC.md`` under a station's ``planning-artifacts/specs/spec-*/`` (the
  station is the project that holds it) or under ``docs/governance/spec-*/``.
- **Ready** -- the same lines whose first marker is ``(ready <date>``.
- **Now, next, blocked** -- each station's tracked
  ``sprint-status-ledger.yaml``, read by epic so that a story landing inside
  an epic does not move the page: an epic with an open story is *now* when a
  story is started (``ready-for-dev``, ``in-progress``, ``review``), when one
  is done or when the epic key reads ``in-progress``; *next* when every open
  story is ``backlog``. Each ``blocked`` story is listed. Epic titles come from
  the station's ``epics.md`` headings.
- **Open deferred work** -- each station's tracked ``deferred-work-ledger.md``,
  counted by ``scripts/fleet_scan.py``'s rule (an entry heading, its first
  ``status:``; ``done``, ``closed``, ``superseded`` or ``resolved`` close it).

Static reads only (no git call, no station CLI), so ``--emit`` serves the
docs site's build (``/status/``, the dossier's campaign verbs through
``docs-site/scripts/verify_claims.py``, and the roadmap deck) from the same
data the page is written from.

Usage::

    python scripts/docs_roadmap.py            # regenerate + write + stamp
    python scripts/docs_roadmap.py --check    # exit 0 if current, 1 if stale
    python scripts/docs_roadmap.py --emit -   # the data, as JSON, on stdout
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _docs_gen_common as common

PAGE_REL = "reference/roadmap.md"
GENERATOR_REL = "scripts/docs_roadmap.py"
TASK_NAME = "docs-roadmap"

ROSTER_REL = "docs/governance/guild-roster.json"
PROJECTS_REL = "_bmad-output/projects"
GOVERNANCE_REL = "docs/governance"
GOVERNANCE = "governance"

# A capability DEFINITION line, never a prose mention (scripts/deck_facts.py's rule).
_CAP_DEF = re.compile(r"^\s*(?:-\s*\*\*|#+\s*\*{0,2})(CAP|HER)-(\d+)(?:\.\.(?:CAP-|HER-)?(\d+))?\b")
# The line's first marker (CHAIN-STANDARD section 4: shipped, ready, retired).
_CAP_MARKER = re.compile(r"\((shipped|ready|retired) (\d{4})-(\d{2})-(\d{2})")
# The title after the id: `- **CAP-2 — releases are proclaimed.** ← ...` -> `releases are proclaimed`.
_CAP_TITLE = re.compile(r"^\s*(?:-\s*\*\*|#+\s*\*{0,2})(?:CAP|HER)-\d+\s*(?:[—:-]\s*)?(.*?)(?:\*\*|$)")
_STORY = re.compile(r"(\d+)-(\d+)-(.+)")
_EPIC = re.compile(r"epic-(\d+)")
_EPIC_HEADING = re.compile(r"^(#{2,3})\s+Epic\s+(\d+)\s*[:—-]\s*(.+?)\s*$", re.MULTILINE)
_TRAILING_PAREN = re.compile(r"\s*\([^()]*\)\s*$")
STARTED = ("ready-for-dev", "in-progress", "review")
# scripts/fleet_scan.py's deferred-work rule (scan_deferred).
_DW_HEAD = re.compile(r"^#{2,4}\s+(DW-[A-Za-z0-9][A-Za-z0-9-]*)", re.MULTILINE)
_DW_STATUS = re.compile(r"^\s*status:\s*(\S.*?)\s*$", re.MULTILINE)
_DW_CLOSED = ("done", "closed", "superseded", "resolved")


def stations(root: Path) -> list[str]:
    """The guild roster's station names, sorted; a tree with no roster (a fixture) counts its ``pyforge-*`` projects."""
    roster = root / ROSTER_REL
    if roster.is_file():
        return sorted(json.loads(roster.read_text(encoding="utf-8"))["stations"])
    projects = root / PROJECTS_REL
    found = projects.glob("pyforge-*") if projects.is_dir() else []
    return sorted(p.name.removeprefix("pyforge-") for p in found if p.is_dir())


def spec_files(root: Path, roster: list[str]) -> list[tuple[str, str, Path]]:
    """``(station, spec name, SPEC.md)`` for every Spec folder, governance last."""
    out = []
    for st in roster:
        specs = root / PROJECTS_REL / f"pyforge-{st}" / "planning-artifacts" / "specs"
        out += [(st, p.parent.name, p) for p in sorted(specs.glob("spec-*/SPEC.md"))]
    out += [(GOVERNANCE, p.parent.name, p) for p in sorted((root / GOVERNANCE_REL).glob("spec-*/SPEC.md"))]
    return out


def _body(text: str) -> list[str]:
    lines = text.splitlines()
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                return lines[i + 1 :]
    return lines


def capabilities(text: str) -> list[dict]:
    """Each marked capability definition line: id, marker, date, title (an id's first marked line wins)."""
    seen: set[str] = set()
    out = []
    for ln in _body(text):
        m = _CAP_DEF.match(ln)
        marker = _CAP_MARKER.search(ln) if m and not m.group(3) else None
        if not marker:
            continue
        cid = f"{m.group(1)}-{int(m.group(2))}"
        if cid in seen:
            continue
        seen.add(cid)
        title = _CAP_TITLE.match(ln)
        out.append({
            "id": cid,
            "marker": marker.group(1),
            "date": f"{marker.group(2)}-{marker.group(3)}-{marker.group(4)}",
            "title": (title.group(1).strip().rstrip(".") if title else ""),
        })
    return out


def quarter(date: str) -> str:
    return f"{date[:4]}-Q{(int(date[5:7]) - 1) // 3 + 1}"


def _ledger(root: Path, st: str) -> dict[str, str]:
    path = root / PROJECTS_REL / f"pyforge-{st}" / "planning-artifacts" / "sprint-status-ledger.yaml"
    if not path.is_file():
        return {}
    status = (yaml.safe_load(path.read_text(encoding="utf-8")) or {}).get("development_status") or {}
    return {str(k): str(v) for k, v in status.items()}


def _epic_titles(root: Path, st: str) -> dict[int, str]:
    """``{epic number: title}`` from the station's ``epics.md``: the ``## Epic N`` heading, else the first ``###``."""
    path = root / PROJECTS_REL / f"pyforge-{st}" / "planning-artifacts" / "epics.md"
    titles: dict[int, tuple[int, str]] = {}
    if path.is_file():
        for m in _EPIC_HEADING.finditer(path.read_text(encoding="utf-8")):
            level, num = len(m.group(1)), int(m.group(2))
            title = _TRAILING_PAREN.sub("", m.group(3)).strip()
            if num not in titles or level < titles[num][0]:
                titles[num] = (level, title)
    return {num: title for num, (_, title) in titles.items()}


def work(root: Path, st: str) -> dict[str, list[dict]]:
    """The station's epics *now* and *next*, and its blocked stories, from its tracked ledger."""
    status = _ledger(root, st)
    titles = _epic_titles(root, st)
    epics: dict[int, list[str]] = defaultdict(list)
    blocked = []
    for key, value in status.items():
        m = _STORY.fullmatch(key)
        if not m:
            continue
        epics[int(m.group(1))].append(value)
        if value == "blocked":
            blocked.append({"story": f"{m.group(1)}.{m.group(2)}", "key": key,
                            "title": m.group(3).replace("-", " ")})
    now, nxt = [], []
    for num in sorted(epics):
        values = epics[num]
        open_ = [v for v in values if v not in ("done", "blocked")]
        if not open_:
            continue
        row = {"epic": num, "title": titles.get(num, "")}
        started = any(v in STARTED for v in open_) or "done" in values or status.get(f"epic-{num}") == "in-progress"
        (now if started else nxt).append(row)
    blocked.sort(key=lambda b: tuple(int(x) for x in b["story"].split(".")))
    return {"now": now, "next": nxt, "blocked": blocked}


def deferred_open(root: Path, st: str) -> int:
    path = root / PROJECTS_REL / f"pyforge-{st}" / "planning-artifacts" / "deferred-work-ledger.md"
    if not path.is_file():
        return 0
    text = path.read_text(encoding="utf-8")
    heads = [m.start() for m in _DW_HEAD.finditer(text)] + [len(text)]
    count = 0
    for start, end in zip(heads, heads[1:]):
        sm = _DW_STATUS.search(text[start:end])
        if not (sm.group(1) if sm else "open").strip().lower().startswith(_DW_CLOSED):
            count += 1
    return count


def roadmap_data(root: Path) -> dict:
    """Everything the page, ``/status/``, the dossier and the roadmap deck show, read from ``root``."""
    roster = stations(root)
    shipped, ready = [], []
    for st, spec, path in spec_files(root, roster):
        for cap in capabilities(path.read_text(encoding="utf-8")):
            row = {"station": st, "spec": spec, "id": cap["id"], "title": cap["title"], "date": cap["date"]}
            if cap["marker"] == "shipped":
                shipped.append({**row, "quarter": quarter(cap["date"])})
            elif cap["marker"] == "ready":
                ready.append(row)
    quarters = sorted({row["quarter"] for row in shipped})
    rows = [*roster, GOVERNANCE]
    by_quarter = {
        st: {q: sum(1 for r in shipped if r["station"] == st and r["quarter"] == q) for q in quarters} for st in rows
    }
    by_quarter = {st: counts for st, counts in by_quarter.items() if any(counts.values())}
    per_station = {st: work(root, st) for st in roster}
    return {
        "stations": roster,
        "quarters": quarters,
        "shipped_by_quarter": by_quarter,
        "shipped": shipped,
        "ready": ready,
        "now": [{"station": st, **row} for st in roster for row in per_station[st]["now"]],
        "next": [{"station": st, **row} for st in roster for row in per_station[st]["next"]],
        "blocked": [{"station": st, **row} for st in roster for row in per_station[st]["blocked"]],
        "deferred_open": {st: deferred_open(root, st) for st in roster},
    }


def _cell(text: str) -> str:
    return text.replace("|", "\\|")


def render(root: Path, stamp: dict[str, str]) -> str:
    data = roadmap_data(root)
    quarters = data["quarters"]
    lines = [
        common.render_header(GENERATOR_REL, TASK_NAME, stamp),
        "",
        "# Roadmap",
        "",
        "What the fleet has shipped, quarter by quarter, and what it is building now, next and not at all until",
        "someone unblocks it. Every figure on this page is counted from tracked files when the page is generated:",
        "the capability markers of each Spec (`(shipped <date>)`, `(ready <date>)`), each station's",
        "`sprint-status-ledger.yaml`, its `epics.md` headings and its `deferred-work-ledger.md`. The docs site's",
        "Status page, its roadmap deck and the dossier's campaign verbs read the same data.",
        "",
        "This is the one herald output that tells history: the progression by quarter. Everything else on it is the",
        "present.",
        "",
        "## Shipped by quarter",
        "",
        "Capabilities whose Spec marks them `(shipped <date>)`, by the calendar quarter of that date. A station's row",
        "counts every Spec its project holds; `governance` counts the Specs under `docs/governance/`.",
        "",
        "| Station | " + " | ".join(quarters) + " | Total |",
        "|---|" + "---:|" * (len(quarters) + 1),
    ]
    totals = dict.fromkeys(quarters, 0)
    for st, counts in data["shipped_by_quarter"].items():
        for q in quarters:
            totals[q] += counts[q]
        lines.append(f"| {st} | " + " | ".join(str(counts[q] or "") for q in quarters) + f" | {sum(counts.values())} |")
    lines.append("| **all** | " + " | ".join(f"**{totals[q]}**" for q in quarters) + f" | **{sum(totals.values())}** |")
    lines.append("")
    for q in reversed(quarters):
        lines += [f"### {q}", ""]
        by_spec: dict[tuple[str, str], list[str]] = defaultdict(list)
        for row in data["shipped"]:
            if row["quarter"] == q:
                by_spec[(row["station"], row["spec"])].append(row["id"])
        for (st, spec), ids in sorted(by_spec.items()):
            ordered = sorted(ids, key=lambda i: (i.split("-")[0], int(i.split("-")[1])))
            lines.append(f"- **{st}** `{spec}` ({len(ids)}): {', '.join(ordered)}")
        lines.append("")
    lines += [
        "## Now",
        "",
        "Epics with an open story where work has started: a story is `ready-for-dev`, `in-progress`, `review` or",
        "`done`, or the epic's own ledger key reads `in-progress`.",
        "",
    ]
    lines += _epic_table(data["now"])
    lines += [
        "## Next",
        "",
        "Epics whose every open story is `backlog`.",
        "",
    ]
    lines += _epic_table(data["next"])
    lines += [
        "## Blocked",
        "",
        "Stories whose ledger row reads `blocked`. Only the operator moves one.",
        "",
    ]
    if data["blocked"]:
        lines += ["| Station | Story | Title |", "|---|---|---|"]
        lines += [f"| {b['station']} | {b['story']} | {_cell(b['title'])} |" for b in data["blocked"]]
    else:
        lines.append("No story is blocked.")
    lines += [
        "",
        "## Ready capabilities",
        "",
        "Capabilities a Spec marks `(ready <date>)`: contracted, and not yet met.",
        "",
    ]
    if data["ready"]:
        lines += ["| Station | Spec | Capability | Title |", "|---|---|---|---|"]
        lines += [
            f"| {r['station']} | `{r['spec']}` | {r['id']} | {_cell(r['title'])} |"
            for r in sorted(data["ready"], key=lambda r: (r["station"], r["spec"], int(r["id"].split("-")[1])))
        ]
    else:
        lines.append("No capability is marked ready.")
    lines += [
        "",
        "## Open deferred work",
        "",
        "Entries of each station's `deferred-work-ledger.md` whose status does not close them.",
        "",
        "| Station | Open entries |",
        "|---|---:|",
    ]
    lines += [f"| {st} | {n} |" for st, n in data["deferred_open"].items()]
    lines.append(f"| **all** | **{sum(data['deferred_open'].values())}** |")
    lines.append("")
    return "\n".join(lines).rstrip("\n") + "\n"


def _epic_table(rows: list[dict]) -> list[str]:
    if not rows:
        return ["None.", ""]
    out = ["| Station | Epic | Title |", "|---|---:|---|"]
    out += [f"| {r['station']} | {r['epic']} | {_cell(r['title'])} |" for r in rows]
    return [*out, ""]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true", help="report staleness; never write")
    parser.add_argument("--emit", metavar="PATH", help="write the data as JSON to PATH ('-': stdout); never the page")
    common.configure_root_argument(parser)
    args = parser.parse_args(argv)

    root = common.resolve_root(args)
    if args.emit:
        payload = json.dumps(roadmap_data(root), indent=2, sort_keys=True) + "\n"
        if args.emit == "-":
            sys.stdout.write(payload)
        else:
            Path(args.emit).write_text(payload, encoding="utf-8")
        return 0
    stamp, content = common.stamped_render(root, PAGE_REL, lambda stamp: render(root, stamp))
    return common.write_generated_page(root, PAGE_REL, content, check=args.check, stamp=stamp)


if __name__ == "__main__":
    sys.exit(main())
