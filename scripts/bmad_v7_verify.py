#!/usr/bin/env python3
"""Judge each station of the converted v7 program tree against its archived v6 sources and the tree before.

steward Story 164.3 (STEWRD-CAP-194). For each station initiative under
`_bmad-output/program-pyforge/tickets/`, it reads the archived `epics.md` and `sprint-status-ledger.yaml`
(`archive-v6/`), the tree before the conversion (`--before`: a folder, or a git revision of `--root`) and the
converted tree, and names each difference as one line `FINDING <station> <key>: <what>` on stderr:

- the `[[epic]]` tables equal the `## Epic` headings, and each epic's entries its `### Story` headings;
- every ledger story key is exactly one entry's `v6_key`;
- each ticket's status is its ledger row's under the guide's status map (a `blocked` story stays `blocked`); a key
  whose only story spec reads `superseded` is `dropped` and is listed with its ledger row's status (operator ruling
  2026-12-07 (af)); a key whose superseded story spec names a successor takes the successor's status, is listed with
  both files, and fails when that status differs from its ledger row's (operator ruling 2026-12-10 (bm)); a
  `superseded_by` that names no story spec of its Story fails;
- every plan and story file parses under v7's frontmatter reader, and `tickets.py status` exits 0 with no problem;
- every file of the v6 planning folder has a home, and nothing is left under the v6 path; a file the conversion moves
  unchanged (the archive, a Spec folder, a dot file, a file it does not rewrite) reads byte for byte as before, a
  memlog begins with its v6 bytes (a carry only appends), any other text file differs only in a rewritten path and an
  added frontmatter key, and a plan holds its story spec's body and its story's criteria from the archived `epics.md`;
- each entry's `after` names exactly its own-station Deps in the archived `epics.md`, each as its entry or its epic,
  but an edge the conversion kept as a note because it would close a cycle;
- one `needs:` note for each dependency on another station's story in the archived `epics.md`;
- every `location:` line of the deferral ledger and of each story spec's `deferred:` reads byte for byte as before;
- a story file or plan keeps every frontmatter key its story spec had: the `surface`, `difficulty`, `flag` and
  `deferred` as written, any other with only its paths rewritten, but the keys listed in `ON_PURPOSE` and a
  `LIST_KEYS` value that is no list of strings, which is kept as `v6_<key>`; a plan's `baseline_revision` is the story
  spec's trustworthy `baseline_revision`, else its trustworthy `baseline_commit`, else absent;
- no path of the initiative is longer than the bound the judgments companion states.

It holds the store's path constants itself (a named exemption of marshal's guard on `program-pyforge`,
`initiative-pyforge-` and `method/scripts/tickets.py`). Upstream's `tickets.py` and `frontmatter.py` are called.

    python scripts/bmad_v7_verify.py --root . --before <folder or revision> [--station <name> ...]

Exit 0 no finding; 1 a finding; 2 cannot measure. A JSON summary of every station goes to stdout.
"""

from __future__ import annotations

import argparse
import collections
import importlib.util
import io
import json
import re
import subprocess
import sys
import tarfile
import tempfile
import tomllib
from pathlib import Path
from types import ModuleType

import yaml

STATIONS = ("atlas", "doctor", "herald", "marshal", "mason", "scribe", "steward", "warden")
V6_PROJECTS = "_bmad-output/projects"
PLANNING = "planning-artifacts"
PROGRAM = "_bmad-output/program-pyforge"
PROGRAM_TICKETS = "_bmad-output/program-pyforge/tickets"
INITIATIVE_PREFIX = "initiative-pyforge-"
GUILD = "initiative-pyforge-guild"
RECORD_DIR = "_bmad-output/program-pyforge/migration-v6-v7"
FRONTMATTER_PY = "_bmad/method/scripts/frontmatter.py"
TICKETS_PY = "_bmad/method/scripts/tickets.py"
COMPANION = Path(__file__).resolve().parents[1] / "docs" / "governance" / "bmad-v7-conversion-judgments.toml"
ARCHIVE = "archive-v6"
STATUS_MAP = {"backlog": "", "ready-for-dev": "ready-for-dev", "in-progress": "in-progress", "review": "in-review",
              "in-review": "in-review", "done": "done", "drafted": "ready-for-dev", "contexted": "ready-for-dev",
              "blocked": "blocked"}
# A story spec's frontmatter keys the conversion never rewrites, not even a path in them: they read as before.
KEPT = ("surface", "surface-drift-exclude", "difficulty", "flag", "deferred")
# The keys the conversion sets, renames or removes on purpose, listed once by name, by the file a story spec becomes:
# a plan sets `type` (the guide's build type), `ticket` and `status` (the guide's status map) and keeps
# `baseline_revision` only when it is trustworthy; a story file sets `id`, `parent`, `after`, `hitl` and `status`, and
# keeps the story spec's `type` and `status` as `v6_type` and `v6_status`. Every other key reads in the plan or story
# file as in the story spec, a rewritten path aside.
ON_PURPOSE = {
    "plan": {"type": None, "ticket": None, "status": None, "baseline_revision": None},
    "story": {"type": "v6_type", "status": "v6_status", "id": None, "parent": None, "after": None, "hitl": None},
}
# and either kind keeps a `context`, `invariants` or `okrs` that is no list of strings as `v6_<key>` (tickets.py reads
# each as a list of strings)
LIST_KEYS = ("context", "invariants", "okrs")
# a plan's `baseline_revision` is the story spec's when trustworthy, else its trustworthy `baseline_commit`, else none
# (scripts/bmad_v7_convert.py `TRUSTWORTHY_BASELINE`, judgments J18 and J32)
TRUSTWORTHY_BASELINE = re.compile(r"^[0-9a-f]{7,40}$")
# the conversion's path token (scripts/bmad_v7_convert.py `TOKEN`), mirrored: two values that differ only in a path
# the conversion rewrote are the same value
TOKEN = re.compile(r"(?<![\w.@~+:/-])(?!/)(?:\{project-root\}/)?[A-Za-z0-9_.@~+-]*(?:/[A-Za-z0-9_.@~+-]+)+/?")
EPIC_H = re.compile(r"^## Epic (\d+[a-z]?):\s*(.+?)\s*$")
STORY_H = re.compile(r"^### Story (\d+)\.(\d+[a-z]?):\s*(.+?)\s*$")
STORY_FILE = re.compile(r"^spec-(\d+)-(\d+[a-z]?)-(.+)\.md$")
LOCATION = re.compile(r"^\s*(?:-\s+)?location:")
# the conversion rewrites paths only in these (scripts/bmad_v7_convert.py `TEXT_SUFFIXES`), never in a dot file, the
# archive, a Spec folder or the deferral ledger; any other file moves as it is
TEXT_SUFFIXES = (".md", ".toml", ".yaml", ".yml", ".json")
CYCLE_NOTE = re.compile(r"^v6 Deps names (.+); as `after` it would close a cycle$")
# what the rewriter may put where a path token was: a path, a bare name, or `{project-root}/` and a path
PATH_RUN = "[A-Za-z0-9_.@~+/{}-]*"
DEPS_FIELD = re.compile(r"\*\*(?:Deps|Depends on):\*\* ?(.*?)(?:\s*•|\n|$)")
DEP = re.compile(r"(?:(?P<station>[a-z][a-z0-9-]*):)?(?:S-)?(?P<epic>\d+)\.(?P<num>\d+[a-z]?|\*)", re.I)
NO_DEP = re.compile(r"^\s*(?:—|–|-|none|nothing|n/?a)(?![\w-])", re.I)
FOREIGN_LEAD = re.compile(rf"(?<![\w-])((?:pyforge-)?(?:{'|'.join(STATIONS)}))\s+(?:Stor(?:y|ies)\s+)?$", re.I)


class CannotMeasure(Exception):
    pass


def load_module(path: Path, name: str) -> ModuleType:
    if not path.is_file():
        raise CannotMeasure(f"{path} is missing")
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def before_tree(root: Path, before: str, keep: list[tempfile.TemporaryDirectory]) -> Path:
    path = Path(before)
    if path.is_dir():
        return path.resolve()
    proc = subprocess.run(["git", "-C", str(root), "archive", "--format=tar", before, "--", V6_PROJECTS],
                          capture_output=True, check=False)
    if proc.returncode != 0:
        raise CannotMeasure(f"--before {before!r} is neither a folder nor a revision of {root}: {proc.stderr.decode()[:200]}")
    tmp = tempfile.TemporaryDirectory(prefix="bmad-v7-before-")
    keep.append(tmp)
    with tarfile.open(fileobj=io.BytesIO(proc.stdout)) as tar:
        tar.extractall(tmp.name, filter="data")
    return Path(tmp.name)


def headings(text: str) -> list[dict]:
    epics: list[dict] = []
    fence = False
    story = None
    for line in text.splitlines():
        if line.lstrip().startswith(("```", "~~~")):
            fence = not fence
        if fence:
            if story is not None:
                story["block"].append(line)
            continue
        if line.startswith("## "):
            m = EPIC_H.match(line)
            epics.append({"n": m.group(1), "title": m.group(2), "stories": []}) if m else None
            story = None
            if not m:
                epics.append({"n": None, "title": None, "stories": []})
            continue
        if line.startswith("### "):
            m = STORY_H.match(line)
            if m and epics and epics[-1]["n"] is not None:
                story = {"n": m.group(1), "m": m.group(2), "title": m.group(3), "block": []}
                epics[-1]["stories"].append(story)
                continue
            story = None if not (epics and epics[-1]["n"] is not None) else story
        if story is not None:
            story["block"].append(line)
    return [e for e in epics if e["n"] is not None]


def foreign_deps(block: list[str], station: str) -> list[str]:
    m = DEPS_FIELD.search("\n".join(block))
    text = m.group(1).strip() if m else ""
    if not text or NO_DEP.match(text):
        return []
    out = []
    for d in DEP.finditer(text):
        other = (d.group("station") or "").lower().removeprefix("pyforge-")
        if not other:
            lead = FOREIGN_LEAD.search(text[: d.start()])
            other = lead.group(1).lower().removeprefix("pyforge-") if lead else ""
        if other and other != station:
            out.append(f"needs: {other}:{d.group('epic')}.{d.group('num')}")
    return out


def own_deps(block: list[str], station: str) -> tuple[list[tuple[str, str]], list[str]]:
    """(own stories, own whole epics) a story's Deps names, under the same grammar as `foreign_deps`."""
    m = DEPS_FIELD.search("\n".join(block))
    text = m.group(1).strip() if m else ""
    own: list[tuple[str, str]] = []
    whole: list[str] = []
    if not text or NO_DEP.match(text):
        return own, whole
    for d in DEP.finditer(text):
        other = (d.group("station") or "").lower().removeprefix("pyforge-")
        if not other:
            lead = FOREIGN_LEAD.search(text[: d.start()])
            other = lead.group(1).lower().removeprefix("pyforge-") if lead else ""
        if other and other != station:
            continue
        if d.group("num") == "*":
            whole.append(d.group("epic"))
        else:
            own.append((d.group("epic"), d.group("num")))
    return own, whole


def line_same(old: str, new: str) -> bool:
    """`new` reads as `old` with each path token replaced by a path, the one change the rewriter makes to a line (a
    rewritten path may be a bare folder or file name, so the new line is matched against the old one's pattern)."""
    if old == new:
        return True
    return re.fullmatch(PATH_RUN.join(re.escape(part) for part in TOKEN.split(old)), new) is not None


def lines_same(old: list[str], new: list[str]) -> bool:
    return len(old) == len(new) and all(line_same(a, b) for a, b in zip(old, new, strict=True))


def text_same(old: str, new: str) -> bool:
    return lines_same(old.strip("\n").split("\n"), new.strip("\n").split("\n"))


def body_of(fm: ModuleType, text: str) -> str:
    try:
        return fm.split(text)[1]
    except ValueError:
        return text


def content_finding(f: str, home: str, a: bytes, b: bytes, spec_dirs: set[str], criteria: dict[str, str], fm: ModuleType) -> str:
    """What is wrong with the home of v6 file `f` (bytes `a`) whose bytes `b` differ, or "" when the change is the
    conversion's own."""
    name = Path(f).name
    if name == ".memlog.md":
        return "" if b.startswith(a.rstrip(b"\n")) else "does not begin with the v6 memlog's lines"
    if name == "deferred-work-ledger.md":
        return ""  # a carry merges rows into it (judgment J23); its `location:` lines are compared on their own
    if (home.startswith(ARCHIVE + "/") or any(f.startswith(d + "/") for d in spec_dirs) or name.startswith(".")
            or Path(f).suffix not in TEXT_SUFFIXES):
        return "is not the v6 file byte for byte, which the conversion moves unchanged"
    old, new = a.decode("utf-8", errors="replace"), b.decode("utf-8", errors="replace")
    old_body, new_body = body_of(fm, old), body_of(fm, new)
    if f in criteria:  # a story spec that is now a plan: its body, then its story's criteria from the archived epics.md
        head, lines, crit = old_body.rstrip("\n").split("\n"), new_body.split("\n"), criteria[f].rstrip("\n").split("\n")
        if not lines_same(head, lines[: len(head)]):
            return "does not hold its story spec's body"
        held = any(lines_same(crit, lines[i : i + len(crit)]) for i in range(len(head), len(lines)) if lines[i] == crit[0])
        return "" if held else "does not hold its story's criteria from the archived epics.md"
    if STORY_FILE.match(name) and home.startswith("tickets/"):  # a story file; its keys are compared on their own
        return "" if text_same(old_body, new_body) else "does not hold its story spec's body"
    mo, mn = frontmatter_entries(fm, old)[0], frontmatter_entries(fm, new)[0]
    if mo:
        lost = sorted(k for k in mo if not mn or k not in mn or not same_but_paths(mo[k], mn[k]))
        if lost:
            return f"does not keep its frontmatter keys {lost}"
    return "" if text_same(old_body, new_body) else "differs from the v6 file by more than a rewritten path"


def same_but_paths(a: object, b: object) -> bool:
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(same_but_paths(a[k], b[k]) for k in a)
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(same_but_paths(x, y) for x, y in zip(a, b, strict=True))
    if isinstance(a, str) and isinstance(b, str):
        return a == b or lines_same(a.split("\n"), b.split("\n"))
    return a == b


def frontmatter_findings(meta: dict, after: dict | None, home: str) -> list[tuple[str, str]]:
    """(key, what) for each story spec key its plan or story file does not keep as the conversion means to."""
    if after is None:
        return [(k, "lost its") for k in meta]
    kind = "plan" if home.endswith("-plan.md") else "story" if home.startswith("tickets/") else ""
    renamed = ON_PURPOSE.get(kind, {})
    out = []
    for k, v in meta.items():
        if kind and k in LIST_KEYS and v not in (None, "") and not (isinstance(v, list) and all(isinstance(x, str) for x in v)):
            if k in after or not same_but_paths(v, after.get(f"v6_{k}")):
                out.append((k, f"did not keep as `v6_{k}`"))
        elif k in renamed:
            if renamed[k] and str(after.get(renamed[k], "")).strip().lower() != str(v).strip().lower():
                out.append((k, f"did not keep as `{renamed[k]}`"))
        elif k not in after:
            out.append((k, "lost its"))
        elif (after[k] != v) if k in KEPT else not same_but_paths(v, after[k]):
            out.append((k, "changed its"))
    if kind == "plan":
        trusted = [str(meta.get(k) or "").strip() for k in ("baseline_revision", "baseline_commit")]
        want = next((b for b in trusted if TRUSTWORTHY_BASELINE.match(b)), "")
        have = str(after.get("baseline_revision") or "").strip() if "baseline_revision" in after else None
        if want and have != want:
            out.append(("baseline_revision", f"does not carry the trustworthy baseline {want} as"))
        elif not want and have is not None:
            out.append(("baseline_revision", "keeps an untrustworthy"))
    return out


_PARSED: dict[str, tuple[dict | None, str]] = {}


def parsed(fm: ModuleType, path: Path) -> dict | None:
    """A file's frontmatter under v7's typed reader, read once per run."""
    key = str(path)
    if key not in _PARSED:
        _PARSED[key] = frontmatter_entries(fm, path.read_text(encoding="utf-8"))
    return _PARSED[key][0]


def frontmatter_entries(fm: ModuleType, text: str) -> tuple[dict | None, str]:
    try:
        meta, _ = fm.split(text)
    except ValueError:
        return None, ""
    try:
        return fm.load(meta, typed=True), meta
    except ValueError:
        return None, meta


def location_lines(text: str, *, frontmatter_only: bool, fm: ModuleType) -> list[str]:
    if frontmatter_only:
        try:
            text, _ = fm.split(text)
        except ValueError:
            return []
    return [line for line in text.splitlines() if LOCATION.match(line)]


def verify_station(root: Path, before: Path, station: str, fm: ModuleType, bound: int) -> tuple[list[str], dict]:
    out: list[str] = []
    project = f"pyforge-{station}"
    init_rel = f"{PROGRAM_TICKETS}/{INITIATIVE_PREFIX}{station}"
    init = root / init_rel
    src_rel = f"{V6_PROJECTS}/{project}/{PLANNING}"
    old = before / src_rel

    def finding(key: str, what: str) -> None:
        out.append(f"FINDING {station} {key}: {what}")

    summary: dict = {}
    if not old.is_dir():
        raise CannotMeasure(f"the tree before holds no {src_rel}")
    for name in ("epics.md", "sprint-status-ledger.yaml"):
        a, b = init / ARCHIVE / name, old / name
        if not a.is_file() or a.read_bytes() != b.read_bytes():
            finding(name, f"{init_rel}/{ARCHIVE}/{name} is not the v6 {name} byte for byte")
    epics_text = (init / ARCHIVE / "epics.md").read_text(encoding="utf-8") if (init / ARCHIVE / "epics.md").is_file() else ""
    want = headings(epics_text)
    ledger_path = init / ARCHIVE / "sprint-status-ledger.yaml"
    ledger = (yaml.safe_load(ledger_path.read_text(encoding="utf-8")) or {}).get("development_status", {}) if ledger_path.is_file() else {}
    ledger = {str(k): str(v) for k, v in ledger.items()}
    story_keys = {k: v for k, v in ledger.items() if re.match(r"^\d+-\d+[a-z]?-", k)}
    key_of = {tuple(re.match(r"^(\d+)-(\d+[a-z]?)-", k).groups()): k for k in story_keys}

    # the epic tables and the entries
    top = init / "tickets" / "tickets.toml"
    epic_rows = tomllib.loads(top.read_text(encoding="utf-8")).get("epic", []) if top.is_file() else []
    got_epics = [(str(e.get("id")), e.get("title")) for e in epic_rows]
    for i, e in enumerate(want):
        if i >= len(got_epics) or got_epics[i] != (e["n"], e["title"]):
            finding(f"epic-{e['n']}", f"the [[epic]] table at position {i + 1} is not `## Epic {e['n']}: {e['title']}`")
    for extra in got_epics[len(want):]:
        finding(f"epic-{extra[0]}", "an [[epic]] table with no `## Epic` heading")
    entries: list[tuple[str, dict]] = []
    for i, e in enumerate(epic_rows):
        toml = init / "tickets" / str(e.get("slug")) / "tickets" / "tickets.toml"
        rows = tomllib.loads(toml.read_text(encoding="utf-8")).get("entry", []) if toml.is_file() else []
        entries += [(str(e.get("slug")), r) for r in rows]
        if i < len(want):
            heads = want[i]["stories"]
            for j, s in enumerate(heads):
                key = key_of.get((s["n"], s["m"]), f"{s['n']}.{s['m']}")
                r = rows[j] if j < len(rows) else None
                if r is None or r.get("title") != s["title"] or not str(r.get("v6_key", "")).startswith(f"{s['n']}-{s['m']}-"):
                    finding(key, f"epic-{e.get('id')} has no entry at position {j + 1} for `### Story {s['n']}.{s['m']}: {s['title']}`")
            for r in rows[len(heads):]:
                finding(str(r.get("v6_key")), f"epic-{e.get('id')} holds an entry with no `### Story` heading")
    counts = collections.Counter(str(r.get("v6_key")) for _s, r in entries)
    for key in sorted(story_keys):
        if counts[key] != 1:
            finding(key, f"the ledger key appears {counts[key]} times as a v6_key, not once")

    # tickets.py, the plans and the story files
    proc = subprocess.run([sys.executable, str(root / TICKETS_PY), "--project-root", str(root), "status", str(init)],
                          capture_output=True, text=True, check=False)
    rows_by = {}
    if proc.returncode != 0:
        finding("tickets.py", f"`tickets.py status {init_rel}` exits {proc.returncode}: {(proc.stdout + proc.stderr)[:300]}")
    else:
        status = json.loads(proc.stdout)
        for p in status.get("problems", []):
            finding("tickets.py", f"problem: {p}")
        rows_by = {(t["epic"], t["id"]): t for t in status["tickets"]}
    for path in sorted((init / "tickets").glob("epic-*/tickets/*.md")):
        meta = parsed(fm, path)
        if meta is None:
            finding(path.name, f"{path.relative_to(root)} does not parse under v7's frontmatter reader")

    # the story specs before, the statuses and the superseded
    specs: dict[tuple[str, str], list[dict]] = {}
    for p in sorted((old / "specs").glob("spec-*.md")) if (old / "specs").is_dir() else []:
        m = STORY_FILE.match(p.name)
        meta = parsed(fm, p)
        if m and meta is not None and "status" in meta:
            specs.setdefault((m.group(1), m.group(2)), []).append({"name": p.name, "file": f"specs/{p.name}", "meta": meta})
    dropped, successors = [], []
    nm_of_entry = {}
    for slug, r in entries:
        mm = re.match(r"^(\d+)-(\d+[a-z]?)-", str(r.get("v6_key")))
        if mm:
            nm_of_entry[(mm.group(1), mm.group(2))] = (slug, r)
    for (n, m_), key in sorted(key_of.items()):
        if (n, m_) not in nm_of_entry:
            continue
        slug, r = nm_of_entry[(n, m_)]
        recs = specs.get((n, m_), [])
        names = {x["name"] for x in recs}
        sup = [x for x in recs if str(x["meta"].get("status")) == "superseded"]
        successor = None
        for x in sup:
            by = str(x["meta"].get("superseded_by") or "").strip()
            if by and by not in names:
                finding(key, f"{x['name']} names superseded_by {by}, which is no story spec of Story {n}.{m_}")
            elif by:
                successor = next(y for y in recs if y["name"] == by)
                sup_name = x["name"]
        led = story_keys[key]
        if successor is not None:
            expected = STATUS_MAP.get(str(successor["meta"].get("status")), "?")
            successors.append({"key": key, "superseded": sup_name, "successor": successor["name"], "status": expected, "ledger": led})
            if expected != STATUS_MAP.get(led, "?"):
                finding(key, f"its successor {successor['name']} reads {expected!r}, its ledger row {led!r}")
        elif sup and len(sup) == len(recs):
            expected = "dropped"
            dropped.append({"key": key, "ledger": led})
        else:
            expected = STATUS_MAP.get(led, "?")
        row = rows_by.get((slug, r.get("id")))
        if rows_by and row is None:
            finding(key, f"`tickets.py status` shows no ticket {slug}/{r.get('id')}")
        elif row is not None and row["status"] != expected:
            finding(key, f"the ticket's status is {row['status']!r}; its ledger row {led!r} maps to {expected!r}")

    # homes, the v6 path, the locations and the kept keys
    homes_file = root / RECORD_DIR / f"homes-{project}.tsv"
    homes = {}
    if homes_file.is_file():
        for line in homes_file.read_text(encoding="utf-8").splitlines():
            if line and not line.startswith("#"):
                a, b = line.split("\t")
                homes[a] = b
    else:
        finding("homes", f"{RECORD_DIR}/homes-{project}.tsv is missing")
    before_files = sorted(p.relative_to(old).as_posix() for p in old.rglob("*") if p.is_file())
    for f in before_files:
        if f not in homes:
            finding(f, "the v6 file has no home in the conversion's record")
        elif not (init / homes[f]).is_file():
            finding(f, f"its home {init_rel}/{homes[f]} is missing")
    left = root / src_rel
    if left.exists():
        for p in sorted(x for x in left.rglob("*") if x.is_file()):
            finding(p.relative_to(root).as_posix(), "a file is left under the v6 planning path")
    spec_dirs = {Path(f).parent.as_posix() for f in before_files if re.fullmatch(r"specs/spec-[^/]+/SPEC\.md", f)}
    blocks = {(s["n"], s["m"]): "\n".join(s["block"]).strip("\n") for e in want for s in e["stories"]}
    criteria = {f: f"## Criteria from v6 epics.md (Story {m.group(1)}.{m.group(2)})\n\n{blocks[(m.group(1), m.group(2))]}\n"
                for f in before_files if f in homes and homes[f].endswith("-plan.md")
                and (m := STORY_FILE.match(Path(f).name)) and (m.group(1), m.group(2)) in blocks}
    for f in before_files:
        if f not in homes or not (init / homes[f]).is_file():
            continue
        a, b = (old / f).read_bytes(), (init / homes[f]).read_bytes()
        what = "" if a == b else content_finding(f, homes[f], a, b, spec_dirs, criteria, fm)
        if what:
            finding(f, f"its home {homes[f]} {what}")
        text = (old / f).read_text(encoding="utf-8", errors="replace")
        is_spec = f.startswith("specs/") and STORY_FILE.match(Path(f).name)
        if f.endswith("deferred-work-ledger.md") or is_spec:
            lines = location_lines(text, frontmatter_only=bool(is_spec), fm=fm)
            have = collections.Counter((init / homes[f]).read_text(encoding="utf-8", errors="replace").splitlines())
            for line, n in collections.Counter(lines).items():
                if have[line] < n:
                    finding(f, f"a location line is not kept byte for byte in {homes[f]}: {line.strip()!r}")
        if is_spec:
            meta = parsed(fm, old / f)
            after = parsed(fm, init / homes[f])
            mm = STORY_FILE.match(Path(f).name)
            key = key_of.get((mm.group(1), mm.group(2)), f)
            for k, what in frontmatter_findings(meta or {}, after, homes[f]):
                finding(key, f"{homes[f]} {what} `{k}`, which {Path(f).name} held")

    # after: each own-station Deps of the archived epics.md, as the entry or epic it converted to
    slug_of = {str(e.get("slug")): str(e.get("id")) for e in epic_rows}
    epic_slug = {w["n"]: str(epic_rows[i].get("slug")) for i, w in enumerate(want) if i < len(epic_rows)}
    pos = {nm: f"{slug_of.get(slug)}.{r.get('id')}" for nm, (slug, r) in nm_of_entry.items()}
    for e in want:
        for s in e["stories"]:
            hit = nm_of_entry.get((s["n"], s["m"]))
            if hit is None:
                continue
            slug, r = hit
            own, whole = own_deps(s["block"], station)
            exp: dict[str, str] = {}
            for n, m_ in own:
                if (n, m_) != (s["n"], s["m"]) and (n, m_) in pos:
                    exp.setdefault(pos[(n, m_)], f"{n}.{m_}")
            for n in whole:
                if n in epic_slug and epic_slug[n] != slug:
                    exp.setdefault(epic_slug[n], f"Epic {n}")
            cycles = {c.group(1) for x in r.get("notes", []) if (c := CYCLE_NOTE.match(str(x)))}
            key = key_of.get((s["n"], s["m"]), f"{s['n']}.{s['m']}")
            want_after = sorted(tok for tok, label in exp.items() if label not in cycles)
            got_after = sorted(str(x) for x in r.get("after", []))
            if got_after != want_after:
                finding(key, f"after {got_after} differs from the archived own-station Deps {want_after}")
            for label in sorted(cycles - set(exp.values())):
                finding(key, f"a cycle note names {label}, which its archived Deps do not")

    # needs notes
    want_needs = 0
    for e in want:
        for s in e["stories"]:
            exp = foreign_deps(s["block"], station)
            want_needs += len(exp)
            hit = nm_of_entry.get((s["n"], s["m"]))
            notes = [x for x in (hit[1].get("notes", []) if hit else []) if str(x).startswith("needs: ")]
            if sorted(notes) != sorted(exp):
                finding(key_of.get((s["n"], s["m"]), f"{s['n']}.{s['m']}"), f"needs notes {notes} differ from the archived Deps {exp}")
    # the bound
    longest = 0
    for p in init.rglob("*"):
        rel = p.relative_to(root).as_posix()
        longest = max(longest, len(rel))
        if len(rel) > bound:
            finding(rel, f"the path is {len(rel)} characters, longer than the bound {bound}")
    no_spec = sum(1 for e in want for s in e["stories"] if (s["n"], s["m"]) not in specs)
    summary.update(epics=len(want), stories=sum(len(e["stories"]) for e in want), entries=len(entries),
                   ledger_story_keys=len(story_keys), story_specs=sum(len(v) for v in specs.values()),
                   needs_notes=sum(1 for _s, r in entries for x in r.get("notes", []) if str(x).startswith("needs: ")),
                   needs_in_epics=want_needs, dropped_superseded=dropped, successor_superseded=successors,
                   entries_without_story_spec=no_spec, v6_files=len(before_files), longest_path=longest)
    return out, summary


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--root", default=".")
    parser.add_argument("--before", required=True, help="the tree before the conversion: a folder, or a git revision of --root")
    parser.add_argument("--station", action="append", choices=STATIONS)
    args = parser.parse_args(argv)
    root = Path(args.root).resolve()
    keep: list[tempfile.TemporaryDirectory] = []
    try:
        fm = load_module(root / FRONTMATTER_PY, "bmad_v7_verify_frontmatter")
        bound = int(tomllib.loads(COMPANION.read_text(encoding="utf-8"))["max_path"])
        before = before_tree(root, args.before, keep)
        stations = [s for s in sorted(args.station or STATIONS) if (root / PROGRAM_TICKETS / f"{INITIATIVE_PREFIX}{s}").is_dir()]
        if not stations:
            raise CannotMeasure(f"no station initiative under {PROGRAM_TICKETS}")
        findings: list[str] = []
        report: dict = {"stations": {}}
        proc = subprocess.run([sys.executable, str(root / TICKETS_PY), "--project-root", str(root), "status", str(root / PROGRAM)],
                              capture_output=True, text=True, check=False)
        report["program"] = {"exit": proc.returncode}
        if proc.returncode != 0:
            findings.append(f"FINDING program tickets.py: `tickets.py status {PROGRAM}` exits {proc.returncode}: {(proc.stdout + proc.stderr)[:300]}")
        else:
            data = json.loads(proc.stdout)
            for p in data.get("problems", []):
                findings.append(f"FINDING program tickets.py: problem: {p}")
            report["program"]["problems"] = len(data.get("problems", []))
        guild = root / PROGRAM_TICKETS / GUILD
        if not (guild / f"{GUILD}.md").is_file():
            findings.append(f"FINDING program {GUILD}: the guild initiative is missing")
        elif any((guild / "tickets").glob("epic-*")):
            findings.append(f"FINDING program {GUILD}: the guild initiative holds an epic")
        for st in stations:
            got, summary = verify_station(root, before, st, fm, bound)
            findings += got
            summary["findings"] = len(got)
            report["stations"][st] = summary
    except CannotMeasure as exc:
        print(f"cannot measure: {exc}", file=sys.stderr)
        return 2
    finally:
        for tmp in keep:
            tmp.cleanup()
    print(json.dumps(report, indent=1, sort_keys=True))
    for line in findings:
        print(line, file=sys.stderr)
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
