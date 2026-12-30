#!/usr/bin/env python3
"""Fold each station's Specs into its v7 initiative, repair every id, and write the capability id map.

steward Story 164.4 (STEWRD-CAP-195). The conversion that preceded this fold has left the tree. Upstream's fold (`migrate_v6.py
--fold-specs`, `.agents/skills/bmad/scripts/`) is called as shipped and never copied; this script prepares its
input and repairs its output. A run copies the store and the map aside, folds in place, and writes them back from
the copy when any initiative it names is refused. For each station initiative under `_bmad-output/program-pyforge/tickets/`, in the order
of `INITIATIVES`, and for its Specs one at a time in the order of `FOLD_ORDER`:

1. archive: each `SPEC.md` is copied byte for byte to `archive-v6/specs/<spec folder>/SPEC.md`, and the initiative's
   tree is copied aside (the repair and the citation check read that copy);
2. seal: every `CAP-<n>` the fold could reach is read once from the copy and written as a sealed token the fold's
   own pattern does not match, carrying the text the repair writes back (a citation's Spec read from its qualifier,
   its list, a provenance marker or the station, `cite_tokens` and `resolve`; which of these a bare id may take
   depends on its file, `reading_frame`);
3. rewrite: the Spec's capability lines and sub-entries become the form the fold reads (`- **CAP-<n>**` with
   `intent` and `success`), `pap:` and `daf:` ids among them under numbers no other capability holds; `verified:`
   lines are kept aside; with several Specs in one initiative, each Spec's companions move into the folder the
   prefix table names, and the paths that named them follow;
4. fold: `SPEC.md` takes the name upstream reads, the fold runs, and the ticket must hold one requirement line for
   every capability folded so far (the script stops on a lower count or on any refusal);
5. repair: sealed tokens are written back; each requirement line becomes `- <PREFIX>-CAP-<n>: <text>` with its
   `verified:` lines under it word for word, each PRD-derived line `- <PREFIX>-REQ-<n> (FR-<n>): <text>`; each
   epic's two cover places, its requirement and `Done when` lines and its entries' `covers` take the same ids (the
   placeholders `R<offset+n>` of Story 164.3's J13 among them); an epic that realizes another initiative's
   capability restates it as its own requirement line; the ticket's frontmatter keeps `surface`,
   `surface-drift-exclude`, `owner-dream`, `covers-dreams` and `fold-exemption` as mappings by Spec slug (a Spec
   without a key gets no entry under it; doctor's `chain-sprawl` reads `fold-exemption` there);
6. record: the rows of `docs/foundry/capability-id-map.yaml`, the conversion record's homes and a fold record.

The prefix table is read from the map (its one home); every rule upstream's guide does not state is tagged
`JUDGMENT F<nn>` and listed in `docs/governance/bmad-v7-conversion-judgments.toml`. Two runs on one input write the
same bytes; a run on a folded tree changes nothing. Like the conversion script, it holds the store's path constants
itself (a named exemption of marshal's guard on `program-pyforge`, `initiative-pyforge-` and
`method/scripts/tickets.py`).

    python scripts/bmad_v7_fold.py --root . [--station <name> ...] [--id-form prefix|fold|plain]
    python scripts/bmad_v7_fold.py --root . --repair [--station <name> ...]
    python scripts/bmad_v7_fold.py --root . --append-row <PREFIX>-CAP-<n> [--append-row <PREFIX>-CAP-<n> ...]
    python scripts/bmad_v7_fold.py --root . --ship <PREFIX>-CAP-<n> [--ship <PREFIX>-CAP-<n> ...]

`--check` and the guild step left with `bmad_v7_fold_check.py` and `bmad_v7_fold_guild.py`. `--append-row` and
`--ship` stay the live modes AGENTS.md names.

`--repair` reads only the tree, the map's `cited_as` forms and the homes records under `migration-v6-v7/`: a
qualified or continued v6-form citation the map lists takes its prefixed id, a bare one only in a plan (judgment
F17), a path to a folded Spec's file or folder names its new home (judgment F18), and a relative path the conversion
kept as written in a file it moved is read from where the file stood in v6 (judgment F19). It also writes a station
capability's map `marker` as the archived v6 Spec (`archive-v6/specs/`) marks it first, where the row holds no dated
status marker (`STATUS_MARKER`): a marker that opens `(ready <date>`, `(shipped <date>` or `(retired <date>` was
written by the fold or after it, so it stays (steward Story 179.1). And it writes each archived Spec's
`fold-exemption` as an entry of the initiative ticket's `fold-exemption` mapping where the ticket holds none for that
Spec (the first fold dropped the key; `REPAIRED_FRONTMATTER`). Archive copies, memlogs, the records, frontmatter and
`.toml` ids, a deferral ledger's ids and `location:` lines, and sealed text are left as they are; what it changed and
what it left, with the reason, are printed.

`--append-row` (steward Story 167.1, STEWRD-CAP-201; operator ruling 2026-12-19 (ej)) writes the map row of a
capability minted after the fold, which no Spec folder carries: it reads the capability's line, `- <PREFIX>-CAP-<n>:
<text>`, under `## Requirements` of the initiative ticket the prefix table names for its prefix, builds the row as
`map_rows` builds the fold's (`append_rows`), puts it after the last row of its prefix and writes the map through
`write_map`, so no other byte moves. Every id named is judged before the map is written: an id that already has a
row, an id its ticket holds no line for, an id not of the form `<PREFIX>-CAP-<n>` and a prefix the table lacks are
each refused, and nothing is written.

`--ship` (steward Story 179.1, STEWRD-REQ-86) moves a capability's marker in its map row from `(ready <date>` to
`(shipped <today>`, the text after the date kept, and writes the marker's line alone. The rule is steward's
(`pyforge.steward.cutover_ledger_check`: `covering_stories` and `why_not_shipped`), the one by which
`steward cutover plan --check` reports a `stale-ready-marker`: the marker reads ready, it says neither `not met` nor
`operator act open`, and at least one Story of the live ticket tree covers the capability (its `covers` names it, or a
requirement whose line names it after its arrow), each reading `done`. Every id is judged before the map is written: one
with no row, one named twice and one the rule does not move are each refused with the reason, and nothing is written.

Exit 0 folded, nothing to fold, (with --check) no finding, (with --append-row) every row appended, or (with --ship)
every marker moved; 1 refused or a finding (each on stderr); 2 bad usage.
"""

from __future__ import annotations

import argparse
import collections
import datetime
import importlib
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path
from types import ModuleType

import yaml

STATIONS = ("atlas", "doctor", "herald", "marshal", "mason", "scribe", "steward", "warden")
# JUDGMENT F01: steward's initiative, five Specs and epics, folds first (the Story repairs it first); then the rest.
INITIATIVES = ("steward", "atlas", "doctor", "herald", "marshal", "mason", "scribe", "warden")
PROGRAM = "_bmad-output/program-pyforge"
PROGRAM_TICKETS = "_bmad-output/program-pyforge/tickets"
INITIATIVE_PREFIX = "initiative-pyforge-"
RECORD_DIR = "_bmad-output/program-pyforge/migration-v6-v7"
FRONTMATTER_PY = "_bmad/method/scripts/frontmatter.py"
MIGRATE_PY = ".agents/skills/bmad/scripts/migrate_v6.py"
SKILL_DIR = ".agents/skills/bmad"
MAP = "docs/foundry/capability-id-map.yaml"
LEDGER = "docs/foundry/capability-ledger.yaml"
ARCHIVE = "archive-v6"
UNTOUCHED = ("archive", "archive-v6")
MEMLOG = ".memlog.md"
DEFERRED = "deferred-work-ledger.md"
TEXT_SUFFIXES = (".md", ".toml")
# JUDGMENT F02: the Specs of one initiative fold in this order, the station's own Spec first (upstream removes a
# requirement line that names the folding Spec's folder, so the order is held, never taken from the disk).
FOLD_ORDER = {
    "steward": ("spec-pyforge-steward", "spec-pyforge-unifying-strategy", "spec-python-foundry-cutover",
                "spec-foundry-regenerate-not-fold", "spec-foundry-capability-ledger"),
    "marshal": ("spec-pyforge-marshal", "spec-pyforge-core", "spec-pyforge-testing-charter"),
}
KEPT_FRONTMATTER = ("surface", "surface-drift-exclude", "owner-dream", "covers-dreams", "fold-exemption")
# the kept keys `--repair` writes onto a folded ticket from the archived Specs: the one the first fold dropped. The
# others are left as the ticket holds them, which a later story (a surface reconcile) may have changed on purpose.
REPAIRED_FRONTMATTER = ("fold-exemption",)
# Numbers the fold sees for the ids a Spec defines outside its own CAP-n (no capability holds them).
SPACE_BASE = {"pap": 1000, "daf": 2000}

# sealed token: the fold's `\bCAP-(\d+)\b` cannot match it, and it carries the text the repair writes back
SEAL_OPEN, SEAL_CLOSE, SEAL_HYPHEN = "", "", ""
COMMENT_SEALED = f"{SEAL_OPEN}&lt;!{SEAL_HYPHEN}{SEAL_HYPHEN}{SEAL_CLOSE}"
SEALED = re.compile(f"{SEAL_OPEN}([^{SEAL_CLOSE}]*){SEAL_CLOSE}")

CAP = re.compile(r"(?<![A-Za-z0-9_])CAP-(\d+)(?![0-9])")
CAP_LINE = re.compile(r"^- \*\*(?:(?P<space>pap|daf):)?CAP-(?P<n>\d+)(?P<inbold>(?:[^*]|\*(?!\*))*?)\*\*(?P<rest>.*)$")
DAF_HEADING = re.compile(r"^###\s+`daf:CAP-(?P<n>\d+)`\s+[—–-]\s+(?P<title>.+?)\s*$")
FIELD = re.compile(r"^  - \*\*(?P<name>[A-Za-z][\w -]*?):\*\*\s?(?P<text>.*)$")
LIST_ITEM = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+")
# a provenance marker: `← spec-<old> CAP-n`, the Spec's name and the number written with a space; a name joined by a
# colon (`reads spec-x:CAP-n`, `works with spec-x:CAP-n`) is an annotation of the capability, never a marker
PROVENANCE = re.compile(r"(spec-[a-z][a-z0-9]*(?:-[a-z0-9]+)*)[`*]*\s+[`*]*CAP-(\d+)")
ANNOTATION = re.compile(r"(spec-[a-z][a-z0-9]*(?:-[a-z0-9]+)*)[`*]*:[`*]*CAP-(\d+)")
# a capability's status marker (CHAIN-STANDARD § 4): its FIRST `(shipped|ready|retired) <date>` group, to the
# parenthesis that closes it (`status_marker`); a remark, an amendment or a ledger status written after it is never
# the marker (herald Story 74.1 found 22 map rows that took the line's last parenthetical)
STATUS_MARKER = re.compile(r"\((?:shipped|ready|retired) \d{4}-\d{2}-\d{2}")
# a provenance's last parenthetical, cut from it: the provenance is the Spec and number before it
TRAILING = re.compile(r"\((?:[^()]|\([^()]*\))*\)\s*$")
# a citation's qualifier, read back from the token: `spec-<slug>` (a colon, a space or a possessive between) or a
# short `<word>:` prefix; `spec-<digit>…` is a story spec's file name, never a qualifier
QUAL_SPEC = re.compile(r"(?<![A-Za-z0-9_-])(spec-[a-z][a-z0-9]*(?:-[a-z0-9]+)*)[`*]*(?:'s|’s)?[`*]*(?::|\s)\s*[`*(\[]*$")
QUAL_WORD = re.compile(r"(?<![A-Za-z0-9_-])([a-z][a-z0-9]*(?:-[a-z0-9]+)*):[`*]*$")
GLUED_BEFORE = re.compile(r"(?<![A-Za-z0-9_-])([A-Z][A-Z0-9]{0,5})-$")
# JUDGMENT F03: a list is CAP ids with only list glue between two neighbours (a comma, a semicolon, `/`, `&`, `+`,
# `and`, `or`, `to`, `through`, a dash, `..`, `…`), markup, a possessive and one parenthetical remark allowed.
GLUE = re.compile(
    r"^(?:'s|’s)?[`*)\]]*\s*(?:\([^()]*\))?\s*(?:,\s*and|,\s*or|;\s*and|,|;|/|&|\+|and|or|to|through|–|—|-|\.\.+|…)?"
    r"\s*[`*(\[]*(?:[A-Z][A-Z0-9]{0,5}-)?$")
LIST_SEPARATOR = re.compile(r",|;|/|&|\+|\band\b|\bor\b|\bto\b|\bthrough\b|–|—|-|\.\.|…")  # what GLUE counts as a separator
REQ_LINE = re.compile(r"^- R(?P<m>\d+) \((?P<src>CAP-\d+|FR-[^)]*)\):(?P<text>.*)$")
EPIC_REQ = re.compile(r"^- R(?P<k>\d+) \(parent R(?P<r>\d+)\):(?P<text>.*)$")
COVERS_TOML = re.compile(r"^covers = \[(?P<body>[^\]]*)\]$", re.MULTILINE)
DONE_WHEN = re.compile(r"^(- Every story of this epic is done and requirements )(?P<ids>.+?)( hold\.)$", re.MULTILINE)
OWN_CAPS = r"((?:CAP-\d+)(?:\s*(?:,|and|,\s*and)\s*CAP-\d+)*)"  # judgment J13's own-capability form
FR_AD = re.compile(r"\*\*FR/AD:\*\*\s*([^\n]*)")
LOCATION = re.compile(r"^\s*(?:-\s+)?location:")
# a bare id an arrow points at: a PRD line's `← CAP-n`, a re-key's `→ CAP-n`
LINE_OPENING = re.compile(r"[\s>*`(\[-]*$")  # what may stand before the first id of a line
ARROW = re.compile(r"(?:←|<-|→|->)\s*[`*(\[]*$")
# what follows an id that is the left-hand side of a re-key, `CAP-1 -> CAP-288`: a forward arrow, then a capability id
# (or the line's end, where the re-key wraps)
REKEY = re.compile(
    r"^[`*)\]]*\s*(?:→|->)\s*(?:[`*(\[]*(?:(?:spec-[a-z][a-z0-9-]*[`*]*[:\s]\s*|[a-z][\w-]*:)[`*]*)?"
    r"(?:[A-Z][A-Z0-9]{0,5}-)?CAP-\d+|$)"
)
# a provenance remark after a capability id, `CAP-163 (← CAP-5`: the number an absorbed Spec gave that capability
REMARK = re.compile(r"CAP-\d+[`*]*\s*\(\s*(?:←|<-)\s*[`*(\[]*$")
DECLARED_SPEC = re.compile(r"^spec:\s*['\"]?(?P<value>[^'\"\s]+)['\"]?\s*$", re.MULTILINE)
# the files whose bare ids may read through an absorbed Spec's provenance marker (judgments F05 and F13)
PROVENANCE_FRAMES = ("plan", "epic")


class Refusal(Exception):
    """The fold cannot go on; the reason names the station and the Spec."""


def load_module(path: Path, name: str) -> ModuleType:
    if not path.is_file():
        raise Refusal(f"{path} is missing")
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def read(path: Path) -> str:
    return path.read_bytes().decode("utf-8")


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode("utf-8"))


def q(value: str) -> str:
    """A YAML double-quoted scalar (JSON's escaping is YAML's)."""
    return json.dumps(value, ensure_ascii=False)


# ----------------------------------------------------------------------------------------------------- the map


def load_table(root: Path) -> list[dict]:
    """The prefix table, read from the map (its one home), each row checked."""
    path = root / MAP
    if not path.is_file():
        raise Refusal(f"{MAP} is missing: its prefix table is written by hand first")
    data = yaml.safe_load(read(path)) or {}
    rows = data.get("prefixes") or []
    check_table(rows)
    return rows


def check_table(rows: list[dict]) -> None:
    seen: dict[str, str] = {}
    for row in rows:
        prefix, key = str(row.get("prefix", "")), f"{row.get('spec')}/{row.get('space', 'CAP')}"
        if not re.fullmatch(r"[A-Z][A-Z0-9]{0,5}", prefix):
            raise Refusal(f"prefix {prefix!r} of {key} is not uppercase, starts with no letter or is longer than six characters")
        if prefix in seen:
            raise Refusal(f"prefix {prefix!r} is given to two Specs: {seen[prefix]} and {key}")
        seen[prefix] = key


def qualifiers(table: list[dict]) -> dict[str, dict]:
    out: dict[str, dict] = {}
    for row in table:
        for word in row.get("cited_by") or []:
            out[str(word)] = row
    return out


def by_prefix(table: list[dict]) -> dict[str, dict]:
    return {str(r["prefix"]): r for r in table}


def row_of(table: list[dict], spec: str, space: str = "CAP") -> dict:
    for r in table:
        if r["spec"] == spec and r.get("space", "CAP") == space:
            return r
    raise Refusal(f"the prefix table has no row for Spec {spec} ({space})")


# ----------------------------------------------------------------------------------------------------- citations


def starts_pair(line: str, tok: dict, prev: dict, between: str) -> bool:
    """A bare id on the left of a re-key (`CAP-1 -> CAP-288`) opens its own pair, never a list the id before it ends:
    when only a bracket joins the two (`CAP-291 (CAP-1 -> ...`), or when the list before it is led by an arrow (the
    targets of one re-key and the left-hand id of the next, `CAP-288, CAP-2 -> CAP-289`), on this line or, when the
    list opens the line, at the end of the line before (a re-key wrapped after its arrow)."""
    if REKEY.match(line[tok["end"]:]) is None:
        return False
    head = prev.get("head", prev)
    cut = head["start"] - (len(head["prefix"]) + 1 if head["prefix"] else 0)
    return LIST_SEPARATOR.search(between) is None or ARROW.search(line[:cut]) is not None or LINE_OPENING.match(line[:cut]) is not None


def cite_tokens(line: str) -> list[dict]:
    """Every `CAP-<n>` of one line with how it is cited: `prefixed` (`<PREFIX>-CAP-n`), `qualified` (a Spec name or a
    short prefix stands before it), `continued` (it continues a list), `bare`, or `glued` (part of another word)."""
    out: list[dict] = []
    prev: dict | None = None
    for m in CAP.finditer(line):
        tok = {"start": m.start(), "end": m.end(), "n": int(m.group(1)), "kind": "bare", "qual": "", "prefix": ""}
        head = line[: m.start()]
        glued = GLUED_BEFORE.search(head)
        after = line[m.end(): m.end() + 2]
        if re.match(r"-[A-Za-z0-9]", after):
            tok["kind"] = "glued"
        elif glued:
            tok["kind"], tok["prefix"] = "prefixed", glued.group(1)
            qual_head = head[: glued.start()]
            qm = QUAL_SPEC.search(qual_head) or QUAL_WORD.search(qual_head)
            tok["qual"] = qm.group(1) if qm else ""
        elif head.endswith("-"):
            tok["kind"] = "glued"
        elif (qm := QUAL_SPEC.search(head)) is not None and not re.match(r"spec-\d", qm.group(1)) or (qm := QUAL_WORD.search(head)) is not None:
            tok["kind"], tok["qual"] = "qualified", qm.group(1)
        if tok["kind"] in ("bare", "prefixed") and prev is not None and prev["kind"] != "glued" and not tok["qual"]:
            between = line[prev["end"]: m.start() - (len(tok["prefix"]) + 1 if tok["prefix"] else 0)]
            if GLUE.match(between) and (tok["kind"] == "bare" or prev["kind"] in ("qualified", "continued", "prefixed")) \
                    and not (tok["kind"] == "bare" and starts_pair(line, tok, prev, between)):
                if tok["kind"] == "bare":
                    tok["kind"] = "continued" if prev["kind"] in ("qualified", "continued", "prefixed") else "bare"
                tok["head"] = prev.get("head", prev)
        out.append(tok)
        prev = tok
    return out


def resolve(tok: dict, quals: dict[str, dict], prefixes: dict[str, dict]) -> tuple[str, str] | None:
    """(the table key `spec/space`, or `?<qualifier>` for a Spec the table does not name) of a qualified, prefixed or
    continued token; None for a bare or glued one."""
    if tok["kind"] == "prefixed":
        row = prefixes.get(tok["prefix"])
        return (f"{row['spec']}/{row.get('space', 'CAP')}", str(tok["n"])) if row else None
    if tok["kind"] == "continued":
        head = tok["head"]
        return resolve(head, quals, prefixes) and (resolve(head, quals, prefixes)[0], str(tok["n"]))
    if tok["kind"] == "qualified":
        row = quals.get(tok["qual"])
        return (f"{row['spec']}/{row.get('space', 'CAP')}" if row else f"?{tok['qual']}", str(tok["n"]))
    return None


# ----------------------------------------------------------------------------------------------------- inventory


def status_marker(text: str) -> str:
    """The first `STATUS_MARKER` group of `text`, to the parenthesis that closes it at any depth; "" when none closes."""
    if (start := STATUS_MARKER.search(text)) is None:
        return ""
    depth = 0
    for i in range(start.start(), len(text)):
        depth += {"(": 1, ")": -1}.get(text[i], 0)
        if depth == 0:
            return text[start.start(): i + 1]
    return ""


def split_fm(fm: ModuleType, text: str) -> tuple[str | None, str]:
    try:
        meta, body = fm.split(text)
    except ValueError:
        return None, text
    return meta, body


def inventory(text: str, slug: str) -> dict:
    """A Spec's capabilities as written: each with its space, number, handle, dated marker, provenance, the intent,
    success and other fields, and its `verified:` lines kept raw."""
    lines = text.split("\n")
    caps: list[dict] = []
    section = ""
    cur: dict | None = None
    field = ""
    fence = False
    lost: list[str] = []
    for idx, line in enumerate(lines):
        if line.lstrip().startswith(("```", "~~~")):
            fence = not fence
        if not fence and line.startswith("## "):
            section, cur = line[3:].strip(), None
            continue
        if not fence and (dm := DAF_HEADING.match(line)):
            cur = {"space": "daf", "n": int(dm.group("n")), "handle": dm.group("title").strip(), "marker": "",
                   "provenance": "", "fields": {}, "order": [], "verified": [], "line": idx, "daf": True}
            caps.append(cur)
            field = ""
            continue
        if cur is not None and cur.get("daf"):
            if line.startswith(("## ", "# ")):
                cur = None
            else:
                m = re.match(r"^\*(Intent|Success)\.\*\s*(.*)$", line)
                if m:
                    field = m.group(1).lower()
                    cur["fields"][field] = m.group(2).strip()
                    cur["order"].append(field)
                elif re.match(r"^\*[A-Z][^*]*\.\*", line):
                    field = ""
                elif field and line.strip():
                    cur["fields"][field] += " " + re.sub(r"^\s*[-*]\s+", "", line).strip()
            continue
        in_caps = section.startswith(("Capabilities", "Host platform"))
        m = CAP_LINE.match(line)
        if m and in_caps:
            space = m.group("space") or "CAP"
            inbold = m.group("inbold")
            handle = re.sub(r"^\s*[—–-]\s*", "", inbold).strip()
            rest = m.group("rest")
            prov = rest.split("←", 1)[1] if "←" in rest else ""
            mk = TRAILING.search(prov)
            cur = {"space": space, "n": int(m.group("n")), "handle": handle, "marker": status_marker(rest),
                   "provenance": (prov[: mk.start()] if mk else prov).strip(), "rest": rest,
                   "fields": {}, "order": [], "verified": [], "line": idx}
            caps.append(cur)
            field = ""
            continue
        if cur is None or not in_caps:
            if in_caps and line.strip() and cur is None:
                lost.append(line)
            continue
        if not line.strip():
            continue
        fm_ = FIELD.match(line)
        if fm_:
            field = fm_.group("name").lower()
            if field == "verified":
                cur["verified"].append(line)
            else:
                cur["fields"].setdefault(field, "")
                cur["fields"][field] = (cur["fields"][field] + " " + fm_.group("text")).strip()
                if field not in cur["order"]:
                    cur["order"].append(field)
            continue
        if field == "verified" and line.startswith("    "):
            cur["verified"].append(line)
            continue
        if re.match(r"^  [-*+] ", line):
            # a sub-entry with no field name (an italic remark): its own field, carried after success
            field = "remark"
            cur["fields"].setdefault(field, "")
            if field not in cur["order"]:
                cur["order"].append(field)
            cur["fields"][field] = (cur["fields"][field] + " " + LIST_ITEM.sub("", line, count=1).strip()).strip()
            continue
        if line.startswith(" "):
            body = LIST_ITEM.sub("", line, count=1).strip()
            key = field or "intent"
            cur["fields"].setdefault(key, "")
            if key not in cur["order"]:
                cur["order"].append(key)
            cur["fields"][key] = (cur["fields"][key] + " " + body).strip()
        else:
            lost.append(line)
            cur = None
    return {"slug": slug, "caps": caps, "lost": lost}


def fold_number(cap: dict) -> int:
    return SPACE_BASE.get(cap["space"], 0) + cap["n"]


def canonical_line(cap: dict) -> list[str]:
    """The capability in the form upstream's fold reads (`migrate_v6.py` CAPABILITY and CAPABILITY_FIELD)."""
    intent = cap["fields"].get("intent", "")
    # JUDGMENT F04: a sub-entry other than intent, success and verified is carried as `[name] text` after success.
    extra = [f"[{name}] {cap['fields'][name]}" for name in cap["order"] if name not in ("intent", "success")]
    success = " ".join([cap["fields"].get("success", ""), *extra]).strip()
    out = [f"- **CAP-{fold_number(cap)}** — {cap['handle']}"]
    if intent:
        out.append(f"  - **intent:** {intent}")
    if success:
        out.append(f"  - **success:** {success}")
    # JUDGMENT F09: `<!--` in a capability's text is written `&lt;!--`; the fold and trace strip `<!--…-->` across lines.
    return [line.replace("<!--", COMMENT_SEALED) for line in out]


def normalised_spec(text: str, inv: dict) -> str:
    """The Spec with one `## Capabilities` section the fold reads; every other section as written."""
    lines = text.split("\n")
    out: list[str] = []
    section = ""
    fence = False
    wrote = False
    daf_on = False
    for line in lines:
        if line.lstrip().startswith(("```", "~~~")):
            fence = not fence
        if not fence and line.startswith("## "):
            section = line[3:].strip()
            daf_on = False
            if section.startswith("Capabilities") and not wrote:
                out += ["## Capabilities", ""]
                for cap in inv["caps"]:
                    out += canonical_line(cap)
                out.append("")
                wrote = True
                continue
        if section.startswith("Capabilities"):
            continue  # the section is written whole above
        if not fence and DAF_HEADING.match(line):
            daf_on = True
            continue
        if daf_on:
            continue  # the daf block is a capability above; the archive keeps its text
        if section.startswith("Host platform") and CAP_LINE.match(line):
            continue
        if section.startswith("Host platform") and re.match(r"^  ", line):
            continue
        out.append(line)
    if not wrote:
        raise Refusal(f"{inv['slug']} has no `## Capabilities` section")
    return "\n".join(out)


# ----------------------------------------------------------------------------------------------------- seal and repair


class Context:
    """What a run knows: the table, the inventories and the provenance markers of one initiative."""

    def __init__(self, table: list[dict], station: str, specs: dict[str, dict], index: dict[str, set[int]] | None = None):
        self.table = table
        self.index = index or {}  # every Spec of the table: the numbers it defines (`defined_index`)
        self.quals = qualifiers(table)
        self.prefixes = by_prefix(table)
        self.station = station
        self.specs = specs  # folder name -> inventory
        self.station_row = row_of(table, f"pyforge-{station}") if station in STATIONS else None  # the guild has none
        self.defined: dict[str, set[int]] = {}
        self.provenance: dict[tuple[str, int], list[tuple[dict, int]]] = collections.defaultdict(list)
        for inv in specs.values():
            for cap in inv["caps"]:
                row = row_of(table, inv["slug"], cap["space"])
                self.defined.setdefault(f"{row['spec']}/{row.get('space', 'CAP')}", set()).add(cap["n"])
                for old, m in PROVENANCE.findall(cap.get("provenance", "")):
                    if old != f"spec-{inv['slug']}":
                        self.provenance[(old, int(m))].append((row, cap["n"]))
        self.annotated: set[tuple[str, int]] = set()  # (Spec, number) a provenance annotation names: no marker reads it
        for inv in specs.values():
            for cap in inv["caps"]:
                self.annotated |= {(old, int(m)) for old, m in ANNOTATION.findall(cap.get("provenance", "")) if old != f"spec-{inv['slug']}"}
        self.unplaced: list[tuple[str, int, str]] = []
        self.foreign: dict[str, list[tuple[str, str, list[str]]]] = {}
        self.frame = "station"  # the file being sealed: `plan`, `epic` or `station` (`reading_frame`)
        self.declared: dict | None = None  # the table row of the Spec a plan's `spec:` names, when not the station's
        self.cited: set[tuple[str, int]] = set()  # (Spec key, number) the file being sealed cites by qualifier or prefix
        self._runs: tuple[str, list[dict]] = ("", [])

    def run_of(self, tok: dict, line: str) -> list[dict]:
        """The bare ids of the list the token is in (the glue judgment F03 names), itself alone when it is in none."""
        if self._runs[0] != line:
            self._runs = (line, cite_tokens(line))
        toks = self._runs[1]
        me = next((t for t in toks if t["start"] == tok["start"]), None)
        if me is None or me["kind"] != "bare":
            return [tok]
        head = me.get("head", me)
        return [t for t in toks if t["kind"] == "bare" and t.get("head", t) is head] or [tok]

    def hits(self, n: int, names: set[str]) -> set[tuple[str, str, int]]:
        """(absorbed Spec, prefix, number) for each provenance marker of a Spec the file names that carries `CAP-n`."""
        return {(old, r["prefix"], k) for old in names for r, k in self.provenance.get((old, n), [])}

    def station_reading(self, text: str, n: int, file_rel: str) -> str:
        if self.station_row is not None and n in self.defined.get(f"{self.station_row['spec']}/CAP", set()):
            # JUDGMENT F06: any other bare CAP-n is the station Spec's when that Spec defines its number.
            return f"{self.station_row['prefix']}-{text}"
        self.unplaced.append((file_rel, n, "the station's Spec defines no such number"))
        return text

    def cited_in(self, text: str) -> set[tuple[str, int]]:
        """(Spec key, number) of each citation of a text that names its Spec: qualified, prefixed or continued."""
        out: set[tuple[str, int]] = set()
        for line in text.split("\n"):
            for t in cite_tokens(line):
                if t["kind"] in ("qualified", "prefixed", "continued"):
                    key = resolve(t, self.quals, self.prefixes)
                    if key is not None and not key[0].startswith("?"):
                        out.add((key[0], int(key[1])))
        return out

    def annotation_specs(self, n: int, names: set[str]) -> list[str]:
        """The Specs the file names whose number `n` a provenance annotation names (`reads spec-x:CAP-n`)."""
        return sorted(old for old in names if (old, n) in self.annotated)

    def annotation_prefix(self, n: int, names: set[str], toks: list[dict]) -> str | None:
        """The prefix a bare `CAP-n` takes from the one annotation that names it, or None when the file does not back
        it (F22): the Spec is in the table and defines the number, the file or the line cites that Spec itself (a number
        of it by qualifier or prefix in the file, or any citation of it on the line), no citation in the file names the
        number of another Spec, and a plan that declares a Spec declares that one."""
        specs = self.annotation_specs(n, names)
        row = self.quals.get(specs[0]) if len(specs) == 1 else None
        if row is None or row.get("space", "CAP") != "CAP":
            return None
        key = f"{row['spec']}/CAP"
        if n not in self.defined.get(key, set()) | self.index.get(key, set()):
            return None
        if self.declared is not None and self.declared["spec"] != row["spec"]:
            return None
        if any(k != key and m == n for k, m in self.cited):
            return None
        on_line = {r[0] for t in toks if t["kind"] in ("qualified", "prefixed", "continued") and (r := resolve(t, self.quals, self.prefixes))}
        return row["prefix"] if (key, n) in self.cited or key in on_line else None

    def annotation_reading(self, tok: dict, run: list[dict], names: set[str], file_rel: str) -> str:
        """A bare id of a build plan or an epic file that an annotation names: the one Spec the annotation and the file
        agree on, for the whole list it is in; else as written and listed, never the station's (F22)."""
        text = f"CAP-{tok['n']}"
        prefixes = {self.annotation_prefix(t["n"], names, self._runs[1]) for t in run}
        if len(prefixes) == 1 and None not in prefixes:
            return f"{prefixes.pop()}-{text}"
        self.unplaced.append((file_rel, tok["n"], "a provenance annotation names it, and the file does not back that Spec's number"))
        return text

    def declared_reading(self, text: str, n: int, file_rel: str) -> str:
        """A bare id of a plan that declares a table Spec other than the station's: that Spec's, when it defines the
        number (F20); else as written and listed."""
        assert self.declared is not None
        key = f"{self.declared['spec']}/{self.declared.get('space', 'CAP')}"
        if n in self.defined.get(key, set()) | self.index.get(key, set()):
            return f"{self.declared['prefix']}-{text}"
        self.unplaced.append((file_rel, n, "the plan's Spec defines no such number"))
        return text

    def rekey_reading(self, text: str, n: int, file_rel: str) -> str:
        """The left-hand id of a re-key (`CAP-1 -> CAP-288`) is a number an absorbed Spec gave a capability, never the
        station's (JUDGMENT F21): the plan's declared Spec when it names one, else as written and listed."""
        if self.declared is not None:
            return self.declared_reading(text, n, file_rel)
        self.unplaced.append((file_rel, n, "an id a re-key leaves names an absorbed Spec's number, and its plan names no such Spec"))
        return text

    def final(self, tok: dict, line: str, file_rel: str, owner: str | None, names: set[str], form: str) -> str:
        """The text a token is written back as: its prefixed id when its Spec is in the table, else as it was."""
        text = line[tok["start"]: tok["end"]]
        if tok["kind"] == "glued" or tok["kind"] == "prefixed" or form != "prefix":
            return text
        if tok["kind"] in ("qualified", "continued"):
            key = resolve(tok, self.quals, self.prefixes)
            if key is None or key[0].startswith("?"):
                return text
            if key[0] not in self.index or int(key[1]) not in self.index[key[0]]:
                # JUDGMENT F10: a citation of a number its Spec does not define (an archived Spec's old numbers) stays
                # as written and is listed.
                self.unplaced.append((file_rel, int(key[1]), f"{key[0]} defines no such number"))
                return text
            row = self.prefixes[next(r["prefix"] for r in self.table if f"{r['spec']}/{r.get('space', 'CAP')}" == key[0])]
            # JUDGMENT F11: the qualifier stays as written and the id after it takes the prefix (`fcl:CAPBLT-CAP-2`).
            return f"{row['prefix']}-{text}"
        # a bare token: its file's own Spec, else a provenance marker the file names, else the station's Spec
        n = tok["n"]
        if owner is not None:
            row = owner_row = row_of(self.table, owner)
            if n in self.defined.get(f"{owner_row['spec']}/CAP", set()):
                return f"{row['prefix']}-{text}"
            self.unplaced.append((file_rel, n, "its Spec defines no such number"))
            return text
        run = self.run_of(tok, line)
        rekey = REKEY.match(line[tok["end"]:]) is not None  # the id is the left-hand side of a re-key
        if ARROW.search(line[: run[0]["start"]]):
            # JUDGMENT F14: an id an arrow points at, and the list it starts, is the station Spec's (a PRD line's
            # `← CAP-n`, a re-key's `→ CAP-n`), whatever Spec the file names, but for an id of that list a re-key
            # leaves (F21); a remark `CAP-m (← CAP-n` after a capability id names the number an absorbed Spec gave
            # it, and stays as written and listed.
            if REMARK.search(line[: run[0]["start"]]):
                self.unplaced.append((file_rel, n, "a provenance remark names an absorbed Spec's number"))
                return text
            return self.rekey_reading(text, n, file_rel) if rekey else self.station_reading(text, n, file_rel)
        hits = [self.hits(t["n"], names) for t in run]
        if not any(hits) and self.frame not in PROVENANCE_FRAMES and any((old, t["n"]) in self.annotated for t in run for old in names):
            # an annotation (`reads spec-x:CAP-n`) is no marker, but outside a build plan and an epic file it still shows the
            # number could be the named Spec's: the id stays as written and is listed, with the rest of its list (F13)
            self.unplaced.append((file_rel, n, "a capability's provenance annotation names a number of an absorbed Spec the file names"))
            return text
        if not any(hits):
            if rekey:
                return self.rekey_reading(text, n, file_rel)
            if self.frame in PROVENANCE_FRAMES and any(self.annotation_specs(t["n"], names) for t in run):
                # JUDGMENT F22: no marker reads it, but a provenance annotation (`reads spec-x:CAP-n`) names the number: it is
                # that Spec's when the file itself cites that Spec's number (or the line cites the Spec), else listed.
                return self.annotation_reading(tok, run, names, file_rel)
            # JUDGMENT F20: no marker reads it, so the plan's own Spec does when it declares a table Spec other than
            # the station's, and the station's Spec otherwise (F06).
            return self.declared_reading(text, n, file_rel) if self.declared is not None else self.station_reading(text, n, file_rel)
        if self.frame not in PROVENANCE_FRAMES:
            # JUDGMENT F13: outside a build plan and an epic file (a ticket, a PRD, an architecture document, research,
            # a plan that names the station's Spec as its own) an id an absorbed Spec's marker could read stays as
            # written and is listed, with the rest of its list: the file reads the station's numbers as well.
            self.unplaced.append((file_rel, n, "an absorbed Spec's marker could read it in a file that cites the station's Spec"))
            return text
        mine = {(p, k) for _old, p, k in hits[next((i for i, t in enumerate(run) if t["start"] == tok["start"]), 0)]}
        if len(mine) > 1:
            self.unplaced.append((file_rel, n, "two provenance markers name it"))
            return text
        olds = set.intersection(*({old for old, _p, _k in h} for h in hits))
        if not all(len({(p, k) for _o, p, k in h}) == 1 for h in hits) or not olds:
            # JUDGMENT F15: a list takes one reading; one that would read some ids through a marker and others
            # another way, or through two Specs' markers, stays as written and is listed whole.
            self.unplaced.append((file_rel, n, "its list would take two readings"))
            return text
        prefix, k = mine.pop()
        # JUDGMENT F05: in a build plan or an epic file, a bare CAP-n that names an absorbed Spec reads through its marker.
        return f"{prefix}-CAP-{k}"


def seal(text: str, final_of) -> str:
    """Each `CAP-<n>` replaced by a sealed token holding its final text (the fold's pattern cannot match it)."""
    out = []
    for line in text.split("\n"):
        toks = cite_tokens(line)
        if not toks:
            out.append(line)
            continue
        buf, last = [], 0
        for tok in toks:
            final = final_of(tok, line)
            buf += [line[last: tok["start"]], SEAL_OPEN + final.replace("-", SEAL_HYPHEN) + SEAL_CLOSE]
            last = tok["end"]
        out.append("".join(buf) + line[last:])
    return "\n".join(out)


def unseal(text: str) -> str:
    return SEALED.sub(lambda m: m.group(1).replace(SEAL_HYPHEN, "-"), text)


def spec_names(text: str) -> set[str]:
    return set(re.findall(r"(?<![A-Za-z0-9_-])(spec-[a-z][a-z0-9]*(?:-[a-z0-9]+)*)", text))


def verbatim_zones(rel: str, text: str, fm: ModuleType) -> list[tuple[int, int]]:
    """Character spans written back as they were: a deferral ledger whole, frontmatter, `location:` lines."""
    if Path(rel).name == DEFERRED or rel.endswith(".toml"):
        return [(0, len(text))]
    spans = []
    meta, _body = split_fm(fm, text) if rel.endswith(".md") else (None, text)
    if meta is not None:
        spans.append((0, text.index("\n---", 3) + 4 if "\n---" in text[3:] else 0))
    pos = 0
    for line in text.split("\n"):
        if LOCATION.match(line):
            spans.append((pos, pos + len(line)))
        pos += len(line) + 1
    return spans


def plan_spec(path: Path, rel: str, text: str, fm: ModuleType) -> str | None:
    """The slug of the Spec a build plan declares in its `spec:` (a slug, its folder's name or a path to its `SPEC.md`),
    `""` when it declares none, and None for a file that is no plan: an entry's `-plan.md`, or the story file of an
    entry with no plan."""
    parts = Path(rel).parts
    entry = len(parts) >= 3 and parts[-2] == "tickets" and parts[-3].startswith("epic-") and path.name.startswith("story-")
    if not (entry and (path.name.endswith("-plan.md") or not path.with_name(f"{path.stem}-plan.md").exists())):
        return None
    meta, _body = split_fm(fm, text)
    declared = DECLARED_SPEC.search(meta or "")
    value = declared.group("value") if declared is not None else ""
    return (Path(value).parent.name if value.endswith("/SPEC.md") else value).removeprefix("spec-")


def reading_frame(path: Path, rel: str, text: str, fm: ModuleType, station_spec: str | None) -> str:
    """Which readings a bare `CAP-n` of a file may take: `plan` (a build plan, or the story file of an entry with no
    plan), `epic` (an epic's own file), or `station` (every other file, and a plan whose `spec:` is the station's)."""
    slug = plan_spec(path, rel, text, fm)
    if slug is not None:
        return "station" if station_spec is not None and slug == station_spec else "plan"
    parts = Path(rel).parts
    if len(parts) >= 2 and parts[-2].startswith("epic-") and path.name == f"{parts[-2]}.md":
        return "epic"
    return "station"


def seal_file(path: Path, rel: str, ctx: Context, owner: str | None, fm: ModuleType, form: str) -> bool:
    text = read(path)
    if "CAP-" not in text:
        return False
    station_spec = ctx.station_row["spec"] if ctx.station_row is not None else None
    ctx.frame = reading_frame(path, rel, text, fm, station_spec)
    declared = plan_spec(path, rel, text, fm)
    # the table row of the Spec a plan declares, when it is not the station's (F20)
    ctx.declared = next(
        (r for r in ctx.table if declared and declared != station_spec and r["spec"] == declared and r.get("space", "CAP") == "CAP"),
        None,
    )
    ctx.cited = ctx.cited_in(text) if ctx.annotated and ctx.frame in PROVENANCE_FRAMES else set()
    zones = verbatim_zones(rel, text, fm)
    names = spec_names(text)
    out, pos = [], 0
    for line in text.split("\n"):
        start = pos
        pos += len(line) + 1

        def final_of(tok: dict, ln: str, start: int = start) -> str:
            at = start + tok["start"]
            if any(a <= at < b for a, b in zones):
                return ln[tok["start"]: tok["end"]]
            return ctx.final(tok, ln, rel, owner, names, form)

        out.append(seal(line, final_of))
    new = "\n".join(out)
    if new != text:
        write(path, new)
    return new != text


# ----------------------------------------------------------------------------------------------------- the fold


def reach(init: Path) -> list[Path]:
    """The .md and .toml files the fold reads under an initiative (archives and hidden files left out)."""
    found: list[Path] = []
    for current, dirs, files in os.walk(init):
        dirs[:] = sorted(d for d in dirs if not d.startswith(".") and d not in UNTOUCHED)
        found += [Path(current) / f for f in sorted(files) if f.endswith(TEXT_SUFFIXES) and not f.startswith(".")]
    return found


def requirement_lines(fm: ModuleType, text: str) -> list[str]:
    _meta, body = split_fm(fm, text)
    out, on = [], False
    for line in body.split("\n"):
        if line.startswith("## "):
            on = line[3:].strip().lower() == "requirements"
            continue
        if on and REQ_LINE.match(line):
            out.append(line)
    return out


def requirement_lines_any(body: str) -> list[str]:
    """The top-level list lines under a body's `## Requirements`, whatever their id."""
    out, on = [], False
    for line in body.split("\n"):
        if line.startswith("## "):
            on = line[3:].strip().lower() == "requirements"
            continue
        if on and line.startswith("- "):
            out.append(line)
    return out


def rewrite_refs(mig: ModuleType, store: Path, root: Path, base: Path, old: str, new: str,
                 skip: tuple[Path, ...] = ()) -> None:
    """Every path in the store that resolves to `base/old` names `base/new` (upstream's `rewrite_reference`); a file
    under `skip` (the companions that move together, which `rebase_moving` rewrites) keeps its text."""
    for path in mig.text_files(store):
        if any(path == s or s in path.parents for s in skip):
            continue
        text = read(path)
        if old not in text:
            continue
        changed = mig.rewrite_reference(text, old, new, path, base, root)
        if changed != text:
            write(path, changed)


def rebase_moving(mig: ModuleType, sdir: Path, cf: str, moving: list[str]) -> None:
    """The companions that move together from `sdir` into `sdir/cf` keep every reference true from their new place: a
    bare name stays bare (a sibling stays a sibling), a `./` or `../` path is recomputed to the same target (a moved
    sibling to its new path), and a folder-qualified path to a moved sibling gains `cf`."""
    moved = {(sdir / n).resolve(): (sdir / cf / n).resolve() for n in moving}

    def new_target(target: Path) -> Path | None:
        for old, new in moved.items():
            if target == old or old in target.parents:
                return new / target.relative_to(old)
        return None

    files = [p for n in moving for p in ([sdir / n] if (sdir / n).is_file() else sorted((sdir / n).rglob("*")))
             if p.is_file() and p.suffix in (".md", ".toml")]
    for path in files:
        text = read(path)
        old_parent = path.parent.resolve()
        new_parent = (sdir / cf / path.relative_to(sdir)).parent.resolve()

        def swap(match: re.Match[str], old_parent: Path = old_parent, new_parent: Path = new_parent) -> str:
            token, hash_, anchor = match.group(0).partition("#")
            if token.startswith(("./", "../")):
                # JUDGMENT F12: a relative path keeps its target through this move, a target that does not exist
                # among them; upstream's fold, which follows, recomputes only a target that exists.
                target = (old_parent / token).resolve()
                moved_to = new_target(target)
                return Path(os.path.relpath(moved_to or target, new_parent)).as_posix() + hash_ + anchor
            if "/" not in token:
                return match.group(0)
            for base in (old_parent, *old_parent.parents):
                target = (base / token).resolve()
                if target.exists():
                    moved_to = new_target(target)
                    if moved_to is None:
                        return match.group(0)
                    return Path(os.path.relpath(moved_to, base)).as_posix() + hash_ + anchor
            return match.group(0)

        changed = mig.LINK_TOKEN.sub(swap, text)
        if changed != text:
            write(path, changed)


def defined_index(root: Path, table: list[dict], fm: ModuleType) -> dict[str, set[int]]:
    """For each Spec of the table, the numbers it defines: read from its `SPEC.md` in the store (or its archive copy)
    and, for the governance Specs Story 164.10 folds, from `docs/governance/`."""
    index: dict[str, set[int]] = {}
    paths = sorted((root / PROGRAM_TICKETS).glob(f"{INITIATIVE_PREFIX}*/spec-*/SPEC.md"))
    paths += sorted((root / PROGRAM_TICKETS).glob(f"{INITIATIVE_PREFIX}*/{ARCHIVE}/specs/spec-*/SPEC.md"))
    paths += sorted((root / "docs" / "governance").glob("spec-*/SPEC.md"))
    for path in paths:
        text = read(path)
        meta, _b = split_fm(fm, text)
        slug = str((fm.load(meta) if meta else {}).get("spec") or path.parent.name.removeprefix("spec-"))
        for cap in inventory(text, slug)["caps"]:
            for r in table:
                if r["spec"] == slug and r.get("space", "CAP") == cap["space"]:
                    index.setdefault(f"{slug}/{cap['space']}", set()).add(cap["n"])
    return index


def fold_initiative(root: Path, station: str, table: list[dict], fm: ModuleType, mig: ModuleType, form: str,
                    record: dict, index: dict[str, set[int]], prep=None) -> dict:
    init_name = f"{INITIATIVE_PREFIX}{station}"
    init = root / PROGRAM_TICKETS / init_name
    store = root / PROGRAM
    ticket = init / f"{init_name}.md"
    folders = sorted(p.name for p in init.iterdir() if p.is_dir() and p.name.startswith("spec-") and (p / "SPEC.md").is_file())
    order = [f for f in (prep.order if prep is not None else FOLD_ORDER.get(station, ())) if f in folders] + [f for f in folders if prep is None and f not in FOLD_ORDER.get(station, ())]
    if not order:
        return {}
    for folder in folders:
        if (init / folder / f"{folder}.md").exists():
            raise Refusal(f"{station}: {folder}/{folder}.md exists; a fold was interrupted")
    several = len(order) > 1
    rec: dict = {"specs": order, "requirements_after": [], "verified": 0, "companions": {}, "unplaced": []}

    # 1. archive and copy aside
    specs: dict[str, dict] = {}
    raw: dict[str, str] = {}
    for folder in order:
        src = init / folder / "SPEC.md"
        dst = init / ARCHIVE / "specs" / folder / "SPEC.md"
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dst)
        raw[folder] = read(src)
        meta, _b = split_fm(fm, raw[folder])
        slug = str((fm.load(meta) if meta else {}).get("spec") or folder.removeprefix("spec-"))
        specs[folder] = (prep.inventory if prep is not None else inventory)(raw[folder], slug)
    ctx = (prep.context if prep is not None else Context)(table, station, specs, index)
    collect_foreign(root, station, table, ctx)
    aside = Path(tempfile.mkdtemp(prefix="bmad-v7-fold-"))
    try:
        shutil.copytree(init, aside / init_name, symlinks=True)
        prd_count = len(requirement_lines(fm, read(ticket)))

        # 2. seal every file the fold reaches, and each Spec's body but its capability lines
        for path in reach(init):
            rel = path.relative_to(init).as_posix()
            top = rel.split("/", 1)[0]
            if top in specs and Path(rel).name == "SPEC.md":
                continue
            owner = specs[top]["slug"] if top in specs else None
            seal_file(path, f"{init_name}/{rel}", ctx, owner, fm, form)

        # 3 and 4, one Spec at a time
        fold_ids: dict[int, tuple[dict, dict]] = {}
        folded = 0
        for folder in order:
            inv = specs[folder]
            sdir = init / folder
            meta, body = split_fm(fm, raw[folder])
            norm_body = normalised_spec(body, inv)
            sealed_lines = []
            for line in norm_body.split("\n"):
                if CAP_LINE.match(line) and re.match(r"^- \*\*CAP-\d+\*\*", line):
                    head, _sep, tail = line.partition("**")[2].partition("**")
                    sealed_lines.append(f"- **{head}**" + seal(tail, lambda t, ln, spec_file=f"{init_name}/{folder}/SPEC.md", slug=inv["slug"]: ctx.final(t, ln, spec_file, slug, set(), form)))
                else:
                    sealed_lines.append(seal(line, lambda t, ln, spec_file=f"{init_name}/{folder}/SPEC.md", slug=inv["slug"]: ctx.final(t, ln, spec_file, slug, set(), form)))
            norm_body = "\n".join(sealed_lines)
            cf = "."
            if several:
                cf = row_of(table, inv["slug"])["companions"]
                moving = sorted(p.name for p in sdir.iterdir() if p.name not in ("SPEC.md", MEMLOG))
                if moving:
                    together = tuple(sdir / name for name in moving)
                    rebase_moving(mig, sdir, cf, moving)
                    for name in moving:
                        rewrite_refs(mig, store, root, sdir, name, f"{cf}/{name}", skip=together)
                    (sdir / cf).mkdir()
                    for name in moving:
                        os.rename(sdir / name, sdir / cf / name)
                    rec["companions"][folder] = [f"{cf}/{n}" for n in moving]
                if meta is not None:
                    comps = (fm.load(meta) or {}).get("companions") or []
                    meta = fm.set_fields(meta, {"companions": [f"{cf}/{c}" if (sdir / cf / str(c)).exists() else c for c in comps]})
            else:
                rec["companions"][folder] = sorted(p.name for p in sdir.iterdir() if p.name not in ("SPEC.md", MEMLOG))
            new_text = prep.text(folder, meta, norm_body, fm, mig) if prep is not None else (f"---\n{meta}---\n" if meta is not None else "") + norm_body
            os.remove(sdir / "SPEC.md")
            write(sdir / f"{folder}.md", new_text)
            rewrite_refs(mig, store, root, init, f"{folder}/SPEC.md", f"{folder}/{folder}.md")
            proc = subprocess.run([sys.executable, str(root / MIGRATE_PY), "--project-root", str(root), "--skill",
                                   str(root / SKILL_DIR), "--fold-specs", str(store)],
                                  capture_output=True, text=True, check=False)
            if proc.returncode != 0:
                raise Refusal(f"{station} {folder}: the fold exits {proc.returncode}: {proc.stderr[-400:]}")
            report = json.loads(proc.stdout)
            if report.get("problems") or len(report.get("folded", [])) != 1:
                raise Refusal(f"{station} {folder}: the fold refused: {report.get('problems')}")
            ids = report["folded"][0]["ids"]
            for cap in inv["caps"]:
                rid = ids.get(f"CAP-{fold_number(cap)}")
                if rid is None:
                    raise Refusal(f"{station} {folder}: the fold gave CAP-{cap['n']} ({cap['space']}) no requirement")
                fold_ids[int(rid[1:])] = (cap, row_of(table, inv["slug"], cap["space"]))
            folded += len(inv["caps"])
            have = len(requirement_lines(fm, read(ticket)))
            rec["requirements_after"].append(have)
            if have < prd_count + folded:
                raise Refusal(f"{station} {folder}: the ticket holds {have} requirement lines after the fold, not {prd_count + folded}")

        # 5. repair
        for path in sorted(p for p in init.rglob("*") if p.is_file() and ARCHIVE not in p.relative_to(init).parts):
            if path.suffix in (".md", ".toml"):
                text = read(path)
                if SEAL_OPEN in text:
                    write(path, unseal(text))
        rec["verified"] = repair_ticket(ticket, fm, fold_ids, ctx, form, specs, order, table, raw)
        repair_epics(init, fm, ctx, form, fold_ids, prd_count, table)
        rec["unplaced"] = sorted(set(ctx.unplaced))
        update_homes(root, station, order, rec["companions"], several)
        rec["rows"] = map_rows(station, specs, order, table)
    finally:
        shutil.rmtree(aside, ignore_errors=True)
    record[station] = rec
    return rec


def id_of(cap: dict, row: dict, rid: int, form: str) -> str:
    if form == "fold":
        return f"R{rid}"
    if form == "plain":
        return f"CAP-{cap['n']}"
    return f"{row['prefix']}-CAP-{cap['n']}"


def req_id(row: dict, n: str, form: str) -> str:
    return f"R{n}" if form in ("fold", "plain") else f"{row['prefix']}-REQ-{n}"


def repair_ticket(ticket: Path, fm: ModuleType, fold_ids: dict, ctx: Context, form: str, specs: dict, order: list,
                  table: list[dict], raw: dict) -> int:
    text = read(ticket)
    meta, body = split_fm(fm, text)
    out: list[str] = []
    verified = 0
    on = False
    for line in body.split("\n"):
        if line.startswith("## "):
            on = line[3:].strip().lower() == "requirements"
        m = REQ_LINE.match(line) if on else None
        if m and m.group("src").startswith("CAP-"):
            cap, row = fold_ids[int(m.group("m"))]
            out.append(f"- {id_of(cap, row, int(m.group('m')), form)}:{m.group('text')}")
            out += cap["verified"]
            verified += len(cap["verified"])
            continue
        if m and m.group("src").startswith("FR-"):
            out.append(f"- {req_id(ctx.station_row, m.group('m'), form)} ({m.group('src')}):{m.group('text')}")
            continue
        out.append(line)
    # JUDGMENT F07: the five frontmatter keys a Spec held are kept on the ticket as mappings from Spec slug to value.
    kept: dict[str, dict] = {}
    for folder in order:
        smeta, _b = split_fm(fm, raw[folder])
        data = fm.load(smeta) if smeta else {}
        for key in KEPT_FRONTMATTER:
            if key in data:
                kept.setdefault(key, {})[specs[folder]["slug"]] = data[key]
    if meta is not None and kept:
        meta = fm.set_fields(meta, kept)
    write(ticket, (f"---\n{meta}---\n" if meta is not None else "") + "\n".join(out))
    return verified


def repair_epics(init: Path, fm: ModuleType, ctx: Context, form: str, fold_ids: dict, prd_count: int,
                 table: list[dict]) -> None:
    """Each epic's ids: the two cover places, requirement and Done when lines, and its entries' covers."""
    station_caps = {cap["n"]: (cap, row, rid) for rid, (cap, row) in fold_ids.items()
                    if row is ctx.station_row}
    ticket = init / f"{init.name}.md"
    fr_of: dict[str, str] = {}
    for line in requirement_lines_any(split_fm(fm, read(ticket))[1]):
        m = re.match(r"^- (?:R|[A-Z][A-Z0-9]{0,5}-REQ-)(\d+) \((FR-[^)]*)\)", line)
        if m:
            fr_of[m.group(1)] = m.group(2)

    def top_id(token: str) -> str:
        """An initiative-level id as Story 164.3 wrote it: `R<n>` (a PRD line) or `CAP-<n>` (the station Spec's)."""
        m = re.fullmatch(r"R(\d+)", token)
        if m:
            return req_id(ctx.station_row, m.group(1), form)
        m = re.fullmatch(r"CAP-(\d+)", token)
        if m and int(m.group(1)) in station_caps:
            cap, row, rid = station_caps[int(m.group(1))]
            return id_of(cap, row, rid, form)
        return token

    top = init / "tickets" / "tickets.toml"
    if top.is_file():
        text = read(top)
        new = COVERS_TOML.sub(lambda m: "covers = [" + ", ".join(q(top_id(json.loads(t))) for t in re.findall(r'"[^"]*"', m.group("body"))) + "]", text)
        if new != text:
            write(top, new)
    foreign = foreign_index(ctx, table)
    for epic_dir in sorted(p for p in (init / "tickets").iterdir() if p.is_dir()) if (init / "tickets").is_dir() else []:
        efile = epic_dir / f"{epic_dir.name}.md"
        if not efile.is_file():
            continue
        text = read(efile)
        meta, body = split_fm(fm, text)
        local: dict[str, str] = {}
        lines = []
        on = False
        for line in body.split("\n"):
            if line.startswith("## "):
                on = line[3:].strip().lower() == "requirements"
            m = EPIC_REQ.match(line) if on else None
            if m:
                r = int(m.group("r"))
                if r <= prd_count:
                    new_id = req_id(ctx.station_row, str(r), form)
                    local[m.group("k")] = new_id
                    lines.append(f"- {new_id} ({fr_of.get(str(r), 'FR-?')}):{m.group('text')}" if form == "prefix"
                                 else f"- R{m.group('k')} (parent {new_id}):{m.group('text')}")
                else:
                    c = r - prd_count
                    if c not in station_caps:
                        raise Refusal(f"{init.name}: {epic_dir.name} names R{r}, which is no capability of the station's Spec")
                    cap, row, rid = station_caps[c]
                    new_id = id_of(cap, row, rid, form)
                    local[m.group("k")] = new_id
                    lines.append(f"- {new_id}: {cap['handle']}" if form == "prefix" else f"- R{m.group('k')} (parent {new_id}): {cap['handle']}")
                continue
            lines.append(line)
        body = "\n".join(lines)
        # the foreign id in the run's form: prefixed, or the plain `CAP-<n>` (no fold id names another initiative's)
        extra = [(fid if form == "prefix" else fid.split("-", 1)[1], h, e) for fid, h, e in foreign.get(epic_dir.name, [])]
        if extra:
            # JUDGMENT F08: an epic that realizes another initiative's capability restates it as a requirement line
            # under its prefixed id; its entries cover that line; neither of the epic's two cover places lists it.
            add = [f"- {fid}: {handle}" for fid, handle, _entries in extra]
            body = re.sub(r"(## Requirements\n\n(?:- .*\n|  .*\n)*)", lambda m: m.group(1) + "\n".join(add) + "\n", body, count=1) \
                if "## Requirements\n" in body else body.replace("## References", "## Requirements\n\n" + "\n".join(add) + "\n\n## References", 1)
        if form == "prefix":
            body = DONE_WHEN.sub(lambda m: m.group(1) + ", ".join(local.get(i[1:], i) for i in re.findall(r"R\d+", m.group("ids"))) + m.group(3), body)
        if meta is not None:
            covers = (fm.load(meta) or {}).get("covers") or []
            meta = fm.set_fields(meta, {"covers": [top_id(str(c)) for c in covers]})
        new = (f"---\n{meta}---\n" if meta is not None else "") + body
        if new != text:
            write(efile, new)
        toml = epic_dir / "tickets" / "tickets.toml"
        if toml.is_file():
            ttext = read(toml)
            rows = tomllib.loads(ttext).get("entry", [])
            ext_by_id = {}
            for fid, _h, entries in extra:
                for e in entries:
                    ext_by_id.setdefault(e, []).append(fid)
            i = iter(rows)

            def cov(m: re.Match) -> str:
                row = next(i, {})
                ids = [local.get(json.loads(t)[1:], json.loads(t)) if re.fullmatch(r"R\d+", json.loads(t)) else json.loads(t)
                       for t in re.findall(r'"[^"]*"', m.group("body"))]
                ids += [f for f in ext_by_id.get(str(row.get("id")), []) if f not in ids]
                return "covers = [" + ", ".join(q(x) for x in ids) + "]"

            new_t = COVERS_TOML.sub(cov, ttext)
            if new_t != ttext:
                write(toml, new_t)


def foreign_index(ctx: Context, table: list[dict]) -> dict[str, list[tuple[str, str, list[str]]]]:
    """For each epic, the capabilities of another initiative its FR/AD lines name in J13's grammar, with the entries
    that name each (`collect_foreign`)."""
    return ctx.foreign


def update_homes(root: Path, station: str, order: list[str], companions: dict, several: bool) -> None:
    path = root / RECORD_DIR / f"homes-pyforge-{station}.tsv"
    if not path.is_file():
        return
    out = []
    for line in read(path).split("\n"):
        if not line or line.startswith("#"):
            out.append(line)
            continue
        old, new = line.split("\t")
        top, _s, rest = new.partition("/")
        if top in order and rest:
            if rest == "SPEC.md":
                new = f"{ARCHIVE}/specs/{top}/SPEC.md"
            elif rest == MEMLOG:
                new = MEMLOG
            else:
                cf = companions.get(top, [""])
                folder = cf[0].split("/", 1)[0] if several and cf and "/" in cf[0] else ""
                new = f"{folder}/{rest}" if folder else rest
        out.append(f"{old}\t{new}")
    write(path, "\n".join(out))


def ledger_id(row: dict, n: int | str) -> str:
    """The capability-ledger row id of capability `n` of the prefix table's `row`."""
    return f"{row.get('ledger_prefix') or row['spec']}:CAP-{n}"


def cited_forms(row: dict, n: int | str) -> list[str]:
    """The forms the estate cited capability `n` of the prefix table's `row` by before the move: each `cited_by` word
    before the id, a Spec's name also with a space."""
    cited: list[str] = []
    for word in row.get("cited_by") or []:
        cited += [f"{word} CAP-{n}", f"{word}:CAP-{n}"] if str(word).startswith("spec-") else [f"{word}:CAP-{n}"]
    return cited


def map_rows(station: str, specs: dict, order: list[str], table: list[dict]) -> list[dict]:
    rows = []
    for folder in order:
        inv = specs[folder]
        for cap in inv["caps"]:
            row = row_of(table, inv["slug"], cap["space"])
            n = cap["n"]
            ledger = ledger_id(row, n)
            cited = cited_forms(row, n)
            for old, m in PROVENANCE.findall(cap.get("provenance", "")):
                form_ = f"{old} CAP-{m}"
                if form_ not in cited:
                    cited.append(form_)
            rows.append({"id": f"{row['prefix']}-CAP-{n}", "spec": row["spec"], "n": str(n),
                         "initiative": f"{INITIATIVE_PREFIX}{station}", "ledger": ledger, "cited_as": cited,
                         "handle": cap["handle"], "marker": cap["marker"], "provenance": cap.get("provenance", "")})
    return rows


def write_map(root: Path, all_rows: list[dict]) -> None:
    """The map with its rows as `all_rows` gives them, its head kept. A row whose dated status marker the map already
    holds keeps that marker: the Spec's is the marker of the day it was written, and a retired or moved one is later."""
    path = root / MAP
    text = read(path)
    held = {str(r["id"]): str(r.get("marker") or "") for r in (yaml.safe_load(text) or {}).get("capabilities") or []}
    head = text.split("\ncapabilities:", 1)[0].rstrip("\n")
    out = [head, "", "capabilities:"]
    for r in all_rows:
        out.append(f"  - id: {q(r['id'])}")
        for key in ("spec", "n", "initiative", "ledger"):
            out.append(f"    {key}: {q(r[key])}")
        out.append("    cited_as: [" + ", ".join(q(c) for c in r["cited_as"]) + "]")
        marker = held.get(r["id"], "")
        for key in ("handle", "marker", "provenance"):
            out.append(f"    {key}: {q(marker if key == 'marker' and STATUS_MARKER.match(marker) else r[key])}")
    write(path, "\n".join(out) + "\n")


def rewrite_markers(text: str, new: dict[str, str]) -> tuple[str, list[tuple[int, str, str]]]:
    """`text`, the map, with the marker line of each row `new` names holding the marker it gives, and what changed:
    the line's number, the row's id and the marker as it was, quoted. The other lines are copied."""
    lines = text.split("\n")
    changed: list[tuple[int, str, str]] = []
    rid = ""
    for i, line in enumerate(lines):
        if m := re.match(r'^  - id: "(.+)"$', line):
            rid = m.group(1)
        elif rid in new and line.startswith("    marker: ") and line != (want := f"    marker: {q(new[rid])}"):
            lines[i] = want
            changed.append((i + 1, rid, line.split(": ", 1)[1]))
    return "\n".join(lines), changed


# a capability id `--append-row` takes: a prefix of the table's form, then its Spec's number
APPENDED_ID = re.compile(r"(?P<prefix>[A-Z][A-Z0-9]{0,5})-CAP-(?P<n>[1-9][0-9]*)")


def appended_row(root: Path, table: list[dict], fm: ModuleType, rid: str, today: str) -> dict:
    """The map row of capability `rid`, minted after the fold (steward Story 167.1, STEWRD-CAP-201), in the form
    `map_rows` gives the fold's rows: read from its line, `- <rid>: <text>`, under `## Requirements` of the initiative
    ticket the prefix table names for its prefix; its handle the line's text without its status marker, its marker
    that one (`status_marker`) or `(ready <today>)`, and no provenance (no Spec absorbed it)."""
    m = APPENDED_ID.fullmatch(rid)
    if m is None:
        raise Refusal(f"{rid} is not a capability id of the form <PREFIX>-CAP-<n>")
    row = by_prefix(table).get(m.group("prefix"))
    if row is None:
        raise Refusal(f"{rid}: the prefix table of {MAP} has no prefix {m.group('prefix')}")
    initiative = str(row["initiative"])
    rel = f"{PROGRAM_TICKETS}/{initiative}/{initiative}.md"
    if not (root / rel).is_file():
        raise Refusal(f"{rid}: its initiative ticket {rel} is missing")
    _meta, body = split_fm(fm, read(root / rel))
    line = re.compile(rf"^- {re.escape(rid)}:\s*(?P<text>\S.*)$")
    found = [hit.group("text") for held in requirement_lines_any(body) if (hit := line.match(held))]
    if not found:
        raise Refusal(f"{rid}: {rel} holds no capability line `- {rid}: <text>` under `## Requirements`")
    text = found[0].strip()
    marker = status_marker(text)
    if marker:
        at = text.index(marker)
        text = (text[:at].rstrip() + text[at + len(marker):]).strip()
    n = m.group("n")
    return {"id": rid, "spec": str(row["spec"]), "n": n, "initiative": initiative, "ledger": ledger_id(row, n),
            "cited_as": cited_forms(row, n), "handle": text, "marker": marker or f"(ready {today})", "provenance": ""}


def append_rows(root: Path, ids: list[str], today: str | None = None) -> list[str]:
    """The map rows of capabilities minted after the fold, each `appended_row`, written once through `write_map`: a
    row goes after the last row of its prefix (after the last of its initiative when its prefix has none, else last),
    and no other row moves. Every id is judged before the map is written, so a refusal writes nothing."""
    fm = load_module(root / FRONTMATTER_PY, "bmad_v7_fold_frontmatter")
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
        new.append(appended_row(root, table, fm, rid, day))
    for row in new:
        prefix = row["id"].rsplit("-CAP-", 1)[0]
        at = max((i for i, r in enumerate(rows) if str(r["id"]).rsplit("-CAP-", 1)[0] == prefix), default=None)
        if at is None:
            at = max((i for i, r in enumerate(rows) if r.get("initiative") == row["initiative"]), default=len(rows) - 1)
        rows.insert(at + 1, row)
    if _derived_registries_on():
        derived = _derived_registries()
        for row in new:
            derived.write_map_decision(
                root,
                row["id"],
                {key: row[key] for key in ("handle", "marker", "cited_as", "ledger", "provenance") if key in row},
            )
        derived.refresh_assembled_map(root)
        return [row["id"] for row in new]
    write_map(root, rows)
    return [row["id"] for row in new]


def _steward_packages() -> None:
    packages = Path(__file__).resolve().parents[1] / "src" / "shared" / "packages"
    for name in ("pyforge-core", "pyforge-steward"):
        source = packages / name / "src"
        if source.is_dir() and str(source) not in sys.path:
            sys.path.insert(0, str(source))


def cutover_check() -> ModuleType:
    """Steward's cutover check, which holds the rule `--ship` moves a marker by: from the packages of the checkout this
    script is in, or, where it is in none, as the environment installs them."""
    _steward_packages()
    try:
        return importlib.import_module("pyforge.steward.cutover_ledger_check")
    except ImportError as exc:
        raise Refusal(f"--ship reads its rule from steward's cutover check, which does not import: {exc}") from exc


def _derived_registries() -> ModuleType:
    _steward_packages()
    try:
        return importlib.import_module("pyforge.steward.capability_registries")
    except ImportError as exc:
        raise Refusal(f"derived registries do not import: {exc}") from exc


def _derived_registries_on() -> bool:
    try:
        return bool(_derived_registries().flag_on())
    except Refusal:
        return False


def ship_markers(root: Path, ids: list[str], today: str | None = None) -> list[str]:
    """Each capability's map marker moved from ready to `(shipped <today>`, the text after its date kept, by the rule
    of `cutover_check`. Every id is judged before the map is written, and a refusal names each id it refuses."""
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
        elif (why := rule.why_not_shipped(rows[rid].marker, covering.get(rid, ()))) is not None:
            refused.append(f"{rid}: {why}")
        else:
            new[rid] = re.sub(r"\(ready \d{4}-\d{2}-\d{2}", f"(shipped {day}", rows[rid].marker, count=1)
    if refused:
        raise Refusal("; ".join(refused))
    if _derived_registries_on():
        derived = _derived_registries()
        for rid, marker in new.items():
            derived.ship_map_marker(root, rid, marker)
        derived.refresh_assembled_map(root)
        return list(new)
    text, changed = rewrite_markers(read(root / MAP), new)
    if missed := sorted(set(new) - {rid for _n, rid, _old in changed}):
        raise Refusal(f"{MAP}: no marker line as `write_map` writes one for {', '.join(missed)}")
    write(root / MAP, text)
    return list(new)


def collect_foreign(root: Path, station: str, table: list[dict], ctx: Context) -> None:
    """J13's grammar on each story's FR/AD line, for Specs of another initiative (the judgment F08 names)."""
    init = root / PROGRAM_TICKETS / f"{INITIATIVE_PREFIX}{station}"
    epics_md = init / ARCHIVE / "epics.md"
    top = init / "tickets" / "tickets.toml"
    if not epics_md.is_file() or not top.is_file():
        ctx.foreign = {}
        return
    mine = {f"spec-{r['spec']}" for r in table if r.get("initiative") == f"{INITIATIVE_PREFIX}{station}"}
    others = {f"spec-{r['spec']}": r for r in table if r.get("space", "CAP") == "CAP"
              and r.get("initiative") != f"{INITIATIVE_PREFIX}{station}" and r.get("folded_by") is None}
    rows = tomllib.loads(read(top)).get("epic", [])
    slug_of = {str(e.get("id")): e["slug"] for e in rows}
    handles: dict[tuple[str, int], str] = {}
    for p in sorted((root / PROGRAM_TICKETS).glob(f"{INITIATIVE_PREFIX}*/{ARCHIVE}/specs/spec-*/SPEC.md")):
        inv = inventory(read(p), p.parent.name.removeprefix("spec-"))
        for c in inv["caps"]:
            if c["space"] == "CAP":
                handles[(p.parent.name, c["n"])] = c["handle"]
    for p in sorted((root / PROGRAM_TICKETS).glob(f"{INITIATIVE_PREFIX}*/spec-*/SPEC.md")):
        inv = inventory(read(p), p.parent.name.removeprefix("spec-"))
        for c in inv["caps"]:
            if c["space"] == "CAP":
                handles[(p.parent.name, c["n"])] = c["handle"]
    found: dict[str, dict[str, tuple[str, list[str]]]] = {}
    epic = None
    story = None
    for line in read(epics_md).split("\n"):
        m = re.match(r"^## Epic (\d+[a-z]?):", line)
        if m:
            epic, story = m.group(1), None
            continue
        m = re.match(r"^### Story (\d+)\.(\d+[a-z]?):", line)
        if m and epic is not None:
            story = m.group(2)
            continue
        fr = FR_AD.search(line)
        if fr and epic is not None and story is not None:
            for spec, group in re.findall(r"(spec-[a-z][a-z0-9-]*)[: ]\s*" + OWN_CAPS, fr.group(1)):
                if spec in mine or spec not in others:
                    continue
                for n in re.findall(r"CAP-(\d+)", group):
                    key = (spec, int(n))
                    if key not in handles:
                        continue
                    fid = f"{others[spec]['prefix']}-CAP-{n}"
                    slug = slug_of.get(epic)
                    if slug is None:
                        continue
                    entry = found.setdefault(slug, {}).setdefault(fid, (handles[key], []))
                    if story not in entry[1]:
                        entry[1].append(story)
    ctx.foreign = {slug: [(fid, h, entries) for fid, (h, entries) in sorted(v.items())] for slug, v in found.items()}


# ----------------------------------------------------------------------------------------------------- the record


def write_record(root: Path, record: dict, form: str) -> None:
    out = root / RECORD_DIR
    lines = ["---", "type: migration", 'title: "the fold of the station Specs into their initiatives"', "status: done", "---", "",
             "# Fold record", "",
             "Written by `scripts/bmad_v7_fold.py` (steward Story 164.4); a rerun on the same input writes the same bytes.",
             "The judgments are listed in `docs/governance/bmad-v7-conversion-judgments.toml`; the ids in "
             "`docs/foundry/capability-id-map.yaml`.", ""]
    for st in sorted(record, key=INITIATIVES.index):
        rec = record[st]
        lines += [f"## {st}", "", f"- Specs folded, in order: {', '.join(rec['specs'])}.",
                  f"- Requirement lines after each fold: {', '.join(str(n) for n in rec['requirements_after'])}.",
                  f"- Capabilities: {len(rec['rows'])}; `verified:` lines carried: {rec['verified']}."]
        for folder, comps in sorted(rec["companions"].items()):
            lines.append(f"- Companions of {folder}: " + (", ".join(f"`{c}`" for c in comps) or "none") + ".")
        lines.append(f"- Bare `CAP-n` tokens left as written ({len(rec['unplaced'])}):")
        lines += [f"  - `{f}` CAP-{n}: {why}" for f, n, why in rec["unplaced"]]
        lines.append("")
    write(out / "fold-v6-v7.md", "\n".join(lines))


# ----------------------------------------------------------------------------------------------------- repair a folded tree

GLOB = re.compile(r"[*?\[]")


def repair_moves(root: Path) -> tuple[dict[str, str], dict[str, str | None]]:
    """From the homes records under `migration-v6-v7/`: each folded Spec's file by the path it had before the fold and
    the path that now holds it, and each folded Spec folder with the folder its companions went to (None if none)."""
    files: dict[str, str] = {}
    places: dict[str, set[str]] = {}
    for homes in sorted((root / RECORD_DIR).glob("homes-pyforge-*.tsv")):
        station = homes.stem.removeprefix("homes-pyforge-")
        init = f"{PROGRAM_TICKETS}/{INITIATIVE_PREFIX}{station}"
        for line in read(homes).split("\n"):
            if line.startswith("#") or "\t" not in line:
                continue
            old, home = line.split("\t", 1)
            m = re.match(r"^(specs/|docs/governance/)(spec-[^/]+)/(.+)$", old)
            if m is None:
                continue
            base = f"{init}/{m.group(2)}" if m.group(1) == "specs/" else f"docs/governance/{m.group(2)}"
            if (root / base).exists():
                continue  # not folded yet
            rest = m.group(3)
            # JUDGMENT F18: a path to a folded Spec's `SPEC.md` names the initiative's ticket, as upstream's fold
            # writes every reference to the Spec it folds; its memlog is the initiative's; a companion is where the
            # homes record leads; the folder is the one all its files went to, and is listed when they went to two.
            now = {"SPEC.md": f"{init}/{INITIATIVE_PREFIX}{station}.md", MEMLOG: f"{init}/{MEMLOG}"}.get(rest, f"{init}/{home}")
            files[f"{base}/{rest}"] = now
            places.setdefault(base, set()).add(now.rsplit("/", 1)[0])
    folders = {base: (next(iter(dirs)) if len(dirs) == 1 else None) for base, dirs in places.items()}
    return files, folders


V6_PROJECTS = "_bmad-output/projects"
V6_PLANNING = "planning-artifacts"
RELATIVE = re.compile(r"(?<![^\s`(\[<\"'])\.\.?/[^\s()\[\]<>\"'`,|=:]*")


def repair_origins(root: Path) -> tuple[dict[str, str], dict[str, str]]:
    """From the homes records: each file the conversion moved, by the path that now holds it, with the folder it
    stood in under v6; and each v6 path with the path that now holds it."""
    origin: dict[str, str] = {}
    now_of: dict[str, str] = {}
    for homes in sorted((root / RECORD_DIR).glob("homes-pyforge-*.tsv")):
        station = homes.stem.removeprefix("homes-pyforge-")
        init = f"{PROGRAM_TICKETS}/{INITIATIVE_PREFIX}{station}"
        for line in read(homes).split("\n"):
            if line.startswith("#") or "\t" not in line:
                continue
            old, home = line.split("\t", 1)
            v6 = old if old.startswith("docs/governance/") else f"{V6_PROJECTS}/pyforge-{station}/{V6_PLANNING}/{old}"
            origin[f"{init}/{home}"] = v6.rsplit("/", 1)[0]
            now_of[v6] = f"{init}/{home}"
    return origin, now_of


def repair_file(root: Path, path: Path, fm: ModuleType, cited: dict[str, set[str]], defined: set[str],
                station_prefix: dict[str, str], markers: dict[str, set[str]], files: dict[str, str],
                folders: dict[str, str | None], changed: list, left: list,
                origins: tuple[dict[str, str], dict[str, str]] = ({}, {}),
                listed: set[tuple[str, int]] = frozenset()) -> None:
    rel = path.relative_to(root).as_posix()
    v6_dir, now_of = origins[0].get(rel), origins[1]
    key = rel.removeprefix(f"{PROGRAM_TICKETS}/")
    is_ticket = path.name == f"{path.parent.name}.md" and path.parent.name.startswith(INITIATIVE_PREFIX)
    in_verified = False
    text = read(path)
    id_zones = verbatim_zones(rel, text, fm)
    is_plan = path.name.startswith("story-") and path.name.endswith("-plan.md")
    station = rel.split(INITIATIVE_PREFIX, 1)[1].split("/", 1)[0] if INITIATIVE_PREFIX in rel else ""
    names = spec_names(text)
    out, pos = [], 0
    for number, line in enumerate(text.split("\n"), start=1):
        start = pos
        pos += len(line) + 1
        # a `verified:` entry the fold carries under a requirement line of the ticket is raw text (judgment F17)
        in_verified = is_ticket and (line.startswith("  - **verified:**") or (in_verified and line.startswith("    ")))
        if SEAL_OPEN in line or LOCATION.match(line) or in_verified:
            out.append(line)
            continue
        new = line
        # (a) citations: a qualified or continued v6 form the map lists, and a bare id of a plan
        if "CAP-" in line and not any(a <= start < b for a, b in id_zones):
            toks = cite_tokens(line)
            buf, last = [], 0
            for tok in toks:
                n, written = tok["n"], line[tok["start"]: tok["end"]]
                rid = None
                if (key, n) in listed and tok["kind"] == "bare":
                    left.append((rel, number, written, "the fold listed it"))
                elif tok["kind"] in ("qualified", "continued"):
                    head = tok.get("head") or tok if tok["kind"] == "continued" else tok
                    qual = head["qual"]
                    if head["kind"] == "prefixed" and not qual:
                        ids = {f"{head['prefix']}-CAP-{n}"} & defined
                    else:
                        ids = {i for form in (f"{qual} CAP-{n}", f"{qual}:CAP-{n}") for i in cited.get(form, ())}
                        ids = {i for i in ids if i.endswith(f"-CAP-{n}")}
                    if len(ids) == 1:
                        rid = ids.pop()
                    else:
                        left.append((rel, number, written, f"`{qual}` names no Spec of the map that defines CAP-{n}"))
                elif tok["kind"] == "bare" and is_plan:
                    run = [t for t in toks if t["kind"] == "bare" and t.get("head", t) is tok.get("head", tok)] or [tok]
                    own = station_prefix.get(station)
                    marked = [t["n"] for t in run if names & markers.get(f"CAP-{t['n']}", set())]
                    # JUDGMENT F17: the repair reads a bare CAP-n only in a plan, and only as the plan's initiative's
                    # station Spec when the map defines that number there and no marker of an absorbed Spec the plan
                    # names could read any id of its list; it never guesses another, never reads an id the fold
                    # listed, and leaves a `verified:` entry of the ticket as the fold carried it.
                    if own and f"{own}-CAP-{n}" in defined and not marked:
                        rid = f"{own}-CAP-{n}"
                    else:
                        left.append((rel, number, written, "a bare id of a plan its station's Spec does not define, or a marker could read"))
                elif tok["kind"] == "bare":
                    left.append((rel, number, written, "a bare id outside a plan"))
                if rid is not None:
                    prefix = rid.rsplit("-CAP-", 1)[0]
                    buf += [line[last: tok["start"]], f"{prefix}-{written}"]
                    last = tok["end"]
            if buf:
                new = "".join(buf) + line[last:]
                changed.append((rel, number, "citation", line.strip()[:80], new.strip()[:80]))
        # (b) paths to a folded Spec's files and folders
        def swap(match: re.Match[str], number: int = number) -> str:
            token = match.group(0)
            core = token.rstrip(".;!?")
            tail = token[len(core):]
            path_part, hash_, anchor = core.partition("#")
            lead = "{project-root}/" if path_part.startswith("{project-root}/") else ""
            bare = path_part.removeprefix(lead)
            if "/" not in bare:
                return token
            slash = "/" if bare.endswith("/") and len(bare) > 1 else ""
            bare = bare.rstrip("/") if slash else bare
            candidates = []
            if bare.startswith((PROGRAM + "/", "docs/governance/")):
                candidates.append((bare, True))
            else:
                target = os.path.normpath((path.parent / bare).as_posix())
                if Path(target).is_relative_to(root):
                    candidates.append((Path(target).relative_to(root).as_posix(), False))
            for cand, rooted in candidates:
                if GLOB.search(cand):
                    if any(cand.startswith(f + "/") or cand == f for f in [*files, *folders]):
                        left.append((rel, number, token, "a glob over a folded Spec's folder"))
                    return token
                dest = files.get(cand) or folders.get(cand)
                if dest is None:
                    if cand in folders:
                        left.append((rel, number, token, "a folded Spec's folder whose files went to two places"))
                    return token
                written = dest if rooted else os.path.relpath(root / dest, path.parent)
                return lead + written + slash + hash_ + anchor + tail
            return token

        if PATH_HINT.search(new):
            swapped = REPAIR_LINK.sub(swap, new)
            if swapped != new:
                changed.append((rel, number, "path", new.strip()[:80], swapped.strip()[:80]))
                new = swapped

        # (c) a relative path the conversion kept as written in a file it moved
        def rebase(match: re.Match[str]) -> str:
            token = match.group(0)
            core = token.rstrip(".;!?")
            path_part, hash_, anchor = core.partition("#")
            bare = path_part.rstrip("/")
            if not bare.strip("./") or GLOB.search(bare) or "{" in bare or (path.parent / bare).exists():
                return token
            # JUDGMENT F19: a relative path that no longer resolves, in a file the conversion moved, is read from the
            # folder the file stood in under v6; it is rewritten only when what it named there has a home that exists
            # now (the homes record's, or the same tracked-tree path outside the v6 projects folder).
            was = os.path.normpath(f"{v6_dir}/{bare}")
            dest = now_of.get(was, was)
            if was.startswith("..") or dest.startswith(f"{V6_PROJECTS}/") or not (root / dest).exists():
                return token
            written = os.path.relpath(root / dest, path.parent)
            if path_part.startswith("./") and not written.startswith("."):
                written = f"./{written}"
            return written + path_part[len(bare):] + hash_ + anchor + token[len(core):]

        if v6_dir is not None and "./" in new:
            rebased = RELATIVE.sub(rebase, new)
            if rebased != new:
                changed.append((rel, number, "relative path", new.strip()[:80], rebased.strip()[:80]))
                new = rebased
        out.append(new)
    result = "\n".join(out)
    if result != text:
        write(path, result)


PATH_HINT = re.compile(r"spec-[a-z]")
FOLD_LISTED = re.compile(r"^  - `(?P<file>[^`]+)` CAP-(?P<n>\d+): ")


def fold_listed(root: Path) -> set[tuple[str, int]]:
    """The ids the fold record lists as left as written: (file under the tickets folder, number)."""
    path = root / RECORD_DIR / "fold-v6-v7.md"
    return {(m.group("file"), int(m.group("n"))) for line in (read(path).split("\n") if path.is_file() else [])
            if (m := FOLD_LISTED.match(line))}
REPAIR_LINK = re.compile(r"[^\s()\[\]<>\"'`,|=:]+")  # upstream's LINK_TOKEN


def repair(root: Path, stations: list[str]) -> dict:
    """Late v6-form citations and stale paths to folded Specs' files, rewritten from the map and the homes records;
    a rerun changes nothing."""
    fm = load_module(root / FRONTMATTER_PY, "bmad_v7_fold_frontmatter")
    data = yaml.safe_load(read(root / MAP)) or {}
    rows = data.get("capabilities") or []
    table = data.get("prefixes") or []
    defined = {str(r["id"]) for r in rows}
    cited: dict[str, set[str]] = collections.defaultdict(set)
    markers: dict[str, set[str]] = collections.defaultdict(set)
    for r in rows:
        for form in r.get("cited_as") or []:
            cited[str(form)].add(str(r["id"]))
            m = re.match(r"^(spec-[a-z][a-z0-9-]*) (CAP-\d+)$", str(form))
            if m and m.group(1) != f"spec-{r.get('spec')}":  # a provenance marker: another Spec's number for it
                markers[m.group(2)].add(m.group(1))
    listed = fold_listed(root)
    station_prefix = {r["spec"].removeprefix("pyforge-"): str(r["prefix"]) for r in table
                      if str(r["spec"]).removeprefix("pyforge-") in STATIONS and r.get("space", "CAP") == "CAP"}
    files, folders = repair_moves(root)
    origins = repair_origins(root)
    changed: list = []
    left: list = []
    for st in [s for s in (*INITIATIVES, "guild") if s in stations]:
        init = root / PROGRAM_TICKETS / f"{INITIATIVE_PREFIX}{st}"
        if not init.is_dir():
            continue
        for path in sorted(p for p in init.rglob("*") if p.is_file() and p.suffix in (".md", ".toml")):
            parts = path.relative_to(init).parts
            if any(part.startswith(".") or part in ("archive", ARCHIVE) for part in parts):
                continue
            repair_file(root, path, fm, cited, defined, station_prefix, markers, files, folders, changed, left, origins,
                        listed)
    repair_frontmatter(root, stations, fm, changed)
    repair_markers(root, stations, changed)
    reasons = collections.Counter(why for *_x, why in left)
    return {"changed": len(changed), "changed_by_kind": dict(collections.Counter(k for _r, _n, k, _a, _b in changed)),
            "left": len(left), "left_by_reason": dict(reasons),
            "changes": [f"{r}:{n} {k}: {a} -> {b}" for r, n, k, a, b in changed],
            "left_items": [f"{r}:{n} {t}: {why}" for r, n, t, why in left]}


def repair_frontmatter(root: Path, stations: list[str], fm: ModuleType, changed: list) -> None:
    """Each key in `REPAIRED_FRONTMATTER` an archived Spec holds, written onto the initiative ticket as a mapping by
    Spec slug where the ticket has no entry for that Spec (a fold that ran before the key was kept dropped it): an
    entry the ticket already holds is left as written, a Spec without the key gets none, and the ticket's other
    lines are kept. The slug is the fold's (`spec:` in the Spec, else its folder name); the slugs of one key stand in
    the fold's order (`FOLD_ORDER`), then by name. A rerun changes nothing."""
    for st in [s for s in (*INITIATIVES, "guild") if s in stations]:
        init = root / PROGRAM_TICKETS / f"{INITIATIVE_PREFIX}{st}"
        ticket = init / f"{INITIATIVE_PREFIX}{st}.md"
        archived = init / ARCHIVE / "specs"
        if not ticket.is_file() or not archived.is_dir():
            continue
        order = FOLD_ORDER.get(st, ())
        folders = sorted((p.parent.name for p in archived.glob("spec-*/SPEC.md")),
                         key=lambda f: (order.index(f) if f in order else len(order), f))
        meta, body = split_fm(fm, read(ticket))
        if meta is None:
            continue
        held = fm.load(meta) or {}
        add: dict[str, dict] = {}
        notes: list[tuple[str, str, object]] = []
        for folder in folders:
            smeta, _b = split_fm(fm, read(archived / folder / "SPEC.md"))
            data = (fm.load(smeta) if smeta else None) or {}
            slug = str(data.get("spec") or folder.removeprefix("spec-"))
            for key in REPAIRED_FRONTMATTER:
                have = held.get(key)
                if key in data and slug not in (have if isinstance(have, dict) else {}):
                    add.setdefault(key, dict(have) if isinstance(have, dict) else {})[slug] = data[key]
                    notes.append((key, slug, data[key]))
        if not add:
            continue
        try:
            new = fm.set_fields(meta, add)
        except ValueError as exc:
            raise Refusal(f"{ticket.relative_to(root).as_posix()}: {exc}") from exc
        write(ticket, f"---\n{new}---\n{body}")
        rel = ticket.relative_to(root).as_posix()
        lines = new.split("\n")
        for key, slug, value in notes:  # the file's line: the opening fence is line 1
            changed.append((rel, lines.index(f"{key}:") + 2, "frontmatter", f"{key} {slug}: no entry", str(value)))


def repair_markers(root: Path, stations: list[str], changed: list) -> None:
    """Each station capability's map `marker` as its archived v6 Spec marks it first (`status_marker`), where the row
    holds no dated status marker of its own (`STATUS_MARKER`): one that is there was written by the fold or after it
    (retired, moved by `ship_markers`, or given a qualifier), so it stays. The guild's rows are left: the guild fold
    reads a marker by its own rule (judgment G11)."""
    path = root / MAP
    if not path.is_file():
        return
    text = read(path)
    data = yaml.safe_load(text) or {}
    table = data.get("prefixes") or []
    dated = {str(r["id"]) for r in data.get("capabilities") or [] if STATUS_MARKER.match(str(r.get("marker") or ""))}
    want: dict[str, str] = {}
    for st in [s for s in INITIATIVES if s in stations]:
        specs = root / PROGRAM_TICKETS / f"{INITIATIVE_PREFIX}{st}" / ARCHIVE / "specs"
        for spec in sorted(specs.glob("spec-*/SPEC.md")):
            slug = spec.parent.name.removeprefix("spec-")
            for cap in inventory(read(spec), slug)["caps"]:
                row = next((r for r in table if r["spec"] == slug and r.get("space", "CAP") == cap["space"]), None)
                if row is not None and (rid := f"{row['prefix']}-CAP-{cap['n']}") not in dated:
                    want[rid] = cap["marker"]
    new, moved = rewrite_markers(text, want)
    changed.extend((MAP, n, "marker", f"{rid} {old}", q(want[rid])) for n, rid, old in moved)
    if moved:
        write(path, new)


# ----------------------------------------------------------------------------------------------------- main


def apply_run(root: Path, scratch: Path) -> int:
    """Write the store and the map of `root` as `scratch` holds them; the number of files changed."""
    def files(base: Path) -> dict[str, Path]:
        return {p.relative_to(base).as_posix(): p for p in base.rglob("*")
                if (p.is_file() or p.is_symlink()) and "__pycache__" not in p.parts}

    before, after = files(root / PROGRAM), files(scratch / PROGRAM)
    written = [rel for rel, p in sorted(after.items()) if rel not in before or before[rel].is_symlink() != p.is_symlink()
               or (os.readlink(p) != os.readlink(before[rel]) if p.is_symlink() else p.read_bytes() != before[rel].read_bytes())]
    removed = sorted(rel for rel in before if rel not in after)
    for rel in removed:
        (root / PROGRAM / rel).unlink()
    for rel in written:
        dst = root / PROGRAM / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        if dst.is_symlink() or dst.exists():
            dst.unlink()
        if after[rel].is_symlink():
            os.symlink(os.readlink(after[rel]), dst)
        else:
            shutil.copyfile(after[rel], dst)
    for path in sorted((p for p in (root / PROGRAM).rglob("*") if p.is_dir()), key=lambda p: -len(p.parts)):
        if not (scratch / path.relative_to(root)).is_dir() and not any(path.iterdir()):
            path.rmdir()
    held = (scratch / MAP).read_bytes() if (scratch / MAP).is_file() else None
    map_changed = held != ((root / MAP).read_bytes() if (root / MAP).is_file() else None)
    if map_changed and held is None:
        (root / MAP).unlink()
    elif map_changed:
        (root / MAP).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(scratch / MAP, root / MAP)
    return len(written) + len(removed) + map_changed


def run(root: Path, stations: list[str], form: str) -> dict:
    fm = load_module(root / FRONTMATTER_PY, "bmad_v7_fold_frontmatter")
    table = load_table(root)
    todo = [s for s in INITIATIVES if s in stations and any(
        (p / "SPEC.md").is_file() for p in (root / PROGRAM_TICKETS / f"{INITIATIVE_PREFIX}{s}").glob("spec-*"))]
    if not todo:
        return {"folded": [], "note": "nothing to fold"}
    index = defined_index(root, table, fm)
    # JUDGMENT F16: a run copies the store and the map aside, folds every initiative it names in place, and on a
    # refusal, from a Spec's own text or from upstream's fold, writes the store and the map back from the copy, so the
    # tree is as it was; upstream reads the whole tree (a companion outside the store), so the fold runs in it.
    held = Path(tempfile.mkdtemp(prefix="bmad-v7-fold-run-"))
    try:
        shutil.copytree(root / PROGRAM, held / PROGRAM, symlinks=True)
        if (root / MAP).is_file():
            (held / MAP).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(root / MAP, held / MAP)
        sys.path.insert(0, str((root / MIGRATE_PY).parent))
        sys.dont_write_bytecode = True
        mig = load_module(root / MIGRATE_PY, "bmad_v7_fold_upstream")
        record: dict = {}
        try:
            for st in todo:
                fold_initiative(root, st, table, fm, mig, form, record, index)
            all_rows = [r for st in INITIATIVES if st in record for r in record[st]["rows"]]
            existing = []
            if (root / MAP).is_file():
                data = yaml.safe_load(read(root / MAP)) or {}
                existing = [r for r in (data.get("capabilities") or []) if r.get("initiative") not in {f"{INITIATIVE_PREFIX}{s}" for s in record}]
            if form == "prefix":
                write_map(root, sorted(existing + all_rows, key=lambda r: (INITIATIVES.index(r["initiative"].removeprefix(INITIATIVE_PREFIX)) if r["initiative"].removeprefix(INITIATIVE_PREFIX) in INITIATIVES else 99)) if existing else all_rows)
                write_record(root, record, form)
        except BaseException:
            apply_run(root, held)
            raise
    finally:
        shutil.rmtree(held, ignore_errors=True)
    return {"folded": list(record), "stations": {st: {"specs": record[st]["specs"], "capabilities": len(record[st]["rows"]),
                                                       "verified": record[st]["verified"], "unplaced": len(record[st]["unplaced"]),
                                                       "requirements_after": record[st]["requirements_after"]} for st in record}}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--root", default=".")
    parser.add_argument("--station", action="append", choices=(*STATIONS, "guild"),
                        help="a station's initiative, or `guild`: the four governance Specs (Story 164.10)")
    parser.add_argument("--id-form", choices=("prefix", "fold", "plain"), default="prefix",
                        help="the ids the repair writes: prefixed (the default), or the fold's R ids or plain CAP-n "
                             "for a comparison on a scratch copy")
    parser.add_argument("--check", action="store_true", help="check a folded tree; change nothing")
    parser.add_argument("--before", help="with --check: the store before the fold, a git revision or a folder")
    parser.add_argument("--repair", action="store_true",
                        help="in a folded tree, rewrite the v6-form citations and the paths to folded Specs' files "
                             "written since the fold, each map marker that holds no dated status as its archived Spec "
                             "marks it first, and each "
                             "archived Spec's `fold-exemption` the ticket lacks; a rerun changes nothing")
    parser.add_argument("--append-row", action="append", metavar="<PREFIX>-CAP-<n>",
                        help="append the id-map row of a capability minted after the fold, read from its line on the "
                             "initiative ticket its prefix names (Story 167.1); repeatable; an id that has a row, has no "
                             "line or whose prefix the table lacks is refused, and nothing is written")
    parser.add_argument("--ship", action="append", metavar="<PREFIX>-CAP-<n>",
                        help="move a capability's map marker from ready to shipped, today's date, once each Story that "
                             "covers it is done (Story 179.1); repeatable; an id with no row, with no covering "
                             "Story, with one that is not done, or whose marker is not ready or says `not met` or "
                             "`operator act open` is refused, and nothing is written")
    args = parser.parse_args(argv)
    if args.ship and (args.check or args.repair or args.station or args.append_row):
        parser.error("argument --ship: not allowed with --check, --repair, --station or --append-row")
    if args.append_row and (args.check or args.repair or args.station):
        parser.error("argument --append-row: not allowed with --check, --repair or --station")
    if args.check and not args.before:
        parser.error("--check needs --before: the revision or folder of the store before the fold")
    root = Path(args.root).resolve()
    stations = sorted(args.station or STATIONS)
    try:
        if args.check:
            raise Refusal("the fold check left with scripts/bmad_v7_fold_check.py")
        if args.repair:
            print(json.dumps(repair(root, stations if args.station else [*STATIONS, "guild"]), indent=1, sort_keys=True))
            return 0
        if args.append_row:
            print(json.dumps({"appended": append_rows(root, args.append_row)}, indent=1, sort_keys=True))
            return 0
        if args.ship:
            print(json.dumps({"shipped": ship_markers(root, args.ship)}, indent=1, sort_keys=True))
            return 0
        if "guild" in stations:
            raise Refusal("the guild fold left with scripts/bmad_v7_fold_guild.py")
        summary = run(root, [s for s in stations if s != "guild"], args.id_form)
    except Refusal as exc:
        print(f"refused: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(summary, indent=1, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
