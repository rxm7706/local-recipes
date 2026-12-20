#!/usr/bin/env python3
"""Fold the four governance Specs into the guild initiative, by the station fold's own steps.

steward Story 164.10 (STEWRD-CAP-194 and STEWRD-CAP-195; operator rulings 2026-12-07 (ah) 'Move into the store
now' and (ai) 'A ninth initiative (Recommended)', 2026-12-11 (bp) 'Readable forms (Recommended)'). Run it after the
station fold of Story 164.4, as `python scripts/bmad_v7_fold.py --root . --station guild`; it is never a second fold:
each Spec goes through `bmad_v7_fold.fold_initiative` (the archive, the seal, the fold one Spec at a time, the id
repair, the companion move, the memlog append) with the hooks below. Its steps:

1. count: each `docs/governance/spec-<slug>/` folder, which the prefix table of `docs/foundry/capability-id-map.yaml`
   must name (`folded_by: steward:164.10`), and the capabilities its `SPEC.md` holds: every `- **CAP-<n>` line under a
   heading that begins `## Capabilities` (`held`); a folder the table does not name is refused, so no folder is
   removed that was not counted;
2. stage: the store, upstream's scripts, the map and every `sources` target are copied to a scratch root, and each
   Spec folder into the guild initiative there; the repository is not written until step 6;
3. prepare (the hooks of `fold_initiative`): the capability lines in the form the fold reads (`inventory`), the
   heading `## Capabilities` (`HEADING`), the file name the fold reads, and each `sources` path written from the
   repository root so it still names its file from the initiative (`prepare`);
4. guard: upstream's own parser (`migrate_v6.parse_spec`) reads each prepared Spec; fewer capabilities than the Spec
   holds, other numbers, or a capability line it cannot parse is a refusal naming the Spec (`guard`); after each fold
   the ticket must hold one requirement line for each capability folded so far (`fold_initiative`'s own check);
5. carry: what the fold drops (the title, the text before the first section, each frontmatter key with its comment
   lines, a dated capabilities heading, each section upstream has no name for) is appended to the guild's
   `.memlog.md`, one `(note)` line each, word for word (`carry`); the handles and markers go to the map's rows;
6. apply: the counts are taken again on the scratch root (`verify`); then each changed store file and the map are
   written into the repository and each counted `docs/governance/spec-*` folder is removed (`apply`). A refusal at
   any step leaves the repository as it was.

Every rule upstream's guide does not state is tagged `JUDGMENT G<nn>` and listed in
`docs/governance/bmad-v7-conversion-judgments.toml` (`[[guild_judgment]]`). Like the station fold, it holds the
store's path constants itself (a named exemption of marshal's guard on `program-pyforge` and `initiative-pyforge-`).
"""

from __future__ import annotations

import collections
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from types import ModuleType

GUILD = "guild"
INIT_NAME = "initiative-pyforge-guild"
GOVERNANCE = "docs/governance"
FOLDED_BY = "steward:164.10"
# JUDGMENT G01: the Specs fold in the rehearsal's order, the Charter first and the chain standard last. Any order gives
# the 30 lines (measured on all four orders tried); the order fixes the order of the requirement lines and memlog.
GUILD_ORDER = (
    "spec-pyforge-charter",
    "spec-coverage-gate-independence",
    "spec-feature-flag-governance",
    "spec-one-chain-per-station",
)
# JUDGMENT G02: a capabilities heading is prepared when it reads `## Capabilities` or `## Capabilities — chosen
# <date>` (the date is carried to the memlog); a heading that begins `Capabilities` in any other form is not, so the
# guard refuses that Spec rather than fold it with fewer capabilities than it holds.
HEADING = re.compile(r"^Capabilities(?: — chosen (?P<date>\d{4}-\d{2}-\d{2}))?$")
# JUDGMENT G09: the capabilities a Spec holds are its `- **CAP-<n>` lines (or `- **<word>:CAP-<n>`) under any heading
# that begins `## Capabilities`, counted without the preparation; the guard holds the fold to that count.
HELD = re.compile(r"^- \*\*(?:[a-z]+:)?CAP-(\d+)(?!\d)")
CAP_HEAD = re.compile(r"^- \*\*CAP-(?P<n>\d+)(?P<inbold>(?:[^*]|\*(?!\*))*?)\*\*(?P<rest>.*)$")
FIELD = re.compile(r"^\s+- (?P<m>\*{1,2})(?P<name>[A-Za-z][\w -]*?):(?P=m)\s?(?P<text>.*)$")
NESTED = re.compile(r"^\s+(?:[-*+]|\d+[.)])\s+")
INLINE = re.compile(r"\*(Intent|Success):\*\s*")
# A status marker of CHAIN-STANDARD § 4 written before a capability's text: it goes to the map, as the station
# fold's markers do.
MARKER = re.compile(r"^\*(?P<marker>\((?:shipped|ready|retired) \d{4}-\d{2}-\d{2}(?:[^()]|\([^()]*\))*\))\*$")
# The sections upstream's fold carries (`migrate_v6.parse_spec`); the others are carried here.
CARRIED_BY_THE_FOLD = ("why", "success signal", "constraints", "non-goals", "assumptions")
JOIN = " ⏎ "  # the lines of one carried item, in one memlog line
# JUDGMENT G03: a bare `CAP-n` right after a word that names another Spec (`doctor CAP-92`, `vocabulary CAP-6`) is
# that Spec's: a station's takes its prefix after the word, a Spec outside the table stays as written and is listed.
OTHER_SPEC_WORD = re.compile(
    r"(?<![A-Za-z0-9_-])(?P<w>vocabulary(?:-one-name-one-job)?|atlas|doctor|herald|marshal|mason|scribe|steward|warden)"
    r"`?\s+[`(]*$"
)
WRAPPED = re.compile(r"^\s*[`*(\[]*$")  # nothing before the token on its line but indentation and opening marks
ITS = re.compile(r"(?<![A-Za-z])its\s+[`(]*$")


# ----------------------------------------------------------------------------------------------------- reading a Spec


def held_caps(text: str) -> list[int]:
    """The capabilities a Spec holds as written: every `- **CAP-<n>` line under a heading that begins
    `## Capabilities`, read without the preparation (the count the guard holds the fold to)."""
    out: list[int] = []
    section, fence = "", False
    for line in text.split("\n"):
        if line.lstrip().startswith(("```", "~~~")):
            fence = not fence
        if fence:
            continue
        if line.startswith("## "):
            section = line[3:].strip()
            continue
        m = HELD.match(line)
        if m and section.startswith("Capabilities"):
            out.append(int(m.group(1)))
    return out


def body_sections(body: str) -> tuple[list[str], list[tuple[str, list[str]]]]:
    """(the lines before the first `## `, [(heading, its lines)])."""
    head: list[str] = []
    sections: list[tuple[str, list[str]]] = []
    fence = False
    for line in body.split("\n"):
        if line.lstrip().startswith(("```", "~~~")):
            fence = not fence
        if not fence and line.startswith("## "):
            sections.append((line[3:].strip(), []))
        elif sections:
            sections[-1][1].append(line)
        else:
            head.append(line)
    return head, sections


def trimmed(lines: list[str]) -> list[str]:
    start, end = 0, len(lines)
    while start < end and not lines[start].strip():
        start += 1
    while end > start and not lines[end - 1].strip():
        end -= 1
    return lines[start:end]


def capability(n: int, inbold: str, rest: str, raw: list[str]) -> dict:
    """One capability as the station fold's `canonical_line` reads it: the handle, a § 4 marker, and the intent and
    success texts word for word (field labels and list markers aside), a remark before the intent kept at its head."""
    handle = re.sub(r"^\s*[—–-]\s*", "", inbold).strip()
    parts: dict[str, list[str]] = {"pre": [rest.strip()] if rest.strip() else []}
    order: list[str] = []
    seg = "pre"
    for line in raw:
        if not line.strip():
            continue
        m = FIELD.match(line)
        if m:
            seg = m.group("name").lower()
            parts.setdefault(seg, [])
            if seg not in order:
                order.append(seg)
            if m.group("text").strip():
                parts[seg].append(m.group("text").strip())
            continue
        # JUDGMENT G10: a list inside a capability's field is read as its words: each item's marker goes and the
        # lines join with one space, as the station fold joins a field's continuation lines.
        text = NESTED.sub("", line, count=1).strip() if NESTED.match(line) else line.strip()
        parts.setdefault(seg, []).append(text)
    fields = {name: " ".join(parts[name]).strip() for name in order}
    pre = " ".join(parts["pre"]).strip()
    if "intent" not in fields and INLINE.search(pre):
        # JUDGMENT G04: the Charter writes `*Intent:*` and `*Success:*` inside the capability's paragraph; the text
        # between the labels is the intent and the text after `*Success:*` the success, every word kept.
        chunks = INLINE.split(pre)
        pre = chunks[0].strip()
        for label, text in zip(chunks[1::2], chunks[2::2], strict=True):
            name = label.lower()
            fields[name] = (fields.get(name, "") + " " + text.strip()).strip()
            if name not in order:
                order.append(name)
    marker = ""
    # JUDGMENT G11: a § 4 status marker written before the text (`*(shipped 2026-09-27; …)*`) goes to the map row's
    # `marker`, as the station fold's markers do.
    if (mk := MARKER.match(pre)) is not None:
        marker, pre = mk.group("marker"), ""
    if pre:
        # JUDGMENT G05: a remark written before the intent (`*(Absorbed 2026-08-08.)*`, `*(amended 2026-10-26: …)*`)
        # stays on the requirement line at the head of the intent text.
        fields["intent"] = f"{pre} {fields.get('intent', '')}".strip()
        if "intent" not in order:
            order.insert(0, "intent")
    order = [name for name in ("intent", "success") if name in fields] + [
        name for name in order if name not in ("intent", "success")
    ]
    return {
        "space": "CAP",
        "n": n,
        "handle": handle,
        "marker": marker,
        "provenance": "",
        "fields": fields,
        "order": order,
        "verified": [],
    }


def inventory(text: str, slug: str) -> dict:
    """A governance Spec's capabilities, read only under a heading `HEADING` accepts (the station fold's `inventory`
    contract: `slug`, `caps`, `lost`)."""
    caps: list[dict] = []
    lost: list[str] = []
    section, fence = "", False
    cur: tuple[int, str, str, list[str]] | None = None

    def close() -> None:
        if cur is not None:
            caps.append(capability(*cur))

    for line in text.split("\n"):
        if line.lstrip().startswith(("```", "~~~")):
            fence = not fence
        if not fence and line.startswith("## "):
            close()
            cur, section = None, line[3:].strip()
            continue
        if not HEADING.match(section):
            continue
        m = CAP_HEAD.match(line) if not fence else None
        if m:
            close()
            cur = (int(m.group("n")), m.group("inbold"), m.group("rest"), [])
            continue
        if cur is None:
            if line.strip():
                lost.append(line)
            continue
        cur[3].append(line)
    close()
    return {"slug": slug, "caps": caps, "lost": lost}


def frontmatter_keys(meta: str) -> list[tuple[str, list[str]]]:
    """Each top-level key of a frontmatter with every line it holds (its comment lines among them), in order."""
    out: list[tuple[str, list[str]]] = []
    for line in meta.split("\n"):
        m = re.match(r"^([A-Za-z_][\w-]*):", line)
        if m:
            out.append((m.group(1), [line]))
        elif out:
            out[-1][1].append(line)
    return [(key, trimmed(lines)) for key, lines in out]


def dropped(text: str, fm: ModuleType) -> list[tuple[str, list[str]]]:
    """What the fold drops from one Spec, as (name, lines): the title, the text before the first section, each
    frontmatter key, a capabilities heading that is not exactly `## Capabilities`, each section the fold has no
    name for, and any line of the capabilities section that is no capability's."""
    meta, body = text, ""
    try:
        meta, body = fm.split(text)
    except ValueError:
        meta, body = "", text
    head, sections = body_sections(body)
    out: list[tuple[str, list[str]]] = []
    title = next((line for line in head if line.startswith("# ")), None)
    if title is not None:
        out.append(("title", [title]))
    pre = trimmed([line for line in head if line is not title])
    if pre:
        out.append(("text before the first section", pre))
    out += [(f"frontmatter {key}", lines) for key, lines in frontmatter_keys(meta)]
    for name, lines in sections:
        if name.startswith("Capabilities"):
            if name != "Capabilities":
                out.append(("capabilities heading", [f"## {name}"]))
            continue
        if name.lower() not in CARRIED_BY_THE_FOLD:
            out.append((f"section {name}", trimmed(lines)))
    return out


# ----------------------------------------------------------------------------------------------------- the hooks


class Prep:
    """The hooks `bmad_v7_fold.fold_initiative` takes for the guild: the order, the inventory, the context that reads
    a bare id after another Spec's word, and the text the fold reads (its `sources` and the guard)."""

    def __init__(self, F: ModuleType, root: Path, held: dict[str, list[int]]):
        self.F = F
        self.root = root  # the repository (the `sources` are read from each Spec's folder there)
        self.held = held
        self.order = GUILD_ORDER
        self.inventory = inventory
        self.context = guild_context(F, previous_lines(root, list(held)))

    def text(self, folder: str, meta: str | None, body: str, fm: ModuleType, mig: ModuleType) -> str:
        """The Spec as the fold reads it: each `sources` path as the repository root names it (read from the Spec's
        folder under `docs/governance/`), then the guard: upstream's own parser must read the capabilities the Spec
        holds, no fewer and no other, and no line it cannot parse."""
        if meta is not None:
            items = (fm.load(meta) or {}).get("sources") or []
            if items:
                meta = fm.set_fields(meta, {"sources": [source_path(self.F, self.root, folder, str(item)) for item in items]})
        text = (f"---\n{meta}---\n" if meta is not None else "") + body
        spec = mig.parse_spec(text)
        reads, held = sorted(spec["capabilities"]), sorted(self.held[folder])
        if spec["unparsed_capabilities"] or spec.get("duplicate_capabilities") or reads != held:
            why = f" (a line it cannot parse: {spec['unparsed_capabilities'][:80]!r})" if spec["unparsed_capabilities"] else ""
            raise self.F.Refusal(f"{GUILD} {folder}: the fold would read {len(reads)} capabilities, the Spec holds {len(held)}{why}")
        return text


def source_path(F: ModuleType, root: Path, folder: str, item: str) -> str:
    # JUDGMENT G06: a `sources` path is written from the repository root, so upstream's fold finds its file from the
    # initiative and keeps it; a path that names no file in the repository is a refusal.
    target = (root / GOVERNANCE / folder / item).resolve()
    if not target.is_file() or not target.is_relative_to(root.resolve()):
        raise F.Refusal(f"{GUILD} {folder}: its source {item} names no file in the repository")
    return target.relative_to(root.resolve()).as_posix()


def previous_lines(root: Path, folders: list[str]) -> dict[tuple[str, str], set[str]]:
    """(the file as the fold names it, a line) -> each line written before it, for every text file of each Spec folder."""
    out: dict[tuple[str, str], set[str]] = {}
    for folder in folders:
        base = root / GOVERNANCE / folder
        for path in sorted(base.rglob("*")):
            if not path.is_file() or path.name.startswith(".") or path.suffix not in (".md", ".toml"):
                continue
            rel = f"{INIT_NAME}/{folder}/{path.relative_to(base).as_posix()}"
            lines = path.read_text(encoding="utf-8").split("\n")
            for before, line in zip(lines, lines[1:], strict=False):
                out.setdefault((rel, line), set()).add(before)
    return out


def guild_context(F: ModuleType, previous: dict[tuple[str, str], set[str]] | None = None) -> type:
    previous = previous or {}

    class GuildContext(F.Context):  # type: ignore[name-defined,misc]
        def final(self, tok: dict, line: str, file_rel: str, owner: str | None, names: set[str], form: str) -> str:
            text = line[tok["start"] : tok["end"]]
            if tok["kind"] != "bare" or form != "prefix":
                return str(super().final(tok, line, file_rel, owner, names, form))
            head = line[: tok["start"]]
            before = previous.get((file_rel, line), set())
            if WRAPPED.match(head) and len(before) == 1:
                # JUDGMENT G07: a token that starts a wrapped line reads the line before it, as though the two were
                # one: `spec-pyforge-testing-charter` at a line's end qualifies the `CAP-4` that starts the next.
                head = next(iter(before)).rstrip() + " " + head
                qm = F.QUAL_SPEC.search(head)
                if qm is not None and not re.match(r"spec-\d", qm.group(1)):
                    joined = head + line[tok["start"] :]
                    qualified = dict(tok, start=len(head), end=len(head) + len(text), kind="qualified", qual=qm.group(1))
                    key = F.resolve(qualified, self.quals, self.prefixes)
                    if key is None or key[0].startswith("?"):
                        self.unplaced.append((file_rel, tok["n"], f"`{qm.group(1)}` names a Spec outside the table"))
                        return text
                    return str(super().final(qualified, joined, file_rel, owner, names, form))
            if ITS.search(head):
                # JUDGMENT G08: `its CAP-n` names the capability of a Spec the sentence named before; which one is not
                # read from the words, so the token stays as written and is listed.
                self.unplaced.append((file_rel, tok["n"], "`its` names a Spec the sentence named before"))
                return text
            m = OTHER_SPEC_WORD.search(head)
            if m is not None:
                row = self.quals.get(f"pyforge-{m.group('w')}")
                if row is not None and tok["n"] in self.index.get(f"{row['spec']}/CAP", set()):
                    return f"{row['prefix']}-{text}"
                self.unplaced.append((file_rel, tok["n"], f"`{m.group('w')}` names a Spec outside the table"))
                return text
            return str(super().final(tok, line, file_rel, owner, names, form))

    return GuildContext


# ----------------------------------------------------------------------------------------------------- stage, fold, apply


def governance_folders(root: Path) -> list[str]:
    base = root / GOVERNANCE
    return sorted(p.name for p in base.glob("spec-*") if p.is_dir()) if base.is_dir() else []


def count(root: Path, table: list[dict], fm: ModuleType, F: ModuleType) -> tuple[list[str], dict[str, list[int]]]:
    folders = governance_folders(root)
    mine = {f"spec-{r['spec']}" for r in table if r.get("folded_by") == FOLDED_BY}
    held: dict[str, list[int]] = {}
    for folder in folders:
        if folder not in mine or folder not in GUILD_ORDER:
            raise F.Refusal(f"{GUILD} {folder}: {GOVERNANCE}/{folder} is no Spec the prefix table folds here; nothing is removed")
        spec_md = root / GOVERNANCE / folder / "SPEC.md"
        if not spec_md.is_file():
            raise F.Refusal(f"{GUILD} {folder}: {GOVERNANCE}/{folder} holds no SPEC.md; nothing is removed")
        text = F.read(spec_md)
        numbers = held_caps(text)
        if not numbers or len(set(numbers)) != len(numbers):
            raise F.Refusal(f"{GUILD} {folder}: the Spec holds {len(numbers)} capability lines, {len(set(numbers))} numbers")
        if JOIN.strip() in text:
            raise F.Refusal(f"{GUILD} {folder}: the Spec holds `{JOIN.strip()}`, the carry's line separator")
        held[folder] = numbers
    return folders, held


def stage(root: Path, scratch: Path, folders: list[str], fm: ModuleType, F: ModuleType) -> None:
    """The scratch root: the store, upstream's scripts, the map, each `sources` target, and each Spec folder inside
    the guild initiative."""
    shutil.copytree(root / F.PROGRAM, scratch / F.PROGRAM, symlinks=True)
    for rel in (Path(F.FRONTMATTER_PY).parent, Path(F.SKILL_DIR)):
        shutil.copytree(root / rel, scratch / rel, symlinks=True, ignore=shutil.ignore_patterns("__pycache__"))
    (scratch / F.MAP).parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(root / F.MAP, scratch / F.MAP)
    init = scratch / F.PROGRAM_TICKETS / INIT_NAME
    for folder in folders:
        src = root / GOVERNANCE / folder
        meta, _body = F.split_fm(fm, F.read(src / "SPEC.md"))
        for item in ((fm.load(meta) or {}).get("sources") or []) if meta is not None else []:
            rel = source_path(F, root, folder, str(item))
            (scratch / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(root / rel, scratch / rel)
        shutil.copytree(src, init / folder, symlinks=True)


def write_homes(root: Path, scratch: Path, folders: list[str], rec: dict, F: ModuleType) -> None:
    """Where each file of the four folders lives after the fold, as the conversion's homes files say it."""
    lines = ["# v6 path (relative to the repository root)\tits home (relative to the initiative)"]
    for folder in folders:
        src = root / GOVERNANCE / folder
        moved = {Path(c).name: c for c in rec["companions"].get(folder, [])}
        for path in sorted(p for p in src.rglob("*") if p.is_file()):
            rel = path.relative_to(src).as_posix()
            home = {"SPEC.md": f"{F.ARCHIVE}/specs/{folder}/SPEC.md", F.MEMLOG: F.MEMLOG}.get(rel, moved.get(rel, rel))
            lines.append(f"{GOVERNANCE}/{folder}/{rel}\t{home}")
    F.write(scratch / F.RECORD_DIR / f"homes-pyforge-{GUILD}.tsv", "\n".join(lines) + "\n")


def carry(init: Path, folders: list[str], raw: dict[str, str], fm: ModuleType, F: ModuleType) -> dict[str, int]:
    """What the fold drops, appended to the guild's memlog as `(note)` lines, word for word."""
    # JUDGMENT G12: what the fold drops (the title, the text before the first section, each frontmatter key with its
    # comment lines, a dated capabilities heading, each section the fold has no name for) is one `(note)` line each in
    # the guild's memlog, the item's lines joined by ` ⏎ `; the archive copy keeps the Spec byte for byte.
    lines: list[str] = []
    counts: dict[str, int] = {}
    for folder in folders:
        items = dropped(raw[folder], fm)
        inv = inventory(raw[folder], folder.removeprefix("spec-"))
        if inv["lost"]:
            items.append(("capabilities text", inv["lost"]))
        counts[folder] = len(items)
        lines.append(
            f"- (event) steward Story 164.10 carried what the fold drops from {GOVERNANCE}/{folder}/SPEC.md (archived "
            f"byte for byte at {F.ARCHIVE}/specs/{folder}/SPEC.md): {len(items)} items, each below, its lines joined "
            f"by `{JOIN.strip()}`; the capability handles and markers are rows of {F.MAP}."
        )
        lines += [f"- (note) {name}, from {folder}: {JOIN.join(item)}" for name, item in items]
    memlog = init / F.MEMLOG
    text = F.read(memlog) if memlog.is_file() else ""
    F.write(memlog, text + ("" if not text or text.endswith("\n") else "\n") + "\n".join(lines) + "\n")
    return counts


def verify(scratch: Path, folders: list[str], held: dict[str, list[int]], raw: dict[str, str], rows: list[dict],
           table: list[dict], fm: ModuleType, F: ModuleType) -> None:
    init = scratch / F.PROGRAM_TICKETS / INIT_NAME
    if [p.name for p in init.glob("spec-*")]:
        raise F.Refusal(f"{GUILD}: a Spec folder is left in the initiative after the fold")
    meta, body = F.split_fm(fm, F.read(init / f"{INIT_NAME}.md"))
    req = F.requirement_lines_any(body)
    want = [f"{F.row_of(table, f.removeprefix('spec-'))['prefix']}-CAP-{n}" for f in folders for n in held[f]]
    got = [m.group(1) for ln in req if (m := re.match(r"^- ([A-Z][A-Z0-9]{0,5}-CAP-\d+): ", ln))]
    if sorted(got) != sorted(want) or len(req) != len(want):
        raise F.Refusal(f"{GUILD}: the ticket holds {len(req)} requirement lines ({len(got)} prefixed), not {len(want)}")
    if sorted(r["id"] for r in rows) != sorted(want):
        raise F.Refusal(f"{GUILD}: the map rows are not one per capability held")
    for folder in folders:
        arch = init / F.ARCHIVE / "specs" / folder / "SPEC.md"
        if not arch.is_file() or F.read(arch) != raw[folder]:
            raise F.Refusal(f"{GUILD} {folder}: its archive copy does not equal the Spec byte for byte")
    for item in (fm.load(meta) or {}).get("sources") or []:
        if not (scratch / str(item)).is_file():
            raise F.Refusal(f"{GUILD}: the ticket's source {item} names no file")


def store_changes(root: Path, scratch: Path, F: ModuleType) -> tuple[dict[str, bytes], list[str]]:
    """The files the fold wrote under the store (relative path -> bytes) and the ones it removed."""
    # JUDGMENT G13: the fold runs on a scratch copy and writes back only files of the guild initiative, the fold
    # record and the map; a change anywhere else in the store is a refusal, and a refusal writes nothing.
    def files(base: Path) -> dict[str, Path]:
        return {p.relative_to(base).as_posix(): p for p in base.rglob("*") if p.is_file() or p.is_symlink()}

    before, after = files(root / F.PROGRAM), files(scratch / F.PROGRAM)
    written = {rel: p.read_bytes() for rel, p in sorted(after.items())
               if "__pycache__" not in rel and (rel not in before or before[rel].read_bytes() != p.read_bytes())}
    removed = sorted(rel for rel in before if rel not in after)
    allowed = (f"tickets/{INIT_NAME}/", Path(F.RECORD_DIR).relative_to(F.PROGRAM).as_posix() + "/")
    stray = [rel for rel in [*written, *removed] if not rel.startswith(allowed)]
    if stray:
        raise F.Refusal(f"{GUILD}: the fold would change {len(stray)} store files outside the guild initiative: {stray[:3]}")
    return written, removed


def apply(root: Path, scratch: Path, folders: list[str], F: ModuleType) -> list[str]:
    written, removed = store_changes(root, scratch, F)
    map_bytes = (scratch / F.MAP).read_bytes()
    for rel, data in written.items():
        path = root / F.PROGRAM / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    for rel in removed:
        (root / F.PROGRAM / rel).unlink()
    (root / F.MAP).write_bytes(map_bytes)
    for folder in folders:
        shutil.rmtree(root / GOVERNANCE / folder)
    return sorted([*(f"{F.PROGRAM}/{r}" for r in written), F.MAP])


def write_record(scratch: Path, rec: dict, counts: dict[str, int], F: ModuleType) -> None:
    path = scratch / F.RECORD_DIR / "fold-v6-v7.md"
    text = F.read(path) if path.is_file() else ""
    text = re.sub(r"\n## guild\n.*\Z", "\n", text, flags=re.DOTALL).rstrip("\n") + "\n"
    lines = ["", f"## {GUILD}", "", "Folded by `scripts/bmad_v7_fold.py --station guild` (steward Story 164.10), from `docs/governance/`.",
             "", f"- Specs folded, in order: {', '.join(rec['specs'])}.",
             f"- Requirement lines after each fold: {', '.join(str(n) for n in rec['requirements_after'])}.",
             f"- Capabilities: {len(rec['rows'])}; `verified:` lines carried: {rec['verified']}."]
    for folder in rec["specs"]:
        comps = rec["companions"].get(folder, [])
        lines.append(f"- Companions of {folder}: " + (", ".join(f"`{c}`" for c in comps) or "none") + ".")
        lines.append(f"- Carried to the memlog from {folder}: {counts[folder]} items.")
    lines.append(f"- Bare `CAP-n` tokens left as written ({len(rec['unplaced'])}):")
    lines += [f"  - `{f}` CAP-{n}: {why}" for f, n, why in rec["unplaced"]]
    F.write(path, (text if text.strip() else "") + "\n".join(lines) + "\n")


def run(root: Path, form: str, F: ModuleType) -> dict:
    """Fold the governance Specs into the guild initiative (`F` is `bmad_v7_fold`, the module that calls this one)."""
    fm = F.load_module(root / F.FRONTMATTER_PY, "bmad_v7_fold_guild_frontmatter")
    table = F.load_table(root)
    folders, held = count(root, table, fm, F)
    if not folders:
        return {"folded": [], "note": "nothing to fold"}
    init = root / F.PROGRAM_TICKETS / INIT_NAME
    if not (init / f"{INIT_NAME}.md").is_file():
        raise F.Refusal(f"{GUILD}: {INIT_NAME}/{INIT_NAME}.md is missing")
    if list(init.glob("spec-*")):
        raise F.Refusal(f"{GUILD}: a Spec folder already sits in {INIT_NAME}; a fold was interrupted")
    raw = {folder: F.read(root / GOVERNANCE / folder / "SPEC.md") for folder in folders}
    scratch = Path(tempfile.mkdtemp(prefix="bmad-v7-guild-"))
    try:
        stage(root, scratch, folders, fm, F)
        sys.path.insert(0, str((scratch / F.MIGRATE_PY).parent))
        sys.dont_write_bytecode = True
        mig = F.load_module(scratch / F.MIGRATE_PY, "bmad_v7_fold_guild_upstream")
        record: dict = {}
        index = F.defined_index(scratch, table, fm)
        prep = Prep(F, root, held)
        rec = F.fold_initiative(scratch, GUILD, table, fm, mig, form, record, index, prep=prep)
        if not rec:
            raise F.Refusal(f"{GUILD}: the fold folded no Spec of {', '.join(folders)}")
        sinit = scratch / F.PROGRAM_TICKETS / INIT_NAME
        counts = carry(sinit, [f for f in GUILD_ORDER if f in folders], raw, fm, F)
        verify(scratch, folders, held, raw, rec["rows"], table, fm, F)
        if form == "prefix":
            data = F.yaml.safe_load(F.read(scratch / F.MAP)) or {}
            existing = [r for r in (data.get("capabilities") or []) if r.get("initiative") != INIT_NAME]
            F.write_map(scratch, existing + rec["rows"])
            write_record(scratch, rec, counts, F)
            write_homes(root, scratch, folders, rec, F)
        changed = apply(root, scratch, folders, F)
    finally:
        shutil.rmtree(scratch, ignore_errors=True)
    return {"folded": [GUILD], "specs": rec["specs"], "capabilities": len(rec["rows"]),
            "requirements_after": rec["requirements_after"], "carried": counts, "unplaced": len(rec["unplaced"]),
            "removed": [f"{GOVERNANCE}/{f}" for f in folders], "written": len(changed)}


# ----------------------------------------------------------------------------------------------------- the check


LABELS = re.compile(r"\*{1,2}(?:intent|success|Intent|Success):\*{1,2}|\bSuccess:")
MARKUP = re.compile(r"(?m)^\s*(?:[-*+]|\d+[.)])\s+")


def words(text: str) -> list[str]:
    """A text's words, its field labels, list markers and the ids' prefixes aside (the measure of word for word)."""
    text = LABELS.sub(" ", MARKUP.sub(" ", text))
    text = re.sub(r"(?<![A-Za-z0-9_-])[A-Z][A-Z0-9]{0,5}-(CAP-\d+)", r"\1", text).replace("*", "")
    return [w.rstrip(".") for w in text.split() if w.rstrip(".") not in ("", "—", "–")]


def capability_block(text: str, n: int) -> str:
    """The lines of capability `n` as the Spec wrote them, its `- **CAP-<n>` line first."""
    out: list[str] = []
    section, on = "", False
    for line in text.split("\n"):
        if line.startswith("## "):
            section, on = line[3:].strip(), False
            continue
        if not section.startswith("Capabilities"):
            continue
        m = HELD.match(line)
        if m:
            on = int(m.group(1)) == n
        if on:
            out.append(line)
    return "\n".join(out)


def unwrapped(text: str, F: ModuleType) -> str:
    """The text with each line that starts with a capability id joined to the line before it (judgment G07)."""
    out: list[str] = []
    for line in text.split("\n"):
        m = F.CAP.search(line)
        if out and m is not None and WRAPPED.match(line[: m.start()]):
            out[-1] = out[-1].rstrip() + " " + line.lstrip()
        else:
            out.append(line)
    return "\n".join(out)


def named(text: str, quals: dict, prefixes: dict, F: ModuleType) -> collections.Counter:
    """(Spec key, number) -> how often a qualified, prefixed or list-continued citation names it."""
    c: collections.Counter = collections.Counter()
    for line in text.split("\n"):
        for tok in F.cite_tokens(line):
            key = F.resolve(tok, quals, prefixes)
            if tok["kind"] in ("qualified", "prefixed", "continued") and key is not None and not key[0].startswith("?"):
                c[key] += 1
    return c


def before_text(root: Path, before: str, rel: str) -> str | None:
    path = Path(before)
    if path.is_dir():
        target = path / rel
        return target.read_text(encoding="utf-8") if target.is_file() else None
    proc = subprocess.run(["git", "-C", str(root), "show", f"{before}:{rel}"], capture_output=True, check=False)
    return proc.stdout.decode("utf-8") if proc.returncode == 0 else None


def check(root: Path, before: str, table: list[dict], rows: list[dict], fm: ModuleType, F: ModuleType,
          find, compare) -> dict:
    """The guild after the fold, read against the archive copies: no Spec folder left under `docs/governance/`, one
    requirement line and one map row per capability each Spec held, each capability's words, each carried item, the
    kept frontmatter mappings, the companions and their citations, the `sources`, and `tickets.py trace`. `find(key,
    what)` records a finding; `compare` is the check's citation compare. A tree not yet folded has nothing to check."""
    init = root / F.PROGRAM_TICKETS / INIT_NAME
    arch = init / F.ARCHIVE / "specs"
    folders = [f for f in GUILD_ORDER if (arch / f / "SPEC.md").is_file()]
    st: dict = {"specs": folders}
    left = governance_folders(root)
    if not folders:
        st["folded"] = False
        return st
    for folder in left:
        find(folder, f"{GOVERNANCE}/{folder} is left after the fold")
    for folder in GUILD_ORDER:
        if folder not in folders:
            find(folder, f"no archive copy at {F.ARCHIVE}/specs/{folder}/SPEC.md")
    ticket = init / f"{INIT_NAME}.md"
    meta, body = F.split_fm(fm, F.read(ticket))
    data = (fm.load(meta) or {}) if meta else {}
    req = F.requirement_lines_any(body)
    by_id = {m.group(1): ln for ln in req if (m := re.match(r"^- ([A-Z][A-Z0-9]{0,5}-CAP-\d+): ", ln))}
    lines_per = collections.Counter(m.group(1) for ln in req if (m := re.match(r"^- ([A-Z][A-Z0-9]{0,5}-CAP-\d+): ", ln)))
    mine = {r["id"]: r for r in rows if r.get("initiative") == INIT_NAME}
    memlog = F.read(init / F.MEMLOG) if (init / F.MEMLOG).is_file() else ""
    notes = collections.Counter(memlog.split("\n"))
    want: list[str] = []
    st.update({"capabilities": 0, "handles": 0, "titles": 0, "frontmatter_keys": 0, "comment_lines": 0, "sections": 0,
               "carried": 0})
    for folder in folders:
        raw = F.read(arch / folder / "SPEC.md")
        old = before_text(root, before, f"{GOVERNANCE}/{folder}/SPEC.md")
        if old is not None and old != raw:
            find(folder, "its archive copy does not equal the Spec before the fold byte for byte")
        slug = folder.removeprefix("spec-")
        prefix = F.row_of(table, slug)["prefix"]
        inv = {c["n"]: c for c in inventory(raw, slug)["caps"]}
        for n in held_caps(raw):
            rid = f"{prefix}-CAP-{n}"
            want.append(rid)
            st["capabilities"] += 1
            if lines_per[rid] != 1:
                find(rid, f"the ticket holds {lines_per[rid]} requirement lines for it, not one")
                continue
            row = mine.get(rid)
            if row is None:
                find(rid, "the map holds no row for this capability")
                continue
            cap = inv.get(n)
            if cap is None or row["handle"] != cap["handle"] or row["marker"] != cap["marker"]:
                find(rid, "its map row's handle or marker is not the Spec's")
            else:
                st["handles"] += 1
            said = words(row["handle"]) + words(row["marker"]) + words(by_id[rid].split(": ", 1)[1])
            wrote = words(re.sub(r"^- \*\*CAP-\d+", "", capability_block(raw, n)))
            if said != wrote:
                at = next((i for i, (a, b) in enumerate(zip(said, wrote, strict=False)) if a != b), min(len(said), len(wrote)))
                find(rid, f"its words differ from the Spec's at word {at}: {' '.join(said[at:at + 6])!r} for "
                          f"{' '.join(wrote[at:at + 6])!r}")
        items = dropped(raw, fm)
        lost = inventory(raw, slug)["lost"]
        if lost:
            items.append(("capabilities text", lost))
        for name, item in items:
            line = f"- (note) {name}, from {folder}: {JOIN.join(item)}"
            if notes[line] != 1:
                find(folder, f"the memlog holds {notes[line]} `(note)` lines for its {name}, not one")
                continue
            st["carried"] += 1
            st["titles"] += name == "title"
            st["frontmatter_keys"] += name.startswith("frontmatter ")
            st["sections"] += name.startswith("section ")
            if name.startswith("frontmatter "):
                st["comment_lines"] += sum(1 for ln in item if "#" in ln)
        smeta, _b = F.split_fm(fm, raw)
        sdata = (fm.load(smeta) or {}) if smeta else {}
        for key in F.KEPT_FRONTMATTER:
            if key in sdata and (not isinstance(data.get(key), dict) or data[key].get(slug) != sdata[key]):
                find(key, f"the ticket's `{key}` holds no value for Spec {slug}, or another one")
    if sorted(by_id) != sorted(want) or len(req) != len(want):
        find("requirements", f"the ticket holds {len(req)} requirement lines, {len(by_id)} with an id; the Specs held {len(want)}")
    if [rid for rid in by_id if rid in want] != want:
        find("requirements", "the requirement lines are not in the fold's order")
    for rid in sorted(set(mine) - set(want)):
        find(rid, "a map row names no capability the archived Specs held")
    for item in data.get("sources") or []:
        if not (root / str(item)).is_file():
            find("sources", f"the ticket's source {item} names no file")
    st["requirements"] = len(req)
    st["map_rows"] = len(mine)
    # every citation of a Spec's capability the Specs wrote still names that Spec and number after the fold
    quals, prefixes = F.qualifiers(table), F.by_prefix(table)
    markers = "\n".join(r["marker"] for r in mine.values())
    after = named(body + "\n" + memlog + "\n" + markers, quals, prefixes, F)
    cited = sum((named(unwrapped(F.read(arch / f / "SPEC.md"), F), quals, prefixes, F) for f in folders), collections.Counter())
    for key, n in sorted((cited - after).items()):
        find(f"{key[0]} CAP-{key[1]}", f"{n} citation(s) of it in the Specs are gone after the fold")
    st["citations"] = sum(cited.values())
    for folder in folders:
        cf = F.row_of(table, folder.removeprefix("spec-")).get("companions", ".")
        old_dir = Path(before) / GOVERNANCE / folder if Path(before).is_dir() else None
        names = sorted(p.name for p in old_dir.iterdir()) if old_dir is not None and old_dir.is_dir() else None
        if names is None:
            proc = subprocess.run(["git", "-C", str(root), "ls-tree", "--name-only", f"{before}:{GOVERNANCE}/{folder}"],
                                  capture_output=True, text=True, check=False)
            names = proc.stdout.split() if proc.returncode == 0 else []
        for name in names:
            if name in ("SPEC.md", F.MEMLOG):
                continue
            where = init / (name if cf == "." else f"{cf}/{name}")
            if not where.is_file():
                find(f"{folder}/{name}", "the companion is not where its table row leads")
                continue
            old = before_text(root, before, f"{GOVERNANCE}/{folder}/{name}")
            if old is not None:
                st["companion_citations"] = st.get("companion_citations", 0) + compare(f"{INIT_NAME}/{where.relative_to(init).as_posix()}", old, F.read(where), quals, prefixes)
    # trace against the map
    proc = subprocess.run([sys.executable, str(root / "_bmad/method/scripts/tickets.py"), "--project-root", str(root),
                           "trace", str(init)], capture_output=True, text=True, check=False)
    try:
        tr = json.loads(proc.stdout)
    except json.JSONDecodeError:
        find("trace", f"tickets.py trace exits {proc.returncode}: {proc.stdout[:200]}{proc.stderr[-200:]}")
        return st
    declared = set(tr.get("declared_ids", []))
    if declared != set(want):
        find("trace", f"declares {len(declared)} ids, the Specs held {len(want)}")
    st["trace"] = {"declared": len(declared), "uncovered": len(tr.get("uncovered_ids", []))}
    return st


if __name__ == "__main__":  # pragma: no cover - the entry point is bmad_v7_fold.py --station guild
    print("run: python scripts/bmad_v7_fold.py --root . --station guild", file=sys.stderr)
    sys.exit(2)
