#!/usr/bin/env python3
"""Mint Stories on the BMAD v7 ticket store from short YAML specs (marshal Story 139.30, MARSHL-CAP-307).

One command takes one spec file per Story and, for each, builds the entry in the converted-entry form, adds it with
the store's own ``tickets.py add``, checks the printed ref against the ref the spec expects, and appends one Dream
entry per station for the Stories it minted. Afterwards it runs ``tickets.py status`` and ``trace`` and doctor's
forward-dependency source and reports each problem that is new.

    python scripts/mint_story.py [--dry-run] [--date YYYY-MM-DD] SPEC.yaml [SPEC.yaml ...]

The spec's keys are in ``scripts/mint_story_template.yaml``. Everything that can be refused is refused before anything
is written (exit 2, one JSON object on stderr naming each problem), against the store's own answers (``tickets.py
status`` and ``trace``, through ``pyforge.core.ticket_tree``) and the specs of the same run, in order:

* a spec has an unknown key (``status``, ``blocked``, ``id`` and ``ledger_key`` are none of the command's), a missing key
  or a value of the wrong shape;
* the epic is no epic of the station's initiative, or ``expect`` is not the ref the epic's next id gives;
* a ``covers`` id is not one the epic declares (``trace``'s ``declared_ids``, a sub-id as ``tickets.py`` resolves it);
* an ``after`` item names nothing in the tree, or is a forward wait: it waits on a ticket of an epic listed later that
  is not ``done``, which doctor's forward-dependency source judges FAIL for an entry that is still actionable;
* a note that starts ``needs:`` does not name a ticket that exists (marshal reads every such note as a ticket
  dependency, ``pyforge.marshal.core.spec_deps``); a note on a gate that is no ticket starts ``gated:``;
* the station's Dream is missing, or already holds the entry's heading.

The command writes no ``status`` and no ``blocked``: ``tickets.py add`` has no such key, a spec that gives one is
refused, and the command never runs ``tickets.py mark``, so a new entry reads ``planned`` until the lead marks it.
``--dry-run`` stops after the checks. Run it from the repository root in the session environment (``pixi run -e
pyforge-guild python scripts/mint_story.py ...``), with ``UV_OFFLINE=1`` offline: ``tickets.py`` runs through ``uv run``.
Paths come from ``pyforge.core.planning_store``, the reads and the script's runs from ``pyforge.core.ticket_tree``, and
every process from ``pyforge.core.process``.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path
from typing import Any

import yaml

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parent
_PACKAGES = REPO_ROOT / "src" / "shared" / "packages"
for _name in ("pyforge-core", "pyforge-marshal"):
    _source = _PACKAGES / _name / "src"
    if _source.is_dir() and str(_source) not in sys.path:
        sys.path.append(str(_source))

from pyforge.core import planning_store, ticket_tree  # noqa: E402
from pyforge.core.atomic_write import atomic_write_text  # noqa: E402
from pyforge.core.errors import PyforgeError  # noqa: E402
from pyforge.core.process import PosixProcess, ProcessError  # noqa: E402
from pyforge.core.roster import STATIONS, long_form  # noqa: E402
from pyforge.marshal.core import spec_deps  # noqa: E402

EXIT_OK = 0
EXIT_PROBLEM = 1  # minted, and a check afterwards reports a new problem; or a write failed part-way
EXIT_REFUSED = 2  # refused before anything was written

_TICKETS = "tickets"
_DREAMS = Path("docs") / "dreams"
_LEAF_TYPES = ("story", "spike", "bug")
_RISKS = ("low", "medium", "high")
_SUB_ID = re.compile(r"^(.+)\.[0-9]+$")  # tickets.py SUB_ID_RE: `MARSHL-CAP-307.2` resolves as `MARSHL-CAP-307`
_STORY_LINES = ("as", "want", "so")
_NOT_THE_COMMANDS = ("status", "blocked", "id", "ledger_key", "hitl", "plan", "mark")
_ONE_LINE = (
    "station",
    "epic",
    "expect",
    "title",
    "summary",
    "effort",
    "fr_ad",
    "surface",
    "given",
    "when",
    "then",
    "risk",
)
_OPTIONAL = ("type", "kind", "deps", "flag", "status_note", "dream_heading")
_KEYS = (*_ONE_LINE, *_OPTIONAL, "story", "also", "covers", "after", "notes", "dream")


class MintRefused(PyforgeError):
    """The specs cannot be minted as given; nothing was written. ``problems`` names each one."""

    def __init__(self, problems: Sequence[str]) -> None:
        super().__init__("; ".join(problems))
        self.problems = list(problems)


class MintFailed(PyforgeError):
    """A write failed after the checks passed (``tickets.py add`` refused, or printed another ref)."""


# -- the spec --------------------------------------------------------------------------------------------------------


@dataclass(frozen=True)
class Spec:
    """One Story's spec, shaped. ``station`` is in its short form, ``epic`` an id or a slug as the spec gave it."""

    source: str
    station: str
    epic: str
    expect: str
    type: str
    title: str
    summary: str
    story: Mapping[str, str]
    kind: str
    effort: str
    deps: str
    fr_ad: str
    flag: str
    surface: str
    given: str
    when: str
    then: str
    also: tuple[str, ...]
    covers: tuple[str, ...]
    after: tuple[int | str, ...]
    risk: str
    notes: tuple[str, ...]
    status_note: str | None
    dream: str
    dream_heading: str | None


def _station(name: str) -> str | None:
    if name in STATIONS:
        return name
    return next((short for short in STATIONS if name == long_form(short)), None)


def _text(raw: Mapping[str, Any], key: str, where: str, problems: list[str], *, one_line: bool = True) -> str:
    """The text of ``key``, stripped; a problem when it is missing, is not a string (quote what YAML reads as a number,
    as ``expect: "139.30"``) or runs over a line where the entry keeps one."""
    value = raw.get(key)
    if not isinstance(value, str) or not value.strip():
        problems.append(f"{where}: `{key}` is missing or not a string (quote a value YAML reads as a number)")
        return ""
    text = value.strip()
    if one_line and "\n" in text:
        problems.append(f"{where}: `{key}` is one line of the entry: fold it (`>-`) rather than break it")
    return text


def _list(raw: Mapping[str, Any], key: str, where: str, problems: list[str], *, ids: bool = False) -> list[Any]:
    """A list of strings (and, for ``after``, of integers); ``also`` may be one string."""
    value = raw.get(key)
    if value is None:
        return []
    if isinstance(value, str) and key == "also":
        value = [value]
    allowed = (str, int) if ids else (str,)
    if not isinstance(value, list) or not all(
        isinstance(item, allowed) and not isinstance(item, bool) and str(item).strip() for item in value
    ):
        problems.append(f"{where}: `{key}` is a list of {'ids and strings' if ids else 'strings'}")
        return []
    return [item.strip() if isinstance(item, str) else item for item in value]


def parse_spec(raw: object, source: str) -> tuple[Spec | None, list[str]]:
    """The ``Spec`` a loaded YAML document gives, or ``None`` and every problem with its shape."""
    if not isinstance(raw, dict):
        return None, [f"{source}: a spec is one YAML mapping"]
    problems: list[str] = []
    for key in raw:
        if key in _NOT_THE_COMMANDS:
            problems.append(
                f"{source}: `{key}` is not a key of a spec: the command writes no status and never marks or blocks "
                "a ticket"
            )
        elif key not in _KEYS:
            problems.append(f"{source}: unknown key `{key}`")
    if isinstance(raw.get("epic"), int) and not isinstance(raw.get("epic"), bool):
        raw = {**raw, "epic": str(raw["epic"])}
    text = {key: _text(raw, key, source, problems) for key in _ONE_LINE}
    optional = {key: _text(raw, key, source, problems) if raw.get(key) is not None else "" for key in _OPTIONAL}
    story_raw = raw.get("story")
    story: dict[str, str] = {}
    if not isinstance(story_raw, dict) or set(story_raw) != set(_STORY_LINES):
        problems.append(f"{source}: `story` is a mapping of exactly `as`, `want` and `so`")
    else:
        for line, lead in zip(_STORY_LINES, ("As", "I want", "So that"), strict=True):
            story[line] = _text(story_raw, line, f"{source} story", problems)
            if story[line].startswith(f"{lead} "):
                problems.append(f"{source}: story `{line}` starts with `{lead}`: leave it out, the command writes it")
    dream = _text(raw, "dream", source, problems, one_line=False)
    also = _list(raw, "also", source, problems)
    covers = _list(raw, "covers", source, problems)
    if not covers:
        problems.append(f"{source}: `covers` names at least one capability")
    after = _list(raw, "after", source, problems, ids=True)
    notes = _list(raw, "notes", source, problems)
    station = _station(text["station"]) if text["station"] else None
    if text["station"] and station is None:
        problems.append(f"{source}: `station` {text['station']!r} is no station of the roster")
    if text["risk"] and text["risk"] not in _RISKS:
        problems.append(f"{source}: `risk` is one of {', '.join(_RISKS)}")
    kind = optional["kind"] or "chore"
    leaf = optional["type"] or "story"
    if leaf not in _LEAF_TYPES:
        problems.append(f"{source}: `type` is one of {', '.join(_LEAF_TYPES)}")
    flag = optional["flag"] or ("none (type chore)" if kind == "chore" else "")
    if not flag:
        problems.append(f"{source}: a `{kind}` Story gives its `flag` line")
    if problems or station is None:
        return None, problems
    return (
        Spec(
            source=source,
            station=station,
            epic=text["epic"],
            expect=text["expect"],
            type=leaf,
            title=text["title"],
            summary=text["summary"],
            story=story,
            kind=kind,
            effort=text["effort"],
            deps=optional["deps"] or "none",
            fr_ad=text["fr_ad"],
            flag=flag,
            surface=text["surface"],
            given=text["given"],
            when=text["when"],
            then=text["then"],
            also=tuple(also),
            covers=tuple(covers),
            after=tuple(after),
            risk=text["risk"],
            notes=tuple(notes),
            status_note=optional["status_note"] or None,
            dream=dream,
            dream_heading=optional["dream_heading"] or None,
        ),
        [],
    )


def load_spec(path: Path) -> tuple[Spec | None, list[str]]:
    """Read one spec file; a file that is not YAML is a problem of its own."""
    try:
        raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError) as exc:
        return None, [f"{path}: cannot be read as YAML ({exc})"]
    return parse_spec(raw, str(path))


# -- the entry and the Dream lines -----------------------------------------------------------------------------------


def _sentence(text: str) -> str:
    return text if text.endswith((".", "!", "?")) else f"{text}."


def build_description(spec: Spec, today: str) -> str:
    """The entry's description in the converted-entry form: the summary, the three story lines, the metadata lines,
    ``Given`` / ``When`` / ``Then`` / ``And``, and the status line."""
    note = spec.status_note or f"minted on {today}; not released: only the operator releases a Story of the move"
    story = f"As {spec.story['as']},\nI want {spec.story['want']},\nSo that {_sentence(spec.story['so'])}"
    lines = [
        f"{spec.summary}\n\n{story}\n",
        f"**Type:** {spec.kind} • **Effort:** {spec.effort} • **Deps:** {spec.deps} • **FR/AD:** {spec.fr_ad}",
        f"**Flag:** {spec.flag}",
        f"**Surface:** {spec.surface}",
        f"**Given** {spec.given}",
        f"**When** {spec.when}",
        f"**Then** {spec.then}",
        *(f"**And** {line}" for line in spec.also),
        f"**Status:** backlog ({note})",
    ]
    return "\n".join(lines)


def build_entry(spec: Spec, today: str) -> dict[str, Any]:
    """The JSON object ``tickets.py add`` reads on stdin. It holds no ``status`` and no ``id``."""
    return {
        "type": spec.type,
        "title": spec.title,
        "description": build_description(spec, today),
        "verify": spec.then,
        "covers": list(spec.covers),
        "after": list(spec.after),
        "hitl": False,
        "risk": spec.risk,
        "notes": list(spec.notes),
    }


def _epics_phrase(ids: Sequence[str]) -> str:
    return f"Epic {ids[0]}" if len(ids) == 1 else f"Epics {', '.join(ids[:-1])} and {ids[-1]}"


def dream_path(root: Path, station: str) -> Path:
    """The station's living Dream, ``docs/dreams/pyforge-<station>.md``."""
    return Path(root) / _DREAMS / f"{long_form(station)}.md"


def build_dream_entry(station: str, specs: Sequence[Spec], epic_ids: Mapping[str, str], today: str) -> str:
    """One Dream entry for ``station``: each Story by ref, epic and title with the spec's own text, the release line and
    the owner line. ``epic_ids`` maps a spec's ``expect`` to its epic's id. The heading is the first ``dream_heading``
    a spec gives, else one Story by ref and title, else the count and the refs."""
    heading = next((spec.dream_heading for spec in specs if spec.dream_heading), None)
    if heading is None:
        if len(specs) == 1:
            heading = f"Story {specs[0].expect} is minted: {specs[0].title}"
        else:
            heading = f"{len(specs)} Stories minted for {station}: {', '.join(spec.expect for spec in specs)}"
    items = []
    for number, spec in enumerate(specs, start=1):
        body = "\n".join(f"   {line}" if line else "" for line in spec.dream.splitlines())
        items.append(f"{number}. **Story {spec.expect}** (Epic {epic_ids[spec.expect]}): {spec.title}\n{body}")
    epics = list(dict.fromkeys(epic_ids[spec.expect] for spec in specs))
    covers = list(dict.fromkeys(cover for spec in specs for cover in spec.covers))
    return (
        f"## {today} — {heading}\n\n"
        + "\n\n".join(items)
        + "\n\nEach is minted `backlog`; only the operator releases a Story of the move.\n\n"
        + f"Owner `spec-{long_form(station)}` ({_epics_phrase(epics)}; {', '.join(covers)}).\n"
    )


# -- the store's own tool --------------------------------------------------------------------------------------------


def _error_text(stderr: str) -> str:
    for line in reversed(stderr.splitlines()):
        try:
            payload = json.loads(line)
        except ValueError:
            continue
        error = payload.get("error") if isinstance(payload, dict) else None
        if isinstance(error, str):
            return error
    return stderr.strip()


def add_entry(process: PosixProcess, root: Path, folder: Path, entry: Mapping[str, Any]) -> dict[str, Any]:
    """``tickets.py add`` on an epic's folder with ``entry`` on stdin, run as ``pyforge.core.ticket_tree`` runs the
    script: the one JSON object it prints."""
    argv = ["uv", "run", str(planning_store.tickets_script(root)), "--project-root", str(root), "add", str(folder)]
    try:
        done = process.run_bytes(argv, cwd=root, input=json.dumps(entry, ensure_ascii=False).encode("utf-8"))
    except ProcessError as exc:
        raise MintFailed(f"tickets.py add could not run: {exc}") from exc
    out, err = done.stdout.decode("utf-8", errors="replace"), done.stderr.decode("utf-8", errors="replace")
    if done.returncode != 0:
        raise MintFailed(_error_text(err) or out.strip() or f"tickets.py add exited {done.returncode}")
    try:
        payload = json.loads(out)
    except ValueError as exc:
        raise MintFailed(f"tickets.py add printed no JSON object: {out[:200]!r}") from exc
    if not isinstance(payload, dict) or not isinstance(payload.get("ref"), str):
        raise MintFailed(f"tickets.py add printed no ref: {out[:200]!r}")
    return payload


# -- what the store says before anything is written ------------------------------------------------------------------


@dataclass
class StationView:
    """One initiative as ``tickets.py status`` and ``trace`` report it, and the Stories this run has minted into it."""

    station: str
    status: dict[str, Any]
    trace: dict[str, Any]
    taken: dict[str, int] = field(default_factory=dict)  # an epic's slug to the ids this run has taken from it
    minted: dict[str, str] = field(default_factory=dict)  # a ref this run has minted to its epic's slug

    @property
    def epics(self) -> list[dict[str, Any]]:
        return list(self.status.get("epics", []))

    def epic(self, given: str) -> dict[str, Any] | None:
        return next((e for e in self.epics if str(e.get("id")) == given or e.get("slug") == given), None)

    def next_ref(self, epic: Mapping[str, Any]) -> str:
        return f"{epic['id']}.{int(epic['next_id']) + self.taken.get(epic['slug'], 0)}"

    def declared(self, epic: Mapping[str, Any]) -> set[str]:
        for item in self.trace.get("epics", []):
            if item.get("folder") == epic["folder"]:
                return {str(i) for i in item.get("declared_ids", [])}
        return set()

    def statuses(self) -> dict[str, tuple[str, str]]:
        """Each ticket's ref to its epic's slug and its status, the Stories of this run included (``planned``)."""
        out = {str(t["ref"]): (str(t["epic"]), str(t.get("status", ""))) for t in self.status.get("tickets", [])}
        out.update({ref: (slug, "planned") for ref, slug in self.minted.items()})
        return out

    def record(self, epic: Mapping[str, Any]) -> None:
        """What the specs after this one see: the ref is taken, and a ``planned`` ticket stands on it."""
        self.minted[self.next_ref(epic)] = str(epic["slug"])
        self.taken[epic["slug"]] = self.taken.get(epic["slug"], 0) + 1


def _number(text: str) -> str:
    return str(int(text)) if text.isdigit() else text


def _after_target(item: object, own: Mapping[str, Any], view: StationView) -> tuple[str, str] | None:
    """What one ``after`` item waits on, as doctor's forward-dependency source reads it: ``("entry", ref)`` or
    ``("epic", slug)``, or ``None`` when it names nothing in the tree."""
    refs = view.statuses()
    slugs = {str(e["id"]): str(e["slug"]) for e in view.epics}
    text = str(item).strip()
    if text.isdigit():
        ref = f"{own['id']}.{_number(text)}"
        return ("entry", ref) if ref in refs else None
    if text in slugs.values():
        return ("epic", text)
    head, dot, tail = text.partition(".")
    if not dot:
        return None
    if tail == "*":
        slug = slugs.get(_number(head))
        return ("epic", slug) if slug is not None else None
    ref = f"{_number(head)}.{_number(tail)}"
    return ("entry", ref) if ref in refs else None


def forward_waits(spec: Spec, own: Mapping[str, Any], view: StationView) -> tuple[list[str], list[str]]:
    """``(waits, unresolved)`` for the Story's ``after``. A Story is minted last in its epic, so a wait is forward when
    its target is in an epic listed later and is not ``done`` (for an epic: has an entry that is not, or none)."""
    order = {str(e["slug"]): index for index, e in enumerate(view.epics)}
    here = order[str(own["slug"])]
    refs = view.statuses()
    forward: list[str] = []
    unresolved: list[str] = []
    for item in spec.after:
        target = _after_target(item, own, view)
        if target is None:
            unresolved.append(str(item))
            continue
        kind, key = target
        if kind == "entry":
            slug, status = refs[key]
            if order.get(slug, -1) > here and status != "done":
                forward.append(f"{key} ({status or 'backlog'})")
        elif order.get(key, -1) > here:
            members = [status for slug, status in refs.values() if slug == key]
            open_ = sorted({status or "backlog" for status in members if status != "done"})
            if open_ or not members:
                forward.append(f"{key} ({', '.join(open_) or 'no entry'})")
    return forward, unresolved


def _resolves(cover: str, declared: set[str]) -> bool:
    if cover in declared:
        return True
    match = _SUB_ID.match(cover)
    return bool(match and match.group(1) in declared)


def check_needs(spec: Spec, root: Path, view: StationView) -> list[str]:
    """Each ``needs:`` note that names no ticket: one that does not read as ``<station>:<epic>.<entry>`` (or ``.*``),
    and one that reads so and answers no ticket of that station's initiative."""
    needs, unreadable = spec_deps.ticket_needs(spec.notes)
    problems = [
        f"{spec.source}: the note {line!r} names no ticket: a `needs:` note is `needs: <station>:<epic>.<entry>`; "
        "a note on a gate that is no ticket starts `gated:`"
        for line in unreadable
    ]
    statuses: dict[str, dict[str, str]] = {}
    for need in needs:
        if need.station not in statuses:
            try:
                rows = ticket_tree.read_statuses(root, need.station)
            except PyforgeError, OSError:
                rows = []
            statuses[need.station] = {row.ref: row.status for row in rows}
            if need.station == view.station:
                statuses[need.station].update(dict.fromkeys(view.minted, "planned"))
        if spec_deps.need_status(need, statuses) == spec_deps.UNRESOLVED_STATUS:
            problems.append(f"{spec.source}: `needs: {need.target}` names no ticket of {long_form(need.station)}")
    return problems


def check_spec(spec: Spec, root: Path, view: StationView) -> list[str]:
    """Every reason the store refuses ``spec`` now, after the Stories of this run before it. Empty: it can be minted."""
    epic = view.epic(spec.epic)
    if epic is None:
        listed = ", ".join(f"{e['id']} ({e['slug']})" for e in view.epics[-3:])
        return [f"{spec.source}: epic {spec.epic!r} is no epic of {long_form(spec.station)} (the last: {listed})"]
    problems: list[str] = []
    expected = view.next_ref(epic)
    if spec.expect != expected:
        problems.append(f"{spec.source}: expects ref {spec.expect}, but the next ref of {epic['slug']} is {expected}")
    declared = view.declared(epic)
    problems.extend(
        f"{spec.source}: undeclared cover {cover}: {epic['slug']} declares {len(declared)} ids and not it"
        for cover in spec.covers
        if not _resolves(cover, declared)
    )
    forward, unresolved = forward_waits(spec, epic, view)
    problems.extend(
        f"{spec.source}: `after` {item!r} names nothing in the tree: write <epic id>.<entry id>, a sibling's id, an "
        "epic's slug or <epic id>.*"
        for item in unresolved
    )
    if forward:
        problems.append(
            f"{spec.source}: forward wait on {', '.join(forward)}: the entry is actionable and waits on a later epic, "
            "which doctor's forward-dependency source judges FAIL; move the prerequisite before it or drop the wait"
        )
    problems.extend(check_needs(spec, root, view))
    return problems


@dataclass
class Plan:
    """What a run will write, and the store as it was before."""

    views: dict[str, StationView]
    folders: dict[str, Path]  # a station and a spec's expect, ``<station>:<ref>``, to its epic's folder
    epic_ids: dict[str, dict[str, str]]  # a station, then a spec's expect to its epic's id


def plan_mint(specs: Sequence[Spec], root: Path, process: PosixProcess, today: str) -> Plan:
    """Run every check against the store and against the specs of the run; raise ``MintRefused`` with all problems, else
    return the plan. Nothing is written."""
    views: dict[str, StationView] = {}
    problems: list[str] = []
    for station in dict.fromkeys(spec.station for spec in specs):
        try:
            views[station] = StationView(
                station,
                ticket_tree.status(root, station, runner=process),
                ticket_tree.trace(root, station, runner=process),
            )
        except PyforgeError as exc:
            problems.append(f"{long_form(station)}: the store cannot be read ({exc})")
    if problems:
        raise MintRefused(problems)
    folders: dict[str, Path] = {}
    epic_ids: dict[str, dict[str, str]] = {station: {} for station in views}
    for spec in specs:
        view = views[spec.station]
        problems.extend(check_spec(spec, root, view))
        epic = view.epic(spec.epic)
        if epic is not None:
            initiative = planning_store.initiative_dir(root, spec.station)
            folders[f"{spec.station}:{spec.expect}"] = initiative / _TICKETS / epic["folder"]
            epic_ids[spec.station][spec.expect] = str(epic["id"])
            view.record(epic)
    for station in views:
        mine = [spec for spec in specs if spec.station == station]
        path = dream_path(root, station)
        if not path.is_file():
            problems.append(f"{long_form(station)}: no Dream at {path.relative_to(root)} to append to")
        elif all(spec.expect in epic_ids[station] for spec in mine):
            heading = build_dream_entry(station, mine, epic_ids[station], today).split("\n", 1)[0]
            if heading in path.read_text(encoding="utf-8").splitlines():
                problems.append(f"{path.relative_to(root)} already holds {heading!r}")
    if problems:
        raise MintRefused(problems)
    return Plan(views, folders, epic_ids)


# -- after the writes ------------------------------------------------------------------------------------------------


def _items(payload: Mapping[str, Any], *keys: str) -> set[str]:
    return {json.dumps(item, sort_keys=True) for key in keys for item in payload.get(key, [])}


def forward_dependency_problems(root: Path, stories: Sequence[tuple[str, str]], process: PosixProcess) -> list[str]:
    """Doctor's forward-dependency source, run from the checkout: a FAIL finding for a Story of this run (``stories``:
    each ``(station, ref)``; a finding names both, the station in its long form) is a problem, and so is a source that
    cannot run."""
    paths = [str(_PACKAGES / name / "src") for name in ("pyforge-doctor", "pyforge-core")]
    inherited = os.environ.get("PYTHONPATH")
    env = {**os.environ, "PYTHONPATH": os.pathsep.join([*paths, *([inherited] if inherited else [])])}
    argv = [sys.executable, "-m", "pyforge.doctor.sources", "forward-dependency", "--json"]
    try:
        findings = json.loads(process.run(argv, cwd=root, env=env).stdout)
    except (ProcessError, ValueError) as exc:
        return [f"doctor's forward-dependency source could not run ({exc})"]
    if not isinstance(findings, list):
        return ["doctor's forward-dependency source printed no list of findings"]
    wanted = {(long_form(station), ref) for station, ref in stories}
    return [
        f"forward-dependency: {finding.get('message', '')}"
        for finding in findings
        if finding.get("check") == "forward-dep"
        and ((finding.get("evidence") or {}).get("station"), (finding.get("evidence") or {}).get("story")) in wanted
    ]


def run_checks(root: Path, plan: Plan, minted: Sequence[Spec], process: PosixProcess) -> list[str]:
    """``tickets.py status`` and ``trace`` and doctor's forward-dependency source after the writes: each problem that was
    not there before. Empty: nothing new."""
    problems: list[str] = []
    for station in dict.fromkeys(spec.station for spec in minted):
        before = plan.views[station]
        name = long_form(station)
        try:
            status = ticket_tree.status(root, station, runner=process)
            trace = ticket_tree.trace(root, station, runner=process)
        except PyforgeError as exc:
            problems.append(f"{name}: tickets.py status or trace failed after the writes ({exc})")
            continue
        listed = {str(t["ref"]) for t in status.get("tickets", [])}
        problems.extend(
            f"{name}: {spec.expect} is not in `tickets.py status` after the add"
            for spec in minted
            if spec.station == station and spec.expect not in listed
        )
        lists = ("unpinned_after", "undeclared_after", "order_conflict")
        problems.extend(
            f"{name}: new `status` problem {item}"
            for item in sorted(_items(status, *lists) - _items(before.status, *lists))
        )
        old = {e.get("folder"): e for e in before.trace.get("epics", [])}
        keys = ("dangling_covers", "dangling_invariants", "covers_drift")
        for epic in trace.get("epics", []):
            added = _items(epic, *keys) - _items(old.get(epic.get("folder"), {}), *keys)
            problems.extend(f"{name}: new `trace` problem {item}" for item in sorted(added))
    problems.extend(forward_dependency_problems(root, [(spec.station, spec.expect) for spec in minted], process))
    return problems


def mint(
    spec_paths: Sequence[Path],
    *,
    root: Path = REPO_ROOT,
    process: PosixProcess | None = None,
    today: str | None = None,
    dry_run: bool = False,
) -> dict[str, Any]:
    """Read the specs, check them all, then add each Story, append each station's Dream entry and check the store again.

    Returns what was done. Raises ``MintRefused`` before anything is written; raises ``MintFailed`` when an add fails
    part-way, after appending the Dream lines of the Stories already minted."""
    process = process or PosixProcess()
    stamp = today or date.today().isoformat()
    specs: list[Spec] = []
    problems: list[str] = []
    for path in spec_paths:
        spec, found = load_spec(Path(path))
        problems.extend(found)
        if spec is not None:
            specs.append(spec)
    if problems:
        raise MintRefused(problems)
    plan = plan_mint(specs, root, process, stamp)
    if dry_run:
        return {"dry_run": True, "would_mint": [spec.expect for spec in specs], "problems": []}
    minted: list[Spec] = []
    failure: MintFailed | None = None
    for spec in specs:
        try:
            added = add_entry(process, root, plan.folders[f"{spec.station}:{spec.expect}"], build_entry(spec, stamp))
            if added["ref"] != spec.expect:
                raise MintFailed(f"tickets.py add printed ref {added['ref']}, not the expected {spec.expect}")
        except MintFailed as exc:
            failure = exc
            break
        minted.append(spec)
    dreams: list[str] = []
    for station in dict.fromkeys(spec.station for spec in minted):
        entry = build_dream_entry(station, [s for s in minted if s.station == station], plan.epic_ids[station], stamp)
        path = dream_path(root, station)
        atomic_write_text(path, path.read_text(encoding="utf-8").rstrip("\n") + "\n\n" + entry)
        dreams.append(str(path.relative_to(root)))
    if failure is not None:
        raise MintFailed(f"{failure} (minted {[s.expect for s in minted]}; their Dream lines are appended)")
    return {
        "minted": [spec.expect for spec in minted],
        "dreams": dreams,
        "problems": run_checks(root, plan, minted, process),
    }


def _is_iso_date(text: str) -> bool:
    """``YYYY-MM-DD`` and a real day: the Dream heading and every ticket's note carry it as written."""
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", text):
        return False
    try:
        date.fromisoformat(text)
    except ValueError:
        return False
    return True


def main(argv: Sequence[str] | None = None, *, process: PosixProcess | None = None) -> int:
    parser = argparse.ArgumentParser(description="Mint Stories on the BMAD v7 ticket store from short YAML specs.")
    parser.add_argument(
        "specs", nargs="+", type=Path, help="one spec file per Story (scripts/mint_story_template.yaml)"
    )
    parser.add_argument("--date", default=None, help="the Dream entries' date, YYYY-MM-DD (default today)")
    parser.add_argument("--dry-run", action="store_true", help="run the checks and write nothing")
    parser.add_argument("--repo-root", type=Path, default=REPO_ROOT, help="the checkout (default: this script's)")
    args = parser.parse_args(argv)
    if args.date is not None and not _is_iso_date(args.date):
        refused = [f"--date {args.date!r} is not a calendar date written YYYY-MM-DD"]
        print(json.dumps({"refused": refused}, ensure_ascii=False), file=sys.stderr)
        return EXIT_REFUSED
    try:
        result = mint(args.specs, root=args.repo_root.resolve(), process=process, today=args.date, dry_run=args.dry_run)
    except MintRefused as exc:
        print(json.dumps({"refused": exc.problems}, ensure_ascii=False), file=sys.stderr)
        return EXIT_REFUSED
    except MintFailed as exc:
        print(json.dumps({"error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return EXIT_PROBLEM
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return EXIT_PROBLEM if result["problems"] else EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
