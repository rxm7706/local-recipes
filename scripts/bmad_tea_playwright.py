#!/usr/bin/env python3
"""BMAD TEA test-architecture generator for all PyForge stations (FR-129 / FR-132).

Produces ``test-architecture.md`` in each station's initiative folder of the planning store from:

* the initiative's tickets, read through ``pyforge.core.ticket_tree`` (CORE-CAP-17), and the folder
  from ``pyforge.core.planning_store`` (CAP-16): every ticket's reference, title and status
* each ticket's declared surface: its story file's frontmatter ``surface:``, else its plan's, where the story file
  declares none (a story finished before the move to BMAD v7; operator ruling 2026-12-07 (ag)); a surface entry that
  names a test file links the ticket to it, as a test file whose name carries the ticket's reference does
* the initiative's epic table (``tickets/tickets.toml``), for each epic's title
* the live test inventory under ``src/shared/packages/pyforge-<slug>/tests/``
* ``docs/foundry/capability-id-map.yaml``, where the tree has one: an epic's or ticket's title that cites a capability
  by its Spec (``spec-<slug> CAP-n``, ``<qualifier>:CAP-n``) is written with the prefixed id the move gave it
  (``spec-<slug> STEWRD-CAP-n``; operator ruling 2026-12-17 (ch)), so a regenerated matrix keeps the ids the fold wrote

It lives in ``scripts/``, not ``_bmad/scripts/``, where v7 setup deletes every file it does not ship (marshal Story
139.16, TEST-CAP-2). ``--all`` covers the eight stations and then every other initiative of
the program (the guild's, the ninth) that holds a ticket; an initiative that is no station and holds no ticket gets no
matrix.

A drafted document containing the literal token ``TBD`` is a failed run
(hard fail — never a delivered placeholder). Output is deterministic: same
inputs yield byte-identical documents (no wall-clock stamps).

Usage:
    python scripts/bmad_tea_playwright.py --all
    python scripts/bmad_tea_playwright.py --project pyforge-scribe
    python scripts/bmad_tea_playwright.py --all --scaffold   # opt-in scaffolds
    python scripts/bmad_tea_playwright.py --all --check      # CAP-5 story-id drift
    python scripts/bmad_tea_playwright.py --project pyforge-marshal --check
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import tomllib
from dataclasses import dataclass
from pathlib import Path
from typing import Sequence

# The script also runs where pyforge-core is not installed (pyforge-ci, where tests/scripts/test_tea_playwright_check.py
# runs it); the modules it imports use only the standard library, so it loads them from the tree.
_CORE_SRC = Path(__file__).resolve().parent.parent / "src" / "shared" / "packages" / "pyforge-core" / "src"
if str(_CORE_SRC) not in sys.path:
    sys.path.insert(0, str(_CORE_SRC))

from pyforge.core import planning_store, ticket_tree  # noqa: E402
from pyforge.core.errors import PyforgeError  # noqa: E402
from pyforge.core.roster import STATIONS as _ROSTER  # noqa: E402

STATIONS: tuple[str, ...] = _ROSTER

OUTPUT_NAME = "test-architecture.md"
TBD_TOKEN = "TBD"
GENERATOR_ID = "bmad_tea_playwright.py"
GENERATOR_VERSION = "3.0.0"

_TICKETS = "tickets"
_BREAKDOWN = "tickets.toml"
ID_MAP = "docs/foundry/capability-id-map.yaml"
_LEAF_TYPES = frozenset({"story", "spike", "bug"})

# On-disk Story Coverage Matrix (CAP-5 / Story 19.4 drift gate)
_MATRIX_SECTION = re.compile(
    r"^##\s+Story Coverage Matrix\s*\n+(.*?)(?=\n##\s|\Z)",
    re.MULTILINE | re.DOTALL,
)
_MATRIX_ROW = re.compile(r"^\|([^|\n]*)\|", re.MULTILINE)
_FENCE = re.compile(r"^---[ \t]*(?:\r?\n|\Z)", re.MULTILINE)
_KEY_LINE = re.compile(r"^([A-Za-z_][A-Za-z0-9_-]*)[ \t]*:(?:[ \t]+(.*?))?[ \t]*$")
_BLOCK_ITEM = re.compile(r"^[ \t]*-[ \t]+(.*?)[ \t]*$")
_FLOW_ITEM = re.compile(r"""\s*(?:"((?:[^"\\]|\\.)*)"|'((?:[^']|'')*)'|([^,'"\[\]]+?))\s*(?:,|$)""")
_ID = re.compile(r"^[0-9A-Za-z]+$")


@dataclass(frozen=True)
class Story:
    """One ticket of the initiative: its reference as ``find`` resolves it, its title and its declared surface."""

    id: str
    title: str
    surface: tuple[str, ...] = ()


@dataclass(frozen=True)
class Epic:
    """One epic of the initiative's table, with its tickets; ``id`` is ``""`` for the bucket of tickets no epic holds."""

    id: str
    title: str
    stories: tuple[Story, ...] = ()


@dataclass
class StationInputs:
    slug: str
    project: str
    initiative_dir: Path
    package_tests: Path
    test_files: tuple[Path, ...] = ()
    epics: tuple[Epic, ...] = ()
    stories: tuple[Story, ...] = ()
    fingerprint: str = ""


@dataclass
class GenerateResult:
    project: str
    output_path: Path
    written: bool
    bytes_written: int = 0
    story_count: int = 0
    test_file_count: int = 0
    skipped: bool = False


@dataclass(frozen=True)
class CheckResult:
    project: str
    ok: bool
    output_path: Path
    missing_ids: tuple[str, ...] = ()
    missing_doc: bool = False
    missing_matrix: bool = False
    message: str = ""


# -- the capability ids a title cites ----------------------------------------------------------------------------

# The epic table and the tickets carry the titles the v6 epics file gave them, which cite a capability as v6 did. The
# move wrote each such citation as ``<PREFIX>-CAP-n`` from the id map's ``cited_as`` forms (``scripts/bmad_v7_fold.py``,
# its citation rules: a qualifier, or a list continued after one); the generator reads those forms and writes a title
# the same way. A bare ``CAP-n`` is left as written: the title does not say whose number it is (epic 34's ``CAP-19`` is
# the unifying strategy's, not the station Spec's), and the fold lists such ids rather than guess.
# The script runs where PyYAML is not installed (pyforge-ci), so the map is read as the text it is: one
# ``  - id: "<PREFIX>-CAP-n"`` line and one ``    cited_as: [...]`` flow list of double-quoted strings per row.
_MAP_ID = re.compile(r'^  - id: "([A-Z][A-Z0-9]{0,5}-CAP-\d+)"\s*$')
_MAP_CITED = re.compile(r"^    cited_as: (\[.*\])\s*$")
_CAP = re.compile(r"(?<![A-Za-z0-9_-])CAP-(\d+)(?![0-9]|-[A-Za-z0-9])")
# a citation's qualifier, as the fold reads it back: ``spec-<slug>`` (a colon, a space or a possessive between) or a
# short ``<word>:``; ``spec-<digit>...`` is a story spec's file name, never a qualifier
_QUAL_SPEC = re.compile(r"(?<![A-Za-z0-9_-])(spec-[a-z][a-z0-9]*(?:-[a-z0-9]+)*)[`*]*(?:'s|\u2019s)?[`*]*(?::|\s)\s*[`*(\[]*$")
_QUAL_WORD = re.compile(r"(?<![A-Za-z0-9_-])([a-z][a-z0-9]*(?:-[a-z0-9]+)*):[`*]*$")
# what may stand between two ids of one list: a comma, ``and``, ``or``, a slash, a dash, ``..`` and the like
_LIST_GLUE = re.compile(r"^\s*(?:(?:,\s*)?(?:and|or|to|through)|[,;/&+\u2013\u2014-]|\.\.+|\u2026)?\s*$")


def read_cited_forms(repo_root: Path) -> dict[str, frozenset[str]]:
    """Each form the estate cited a capability by (``STEWRD-CAP-159``, ``CUTOVR-CAP-11``) mapped to the
    prefixed ids that form names, from the id map's rows. ``{}`` when the tree has no map (a kit-built store); a map
    that holds no ``cited_as`` form, or one that is no list, is a failed run."""
    path = repo_root / ID_MAP
    if not path.is_file():
        return {}
    forms: dict[str, set[str]] = {}
    current: str | None = None
    in_rows = False
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if line == "capabilities:":
            in_rows = True
        elif not in_rows:
            continue
        elif (row := _MAP_ID.match(line)) is not None:
            current = row.group(1)
        elif (cited := _MAP_CITED.match(line)) is not None and current is not None:
            try:
                listed = json.loads(cited.group(1))
            except ValueError as exc:
                raise ValueError(f"{ID_MAP}:{number}: cited_as is no list of double-quoted strings: {exc}") from exc
            for form in listed:
                forms.setdefault(str(form), set()).add(current)
    if not forms:
        raise ValueError(f"{ID_MAP} holds no capability row with a cited_as list")
    return {form: frozenset(ids) for form, ids in forms.items()}


def cite_ids(text: str, forms: dict[str, frozenset[str]]) -> str:
    """``text`` with each ``CAP-n`` that names its Spec (by a qualifier before it, or by a list the qualified id
    heads) written as the one prefixed id the map's ``cited_as`` forms give it; every other id stays as written."""
    if not forms or "CAP-" not in text:
        return text
    out: list[str] = []
    last = 0
    head: str | None = None  # the qualifier of the list the previous id was in
    previous_end = 0
    for match in _CAP.finditer(text):
        before = text[: match.start()]
        found = _QUAL_SPEC.search(before) or _QUAL_WORD.search(before)
        if found is not None and not re.match(r"spec-\d", found.group(1)):
            qualifier: str | None = found.group(1)
        elif head is not None and _LIST_GLUE.match(text[previous_end : match.start()]):
            qualifier = head
        else:
            qualifier = None
        head, previous_end = qualifier, match.end()
        if qualifier is None:
            continue
        number = match.group(1)
        ids = {
            prefixed
            for form in (f"{qualifier} CAP-{number}", f"{qualifier}:CAP-{number}")
            for prefixed in forms.get(form, ())
            if prefixed.endswith(f"-CAP-{number}")
        }
        if len(ids) == 1:
            out += [text[last : match.start()], ids.pop()]
            last = match.end()
    return "".join(out) + text[last:] if out else text


def resolve_repo_root(start: Path | None = None) -> Path:
    """Walk parents until the planning store (``pyforge.core.planning_store.store_root``) is found."""
    cur = (start or Path.cwd()).resolve()
    for candidate in (cur, *cur.parents):
        if planning_store.store_root(candidate).is_dir():
            return candidate
    raise FileNotFoundError(f"Could not locate repo root from {cur} (no planning store)")


def station_slug(project: str) -> str:
    return project.removeprefix("pyforge-")


def project_name(slug: str) -> str:
    """``pyforge-<station>`` for a station; an initiative that is no station keeps its own name (``guild``)."""
    short = station_slug(slug)
    return f"pyforge-{short}" if short in _ROSTER else short


def initiatives() -> tuple[str, ...]:
    """What ``--all`` covers: ``STATIONS``, then every initiative of the program that is no station (the guild's)."""
    return (*STATIONS, *(name for name in planning_store.initiatives() if name not in _ROSTER))


def output_path(repo_root: Path, project: str) -> Path:
    return planning_store.initiative_dir(repo_root, station_slug(project)) / OUTPUT_NAME


def inventory_test_files(package_tests: Path) -> tuple[Path, ...]:
    if not package_tests.is_dir():
        return ()
    files = sorted(package_tests.rglob("test_*.py"))
    return tuple(p for p in files if p.is_file())


# -- the declarations the reader does not carry: epic titles and each ticket's surface ---------------------------


def _id(value: object) -> str | None:
    """An id as the ticket tree compares it: digits alone are the number (``6`` and ``"06"`` are one id)."""
    if isinstance(value, bool):
        return None
    if isinstance(value, int):
        return str(value)
    if isinstance(value, str) and _ID.match(value):
        return str(int(value)) if value.isdigit() else value
    return None


def _unquote(raw: str) -> str:
    value = raw.strip()
    if value[:1] == '"':
        try:
            decoded = json.loads(value)
        except ValueError:
            return value.strip('"')
        return decoded if isinstance(decoded, str) else str(decoded)
    if value[:1] == "'":
        end = value.rfind("'")
        return (value[1:end] if end > 0 else value[1:]).replace("''", "'")
    return re.split(r"[ \t]#", value, maxsplit=1)[0].strip()


def _flow_list(raw: str) -> tuple[str, ...]:
    """The items of a one-line ``[a, "b", 'c']`` list."""
    body = raw.strip()
    if not (body.startswith("[") and "]" in body):
        return ()
    try:
        parsed = json.loads(body)
    except ValueError:
        parsed = None
    if isinstance(parsed, list):
        return tuple(str(item) for item in parsed if str(item).strip())
    body = body[1 : body.rindex("]")]
    items: list[str] = []
    for match in _FLOW_ITEM.finditer(body):
        double, single, bare = match.groups()
        if double is not None:
            items.append(json.loads(f'"{double}"'))
        elif single is not None:
            items.append(single.replace("''", "'"))
        elif bare is not None and bare.strip():
            items.append(bare.strip())
    return tuple(items)


def read_frontmatter(path: Path) -> tuple[dict[str, str], tuple[str, ...]] | None:
    """A file's top-level frontmatter scalars and its ``surface:`` list (a flow list on its line or a block list
    below it), or ``None`` when the file has no frontmatter."""
    text = path.read_text(encoding="utf-8-sig")
    opening = _FENCE.match(text)
    if opening is None:
        return None
    closing = _FENCE.search(text, opening.end())
    if closing is None:
        return None
    scalars: dict[str, str] = {}
    surface: list[str] = []
    in_surface = False
    for line in text[opening.end() : closing.start()].splitlines():
        if in_surface:
            item = _BLOCK_ITEM.match(line)
            if item is not None:
                value = _unquote(item.group(1))
                if value:
                    surface.append(value)
                continue
            if line[:1] in (" ", "\t") or not line.strip():
                continue
            in_surface = False
        match = _KEY_LINE.match(line)
        if match is None:
            continue
        key, raw = match.group(1), match.group(2) or ""
        if key == "surface":
            if raw.startswith("["):
                surface.extend(_flow_list(raw))
            elif not raw:
                in_surface = True
            continue
        scalars[key] = _unquote(raw) if raw else ""
    return scalars, tuple(surface)


def read_epics(initiative: Path) -> list[tuple[str, str, str]]:
    """``(id, folder, title)`` for every epic of the initiative's table, in its order."""
    path = initiative / _TICKETS / _BREAKDOWN
    if not path.is_file():
        return []
    try:
        rows = tomllib.loads(path.read_text(encoding="utf-8-sig")).get("epic", [])
    except tomllib.TOMLDecodeError as exc:
        raise ValueError(f"{path}: {exc}") from exc
    out: list[tuple[str, str, str]] = []
    for row in rows if isinstance(rows, list) else []:
        if not isinstance(row, dict):
            continue
        number, folder = _id(row.get("id")), row.get("slug")
        if number is not None and isinstance(folder, str) and folder:
            out.append((number, folder, str(row.get("title", ""))))
    return out


def declared_surfaces(initiative: Path, epics: Sequence[tuple[str, str, str]]) -> dict[str, tuple[str, ...]]:
    """Each ticket's declared surface by reference (``<epic id>.<entry id>``): its story file's, else its plan's.

    A plan joins the ticket its ``ticket`` names, by entry id or by the story file's stem, as ``tickets.py`` joins
    it. A ticket that declares no surface in either file is left out."""
    found: dict[str, tuple[str, ...]] = {}
    for number, folder, _title in epics:
        directory = initiative / _TICKETS / folder / _TICKETS
        if not directory.is_dir():
            continue
        story_surface: dict[str, tuple[str, ...]] = {}
        stems: dict[str, str] = {}
        plans: list[tuple[str, tuple[str, ...]]] = []
        for path in sorted(directory.glob("*.md")):
            read = read_frontmatter(path)
            if read is None:
                continue
            scalars, surface = read
            if scalars.get("type") in _LEAF_TYPES:
                entry = _id(scalars.get("id"))
                if entry is not None:
                    stems[path.stem] = entry
                    story_surface[entry] = surface
            elif "ticket" in scalars:
                plans.append((scalars["ticket"], surface))
        plan_surface: dict[str, tuple[str, ...]] = {}
        for ticket, surface in plans:
            entry = _id(ticket) or stems.get(ticket)
            if entry is not None:
                plan_surface[entry] = surface
        for entry in sorted({*story_surface, *plan_surface}):
            surface = story_surface.get(entry) or plan_surface.get(entry) or ()
            if surface:
                found[f"{number}.{entry}"] = surface
    return found


def _sort_key(ref: str) -> tuple:
    return tuple((0, int(part), "") if part.isdigit() else (1, 0, part) for part in ref.split("."))


def group_epics(stories: Sequence[Story], epics: Sequence[tuple[str, str, str]]) -> tuple[Epic, ...]:
    """The initiative's epics in their table's order, each with its tickets; tickets no listed epic holds go last."""
    by_epic: dict[str, list[Story]] = {number: [] for number, _folder, _title in epics}
    orphan: list[Story] = []
    for story in stories:
        head = story.id.split(".", 1)[0] if "." in story.id else None
        if head is not None and head in by_epic:
            by_epic[head].append(story)
        else:
            orphan.append(story)
    out = [Epic(id=number, title=title, stories=tuple(by_epic[number])) for number, _folder, title in epics]
    if orphan:
        out.append(Epic(id="", title="Tickets no epic of the table holds", stories=tuple(orphan)))
    return tuple(out)


def assess_risk(epics: Sequence[Epic]) -> dict[str, list[str]]:
    keywords = {
        "high": ("webhook", "auth", "security", "concurrent", "evidence", "credential"),
        "medium": ("cli", "api", "storage", "performance", "orchestration", "pipeline"),
        "low": ("help", "doc", "tooltip", "logging", "readme"),
    }
    risk_map: dict[str, list[str]] = {"high": [], "medium": [], "low": []}
    for epic in epics:
        if not epic.id:
            continue
        text = (epic.title + " " + " ".join(s.title for s in epic.stories)).lower()
        placed = False
        for level in ("high", "medium", "low"):
            if any(k in text for k in keywords[level]):
                risk_map[level].append(f"Epic {epic.id}: {epic.title}")
                placed = True
                break
        if not placed:
            risk_map["medium"].append(f"Epic {epic.id}: {epic.title}")
    return risk_map


def _level_for_test(path: Path) -> str:
    parts = {p.lower() for p in path.parts}
    for level in ("unit", "integration", "contract", "meta", "e2e", "performance", "oracle"):
        if level in parts:
            return level
    return "unit"


def _stories_linked_to_test(path: Path, stories: Sequence[Story]) -> list[str]:
    """Heuristic: story id appears in the filename (e.g. test_1_2_*, test_story_19_1_*).

    A story's token (``1.2`` -> ``1_2``) counts only as whole ``_``-separated parts of the stem, so ``1_1`` does not
    match ``11_1``. Matching contiguous parts gives the same answer as the bounded regex
    ``(?:^|_)(?:story_)?<token>(?:_|$)`` without compiling one pattern per story and file: for marshal (558 stories,
    307 test files) those 342,612 compilations overflowed ``re``'s cache and were 95% of the render.
    """
    parts = path.stem.lower().replace("-", "_").split("_")
    linked: list[str] = []
    windows: dict[int, set[tuple[str, ...]]] = {}
    for story in stories:
        token = tuple(story.id.lower().replace(".", "_").split("_"))
        width = len(token)
        if width not in windows:
            windows[width] = {tuple(parts[i : i + width]) for i in range(len(parts) - width + 1)}
        if token in windows[width]:
            linked.append(story.id)
    return linked


def link_tests(station: StationInputs, repo_root: Path) -> dict[str, list[str]]:
    """Each test file's repository path mapped to the tickets it is linked to: by its name (``_stories_linked_to_test``)
    or by a ticket's declared surface naming the file, in the tickets' order."""
    by_surface: dict[str, set[str]] = {}
    for story in station.stories:
        for entry in story.surface:
            by_surface.setdefault(entry, set()).add(story.id)
    links: dict[str, list[str]] = {}
    for path in station.test_files:
        rel = path.relative_to(repo_root).as_posix()
        named = set(_stories_linked_to_test(path, station.stories)) | by_surface.get(rel, set())
        links[rel] = [s.id for s in station.stories if s.id in named]
    return links


def _fingerprint(stories: Sequence[Story], epics: Sequence[Epic], test_files: Sequence[Path], repo_root: Path) -> str:
    h = hashlib.sha256()
    for epic in epics:
        h.update(f"epic\0{epic.id}\0{epic.title}\0".encode("utf-8"))
    for story in stories:
        h.update(f"story\0{story.id}\0{story.title}\0".encode("utf-8"))
        for entry in story.surface:
            h.update(f"surface\0{entry}\0".encode("utf-8"))
    for path in test_files:
        rel = path.relative_to(repo_root).as_posix()
        h.update(rel.encode("utf-8"))
        h.update(b"\0")
    return h.hexdigest()[:16]


def load_station(repo_root: Path, project: str) -> StationInputs:
    """Read one initiative: its tickets through ``pyforge.core.ticket_tree.read_statuses``, its epic table and each
    ticket's declared surface, and the station package's test files. An initiative with no ticket loads with no
    story; ``generate_station`` decides what that means."""
    slug = station_slug(project)
    initiative = planning_store.initiative_dir(repo_root, slug)
    package_tests = repo_root / "src" / "shared" / "packages" / f"pyforge-{slug}" / "tests"
    if not initiative.is_dir():
        raise FileNotFoundError(f"Missing initiative for {project}: {initiative}")
    rows = ticket_tree.read_statuses(repo_root, slug)
    forms = read_cited_forms(repo_root)
    table = [(number, folder, cite_ids(title, forms)) for number, folder, title in read_epics(initiative)]
    surfaces = declared_surfaces(initiative, table)
    stories = tuple(
        sorted(
            (
                Story(id=row.ref, title=cite_ids(row.title, forms), surface=surfaces.get(row.ref, ()))
                for row in rows
            ),
            key=lambda s: _sort_key(s.id),
        )
    )
    epics = group_epics(stories, table)
    test_files = inventory_test_files(package_tests)
    return StationInputs(
        slug=slug,
        project=project,
        initiative_dir=initiative,
        package_tests=package_tests,
        test_files=test_files,
        epics=epics,
        stories=stories,
        fingerprint=_fingerprint(stories, epics, test_files, repo_root),
    )


def render_document(station: StationInputs, repo_root: Path) -> str:
    risk = assess_risk(station.epics)
    display = station.project.replace("pyforge-", "").title()
    lines: list[str] = [
        "---",
        f'title: "Test Architecture — {station.project}"',
        "type: test-architecture",
        f"generator: {GENERATOR_ID}",
        f"generator_version: {GENERATOR_VERSION}",
        "status: generated",
        f"station: {station.slug}",
        f"source_fingerprint: {station.fingerprint}",
        f"story_count: {len(station.stories)}",
        f"test_file_count: {len(station.test_files)}",
        'coverage_target_unit: ">=80%"',
        'coverage_target_integration: ">=70%"',
        "---",
        "",
        f"# Test Architecture — PyForge {display}",
        "",
        "This document is **machine-generated** by "
        f"`{GENERATOR_ID}` (v{GENERATOR_VERSION}). "
        "Do not hand-edit; re-run the generator after tickets or tests change.",
        "",
        "## Executive Summary",
        "",
        f"- **Station:** `{station.project}`",
        "- **Source:** the initiative's ticket tree (`pyforge.core.ticket_tree`), and each ticket's declared surface",
        f"- **Stories parsed:** {len(station.stories)}",
        f"- **Epics parsed:** {sum(1 for e in station.epics if e.id)}",
        f"- **Test files inventoried:** {len(station.test_files)} under `src/shared/packages/pyforge-{station.slug}/tests/`",
        "- **Frameworks:** pytest (unit/integration/meta) + Playwright where present",
        "- **Coverage targets:** unit ≥80%, integration ≥70% (gated by Story 19.3)",
        f"- **Source fingerprint:** `{station.fingerprint}`",
        "",
        "## Risk Assessment",
        "",
    ]

    for level in ("high", "medium", "low"):
        label = level.title()
        lines.append(f"### {label}-risk epics")
        lines.append("")
        items = risk[level]
        if items:
            lines.extend(f"- {item}" for item in items)
        else:
            lines.append("- none observed")
        lines.append("")

    links = link_tests(station, repo_root)
    lines.extend(
        [
            "## Test Inventory",
            "",
            "| Relative path | Level | Linked stories |",
            "|---------------|-------|----------------|",
        ]
    )
    if station.test_files:
        for path in station.test_files:
            rel = path.relative_to(repo_root).as_posix()
            linked = links[rel]
            link_cell = ", ".join(linked) if linked else "none observed"
            lines.append(f"| `{rel}` | {_level_for_test(path)} | {link_cell} |")
    else:
        lines.append("| none observed | — | — |")
    lines.append("")

    lines.extend(
        [
            "## Story Coverage Matrix",
            "",
            "| Story | Title | Linked test files |",
            "|-------|-------|-------------------|",
        ]
    )
    by_story: dict[str, list[str]] = {s.id: [] for s in station.stories}
    for rel, linked in links.items():
        for sid in linked:
            by_story[sid].append(rel)

    for story in station.stories:
        title = story.title.replace("|", "\\|")
        if len(title) > 80:
            title = title[:77] + "..."
        files = by_story[story.id]
        file_cell = ", ".join(f"`{f}`" for f in files) if files else "none observed"
        lines.append(f"| {story.id} | {title} | {file_cell} |")
    lines.append("")

    lines.extend(
        [
            "## Quality Gates",
            "",
            "| Gate | Target | Enforcement |",
            "|------|--------|-------------|",
            "| Unit coverage | ≥80% | Story 19.3 CI gate |",
            "| Integration coverage | ≥70% | Story 19.3 CI gate |",
            "| Forbidden placeholder token | zero occurrences | this generator (hard fail) |",
            "| Idempotent regen | byte-identical on unchanged tree | FR-132 |",
            "| Story-id coverage drift | every ticket of the initiative in matrix | `--check` (CAP-5 / Story 19.4) |",
            "",
            "## Regeneration",
            "",
            "```bash",
            f"python scripts/{GENERATOR_ID} --project {station.project}",
            f"python scripts/{GENERATOR_ID} --all",
            f"python scripts/{GENERATOR_ID} --project {station.project} --check",
            f"python scripts/{GENERATOR_ID} --all --check",
            "```",
            "",
        ]
    )

    body = "\n".join(lines)
    if not body.endswith("\n"):
        body += "\n"
    # Ticket titles sometimes embed the forbidden placeholder; never let it through.
    return sanitize_tbd(body)


def sanitize_tbd(text: str) -> str:
    """Replace literal TBD tokens so a delivered document never contains them."""
    return text.replace(TBD_TOKEN, "unspecified")


def assert_no_tbd(document: str, *, project: str) -> None:
    if TBD_TOKEN in document:
        raise ValueError(f"Failed run for {project}: output contains forbidden token {TBD_TOKEN!r}")


def write_document(path: Path, document: str) -> int:
    path.parent.mkdir(parents=True, exist_ok=True)
    data = document.encode("utf-8")
    path.write_bytes(data)
    return len(data)


def scaffold_optional(station: StationInputs) -> None:
    """Opt-in only: create empty fixture dirs under the package tests tree."""
    root = station.package_tests
    for sub in ("unit", "integration", "e2e", "fixtures"):
        (root / sub).mkdir(parents=True, exist_ok=True)


def generate_station(
    repo_root: Path,
    project: str,
    *,
    scaffold: bool = False,
    dry_run: bool = False,
) -> GenerateResult:
    """Write the initiative's ``test-architecture.md``. A station whose initiative holds no ticket is refused (no
    placeholder document); an initiative that is no station and holds no ticket is skipped and gets no matrix."""
    station = load_station(repo_root, project)
    out = station.initiative_dir / OUTPUT_NAME
    if not station.stories:
        if station.slug in _ROSTER:
            raise ValueError(f"No stories read for {project} — refusing to emit a placeholder document")
        return GenerateResult(project=project, output_path=out, written=False, skipped=True)
    document = render_document(station, repo_root)
    assert_no_tbd(document, project=project)
    written = False
    nbytes = 0
    if not dry_run:
        if scaffold:
            scaffold_optional(station)
        nbytes = write_document(out, document)
        written = True
    return GenerateResult(
        project=project,
        output_path=out,
        written=written,
        bytes_written=nbytes,
        story_count=len(station.stories),
        test_file_count=len(station.test_files),
    )


def generate_all(
    repo_root: Path,
    *,
    scaffold: bool = False,
    dry_run: bool = False,
    stations: Sequence[str] | None = None,
) -> list[GenerateResult]:
    results: list[GenerateResult] = []
    for slug in initiatives() if stations is None else stations:
        results.append(
            generate_station(
                repo_root,
                project_name(slug),
                scaffold=scaffold,
                dry_run=dry_run,
            )
        )
    return results


def parse_matrix_story_ids(document: str) -> set[str] | None:
    """Return the ticket references in the first column of the on-disk Story Coverage Matrix, or None if absent."""
    match = _MATRIX_SECTION.search(document)
    if not match:
        return None
    cells = [m.group(1).strip() for m in _MATRIX_ROW.finditer(match.group(1))]
    # The first two rows are the table's header and its separator.
    return {cell for cell in cells[2:] if cell}


def check_station(repo_root: Path, project: str) -> CheckResult:
    """Compare the initiative's ticket references to the on-disk Story Coverage Matrix (CAP-5).

    Does not require full-document byte equality — only that every ticket
    reference appears as a matrix row. TBD in the on-disk document is
    a hard fail (same Always rule as generate). An initiative that is no
    station and holds no ticket has no matrix to check.
    """
    station = load_station(repo_root, project)
    out = station.initiative_dir / OUTPUT_NAME
    if not station.stories and station.slug not in _ROSTER:
        return CheckResult(
            project=project, ok=True, output_path=out, message=f"OK {project}: holds no story, no matrix"
        )
    if not out.is_file():
        msg = f"DRIFT {project}: missing {out}"
        return CheckResult(
            project=project,
            ok=False,
            output_path=out,
            missing_doc=True,
            message=msg,
        )
    try:
        text = out.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        msg = f"DRIFT {project}: cannot read {out}: {exc}"
        return CheckResult(
            project=project,
            ok=False,
            output_path=out,
            message=msg,
        )
    if TBD_TOKEN in text:
        msg = f"DRIFT {project}: TBD in {out}"
        return CheckResult(
            project=project,
            ok=False,
            output_path=out,
            message=msg,
        )
    matrix_ids = parse_matrix_story_ids(text)
    if matrix_ids is None:
        msg = f"DRIFT {project}: no Story Coverage Matrix in {out}"
        return CheckResult(
            project=project,
            ok=False,
            output_path=out,
            missing_matrix=True,
            message=msg,
        )
    expected = {s.id for s in station.stories}
    missing = tuple(sorted(expected - matrix_ids, key=_sort_key))
    if missing:
        missing_list = ", ".join(missing)
        msg = f"DRIFT {project}: missing story id(s) in matrix: {missing_list}"
        return CheckResult(
            project=project,
            ok=False,
            output_path=out,
            missing_ids=missing,
            message=msg,
        )
    return CheckResult(
        project=project,
        ok=True,
        output_path=out,
        message=f"OK {project}: {len(expected)} story ids covered",
    )


def check_all(
    repo_root: Path,
    *,
    stations: Sequence[str] | None = None,
) -> list[CheckResult]:
    results: list[CheckResult] = []
    for slug in initiatives() if stations is None else stations:
        project = project_name(slug)
        try:
            results.append(check_station(repo_root, project))
        except (FileNotFoundError, ValueError, OSError, PyforgeError) as exc:
            results.append(
                CheckResult(
                    project=project,
                    ok=False,
                    output_path=planning_store.initiative_dir(repo_root, station_slug(project)) / OUTPUT_NAME,
                    message=f"DRIFT {project}: {exc}",
                )
            )
    return results


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Generate BMAD TEA test-architecture.md for PyForge stations "
            "(FR-129 / FR-132). TBD in output is a hard failure. "
            "Use --check for CAP-5 story-id drift against the on-disk matrix."
        )
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument(
        "--project",
        help="Single project (e.g. pyforge-scribe or scribe; guild for the guild initiative)",
    )
    group.add_argument(
        "--all",
        action="store_true",
        help=f"Generate for all {len(STATIONS)} stations, and any other initiative that holds a ticket",
    )
    parser.add_argument(
        "--repo-root",
        type=Path,
        default=None,
        help="Repository root (default: discover from cwd)",
    )
    parser.add_argument(
        "--scaffold",
        action="store_true",
        help="Opt-in: create empty unit/integration/e2e/fixtures dirs (default: off)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Render and validate without writing",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help=(
            "Drift gate: exit 1 if any ticket of an initiative is absent from its on-disk "
            "Story Coverage Matrix (or the doc/matrix is missing). Does not write."
        ),
    )
    # Legacy aliases kept so old call sites keep working
    parser.add_argument("--epics", help=argparse.SUPPRESS)
    parser.add_argument("--architecture", help=argparse.SUPPRESS)
    parser.add_argument("--output-dir", help=argparse.SUPPRESS)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    try:
        repo_root = args.repo_root.resolve() if args.repo_root else resolve_repo_root()
        if args.check:
            if args.all:
                check_results = check_all(repo_root)
            else:
                check_results = [check_station(repo_root, project_name(args.project))]
            exit_code = 0
            for result in check_results:
                if result.ok:
                    print(result.message)
                else:
                    print(result.message, file=sys.stderr)
                    exit_code = 1
            return exit_code

        if args.all:
            results = generate_all(repo_root, scaffold=args.scaffold, dry_run=args.dry_run)
        else:
            results = [
                generate_station(
                    repo_root,
                    project_name(args.project),
                    scaffold=args.scaffold,
                    dry_run=args.dry_run,
                )
            ]
    except (FileNotFoundError, ValueError, OSError, PyforgeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    for result in results:
        if result.skipped:
            print(f"skipped {result.project}: holds no story, so no matrix")
            continue
        action = "dry-run" if args.dry_run else "wrote"
        print(
            f"✅ {action} {result.output_path} "
            f"({result.story_count} stories, {result.test_file_count} test files, "
            f"{result.bytes_written} bytes)"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
