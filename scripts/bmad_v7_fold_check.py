#!/usr/bin/env python3
"""Check a folded program tree against the tree before the fold, the capability id map and the ledger.

steward Story 164.4 (STEWRD-CAP-195): the citation check and the fold's verifier. `--before` names the
tree before the fold, a git revision or a folder holding a copy of the repository (the conversion's output). Each
finding is one line on stderr, `FINDING <station> <key>: <what>`; the counts go to stdout as JSON.

    python scripts/bmad_v7_fold_check.py --root . --before <rev|folder> [--station <name> ...] [--citations-only]

The citation check lists every qualified, prefixed or list-continued citation of a Spec's capability (a bare
`CAP-N` that continues a list a Spec's name or prefix began counts as that Spec's) before the fold and after the
repair, and finds each that no longer names the same Spec and number. Lines that kept their place are compared token
by token; the files whose lines the repair rewrites (a ticket, an epic, a `tickets.toml`) are compared as multisets.
The rest checks what the Story's criteria name: the map (plain data, one row per capability, a ledger row each), the
archive, the requirement lines and their ids, the `verified:` lines, the frontmatter mappings, the covers, the
companions, and `tickets.py trace` against the map.

Exit 0 no finding; 1 a finding; 2 bad usage.
"""

from __future__ import annotations

import argparse
import collections
import difflib
import importlib.util
import json
import re
import subprocess
import sys
import tarfile
import tempfile
import tomllib
from io import BytesIO
from pathlib import Path

import yaml

# Not a detector: a one-shot check the fold runs (and an operator runs with --before) on a folded tree; it needs a
# tree before the fold, which no CI lane or board has. steward Story 164.4.
DETECTOR = None

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("bmad_v7_fold_for_check", HERE / "bmad_v7_fold.py")
assert _spec and _spec.loader
F = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(F)

TICKETS_PY = "_bmad/method/scripts/tickets.py"
PREFIXED = re.compile(r"(?<![A-Za-z0-9_-])([A-Z][A-Z0-9]{0,5})-(CAP|REQ)-(\d+)(?![0-9])")
PLAIN_COVER = re.compile(r"^(?:R\d+|CAP-\d+)$")
# the readings of a bare id, restated from the judgments (F05, F06, F13 to F15, F20 and F21) for the check
ARROW = re.compile(r"(?:←|<-|→|->)\s*[`*(\[]*$")
REKEY = re.compile(  # what follows the left-hand id of a re-key, `CAP-1 -> CAP-288`
    r"^[`*)\]]*\s*(?:→|->)\s*(?:[`*(\[]*(?:(?:spec-[a-z][a-z0-9-]*[`*]*[:\s]\s*|[a-z][\w-]*:)[`*]*)?"
    r"(?:[A-Z][A-Z0-9]{0,5}-)?CAP-\d+|$)"
)
REMARK = re.compile(r"CAP-\d+[`*]*\s*\(\s*(?:←|<-)\s*[`*(\[]*$")  # `CAP-163 (← CAP-5`: an absorbed Spec's number
PROVENANCE_FRAMES = ("plan", "epic")
LINK_TOKEN = re.compile(r"[^\s()\[\]<>\"'`,|=:]+")  # upstream's `migrate_v6.py` LINK_TOKEN
PATHLIKE = re.compile(r"/|\.(?:md|toml|ya?ml|json|py|tsv|txt)(?:#\S*)?[.;!?]*$")
REQ_HEAD = re.compile(r"^(\s*- )(?:R\d+|[A-Z][A-Z0-9]{0,5}-(?:REQ|CAP)-\d+)(?: \([^)]*\))?:")
ID_MARK, PATH_MARK, REQ_MARK = "\u2039id\u203a", "\u2039path\u203a", "\u2039req\u203a"


class Check:
    def __init__(self) -> None:
        self.findings: list[str] = []

    def find(self, station: str, key: str, what: str) -> None:
        self.findings.append(f"FINDING {station} {key}: {what}")


def before_root(root: Path, before: str, keep: list) -> Path:
    path = Path(before)
    if path.is_dir():
        return path.resolve()
    tmp = tempfile.TemporaryDirectory(prefix="bmad-v7-fold-check-")
    keep.append(tmp)
    proc = subprocess.run(["git", "-C", str(root), "archive", before, F.PROGRAM], capture_output=True, check=False)
    if proc.returncode != 0:
        raise SystemExit(f"bad --before {before!r}: {proc.stderr.decode()[-300:]}")
    with tarfile.open(fileobj=BytesIO(proc.stdout)) as tar:
        tar.extractall(tmp.name, filter="data")
    return Path(tmp.name)


def text_of(path: Path) -> str | None:
    return path.read_bytes().decode("utf-8") if path.is_file() else None


# ----------------------------------------------------------------------------------------------------- citations


def keyed(line: str, ctx_quals: dict, prefixes: dict) -> list[tuple[str, tuple[str, str] | None]]:
    """Each CAP token of a line: (its kind, the (Spec key, number) it names or None for a bare one)."""
    out = []
    for tok in F.cite_tokens(line):
        out.append((tok["kind"], F.resolve(tok, ctx_quals, prefixes)))
    return out


def named(text: str, quals: dict, prefixes: dict) -> collections.Counter:
    c: collections.Counter = collections.Counter()
    for line in text.split("\n"):
        for kind, key in keyed(line, quals, prefixes):
            if kind in ("qualified", "prefixed", "continued") and key is not None:
                c[key] += 1
    return c


def compare_citations(chk: Check, station: str, rel: str, before: str, after: str, quals: dict, prefixes: dict) -> int:
    """Line by line where the line count held; else as multisets (each citation before must still stand after)."""
    b_lines, a_lines = before.split("\n"), after.split("\n")
    count = 0
    structural = rel.endswith(".toml") or bool(re.search(r"/tickets/(epic-[^/]+)/\1\.md$", rel))
    if len(b_lines) == len(a_lines) and not structural:
        for i, (bl, al) in enumerate(zip(b_lines, a_lines), start=1):
            if "CAP-" not in bl and "CAP-" not in al:
                continue
            bk, ak = keyed(bl, quals, prefixes), keyed(al, quals, prefixes)
            if len(bk) != len(ak):
                chk.find(station, f"{rel}:{i}", f"{len(bk)} capability ids before the fold, {len(ak)} after")
                continue
            for (bkind, bkey), (akind, akey) in zip(bk, ak):
                if bkind in ("qualified", "prefixed", "continued") and bkey is not None:
                    count += 1
                    if akey != bkey:
                        chk.find(station, f"{rel}:{i}", f"a citation of {bkey[0]} CAP-{bkey[1]} now reads {akey[0] + ' CAP-' + akey[1] if akey else 'as a bare id'}")
        return count
    bc, ac = named(before, quals, prefixes), named(after, quals, prefixes)
    for key, n in sorted((bc - ac).items()):
        chk.find(station, rel, f"{n} citation(s) of {key[0]} CAP-{key[1]} before the fold are gone after the repair")
    return sum(bc.values())


def req_words(text: str) -> list[str]:
    """A requirement text's words, each id's prefix, each path (upstream points a path to the Spec at the ticket),
    bold markup and the `Success:` label aside (JUDGMENT F09's `&lt;!--` read back as written)."""
    text = re.sub(r"(?<![A-Za-z0-9_-])[A-Z][A-Z0-9]{0,5}-(CAP-\d+)", r"\1", text.replace("&lt;!--", "<!--"))
    text = LINK_TOKEN.sub(lambda m: PATH_MARK if PATHLIKE.search(m.group(0)) else m.group(0), text)
    return [w for w in text.replace("**", "").split() if w != "Success:"]


def masked(line: str) -> str:
    """The text of a line the fold keeps: each capability id but a glued one, each path and a requirement line's own
    id masked (the ids are checked one by one, and the fold moves files)."""
    out, last = [], 0
    for tok in F.cite_tokens(line):
        if tok["kind"] == "glued":
            continue
        start = tok["start"] - (len(tok["prefix"]) + 1 if tok["prefix"] else 0)
        out += [line[last:start], ID_MARK]
        last = tok["end"]
    text = REQ_HEAD.sub(lambda m: f"{m.group(1)}{REQ_MARK}:", "".join(out) + line[last:])
    return LINK_TOKEN.sub(lambda m: PATH_MARK if PATHLIKE.search(m.group(0)) else m.group(0), text)


def text_kept(chk: Check, station: str, rel: str, before: str, after: str) -> None:
    """A file the fold rewrites in place keeps its lines: beyond its ids and paths, each reads as it did."""
    b_lines, a_lines = before.split("\n"), after.split("\n")
    if len(b_lines) != len(a_lines):
        chk.find(station, rel, f"{len(b_lines)} lines before the fold, {len(a_lines)} after")
        return
    for i, (bl, al) in enumerate(zip(b_lines, a_lines), start=1):
        if bl != al and masked(bl) != masked(al):
            chk.find(station, f"{rel}:{i}", "the line's words differ from before the fold, beyond its ids and paths")


def frame_of(bpath: Path, brel: str, text: str, station_spec: str) -> tuple[str, str]:
    """(`plan`, `epic` or `station`, the slug of the Spec a plan declares): the readings a bare id of the file may take
    (JUDGMENT F05, F13 and F20 of the fold)."""
    parts = brel.split("/")
    entry = len(parts) >= 3 and parts[-2] == "tickets" and parts[-3].startswith("epic-") and parts[-1].startswith("story-")
    if entry and (parts[-1].endswith("-plan.md") or not bpath.with_name(parts[-1][:-3] + "-plan.md").exists()):
        head = text.split("\n---", 1)[0] if text.startswith("---") else ""
        m = re.search(r"^spec:\s*['\"]?([^'\"\s]+)", head, re.MULTILINE)
        value = m.group(1) if m else ""
        value = Path(value).parent.name if value.endswith("/SPEC.md") else value
        slug = value.removeprefix("spec-")
        return ("station" if slug == station_spec else "plan"), slug
    if len(parts) >= 2 and parts[-2].startswith("epic-") and parts[-1] == f"{parts[-2]}.md":
        return "epic", ""
    return "station", ""


def paired(before: str, after: str, by_index: bool) -> list[tuple[int, str, str]]:
    """(line number after, the line before, the line after): line by line, or where the masked lines match."""
    b_lines, a_lines = before.split("\n"), after.split("\n")
    if by_index:
        return [(i, bl, al) for i, (bl, al) in enumerate(zip(b_lines, a_lines), start=1)] if len(b_lines) == len(a_lines) else []
    sm = difflib.SequenceMatcher(a=[masked(x) for x in b_lines], b=[masked(x) for x in a_lines], autojunk=False)
    out = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal" or (tag == "replace" and i2 - i1 == j2 - j1):
            out += [(j1 + k + 1, b_lines[i1 + k], a_lines[j1 + k]) for k in range(i2 - i1)]
    return out


def bare_readings(chk: Check, station: str, rel: str, frame: str, owner: str | None, before: str, after: str,
                  by_index: bool, prov: dict[tuple[str, int], set[str]], station_prefix: str,
                  declared_prefix: str | None = None, ann: set[tuple[str, int]] | None = None,
                  quals: dict | None = None, prefixes: dict | None = None) -> int:
    """Each bare id the fold changed: the reading it took is one its file permits, recomputed from the archived Specs'
    provenance markers and the map's prefixes. Returns the number read."""
    names = F.spec_names(before)
    ann = ann or set()
    cited = set(named(before, quals or {}, prefixes or {})) if ann and frame in PROVENANCE_FRAMES else set()
    count = 0
    head_end = after.find("\n---", 3) if after.startswith("---") else -1
    skip = after[:head_end].count("\n") + 2 if head_end > 0 else 0  # the frontmatter: covers the repair writes
    for i, bl, al in paired(before, after, by_index):
        if i <= skip or F.DONE_WHEN.match(al):
            continue
        bt, at = F.cite_tokens(bl), F.cite_tokens(al)
        if len(bt) != len(at):
            continue
        for b, a in zip(bt, at):
            if b["kind"] != "bare" or a["kind"] != "prefixed":
                continue
            count += 1
            used, n = f"{a['prefix']}-CAP-{a['n']}", b["n"]
            if owner is not None:
                if used != f"{owner}-CAP-{n}":
                    chk.find(station, f"{rel}:{i}", f"bare CAP-{n} in a file of its own Spec reads {used}, not {owner}-CAP-{n}")
                continue
            run = [t for t in bt if t["kind"] == "bare" and t.get("head", t) is b.get("head", b)] or [b]
            hits = [{(old, tgt) for old in names for tgt in prov.get((old, t["n"]), ())} for t in run]
            mine = {tgt for _old, tgt in hits[next((k for k, t in enumerate(run) if t["start"] == b["start"]), 0)]}
            olds = set.intersection(*({old for old, _t in h} for h in hits)) if all(hits) else set()
            rekey = REKEY.match(bl[b["end"]:]) is not None
            if REMARK.search(bl[: run[0]["start"]]):
                allowed, why = set(), "none: it names the number an absorbed Spec gave a capability"
            elif rekey and (ARROW.search(bl[: run[0]["start"]]) or not any(hits)):
                if declared_prefix is not None:
                    allowed, why = {f"{declared_prefix}-CAP-{n}"}, f"the plan's Spec's ({declared_prefix}-CAP-{n})"
                else:
                    allowed, why = set(), "none: it names the number an absorbed Spec gave it, and its plan names no such Spec"
            elif ARROW.search(bl[: run[0]["start"]]):
                allowed, why = {f"{station_prefix}-CAP-{n}"}, "the station's (an arrow points at it, or no marker reads it)"
            elif not any(hits) and frame in PROVENANCE_FRAMES and any((old, t["n"]) in ann for t in run for old in names):
                # an annotation names the number: that Spec's when the file or the line cites it, none otherwise (F22)
                line_keys = {r[0] for kind, r in keyed(bl, quals or {}, prefixes or {}) if kind != "bare" and r is not None}
                reads = set()
                for t in run:
                    specs = sorted(old for old in names if (old, t["n"]) in ann)
                    row = (quals or {}).get(specs[0]) if len(specs) == 1 else None
                    key = f"{row['spec']}/CAP" if row is not None and row.get("space", "CAP") == "CAP" else None
                    ok = key is not None and (declared_prefix is None or declared_prefix == row["prefix"]) \
                        and not any(k != key and m == str(t["n"]) for k, m in cited) \
                        and ((key, str(t["n"])) in cited or key in line_keys)
                    reads.add(row["prefix"] if ok else None)
                if len(reads) == 1 and None not in reads:
                    allowed, why = {f"{next(iter(reads))}-CAP-{n}"}, "the Spec its annotation names, which the file cites"
                else:
                    allowed, why = set(), "none: an annotation names it, and the file does not back that Spec's number"
            elif not any(hits) and declared_prefix is not None:
                allowed, why = {f"{declared_prefix}-CAP-{n}"}, f"the plan's Spec's ({declared_prefix}-CAP-{n})"
            elif not any(hits):
                allowed, why = {f"{station_prefix}-CAP-{n}"}, "the station's (an arrow points at it, or no marker reads it)"
            elif frame in PROVENANCE_FRAMES and len(mine) == 1 and olds and all(len({t for _o, t in h}) == 1 for h in hits):
                allowed, why = mine, "the absorbed Spec's its marker names"
            else:
                allowed, why = set(), f"none: a marker could read it, and a {frame} file lists it"
            if used not in allowed:
                chk.find(station, f"{rel}:{i}", f"bare CAP-{n} reads {used}; the reading its file permits is {why}")
    return count


# ----------------------------------------------------------------------------------------------------- main checks


def check_map(chk: Check, root: Path, table: list[dict]) -> list[dict]:
    text = (root / F.MAP).read_text(encoding="utf-8")
    for event in yaml.parse(text, Loader=yaml.SafeLoader):
        if getattr(event, "anchor", None):
            chk.find("map", F.MAP, f"an anchor or alias ({event.anchor}) where plain data is required")
        implicit = getattr(event, "implicit", True)
        if getattr(event, "tag", None) and not (implicit[0] if isinstance(implicit, tuple) else implicit):
            chk.find("map", F.MAP, f"a tag ({event.tag}) where plain data is required")
    try:
        F.check_table(table)
    except F.Refusal as exc:
        chk.find("map", "prefixes", str(exc))
    data = yaml.safe_load(text) or {}
    rows = data.get("capabilities") or []
    seen: dict[str, int] = collections.Counter(r.get("id") for r in rows)
    for rid, n in sorted(seen.items()):
        if n > 1:
            chk.find("map", str(rid), f"{n} rows share the id")
    ledger = yaml.safe_load((root / F.LEDGER).read_text(encoding="utf-8")) if (root / F.LEDGER).is_file() else {}
    ledger_ids = {str(r.get("id")) for r in (ledger.get("rows") or ledger.get("capabilities") or [])} if isinstance(ledger, dict) else set()
    for r in rows:
        if not r.get("ledger"):
            chk.find("map", str(r.get("id")), "the row names no capability-ledger row")
        elif ledger_ids and r["ledger"] not in ledger_ids:
            chk.find("map", str(r.get("id")), f"its ledger row {r['ledger']} is not in {F.LEDGER}")
    return rows


def check_initiative(chk: Check, root: Path, broot: Path, station: str, table: list[dict], rows: list[dict],
                     fm, stats: dict) -> None:
    name = f"{F.INITIATIVE_PREFIX}{station}"
    init, binit = root / F.PROGRAM_TICKETS / name, broot / F.PROGRAM_TICKETS / name
    quals, prefixes = F.qualifiers(table), F.by_prefix(table)
    folders = sorted(p.parent.name for p in binit.glob("spec-*/SPEC.md"))
    st: dict = {"specs": folders, "citations": 0}
    stats[station] = st
    if not folders:
        return
    mine = [r for r in rows if r.get("initiative") == name]
    for p in sorted(init.glob("spec-*")):
        if p.is_dir():
            chk.find(station, p.name, "a Spec folder is left in the initiative after the fold")
    # the archive, the map rows and the verified lines
    want: list[tuple[str, int]] = []
    verified = []
    caps_of: dict[str, dict] = {}
    prov: dict[tuple[str, int], set[str]] = collections.defaultdict(set)
    ann: set[tuple[str, int]] = set()
    for folder in folders:
        src = (binit / folder / "SPEC.md").read_bytes()
        arch = init / F.ARCHIVE / "specs" / folder / "SPEC.md"
        if not arch.is_file() or arch.read_bytes() != src:
            chk.find(station, folder, f"{arch.relative_to(root)} does not equal the Spec before the fold byte for byte")
        held = arch.read_text(encoding="utf-8") if arch.is_file() else src.decode("utf-8")
        inv = F.inventory(held, folder.removeprefix("spec-"))
        meta, _b = F.split_fm(fm, held)
        slug = str((fm.load(meta) if meta else {}).get("spec") or folder.removeprefix("spec-"))
        for cap in inv["caps"]:
            row = F.row_of(table, slug, cap["space"])
            want.append((f"{row['prefix']}-CAP-{cap['n']}", cap["n"]))
            verified += [ln for ln in cap["verified"]]
            caps_of[f"{row['prefix']}-CAP-{cap['n']}"] = cap
            for old, m in F.PROVENANCE.findall(cap.get("provenance", "")):
                if old != f"spec-{slug}":
                    prov[(old, int(m))].add(f"{row['prefix']}-CAP-{cap['n']}")
            ann |= {(old, int(m)) for old, m in F.ANNOTATION.findall(cap.get("provenance", "")) if old != f"spec-{slug}"}
    have_ids = [r["id"] for r in mine]
    for rid, _n in want:
        if rid not in have_ids:
            chk.find(station, rid, "the map holds no row for this capability")
    for rid in have_ids:
        if rid not in {w for w, _ in want}:
            chk.find(station, rid, "a map row names no capability the archived Specs held")
    ticket = init / f"{name}.md"
    text = ticket.read_text(encoding="utf-8")
    meta, body = F.split_fm(fm, text)
    req = [ln for ln in F.requirement_lines_any(body)]
    cap_lines = collections.Counter(m.group(1) for ln in req if (m := re.match(r"^- ([A-Z][A-Z0-9]{0,5}-CAP-\d+): ", ln)))
    for rid in have_ids:
        if cap_lines[rid] != 1:
            chk.find(station, rid, f"the ticket holds {cap_lines[rid]} requirement lines for it, not one")
    for ln in req:
        if re.match(r"^- R\d+ \(CAP-\d+\)", ln):
            chk.find(station, ln[:40], "a capability's requirement line keeps its `R<n>` wrapper")
    # each capability's requirement line holds its intent, success and sub-entries word for word
    by_id = {m.group(1): ln[m.end():] for ln in req if (m := re.match(r"^- ([A-Z][A-Z0-9]{0,5}-CAP-\d+): ", ln))}
    for rid, cap in caps_of.items():
        if rid not in by_id:
            continue
        said = req_words(by_id[rid])
        intent, success = cap["fields"].get("intent", ""), cap["fields"].get("success", "")
        # upstream's join (`migrate_v6.py` parse_spec): the intent, its last stop dropped, then ". Success: "
        head = req_words(f"{intent.rstrip('.')}. Success: {success}" if success else intent)
        subs = [w for name in cap["order"] if name not in ("intent", "success") for w in req_words(f"[{name}] {cap['fields'][name]}")]
        if said != head + subs:
            at = next((i for i, (x, y) in enumerate(zip(said, head + subs, strict=False)) if x != y), min(len(said), len(head + subs)))
            part = "a sub-entry's" if at >= len(head) else "its intent or success"
            chk.find(station, rid, f"{part} words on the requirement line differ from the Spec's at word {at}: "
                                   f"{' '.join(said[at:at + 6])!r} for {' '.join((head + subs)[at:at + 6])!r}")
    # the memlog: every line each Spec's memlog (and the initiative's own) held stands after the fold
    after_log = collections.Counter(ln for ln in (text_of(init / F.MEMLOG) or "").split("\n") if ln.strip())
    before_log: collections.Counter = collections.Counter()
    for log in [binit / F.MEMLOG, *(binit / f / F.MEMLOG for f in folders)]:
        if log.is_file():
            log_body = F.split_fm(fm, log.read_text(encoding="utf-8"))[1]
            before_log.update(ln for ln in log_body.split("\n") if ln.strip())
    for ln, n in sorted((before_log - after_log).items()):
        chk.find(station, F.MEMLOG, f"{n} memlog line(s) held before the fold are gone: {ln.strip()[:60]}")
    # the PRD-derived lines
    station_row = F.row_of(table, f"pyforge-{station}")
    bmeta, bbody = F.split_fm(fm, (binit / f"{name}.md").read_text(encoding="utf-8"))
    before_prd = [(m.group("m"), m.group("src")) for ln in F.requirement_lines_any(bbody) if (m := F.REQ_LINE.match(ln)) and m.group("src").startswith("FR-")]
    after_prd = [ln for ln in req if re.search(r"\(FR-", ln) or re.match(r"^- (?:R|[A-Z][A-Z0-9]{0,5}-REQ-)\d+ ", ln)]
    after_prd = [ln for ln in after_prd if not re.match(r"^- [A-Z][A-Z0-9]{0,5}-CAP-", ln)]
    if len(after_prd) != len(before_prd):
        chk.find(station, "REQ", f"{len(before_prd)} PRD-derived lines before the fold, {len(after_prd)} after")
    for (n, src), ln in zip(before_prd, after_prd):
        m = re.match(r"^- (?:(?P<p>[A-Z][A-Z0-9]{0,5})-REQ-|R)(?P<n>\d+)(?: \((?P<src>FR-[^)]*)\))?:", ln)
        if not m or m.group("p") is None:
            chk.find(station, f"R{n}", "a PRD-derived line is left as `R<n>`")
            continue
        if m.group("src") != src:
            chk.find(station, f"{m.group('p')}-REQ-{m.group('n')}", f"the line has lost its `({src})`")
        if m.group("p") != station_row["prefix"]:
            chk.find(station, f"{m.group('p')}-REQ-{m.group('n')}", f"its prefix is not {station_row['prefix']}, the prefix of the Spec named for the PRD's station")
        if m.group("n") != n:
            chk.find(station, f"{m.group('p')}-REQ-{m.group('n')}", f"its number is not {n}, the number the conversion gave it")
    # verified lines, word for word
    have_v = collections.Counter(ln for ln in body.split("\n"))
    missing_v = collections.Counter(verified) - have_v
    for ln, n in missing_v.items():
        chk.find(station, "verified", f"{n} `verified:` line(s) are not under their requirement line word for word: {ln.strip()[:60]}")
    st["verified"] = len(verified)
    # frontmatter mappings
    data = fm.load(meta) if meta else {}
    slugs = []
    for folder in folders:
        smeta, _b = F.split_fm(fm, (binit / folder / "SPEC.md").read_text(encoding="utf-8"))
        sdata = fm.load(smeta) if smeta else {}
        slug = str(sdata.get("spec") or folder.removeprefix("spec-"))
        slugs.append(slug)
        for key in F.KEPT_FRONTMATTER:
            if key in sdata:
                held = data.get(key)
                if not isinstance(held, dict) or slug not in held:
                    chk.find(station, key, f"the ticket's frontmatter holds no `{key}` value for Spec {slug}")
                elif held[slug] != sdata[key]:
                    chk.find(station, key, f"the ticket's `{key}` for Spec {slug} differs from the Spec's")
    # covers: nothing left plain, no placeholder left
    top = init / "tickets" / "tickets.toml"
    epic_rows = tomllib.loads(top.read_text(encoding="utf-8")).get("epic", []) if top.is_file() else []
    for e in epic_rows:
        plain = [c for c in e.get("covers", []) if PLAIN_COVER.match(str(c))]
        if plain:
            chk.find(station, f"epic {e.get('id')}", f"its `[[epic]]` covers are left plain: {', '.join(plain)}")
    for efile in sorted(init.glob("tickets/epic-*/epic-*.md")):
        etext = efile.read_text(encoding="utf-8")
        emeta, ebody = F.split_fm(fm, etext)
        plain = [str(c) for c in ((fm.load(emeta) or {}).get("covers") or []) if PLAIN_COVER.match(str(c))] if emeta else []
        if plain:
            chk.find(station, efile.parent.name, f"its frontmatter covers are left plain: {', '.join(plain)}")
        for m in re.finditer(r"^- ([A-Z][A-Z0-9]{0,5})-REQ-(\d+) \((FR-[^)]*)\):", ebody, re.MULTILINE):
            want_fr = dict(before_prd).get(m.group(2))
            if m.group(1) != station_row["prefix"] or want_fr != m.group(3):
                chk.find(station, efile.parent.name, f"its line {m.group(1)}-REQ-{m.group(2)} ({m.group(3)}) is not the ticket's ({want_fr})")
        if re.search(r"^- R\d+ \(parent R\d+\)", ebody, re.MULTILINE):
            chk.find(station, efile.parent.name, "a placeholder requirement line `R<n> (parent R<m>)` is left")
        entries = efile.parent / "tickets" / "tickets.toml"
        if entries.is_file():
            for ent in tomllib.loads(entries.read_text(encoding="utf-8")).get("entry", []):
                plain = [c for c in ent.get("covers", []) if PLAIN_COVER.match(str(c))]
                if plain:
                    chk.find(station, f"{efile.parent.name} entry {ent.get('id')}", f"its covers are left plain: {', '.join(plain)}")
    # companions: one folder per Spec where several fold, each companion where its row leads
    several = len(folders) > 1
    places: dict[str, str] = {}
    for folder, slug in zip(folders, slugs):
        row = F.row_of(table, slug)
        cf = row.get("companions", ".")
        if several and cf == ".":
            chk.find(station, slug, "several Specs fold here and the table puts this one's companions beside the ticket")
        for comp in sorted(p.name for p in (binit / folder).iterdir() if p.name not in ("SPEC.md", F.MEMLOG)):
            where = comp if cf == "." else f"{cf}/{comp}"
            if where in places:
                chk.find(station, where, f"two companions on one path: {places[where]} and {folder}/{comp}")
            places[where] = f"{folder}/{comp}"
            if not (init / where).exists():
                chk.find(station, where, f"the companion {folder}/{comp} is not where its table row leads")
    # citations, file by file
    path_map: dict[str, str] = {}
    for folder, slug in zip(folders, slugs):
        cf = F.row_of(table, slug).get("companions", ".")
        for p in (binit / folder).iterdir():
            if p.name == "SPEC.md":
                path_map[f"{folder}/SPEC.md"] = f"{name}.md"
            elif p.name == F.MEMLOG:
                path_map[f"{folder}/{F.MEMLOG}"] = F.MEMLOG
            else:
                path_map[f"{folder}/{p.name}"] = p.name if cf == "." else f"{cf}/{p.name}"
    count = 0
    for bpath in sorted(binit.rglob("*")):
        if not bpath.is_file() or bpath.suffix not in (".md", ".toml") or F.ARCHIVE in bpath.relative_to(binit).parts:
            continue
        brel = bpath.relative_to(binit).as_posix()
        arel = path_map.get(brel, brel)
        if arel in (f"{name}.md", F.MEMLOG) or brel.endswith("/SPEC.md"):
            continue
        before_text = bpath.read_bytes().decode("utf-8")
        after_text = text_of(init / arel)
        if after_text is None:
            chk.find(station, f"{name}/{brel}", "the file is gone after the fold")
            continue
        structural = arel == "tickets/tickets.toml" or arel.endswith("/tickets/tickets.toml") or bool(
            re.search(r"(?:^|/)(epic-[^/]+)/\1\.md$", arel))
        if not structural:
            text_kept(chk, station, f"{name}/{arel}", before_text, after_text)
        if "CAP-" not in before_text:
            continue
        count += compare_citations(chk, station, f"{name}/{arel}", before_text, after_text, quals, prefixes)
        top_folder = brel.split("/", 1)[0]
        owner = F.row_of(table, slugs[folders.index(top_folder)])["prefix"] if top_folder in folders else None
        if arel.endswith(".md"):  # a `.toml` file's ids are the covers the repair writes from the requirement lines
            frame, declared = frame_of(bpath, brel, before_text, station_row["spec"])
            declared_row = next((r for r in table if declared and declared != station_row["spec"] and r["spec"] == declared
                                 and r.get("space", "CAP") == "CAP"), None)
            st["bare_read"] = st.get("bare_read", 0) + bare_readings(
                chk, station, f"{name}/{arel}", frame, owner, before_text, after_text, not structural, prov,
                station_row["prefix"], declared_row["prefix"] if declared_row is not None else None, ann, quals, prefixes)
    st["bare_read"] = st.get("bare_read", 0) + bare_readings(
        chk, station, f"{name}/{name}.md", "station", None, (binit / f"{name}.md").read_text(encoding="utf-8"), text,
        False, prov, station_row["prefix"])
    # the ticket: its own citations stand; it names no Spec and number that neither it nor its Specs named
    bt = named((binit / f"{name}.md").read_text(encoding="utf-8"), quals, prefixes)
    bs = sum((named((binit / f / "SPEC.md").read_text(encoding="utf-8"), quals, prefixes) for f in folders), collections.Counter())
    at = named(text, quals, prefixes)
    for key, n in sorted((bt - at).items()):
        chk.find(station, f"{name}.md", f"{n} citation(s) of {key[0]} CAP-{key[1]} the ticket held are gone")
    own = {rid for rid, _n in want}
    for key, n in sorted((at - bt - bs).items()):
        if f"{prefixes_rev(prefixes, key[0])}-CAP-{key[1]}" in own:
            continue  # a bare id of the station's Specs, now written with its prefix
        chk.find(station, f"{name}.md", f"{n} citation(s) of {key[0]} CAP-{key[1]} appear that no source named")
    st["citations"] = count + sum(bt.values())
    # verbatim ids against the map
    unknown = collections.Counter()
    for path in sorted(init.rglob("*")):
        if path.is_file() and path.suffix in (".md", ".toml") and F.ARCHIVE not in path.relative_to(init).parts:
            for m in PREFIXED.finditer(path.read_text(encoding="utf-8")):
                if m.group(2) == "CAP" and m.group(1) in prefixes and not prefixes[m.group(1)].get("folded_by"):
                    if f"{m.group(1)}-CAP-{m.group(3)}" not in {r["id"] for r in rows}:
                        unknown[f"{m.group(1)}-CAP-{m.group(3)}"] += 1
    for rid, n in sorted(unknown.items()):
        chk.find(station, rid, f"{n} id(s) written with a prefix name no capability of the map")
    # trace against the map
    proc = subprocess.run([sys.executable, str(root / TICKETS_PY), "--project-root", str(root), "trace", str(init)],
                          capture_output=True, text=True, check=False)
    try:
        tr = json.loads(proc.stdout)
    except json.JSONDecodeError:
        chk.find(station, "trace", f"tickets.py trace exits {proc.returncode}: {proc.stdout[:200]}{proc.stderr[-200:]}")
        return
    if "error" in tr:
        chk.find(station, "trace", f"tickets.py trace refuses: {tr['error'][:200]}")
        return
    declared = set(tr.get("declared_ids", []))
    expect = set(have_ids) | {f"{station_row['prefix']}-REQ-{n}" for n, _s in before_prd}
    if declared != expect:
        chk.find(station, "trace", f"declares {len(declared)} ids, the map and the PRD lines {len(expect)}: "
                 f"missing {sorted(expect - declared)[:5]}, extra {sorted(declared - expect)[:5]}")
    if tr.get("dangling_covers"):
        chk.find(station, "trace", f"{len(tr['dangling_covers'])} dangling covers: {tr['dangling_covers'][:5]}")
    if tr.get("covers_drift"):
        chk.find(station, "trace", f"{len(tr['covers_drift'])} covers that differ between an epic's two places")
    st["trace"] = {"declared": len(declared), "uncovered": len(tr.get("uncovered_ids", [])),
                   "covered": len(declared) - len(tr.get("uncovered_ids", []))}


def prefixes_rev(prefixes: dict, key: str) -> str:
    for p, r in prefixes.items():
        if f"{r['spec']}/{r.get('space', 'CAP')}" == key:
            return p
    return ""


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--root", default=".")
    parser.add_argument("--before", required=True, help="the tree before the fold: a git revision or a folder")
    parser.add_argument("--station", action="append", choices=(*F.STATIONS, "guild"))
    args = parser.parse_args(argv)
    root = Path(args.root).resolve()
    keep: list = []
    broot = before_root(root, args.before, keep)
    fm = F.load_module(root / F.FRONTMATTER_PY, "bmad_v7_fold_check_frontmatter")
    chk = Check()
    try:
        table = F.load_table(root)
    except F.Refusal as exc:
        chk.find("map", "prefixes", str(exc))
        table = (yaml.safe_load((root / F.MAP).read_text(encoding="utf-8")) or {}).get("prefixes") or []
    rows = check_map(chk, root, table)
    stats: dict = {}
    for station in [s for s in F.INITIATIVES if s in (args.station or F.STATIONS)]:
        check_initiative(chk, root, broot, station, table, rows, fm, stats)
    if "guild" in (args.station or ["guild"]):  # Story 164.10: the four governance Specs, read against their archive
        guild = F.load_module(HERE / "bmad_v7_fold_guild.py", "bmad_v7_fold_guild_for_check")
        stats["guild"] = guild.check(root, args.before, table, rows, fm, F, lambda key, what: chk.find("guild", key, what),
                                     lambda rel, b, a, q, p: compare_citations(chk, "guild", rel, b, a, q, p))
    for line in chk.findings:
        print(line, file=sys.stderr)
    print(json.dumps({"findings": len(chk.findings), "map_rows": len(rows), "stations": stats}, indent=1, sort_keys=True))
    return 1 if chk.findings else 0


if __name__ == "__main__":
    sys.exit(main())
