#!/usr/bin/env python3
"""Detector: every architecture-decision citation resolves to exactly one spine.

The planning chain's premise is that the spec is the contract, so a citation
into that contract -- `AD-7`, and by extension the spines that define them --
has to name something real and name it unambiguously. This checks both halves,
fleet-wide, over every tracked planning artifact.

WHY THIS EXISTS (measured 2026-09-08, before any of it was fixed):

  * 11,198 bare `AD-n` citations across 935 files in eight projects.
  * ZERO of them are broken -- every one resolves to a defined AD somewhere in
    the fleet. The graph is healthy, and that is precisely why a bulk renumber
    is dangerous: it can only subtract correctness.
  * 172 resolve in a DIFFERENT project than the one citing them (doctor citing
    marshal's AD-22, and so on). Legitimate -- doctor judges marshal -- but
    written bare, so a reader cannot tell locally.
  * steward is the one project with more than one spine (eight), and their AD
    ranges overlap in 1..23, so a bare `AD-5` there is genuinely ambiguous
    between the station spine, Canopy, python-agent-platform and others. The
    spines say so themselves: spec-python-agent-platform's own spine warns
    "Unifying Strategy must not treat these as canopy AD-1..".

FIVE EXTRACTOR BUGS, RECORDED SO THE NEXT READER DOES NOT REPEAT THEM. Each
attempt at `_defined_ads` reported large phantom defects that were entirely
artifacts of an over-specific pattern:

  1. `#{2,4}` missed atlas's satellite ADs, written `##### AD-24` (five).
  2. Requiring an em-dash separator missed herald's `### AD-1: Title`.
  3. Requiring `AD-(\\d+)\\s*[sep]` missed herald's `### AD-11 (was AD-1):`.
  4. Treating warden's spine as malformed: it defines NO ADs at all, using
     named decisions (`### GAP A`) instead -- an absence, not a defect.
  5. Requiring the line to START with `#`/`**` missed python-agent-platform's
     `- **AD-16 — ...`, a definition inside a list item, which made AD-16 look
     like a gap in an otherwise contiguous 1..17. Admitting list items then
     over-matched bold PROSE (`- **AD-7/AD-8 scaled far past...**`), so the two
     forms are now split: a heading is a definition whatever follows the id; a
     bold run must carry the em dash to count as one.

Hence `_AD_DEF` anchors on the heading (or bold run) and the number and assumes
NOTHING about what follows. Verify the detector, not just the artifact.

AFTER THE FOLD (marshal Story 139.19, BMAD v7). The planning chain no longer
lives in `_bmad-output/projects/<project>/planning-artifacts/`. Each station's
Specs folded into its initiative of the planning store, which
`pyforge.core.planning_store` resolves, the guild's among them:

  * a capability is a requirement line of the initiative ticket,
    `- <PREFIX>-CAP-<n>: <text>`, and a line derived from the PRD reads
    `- <PREFIX>-REQ-<n> (FR-<n>): <text>`;
  * the table of prefixes and one row per capability, with the forms a dated
    record cites it by (`spec-x:CAP-n`, `spec-x CAP-n`, `fnd:CAP-12`), are in
    `docs/foundry/capability-id-map.yaml`, read on every run and never copied;
  * a spine is the dated run folder `architecture-<project>-<date>/` of an
    initiative, or `ARCHITECTURE-SPINE.md` in a companion folder the table
    names for one of the initiative's Specs.

A prefixed id (`MARSHL-CAP-12`) resolves directly: its prefix is in the table
and a requirement line defines it. A bare or parenthesised id resolves in its
own initiative, against the requirement lines of every Spec the table gives
that initiative. A qualified citation whose qualifier the table lists resolves
through the map's rows, so a dated record keeps resolving as written. The
guild's prose is read for prefixed and qualified citations only: it holds four
Specs and no spine, so a bare id there names no one Spec.

A few forms a dated record cites belong to no row's `cited_as`: the unifying
strategy's `pap:CAP-7` to `pap:CAP-20` are `UNIFY-CAP-7` to `UNIFY-CAP-20`
(steward's remode table says so), but a form in `cited_as` makes the fold's
`--repair` rewrite the dated records that hold it, and `write_map` regenerates
the rows. They sit in the map's own top-level `dated_forms` key, before
`capabilities:`, which `--repair` ignores and `write_map` keeps with the head.
`--write-dated-forms` derives it from the remode table, never by hand, and
refuses a row whose target has no row or no requirement line. Four forms have no
target at all -- `daf:CAP-2` (closed, not absorbed), `fnr:CAP-6`, a seventh
capability of the regenerate Spec (it defines five) and a fourth of the
capability-ledger Spec (it defines three) -- and, with nine ids no requirement
line defines, are baselined once, each with its file:line and the reason.

A renamed prefix leaves such forms too: a record cites `<old>-CAP-n`, and the naming rules in
`docs/governance/canonical-names.toml` say what `<old>` became. The same step derives those forms.
"""

from __future__ import annotations

import collections
import datetime
import json
import os
import pathlib
import re
import subprocess
import sys
import tomllib

import yaml

DETECTOR = {"scope": "repo"}

ROOT = pathlib.Path(__file__).resolve().parent.parent

# The planning store's one resolver lives in pyforge-core, which imports only the standard library, so it is
# imported by path, as scripts/bmad_drift_check.py does.
_CORE_SRC = ROOT / "src" / "shared" / "packages" / "pyforge-core" / "src"
if str(_CORE_SRC) not in sys.path:
    sys.path.insert(0, str(_CORE_SRC))

from pyforge.core import planning_store

#: The capability id map steward Story 164.4 writes: the table of prefixes and one row per capability.
_ID_MAP_RELPATH = "docs/foundry/capability-id-map.yaml"

#: The ninth initiative: it holds four governance Specs and no spine (see the module docstring).
_GUILD = "guild"

#: The ruling a renamed prefix is derived from: the `[[term]]` row whose ``pattern`` is the old prefix and whose
#: ``use`` is the new one. A record that cites `<old>-CAP-n` keeps its words and still resolves.
_NAMES_RELPATH = "docs/governance/canonical-names.toml"
_PREFIX_TERM = "product-id-prefix"

#: The record `dated_forms` is derived from: steward's remode table, "The Unifying rename", whose rows say each
#: `pap:CAP-n` of the v0 ledger is the unifying strategy's `UNIFY-CAP-n`.
_REMODE_STATION = "steward"
_REMODE_RELPATH = "foundry-capability-ledger/remode-2026-11-10.md"
_REMODE_HEADING = "The Unifying rename"
_REMODE_ROW = re.compile(r"^\| pap:CAP-(\d+) \| pyforge-unifying-strategy:UNIFY-CAP-\1 \|$")
_DATED_FORMS_NOTE = (
    "# `dated_forms`: forms a dated record cites that no row's `cited_as` can carry (a form there makes the fold's",
    "# `--repair` rewrite the dated records that hold it). Derived, never typed, by",
    "# `python scripts/ad_citation_check.py --write-dated-forms` from the remode table's \"The Unifying rename\";",
    "# `--repair` ignores this key and `write_map` keeps it with the rest of the head (marshal Story 139.19).",
    "# A renamed prefix adds `<old>-CAP-n` for each row of the new one, from docs/governance/canonical-names.toml.",
)

#: Known-broken bare citations, recorded 2026-09-08 so the debt is visible and
#: BOUNDED without a false red. A ratchet, not an amnesty: anything new fails.
#:
#: These 151 are pre-existing imprecision, not damage -- a bare `AD-9` in warden
#: that means steward's suite spine. They resolve for a human who knows the
#: chain and for nobody else. Four attribution methods were measured against
#: labeled data before settling for a baseline: per-file keyword 47%, per-
#: citation context 45%, epic->chain 80% with systematic bias, and verbatim
#: title-run 100% precise but covering only 12 of the 151. The rest need
#: reading, so they are recorded rather than guessed at.
_BASELINE_PATH = ROOT / "scripts" / ".ad-citation-baseline.json"
_CAP_BASELINE_PATH = ROOT / "scripts" / ".cap-citation-baseline.json"


def _today() -> str:
    """The date a baseline is stamped with. Was two hard-coded literals
    ("2026-09-08" / "2026-09-10") until 2026-09-14, so every later re-stamp
    still claimed those dates (Story 43.1)."""
    return datetime.date.today().isoformat()

#: Citations to a THIRD-PARTY tool's own documented ADs. These can never
#: resolve against a spine in this fleet, because the tool that defines them
#: has none here -- so counting them as broken is wrong, and baselining them
#: leaves them sitting as debt that no work can ever clear.
#:
#: Deliberately keyed by (path substring, id): narrow enough that it cannot
#: absolve an unrelated citation of the same number elsewhere, and greppable
#: so the exemption is visible from the citing file. An entry must name the
#: owning tool and why the id is external -- an unexplained exemption is
#: indistinguishable from a silenced finding.
_EXTERNAL_AD_CITATIONS: dict[str, dict[str, dict[int, str]]] = {
    # `eval-quality` is a bmad-suite CLI wielded BY steward, not a station of
    # this fleet; its ADs are its own documented contract. AD-21 is its exit
    # code 3 ("failed pre-flight"); AD-33 is its `witness-matched` /
    # `clean-control-false-positive` oracle vocabulary. Both are cited here as
    # that tool's behaviour, never as a claim about a pyforge spine.
    #
    # Keyed by station, then by the file's path inside that station's
    # initiative, matched exactly. A bare "deferred-work-ledger.md" fragment
    # was tried first (2026-09) and matched EVERY station's ledger, so atlas
    # citing the same number would have been silently absolved.
    "steward": {
        "tickets/epic-eval-quality-joins-the-suite-and-the-reviewer-ge/tickets/"
        "story-the-reviewer-is-measured-against-a-planted-defec-plan.md": {
            21: "eval-quality CLI's documented exit code 3 (failed pre-flight)",
        },
        "deferred-work-ledger.md": {
            21: "eval-quality CLI's documented exit code 3, quoted in DW-FU-45-2-2",
        },
    },
}


def _is_external_citation(station: str, rel_in_initiative: str, ad_id: int) -> bool:
    """Is this citation a third-party tool's own AD, not a fleet spine's?"""
    return ad_id in _EXTERNAL_AD_CITATIONS.get(station, {}).get(rel_in_initiative, {})


#: An AD DEFINITION: a markdown heading (any depth) or a bold run, then the id.
#: Optionally inside a list item. Deliberately assumes nothing about the
#: separator or trailing text -- see the five bugs in the module docstring.
_AD_DEF = re.compile(
    r"^(?:"
    r"#{1,6}\s*(?P<hp>[a-z][\w-]*:)?AD-(?P<h>\d+)\b"          # a heading IS a definition
    r"|"
    r"(?:[-*+]\s+)?\*\*(?P<bp>[a-z][\w-]*:)?AD-(?P<b>\d+)\s*[—–]"  # bold form needs the em dash
    r")",
    re.MULTILINE,
)

#: An AD CITATION, unprefixed. The lookbehind rejects `fnd:AD-1` / `pap:AD-1`
#: and hyphenated ids, so a prefixed (already unambiguous) citation is not
#: counted as bare.
_AD_CITE = re.compile(r"(?<![\w:-])AD-(\d+)")

#: A CAP DEFINITION: same heading/bold split as AD; qualified `fnd:CAP-1` is a
#: separate namespace from bare `CAP-1` (mirrors the 2026-09-08 AD fold).
_CAP_DEF = re.compile(
    r"^(?:"
    r"#{1,6}\s*(?P<hp>[a-z][\w-]*:)?CAP-(?P<h>\d+)\b"
    r"|"
    r"(?:[-*+]\s+)?\*\*(?P<bp>[a-z][\w-]*:)?CAP-(?P<b>\d+)\b"
    r")",
    re.MULTILINE,
)

#: An unprefixed CAP citation. The lookbehind rejects `suite:CAP-1` / `fnd:CAP-1`.
_CAP_CITE = re.compile(r"(?<![\w:-])CAP-(\d+)")

#: A spine is the dated run folder `bmad-architecture` writes in an initiative,
#: `architecture-<project>-<date>/<the same name>.md`, or -- when a Spec adopts
#: one as a companion -- `ARCHITECTURE-SPINE.md` in that Spec's companion folder,
#: which the table of prefixes names (steward's pap host spine, carried there
#: 2026-10-27, spec-one-chain-per-station:CAP-11). An undated
#: `architecture-<part>/` folder is a document-project write-up of a part, which
#: defines no decision.
_DATED_RUN = re.compile(r"^architecture-.+-\d{4}-\d{2}-\d{2}$")
_COMPANION_SPINE = "ARCHITECTURE-SPINE.md"

#: A requirement line of an initiative ticket: the definition of a prefixed id.
_REQUIREMENT = re.compile(r"^- (?P<prefix>[A-Z][A-Z0-9]{0,5})-(?P<kind>CAP|REQ)-(?P<n>\d+)\b", re.MULTILINE)

#: A PREFIXED citation, `MARSHL-CAP-12` or `MARSHL-REQ-3`, also after a space
#: qualifier's colon (`pap:PLTFRM-CAP-2`). The lookahead rejects an open
#: question's id, `OQ-CAP-66-1`, which carries a further number.
_PREFIXED_CITE = re.compile(r"(?<![\w-])([A-Z][A-Z0-9]{0,5})-(CAP|REQ)-(\d+)(?![\w]|-\d)")

#: A QUALIFIED capability citation: `spec-x:CAP-n`, `fnd:CAP-12`, and the space
#: form `spec-x CAP-n`, which only a `spec-` qualifier takes.
_CAP_QUALIFIED_CITE = re.compile(r"(?<![\w:-])([a-z][a-z0-9-]*)(:| )CAP-(\d+)\b")


#: Station SOURCE is held to the same rule as planning prose (marshal Story 123.1,
#: operator ruling 2026-11-26): a bare `AD-n` in `src/shared/packages/pyforge-<x>/src`
#: means a decision of that package's HOME project, and a decision of any other
#: spine is written qualified. A package's home is the project of its own name;
#: the two kernel packages have no project, and their Specs (`spec-pyforge-core`,
#: `spec-pyforge-testing-charter`) live in marshal's.
_SOURCE_HOME = {"pyforge-core": "pyforge-marshal", "pyforge-testing-kit": "pyforge-marshal"}

#: The one prefix a citation may be qualified by with a SPACE (`canopy AD-14`), the
#: form AGENTS.md allows beside the colon form, and the only one the tree uses. A
#: closed list of one: a word that merely precedes `AD-n` in a sentence ("the test
#: suite AD-9 ...") must not read as a qualifier.
_SPACE_QUALIFIER = "canopy"
_SPACE_QUALIFIED = re.compile(r"\b" + _SPACE_QUALIFIER + r" $")

#: A QUALIFIED citation: `suite:AD-9`, `pyforge-marshal:AD-24`.
_AD_QUALIFIED_CITE = re.compile(r"(?<![\w:-])([a-z][a-z0-9-]*):AD-(\d+)")


def _bare_source_citations(text: str) -> list[int]:
    """Every bare `AD-n` in a source file: not `spine:AD-n`, and not `canopy AD-n`."""
    return [
        int(m.group(1)) for m in _AD_CITE.finditer(text) if not _SPACE_QUALIFIED.search(text[max(0, m.start() - 8) : m.start()])
    ]


def _qualified_source_citations(text: str) -> list[tuple[str, int]]:
    """Every qualified citation in a source file, as (prefix, id): the colon form and `canopy AD-n`."""
    found = [(m.group(1), int(m.group(2))) for m in _AD_QUALIFIED_CITE.finditer(text)]
    found += [
        (_SPACE_QUALIFIER, int(m.group(1)))
        for m in _AD_CITE.finditer(text)
        if _SPACE_QUALIFIED.search(text[max(0, m.start() - 8) : m.start()])
    ]
    return found


def _read_id_map(root: pathlib.Path) -> dict:
    """The capability id map at ``root``: its table of prefixes and its rows, read on every run."""
    data = yaml.safe_load((root / _ID_MAP_RELPATH).read_text(encoding="utf-8"))
    if not isinstance(data, dict) or not all(isinstance(data.get(key), list) for key in ("prefixes", "capabilities")):
        raise ValueError("it holds no `prefixes` and `capabilities` lists")
    dated = data.get("dated_forms", [])
    if not isinstance(dated, list) or not all(isinstance(e, dict) and e.get("form") and e.get("id") for e in dated):
        raise ValueError("its `dated_forms` is not a list of `form`, `id`, `source` entries")
    return data


def _renamed_prefix_forms(root: pathlib.Path, rows: set[str]) -> list[dict[str, str]]:
    """``<old>-CAP-n`` for each ``<new>-CAP-n`` row of the map, when the naming rules rule a prefix rename.

    No rules file, or no prefix row in it, is no rename. A ``pattern`` that is not a plain prefix is a
    ``ValueError``: nothing can be derived from it."""
    path = root / _NAMES_RELPATH
    if not path.is_file():
        return []
    text = path.read_text(encoding="utf-8")
    term = next((t for t in tomllib.loads(text).get("term", []) if t.get("id") == _PREFIX_TERM), None)
    if term is None:
        return []
    old, new = str(term.get("pattern")), str(term.get("use"))
    if not all(re.fullmatch(r"[A-Z][A-Z0-9]{0,5}", p) for p in (old, new)):
        raise ValueError(f"{_NAMES_RELPATH}: `{_PREFIX_TERM}` must rule one plain prefix to another, not {old!r}")
    line = next(i for i, row in enumerate(text.splitlines(), 1) if row.startswith("pattern") and old in row)
    numbers = sorted(int(found[1]) for row in rows if (found := re.fullmatch(rf"{new}-CAP-(\d+)", row)))
    return [{"form": f"{old}-CAP-{n}", "id": f"{new}-CAP-{n}", "source": f"{_NAMES_RELPATH}:{line}"} for n in numbers]


def derive_dated_forms(root: pathlib.Path) -> list[dict[str, str]]:
    """The forms steward's remode table maps to the unifying strategy's capabilities: ``pap:CAP-n`` is ``UNIFY-CAP-n``.

    A row counts only when the map has a row for its target and the initiative ticket a requirement line for it;
    one that does not is a ``ValueError`` naming it, and nothing is written."""
    folder = planning_store.initiative_dir(root, _REMODE_STATION)
    record = folder / _REMODE_RELPATH
    text = _read(record)
    block = _section_block(text, _REMODE_HEADING)
    if block is None:
        raise ValueError(f"{record.relative_to(root)} has no `## {_REMODE_HEADING}` section")
    rows = {str(row["id"]) for row in _read_id_map(root)["capabilities"]}
    defined = _requirement_ids(_read(folder / f"{folder.name}.md")).get(("UNIFY", "CAP"), set())
    lines = text.splitlines()
    out: list[dict[str, str]] = []
    for i in range(*block):
        found = _REMODE_ROW.match(lines[i])
        if found is None:
            continue
        n, target = int(found.group(1)), f"UNIFY-CAP-{found.group(1)}"
        where = f"{record.relative_to(root).as_posix()}:{i + 1}"
        if target not in rows:
            raise ValueError(f"{where} maps pap:CAP-{n} to {target}, which {_ID_MAP_RELPATH} has no row for")
        if n not in defined:
            raise ValueError(f"{where} maps pap:CAP-{n} to {target}, which no requirement line of {folder.name} defines")
        out.append({"form": f"pap:CAP-{n}", "id": target, "source": where})
    if not out:
        raise ValueError(f"{record.relative_to(root)} holds no `pap:CAP-n` row under `## {_REMODE_HEADING}`")
    return out + _renamed_prefix_forms(root, rows)


def write_dated_forms(root: pathlib.Path, forms: list[dict[str, str]]) -> bool:
    """Write ``forms`` as the map's top-level ``dated_forms`` key, last in the head, before ``capabilities:``; every
    other byte stays. A second write of the same forms changes nothing. True when the map changed."""
    path = root / _ID_MAP_RELPATH
    text = path.read_text(encoding="utf-8")
    head, sep, tail = text.partition("\ncapabilities:")
    if not sep:
        raise ValueError(f"{_ID_MAP_RELPATH} has no `capabilities:` key at the start of a line")
    lines = head.split("\n")
    if "dated_forms:" in lines:  # the key and the comment block directly above it
        end = start = lines.index("dated_forms:")
        while start > 0 and lines[start - 1].startswith("#"):
            start -= 1
        while end + 1 < len(lines) and lines[end + 1].startswith(" "):
            end += 1
        del lines[start : end + 1]
    block = [*_DATED_FORMS_NOTE, "dated_forms:"]
    for entry in forms:
        block += [f"  - form: {json.dumps(entry['form'])}", f"    id: {json.dumps(entry['id'])}",
                  f"    source: {json.dumps(entry['source'])}"]
    new = "\n".join(lines).rstrip("\n") + "\n\n" + "\n".join(block) + "\n" + sep + tail
    if new == text:
        return False
    path.write_text(new, encoding="utf-8")
    return True


def _qualified_ads(spines: list[pathlib.Path]) -> dict[str, set[int]]:
    """Every QUALIFIED definition in the fleet's spines: prefix -> ids (`#### suite:AD-9 — ...`)."""
    out: dict[str, set[int]] = collections.defaultdict(set)
    for sp in spines:
        for m in _AD_DEF.finditer(_read(sp)):
            prefix = m.group("hp") or m.group("bp")
            if prefix:
                out[prefix.rstrip(":")].add(int(m.group("h") or m.group("b")))
    return out


def _read(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def _run_folders(initiative: pathlib.Path) -> list[pathlib.Path]:
    """The initiative's dated `architecture-<project>-<date>/` run folders."""
    return [d for d in sorted(initiative.glob("architecture-*")) if d.is_dir() and _DATED_RUN.match(d.name)]


def _spines(initiative: pathlib.Path, companions: set[str]) -> list[pathlib.Path]:
    """The initiative's spines: each run folder's document, then each companion folder's ``ARCHITECTURE-SPINE.md``."""
    out = [d / f"{d.name}.md" for d in _run_folders(initiative) if (d / f"{d.name}.md").is_file()]
    out += [initiative / c / _COMPANION_SPINE for c in sorted(companions) if (initiative / c / _COMPANION_SPINE).is_file()]
    return out


def _section_block(text: str, heading: str) -> tuple[int, int] | None:
    """Return (start, end) line indices of the ``## <heading>`` section, or ``None``."""
    lines = text.splitlines()
    start: int | None = None
    for i, line in enumerate(lines):
        if start is None and re.match(rf"^## {heading}\b", line):
            start = i
            continue
        if start is not None and re.match(r"^## ", line):
            return start, i
    if start is not None:
        return start, len(lines)
    return None


def _requirement_ids(text: str) -> dict[tuple[str, str], set[int]]:
    """The prefixed ids an initiative ticket's requirement lines define: (prefix, kind) -> numbers."""
    out: dict[tuple[str, str], set[int]] = collections.defaultdict(set)
    for m in _REQUIREMENT.finditer(text):
        out[(m.group("prefix"), m.group("kind"))].add(int(m.group("n")))
    return out


def _defined_caps(
    spines: list[pathlib.Path], requirements: dict[tuple[str, str], set[int]], held: set[str]
) -> set[int]:
    """Bare CAP ids an initiative defines: the requirement lines of every Spec the table of prefixes gives it, and
    its spines' bare CAP headings. A bare id stays resolvable as written in a dated record."""
    ids: set[int] = set()
    for prefix in held:
        ids |= requirements.get((prefix, "CAP"), set())
    for sp in spines:
        for m in _CAP_DEF.finditer(_read(sp)):
            if m.group("hp") or m.group("bp"):
                continue
            ids.add(int(m.group("h") or m.group("b")))
    return ids


def _defined_ads(spines: list[pathlib.Path]) -> dict[pathlib.Path, set[int]]:
    """Per-spine BARE AD ids an initiative defines.

    A qualified definition (`#### canopy:AD-7`) deliberately does NOT count: it
    lives in its own namespace and cannot collide with a bare `AD-7`. That is
    the whole mechanism behind steward's 2026-09-08 fold -- six satellite spines
    became `## Satellite:` sections whose ids stay qualified, so the bare
    namespace holds only the station's own AD-1..9 and a bare citation is
    unambiguous again, with not one reference rewritten.
    """
    out: dict[pathlib.Path, set[int]] = {}
    for sp in spines:
        ids: set[int] = set()
        for m in _AD_DEF.finditer(_read(sp)):
            if m.group("hp") or m.group("bp"):
                continue  # qualified -- separate namespace
            ids.add(int(m.group("h") or m.group("b")))
        out[sp] = ids
    return out


def _prose(name: str, initiative: pathlib.Path, spines: list[pathlib.Path]) -> list[pathlib.Path]:
    """The files whose citations are checked: every Markdown file of the initiative but its spines and their run
    folders (a spine citing its own ids is definitional), then a station's project folder's own top-level files
    (its README and runbooks; its Tier-3 folder is gitignored and not read)."""
    runs = _run_folders(initiative)
    files = [
        p for p in sorted(initiative.rglob("*.md")) if p not in spines and not any(run in p.parents for run in runs)
    ]
    if name != _GUILD:
        files += sorted(planning_store.execution_dir(ROOT, name).parent.glob("*.md"))
    return files


#: A capability's section of the capabilities companion: `## DOCTOR-CAP-95`.
_COMPANION_SECTION = re.compile(r"^## [A-Z][A-Z0-9]{0,5}-(?:CAP|REQ)-\d+\b")


def _companion(ticket: pathlib.Path) -> pathlib.Path:
    """The initiative's capabilities companion, ``capabilities-<slug>/capabilities-<slug>.md`` beside its ticket,
    ``<slug>`` the ticket's name without ``initiative-``: where the rewrite of converted history keeps each
    capability's former text byte for byte (the same path ``pyforge.doctor.sources.store`` reads)."""
    name = "capabilities-" + ticket.stem.removeprefix("initiative-")
    return ticket.parent / name / f"{name}.md"


def _skipped_lines(path: pathlib.Path, text: str, ticket: pathlib.Path) -> set[int]:
    """The definition text of a file, never read as citations: an initiative ticket's ``## Requirements``, an
    archived SPEC.md's ``## Capabilities``, and each ``## <PREFIX>-CAP-<n>`` section of the initiative's
    capabilities companion, which holds the text a requirement line carried before it was rewritten."""
    if path == _companion(ticket):
        skipped: set[int] = set()
        inside = False
        for i, line in enumerate(text.splitlines()):
            if line.startswith("## "):
                inside = bool(_COMPANION_SECTION.match(line))
            if inside:
                skipped.add(i)
        return skipped
    heading = "Requirements" if path == ticket else "Capabilities" if path.name == "SPEC.md" else None
    block = _section_block(text, heading) if heading else None
    return set(range(*block)) if block else set()


def _folded_cap_form_findings() -> tuple[int, list[str]]:
    """Story 246.1: the older-form capability citation check, folded in from cap_citation_check."""
    scripts = pathlib.Path(__file__).resolve().parent
    if str(scripts) not in sys.path:
        sys.path.insert(0, str(scripts))
    import cap_citation_check
    import cap_citation_rewrite as rewrite

    if not (ROOT / "scripts" / "cap_citation_files.toml").is_file():
        return 0, []
    try:
        return 0, cap_citation_check.findings(ROOT)
    except rewrite.CannotRun as exc:
        print(f"[cap-citation-check] cannot judge: {exc}", file=sys.stderr)
        return 2, []


def _narrowed_gates_on() -> bool:
    path = ROOT / "src" / "platform" / "config" / "flags.json"
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
        flag = payload["flags"]["pyforge.steward.narrowed_gates"]
    except (OSError, ValueError, KeyError, TypeError):
        return False
    if flag.get("state") == "DISABLED":
        return False
    variant = flag.get("defaultVariant", "off")
    value = flag.get("variants", {}).get(variant)
    return bool(value) if isinstance(value, bool) else False


def _merge_base() -> str | None:
    base = os.environ.get("GITHUB_BASE_REF") or "origin/main"
    try:
        merge = subprocess.run(
            ["git", "merge-base", "HEAD", base],
            cwd=ROOT,
            check=False,
            capture_output=True,
            text=True,
        )
        if merge.returncode != 0:
            merge = subprocess.run(
                ["git", "merge-base", "HEAD", "HEAD~1"],
                cwd=ROOT,
                check=False,
                capture_output=True,
                text=True,
            )
        if merge.returncode != 0:
            return None
        return merge.stdout.strip()
    except OSError:
        return None


def _added_only_files() -> list[pathlib.Path] | None:
    if "--added-only" in sys.argv:
        idx = sys.argv.index("--added-only")
        files = [pathlib.Path(p) for p in sys.argv[idx + 1 :] if not p.startswith("-")]
        return files
    if not _narrowed_gates_on():
        return None
    merge = _merge_base()
    if merge is None:
        return None
    try:
        diff = subprocess.run(
            ["git", "diff", "--name-only", f"{merge}...HEAD"],
            cwd=ROOT,
            check=False,
            capture_output=True,
            text=True,
        )
    except OSError:
        return None
    if diff.returncode != 0:
        return None
    return [ROOT / line for line in diff.stdout.splitlines() if line.strip()]


_DIFF_HUNK = re.compile(r"^@@ -\d+(?:,\d+)? \+(\d+)(?:,(\d+))? @@")


def _parse_added_line_numbers(diff_text: str) -> set[int]:
    added: set[int] = set()
    new_line = 0
    for line in diff_text.splitlines():
        hunk = _DIFF_HUNK.match(line)
        if hunk:
            new_line = int(hunk.group(1))
            continue
        if line.startswith("+++") or line.startswith("---") or line.startswith("\\"):
            continue
        if line.startswith("+"):
            added.add(new_line)
            new_line += 1
        elif line.startswith("-"):
            continue
        else:
            new_line += 1
    return added


def _added_lines_by_file(files: list[pathlib.Path]) -> dict[pathlib.Path, set[int] | None]:
    """Line numbers this branch adds. ``None`` means every line of that file is added."""
    if "--added-only" in sys.argv:
        return {path: None for path in files}
    merge = _merge_base()
    out: dict[pathlib.Path, set[int] | None] = {}
    for path in files:
        if merge is None:
            out[path] = None
            continue
        try:
            rel = path.resolve().relative_to(ROOT.resolve()).as_posix()
        except ValueError:
            out[path] = None
            continue
        try:
            diff = subprocess.run(
                ["git", "diff", "-U0", "--no-color", f"{merge}...HEAD", "--", rel],
                cwd=ROOT,
                check=False,
                capture_output=True,
                text=True,
            )
        except OSError:
            out[path] = None
            continue
        if diff.returncode != 0 or not diff.stdout.strip():
            # A new file has no merge-base content: every line is added.
            out[path] = None
            continue
        out[path] = _parse_added_line_numbers(diff.stdout)
    return out


def _citing_home(path: pathlib.Path) -> tuple[str | None, str | None, str]:
    """The citing initiative of ``path``: (slug, station, kind).

    ``kind`` is ``source``, ``prose``, or ``unknown``. A bare id resolves in that
    initiative, the same rule the full checker applies.
    """
    try:
        rel = path.resolve().relative_to(ROOT.resolve()).as_posix()
    except ValueError:
        return None, None, "unknown"
    if rel.startswith("src/shared/packages/") and "/src/" in rel and rel.endswith(".py"):
        pkg = rel.split("/")[3]
        slug = _SOURCE_HOME.get(pkg, pkg)
        station = slug.removeprefix("pyforge-")
        return slug, station, "source"
    store = planning_store.store_root(ROOT)
    try:
        rel_store = path.resolve().relative_to(store.resolve())
    except ValueError:
        return None, None, "unknown"
    for part in rel_store.parts:
        if part.startswith("initiative-"):
            slug = part.removeprefix("initiative-")
            station = slug.removeprefix("pyforge-")
            return slug, station, "prose"
    return None, None, "unknown"


def _citation_maps() -> tuple[
    dict[str, dict],
    set[str],
    dict[tuple[str, str], set[int]],
    dict[str, set[int]],
    dict[str, set[int]],
    dict[str, set[int]],
    set[str],
    dict[str, pathlib.Path],
    dict[str, pathlib.Path],
]:
    """Prefix table, cited forms, and per-initiative AD/CAP definitions."""
    idmap = _read_id_map(ROOT)
    prefixes = {row["prefix"]: row for row in idmap["prefixes"]}
    cited_as = {form for row in idmap["capabilities"] for form in row.get("cited_as") or ()}
    map_ids = {str(row["id"]) for row in idmap["capabilities"]}
    cited_as |= {str(e["form"]) for e in idmap.get("dated_forms", []) if str(e["id"]) in map_ids}
    qualifiers = {q for row in idmap["prefixes"] for q in row.get("cited_by") or ()}
    requirements: dict[tuple[str, str], set[int]] = collections.defaultdict(set)
    held: dict[str, set[str]] = {}
    companions: dict[str, set[str]] = {}
    tickets: dict[str, pathlib.Path] = {}
    folders: dict[str, pathlib.Path] = {}
    defined: dict[str, set[int]] = {}
    defined_caps: dict[str, set[int]] = {}
    all_spines: list[pathlib.Path] = []
    store = planning_store.store_root(ROOT)
    if store.is_dir():
        for name in planning_store.initiatives():
            folder = planning_store.initiative_dir(ROOT, name)
            if not folder.is_dir():
                continue
            rows = [row for row in prefixes.values() if row.get("initiative") == folder.name]
            held[name] = {row["prefix"] for row in rows if row.get("space") == "CAP"}
            companions[name] = {str(row.get("companions") or ".") for row in rows} - {"."}
            tickets[name] = folder / f"{folder.name}.md"
            folders[name] = folder
            if tickets[name].is_file():
                for key, ids in _requirement_ids(_read(tickets[name])).items():
                    requirements[key] |= ids
            spines = _spines(folder, companions[name])
            all_spines.extend(spines)
            slug = f"pyforge-{name}"
            per_spine = _defined_ads(spines)
            defined[slug] = set().union(*per_spine.values()) if per_spine else set()
            defined_caps[slug] = _defined_caps(spines, requirements, held[name])
    qualified = _qualified_ads(all_spines)
    return prefixes, cited_as, requirements, defined, defined_caps, qualified, qualifiers, tickets, folders


def _in_live_citation_scope(path: pathlib.Path) -> bool:
    """Live narrowed scan judges the same files the full checker judges: initiative prose and station source."""
    try:
        rel = path.resolve().relative_to(ROOT.resolve()).as_posix()
    except ValueError:
        return True
    if "/tests/" in rel or rel.startswith("tests/"):
        return False
    if rel.startswith("src/shared/packages/") and "/src/" in rel and rel.endswith(".py"):
        return True
    store = planning_store.store_root(ROOT)
    try:
        path.resolve().relative_to(store.resolve())
    except ValueError:
        return False
    return path.suffix == ".md"


def _qualified_ad_ids(
    prefix: str, qualified: dict[str, set[int]], defined: dict[str, set[int]]
) -> set[int] | None:
    """Ids a qualified AD prefix names, or ``None`` when no spine has that name."""
    return next(
        (
            ids
            for ids in (qualified.get(prefix), defined.get(prefix), defined.get(prefix.removeprefix("spec-")))
            if ids is not None
        ),
        None,
    )


def _scan_added_citations(files: list[pathlib.Path]) -> int:
    try:
        (
            prefixes,
            cited_as,
            requirements,
            defined,
            defined_caps,
            qualified,
            qualifiers,
            tickets,
            folders,
        ) = _citation_maps()
    except (OSError, ValueError, yaml.YAMLError) as exc:
        print(f"[ad-citation] cannot run: {_ID_MAP_RELPATH} is unreadable: {exc}", file=sys.stderr)
        return 2
    added_lines = _added_lines_by_file(files)
    findings: list[str] = []
    for path in files:
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        rel = path
        allowed = added_lines.get(path)
        home, station, kind = _citing_home(path)
        skip_lines: set[int] = set()
        if kind == "prose" and station and station in tickets and tickets[station].is_file():
            skip_lines = {i + 1 for i in _skipped_lines(path, text, tickets[station])}
        own_ads = defined.get(home, set()) if home else set()
        own_caps = defined_caps.get(home, set()) if home else set()
        for line_no, line in enumerate(text.splitlines(), start=1):
            if allowed is not None and line_no not in allowed:
                continue
            if line_no in skip_lines:
                continue
            for prefix, cite_kind, raw in _PREFIXED_CITE.findall(line):
                ident = f"{prefix}-{cite_kind}-{raw}"
                if ident in cited_as:
                    continue
                if prefix not in prefixes:
                    findings.append(f"{rel}:{line_no} cites {ident}, and the table of prefixes has no `{prefix}`")
                elif int(raw) not in requirements.get((prefix, cite_kind), set()):
                    findings.append(f"{rel}:{line_no} cites {ident}, which no requirement line defines")
            if kind == "source":
                bare_ads = _bare_source_citations(line)
                qualified_ads = _qualified_source_citations(line)
            else:
                bare_ads = [int(raw) for raw in _AD_CITE.findall(line)]
                qualified_ads = [(m.group(1), int(m.group(2))) for m in _AD_QUALIFIED_CITE.finditer(line)]
            scan_bare = station != _GUILD
            if scan_bare:
                for n in bare_ads:
                    if home and n in own_ads:
                        continue
                    if kind == "prose" and station and home:
                        folder = folders.get(station)
                        inside = (
                            path.relative_to(folder).as_posix()
                            if folder is not None and folder in path.parents
                            else ""
                        )
                        if _is_external_citation(station, inside, n):
                            continue
                    if home:
                        findings.append(
                            f"{rel}:{line_no} cites bare AD-{n}, which {home} does not define"
                        )
                    else:
                        findings.append(
                            f"{rel}:{line_no} cites bare AD-{n}, which no citing initiative defines"
                        )
                for raw in _CAP_CITE.findall(line):
                    n = int(raw)
                    if home and n in own_caps:
                        continue
                    if home:
                        findings.append(
                            f"{rel}:{line_no} cites bare CAP-{n}, which {home} does not define"
                        )
                    else:
                        findings.append(
                            f"{rel}:{line_no} cites bare CAP-{n}, which no citing initiative defines"
                        )
            for prefix, n in qualified_ads:
                known = _qualified_ad_ids(prefix, qualified, defined)
                if known is None:
                    findings.append(f"{rel}:{line_no} cites {prefix}:AD-{n}, and no spine is named `{prefix}`")
                elif n not in known:
                    findings.append(f"{rel}:{line_no} cites {prefix}:AD-{n}, which `{prefix}` does not define")
            for qualifier, sep, raw in _CAP_QUALIFIED_CITE.findall(line):
                if qualifier not in qualifiers or (sep == " " and not qualifier.startswith("spec-")):
                    continue
                form = f"{qualifier}{sep}CAP-{raw}"
                if form not in cited_as:
                    findings.append(f"{rel}:{line_no} cites {form}, which {_ID_MAP_RELPATH} lacks")
    if findings:
        print(f"[ad-citation] {len(findings)} added citation(s) do not resolve:")
        for line in findings:
            print(f"[ad-citation]   NEW: {line}")
        return 1
    print("[ad-citation] ok: every citation this branch adds resolves")
    return 0


def main() -> int:
    added = _added_only_files()
    if added is not None and ("--added-only" in sys.argv or _narrowed_gates_on()):
        if "--write-dated-forms" not in sys.argv and "--write-baseline" not in sys.argv:
            if "--added-only" not in sys.argv:
                added = [path for path in added if _in_live_citation_scope(path)]
            return _scan_added_citations(added)
    if "--write-dated-forms" in sys.argv:
        try:
            forms = derive_dated_forms(ROOT)
            changed = write_dated_forms(ROOT, forms)
        except (OSError, ValueError, yaml.YAMLError) as exc:
            print(f"[ad-citation] cannot write dated forms: {exc}", file=sys.stderr)
            return 2
        print(f"[ad-citation] dated forms written: {len(forms)} form(s); {'changed' if changed else 'unchanged'}")
        return 0
    store = planning_store.store_root(ROOT)
    if not store.is_dir():
        form_code, form_findings = _folded_cap_form_findings()
        if form_code == 2:
            return 2
        for line in form_findings:
            print(f"[cap-citation-check] {line}")
        if form_findings:
            print(
                f"[cap-citation-check] {len(form_findings)} finding(s): run `python scripts/cap_citation_rewrite.py --write`, "
                "or judge the file in scripts/cap_citation_files.toml"
            )
            return 1
        print(f"[ad-citation] cannot run: {store} is not a directory", file=sys.stderr)
        return 2
    try:
        idmap = _read_id_map(ROOT)
    except (OSError, ValueError, yaml.YAMLError) as exc:
        print(f"[ad-citation] cannot run: {_ID_MAP_RELPATH} is unreadable: {exc}", file=sys.stderr)
        return 2
    prefixes = {row["prefix"]: row for row in idmap["prefixes"]}
    cited_as = {form for row in idmap["capabilities"] for form in row.get("cited_as") or ()}
    map_ids = {str(row["id"]) for row in idmap["capabilities"]}
    # a dated form resolves while its id is still a row of the map
    cited_as |= {str(e["form"]) for e in idmap.get("dated_forms", []) if str(e["id"]) in map_ids}
    qualifiers = {q for row in idmap["prefixes"] for q in row.get("cited_by") or ()}

    initiatives = [(name, planning_store.initiative_dir(ROOT, name)) for name in planning_store.initiatives()]
    initiatives = [(name, folder) for name, folder in initiatives if folder.is_dir()]
    if not initiatives:
        print(f"[ad-citation] cannot run: no initiative under {store}", file=sys.stderr)
        return 2

    requirements: dict[tuple[str, str], set[int]] = collections.defaultdict(set)
    held: dict[str, set[str]] = {}
    companions: dict[str, set[str]] = {}
    tickets: dict[str, pathlib.Path] = {}
    for name, folder in initiatives:
        rows = [row for row in prefixes.values() if row.get("initiative") == folder.name]
        held[name] = {row["prefix"] for row in rows if row.get("space") == "CAP"}
        companions[name] = {str(row.get("companions") or ".") for row in rows} - {"."}
        tickets[name] = folder / f"{folder.name}.md"
        if tickets[name].is_file():
            for key, ids in _requirement_ids(_read(tickets[name])).items():
                requirements[key] |= ids

    defined: dict[str, set[int]] = {}
    defined_caps: dict[str, set[int]] = {}
    per_spine: dict[str, dict[pathlib.Path, set[int]]] = {}
    spines: dict[str, list[pathlib.Path]] = {}
    prose: dict[str, list[pathlib.Path]] = {}
    for name, folder in initiatives:
        slug = f"pyforge-{name}"
        spines[name] = _spines(folder, companions[name])
        per_spine[slug] = _defined_ads(spines[name])
        defined[slug] = set().union(*per_spine[slug].values()) if per_spine[slug] else set()
        defined_caps[slug] = _defined_caps(spines[name], requirements, held[name])
        prose[name] = _prose(name, folder, spines[name])

    unresolvable: list[str] = []
    cap_unresolvable: list[str] = []
    cross_project = 0
    ambiguous: list[str] = []
    misnamed: list[str] = []
    external = 0
    malformed: list[str] = []
    source_findings: list[str] = []

    # --- FAIL: a spine folder that does not name its own project ------------
    #
    # THE ROOT CAUSE, not a symptom. `bmad-architecture`'s run_folder_pattern
    # is `architecture-{project_name}-{date}` and upstream is explicit that the
    # default "fits the common case (one spine per project, at the altitude
    # above epics)". Every one of steward's extra spines exists because that
    # skill was run with `project_name` overridden to a CHAIN slug. Nothing
    # stopped it, which is how one project reached eight spines while the other
    # seven held at one. Checking the folder name is what stops the ninth.
    #
    # A companion spine sits in a folder the table of prefixes names for one of
    # the initiative's Specs -- bmad-spec's own adopted-companion convention, not
    # drift. One in any other folder is a finding.
    for name, folder in initiatives:
        slug = f"pyforge-{name}"
        for run in _run_folders(folder):
            if not run.name.startswith(f"architecture-{slug}-"):
                misnamed.append(
                    f"{slug}: {run.name} does not match "
                    f"architecture-{slug}-<date> -- a spine folder names its "
                    f"PROJECT, never a chain"
                )
        for stray in sorted(folder.glob(f"*/{_COMPANION_SPINE}")):
            if stray.parent.name not in companions[name]:
                misnamed.append(
                    f"{slug}: {stray.parent.name}/{_COMPANION_SPINE} sits in no companion folder the table of "
                    f"prefixes names for this initiative"
                )

    # --- FAIL: an AD definition not written in the canonical form -----------
    #
    # Normalizing the form is safe (it changes no id, so no citation can
    # break), but without a check it silently drifts back. Four separate
    # heading shapes existed before 2026-09-08.
    for name, _folder in initiatives:
        for spine in spines[name]:
            for m in re.finditer(r"^(#{1,6}\s*AD-\d+)(.{0,12})", _read(spine), re.MULTILINE):
                if not re.match(r"\s*—", m.group(2)):
                    malformed.append(
                        f"pyforge-{name}: {spine.parent.name} has "
                        f"`{(m.group(1) + m.group(2)).strip()}` -- AD headings read `AD-<n> — <Title>`"
                    )

    # --- FAIL: a bare citation that does not resolve IN ITS OWN INITIATIVE --
    #
    # Resolving fleet-wide was a FALSE GREEN and it hid a real regression. When
    # steward's six satellite spines were folded and their ids qualified, 677
    # bare citations in steward stopped resolving locally -- and this check
    # still passed them, because AD-10..AD-23 happen to exist in atlas and
    # marshal. A number matching in an unrelated project is a coincidence, not
    # a reference.
    #
    # So the rule is: a BARE `AD-n` must resolve inside its own initiative. A
    # citation that means another initiative's decision has to say so
    # (`suite:AD-9`), which is exactly what the qualified form is for.
    for name, folder in initiatives:
        if name == _GUILD:
            continue
        slug = f"pyforge-{name}"
        for path in prose[name]:
            inside = path.relative_to(folder).as_posix() if folder in path.parents else ""
            for raw in _AD_CITE.findall(_read(path)):
                n = int(raw)
                if n in defined[slug]:
                    continue
                if _is_external_citation(name, inside, n):
                    external += 1
                    continue
                unresolvable.append(
                    f"{slug}: {path.relative_to(ROOT)} cites bare AD-{n}, which this "
                    f"initiative does not define -- qualify it (`<spine>:AD-{n}`) or fix the id"
                )

    # --- FAIL: a citation in station SOURCE that does not resolve -----------
    #
    # Measured 2026-11-26, before the rule: of the ten packages, five resolved
    # every bare citation in their own spine (atlas, herald, marshal, mason,
    # scribe -- 2,767 citations), three did not (doctor 9, steward 37 of which
    # four were space-qualified, warden 32), core's seven resolved in marshal's
    # and the testing kit cites none. Those are the same defect the prose rule
    # above names: a number that happens to exist in another spine.
    #
    # WHAT THIS CANNOT SEE: a bare number BOTH spines define. Steward's own spine
    # holds AD-1..9, so a bare `AD-4` in `sync.py` that means the jira spine's
    # fourth decision resolves, wrongly, to steward's. That class is found by
    # reading, not by this check (about 80 were, in the same change).
    #
    # Source findings are kept OUT of the baseline: they fail on every run until
    # fixed, so `--write-baseline` can never absolve one. A qualified citation is
    # resolved too -- `suit:AD-9` and `suite:AD-99` are as wrong as a bare miss.
    # Tests are not scanned (a fixture may quote any id); `django-*` portals and
    # non-Python files are not scanned either.
    qualified = _qualified_ads([sp for name, _folder in initiatives for sp in spines[name]])
    packages = ROOT / "src" / "shared" / "packages"
    for pkg in sorted(packages.glob("pyforge-*")) if packages.is_dir() else []:
        home = _SOURCE_HOME.get(pkg.name, pkg.name)
        if home not in defined:
            source_findings.append(
                f"{pkg.name}: no initiative `{home}` in the planning store to resolve its "
                f"citations in -- name its home in `_SOURCE_HOME`"
            )
            continue
        for path in sorted((pkg / "src").rglob("*.py")):
            text = _read(path)
            rel = path.relative_to(ROOT)
            for n in _bare_source_citations(text):
                if n not in defined[home]:
                    source_findings.append(
                        f"{home}: {rel} cites bare AD-{n}, which {home} does not define -- "
                        f"qualify it (`<spine>:AD-{n}`) or fix the id"
                    )
            for prefix, n in _qualified_source_citations(text):
                # a spine prefix, a project (`pyforge-marshal:`), or a station Spec (`spec-pyforge-doctor:`)
                known = next(
                    (
                        ids
                        for ids in (qualified.get(prefix), defined.get(prefix), defined.get(prefix.removeprefix("spec-")))
                        if ids is not None
                    ),
                    None,
                )
                if known is None:
                    source_findings.append(f"{home}: {rel} cites {prefix}:AD-{n}, and no spine is named `{prefix}`")
                elif n not in known:
                    source_findings.append(f"{home}: {rel} cites {prefix}:AD-{n}, which `{prefix}` does not define")

    # --- FAIL: a CAP citation that does not resolve -------------------------
    #
    # Three forms, each against what defines it (marshal Story 139.19):
    #   * a bare or parenthesised `CAP-n` resolves in its own initiative, against
    #     the requirement lines of every Spec the table of prefixes gives it;
    #   * a prefixed `MARSHL-CAP-12` or `MARSHL-REQ-3` resolves directly: its
    #     prefix is in the table and a requirement line defines it;
    #   * a qualified `spec-x:CAP-n` whose qualifier the table lists resolves
    #     through the map's rows, so a dated record keeps resolving as written.
    #     A qualifier the table does not list (`canopy:CAP-3`) is no form of
    #     this map's and is not read here.
    for name, folder in initiatives:
        slug = f"pyforge-{name}"
        for path in prose[name]:
            text = _read(path)
            rel = path.relative_to(ROOT)
            skip_lines = _skipped_lines(path, text, tickets[name])
            for line_no, line in enumerate(text.splitlines()):
                if line_no in skip_lines:
                    continue
                if name != _GUILD:
                    for raw in _CAP_CITE.findall(line):
                        n = int(raw)
                        if n in defined_caps[slug]:
                            continue
                        cap_unresolvable.append(
                            f"{slug}: {rel} cites bare CAP-{n}, which this initiative "
                            f"does not define -- qualify it (`<spine>:CAP-{n}`) or fix the id"
                        )
                for prefix, kind, raw in _PREFIXED_CITE.findall(line):
                    if f"{prefix}-{kind}-{raw}" in cited_as:
                        continue  # a dated form of a renamed prefix
                    if prefix not in prefixes:
                        cap_unresolvable.append(
                            f"{slug}: {rel} cites {prefix}-{kind}-{raw}, and the table of prefixes in "
                            f"{_ID_MAP_RELPATH} has no `{prefix}`"
                        )
                    elif int(raw) not in requirements.get((prefix, kind), set()):
                        cap_unresolvable.append(
                            f"{slug}: {rel} cites {prefix}-{kind}-{raw}, which no requirement line of "
                            f"{prefixes[prefix].get('initiative')} defines"
                        )
                for qualifier, sep, raw in _CAP_QUALIFIED_CITE.findall(line):
                    if qualifier not in qualifiers or (sep == " " and not qualifier.startswith("spec-")):
                        continue
                    form = f"{qualifier}{sep}CAP-{raw}"
                    if form not in cited_as:
                        cap_unresolvable.append(f"{slug}: {rel} cites {form}, which {_ID_MAP_RELPATH} lacks")

    # --- WARN: one project, several spines, overlapping id ranges -----------
    for slug, spine_map in per_spine.items():
        if len(spine_map) < 2:
            continue
        seen: dict[int, list[str]] = collections.defaultdict(list)
        for sp, ads in spine_map.items():
            for n in ads:
                seen[n].append(sp.parent.name)
        overlapped = {n: owners for n, owners in seen.items() if len(owners) > 1}
        if overlapped:
            lo, hi = min(overlapped), max(overlapped)
            ambiguous.append(
                f"{slug}: {len(spine_map)} spines share AD ids {lo}..{hi} "
                f"({len(overlapped)} colliding ids) -- a bare `AD-n` here cannot be "
                f"resolved without reading the citing file's subject"
            )

    for line in unresolvable[:15]:
        print(f"[ad-citation] broken: {line}")
    if len(unresolvable) > 15:
        print(f"[ad-citation] broken: ... and {len(unresolvable) - 15} more")
    for line in cap_unresolvable[:15]:
        print(f"[cap-citation] broken: {line}")
    if len(cap_unresolvable) > 15:
        print(f"[cap-citation] broken: ... and {len(cap_unresolvable) - 15} more")
    for line in misnamed:
        print(f"[ad-citation] misnamed-spine: {line}")
    for line in malformed:
        print(f"[ad-citation] malformed-heading: {line}")
    for line in ambiguous:
        print(f"[ad-citation] ambiguous: {line}")

    total_defined = sum(len(v) for v in defined.values())
    total_caps = sum(len(v) for v in defined_caps.values())
    print(
        f"[ad-citation] {total_defined} AD(s) defined across "
        f"{sum(len(v) for v in per_spine.values())} spine(s) in {len(initiatives)} initiative(s); "
        f"{cross_project} qualified cross-project citation(s); "
        f"{external} external-tool citation(s)"
    )
    print(
        f"[cap-citation] {total_caps} bare CAP(s) defined across "
        f"{len(initiatives)} initiative(s); {len(set(cap_unresolvable))} distinct broken citation(s)"
    )

    # One ratchet over every FAIL class. `unresolvable` is deduplicated first:
    # the same file citing the same id five times is ONE issue to fix, and
    # counting occurrences would make the baseline shrink or grow on edits that
    # change nothing.
    findings = sorted(set(unresolvable) | set(misnamed) | set(malformed))
    cap_findings = sorted(set(cap_unresolvable))

    if "--write-cap-baseline" in sys.argv:
        stamped: dict = {"recorded": _today(), "known": cap_findings}
        # the reason a row is debt and the line it stands on survive a re-stamp for as long as the row is found
        try:
            kept = json.loads(_CAP_BASELINE_PATH.read_text(encoding="utf-8")).get("reasons", {})
        except (OSError, ValueError):
            kept = {}
        if reasons := {row: why for row, why in kept.items() if row in cap_findings}:
            stamped["reasons"] = reasons
        _CAP_BASELINE_PATH.write_text(json.dumps(stamped, indent=1) + "\n", encoding="utf-8")
        print(f"[cap-citation] baseline written: {len(cap_findings)} known issue(s)")
        return 0

    if "--write-baseline" in sys.argv:
        _BASELINE_PATH.write_text(
            json.dumps({"recorded": _today(), "known": findings}, indent=1) + "\n",
            encoding="utf-8",
        )
        print(f"[ad-citation] baseline written: {len(findings)} known issue(s)")
        return 0

    baseline: set[str] = set()
    if _BASELINE_PATH.is_file():
        try:
            baseline = set(json.loads(_BASELINE_PATH.read_text(encoding="utf-8")).get("known", []))
        except (OSError, ValueError):
            print(f"[ad-citation] cannot run: {_BASELINE_PATH.name} is unreadable", file=sys.stderr)
            return 2

    cap_baseline: set[str] = set()
    if _CAP_BASELINE_PATH.is_file():
        try:
            cap_baseline = set(
                json.loads(_CAP_BASELINE_PATH.read_text(encoding="utf-8")).get("known", [])
            )
        except (OSError, ValueError):
            print(
                f"[cap-citation] cannot run: {_CAP_BASELINE_PATH.name} is unreadable",
                file=sys.stderr,
            )
            return 2

    new = [f for f in findings if f not in baseline]
    cap_new = [f for f in cap_findings if f not in cap_baseline]
    healed = sorted(baseline - set(findings))
    cap_healed = sorted(cap_baseline - set(cap_findings))
    if baseline:
        print(
            f"[ad-citation] {len(findings)} distinct issue(s) "
            f"({len(unresolvable)} citation occurrence(s)); {len(baseline)} baselined"
            + (f", {len(healed)} since fixed" if healed else "")
        )
    if cap_baseline:
        print(
            f"[cap-citation] {len(cap_findings)} distinct issue(s) "
            f"({len(cap_unresolvable)} citation occurrence(s)); {len(cap_baseline)} baselined"
            + (f", {len(cap_healed)} since fixed" if cap_healed else "")
        )
    exit_code = 0
    # Station source is never baselined: every finding is printed and fails.
    source_set = sorted(set(source_findings))
    if source_set:
        print(f"[ad-citation] {len(source_set)} unresolved citation(s) in station source (never baselined):")
        for line in source_set:
            print(f"[ad-citation]   SOURCE: {line}")
        exit_code = 1
    # Every NEW row is printed -- the NEW set IS the actionable set, and a
    # detector that exits 1 must show what it exits on. Until 2026-09-14 both
    # loops sliced `[:10]` beneath a headline carrying the full count, so a red
    # with 61 NEW findings was read from the printed rows and recorded as 14
    # (Story 43.1 / DW-AD-CITATION-2026-09-14-2): the "head truncates findings
    # out of view" class CLAUDE.md warns about for pipes, built into the
    # detector. The baselined set stays a count -- it is known debt, not the
    # action list.
    if new:
        print(f"[ad-citation] {len(new)} NEW issue(s), not in the baseline:")
        for line in new:
            print(f"[ad-citation]   NEW: {line}")
        exit_code = 1
    if cap_new:
        print(f"[cap-citation] {len(cap_new)} NEW issue(s), not in the baseline:")
        for line in cap_new:
            print(f"[cap-citation]   NEW: {line}")
        exit_code = 1
    if exit_code:
        return exit_code
    if findings:
        # Known debt: reported every run, bounded by the baseline, never a
        # false green. Re-stamp with --write-baseline only when it SHRINKS.
        print("[ad-citation] ok: no new issues; the baselined set is unchanged or smaller")
    elif ambiguous:
        print("[ad-citation] ok: every citation resolves; ambiguity above is advisory")
    else:
        print("[ad-citation] ok: every AD citation resolves to exactly one spine")
    if cap_findings:
        print("[cap-citation] ok: no new issues; the baselined set is unchanged or smaller")
    else:
        print("[cap-citation] ok: every CAP citation resolves in its project")
    form_code, form_findings = _folded_cap_form_findings()
    if form_code == 2:
        return 2
    for line in form_findings:
        print(f"[cap-citation-check] {line}")
    if form_findings:
        print(
            f"[cap-citation-check] {len(form_findings)} finding(s): run `python scripts/cap_citation_rewrite.py --write`, "
            "or judge the file in scripts/cap_citation_files.toml"
        )
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
