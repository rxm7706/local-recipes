#!/usr/bin/env python3
"""Convert the estate's eight v6 BMAD planning projects into one v7 program tree.

steward Story 164.3 (STEWRD-CAP-194). Upstream's guide, `migration-1.toml` of bmad-method `v7.2.1`
(`.agents/skills/bmod-method/migration-1.toml`), is written for an agent that converts one project by hand. This
script applies its rules to every project under `_bmad-output/projects/` and writes each one straight into
`_bmad-output/program-pyforge/tickets/initiative-pyforge-<station>/`, under the hand-written program container.
Every place where it decides what the guide leaves open is tagged `JUDGMENT J<nn>` and listed once, with the line
that fixes it, in `docs/governance/bmad-v7-conversion-judgments.toml`.

It holds the store's path constants itself and is one of the named exemptions of marshal's guard on the literals
`program-pyforge`, `initiative-pyforge-` and `method/scripts/tickets.py`: marshal's Story 139.1 (the one resolver
in pyforge-core) depends on this Story, not the other way.

Two modes, chosen per station by what the tree holds:
- convert: the station's v6 planning folder exists and its initiative does not. Plan everything first, then move.
- carry: both exist, as after a merge of `main` that brought lines under a v6 path. Deferred-work rows and memlog
  lines are carried into the converted tree; any other file is refused, and nothing moves.

    python scripts/bmad_v7_convert.py --root . [--station <name> ...]

Upstream's `frontmatter.py` (`_bmad/method/scripts/`) reads and writes every frontmatter block: called, never copied.
Two runs on one input write the same bytes: no clock, no absolute path, every listing sorted.
Exit 0 converted, carried or nothing to do; 1 refused (the reason on stderr, nothing moved); 2 bad usage.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import os
import re
import sys
import unicodedata
from pathlib import Path
from types import ModuleType

import yaml

STATIONS = ("atlas", "doctor", "herald", "marshal", "mason", "scribe", "steward", "warden")
STORE = "_bmad-output"
V6_PROJECTS = "_bmad-output/projects"
PLANNING = "planning-artifacts"
PROGRAM = "_bmad-output/program-pyforge"
PROGRAM_TICKETS = "_bmad-output/program-pyforge/tickets"
INITIATIVE_PREFIX = "initiative-pyforge-"
FRONTMATTER_PY = "_bmad/method/scripts/frontmatter.py"
TICKETS_PY = "_bmad/method/scripts/tickets.py"
CUSTOM_CONFIG = "_bmad/custom/config.toml"
PROJECTS_MD = "_bmad-output/PROJECTS.md"
RECORD_DIR = "_bmad-output/program-pyforge/migration-v6-v7"
ARCHIVE = "archive-v6"
LEDGER = "sprint-status-ledger.yaml"
DEFERRED = "deferred-work-ledger.md"
MEMLOG = ".memlog.md"
# JUDGMENT J01: names the script writes are cut at 48 characters, so the longest path stays under the bound.
SLUG_MAX = 48
# JUDGMENT J27: no path the script writes is longer than 200 characters from the repository root (the companion's `max_path`).
MAX_PATH = 200

STATUS_MAP = {
    "backlog": "",
    "ready-for-dev": "ready-for-dev",
    "in-progress": "in-progress",
    "review": "in-review",
    "in-review": "in-review",
    "done": "done",
    "drafted": "ready-for-dev",
    "contexted": "ready-for-dev",
    "blocked": "blocked",
}
UNSTARTED = ("backlog", "ready-for-dev", "drafted", "contexted")
# JUDGMENT J02: the guide's build types are feature, bugfix, refactor and chore; a v6 `fix` is a bugfix, every other value a chore.
TYPE_MAP = {"feature": "feature", "fix": "bugfix", "bugfix": "bugfix", "refactor": "refactor", "chore": "chore"}
TRUSTWORTHY_BASELINE = re.compile(r"^[0-9a-f]{7,40}$")
# the keys upstream's tickets.py reads from a plan or a story file as a list of strings
LIST_KEYS = ("context", "invariants", "okrs")

EPIC_H = re.compile(r"^## Epic (\d+[a-z]?):\s*(.+?)\s*$")
STORY_H = re.compile(r"^### Story (\d+)\.(\d+[a-z]?):\s*(.+?)\s*$")
LIST_EPIC_H = re.compile(r"^### Epic (\d+[a-z]?):\s*(.+?)\s*$")
FR_ID = r"FR-?(\d+(?:\.\d+)?)"
FR_TOKEN = re.compile(rf"\b{FR_ID}\b")
FR_RANGE = re.compile(r"\bFR-?(\d+)\s*(?:–|-|\.\.)\s*FR-?(\d+)\b")
STORY_FILE = re.compile(r"^spec-(\d+)-(\d+[a-z]?)-(.+)\.md$")
DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
# marshal's one Deps grammar (`pyforge.marshal.core.spec_deps`), mirrored, not imported: scripts/ imports no station.
DEPS_FIELD = re.compile(r"\*\*(?:Deps|Depends on):\*\* ?(.*?)(?:\s*•|\n|$)")
DEP = re.compile(r"(?:(?P<station>[a-z][a-z0-9-]*):)?(?:S-)?(?P<epic>\d+)\.(?P<num>\d+[a-z]?|\*)", re.I)
NO_DEP = re.compile(r"^\s*(?:—|–|-|none|nothing|n/?a)(?![\w-])", re.I)
FOREIGN_LEAD = re.compile(rf"(?<![\w-])(?P<name>(?:pyforge-)?(?:{'|'.join(STATIONS)}))\s+(?:Stor(?:y|ies)\s+)?$", re.I)
LOCATION_LINE = re.compile(r"^\s*(?:-\s+)?location:")
KEPT_KEYS = ("surface", "surface-drift-exclude", "difficulty", "flag", "deferred")
TEXT_SUFFIXES = (".md", ".toml", ".yaml", ".yml", ".json")
# JUDGMENT J29: a path token starts a word, never at a `/` nor right after a `:` or `/`, so a glob's `*/`, a URL, a `rev:path` and a bare `/name` read as before.
TOKEN = re.compile(r"(?<![\w.@~+:/-])(?!/)(?:\{project-root\}/)?[A-Za-z0-9_.@~+-]*(?:/[A-Za-z0-9_.@~+-]+)+/?")
DOC_GROUPS = {"prds": ("prd", "prd.md"), "briefs": ("brief", "brief.md"), "architecture": ("architecture", "ARCHITECTURE-SPINE.md")}
TRACKING = ("epics.md", LEDGER, "sprint-status.yaml")


class Refusal(Exception):
    """The conversion cannot go on; nothing has moved."""


# ----------------------------------------------------------------------------------------------------- helpers


def load_frontmatter(root: Path) -> ModuleType:
    path = root / FRONTMATTER_PY
    if not path.is_file():
        raise Refusal(f"{FRONTMATTER_PY} is missing: Story 164.2's setup installs it")
    spec = importlib.util.spec_from_file_location("bmad_v7_frontmatter", path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


FM: ModuleType


def split(text: str) -> tuple[str | None, str]:
    try:
        meta, body = FM.split(text)
    except ValueError:
        return None, text
    return meta, body


def meta_of(text: str) -> dict:
    meta, _ = split(text)
    if meta is None:
        return {}
    try:
        return FM.load(meta)
    except ValueError:
        return {"__invalid__": True}


def title_slug(title: str) -> str:
    """tickets.py's `title_slug`, cut at SLUG_MAX (J01)."""
    folded = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode("ascii")
    slug = re.sub(r"[^a-z0-9]+", "-", folded.lower()).strip("-")
    return slug[:SLUG_MAX].rstrip("-") or "untitled"


def slug_title(title: str) -> str:
    # JUDGMENT J03: a trailing parenthetical of a heading is left out of the name it gives; the title keeps it.
    return re.sub(r"\s*\([^()]*\)\s*$", "", title).strip() or title


def unique(base: str, used: set[str], tag: str) -> str:
    name, n = base, 2
    if name in used:
        name = f"{base}-{tag}"
    while name in used:
        name, n = f"{base}-{tag}-{n}", n + 1
    used.add(name)
    return name


def one_line(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def tq(value: str) -> str:
    """A TOML basic string."""
    return json.dumps(value, ensure_ascii=False)


def tid(value: str) -> int | str:
    return int(value) if value.isdigit() else value


def tval(value: int | str) -> str:
    return str(value) if isinstance(value, int) else tq(value)


def fr_ids(text: str) -> list[str]:
    out = [str(n) for a, b in FR_RANGE.findall(text) for n in range(int(a), int(b) + 1)]
    out += FR_TOKEN.findall(text)
    return sorted(set(out), key=lambda s: [int(p) for p in s.split(".")])


def files_under(folder: Path) -> list[Path]:
    return sorted((p for p in folder.rglob("*") if p.is_file() or p.is_symlink()), key=lambda p: p.as_posix())


# ----------------------------------------------------------------------------------------------------- epics.md


def parse_epics(text: str) -> tuple[list[dict], dict[str, list[str]]]:
    epics: list[dict] = []
    list_frs: dict[str, list[str]] = {}
    cur_epic: dict | None = None
    cur_story: dict | None = None
    in_list = None
    fence = False
    for line in text.splitlines():
        if line.lstrip().startswith(("```", "~~~")):
            fence = not fence
        if not fence and line.startswith("## "):
            in_list, cur_story = None, None
            m = EPIC_H.match(line)
            cur_epic = {"n": m.group(1), "title": m.group(2), "intro": [], "stories": []} if m else None
            if cur_epic is not None:
                epics.append(cur_epic)
            continue
        if not fence and line.startswith("### "):
            m = STORY_H.match(line)
            if m and cur_epic is not None:
                cur_story = {"n": m.group(1), "m": m.group(2), "title": m.group(3), "block": []}
                cur_epic["stories"].append(cur_story)
                continue
            lm = LIST_EPIC_H.match(line)
            if lm and cur_epic is None:
                in_list = lm.group(1)
                continue
            in_list = None
        if in_list is not None and "FRs covered" in line:
            list_frs[in_list] = fr_ids(line.split("FRs covered", 1)[1])
        if cur_story is not None:
            cur_story["block"].append(line)
        elif cur_epic is not None:
            cur_epic["intro"].append(line)
    return epics, list_frs


def story_fields(block: list[str], station: str) -> dict:
    text = "\n".join(block)
    m = re.search(r"^I want (.+?)(?=^So that|\Z)", text, re.M | re.S)
    want = one_line(m.group(1)).rstrip(",") if m else ""
    m = re.search(r"\*\*Then\*\*\s*(.+)", text)
    then = one_line(re.sub(r"\*\*", "", m.group(1))) if m else ""
    m = DEPS_FIELD.search(text)
    deps = m.group(1).strip() if m else ""
    m = re.search(r"\*\*Type:\*\*\s*([A-Za-z-]+)", text)
    v6_type = m.group(1).lower() if m else ""
    fr_ad = " ".join(re.findall(r"\*\*FR/AD:\*\*\s*([^\n]*)", text))
    return {"want": want, "then": then, "deps": deps, "type": v6_type, "frs": fr_ids(text), "caps": own_caps(fr_ad, station)}


def own_caps(text: str, station: str) -> list[int]:
    pattern = re.compile(rf"spec-pyforge-{station}[: ]\s*((?:CAP-\d+)(?:\s*(?:,|and|,\s*and)\s*CAP-\d+)*)")
    return sorted({int(n) for group in pattern.findall(text) for n in re.findall(r"CAP-(\d+)", group)})


def parse_deps(text: str, station: str) -> tuple[list[tuple[str, str]], list[str], list[tuple[str, str, str]]]:
    """(own story keys, own whole epics, foreign (station, epic, story)) under marshal's Deps grammar."""
    own: list[tuple[str, str]] = []
    whole: list[str] = []
    foreign: list[tuple[str, str, str]] = []
    if not text or NO_DEP.match(text):
        return own, whole, foreign
    for m in DEP.finditer(text):
        other = (m.group("station") or "").lower().removeprefix("pyforge-")
        if not other:
            lead = FOREIGN_LEAD.search(text[: m.start()])
            if lead and lead.group("name").lower().removeprefix("pyforge-") != station:
                other = lead.group("name").lower().removeprefix("pyforge-")
        if other and other != station:
            # JUDGMENT J04: a dependency on another station's story becomes one `needs:` note; v7 cannot write it as `after`.
            foreign.append((other, m.group("epic"), m.group("num")))
        elif m.group("num") == "*":
            whole.append(m.group("epic"))
        else:
            own.append((m.group("epic"), m.group("num")))
    return own, whole, foreign


# ----------------------------------------------------------------------------------------------------- the PRD


def prd_requirements(text: str) -> list[tuple[str, str]]:
    # JUDGMENT J05: an FR is defined by the first line opening with its id inside a "Functional Requirements" section, else anywhere in the PRD.
    definition = re.compile(rf"^(?:#{{2,6}}\s+|\s*[-*]\s+)?\*{{0,2}}{FR_ID}\b\*{{0,2}}\s*[:—–.-]?\s*(.*)$")
    section = re.compile(r"^(#{1,6})\s+(?!.*Non-Functional).*Functional Requirements", re.I)
    _, body = split(text)
    lines = body.splitlines()
    inside: list[bool] = []
    level = 0
    fence = False
    for line in lines:
        if line.lstrip().startswith(("```", "~~~")):
            fence = not fence
        head = None if fence else re.match(r"^(#{1,6})\s", line)
        if head and section.match(line):
            level = len(head.group(1))
        elif head and level and len(head.group(1)) <= level and not definition.match(line):
            level = 0
        inside.append(bool(level))
    first_in: dict[str, tuple[int, str]] = {}
    first_any: dict[str, tuple[int, str]] = {}
    fence = False
    for n, (line, within) in enumerate(zip(lines, inside, strict=True)):
        if line.lstrip().startswith(("```", "~~~")):
            fence = not fence
            continue
        m = None if fence else definition.match(line)
        if m:
            text_ = one_line(m.group(2).replace("**", "")) or f"FR-{m.group(1)}"
            first_any.setdefault(m.group(1), (n, text_))
            if within:
                first_in.setdefault(m.group(1), (n, text_))
    chosen = {fr: first_in.get(fr, first_any[fr]) for fr in first_any}
    return [(fr, text_) for fr, (_n, text_) in sorted(chosen.items(), key=lambda kv: kv[1][0])]


def first_paragraph(text: str, heading: str) -> str:
    on, buf = False, []
    for line in text.splitlines():
        if line.startswith("## "):
            if on:
                break
            on = heading.lower() in line[3:].strip().lower()
            continue
        if on:
            if line.startswith("#") or not line.strip():
                if buf:
                    break
                continue
            buf.append(line.strip())
    return one_line(" ".join(buf))


# ----------------------------------------------------------------------------------------------------- inventory


def fit(name: str, init_rel: str, twice: bool) -> str:
    """A document folder's name, cut (keeping a trailing date) when its main file's path would pass MAX_PATH."""
    room = MAX_PATH - len(init_rel) - len("/") - len("/.md")
    limit = room // 2 if twice else room
    if len(name) <= limit:
        return name
    date = DATE.search(name[-10:]) if len(name) >= 10 else None
    if date:
        return name[: limit - 11].rstrip("-") + "-" + date.group(0)
    return name[:limit].rstrip("-")


def classify_documents(src: Path, project: str, init_rel: str) -> list[dict]:
    """The guide's document table: each v6 document moves as a unit to the initiative's top level."""
    docs: list[dict] = []
    for group, (kind, main) in DOC_GROUPS.items():
        g = src / group
        if g.is_dir():
            for run in sorted(p for p in g.iterdir() if p.is_dir()):
                docs.append({"kind": kind, "old": f"{group}/{run.name}", "new": fit(run.name, init_rel, True), "main": main, "dir": True})
    research = src / "research"
    if research.is_dir():
        for p in sorted(research.iterdir()):
            if p.is_dir():
                docs.append({"kind": "research", "old": f"research/{p.name}", "new": fit(p.name, init_rel, True), "main": None, "dir": True})
            elif re.search(r"-research-\d{4}-\d{2}-\d{2}\.md$", p.name):
                # JUDGMENT J06: only `research/*-research-<date>.md` is a research report by the guide's table; the rest stay.
                stem = fit(p.stem, init_rel, True)
                docs.append({"kind": "research", "old": f"research/{p.name}", "new": f"{stem}/{stem}.md", "main": None, "dir": False})
    for base in ("", "change-history"):
        d = src / base if base else src
        if not d.is_dir():
            continue
        for p in sorted(x for x in d.iterdir() if x.is_file() and x.suffix == ".md"):
            old = f"{base}/{p.name}" if base else p.name
            kind = None
            if p.name.startswith("sprint-change-proposal-"):
                kind, stem = "sprint-change-proposal", p.stem
            elif base:
                continue
            elif p.name.startswith("implementation-readiness"):
                kind, stem = "implementation-readiness", p.stem
            elif p.name == "prd.md" or p.name.startswith(("prd-", "prd_")):
                kind, stem = "prd", (f"prd-{project}" if p.stem == "prd" else p.stem)
            elif p.name.startswith("architecture"):
                kind, stem = "architecture", (f"architecture-{project}" if p.stem == "architecture" else p.stem)
            elif p.name.startswith("prfaq-") and not p.name.endswith("-distillate.md"):
                kind, stem = "prfaq", p.stem
            elif re.match(r"^(story|spike|bug)-", p.name):
                # JUDGMENT J24: a planning-root file whose name v7 reads as a ticket moves into a folder of its own name.
                kind, stem = "document", p.stem
            if kind:
                stem = fit(stem, init_rel, True)
            if kind and any(d["new"] == f"{stem}/{stem}.md" for d in docs):
                # JUDGMENT J25: a change-history document named like a root one lands in the same folder, prefixed `change-history-`.
                docs.append({"kind": kind, "old": old, "new": f"{stem}/change-history-{p.name}", "main": None, "dir": False, "companion": True})
            elif kind:
                docs.append({"kind": kind, "old": old, "new": f"{stem}/{stem}.md", "main": None, "dir": False})
                if kind == "prfaq" and (src / f"{p.stem}-distillate.md").is_file():
                    docs.append({"kind": "prfaq", "old": f"{p.stem}-distillate.md", "new": f"{stem}/{p.stem}-distillate.md", "main": None, "dir": False, "companion": True})
    specs = src / "specs"
    if specs.is_dir():
        for p in sorted(x for x in specs.iterdir() if x.is_dir() and x.name.startswith("spec-") and (x / "SPEC.md").is_file()):
            # JUDGMENT J07: a Spec folder moves whole and unchanged; its SPEC.md keeps its name until Story 164.4's fold.
            docs.append({"kind": "spec", "old": f"specs/{p.name}", "new": p.name, "main": None, "dir": True, "keep": True})
    return docs


def read_records(src: Path) -> tuple[dict[tuple[str, str], list[dict]], list[str]]:
    """The story specs: `specs/spec-<N>-<M>-<slug>.md` whose frontmatter holds `status:`."""
    records: dict[tuple[str, str], list[dict]] = {}
    others: list[str] = []
    specs = src / "specs"
    if not specs.is_dir():
        return records, others
    for p in sorted(x for x in specs.iterdir() if x.is_file() and x.suffix == ".md"):
        m = STORY_FILE.match(p.name)
        fm = meta_of(p.read_text(encoding="utf-8")) if m else {}
        if not m or "status" not in fm or fm.get("__invalid__"):
            # JUDGMENT J08: a `spec-N-M-*.md` without a readable `status:` is no build record; it stays where it is.
            others.append(f"specs/{p.name}")
            continue
        records.setdefault((m.group(1), m.group(2)), []).append(
            {
                "file": f"specs/{p.name}",
                "name": p.name,
                "slug": m.group(3),
                "status": str(fm.get("status", "")).strip().lower(),
                "type": str(fm.get("type", "")).strip().lower(),
                "created": str(fm.get("created", "")),
                "baseline": str(fm.get("baseline_revision", "") or "").strip(),
                "has_baseline": "baseline_revision" in fm,
                "commit": str(fm.get("baseline_commit", "") or "").strip(),
                "superseded_by": str(fm.get("superseded_by", "") or "").strip(),
                "lists": {k: fm[k] for k in LIST_KEYS if k in fm},
            }
        )
    return records, others


def v6_lists(rec: dict) -> tuple[dict, tuple[str, ...]]:
    """The fields and removals that keep a list key which is no list of strings under its `v6_` name."""
    # JUDGMENT J30: a `context`, `invariants` or `okrs` that is no list of strings is kept as `v6_<key>`, since tickets.py reads each as a list of paths or ids.
    bad = {k: v for k, v in rec["lists"].items() if v not in (None, "") and not (isinstance(v, list) and all(isinstance(x, str) for x in v))}
    return {f"v6_{k}": v for k, v in bad.items()}, tuple(bad)


def newest_first(recs: list[dict]) -> list[dict]:
    # JUDGMENT J09: of several records of one story the newest is the highest `-<n>` suffix, else `created`, else the name.
    return sorted(recs, key=lambda r: (int(m.group(1)) if (m := re.search(r"-(\d+)$", r["slug"])) else 0, r["created"], r["name"]), reverse=True)


# ----------------------------------------------------------------------------------------------------- planning


def resolve_deps(layout: list, station: str, where: dict, epic_slug_of: dict, plan: dict) -> dict:
    """Each story's `after` and notes, in document order; an edge that would close a cycle is a note instead."""
    members = {f"epic:{e['n']}": [f"{s['n']}.{s['m']}" for s, _eid in stories] for e, _slug, stories in layout}
    graph: dict[str, list[str]] = {}

    def reaches(start: str, goal: str) -> bool:
        seen, stack = set(), [start]
        while stack:
            node = stack.pop()
            if node == goal:
                return True
            if node not in seen:
                seen.add(node)
                stack += graph.get(node, []) if not node.startswith("epic:") else members.get(node, [])
        return False

    out: dict = {}
    for _e, slug, stories in layout:
        for s, _eid in stories:
            node = f"{s['n']}.{s['m']}"
            own, whole, foreign = parse_deps(story_fields(s["block"], station)["deps"], station)
            after: list[str] = []
            notes: list[str] = []
            for other, n, m_ in foreign:
                notes.append(f"needs: {other}:{n}.{m_}")
                plan["needs"] += 1
            targets = []
            for n, m_ in own:
                if (n, m_) == (s["n"], s["m"]):
                    continue
                if (n, m_) in where:
                    ep, en = where[(n, m_)]
                    targets.append((f"{n}.{m_}", f"{ep}.{en}", f"{n}.{m_}"))
                else:
                    notes.append(f"v6 Deps names {n}.{m_}, which is no story of this station")
            for n in whole:
                if n in epic_slug_of and epic_slug_of[n] != slug:
                    targets.append((f"epic:{n}", epic_slug_of[n], f"Epic {n}"))
                elif n not in epic_slug_of:
                    notes.append(f"v6 Deps names Epic {n}, which is no epic of this station")
            for target, token, label in targets:
                if token in after:
                    continue
                if reaches(target, node):
                    # JUDGMENT J26: a v6 Deps edge that would close a cycle (tickets.py refuses one) becomes a note, in document order.
                    notes.append(f"v6 Deps names {label}; as `after` it would close a cycle")
                    plan["flags"].append(f"{node}: v6 Deps on {label} would close a cycle; kept as a note")
                    continue
                graph.setdefault(node, []).append(target)
                after.append(token)
            out[(s["n"], s["m"])] = (after, notes)
    return out


def plan_station(root: Path, station: str) -> dict:
    project = f"pyforge-{station}"
    src = root / V6_PROJECTS / project / PLANNING
    init_name = f"{INITIATIVE_PREFIX}{station}"
    init = f"{PROGRAM_TICKETS}/{init_name}"
    src_rel = f"{V6_PROJECTS}/{project}/{PLANNING}"
    plan: dict = {"station": station, "src": src_rel, "init": init, "init_name": init_name, "moves": {}, "writes": {},
                  "edits": {}, "flags": [], "missing_baseline": [], "needs": 0, "superseded": [], "statuses": {}}
    files = [p.relative_to(src).as_posix() for p in files_under(src)]
    moves: dict[str, str] = plan["moves"]

    # documents
    docs = classify_documents(src, project, init)
    doc_main: dict[str, str] = {}
    for d in docs:
        if d["dir"]:
            for f in files:
                if f.startswith(d["old"] + "/"):
                    moves[f] = d["new"] + f[len(d["old"]):]
            folder_main = None
            if d.get("keep"):
                pass
            elif d["main"] and f"{d['old']}/{d['main']}" in files:
                folder_main = f"{d['old']}/{d['main']}"
            else:
                mds = [f for f in files if f.startswith(d["old"] + "/") and f.count("/") == d["old"].count("/") + 1 and f.endswith(".md")]
                if len(mds) == 1:
                    folder_main = mds[0]
                elif mds:
                    # a router named after the folder lists what each file is
                    lines = [f"- `{Path(f).name}`" for f in sorted(x for x in files if x.startswith(d["old"] + "/") and x.count("/") == d["old"].count("/") + 1)]
                    created = DATE.search(d["new"])
                    head = {"type": d["kind"], "title": FM.Quoted(Path(d["new"]).name)}
                    if created:
                        head["created"] = created.group(0)
                    plan["writes"][f"{d['new']}/{Path(d['new']).name}.md"] = FM.dump(head) + f"\n# {Path(d['new']).name}\n\nRouter written by the v6-to-v7 conversion.\n\n" + "\n".join(lines) + "\n"
            if folder_main:
                moves[folder_main] = f"{d['new']}/{Path(d['new']).name}.md"
                doc_main[moves[folder_main]] = d["kind"]
        else:
            moves[d["old"]] = d["new"]
            if not d.get("companion"):
                doc_main[d["new"]] = d["kind"]

    # tracking sources
    for name in TRACKING:
        if name in files:
            moves[name] = f"{ARCHIVE}/{name}"
    for f in files:
        if re.fullmatch(r"epic-[^/]*-context\.md", f):
            moves[f] = f"{ARCHIVE}/{f}"

    epics_md = (src / "epics.md").read_text(encoding="utf-8") if "epics.md" in files else ""
    epics, list_frs = parse_epics(epics_md)
    # JUDGMENT J10: the tracked `sprint-status-ledger.yaml` is read where the guide names `sprint-status.yaml` (Tier 3 is gitignored).
    ledger = (yaml.safe_load((src / LEDGER).read_text(encoding="utf-8")) or {}).get("development_status", {}) if LEDGER in files else {}
    ledger = {str(k): str(v) for k, v in ledger.items()}
    by_nm: dict[tuple[str, str], str] = {}
    for key in sorted(ledger):
        m = re.match(r"^(\d+)-(\d+[a-z]?)-", key)
        if m:
            if (m.group(1), m.group(2)) in by_nm:
                raise Refusal(f"{station}: two ledger keys for story {m.group(1)}.{m.group(2)}")
            by_nm[(m.group(1), m.group(2))] = key
    records, other_specs = read_records(src)

    # retros
    retro_map: dict[str, list[str]] = {}
    for f in files:
        m = re.match(r"^retros/epic-(\d+[a-z]?)(?:-and-(\d+[a-z]?))?-retro[^/]*\.md$", f)
        if m:
            for n in (m.group(1), m.group(2)):
                if n:
                    retro_map.setdefault(n, []).append(f)
            moves[f] = f"{ARCHIVE}/{f}"

    # the envelope
    prd_doc = sorted((d for d in docs if d["kind"] == "prd"), key=lambda d: d["new"])
    archs = sorted((moves.get(f"{d['old']}/{d['main']}") or d["new"]) for d in docs if d["kind"] == "architecture" and d["dir"] and f"{d['old']}/{d['main']}" in files)
    frs: list[tuple[str, str]] = []
    desc = outcome = ""
    prd_rel = ""
    if prd_doc:
        d = prd_doc[-1]
        if len(prd_doc) > 1:
            plan["flags"].append(f"several PRDs; the last by name gives the envelope: {[x['new'] for x in prd_doc]}")
        main_old = f"{d['old']}/{d['main']}" if d["dir"] else d["old"]
        if main_old in files:
            prd_rel = f"{init}/{moves[main_old]}"
            ptext = (src / main_old).read_text(encoding="utf-8")
            frs = prd_requirements(ptext)
            desc = first_paragraph(ptext, "Executive Summary")
            # JUDGMENT J11: the envelope's Outcome is the first sentence of the PRD's Executive Summary.
            outcome = re.split(r"(?<=[.!?])\s", desc, maxsplit=1)[0] if desc else ""
    r_of_fr = {fr: i + 1 for i, (fr, _t) in enumerate(frs)}
    offset = len(frs)
    env = ["---", "type: initiative", f"title: {tq(project)}", "parent: program-pyforge",
           f"sources: [{prd_rel}]" if prd_rel else "sources: []",
           "companions: [" + ", ".join(f"{init}/{a}" for a in archs) + "]", "after: []",
           # JUDGMENT J12: every station initiative is `in-progress`; the guide gives an epic's status rule, not an initiative's.
           "status: in-progress", "risk: low", "---", "", f"# {project}", "", "## Description", "",
           desc or f"{project}, converted from its v6 planning folder.", "", "## Outcome", "",
           outcome or "(the PRD states no summary)", "", "## Requirements", ""]
    env += [f"- R{r_of_fr[fr]} (FR-{fr}): {t}" for fr, t in frs] or ["(none derived from the PRD)"]
    env += ["", "## References", ""]
    if prd_rel:
        env.append(f"- prd — {Path(prd_rel).parent.as_posix()}/")
    env += [f"- architecture — {init}/{Path(a).parent.as_posix()}/" for a in archs]
    env += ["", "## Notes", "", f"- Converted from `{src_rel}/` by `scripts/bmad_v7_convert.py` (steward Story 164.3); the v6 tracking sources are in `{ARCHIVE}/`.", ""]
    plan["writes"][f"{init_name}.md"] = "\n".join(env)
    plan["frs"] = len(frs)

    # epics, entries, plans
    epic_rows = ["# One [[epic]] per `## Epic N:` of the archived v6 epics.md, in that order. Written by scripts/bmad_v7_convert.py.", ""]
    used_epic_slugs: set[str] = set()
    where: dict[tuple[str, str], tuple[int | str, int | str]] = {}
    epic_slug_of: dict[str, str] = {}
    layout = []
    for e in epics:
        slug = unique("epic-" + title_slug(slug_title(e["title"])), used_epic_slugs, e["n"])
        epic_slug_of[e["n"]] = slug
        used_ids: set[str] = set()
        stories = []
        for s in e["stories"]:
            eid = tid(s["m"])
            if str(eid) in used_ids:
                n = 1
                while str(n) in used_ids:
                    n += 1
                plan["flags"].append(f"story {s['n']}.{s['m']}: id {s['m']} is taken in its epic; entry id {n}")
                eid = n
            used_ids.add(str(eid))
            where[(s["n"], s["m"])] = (tid(e["n"]), eid)
            stories.append((s, eid))
        layout.append((e, slug, stories))
    deps_of = resolve_deps(layout, station, where, epic_slug_of, plan)

    for e, slug, stories in layout:
        ed = f"tickets/{slug}"
        fr_rs = [r_of_fr[fr] for fr in list_frs.get(e["n"], []) if fr in r_of_fr]
        intro = "\n".join(e["intro"]).strip()
        head_caps = own_caps(e["title"] + "\n" + intro, station)
        fields = [(s, eid, story_fields(s["block"], station)) for s, eid in stories]
        caps = sorted(set(head_caps) | {c for _s, _i, f in fields for c in f["caps"]})
        # JUDGMENT J13: an epic covers the PRD's R ids its FR list names and its own Spec's CAP-n, which Story 164.4's fold maps.
        covers = [f"R{r}" for r in fr_rs] + [f"CAP-{c}" for c in caps]
        req, local_fr, local_cap, k = [], {}, {}, 0
        fr_text = dict(frs)
        for fr in list_frs.get(e["n"], []):
            if fr in r_of_fr:
                k += 1
                local_fr[fr] = k
                req.append(f"- R{k} (parent R{r_of_fr[fr]}): {fr_text[fr]}")
        for c in caps:
            k += 1
            local_cap[c] = k
            req.append(f"- R{k} (parent R{offset + c}): the Spec capability the fold lists as R{offset + c} in {init_name}.md")
        ep_status = ledger.get(f"epic-{e['n']}", "")
        first = re.split(r"(?<=[.!?])\s", one_line(re.sub(r"\*\*", "", intro or e["title"])), maxsplit=1)[0]
        el = ["---", "type: epic", f"title: {tq(e['title'])}", f"parent: {init_name}", "covers: [" + ", ".join(covers) + "]",
              "sources: []", "companions: []", "after: []"]
        if ep_status in ("in-progress", "done"):
            el.append(f"status: {ep_status}")
        el += ["risk: low", "---", "", f"# {e['title']}", "", "## Description", "", intro or e["title"], "", "## Outcome", "", first, ""]
        if req:
            # JUDGMENT J14: an epic's `Done when` is written from its requirements, not confirmed with a person.
            el += ["## Requirements", "", *req, "", "## Done when", "",
                   "- Every story of this epic is done and requirements " + ", ".join(f"R{i}" for i in range(1, k + 1)) + " hold.", ""]
        el += ["## References", "", f"- parent — {init}/{init_name}.md, section Requirements", "", "## Notes", "",
               f"- Converted from v6 `## Epic {e['n']}` (ledger key `epic-{e['n']}`: {ep_status or 'absent'})."]
        retros = retro_map.get(e["n"], [])
        if retros:
            el.append(f"- Retrospective: {slug}-retrospective.md")
            parts = []
            for rf in retros:
                _m, body = split((src / rf).read_text(encoding="utf-8"))
                parts.append(f"<!-- from v6 {rf} -->\n\n{body.strip()}\n")
            date = DATE.search(retros[-1])
            plan["writes"][f"{ed}/{slug}-retrospective.md"] = FM.dump({"epic": slug, **({"date": date.group(0)} if date else {})}) + "\n" + "\n".join(parts)
        plan["writes"][f"{ed}/{slug}.md"] = "\n".join(el) + "\n"
        epic_rows += ["[[epic]]", f"id = {tval(tid(e['n']))}", f"slug = {tq(slug)}", f"title = {tq(e['title'])}",
                      f"description = {tq(first)}", "covers = [" + ", ".join(tq(c) for c in covers) + "]", ""]

        rows = [f"# One [[entry]] per `### Story {e['n']}.M` of the archived v6 epics.md, in the order written.", ""]
        used_stems: set[str] = set()
        for s, eid, f in fields:
            nm = f"{s['n']}.{s['m']}"
            key = by_nm.get((s["n"], s["m"]))
            ledger_status = ledger.get(key, "") if key else ""
            recs = newest_first(records.pop((s["n"], s["m"]), []))
            # JUDGMENT J15: the tracked ledger row is the story's status; a story spec's own status that differs is listed.
            v6_status = ledger_status or (recs[0]["status"] if recs else "") or "backlog"
            if v6_status not in STATUS_MAP and v6_status != "superseded":
                raise Refusal(f"{station} {nm}: status {v6_status!r} is outside the guide's table")
            after, notes = deps_of[(s["n"], s["m"])]
            notes = list(notes)
            if s["n"] != e["n"]:
                # JUDGMENT J31: a `### Story N.M` written under another epic's heading is that epic's entry, and its note names the v6 Story.
                notes.append(f"v6 Story {nm} sits under v6 Epic {e['n']}")
            stem = unique("story-" + title_slug(slug_title(s["title"])), used_stems, str(eid))
            block = "\n".join(s["block"]).strip("\n")
            description = f["want"] or f["then"] or s["title"]
            # JUDGMENT J16: `verify` is the first Then clause, cut at 400 characters; `description` is the "I want" clause as written.
            verify = (f["then"] or "see the plan's criteria")[:400]
            cov = [f"R{local_fr[x]}" for x in f["frs"] if x in local_fr] + [f"R{local_cap[c]}" for c in f["caps"] if c in local_cap]
            sup = [r for r in recs if r["status"] == "superseded"]
            for r in sup:
                if r["superseded_by"] and r["superseded_by"] not in {x["name"] for x in recs}:
                    raise Refusal(f"{station} {nm}: {r['name']} names superseded_by {r['superseded_by']}, which is no story spec of this Story")
            successor = next((x for r in sup if r["superseded_by"] for x in recs if x["name"] == r["superseded_by"]), None)
            status = STATUS_MAP.get(v6_status, "")
            plan_src: dict | None = None
            story_src: dict | None = None
            archived: list[dict] = []
            if successor is not None:
                # operator ruling 2026-12-10 (bm): one ticket, the successor's status, the successor's file as its plan
                status = STATUS_MAP.get(successor["status"], "")
                plan_src = successor
                archived = [r for r in recs if r is not successor]
                for r in sup:
                    notes.append(f"supersedes: {r['name']} names {successor['name']} its successor (kept in {ARCHIVE}/specs/)")
                plan["superseded"].append({"key": key, "superseded": [r["name"] for r in sup], "successor": successor["name"], "status": status})
            elif sup and len(sup) == len(recs):
                # operator ruling 2026-12-07 (af): a key whose only story spec reads superseded becomes `dropped`
                status = "dropped"
                plan_src, archived = recs[0], recs[1:]
                notes.append(f"dropped: {recs[0]['name']} reads superseded and names no successor; its v6 ledger row read {ledger_status or 'absent'}")
                plan["superseded"].append({"key": key, "superseded": [r["name"] for r in sup], "successor": None, "status": "dropped"})
            else:
                live = [r for r in recs if r["status"] != "superseded"]
                if live and v6_status in UNSTARTED:
                    # JUDGMENT J17: an unstarted story spec becomes a story file holding surface, difficulty and the flag block (ruling (ag)); it is not folded.
                    story_src, archived = live[0], [r for r in recs if r is not live[0]]
                elif live:
                    plan_src, archived = live[0], [r for r in recs if r is not live[0]]
            for r in recs:
                if r["status"] != v6_status and r is (plan_src or story_src) and successor is None and status != "dropped":
                    plan["flags"].append(f"{nm}: story spec reads {r['status']!r}, ledger reads {ledger_status!r}; the ledger's status is kept")
            for r in archived:
                moves[r["file"]] = f"{ARCHIVE}/{r['file']}"
            v6_key = key or f"{s['n']}-{s['m']}-{title_slug(s['title'])}"
            if not key:
                plan["flags"].append(f"{nm}: no ledger key; v6_key {v6_key} is written from the heading")
            if not recs and not status:
                description = f"{description}\n\nOriginal criteria (v6 epics.md, Story {nm}):\n{block}"
            rows += ["[[entry]]", f"id = {tval(eid)}", 'type = "story"', f"title = {tq(s['title'])}", f"description = {tq(description)}",
                     f"verify = {tq(verify)}", "covers = [" + ", ".join(tq(c) for c in cov) + "]",
                     "after = [" + ", ".join(tq(a) for a in after) + "]", "hitl = false", 'risk = "low"', f"v6_key = {tq(v6_key)}"]
            if notes:
                rows.append("notes = [" + ", ".join(tq(n) for n in notes) + "]")
            rows.append("")
            plan["statuses"][v6_key] = status
            tickets = f"{ed}/tickets"
            if story_src is not None:
                new = f"{tickets}/{stem}.md"
                moves[story_src["file"]] = new
                fields_ = {"id": eid, "type": "story", "parent": slug, "after": after, "hitl": False,
                           "v6_type": story_src["type"], "v6_status": story_src["status"]}
                if status:
                    fields_["status"] = status
                kept, renamed = v6_lists(story_src)
                plan["edits"][new] = {"kind": "story", "fields": fields_ | kept, "remove": (() if status else ("status",)) + renamed}
            elif plan_src is not None:
                new = f"{tickets}/{stem}-plan.md"
                moves[plan_src["file"]] = new
                v7type = TYPE_MAP.get(plan_src["type"], "chore")
                remove: tuple[str, ...] = ()
                baseline = {}
                if not TRUSTWORTHY_BASELINE.match(plan_src["baseline"]) and TRUSTWORTHY_BASELINE.match(plan_src["commit"]):
                    # JUDGMENT J32: a trustworthy `baseline_commit` is the record's equivalent of a baseline and is carried as `baseline_revision`.
                    baseline = {"baseline_revision": plan_src["commit"]}
                elif not TRUSTWORTHY_BASELINE.match(plan_src["baseline"]):
                    # JUDGMENT J18: a baseline is trustworthy when it reads 7 to 40 hex digits; any other is removed and listed, never inferred.
                    plan["missing_baseline"].append(nm)
                    remove = ("baseline_revision",) if plan_src["has_baseline"] else ()
                prior = [r for r in archived if r["status"] != "superseded"]
                extra = f"\n\n## Criteria from v6 epics.md (Story {nm})\n\n{block}\n"
                for r in prior:
                    _m, body = split((src / r["file"]).read_text(encoding="utf-8"))
                    extra += f"\n## Prior builds\n\n### {r['name']}\n\n{body.strip()}\n" if r is prior[0] else f"\n### {r['name']}\n\n{body.strip()}\n"
                kept, renamed = v6_lists(plan_src)
                plan["edits"][new] = {"kind": "plan", "fields": {"type": v7type, "ticket": eid, "status": status or "draft"} | kept | baseline,
                                      "remove": remove + renamed, "append": extra}
            elif status:
                new = f"{tickets}/{stem}-plan.md"
                v7type = TYPE_MAP.get(f["type"], "chore")
                plan["writes"][new] = (FM.dump({"title": FM.Quoted(s["title"]), "type": v7type, "ticket": eid, "status": status})
                                       + f"\nThe v6 build record for Story {nm} is missing; its ledger row read `{v6_status}`.\n")
                plan["missing_baseline"].append(nm)
        plan["writes"][f"{ed}/tickets/tickets.toml"] = "\n".join(rows)
    plan["writes"]["tickets/tickets.toml"] = "\n".join(epic_rows)

    for (n, m_), recs in sorted(records.items()):
        # JUDGMENT J19: a story spec whose Story has no `### Story` heading stays in specs/ and is listed.
        plan["flags"].append(f"story spec(s) with no `### Story {n}.{m_}`: {[r['name'] for r in recs]}")
    plan["other_specs"] = other_specs
    # everything else keeps its place inside the renamed folder (the guide: the planning folder goes along whole)
    for f in files:
        moves.setdefault(f, f)
    dests: dict[str, str] = {}
    for old, new in sorted(moves.items()):
        if new in dests or new in plan["writes"]:
            raise Refusal(f"{station}: {old} and {dests.get(new, 'a written file')} would both land at {init}/{new}")
        dests[new] = old
    for new in list(dests) + list(plan["writes"]):
        parts = new.split("/")
        if new == "tickets.toml" or (len(parts) == 1 and re.match(r"^(story|spike|bug)-.+\.md$", new)) or (len(parts) > 1 and re.match(r"^(program|initiative|epic)-", parts[0])):
            raise Refusal(f"{station}: {new} would sit beside {init_name}.md, which v7 reads as the earlier layout")
    plan["doc_main"] = sorted(doc_main.items())
    return plan


# ----------------------------------------------------------------------------------------------------- applying


def apply_station(root: Path, plan: dict) -> None:
    src = root / plan["src"]
    init = root / plan["init"]
    for old, new in sorted(plan["moves"].items()):
        target = init / new
        target.parent.mkdir(parents=True, exist_ok=True)
        os.replace(src / old, target)
    for rel, kind in plan["doc_main"]:
        path = init / rel
        d_date = DATE.search(path.parent.name)
        text = path.read_text(encoding="utf-8")
        fields = {"type": kind, "title": FM.Quoted(next((ln[2:].strip() for ln in text.splitlines() if ln.startswith("# ")), path.stem))}
        meta = meta_of(text)
        created = d_date.group(0) if d_date else next((m.group(0) for k in ("created", "date", "updated") if (m := DATE.search(str(meta.get(k, ""))))), None)
        if created:
            fields["created"] = created
        add_missing(path, fields)
    for rel, edit in sorted(plan["edits"].items()):
        path = init / rel
        text = path.read_text(encoding="utf-8")
        meta, body = split(text)
        if meta is None:
            raise Refusal(f"{plan['station']}: {rel} has no frontmatter to rewrite")
        new_meta = rewrite_meta(meta, edit["fields"], edit.get("remove", ()), f"{plan['init']}/{rel}")
        path.write_text(f"---\n{new_meta}---\n{body.rstrip(chr(10))}{edit.get('append', '')}" if edit.get("append") else f"---\n{new_meta}---\n{body}", encoding="utf-8")
    for rel, text in sorted(plan["writes"].items()):
        path = init / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    remove_empty(src)


def check_edits(root: Path, plan: dict) -> None:
    """Every frontmatter rewrite is tried on its v6 file before anything moves, so a refusal leaves the tree as it was."""
    old_of = {new: old for old, new in plan["moves"].items()}
    for rel, edit in sorted(plan["edits"].items()):
        where = f"{plan['src']}/{old_of[rel]}"
        meta, _body = split((root / where).read_text(encoding="utf-8"))
        if meta is None:
            raise Refusal(f"{plan['station']}: {where} has no frontmatter to rewrite")
        rewrite_meta(meta, edit["fields"], edit.get("remove", ()), where)


def entries_of(meta: str) -> tuple[str, list[tuple[str, str]]]:
    """The lines before the first key, and each top-level entry's key and lines, as a YAML parser reads them."""
    lines = meta.splitlines(keepends=True)
    try:
        node = yaml.compose(meta, Loader=yaml.BaseLoader)
    except yaml.YAMLError:
        return meta, []
    starts = [(k.value, k.start_mark.line) for k, _v in node.value] if isinstance(node, yaml.MappingNode) else []
    if not starts:
        return meta, []
    ends = [line for _k, line in starts[1:]] + [len(lines)]
    return "".join(lines[: starts[0][1]]), [(k, "".join(lines[a:b])) for (k, a), b in zip(starts, ends, strict=True)]


def lost_keys(meta: str, new: str | None, fields: dict, remove: tuple[str, ...]) -> list[str]:
    """The keys a rewrite got wrong: an old key neither set nor removed that is gone or changed, a key written twice,
    a field not set, a removed key still there."""
    old = FM.load(meta)
    try:
        got = FM.load(new) if new is not None else None
    except ValueError:
        got = None
    if got is None:
        return [k for k in old if k not in fields and k not in remove]
    keys = [k for k, _t in entries_of(new)[1]]
    return sorted({k for k in old if k not in fields and k not in remove and got.get(k) != old[k]}
                  | {k for k in keys if keys.count(k) > 1} | {k for k in fields if k not in got} | {k for k in remove if k in got})


def rewrite_meta(meta: str, fields: dict, remove: tuple[str, ...], where: str) -> str:
    """Upstream's `set_fields`, which must keep every old key that is neither set nor removed on purpose."""
    try:
        new = FM.set_fields(meta, fields, remove=remove)
    except ValueError:
        new = None
    if not lost_keys(meta, new, fields, remove):
        return new
    # JUDGMENT J28: where set_fields loses a key (it reads the second line on of a multi-line quoted list item as a comment and glues it to the entry before), each multi-line entry is set aside as one line and its original lines spliced back; else refused.
    head, entries = entries_of(meta)
    kept: dict[str, str] = {}
    parts = [head]
    for i, (key, text) in enumerate(entries):
        if text.count("\n") > 1:
            line = yaml.safe_dump({key: f"bmad-v7-kept-entry-{i}"}, width=float("inf"))
            kept[line], text = text, line
        parts.append(text)
    try:
        new = "".join(kept.get(line, line) for line in FM.set_fields("".join(parts), fields, remove=remove).splitlines(keepends=True))
    except ValueError:
        new = None
    lost = lost_keys(meta, new, fields, remove)
    if lost:
        raise Refusal(f"{where}: its frontmatter cannot be rewritten keeping every key; keys {lost} would be lost")
    return new


def add_missing(path: Path, fields: dict) -> None:
    text = path.read_text(encoding="utf-8")
    meta, body = split(text)
    if meta is None:
        path.write_text(FM.dump(fields) + "\n" + text, encoding="utf-8")
        return
    try:
        have = FM.load(meta)
        missing = {k: v for k, v in fields.items() if k not in have}
        if missing:
            path.write_text(f"---\n{FM.set_fields(meta, missing)}---\n{body}", encoding="utf-8")
    except ValueError:
        return  # JUDGMENT J20: a document whose frontmatter cannot be rewritten entry by entry keeps it as written.


def remove_empty(folder: Path) -> None:
    if not folder.exists():
        return
    for d in sorted((p for p in folder.rglob("*") if p.is_dir()), key=lambda p: len(p.parts), reverse=True):
        if not any(d.iterdir()):
            d.rmdir()
    if not any(folder.iterdir()):
        folder.rmdir()


# ----------------------------------------------------------------------------------------------------- path rewrites


def rewrite_paths(root: Path, plans: list[dict]) -> dict:
    """Live paths into a moved folder are rewritten (the guide's "Path rewrites"), store-wide in one pass."""
    file_map: dict[str, str] = {}
    dir_map: dict[str, str] = {}
    old_files: set[str] = set()
    old_dirs: set[str] = set()
    moved_from: dict[str, str] = {}
    for plan in plans:
        dir_map[plan["src"]] = plan["init"]
        for old, new in plan["moves"].items():
            o, n = f"{plan['src']}/{old}", f"{plan['init']}/{new}"
            file_map[o] = n
            moved_from[n] = o
            old_files.add(o)
            op, np_ = Path(o).parent, Path(n).parent
            while op.as_posix() != plan["src"] and op.name == np_.name:
                dir_map.setdefault(op.as_posix(), np_.as_posix())
                op, np_ = op.parent, np_.parent
            for parent in Path(o).parents:
                old_dirs.add(parent.as_posix())

    srcs = tuple(pl["src"] for pl in plans)

    def map_store(p: str) -> str | None:
        p = p.rstrip("/")
        if p in file_map:
            return file_map[p]
        d = p
        while d:
            if d in dir_map:
                return dir_map[d] + p[len(d):]
            d = d.rpartition("/")[0]
        return None

    def existed(p: str) -> bool:
        p = p.rstrip("/")
        if any(p == s or p.startswith(s + "/") for s in srcs):
            return p in old_files or p in old_dirs
        return (root / p).exists()

    stats = {"files": 0, "changed": 0, "tokens": 0}
    targets = [PROJECTS_MD] if (root / PROJECTS_MD).is_file() else []
    for plan in plans:
        init = root / plan["init"]
        skip_dirs = {init / ARCHIVE} | {init / d["new"] for d in [{"new": Path(p).parts[0]} for p in plan["moves"].values() if Path(p).name == "SPEC.md"]}
        for path in files_under(init):
            if path.suffix not in TEXT_SUFFIXES or path.name.startswith(".") or path.name == DEFERRED or path.is_symlink():
                continue
            if any(s == path or s in path.parents for s in skip_dirs):
                continue
            targets.append(path.relative_to(root).as_posix())
    for rel in sorted(set(targets)):
        path = root / rel
        old_rel = moved_from.get(rel, rel)
        old_dir = Path(old_rel).parent
        new_dir = Path(rel).parent
        planning_base = next((pl["src"] for pl in plans if old_rel.startswith(pl["src"] + "/")), None)

        def swap(m: re.Match, rel: str = rel, old_dir: Path = old_dir, new_dir: Path = new_dir, planning_base: str | None = planning_base) -> str:
            tok = m.group(0)
            trail = ""
            while tok.endswith((".", ",")):
                trail, tok = tok[-1] + trail, tok[:-1]
            pre = "{project-root}/" if tok.startswith("{project-root}/") else ""
            body = tok[len(pre):]
            slash = "/" if body.endswith("/") else ""
            if body.startswith(STORE + "/"):
                new = map_store(body)
                if new is None or new == body.rstrip("/"):
                    return m.group(0)
                stats["tokens"] += 1
                return pre + new + slash + trail
            if pre or rel not in moved_from and rel != PROJECTS_MD:
                return m.group(0)
            candidates = [(old_dir.as_posix(), "rel")]
            if not body.startswith(("./", "../")) and planning_base:
                # JUDGMENT J21: a bare path written from the old planning folder is rewritten as a path from the project root.
                candidates.append((planning_base, "root"))
            for base, form in candidates:
                target = os.path.normpath(f"{base}/{body}")
                if target.startswith("..") or not existed(target):
                    continue
                new_target = map_store(target) or target
                if form == "root":
                    if new_target == target:
                        return m.group(0)
                    stats["tokens"] += 1
                    return new_target + slash + trail
                new = os.path.relpath(new_target, new_dir.as_posix())
                if body.startswith("./") and not new.startswith("."):
                    new = "./" + new
                if new == body.rstrip("/"):
                    return m.group(0)
                stats["tokens"] += 1
                return new + slash + trail
            return m.group(0)

        text = path.read_text(encoding="utf-8")
        meta, body = split(text) if rel.endswith(".md") else (None, text)
        stats["files"] += 1
        out = []
        if meta is not None:
            parts = []
            current_keep = False
            for line in meta.splitlines(keepends=True):
                top = re.match(r"^([A-Za-z0-9_-]+):", line)
                if top:
                    current_keep = top.group(1) in KEPT_KEYS
                parts.append(line if current_keep or LOCATION_LINE.match(line) else TOKEN.sub(swap, line))
            out.append("---\n" + "".join(parts) + "---\n")
        for line in body.splitlines(keepends=True):
            out.append(line if LOCATION_LINE.match(line) else TOKEN.sub(swap, line))
        new_text = "".join(out)
        if new_text != text:
            path.write_text(new_text, encoding="utf-8")
            stats["changed"] += 1
    return stats


def rewrite_config(root: Path) -> bool:
    path = root / CUSTOM_CONFIG
    if not path.is_file():
        return False
    text = path.read_text(encoding="utf-8")
    # JUDGMENT J22: TEA's `test_artifacts` names the program folder; one key cannot name eight initiatives (marshal's Story 139.1 resolves one).
    new = re.sub(r'(?m)^test_artifacts = "\{output_folder\}/planning-artifacts"$', 'test_artifacts = "{project-root}/_bmad-output/program-pyforge"', text)
    if new != text:
        path.write_text(new, encoding="utf-8")
    return new != text


# ----------------------------------------------------------------------------------------------------- carry


def carry_station(root: Path, station: str) -> dict:
    """A merge of `main` after the conversion: carry each allowed line into the converted tree."""
    project = f"pyforge-{station}"
    src_rel = f"{V6_PROJECTS}/{project}/{PLANNING}"
    src = root / src_rel
    init_rel = f"{PROGRAM_TICKETS}/{INITIATIVE_PREFIX}{station}"
    homes = read_homes(root, station)
    actions: list[tuple[Path, Path, str]] = []
    for path in files_under(src):
        rel = path.relative_to(src).as_posix()
        home = homes.get(rel)
        target = root / init_rel / home if home else None
        if path.name == DEFERRED and target is not None and target.is_file():
            actions.append((path, target, "rows"))
        elif path.name == MEMLOG and target is not None and target.is_file():
            actions.append((path, target, "lines"))
        elif target is not None and target.is_file() and target.read_bytes() == path.read_bytes():
            actions.append((path, target, "same"))
        else:
            raise Refusal(f"{station}: cannot carry {src_rel}/{rel}: only deferred-work rows and memlog lines are carried after the conversion")
    carried = {"rows": 0, "lines": 0}
    for path, target, kind in actions:
        if kind == "rows":
            carried["rows"] += merge_rows(path.read_text(encoding="utf-8"), target)
        elif kind == "lines":
            carried["lines"] += merge_lines(path.read_text(encoding="utf-8"), target)
        path.unlink()
    remove_empty(src)
    return carried


def read_homes(root: Path, station: str) -> dict[str, str]:
    path = root / RECORD_DIR / f"homes-pyforge-{station}.tsv"
    if not path.is_file():
        raise Refusal(f"{station}: {path.relative_to(root)} is missing, so a line under the v6 path has no known home")
    out = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if line and not line.startswith("#"):
            old, new = line.split("\t")
            out[old] = new
    return out


def blocks(text: str) -> tuple[str, list[tuple[str, str]]]:
    head, out = [], []
    for line in text.splitlines(keepends=True):
        if line.startswith("### "):
            out.append([line.rstrip("\n"), line])
        elif out:
            out[-1][1] += line
        else:
            head.append(line)
    return "".join(head), [(h, b) for h, b in out]


def merge_rows(incoming: str, target: Path) -> int:
    # JUDGMENT J23: a carried row new to the ledger is appended; a row in both whose text differs takes main's text whole.
    head, have = blocks(target.read_text(encoding="utf-8"))
    _h, theirs = blocks(incoming)
    order = [h for h, _b in have]
    merged = dict(have)
    n = 0
    for h, b in theirs:
        if h not in merged:
            order.append(h)
        if merged.get(h) != b:
            merged[h] = b if b.endswith("\n") else b + "\n"
            n += 1
    text = head + "".join(merged[h] if merged[h].endswith("\n") or h == order[-1] else merged[h] + "\n" for h in order)
    target.write_text(text, encoding="utf-8")
    return n


def merge_lines(incoming: str, target: Path) -> int:
    have = target.read_text(encoding="utf-8")
    present = set(have.splitlines())
    new = [line for line in incoming.splitlines() if line.strip() and line not in present]
    if new:
        target.write_text(have.rstrip("\n") + "\n" + "\n".join(new) + "\n", encoding="utf-8")
    return len(new)


# ----------------------------------------------------------------------------------------------------- the record


def write_record(root: Path, plans: list[dict], stats: dict) -> None:
    out = root / RECORD_DIR
    out.mkdir(parents=True, exist_ok=True)
    lines = ["---", "type: migration", 'title: "v6 to v7 conversion of the eight station projects"', "status: done", "---", "",
             "# v6 to v7 conversion record", "",
             "Written by `scripts/bmad_v7_convert.py` (steward Story 164.3); a rerun on the same input writes the same bytes.",
             "The judgments are listed in `docs/governance/bmad-v7-conversion-judgments.toml`.", ""]
    for plan in plans:
        st = plan["station"]
        lines += [f"## {st}", "", f"- From `{plan['src']}/` to `{plan['init']}/`; {len(plan['moves'])} files moved, {len(plan['writes'])} written.",
                  f"- Requirements derived from the PRD: {plan['frs']}. `needs:` notes: {plan['needs']}.",
                  f"- Plans with no trustworthy `baseline_revision` ({len(plan['missing_baseline'])}): "
                  + (", ".join(f"{st} {k}" for k in plan["missing_baseline"]) or "none") + "."]
        for s in plan["superseded"]:
            lines.append(f"- Superseded: `{s['key']}` ({', '.join(s['superseded'])}) -> {s['successor'] or 'no successor'}, status `{s['status']}`.")
        lines += [f"- Flag: {f}" for f in plan["flags"]]
        lines += [f"- Left in `specs/` (no build record): `{f}`" for f in plan["other_specs"]]
        lines.append("")
        homes = ["# v6 path (relative to the planning folder)\tits home (relative to the initiative)"]
        homes += [f"{old}\t{new}" for old, new in sorted(plan["moves"].items())]
        (out / f"homes-pyforge-{st}.tsv").write_text("\n".join(homes) + "\n", encoding="utf-8")
    lines += ["## Path rewrites", "", f"- Files read: {stats['files']}; files changed: {stats['changed']}; paths rewritten: {stats['tokens']}.", ""]
    (out / "migration-v6-v7.md").write_text("\n".join(lines), encoding="utf-8")


# ----------------------------------------------------------------------------------------------------- main


def check_program(root: Path, stations: list[str]) -> None:
    if not (root / PROGRAM / "program-pyforge.md").is_file():
        raise Refusal(f"{PROGRAM}/program-pyforge.md is missing: the program container is written by hand first")
    toml = root / PROGRAM_TICKETS / "tickets.toml"
    text = toml.read_text(encoding="utf-8") if toml.is_file() else ""
    for st in stations:
        if f'"{INITIATIVE_PREFIX}{st}"' not in text:
            raise Refusal(f"{PROGRAM_TICKETS}/tickets.toml names no initiative {INITIATIVE_PREFIX}{st}")


def main(argv: list[str] | None = None) -> int:
    global FM
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--root", default=".", help="the repository root (default: .)")
    parser.add_argument("--station", action="append", choices=STATIONS, help="convert only this station (repeatable)")
    args = parser.parse_args(argv)
    root = Path(args.root).resolve()
    try:
        FM = load_frontmatter(root)
        stations = sorted(args.station or STATIONS)
        present = [s for s in stations if (root / V6_PROJECTS / f"pyforge-{s}" / PLANNING).is_dir()]
        to_convert = [s for s in present if not (root / PROGRAM_TICKETS / f"{INITIATIVE_PREFIX}{s}").exists()]
        to_carry = [s for s in present if s not in to_convert]
        if to_convert:
            check_program(root, to_convert)
        plans = [plan_station(root, s) for s in to_convert]
        for plan in plans:
            check_edits(root, plan)
        for s in to_carry:
            read_homes(root, s)
    except Refusal as exc:
        print(f"refused: {exc}", file=sys.stderr)
        return 1
    carried = {}
    for s in to_carry:
        try:
            carried[s] = carry_station(root, s)
        except Refusal as exc:
            print(f"refused: {exc}", file=sys.stderr)
            return 1
    for plan in plans:
        apply_station(root, plan)
    stats = {"files": 0, "changed": 0, "tokens": 0}
    if plans:
        stats = rewrite_paths(root, plans)
        rewrite_config(root)
        write_record(root, plans, stats)
    summary = {"converted": [p["station"] for p in plans], "carried": carried,
               "stations": {p["station"]: {"moved": len(p["moves"]), "written": len(p["writes"]), "needs": p["needs"],
                                           "missing_baseline": len(p["missing_baseline"]), "superseded": p["superseded"],
                                           "flags": len(p["flags"])} for p in plans},
               "path_rewrites": stats}
    print(json.dumps(summary, indent=1, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
