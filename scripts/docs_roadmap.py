"""Generator: ``docs/reference/roadmap.md`` from the ticket tree and the capability id map
(herald Story 67.8, HERALD-CAP-65 and FR-16.2; re-pointed at the BMAD v7 store by herald
Story 74.1, FR-17.1; registered in ``docs/map.yaml`` by spec-pyforge-doctor Story 74.2, DOCTOR-CAP-84).

The roadmap is the one herald output that shows progression (CAP-65's one
stated exception): the capabilities shipped per quarter, beside what is being
built now, what is next, what is built and waits to be marked done, what is
blocked, the capabilities marked ``ready`` and the open deferred work. Every
figure is counted from tracked files when the page is generated; nothing below
is typed by hand:

- **Shipped by quarter** -- each initiative's capability lines (a
  ``- <PREFIX>-CAP-<n>:`` line of its ticket; a requirement line a conversion
  derived from a PRD, ``<PREFIX>-REQ-<n>`` or ``R<n>``, is none), each read
  with the dated marker the capability id map keeps for its id
  (``docs/foundry/capability-id-map.yaml``, steward Story 164.4, read as data),
  by the calendar quarter of the marker's first ``(shipped <date>``. The map's
  ``prefixes`` name the Spec each prefix stands for, which tells the Specs of
  one initiative apart. A station's row counts its own initiative;
  ``governance`` counts the guild's, which holds the four governance Specs.
- **Ready** -- the capabilities whose marker opens ``(ready <date>``.
- **Now, next, built, blocked** -- each initiative's plan statuses
  (``pyforge.core.ticket_tree.read_statuses``), read by epic so that a story
  landing inside an epic does not move the page. An open story is neither
  ``done``, ``blocked``, ``built`` nor ``dropped``; an epic with one is *now*
  when an open story is started (``ready-for-dev``, ``in-progress``,
  ``in-review``), when a story of it is ``built`` or ``done`` or when the
  epic's own status reads ``in-progress``, and *next* otherwise. Stories at
  ``built`` are listed apart with their count and are never started or done
  (operator ruling 2026-12-07 (aw)); a ``dropped`` story is in no figure. Epic
  titles come from the initiative's breakdown.
- **Open deferred work** -- each initiative's ``deferred-work-ledger.md``,
  counted by ``scripts/fleet_scan.py``'s rule (an entry heading, its first
  ``status:``; ``done``, ``closed``, ``superseded`` or ``resolved`` close it).

Every path under the store comes from ``pyforge.core.planning_store``, which
this script loads, with ``pyforge.core.ticket_tree``, from the checkout it sits
in: both import only the standard library, so the ``site`` environment needs
nothing beyond PyYAML. Static reads only (no git call, no station CLI, no
process), so ``--emit`` serves the docs site's build (``/status/``, the
dossier's campaign verbs through ``docs-site/scripts/verify_claims.py``, and
the roadmap deck) from the same data the page is written from.

Usage::

    python scripts/docs_roadmap.py            # regenerate + write + stamp
    python scripts/docs_roadmap.py --check    # gate on: exit 0; gate off: exit 0 if current, 1 if stale
    python scripts/docs_roadmap.py --emit -   # the data, as JSON, on stdout
    python scripts/docs_roadmap.py --render - # the current page, on stdout; never writes
                                          # a tree with no .git still renders (fixture trees)
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import tomllib
from collections import defaultdict
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _docs_gen_common as common

_CORE_SRC = Path(__file__).resolve().parent.parent / "src" / "shared" / "packages" / "pyforge-core" / "src"
if _CORE_SRC.is_dir() and str(_CORE_SRC) not in sys.path:
    sys.path.insert(0, str(_CORE_SRC))

from pyforge.core import planning_store, ticket_tree
from pyforge.core.flags import read_boolean

GATE_ROADMAP_FLAG = "pyforge.herald.gate.roadmap"

PAGE_REL = "reference/roadmap.md"
GENERATOR_REL = "scripts/docs_roadmap.py"
TASK_NAME = "docs-roadmap"

ROSTER_REL = "docs/governance/guild-roster.json"
ID_MAP_REL = "docs/foundry/capability-id-map.yaml"
GUILD = "guild"
GOVERNANCE = "governance"
BREAKDOWN = ("tickets", "tickets.toml")
DEFERRED_WORK = "deferred-work-ledger.md"

# A capability line of an initiative's ticket: its prefixed id. `REQ` ids and `R<n>` never match.
_CAP_LINE = re.compile(r"^- (?P<id>[A-Z][A-Z0-9]*-CAP-\d+):", re.MULTILINE)
# The first status marker of the map's dated marker; the first of an id wins.
_CAP_MARKER = re.compile(r"\((shipped|ready|retired) (\d{4})-(\d{2})-(\d{2})")
_TRAILING_PAREN = re.compile(r"\s*\([^()]*\)\s*$")
_FRONTMATTER_STATUS = re.compile(r"^status:\s*['\"]?([a-z-]+)", re.MULTILINE)
STARTED = ("ready-for-dev", "in-progress", "in-review")
CLOSED = ("done", "blocked", "built", "dropped")

_DW_HEAD = re.compile(r"^#{2,4}\s+(DW-[A-Za-z0-9][A-Za-z0-9-]*)", re.MULTILINE)
_DW_STATUS = re.compile(r"^\s*status:\s*(\S.*?)\s*$", re.MULTILINE)
_DW_CLOSED = ("done", "closed", "superseded", "resolved")


def stations(root: Path) -> list[str]:
    """The guild roster's station names, sorted; a tree with no roster (a fixture) counts its station initiatives."""
    roster = root / ROSTER_REL
    if roster.is_file():
        return sorted(json.loads(roster.read_text(encoding="utf-8"))["stations"])
    return sorted(
        name
        for name in planning_store.initiatives()
        if name != GUILD and planning_store.initiative_dir(root, name).is_dir()
    )


def _initiatives(roster: list[str]) -> list[tuple[str, str]]:
    """``(row name, initiative)`` for every initiative the page counts: each station's, then the guild's."""
    return [*((st, st) for st in roster), (GOVERNANCE, GUILD)]


def id_map(root: Path) -> tuple[dict[str, str], dict[str, dict]]:
    """``({prefix: Spec}, {capability id: map row})`` from the capability id map; empty where the map is missing."""
    path = root / ID_MAP_REL
    data = (yaml.safe_load(path.read_text(encoding="utf-8")) or {}) if path.is_file() else {}
    prefixes = {str(r["prefix"]): str(r.get("spec", "")) for r in data.get("prefixes") or [] if "prefix" in r}
    rows = {str(r["id"]): r for r in data.get("capabilities") or [] if "id" in r}
    return prefixes, rows


def capabilities(text: str, rows: dict[str, dict]) -> list[dict]:
    """Each capability line of a ticket whose map row carries a status marker: id, marker, date, title."""
    seen: set[str] = set()
    out = []
    for m in _CAP_LINE.finditer(text):
        cid = m.group("id")
        row = rows.get(cid)
        marker = _CAP_MARKER.search(str(row.get("marker") or "")) if row else None
        if cid in seen or not marker:
            continue
        seen.add(cid)
        out.append({
            "id": cid,
            "marker": marker.group(1),
            "date": f"{marker.group(2)}-{marker.group(3)}-{marker.group(4)}",
            "title": str(row.get("handle") or "").strip().rstrip("."),
        })
    return out


def quarter(date: str) -> str:
    return f"{date[:4]}-Q{(int(date[5:7]) - 1) // 3 + 1}"


def _ticket_text(root: Path, initiative: str) -> str:
    folder = planning_store.initiative_dir(root, initiative)
    path = folder / f"{folder.name}.md"
    return path.read_text(encoding="utf-8") if path.is_file() else ""


def _id_key(value: str) -> tuple:
    return tuple((0, int(part), "") if part.isdigit() else (1, 0, part) for part in value.split("."))


def _epics(root: Path, initiative: str) -> dict[str, tuple[str, str]]:
    """``{epic id: (title, epic status)}`` from the initiative's breakdown and each epic's own file."""
    folder = planning_store.initiative_dir(root, initiative)
    path = folder.joinpath(*BREAKDOWN)
    if not path.is_file():
        return {}
    out = {}
    for epic in tomllib.loads(path.read_text(encoding="utf-8")).get("epic", []):
        slug = str(epic.get("slug", ""))
        epic_file = folder / BREAKDOWN[0] / slug / f"{slug}.md"
        status = ""
        if slug and epic_file.is_file():
            head = epic_file.read_text(encoding="utf-8").split("\n---", 1)[0]
            found = _FRONTMATTER_STATUS.search(head)
            status = found.group(1) if found else ""
        out[str(epic.get("id"))] = (_TRAILING_PAREN.sub("", str(epic.get("title", ""))).strip(), status)
    return out


def work(root: Path, initiative: str) -> dict:
    """The initiative's epics *now* and *next*, its built and blocked stories, and its started, built and done
    counts, from its plan statuses."""
    empty: dict = {"now": [], "next": [], "built": [], "blocked": [], "stories": dict.fromkeys(("started", "built",
                                                                                                "done"), 0)}
    if not planning_store.initiative_dir(root, initiative).is_dir():
        return empty
    epics = _epics(root, initiative)
    by_epic: dict[str, list[str]] = defaultdict(list)
    out = empty
    for row in ticket_tree.read_statuses(root, initiative):
        if row.status == "dropped":
            continue
        if "." in row.ref:
            by_epic[row.ref.split(".", 1)[0]].append(row.status)
        story = {"story": row.ref, "title": row.title}
        if row.status in ("built", "blocked"):
            out[row.status].append(story)
        if row.status in STARTED:
            out["stories"]["started"] += 1
        elif row.status in ("built", "done"):
            out["stories"][row.status] += 1
    for num in sorted(by_epic, key=_id_key):
        values = by_epic[num]
        if all(v in CLOSED for v in values):
            continue
        title, status = epics.get(num, ("", ""))
        started = (
            any(v in STARTED for v in values if v not in CLOSED)
            or any(v in ("built", "done") for v in values)
            or status == "in-progress"
        )
        out["now" if started else "next"].append({"epic": int(num) if num.isdigit() else num, "title": title})
    for key in ("built", "blocked"):
        out[key].sort(key=lambda s: _id_key(s["story"]))
    return out


def deferred_open(root: Path, initiative: str) -> int:
    path = planning_store.initiative_dir(root, initiative) / DEFERRED_WORK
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
    counted = _initiatives(roster)
    prefixes, rows = id_map(root)
    shipped, ready = [], []
    for name, initiative in counted:
        for cap in capabilities(_ticket_text(root, initiative), rows):
            spec = prefixes.get(cap["id"].rsplit("-CAP-", 1)[0], "")
            row = {"station": name, "spec": spec, "id": cap["id"], "title": cap["title"], "date": cap["date"]}
            if cap["marker"] == "shipped":
                shipped.append({**row, "quarter": quarter(cap["date"])})
            elif cap["marker"] == "ready":
                ready.append(row)
    quarters = sorted({row["quarter"] for row in shipped})
    by_quarter = {
        name: {q: sum(1 for r in shipped if r["station"] == name and r["quarter"] == q) for q in quarters}
        for name, _ in counted
    }
    by_quarter = {name: counts for name, counts in by_quarter.items() if any(counts.values())}
    per = {name: work(root, initiative) for name, initiative in counted}
    return {
        "stations": roster,
        "quarters": quarters,
        "shipped_by_quarter": by_quarter,
        "shipped": shipped,
        "ready": ready,
        "now": [{"station": name, **row} for name, _ in counted for row in per[name]["now"]],
        "next": [{"station": name, **row} for name, _ in counted for row in per[name]["next"]],
        "built": [{"station": name, **row} for name, _ in counted for row in per[name]["built"]],
        "blocked": [{"station": name, **row} for name, _ in counted for row in per[name]["blocked"]],
        "stories": {key: sum(per[name]["stories"][key] for name, _ in counted) for key in ("started", "built",
                                                                                          "done")},
        "deferred_open": {name: deferred_open(root, initiative) for name, initiative in counted},
    }


def _cell(text: str) -> str:
    return text.replace("|", "\\|")


def _number(cid: str) -> tuple[str, int]:
    prefix, _, n = cid.rpartition("-")
    return prefix, int(n)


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
        "each initiative's capability lines with the dated marker the capability id map keeps for each",
        "(`(shipped <date>)`, `(ready <date>)`), the plan statuses of its tickets, its epics and its",
        "`deferred-work-ledger.md`. The docs site's Status page, its roadmap deck and the dossier's campaign verbs",
        "read the same data.",
        "",
        "This is the one herald output that tells history: the progression by quarter. Everything else on it is the",
        "present.",
        "",
        "## Shipped by quarter",
        "",
        "Capabilities whose marker reads `(shipped <date>)`, by the calendar quarter of that date. A station's row",
        "counts every Spec its initiative holds; `governance` counts the four governance Specs, read from the guild's",
        "initiative.",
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
            lines.append(f"- **{st}** `{spec}` ({len(ids)}): {', '.join(sorted(ids, key=_number))}")
        lines.append("")
    lines += [
        "## Now",
        "",
        "Epics with an open story where work has started: an open story is `ready-for-dev`, `in-progress` or",
        "`in-review`, a story is `built` or `done`, or the epic's own status reads `in-progress`. An open story is",
        "neither `done`, `blocked`, `built` nor `dropped`.",
        "",
    ]
    lines += _epic_table(data["now"])
    lines += [
        "## Next",
        "",
        "Epics with an open story where no work has started.",
        "",
    ]
    lines += _epic_table(data["next"])
    lines += [
        "## Built",
        "",
        f"Stories a build has finished, which wait to be marked `done`: {len(data['built'])}. None of them counts as",
        "started or done.",
        "",
    ]
    lines += _story_table(data["built"], "No story is built.")
    lines += [
        "## Blocked",
        "",
        "Stories whose plan reads `blocked`. Only the operator moves one.",
        "",
    ]
    lines += _story_table(data["blocked"], "No story is blocked.")
    lines += [
        "## Ready capabilities",
        "",
        "Capabilities whose marker reads `(ready <date>)`: contracted, and not yet met.",
        "",
    ]
    if data["ready"]:
        lines += ["| Station | Spec | Capability | Title |", "|---|---|---|---|"]
        lines += [
            f"| {r['station']} | `{r['spec']}` | {r['id']} | {_cell(r['title'])} |"
            for r in sorted(data["ready"], key=lambda r: (r["station"], r["spec"], _number(r["id"])))
        ]
    else:
        lines.append("No capability is marked ready.")
    lines += [
        "",
        "## Open deferred work",
        "",
        "Entries of each initiative's `deferred-work-ledger.md` whose status does not close them.",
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


def _story_table(rows: list[dict], none: str) -> list[str]:
    if not rows:
        return [none, ""]
    out = ["| Station | Story | Title |", "|---|---|---|"]
    out += [f"| {r['station']} | {r['story']} | {_cell(r['title'])} |" for r in rows]
    return [*out, ""]


def gate_roadmap_on() -> bool:
    """``pyforge.herald.gate.roadmap``: missing or unreadable reads on (Story 77.1)."""
    return read_boolean("pyforge.herald.gate.roadmap", default=True)


#: Stamp used when ``--render`` runs over a tree with no ``.git`` (built-site fixtures).
_NO_GIT_STAMP = {"derived_at": "1970-01-01T00:00:00+00:00", "tree": "nogit"}


def _has_git(root: Path) -> bool:
    """A checkout has ``.git`` as a directory; a worktree has it as a file. A fixture tree has neither."""
    git_meta = root / ".git"
    return git_meta.is_file() or git_meta.is_dir()


def page_content(root: Path) -> str:
    """The current roadmap page. HEAD stamps a git checkout; a tree with no ``.git`` still renders."""
    if _has_git(root):
        _, content = common.stamped_render(root, PAGE_REL, lambda stamp: render(root, stamp))
        return content
    return render(root, dict(_NO_GIT_STAMP))


_EPIC_STATUS = re.compile(r"^status:[ \t]*['\"]?([a-z-]+)", re.MULTILINE)


def derived_statuses(root: Path) -> dict[str, dict[str, str]]:
    """Story 77.2: each initiative's story and epic statuses, for the dossier loader to write over typed asserts."""
    stories: dict[str, str] = {}
    epics: dict[str, str] = {}
    for name in planning_store.initiatives():
        folder = planning_store.initiative_dir(root, name)
        if not folder.is_dir():
            continue
        try:
            for row in ticket_tree.read_statuses(root, name):
                stories[f"{name}/{row.ref.replace('.', '-')}"] = row.status
        except (ticket_tree.TicketTreeError, planning_store.PlanningStoreError, OSError):
            pass
        breakdown = folder / "tickets" / "tickets.toml"
        if not breakdown.is_file():
            continue
        try:
            listed = tomllib.loads(breakdown.read_text(encoding="utf-8")).get("epic", [])
        except (OSError, tomllib.TOMLDecodeError):
            continue
        for epic in listed:
            slug = str(epic.get("slug") or "")
            path = folder / "tickets" / slug / f"{slug}.md"
            head = path.read_text(encoding="utf-8").split("\n---", 1)[0] if slug and path.is_file() else ""
            found = _EPIC_STATUS.search(head)
            epics[f"{name}/{epic.get('id')}"] = found.group(1) if found else ""
    return {"stories": stories, "epics": epics}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true", help="report staleness; never write")
    parser.add_argument("--emit", metavar="PATH", help="write the data as JSON to PATH ('-': stdout); never the page")
    parser.add_argument("--render", metavar="PATH", help="write the current page to PATH ('-': stdout); never the tracked file")
    parser.add_argument("--statuses", metavar="PATH", help="write story and epic statuses as JSON to PATH ('-': stdout)")
    common.configure_root_argument(parser)
    args = parser.parse_args(argv)

    root = common.resolve_root(args)
    if args.statuses:
        payload = json.dumps(derived_statuses(root), indent=2, sort_keys=True) + "\n"
        if args.statuses == "-":
            sys.stdout.write(payload)
        else:
            Path(args.statuses).write_text(payload, encoding="utf-8")
        return 0
    if args.emit:
        payload = json.dumps(roadmap_data(root), indent=2, sort_keys=True) + "\n"
        if args.emit == "-":
            sys.stdout.write(payload)
        else:
            Path(args.emit).write_text(payload, encoding="utf-8")
        return 0
    if args.render:
        content = page_content(root)
        if args.render == "-":
            sys.stdout.write(content)
        else:
            Path(args.render).write_text(content, encoding="utf-8")
        return 0
    _, content = common.stamped_render(root, PAGE_REL, lambda stamp: render(root, stamp))
    if args.check and gate_roadmap_on():
        return 0
    return common.write_generated_page(root, PAGE_REL, content, check=args.check)


if __name__ == "__main__":
    sys.exit(main())
