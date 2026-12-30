#!/usr/bin/env python3
"""The per-station flag inventory (doctor Story 34.4, FTFLAG-CAP-7).

CAP-7 retrofits the flag rule onto work that predates it: each station's existing capabilities whose
code a user can reach at runtime go behind flags that default ON, and every pre-rule ``type: feature``
story spec gains a ``flag:`` block or a ``flag-exempt:`` value. Each Smith mints its own retrofit
stories, and only after this report lands, so the report is the number they mint against.

A REPORT, never a gate: it writes one checked-in Markdown file per station to
``docs/governance/flag-inventory/pyforge-<station>.md`` and exits 0 unless it cannot run (exit 2).
It is not a detector (no ``DETECTOR`` marker, no ``detectors-ci`` row): it reports, the gate
(``scripts/flag_gate_check.py``) judges.

For each station the report lists

* every capability its initiative ticket declares (a requirement line ``- <PREFIX>-CAP-<n>:``), under the Spec the id
  map's prefix table gives that prefix, joined to its code the way ``pyforge.doctor.sources.capability_effect``
  joins them (doctor Story 83.15): the entries whose ``covers`` names the capability's prefixed id, each with the
  ``Surface`` of its plan, else of its story file, else the ``**Surface:**`` field of its description. That join is
  imported, never re-implemented (``_load_join``); it and Doctor's store adapter are the only station-side imports
  here. Doctor Story 51.1: only a **landed** story joins, and where several landed stories cover one capability the
  one whose ``Surface`` classifies best wins (runtime over module over planning over unresolved) -- so a later chore
  that covers a range with a planning-only ``Surface`` cannot hide the code an earlier story landed, and a blocked
  story's ``Surface`` cannot make an unbuilt capability ``runtime``. Doctor Story 83.6: a story has landed when its
  entry's status (its build plan's, else its story file's) reads ``done``; a ``built`` one has not reached main. The
  folded Specs keep no status of their own, so a Spec's status is its initiative ticket's ``status``, and a ticket
  whose status is one of the roster's ``spec_statuses_ended_acts`` holds no open Spec (doctor Story 83.15). The
  station's stories are the gate's subjects (``flag_gate_check.subjects``);
* the row's class: ``runtime`` (a resolved code fragment is an entry point of the station's package: a CLI
  verb module, an MCP tool module, a REST route or a portal view), ``module`` (resolved code that is no named
  entry point), ``planning`` (every fragment is a document) or ``unresolved`` (no citing story, no ``Surface:``
  line, or no fragment resolves) -- and, for a ``runtime`` row, what it is reached through;
* the flag key in the one tree that gates it (a tracked story of the same station carries a ``flag:``
  block whose key is in ``src/platform/config/flags.json`` and whose text cites the capability's prefixed id), or
  ``exempt: <value> (<story key>)`` when a tracked story of the station carries a ``flag-exempt:`` value from
  the roster's ``flag_retrofit_cover_exemptions`` list and its ``Parent:`` line cites the prefixed id (the flag
  platform's own capability cannot sit behind a flag; Story 51.1), or ``none``;
* every pre-rule ``type: feature`` story spec the gate warns on, with its key and status. That list is the
  ``flag-pre-rule`` findings of ``flag_gate_check.judge_one``, so the report and the gate cannot disagree.

The header names the SHA the report read and the two counts each Smith's retrofit stories are minted
against: runtime CAPs with no flag, and warned specs. Nothing in a report is dated or timed, so a second
run on the same tree is byte-identical. In a git checkout a path of a ``Surface`` counts when git tracks it, so a cache
or a build in a folder that a ``Surface`` names changes no report (doctor Story 89.2). Station code is read as text with
``ast``, never imported.

Lives in ``scripts/`` and imports no ``pyforge.<station>`` module but Doctor's own join and, through the gate,
Doctor's store adapter (Charter section 6).

EXIT  0 the reports were written · 2 could-not-run (the roster, baseline, tree, the planning store, an initiative
      ticket or its tickets, or the list of tracked files cannot be read, or Doctor's join cannot be loaded):
      unknown, and nothing is written
"""

from __future__ import annotations

import argparse
import ast
import importlib
import json
import os
import subprocess
import sys
from collections.abc import Callable, Collection, Iterable, Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path, PurePosixPath
from typing import Any

_SCRIPTS_DIR = Path(__file__).resolve().parent
REPO_ROOT = _SCRIPTS_DIR.parent
if str(_SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS_DIR))

import flag_gate_check  # noqa: E402
import flag_rule  # noqa: E402

OUT_REL = Path("docs/governance/flag-inventory")
ROSTER_REL = flag_rule.ROSTER_REL
COVER_EXEMPTIONS_KEY = "flag_retrofit_cover_exemptions"
DOCTOR_SRC_REL = Path("src/shared/packages/pyforge-doctor/src")
CORE_SRC_REL = Path("src/shared/packages/pyforge-core/src")

RUNTIME = "runtime"
MODULE = "module"
PLANNING = "planning"
UNRESOLVED = "unresolved"
CLASSES = (RUNTIME, MODULE, PLANNING, UNRESOLVED)

CLI = "CLI"
MCP = "MCP"
REST = "REST"
PORTAL = "portal"
_KIND_ORDER = {CLI: 0, MCP: 1, REST: 2, PORTAL: 3}

# Names listed for one entry point before the rest collapse to `(+n more)`.
_NAME_LIMIT = 6

NO_FLAG = "none"
NOT_APPLICABLE = "n/a"
UNKNOWN = "unknown"


class InventoryError(flag_rule.FlagRuleError):
    """An input the inventory needs is unreadable: exit 2, and nothing is written."""


class JoinUnavailable(InventoryError):
    """Doctor's capability join cannot be loaded (the module or one of its eight names is gone)."""


# --- Doctor's join: the one station-side import ---------------------------------------------------

# The eight names of the join, as Doctor spells them (doctor Story 83.15: the one join over the ticket tree that
# Doctor's caller-reach check reads too). They are underscore-private in Doctor and no other script imports one, so
# they load through this one seam, and a test pins that they all exist.
JOIN_NAMES: Mapping[str, Mapping[str, str]] = {
    "pyforge.doctor.sources.capability_effect": {
        "initiative_capabilities": "_initiative_capabilities",
        "prefix_specs": "_prefix_specs",
        "prefixed_caps_cited": "_prefixed_caps_cited",
        "parent_text": "_parent_text",
        "split_surface_fragments": "_split_surface_fragments",
        "is_document_surface_fragment": "_is_document_surface_fragment",
        "strip_surface_annotation": "_strip_surface_annotation",
        "resolve_surface_paths": "_resolve_surface_paths",
    },
}


@dataclass(frozen=True)
class Join:
    initiative_capabilities: Callable[[Path, str], Any]
    prefix_specs: Callable[[Path], dict[str, str]]
    prefixed_caps_cited: Callable[[str], set[str]]
    parent_text: Callable[[str], str]
    split_surface_fragments: Callable[[str], list[str]]
    is_document_surface_fragment: Callable[[str], bool]
    strip_surface_annotation: Callable[[str], str]
    resolve_surface_paths: Callable[..., list[Path]]


def _import_join() -> Join:
    found: dict[str, Any] = {}
    for module_name, names in JOIN_NAMES.items():
        module = importlib.import_module(module_name)
        for field, attribute in names.items():
            found[field] = getattr(module, attribute)
    return Join(**found)


def _load_join() -> Join:
    """Doctor's eight join names. An ImportError (or a renamed name) is exit 2: the join is not re-implemented.

    Doctor is not installed in every environment that runs the scripts suite, so a failed import
    retries once with Doctor's source tree of THIS checkout on ``sys.path`` -- the way ``scripts/detectors.py``
    reads Doctor's registry -- and with pyforge-core's, which Doctor's store adapter imports for the planning
    store's resolver and its ticket reader.
    """
    try:
        return _import_join()
    except (ImportError, AttributeError) as first:
        cause: Exception = first
        fallbacks = [str(REPO_ROOT / rel) for rel in (DOCTOR_SRC_REL, CORE_SRC_REL) if (REPO_ROOT / rel).is_dir()]
        missing = [path for path in fallbacks if path not in sys.path]
        if missing:
            sys.path.extend(missing)
            try:
                return _import_join()
            except (ImportError, AttributeError) as second:
                cause = second
        raise JoinUnavailable(
            f"cannot load Doctor's capability join ({', '.join(JOIN_NAMES)}): {cause.__class__.__name__}: {cause}"
        ) from cause


# --- reading the inputs ---------------------------------------------------------------------------

Tracked = Callable[[Path], bool]


def _tracked_filter(root: Path) -> Tracked:
    """Whether git tracks a path under ``root``: a file it lists, a folder that holds one, or a path that a link it lists
    leads to one of these by (git lists a link and nothing below it). Outside a git checkout every path passes. Raises
    ``flag_gate_check.ListingFailed`` (doctor Story 89.2)."""
    names = flag_gate_check.tracked_names(root, (".",))
    if names is None:
        return lambda _path: True
    held = {"."}
    for name in names:
        held.add(name)
        for parent in PurePosixPath(name).parents:
            if parent.as_posix() in held:
                break
            held.add(parent.as_posix())

    def tracked(path: Path) -> bool:
        rel = flag_rule.repo_relative(path, root)
        while rel not in held:
            nearest = next((p for p in PurePosixPath(rel).parents if p.as_posix() in held), None)
            if nearest is None or not (root / nearest).is_symlink():
                return False
            rel = flag_rule.repo_relative((root / nearest).resolve() / PurePosixPath(rel).relative_to(nearest), root)
        return True

    return tracked


@dataclass(frozen=True)
class Roster:
    stations: tuple[str, ...]
    ended_statuses: frozenset[str]
    cover_exemptions: frozenset[str]  # Story 51.1: the exempt values under which a retrofit story covers a CAP


def read_roster(root: Path) -> Roster:
    """The station names and the Spec statuses that end a Spec's life, read from the roster now."""
    path = root / ROSTER_REL
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:  # ValueError covers JSON and UTF-8 decode errors
        raise flag_rule.RosterUnreadable(f"cannot read {ROSTER_REL.as_posix()}: {exc}") from exc
    stations = data.get("stations") if isinstance(data, dict) else None
    ended = data.get("spec_statuses_ended_acts") if isinstance(data, dict) else None
    if not isinstance(stations, list) or not stations or not all(isinstance(s, str) and s for s in stations):
        raise flag_rule.RosterUnreadable(f"{ROSTER_REL.as_posix()} carries no `stations` list of names")
    if not isinstance(ended, list) or not all(isinstance(s, str) for s in ended):
        raise flag_rule.RosterUnreadable(f"{ROSTER_REL.as_posix()} carries no `spec_statuses_ended_acts` list")
    covers = data.get(COVER_EXEMPTIONS_KEY, [])
    if not isinstance(covers, list) or not all(isinstance(s, str) and s for s in covers):
        raise flag_rule.RosterUnreadable(f"{ROSTER_REL.as_posix()} `{COVER_EXEMPTIONS_KEY}` is not a list of values")
    return Roster(tuple(stations), frozenset(ended), frozenset(covers))


LANDED_STATUS = "done"


def head_sha(root: Path) -> str:
    """``git rev-parse HEAD`` of ``root``, or ``unknown`` outside a checkout."""
    if not (root / ".git").exists():
        return UNKNOWN
    try:
        proc = subprocess.run(
            ["git", "-C", str(root), "rev-parse", "HEAD"], capture_output=True, text=True, check=False
        )
    except OSError:
        return UNKNOWN
    sha = proc.stdout.strip()
    return sha if proc.returncode == 0 and sha else UNKNOWN


def _read_text(path: Path, root: Path, what: str) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        raise InventoryError(f"cannot read {what} {flag_rule.repo_relative(path, root)}: {exc}") from exc


def _cell(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ").strip()


# --- what a station's code exposes, read as text --------------------------------------------------


def entry_kind(parts: Sequence[str]) -> str | None:
    """How a path inside a station package (its parts below ``src/pyforge/<station>/``) is reached, or None.

    CLI: ``cli.py``, ``cli/**``, ``__main__.py``. MCP: ``mcp/**``. REST: ``dashboard/**/urls*.py``,
    ``dashboard/**/routing.py``, ``dashboard/**/api*.py`` and the package's ``station_api.py``. Portal: any
    other ``dashboard/**``. Nothing else is a named entry point (a top-level ``routing.py`` may be a
    classifier, not a route table).
    """
    if not parts:
        return None
    head, name = parts[0], parts[-1]
    if head == "mcp":
        return MCP
    if head == "cli" or tuple(parts) in {("cli.py",), ("__main__.py",)}:
        return CLI
    if tuple(parts) == ("station_api.py",):
        return REST
    if head == "dashboard":
        if len(parts) > 1 and name.endswith(".py") and (name.startswith(("urls", "api")) or name == "routing.py"):
            return REST
        return PORTAL
    return None


def _str_arg(call: ast.Call) -> str | None:
    if call.args and isinstance(call.args[0], ast.Constant) and isinstance(call.args[0].value, str):
        return call.args[0].value
    return None


def _call_name(func: ast.expr) -> str:
    if isinstance(func, ast.Name):
        return func.id
    return func.attr if isinstance(func, ast.Attribute) else ""


def module_names(path: Path) -> dict[str, set[str]]:
    """The names one Python module declares, read with ``ast``: verbs, tools and routes.

    Verbs are ``add_parser("...")`` literals; tools are the keys of a module-level ``TOOL_SPECS`` dict and the
    names of ``.tool``-decorated functions; routes are ``path("...")`` / ``re_path("...")`` literals. A file
    that cannot be read or parsed yields nothing, so the caller names it by its path.
    """
    names: dict[str, set[str]] = {CLI: set(), MCP: set(), REST: set()}
    try:
        tree = ast.parse(path.read_text(encoding="utf-8"))
    except OSError, UnicodeDecodeError, SyntaxError, ValueError, RecursionError:
        return names
    for stmt in tree.body:
        value: ast.expr | None = None
        if isinstance(stmt, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "TOOL_SPECS" for t in stmt.targets):
            value = stmt.value
        elif isinstance(stmt, ast.AnnAssign) and isinstance(stmt.target, ast.Name) and stmt.target.id == "TOOL_SPECS":
            value = stmt.value
        if isinstance(value, ast.Dict):
            names[MCP].update(k.value for k in value.keys if isinstance(k, ast.Constant) and isinstance(k.value, str))
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            literal = _str_arg(node)
            if literal is None:
                continue
            called = _call_name(node.func)
            if called == "add_parser":
                names[CLI].add(literal)
            elif called in {"path", "re_path"}:
                names[REST].add(literal or "(root)")
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            for decorator in node.decorator_list:
                target = decorator.func if isinstance(decorator, ast.Call) else decorator
                if isinstance(target, ast.Attribute) and target.attr == "tool":
                    names[MCP].add(node.name)
    return names


def _python_files(path: Path, tracked: Tracked) -> list[Path]:
    if path.is_file():
        return [path] if path.suffix == ".py" else []
    if path.is_dir():
        return sorted(p for p in path.rglob("*.py") if "__pycache__" not in p.parts and tracked(p))
    return []


def _collapse(names: Iterable[str]) -> str:
    ordered = sorted(set(names))
    shown = ordered[:_NAME_LIMIT]
    if len(ordered) > _NAME_LIMIT:
        shown.append(f"(+{len(ordered) - _NAME_LIMIT} more)")
    return ", ".join(shown)


@dataclass(frozen=True)
class Entry:
    kind: str
    rel: str  # posix path below the station package, `/`-terminated for a directory
    names: str  # verbs, tools or routes, already collapsed; empty when the module declares none

    def render(self) -> str:
        label = f"{self.kind} `{self.rel}`"
        return f"{label} ({self.names})" if self.names else label


def _entry(path: Path, rel_parts: tuple[str, ...], kind: str, tracked: Tracked) -> Entry:
    collected: set[str] = set()
    for source in _python_files(path, tracked):
        collected.update(module_names(source)[kind if kind in {CLI, MCP} else REST])  # a portal view lists its routes
    rel = "/".join(rel_parts) + ("/" if path.is_dir() else "")
    return Entry(kind, rel, _collapse(collected))


# --- classifying one CAP --------------------------------------------------------------------------


@dataclass(frozen=True)
class CapRow:
    spec: str
    cap: str  # the prefixed id, ``<PREFIX>-CAP-<n>`` (doctor Story 83.15)
    klass: str
    reach: str
    flag: str

    @property
    def unflagged_runtime(self) -> bool:
        return self.klass == RUNTIME and self.flag.startswith(NO_FLAG)


def _norm(path: Path) -> Path:
    return Path(os.path.normpath(path))


_CLASS_RANK = {klass: rank for rank, klass in enumerate(CLASSES)}


def classify_cap(
    join: Join,
    root: Path,
    station: str,
    project: str,
    folder: Path,
    cap: str,
    citations: Mapping[str, Sequence[Any]],
    tracked: Tracked,
) -> tuple[str, str]:
    """(class, reach) for one declared capability, from the landed covering story whose ``Surface`` classifies best.

    ``citations`` is Doctor's join (``_initiative_capabilities``: every entry whose ``covers`` names the prefixed id,
    in build order, each with its ``Surface`` and status); a story has landed when its status reads ``done``.
    Precedence across landed citations is runtime, module, planning, unresolved; a tie keeps the earliest (Story
    51.1). A capability no landed story covers is unresolved, naming how many covering stories have not landed.
    """
    cited = citations.get(cap, ())
    if not cited:
        return UNRESOLVED, "no entry's `covers` names this CAP"
    landed_citations = [c for c in cited if c.status == LANDED_STATUS]
    if not landed_citations:
        n = len(cited)
        return UNRESOLVED, f"no landed story cites this CAP ({n} citing stor{'y' if n == 1 else 'ies'} not done)"
    best: tuple[str, str] | None = None
    for citation in landed_citations:
        candidate = _classify_surface(join, root, station, project, folder, citation.surface, tracked)
        if best is None or _CLASS_RANK[candidate[0]] < _CLASS_RANK[best[0]]:
            best = candidate
        if best[0] == RUNTIME:
            break
    assert best is not None  # noqa: S101 -- landed_citations is non-empty
    return best


def _classify_surface(
    join: Join, root: Path, station: str, project: str, folder: Path, surface: str | None, tracked: Tracked
) -> tuple[str, str]:
    """(class, reach) for one story's ``Surface``: precedence runtime, module, planning, unresolved. A fragment
    resolves as Doctor resolves it, against the root, the station's package and its initiative's ``folder``; of the
    paths it names, those git does not track do not count (``_tracked_filter``)."""
    if surface is None:
        return UNRESOLVED, "the citing story carries no `Surface:` line"
    fragments = join.split_surface_fragments(surface)
    if not fragments:
        return UNRESOLVED, "the citing story's `Surface:` line is empty"
    code = [f for f in fragments if not join.is_document_surface_fragment(join.strip_surface_annotation(f))]
    if not code:
        return PLANNING, "planning documents only"

    resolved: set[Path] = set()
    absent: list[str] = []
    for fragment in code:
        found = join.resolve_surface_paths(root, fragment, project=project, initiative_folder=folder)
        paths = [p for p in found if tracked(p)]
        if paths:
            resolved.update(_norm(p) for p in paths)
        else:
            absent.append(join.strip_surface_annotation(fragment).strip().strip("`"))
    # A `:line` suffix hides a document's suffix from the fragment test above, so test what resolved too.
    resolved = {p for p in resolved if not join.is_document_surface_fragment(flag_rule.repo_relative(p, root))}
    if not resolved and not absent:
        return PLANNING, "planning documents only"
    if not resolved:
        return UNRESOLVED, "no `Surface:` code path exists: " + _collapse_paths(absent)

    package = _norm(root / "src" / "shared" / "packages" / project / "src" / "pyforge" / station)
    entries: dict[tuple[str, str], Entry] = {}
    others: list[str] = []
    for path in sorted(resolved):
        kind: str | None = None
        parts: tuple[str, ...] = ()
        tail = flag_rule.lexical_tail(path, package)
        if tail is not None:
            parts = tail
            kind = entry_kind(parts)
        if kind is None:
            others.append(flag_rule.repo_relative(path, root))
            continue
        entry = _entry(path, parts, kind, tracked)
        entries[(kind, entry.rel)] = entry
    if entries:
        ordered = sorted(entries.values(), key=lambda e: (_KIND_ORDER[e.kind], e.rel))
        return RUNTIME, "; ".join(e.render() for e in ordered)
    return MODULE, "code with no entry point: " + _collapse_paths(others)


def _collapse_paths(paths: Iterable[str]) -> str:
    # The join can hand back prose or half-parenthesised fragments; a backtick inside one would leave the span open.
    ordered = sorted({p.replace("`", "") for p in paths})
    shown = [f"`{p}`" for p in ordered[:_NAME_LIMIT]]
    if len(ordered) > _NAME_LIMIT:
        shown.append(f"(+{len(ordered) - _NAME_LIMIT} more)")
    return ", ".join(shown)


# --- one station ----------------------------------------------------------------------------------


@dataclass(frozen=True)
class SpecBlock:
    slug: str
    status: str
    rows: tuple[CapRow, ...]


@dataclass(frozen=True)
class Warned:
    key: str
    status: str
    path: str


@dataclass(frozen=True)
class StationInventory:
    station: str
    project: str
    sha: str
    specs: tuple[SpecBlock, ...]
    warned: tuple[Warned, ...]

    @property
    def rows(self) -> list[CapRow]:
        return [row for block in self.specs for row in block.rows]

    @property
    def unflagged_runtime_count(self) -> int:
        return sum(1 for row in self.rows if row.unflagged_runtime)


@dataclass(frozen=True)
class Story:
    rel: str
    status: str
    flag_key: str
    exempt: str = ""  # the spec's ``flag-exempt:`` value, or ``""``
    v6_key: str = ""  # the entry's ``v6_key`` (doctor Story 83.6), or ``""``
    flag_keys: tuple[str, ...] = ()


def story_key(rel: str) -> str:
    """The story's key: its entry's ``v6_key`` (the ledger key before the move), else its file's name without
    ``.md`` and a ``spec-`` prefix (doctor Story 83.6)."""
    subject = flag_gate_check.subject_of(rel)
    if subject is not None and subject.v6_key:
        return subject.v6_key
    return PurePosixPath(rel).name.removesuffix(".md").removeprefix("spec-")


def _flag_keys(frontmatter: Mapping[str, Any] | None) -> tuple[str, ...]:
    block = frontmatter.get("flag") if frontmatter else None
    return flag_rule.flag_keys(block) if isinstance(block, Mapping) else ()


def _flag_key(frontmatter: Mapping[str, Any] | None) -> str:
    keys = _flag_keys(frontmatter)
    return keys[0] if keys else ""


def _exempt_value(frontmatter: Mapping[str, Any] | None) -> str:
    value = frontmatter.get("flag-exempt") if frontmatter else None
    return value.strip() if isinstance(value, str) else ""


def _cited_caps(join: Join, root: Path, story: Story, *, parent_only: bool = False) -> set[str]:
    """Every prefixed capability id (``<PREFIX>-CAP-<n>``, a range or a slash group) the story's text cites (doctor
    Story 83.15: each id names its own Spec, so no Spec mention is attributed). ``parent_only`` reads the story's
    ``Parent:`` line alone: a cover is the capability's own retrofit story.
    """
    try:
        text = (root / story.rel).read_text(encoding="utf-8")
    except OSError, UnicodeDecodeError:
        return set()  # the gate read this story's frontmatter a moment ago; a vanished file gates nothing
    return join.prefixed_caps_cited(join.parent_text(text) if parent_only else text)


def _gating_flags(join: Join, root: Path, stories: Sequence[Story]) -> dict[str, set[str]]:
    """Prefixed capability id -> the keys of the station's flagged stories whose text cites it."""
    cited: dict[str, set[str]] = {}
    for story in stories:
        keys = story.flag_keys or ((story.flag_key,) if story.flag_key else ())
        if not keys:
            continue
        for cap in _cited_caps(join, root, story):
            cited.setdefault(cap, set()).update(keys)
    return cited


def _exempt_covers(
    join: Join, root: Path, stories: Sequence[Story], cover_exemptions: Collection[str]
) -> dict[str, set[tuple[str, str]]]:
    """Prefixed capability id -> ``(exempt value, story key)`` of each exempt retrofit story that covers it (Story 51.1).

    Only a value in the roster's ``flag_retrofit_cover_exemptions`` covers, and only for the capabilities the story's
    ``Parent:`` line names (the capability's own retrofit story; a prose citation covers nothing). Every other
    exemption covers nothing.
    """
    covers: dict[str, set[tuple[str, str]]] = {}
    for story in stories:
        if not story.exempt or story.exempt not in cover_exemptions:
            continue
        for cap in _cited_caps(join, root, story, parent_only=True):
            covers.setdefault(cap, set()).add((story.exempt, story_key(story.rel)))
    return covers


def flag_cell(
    keys: Iterable[str],
    tree: Mapping[str, Any],
    retired: Mapping[str, str] | None = None,
    covers: Iterable[tuple[str, str]] = (),
) -> str:
    """The flag column: the gating keys the tree holds; else an exempt cover; else why none does.

    A key its owning station retired (``retires-flag:``, ``flag_gate_check.RETIRES_FIELD``; ``retired`` is
    ``Inputs.retired``, owner retirements only, doctor Story 34.7) is named by its retiring story, not by the key;
    another station's declaration leaves the key reading "not in tree". ``covers`` (Story 51.1) are the
    ``(exempt value, story key)`` pairs of exempt retrofit stories that cover the CAP; a cover is named only when
    no gating key is in the tree, and it is never counted as unflagged.
    """
    retired = retired or {}
    present = sorted(k for k in set(keys) if k in tree)
    missing = sorted(k for k in set(keys) if k not in tree)
    if present:
        return ", ".join(f"`{k}`" for k in present)
    covering = sorted(set(covers))
    if covering:
        return "exempt: " + ", ".join(f"{value} ({story})" for value, story in covering)
    if missing:
        reasons = []
        unretired = [k for k in missing if k not in retired]
        if unretired:
            reasons.append(f"key {', '.join(unretired)} not in tree")
        retiring = sorted({story_key(retired[k]) for k in missing if k in retired})
        if retiring:
            reasons.append(f"retired by {', '.join(retiring)}")
        return f"{NO_FLAG} ({'; '.join(reasons)})"
    return NO_FLAG


def _cap_number(cap: str) -> int:
    return int(cap.rpartition("-")[2])


def build_station(
    join: Join,
    root: Path,
    roster: Roster,
    inputs: flag_gate_check.Inputs,
    station: str,
    stories: Sequence[Story],
    warned: Sequence[Warned],
    sha: str,
    held: Collection[str],
    tracked: Tracked,
) -> StationInventory:
    """One station's inventory. ``held`` names the initiatives the store holds; a station it does not hold has no open
    Spec. An initiative whose ticket or tickets cannot be read raises the store adapter's ``StoreUnavailable``."""
    project = f"pyforge-{station}"
    ordered_warned = tuple(sorted(warned, key=lambda w: w.path))
    if station not in held:
        return StationInventory(station, project, sha, (), ordered_warned)
    capabilities = join.initiative_capabilities(root, station)
    status = capabilities.status or UNKNOWN
    if status in roster.ended_statuses:
        return StationInventory(station, project, sha, (), ordered_warned)
    specs = join.prefix_specs(root)
    by_prefix: dict[str, list[str]] = {}
    for cap in dict.fromkeys(capabilities.declared):
        by_prefix.setdefault(cap.rpartition("-CAP-")[0], []).append(cap)

    gating = _gating_flags(join, root, stories)
    covers = _exempt_covers(join, root, stories, roster.cover_exemptions)

    blocks: list[SpecBlock] = []
    for prefix, caps in sorted(by_prefix.items(), key=lambda item: (specs.get(item[0], item[0]), item[0])):
        slug = specs.get(prefix, prefix)
        rows = []
        for cap in sorted(caps, key=_cap_number):
            klass, reach = classify_cap(
                join, root, station, project, capabilities.folder, cap, capabilities.citations, tracked
            )
            flag = flag_cell(gating.get(cap, ()), inputs.tree, inputs.retired, covers.get(cap, ()))
            if klass != RUNTIME and flag == NO_FLAG:
                flag = NOT_APPLICABLE
            rows.append(CapRow(slug, cap, klass, reach, flag))
        blocks.append(SpecBlock(slug, status, tuple(rows)))
    return StationInventory(station, project, sha, tuple(blocks), ordered_warned)


# --- the report -----------------------------------------------------------------------------------

_LEGEND = (
    "Classes: `runtime` -- a resolved code fragment is an entry point of the station's package (a CLI verb module, "
    "an MCP tool module, a REST route or a portal view); `module` -- resolved code that is no named entry point, "
    "so the inventory cannot show a user reaches it (listed, never counted as unflagged); `planning` -- every "
    "`Surface` fragment is a document (not reachable at runtime); `unresolved` -- no landed covering story, no "
    "`Surface`, or no code fragment resolves. The capabilities are the requirement lines `- <PREFIX>-CAP-<n>:` of "
    "the station's initiative ticket, each under the Spec the capability id map's prefix table gives its prefix, "
    "with the ticket's status. The join is Doctor's (`pyforge.doctor.sources.capability_effect`): a capability is "
    "joined to its code through the `Surface` of each entry whose `covers` names its id (its plan's `surface`, else "
    "its story file's, else its description's `**Surface:**` field); only a landed story joins (its status reads "
    "`done`), and the landed story whose `Surface` classifies best wins. The flag column names the key of a tracked "
    "story of this station that carries a `flag:` block and cites the capability's id, or `exempt: <value> (<story "
    "key>)` for a retrofit story exempt under a value in the roster's `flag_retrofit_cover_exemptions` whose "
    "`Parent:` line cites it (not counted as unflagged); `n/a` marks a row that is not `runtime`."
)


def render_station(inv: StationInventory) -> str:
    rows = inv.rows
    counts = {klass: sum(1 for r in rows if r.klass == klass) for klass in CLASSES}
    lines = [
        f"# Flag inventory: {inv.project}",
        "",
        "<!-- Generated by scripts/flag_inventory.py (doctor Story 34.4, FTFLAG-CAP-7). "
        "Never edit by hand: rerun `pixi run -e pyforge-guild flag-inventory`. -->",
        "",
        f"- Read at SHA: `{inv.sha}`",
        f"- Runtime CAPs with no flag: {inv.unflagged_runtime_count}",
        f"- Warned specs: {len(inv.warned)}",
        "",
        f"Open Specs read: {len(inv.specs)}. "
        f"CAP rows: {len(rows)} ({', '.join(f'{klass} {counts[klass]}' for klass in CLASSES)}).",
        "",
        _LEGEND,
        "",
        "## Capabilities",
    ]
    if not inv.specs:
        lines += ["", "_No open Spec._"]
    for block in inv.specs:
        lines += [
            "",
            f"### {block.slug} ({block.status})",
            "",
            "| CAP | Class | Reach | Flag |",
            "|---|---|---|---|",
        ]
        lines += [f"| {r.cap} | {r.klass} | {_cell(r.reach)} | {_cell(r.flag)} |" for r in block.rows]
    lines += ["", "## Warned specs", ""]
    if inv.warned:
        lines += [
            "Live (not `done` or `superseded`) pre-rule `type: feature` story specs that carry neither a `flag:` "
            "block nor a `flag-exempt:` value (the gate's `flag-pre-rule` warnings for this station).",
            "",
            "| Story key | Status | Path |",
            "|---|---|---|",
        ]
        lines += [f"| {_cell(w.key)} | {_cell(w.status)} | {_cell(w.path)} |" for w in inv.warned]
    else:
        lines.append("_None._")
    return "\n".join(lines) + "\n"


# --- the run --------------------------------------------------------------------------------------


def build_reports(root: Path) -> dict[str, str]:
    """``pyforge-<station>.md`` -> its text, for every roster station. Raises InventoryError / FlagRuleError."""
    inputs = flag_gate_check.load_inputs(root)  # roster exemptions, baseline, tree -- in that order
    roster = read_roster(root)
    join = _load_join()
    tracked = _tracked_filter(root)
    sha = head_sha(root)

    stories: dict[str, list[Story]] = {}
    warned: dict[str, list[Warned]] = {}
    spec_rels = flag_gate_check.story_specs(root)
    env_targets = flag_gate_check.env_default_judge_targets(root, inputs.exemptions, spec_rels)
    for rel in spec_rels:
        station = flag_gate_check.station_of(rel)
        frontmatter, _why = flag_gate_check.read_story(root, rel)
        status = str(frontmatter.get("status", "")).strip() if frontmatter else ""
        stories.setdefault(station, []).append(
            Story(
                rel,
                status or UNKNOWN,
                _flag_key(frontmatter),
                _exempt_value(frontmatter),
                getattr(flag_gate_check.subject_of(rel), "v6_key", ""),
                _flag_keys(frontmatter),
            )
        )
        for finding in flag_gate_check.judge_one(root, inputs, rel, env_default_targets=env_targets):
            if finding.kind == flag_gate_check.K_PRE_RULE:
                warned.setdefault(station, []).append(Warned(story_key(rel), status or UNKNOWN, rel))

    store = flag_gate_check._store_adapter()
    reports: dict[str, str] = {}
    try:
        held = frozenset(store.initiatives(root))
        for station in roster.stations:
            project = f"pyforge-{station}"
            inventory = build_station(
                join,
                root,
                roster,
                inputs,
                station,
                stories.get(project, []),
                warned.get(project, []),
                sha,
                held,
                tracked,
            )
            reports[f"{project}.md"] = render_station(inventory)
    except store.StoreUnavailable as exc:
        raise InventoryError(f"cannot read the planning store: {exc}") from exc
    return reports


def write_reports(out_dir: Path, reports: Mapping[str, str]) -> None:
    """Write every report to a dot-prefixed temporary name, then replace the targets: a failure leaves none replaced.

    A target that exists and is not a regular file is refused before the first replace, so it can never leave a mix
    of new and stale reports. The temporaries are removed on any outcome.
    """
    out_dir.mkdir(parents=True, exist_ok=True)
    targets = {name: out_dir / name for name in sorted(reports)}
    temps = {name: out_dir / f".{name}.{os.getpid()}.tmp" for name in targets}
    try:
        for name, temp in temps.items():
            temp.write_text(reports[name], encoding="utf-8", newline="\n")
        for target in targets.values():
            if target.exists() and not target.is_file():
                raise IsADirectoryError(f"{target} exists and is not a regular file")
        for name, temp in temps.items():
            os.replace(temp, targets[name])
    finally:
        for temp in temps.values():
            temp.unlink(missing_ok=True)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="python scripts/flag_inventory.py",
        description="The per-station flag inventory (doctor Story 34.4, FTFLAG-CAP-7).",
    )
    parser.add_argument("--root", default=None, help="repo root to read (default: the checkout this script lives in)")
    parser.add_argument(
        "--out-dir", default=None, help=f"where to write the reports (default: <root>/{OUT_REL.as_posix()})"
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(list(argv) if argv is not None else None)
    root = Path(args.root).resolve() if args.root else REPO_ROOT
    out_dir = Path(args.out_dir) if args.out_dir else root / OUT_REL
    try:
        reports = build_reports(root)
        write_reports(out_dir, reports)
    except flag_rule.FlagRuleError as exc:
        print(f"[flag-inventory] unknown -- {exc}", file=sys.stderr)
        return 2
    except OSError as exc:
        print(f"[flag-inventory] unknown -- cannot write the reports to {out_dir}: {exc}", file=sys.stderr)
        return 2
    except Exception as exc:  # noqa: BLE001 -- a crash is unknown, never a partial or a false report
        print(f"[flag-inventory] unknown -- the inventory crashed: {exc.__class__.__name__}: {exc}", file=sys.stderr)
        return 2
    print(f"[flag-inventory] wrote {len(reports)} report(s) to {out_dir}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
