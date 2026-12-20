#!/usr/bin/env python3
"""Judge whether herald's outputs still match the tree: structural drift only.

HERALD-CAP-66 (the currency check), herald:AD-24 (one clone-pure script; herald wraps it,
doctor judges it -- DOCTOR-CAP-101 runs it from doctor's own checkout with
``--json --root <target>``). Herald Stories 67.4 and 74.4.

    python scripts/deck_currency.py --root <path> [--json] [--deck <slug> ...]

The script imports only the standard library, PyYAML and two modules of the shared leaf,
``pyforge.core.planning_store`` and ``pyforge.core.ticket_tree`` (third-party free: ``planning_store`` imports
``errors`` and ``roster``, ``ticket_tree`` ``errors``, ``process`` and ``planning_store``), loaded from the judged tree's
``src/shared/packages/pyforge-core/src`` (``store_modules``; herald Story 74.4). It reads only the tree at ``--root`` (its tracked
files, listed by ``git ls-files`` when ``<path>`` is a git checkout, and the ticket tree the
two modules read), never runs a station CLI and never writes, so it runs from a blobless
clone (``git clone --filter=blob:none``). Where each station's ``contract.md`` sits, and
which Spec a capability's prefix names, it reads from the capability id map
(``docs/foundry/capability-id-map.yaml``, its ``prefixes`` and ``capabilities``), as data. Beyond those two store
modules the judged tree supplies data, never code: every ``git`` call runs with ``core.fsmonitor`` and ``core.untrackedCache`` off and no optional
locks, so a hook the judged repository configures never runs. It judges every deck under
``presentations/`` and herald's docs pages (``HERALD_PAGES``). A ``pyforge-*`` deck and the
docs pages take every rule; any other deck (a worked example such as ``agentic-sdlc``) keeps its narrative and
is held to the fleet's current names only (``cited-verb``, ``cited-flag``, ``cited-task``)
plus its stamps (``input-hash``).

The verdict is ``drifted`` when any finding is reported, ``current`` otherwise, and only
structural drift is a finding -- each names a deck, a surface and a line:

    cited-verb      a station command cited in a code span, or in a prose segment (a
                    paragraph, cell, ``<div>`` or SVG ``<text>``) that begins with a
                    station program and a verb-shaped word, whose verb (or sub-verb) is in
                    neither the station's recorded verb list (its deck's ``<station>_verbs``
                    fact, recorded from its own ``--help`` at the refresh) nor its
                    ``contract.md``
    cited-flag      a ``--flag`` in a cited station command that the cited station's own
                    ``contract.md`` does not name for it: a flag on a verb's row belongs to
                    that verb (and its sub-verbs), a flag the contract names anywhere else
                    belongs to the whole station; ``--help``, ``--version`` and the kernel's
                    ``--json``/``--format`` (``spec-pyforge-core``'s contract) are every
                    station's
    cited-task      a ``pixi run`` citing an environment or a task ``pixi.toml`` does not
                    declare
    missing-path    a repository path cited in a code span that the tree does not hold
                    (a path git ignores -- a generated, untracked artifact -- is not judged)
    moved-path      a path under ``planning-artifacts/`` cited in a code span: a v6
                    planning path the conversion moved into the ticket tree
    retired-cap     a capability whose map row marks it ``(retired <date>`` cited where the
                    line does not say it retired: by its prefixed id (``HERALD-CAP-12``,
                    judged against the Spec the prefix names, in whichever initiative holds
                    it), as ``spec-<slug>:CAP-n``, or bare (``CAP-n``, the deck's own Spec's)
    history-marker  a Story, Epic or pull-request id, or a ``YYYY-MM-DD`` date in running
                    text that is not a marked fact (CAP-65)
    roster-drift    a deck's recorded ``guild_stations`` that differs from the roster
    verbs-drift     a recorded ``<station>_verbs`` that differs from the station's
                    ``contract.md`` verbs (the station's verbs moved since the refresh)
    mark-drift      a ``data-fact`` mark of a structural row whose text is not the row's
    facts-row       a ``pyforge-*`` deck whose ``facts.yaml`` is missing or lacks a
                    structural row (``guild_stations``; ``<station>_verbs`` on a station
                    deck), or still carries a ``dream_log_<date>`` row (CAP-15)
    input-hash      a derived file whose stamp (``<file>.stamp.json``) records
                    ``"inputs": {"<repo path>": "<sha256 hex>"}`` and an input that no
                    longer hashes to it (or is gone)
    unclosed-ignore a ``deck-currency:ignore-start`` with no ``deck-currency:ignore-end``
                    after it; such a region exempts nothing

An author exempts a line with a ``deck-currency:ignore`` comment on it or on the line
before, and a region between ``deck-currency:ignore-start`` and ``deck-currency:ignore-end``
(the ``governance-currency:ignore`` precedent). An exemption never covers a
``history-marker`` or a ``retired-cap`` finding: the present-tense rule (CAP-65) has no
author override.

A count that moves with every merge (stories, epics, capabilities by marker) is re-read
from the tree and reported under ``volatile``; it never changes the verdict. What the
check could not judge (a stamp with no recorded input hashes) is listed under
``unjudged``, also never a verdict.

``--json`` prints one report (``scripts/deck_currency.py``'s contract with doctor's
``deck-currency`` source -- additive changes only)::

    {"schema_version": 1, "root": "<abs path>", "listing": "git" | "walk",
     "verdict": "current" | "drifted",
     "findings": [{"deck", "surface", "line", "rule", "detail"}, ...],
     "volatile": [{"deck", "fact", "recorded", "current"}, ...],
     "unjudged": [{"deck", "surface", "reason"}, ...],
     "decks": {"<deck>": {"findings": n, "volatile": n}, ...}}

Without ``--json`` it prints one line per finding and a closing ``verdict`` line.

Exit 0 on either verdict; exit 2 when it cannot run (a ``--root`` that is not a readable
tree, a tree with no ``presentations/``, guild roster, capability id map or shared leaf, a
``--deck`` naming no deck, a usage error, or any error while reading). Advisory: never a pull-request gate, never in
``detectors``/``detectors-ci``.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib
import json
import os
import re
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path
from types import ModuleType

import yaml

try:  # stdlib from Python 3.11; the cited-task rule is unjudged without it
    import tomllib
except ImportError:  # pragma: no cover - only on an interpreter older than 3.11
    tomllib = None  # type: ignore[assignment]

SCHEMA_VERSION = 1
ROSTER = "docs/governance/guild-roster.json"
PRESENTATIONS = "presentations"
HERALD_DOCS = "herald-docs"
# Herald's docs pages (HERALD-CAP-65): the eight docs/map.yaml registers and
# docs-site/README.md, outside the registry.
HERALD_PAGES = (
    "docs/how-to/presentation-deck.md",
    "docs/how-to/deploy-the-docs-site-to-github-enterprise-pages.md",
    "docs/how-to/run-herald-live-backend-locally.md",
    "docs/how-to/record-progress-claims-and-notices-with-herald.md",
    "docs/how-to/troubleshoot-herald-moments.md",
    "docs/reference/herald-web-dashboard.md",
    "docs/reference/herald-webhook-endpoint.md",
    "docs/explanation/herald-four-moments.md",
    "docs-site/README.md",
)
# The capability id map (steward Story 164.4): which Spec each prefix names, the initiative that holds it and the
# folder of its companions (`contract.md` among them), and each capability's dated marker.
ID_MAP = "docs/foundry/capability-id-map.yaml"
CONTRACT_NAME = "contract.md"
# The shared leaf whose two store modules the check loads from the judged tree (herald:AD-24 as Story 74.4 amends it).
CORE_SRC = "src/shared/packages/pyforge-core/src"
GUILD = "guild"
PACKAGE = "src/shared/packages/pyforge-{st}/pyproject.toml"
V6_PLANNING = "planning-artifacts/"
# Flags every argparse/click/typer program takes without its contract naming them.
UNIVERSAL_FLAGS = frozenset({"--help", "--version"})
# Programs `pixi run` may launch that are not pixi tasks (a task name is judged only when
# it is kebab-case and not one of these).
NON_TASK_PROGRAMS = frozenset({
    "rattler-build", "conda-smithy", "pre-commit", "conda-lock", "pixi-pack", "marshal-mcp",
    "pyforge-atlas", "validate-fast",
})
SKIP_WALK = frozenset({".git", ".pixi", "node_modules", "dist", "build_artifacts", "__pycache__"})
# Every git call against the judged tree: its config may name a program to run (an
# fsmonitor hook); beyond the two store modules the judged tree supplies data, never code.
GIT = ("git", "--no-optional-locks", "-c", "core.fsmonitor=false", "-c", "core.untrackedCache=false")

_VERB = re.compile(r"[a-z][a-z0-9_-]*")
_FLAG = re.compile(r"(?<![\w-])--[a-z0-9][a-z0-9-]*")
_ROW = re.compile(r"^\|\s*`([^`]+)`\s*\|")
_HEADING = re.compile(r"^#{1,6}\s+(.*)")
_CAP_DEF = re.compile(r"^\s*(?:-\s*\*\*|#+\s*\*{0,2})(CAP|HER)-(\d+)(?:\.\.(?:CAP-|HER-)?(\d+))?\b")
_CAP_MARKER = re.compile(r"\((shipped|ready|retired) \d{4}-\d{2}-\d{2}")
# A capability cited alone: by its Spec's prefix (`HERALD-CAP-17`, the map's prefixes), as
# `spec-pyforge-x:CAP-17`, or bare (`CAP-17`, the deck's own Spec's); never one end of a range
# (`CAP-1..CAP-7`, `HERALD-CAP-20–HERALD-CAP-23`) and never another qualifier's (`fnd:CAP-12`).
_CAP_REF = re.compile(
    r"(?<![\w.:–—-])(?:(spec-[a-z0-9-]+):|([A-Z][A-Z0-9]{0,5})-)?CAP-(\d+)"
    r"(?!\d|\.\.|\s*[–—-]\s*(?:(?:[A-Z][A-Z0-9]{0,5}-)?CAP-)?\d)")
_MAP_ID = re.compile(r"^\s*-\s*id:\s*[\"']?([^\"'\s]+)")
_MAP_MARKER = re.compile(r"^\s+marker:")
_RANGE_TAIL = re.compile(r"(?:\.\.|[–—-])\s*$")
_ENTRY = re.compile(r"^\s{2}(?P<key>[^:#\s][^:]*?):\s*(?P<val>[a-z][a-z-]*)\s*(#.*)?$")
HISTORY = (
    ("a Story id", re.compile(r"\bStor(?:y|ies)\s+\d+\.\d+")),
    ("an Epic id", re.compile(r"\bEpics?\s+\d+\b")),
    ("a pull-request id", re.compile(r"\b(?:PRs?|[Pp]ull [Rr]equests?)\s*#?\d+\b")),
    ("a pull-request number", re.compile(r"(?<![\w&#/])(?<!PR )(?<!PRs )(?<!request )(?<!requests )#\d{3,5}\b")),
    ("a date in running text", re.compile(r"(?<![\w./-])\d{4}-\d{2}-\d{2}(?![\w./-])")),
)
_SKIP_TAGS = frozenset({"style", "script", "title"})
_VOID_TAGS = frozenset({"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta",
                        "param", "source", "track", "wbr"})
_BLOCK_TAGS = frozenset({"div", "p", "li", "td", "th", "tr", "h1", "h2", "h3", "h4", "h5", "h6",
                         "section", "header", "footer", "br", "table", "ul", "ol", "text", "tspan"})
_CODE_TAGS = frozenset({"code", "pre", "kbd", "samp", "tt"})
_SEPARATORS = re.compile(r"\s+(?:·|\||&&|;|→|⇒)\s+|[;,]\s+|\n")
# A path token keeps `<`, `{` and `*` so a placeholder (`presentations/<slug>/`) is seen
# whole and skipped, never judged by its prefix.
_PATH_TOKEN = re.compile(r"[^\s`'\"()\[\],;|]+")
_PLACEHOLDER = re.compile(r"[*?{}<>$~…\[\]]")
# Prose that follows a program name in a code span (a quoted message such as `herald is
# not installed`) is not a verb.
_PROSE_WORDS = frozenset({"is", "are", "was", "were", "be", "the", "a", "an", "and", "or", "not", "no",
                          "has", "have", "had", "can", "cannot", "will", "does", "did", "to", "in",
                          "on", "of", "for", "with", "at", "by", "from", "as", "that", "this", "it"})
# An author's exemption, written in a comment on (or on the line before) the line it
# covers, or around a region -- the governance-currency:ignore precedent.
_IGNORE_LINE = re.compile(r"deck-currency:ignore(?![-\w])")
_IGNORE_START = "deck-currency:ignore-start"
_IGNORE_END = "deck-currency:ignore-end"
# The present-tense rule (CAP-65) has no author override.
UNIGNORABLE = frozenset({"history-marker", "retired-cap"})


class CannotRun(Exception):
    """The check cannot judge this tree: exit 2."""


def finding(deck: str, surface: str, line: int, rule: str, detail: str) -> dict:
    return {"deck": deck, "surface": surface, "line": line, "rule": rule, "detail": detail}


# ------------------------------------------------------------------ the tree

class Tree:
    """The tracked files of ``root``, read once; every reader goes through it."""

    def __init__(self, root: Path) -> None:
        self.root = root
        self.files, self.listing = self._list(root)
        self.dirs: set[str] = set()
        for f in self.files:
            parts = f.split("/")
            for i in range(1, len(parts)):
                self.dirs.add("/".join(parts[:i]))
        self.top = {f.split("/", 1)[0] for f in self.files if "/" in f}

    @staticmethod
    def _list(root: Path) -> tuple[set[str], str]:
        try:
            proc = subprocess.run([*GIT, "-C", str(root), "ls-files", "-z"], capture_output=True, check=False)
        except OSError:
            proc = None
        if proc is not None and proc.returncode == 0:
            listed = [p for p in proc.stdout.decode("utf-8", "surrogateescape").split("\0") if p]
            # A tracked file deleted in a working tree is not in the tree being judged.
            return {p for p in listed if os.path.lexists(root / p)}, "git"
        files: set[str] = set()
        for dirpath, dirnames, filenames in os.walk(root):
            dirnames[:] = sorted(d for d in dirnames if d not in SKIP_WALK)
            for name in filenames:
                files.add((Path(dirpath) / name).relative_to(root).as_posix())
        return files, "walk"

    def has(self, rel: str) -> bool:
        return rel in self.files or rel in self.dirs

    def text(self, rel: str) -> str | None:
        if rel not in self.files:
            return None
        try:
            return (self.root / rel).read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            return None

    def glob(self, pattern: str) -> list[str]:
        rx = re.compile("^" + re.escape(pattern).replace(r"\*", "[^/]*") + "$")
        return sorted(f for f in self.files if rx.match(f))

    def ignored(self, paths: list[str]) -> set[str]:
        """The paths git ignores (generated, untracked artifacts); empty off git."""
        if self.listing != "git" or not paths:
            return set()
        try:
            proc = subprocess.run([*GIT, "-C", str(self.root), "check-ignore", "--stdin", "-z"],
                                  input="\0".join(paths).encode("utf-8"), capture_output=True, check=False)
        except OSError:
            return set()
        if proc.returncode not in (0, 1):
            return set()
        return {p for p in proc.stdout.decode("utf-8").split("\0") if p}


# ------------------------------------------------------------- fleet sources

def store_modules(root: Path) -> tuple[ModuleType, ModuleType]:
    """``pyforge.core.planning_store`` and ``pyforge.core.ticket_tree`` from the judged tree's ``CORE_SRC``: they import
    the standard library and the leaf's ``errors``, ``roster`` and ``process`` alone, and read the ticket tree with no
    ``uv`` and no installed package. A process that has loaded them already (a test run) keeps its copy."""
    src = root / CORE_SRC
    if not (src / "pyforge" / "core" / "ticket_tree.py").is_file():
        raise CannotRun(f"{CORE_SRC}/pyforge/core holds no ticket_tree.py under --root: the store cannot be read")
    if str(src) not in sys.path:
        sys.path.insert(0, str(src))
    return importlib.import_module("pyforge.core.planning_store"), importlib.import_module("pyforge.core.ticket_tree")


def map_markers(text: str, rows: list) -> dict[str, tuple[str | None, int]]:
    """``{prefixed id: (marker, line)}`` from the capability id map: each row's first ``(shipped|ready|retired
    <date>`` marker (None when its marker holds none) and the map line the marker stands on."""
    lines: dict[str, int] = {}
    current = None
    for i, ln in enumerate(text.splitlines(), 1):
        if m := _MAP_ID.match(ln):
            current = m.group(1)
        elif current and _MAP_MARKER.match(ln):
            lines.setdefault(current, i)
    out: dict[str, tuple[str | None, int]] = {}
    for row in rows:
        if isinstance(row, dict) and row.get("id"):
            marker = _CAP_MARKER.search(str(row.get("marker") or ""))
            out[str(row["id"])] = (marker.group(1) if marker else None, lines.get(str(row["id"]), 1))
    return out


def frontmatter_status(path: Path) -> str:
    """A ticket file's frontmatter ``status``, "" when it states none."""
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeDecodeError):
        return ""
    if not lines or lines[0].strip() != "---":
        return ""
    for ln in lines[1:]:
        if ln.strip() == "---":
            break
        if ln.startswith("status:"):
            return ln.split(":", 1)[1].split("#", 1)[0].strip().strip("'\"")
    return ""


def contract_paths(text: str, programs: list[str]) -> tuple[set[tuple[str, ...]], set[str],
                                                         dict[tuple[str, ...], set[str]]]:
    """(verb paths, station flags, row flags) a station's ``contract.md`` lists, its
    retired sections skipped.

    A verb path is a table row whose first cell is a backticked command starting with one
    of ``programs`` (``steward keys encrypt`` -> ``("keys", "encrypt")``; the program's own
    row is ``()``). Each ``--flag`` named on such a row -- its first cell included
    (``mason recipe new --from-pypi``) -- is that row's (``row flags``, by path); a
    ``--flag`` named anywhere else -- an options section, a global-options table, prose --
    is the whole station's (``station flags``)."""
    paths: set[tuple[str, ...]] = set()
    flags: set[str] = set()
    rows: dict[tuple[str, ...], set[str]] = {}
    retired = False
    for ln in text.splitlines():
        h = _HEADING.match(ln)
        if h:
            retired = "retired" in h.group(1).lower()
            continue
        if retired:
            continue
        m = _ROW.match(ln)
        path: tuple[str, ...] | None = None
        if m:
            cmd = " ".join(m.group(1).split())
            for prog in sorted(programs, key=len, reverse=True):
                if cmd == prog or cmd.startswith(prog + " "):
                    words: list[str] = []
                    for w in cmd[len(prog):].split():
                        if not _VERB.fullmatch(w):
                            break
                        words.append(w)
                    path = tuple(words)
                    break
        if path is None:
            flags.update(_FLAG.findall(ln))
            continue
        if path:
            paths.add(path)
        rows.setdefault(path, set()).update(_FLAG.findall(ln))
    return paths, flags, rows


def console_entry(text: str) -> str | None:
    """The first ``[project.scripts]`` key (sorted), as ``scripts/deck_facts.py`` records it."""
    if tomllib is not None:
        try:
            scripts = (tomllib.loads(text).get("project") or {}).get("scripts") or {}
        except tomllib.TOMLDecodeError:
            return None
        return min(scripts) if scripts else None
    block = re.search(r"^\[project\.scripts\]\s*$(.*?)(?=^\[|\Z)", text, re.M | re.S)
    keys = re.findall(r"^\s*([A-Za-z0-9_.-]+)\s*=", block.group(1), re.M) if block else []
    return min(keys) if keys else None


class Fleet:
    """What the decks are judged against: roster, programs, contracts, tasks, Specs, and the ticket tree's counts."""

    def __init__(self, tree: Tree) -> None:
        self.tree = tree
        raw = tree.text(ROSTER)
        if raw is None:
            raise CannotRun(f"{ROSTER} is not a readable tracked file under --root")
        try:
            self.roster = [str(s) for s in json.loads(raw)["stations"]]
        except (ValueError, KeyError, TypeError) as exc:
            raise CannotRun(f"{ROSTER} has no readable `stations` list: {exc}") from exc
        self.programs: dict[str, str] = {}      # program -> station
        self.paths: dict[str, set[tuple[str, ...]]] = {}
        self.station_flags: dict[str, set[str]] = {}                      # station -> its flags
        self.row_flags: dict[str, dict[tuple[str, ...], set[str]]] = {}   # station -> verb path -> flags
        # Every station's: --help/--version, and the kernel's shared output flags.
        self.common_flags: set[str] = set(UNIVERSAL_FLAGS)
        self.planning_store, self.ticket_tree = store_modules(tree.root)
        raw_map = tree.text(ID_MAP)
        if raw_map is None:
            raise CannotRun(f"{ID_MAP} is not a readable tracked file under --root: it keeps the Specs' prefixes")
        try:
            data = yaml.safe_load(raw_map) or {}
            self.prefixes = {str(r["prefix"]): r for r in data.get("prefixes") or []}
            rows = list(data.get("capabilities") or [])
        except (yaml.YAMLError, KeyError, TypeError, AttributeError) as exc:
            raise CannotRun(f"{ID_MAP} has no readable `prefixes` and `capabilities`: {exc}") from exc
        self.markers = map_markers(raw_map, rows)  # prefixed id -> (marker, map line)
        # (Spec, number) -> prefixed id, in each Spec's own id space: how `spec-<slug>:CAP-n` and a bare CAP-n read
        self.spec_ids: dict[tuple[str, int], str] = {}
        own = {p for p, r in self.prefixes.items() if r.get("space", "CAP") == "CAP"}
        for row in rows:
            rid = str(row.get("id", "")) if isinstance(row, dict) else ""
            if rid.rsplit("-CAP-", 1)[0] in own and str(row.get("n", "")).isdigit():
                self.spec_ids[(str(row.get("spec")), int(row["n"]))] = rid
        # Spec -> the folder of its companions, from the map's prefixes and the store's resolver
        folders = {self.planning_store.initiative_dir(tree.root, name).name: name
                   for name in self.planning_store.initiatives()}
        self.companions: dict[str, str] = {}
        for row in self.prefixes.values():
            initiative = folders.get(str(row.get("initiative", "")))
            if initiative is None or row.get("space", "CAP") != "CAP":
                continue
            folder = self.planning_store.initiative_dir(tree.root, initiative)
            sub = str(row.get("companions") or ".")
            self.companions[str(row["spec"])] = (folder if sub == "." else folder / sub).relative_to(
                tree.root).as_posix()
        for st in self.roster:
            progs = [f"pyforge {st}"]
            entry = console_entry(tree.text(PACKAGE.format(st=st)) or "")
            if entry:
                progs.append(entry)
            for p in progs:
                self.programs[p] = st
            contract = self.contract(f"pyforge-{st}")
            if contract is not None:
                self.paths[st], self.station_flags[st], self.row_flags[st] = contract_paths(contract, progs)
        core = self.contract("pyforge-core")
        if core is not None:
            _core_paths, core_flags, core_rows = contract_paths(core, ["pyforge"])
            self.common_flags |= core_flags.union(*core_rows.values())
        self.tasks, self.envs = self._pixi()
        self._program_rx = re.compile(
            r"(?<![\w./-])(" + "|".join(re.escape(p).replace(r"\ ", r"\s+")
                                        for p in sorted(self.programs, key=len, reverse=True)) + r")(?=\s|$)")

    def _pixi(self) -> tuple[set[str] | None, set[str] | None]:
        raw = self.tree.text("pixi.toml")
        if raw is None or tomllib is None:
            return None, None
        try:
            cfg = tomllib.loads(raw)
        except tomllib.TOMLDecodeError:
            return None, None
        tasks: set[str] = set()

        def take(table: dict) -> None:
            tasks.update((table.get("tasks") or {}).keys())
            for target in (table.get("target") or {}).values():
                tasks.update((target.get("tasks") or {}).keys())

        take(cfg)
        for feat in (cfg.get("feature") or {}).values():
            take(feat)
        envs = set((cfg.get("environments") or {}).keys()) | {"default"}
        return tasks, envs

    def station(self, program: str) -> str:
        return self.programs[" ".join(program.split())]

    def allowed_flags(self, st: str, path: list[str]) -> tuple[set[str], tuple[str, ...] | None] | None:
        """(the flags ``st``'s contract names for the cited verb ``path``, the verb they
        were read from): the rows of the longest prefix of ``path`` the contract lists and
        of each of its ancestors, the station's own flags and the common ones -- every
        row's, read from no one verb (``None``), when no prefix is listed. ``None`` when the
        station has no contract (its flags cannot be judged)."""
        if st not in self.station_flags:
            return None
        rows = self.row_flags.get(st, {})
        allowed = self.common_flags | self.station_flags[st]
        depth = next((d for d in range(len(path), -1, -1) if tuple(path[:d]) in rows), None)
        if depth is None:
            return allowed.union(*rows.values()), None
        for d in range(depth + 1):
            allowed |= rows.get(tuple(path[:d]), set())
        return allowed, tuple(path[:depth])

    def contract(self, spec: str) -> str | None:
        """The ``contract.md`` the Spec ``spec`` carries beside its initiative ticket (its companions' folder)."""
        folder = self.companions.get(spec)
        return self.tree.text(f"{folder}/{CONTRACT_NAME}") if folder else None

    def cited(self, qualifier: str | None, prefix: str | None, number: int,
              own_spec: str | None) -> tuple[str, str | None, int] | None:
        """(prefixed id, marker, map line) of a cited capability: by its prefix, the Spec the map's prefixes name for
        it; as ``spec-<slug>:CAP-n`` or bare, that Spec's or the deck's own Spec's number. None when it names no
        capability the map holds."""
        if prefix:
            rid = f"{prefix}-CAP-{number}" if prefix in self.prefixes else None
        else:
            name = qualifier or own_spec
            rid = self.spec_ids.get((name.removeprefix("spec-"), number)) if name else None
        if rid is None or rid not in self.markers:
            return None
        return (rid, *self.markers[rid])

    def spec_markers(self, spec: str) -> list[str | None]:
        """The marker of each capability of the Spec ``spec`` (its own id space)."""
        return [self.markers[rid][0] for (name, _n), rid in self.spec_ids.items()
                if name == spec and rid in self.markers]

    def counts(self, initiative: str) -> tuple[str, str] | None:
        """('done/total' stories, 'done/total' epics) of one initiative's ticket tree, as ``deck_facts.py`` counts
        them (herald Story 74.3): a ``dropped`` story in neither figure, a ``built`` one in the total and never done;
        an epic done where its own file reads ``done``. None when the store holds no such initiative, or the resolver
        knows no initiative by that name."""
        try:
            folder = self.planning_store.initiative_dir(self.tree.root, initiative)
        except self.planning_store.PlanningStoreError:  # a roster station the store holds no initiative for yet
            return None
        if not folder.is_dir():
            return None
        stories = [r.status for r in self.ticket_tree.read_statuses(self.tree.root, initiative)
                   if r.status != "dropped"]
        breakdown = folder / "tickets" / "tickets.toml"
        epics = []
        if breakdown.is_file() and tomllib is not None:
            for epic in tomllib.loads(breakdown.read_text(encoding="utf-8")).get("epic", []):
                slug = str(epic.get("slug", ""))
                epics.append(frontmatter_status(folder / "tickets" / slug / f"{slug}.md") if slug else "")
        return (f"{sum(v == 'done' for v in stories)}/{len(stories)}",
                f"{sum(v == 'done' for v in epics)}/{len(epics)}")

    def match_programs(self, text: str):
        return self._program_rx.finditer(text)


# ---------------------------------------------------------------- surfaces

_ENV_FLAG_BEFORE = re.compile(r"(?:^|\s)(?:-e|--environment)(?:\s+|=)$")
_PROMPT = re.compile(r"^\$\s+")
# A word a sentence puts after its subject (`herald renders`, `doctor reads`, `herald
# stories done`): a third-person verb or a plural, ending in -s but not -ss. A prose
# segment whose first word after the program is one is running text, unless the
# station's own verbs name that word (`steward keys`, `marshal homes`).
_RUNNING_TEXT = re.compile(r"(?<!s)s$")


class Surface:
    """One file's visible text by line: prose (no code, no marks), code spans, marks, and
    the prose segments -- the text of each block (a paragraph, a cell, a ``<div>``, an
    SVG ``<text>``; a Markdown line or table cell), each with the line it starts on."""

    def __init__(self) -> None:
        self.prose: dict[int, list[str]] = {}
        self.full: dict[int, list[str]] = {}
        self.codes: list[tuple[int, str]] = []
        self.marks: list[tuple[int, str, str]] = []
        self.segments: list[tuple[int, str]] = []

    def add(self, store: dict[int, list[str]], line: int, text: str) -> None:
        store.setdefault(line, []).append(text)

    def lines(self, store: dict[int, list[str]]) -> list[tuple[int, str]]:
        return [(n, " ".join("".join(parts).split())) for n, parts in sorted(store.items())]


class _HTMLSurface(HTMLParser):
    def __init__(self, surface: Surface) -> None:
        super().__init__(convert_charrefs=True)
        self.s = surface
        self._stack: list[tuple[str, bool, str | None]] = []   # (tag, opens code, opens mark id)
        self._skip = 0
        self._code: tuple[int, list[str]] | None = None
        self._mark: tuple[int, str, list[str]] | None = None
        self._segment: tuple[int, list[str]] | None = None

    def flush_segment(self) -> None:
        if self._segment is not None:
            text = " ".join("".join(self._segment[1]).split())
            if text:
                self.s.segments.append((self._segment[0], text))
            self._segment = None

    def _boundary(self, tag: str) -> None:
        if tag in _BLOCK_TAGS and not self._skip:
            line = self.getpos()[0]
            self.s.add(self.s.prose, line, " ")
            self.s.add(self.s.full, line, " ")
            if self._code:
                self._code[1].append("\n")  # a <br> or a block inside code ends a command
            self.flush_segment()

    def handle_starttag(self, tag, attrs):
        if tag in _SKIP_TAGS:
            self._skip += 1
        self._boundary(tag)
        if tag in _VOID_TAGS:
            return
        attr = {k: (v or "") for k, v in attrs}
        is_code = (tag in _CODE_TAGS or "code" in attr.get("class", "").split()
                   or "monospace" in attr.get("style", ""))
        opens_code = is_code and self._code is None and not self._skip
        if opens_code:
            self._code = (self.getpos()[0], [])
        mark_id = None
        if "data-fact" in attr and self._mark is None and not self._skip:
            mark_id = attr["data-fact"]
            self._mark = (self.getpos()[0], mark_id, [])
        self._stack.append((tag, opens_code, mark_id))

    def handle_startendtag(self, tag, attrs):
        self._boundary(tag)

    def handle_endtag(self, tag):
        if tag in _SKIP_TAGS and self._skip:
            self._skip -= 1
        if tag in _VOID_TAGS or not any(t == tag for t, _, _ in self._stack):
            return
        while self._stack:
            t, opens_code, mark_id = self._stack.pop()
            if opens_code and self._code is not None:
                self.s.codes.append((self._code[0], "".join(self._code[1])))
                self._code = None
            if mark_id is not None and self._mark is not None:
                line, fid, buf = self._mark
                self.s.marks.append((line, fid, " ".join("".join(buf).split())))
                self._mark = None
            if t == tag:
                break
        self._boundary(tag)

    def handle_data(self, data):
        if self._skip:
            return
        line = self.getpos()[0]
        for i, piece in enumerate(data.split("\n")):
            self.s.add(self.s.full, line + i, piece)
            if self._code is None and self._mark is None:
                self.s.add(self.s.prose, line + i, piece)
                if self._segment is None and piece.strip():
                    self._segment = (line + i, [])
                if self._segment is not None:
                    self._segment[1].append(piece + ("\n" if i < data.count("\n") else ""))
        if self._code is not None:
            self._code[1].append(data)
        if self._mark is not None:
            self._mark[2].append(data)


def html_surface(text: str) -> Surface:
    s = Surface()
    p = _HTMLSurface(s)
    p.feed(text)
    p.close()
    p.flush_segment()
    return s


_MD_BLOCKS = re.compile(r"<!--.*?-->|<style\b.*?</style>|<script\b.*?</script>", re.S | re.I)
_MD_MARK = re.compile(r"""<(\w+)\b[^>]*\bdata-fact\s*=\s*["']([^"']*)["'][^>]*>(.*?)</\1>""")
_MD_CODE = re.compile(r"(`+)(.+?)\1")
_MD_TAG = re.compile(r"</?[A-Za-z][^>]*>")
# What opens a Markdown line before its text: a heading, quote, list or task marker.
_MD_LEAD = re.compile(r"^(?:#{1,6}\s+|>\s*|[-*+]\s+(?:\[[ xX]\]\s+)?|\d+[.)]\s+)+")


def markdown_surface(text: str) -> Surface:
    """Markdown (a Marp source, a docs page): front matter, comments and style/script
    blocks are not visible; fenced blocks and backtick spans are code."""
    blank = lambda m: re.sub(r"[^\n]", " ", m.group(0))  # noqa: E731 - keeps line numbers
    lines = text.split("\n")
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                lines[: i + 1] = [""] * (i + 1)
                break
    body = _MD_BLOCKS.sub(blank, "\n".join(lines))
    s = Surface()
    fence: str | None = None
    for n, ln in enumerate(body.split("\n"), 1):
        stripped = ln.strip()
        opener = re.match(r"^(```|~~~)", stripped)
        if fence is not None:
            if stripped.startswith(fence):
                fence = None
            else:
                s.codes.append((n, ln))
                s.add(s.full, n, ln)
            continue
        if opener:
            fence = opener.group(1)
            continue
        s.add(s.full, n, _MD_TAG.sub(" ", ln))
        for m in _MD_MARK.finditer(ln):
            s.marks.append((n, m.group(2), " ".join(_MD_TAG.sub(" ", m.group(3)).split())))
        prose = _MD_MARK.sub(" ", ln)
        for m in _MD_CODE.finditer(prose):
            s.codes.append((n, m.group(2)))
        prose = _MD_CODE.sub(" ", prose)
        s.add(s.prose, n, _MD_TAG.sub(" ", prose))
        for cell in _MD_TAG.sub(" ", prose).split("|"):
            cell = _MD_LEAD.sub("", cell.strip())
            if cell:
                s.segments.append((n, " ".join(cell.split())))
    return s


def ignored_lines(text: str) -> tuple[set[int], int | None]:
    """(lines an author exempted, the line of an ``ignore-start`` left unclosed or None):
    a ``deck-currency:ignore`` line and the one after it, and every line from
    ``deck-currency:ignore-start`` through the next ``deck-currency:ignore-end``. A region
    with no end exempts nothing; the caller names it (``unclosed-ignore``)."""
    out: set[int] = set()
    start: int | None = None
    region: list[int] = []
    for n, ln in enumerate(text.splitlines(), 1):
        if start is None and _IGNORE_START in ln:
            start, region = n, []
        if start is not None:
            region.append(n)
        if _IGNORE_LINE.search(ln):
            out.update((n, n + 1))
        if start is not None and _IGNORE_END in ln:
            out.update(region)
            start = None
    return out, start


def read_surface(tree: Tree, rel: str) -> tuple[Surface, set[int], int | None] | None:
    text = tree.text(rel)
    if text is None:
        return None
    surface = markdown_surface(text) if rel.endswith(".md") else html_surface(text)
    return (surface, *ignored_lines(text))


def deck_surfaces(tree: Tree, slug: str) -> list[str]:
    """A deck's text surfaces: its project pages and notes, Marp sources and narration
    extracts, and the React deck's slide fragments. Exports are judged by their stamps."""
    base = f"{PRESENTATIONS}/{slug}/"
    out = []
    for f in sorted(tree.files):
        if not f.startswith(base):
            continue
        rest = f[len(base):]
        if (re.fullmatch(r"project/[^/]+\.(?:html|md)", rest)
                or re.fullmatch(r"src/marp/[^/]+\.md", rest)
                or re.fullmatch(r"src/slides/fragments/[^/]+\.html", rest)):
            out.append(f)
    return out


# ------------------------------------------------------------------- rules

class Judge:
    def __init__(self, tree: Tree, fleet: Fleet) -> None:
        self.tree = tree
        self.fleet = fleet
        self.findings: list[dict] = []
        self.volatile: list[dict] = []
        self.unjudged: list[dict] = []
        self.recorded: dict[str, list[str]] = {}       # station -> recorded verbs
        self.facts: dict[str, dict[str, dict]] = {}     # deck -> rows
        self.fact_errors: dict[str, str] = {}           # deck -> why its facts.yaml is unreadable
        self._path_candidates: list[tuple[str, str, int, str]] = []

    # --- facts -----------------------------------------------------------------

    def load_facts(self, slug: str) -> None:
        """Read a deck's facts.yaml (no finding here: ``judge_facts`` names what is wrong),
        and a station deck's recorded verb list, which every deck's citations are judged by."""
        text = self.tree.text(f"{PRESENTATIONS}/{slug}/facts.yaml")
        if text is None:
            self.fact_errors[slug] = "no facts.yaml: the deck records no structural facts (CAP-15)"
            return
        try:
            doc = yaml.safe_load(text) or {}
            rows = {str(f["id"]): f for f in doc.get("facts") or []}
        except (yaml.YAMLError, AttributeError, KeyError, TypeError) as exc:
            self.fact_errors[slug] = f"facts.yaml is not readable: {' '.join(str(exc).split())}"
            return
        self.facts[slug] = rows
        st = slug[len("pyforge-"):] if slug.startswith("pyforge-") else None
        if st in self.fleet.roster and f"{st}_verbs" in rows:
            self.recorded[st] = [v.strip() for v in str(rows[f"{st}_verbs"]["value"]).split(",") if v.strip()]

    def judge_facts(self, slug: str) -> None:
        if not slug.startswith("pyforge-"):
            return
        rel = f"{PRESENTATIONS}/{slug}/facts.yaml"
        rows = self.facts.get(slug)
        if rows is None:
            self.findings.append(finding(slug, rel, 1, "facts-row", self.fact_errors.get(slug, "no facts.yaml")))
            return
        text = self.tree.text(rel) or ""
        at = {m.group(1): n for n, ln in enumerate(text.splitlines(), 1)
              if (m := re.match(r"^\s*-\s*id:\s*(\S+)", ln))}
        st = slug[len("pyforge-"):]
        if "guild_stations" not in rows:
            self.findings.append(finding(slug, rel, 1, "facts-row",
                                         "no guild_stations row: re-derive the facts at the refresh (CAP-15)"))
        else:
            recorded = [v.strip() for v in str(rows["guild_stations"]["value"]).split(",") if v.strip()]
            if recorded != self.fleet.roster:
                self.findings.append(finding(
                    slug, rel, at.get("guild_stations", 1), "roster-drift",
                    f"records guild_stations {', '.join(recorded)!r}; the roster is "
                    f"{', '.join(self.fleet.roster)!r}"))
        if st in self.fleet.roster:
            vid = f"{st}_verbs"
            if vid not in rows:
                self.findings.append(finding(
                    slug, rel, 1, "facts-row",
                    f"no {vid} row: record {st}'s verbs from its own --help at the refresh (CAP-15)"))
            elif self.fleet.paths.get(st):
                tops = {p[0] for p in self.fleet.paths[st]}
                have = set(self.recorded.get(st, []))
                added, dropped = sorted(tops - have), sorted(have - tops)
                if added or dropped:
                    parts = ([f"contract.md adds {', '.join(added)}"] if added else []) + (
                        [f"contract.md no longer lists {', '.join(dropped)}"] if dropped else [])
                    self.findings.append(finding(slug, rel, at.get(vid, 1), "verbs-drift",
                                                 f"{vid} was recorded at the last refresh; " + "; ".join(parts)))
        dream_logs = sorted(k for k in rows if k.startswith("dream_log_"))
        if dream_logs:
            self.findings.append(finding(
                slug, rel, at.get(dream_logs[0], 1), "facts-row",
                f"{len(dream_logs)} dream_log_<date> row(s): a deck tells no dated history (CAP-15, CAP-65)"))
        self._volatile(slug, rows)

    def _volatile(self, slug: str, rows: dict[str, dict]) -> None:
        current: dict[str, str] = {}
        fleet = [0, 0, 0, 0]
        whole = True
        # every station's pair, then the ninth initiative's into the fleet totals only (herald Story 74.3's rows)
        for st in [*self.fleet.roster, GUILD]:
            pair = self.fleet.counts(st)
            if pair is None:
                whole = False
                continue
            s, e = pair
            for i, part in enumerate(s.split("/") + e.split("/")):
                fleet[i] += int(part)
            if st == GUILD:
                continue
            current[f"{st}_stories_done_total"], current[f"{st}_epics_done_total"] = s, e
            if slug == f"pyforge-{st}":
                current["stories_done_total"], current["epics_done_total"] = s, e
        if whole:
            current["fleet_stories_done_total"] = f"{fleet[0]}/{fleet[1]}"
            current["fleet_epics_done_total"] = f"{fleet[2]}/{fleet[3]}"
        markers = [m for m in self.fleet.spec_markers(slug) if m]
        if markers:
            for marker in ("shipped", "ready", "retired"):
                current[f"caps_{marker}"] = str(sum(1 for m in markers if m == marker))
        for fid in sorted(current):
            if fid in rows and str(rows[fid]["value"]) != current[fid]:
                self.volatile.append({"deck": slug, "fact": fid, "recorded": str(rows[fid]["value"]),
                                      "current": current[fid]})

    # --- surfaces --------------------------------------------------------------

    def judge_surface(self, deck: str, rel: str, own_spec: str | None, full_rules: bool,
                      bases: tuple[str, ...] = ()) -> None:
        read = read_surface(self.tree, rel)
        if read is None:
            self.unjudged.append({"deck": deck, "surface": rel, "reason": "not readable as UTF-8 text"})
            return
        surface, ignored, unclosed = read
        before, candidates = len(self.findings), len(self._path_candidates)
        self._judge_surface(deck, rel, surface, own_spec, full_rules, bases)
        if ignored:
            self.findings[before:] = [f for f in self.findings[before:]
                                      if f["line"] not in ignored or f["rule"] in UNIGNORABLE]
            self._path_candidates[candidates:] = [c for c in self._path_candidates[candidates:]
                                                  if c[2] not in ignored]
        if unclosed is not None:
            self.findings.append(finding(deck, rel, unclosed, "unclosed-ignore",
                                         f"{_IGNORE_START} has no {_IGNORE_END} after it: the region exempts nothing"))

    def _judge_surface(self, deck: str, rel: str, surface: Surface, own_spec: str | None,
                       full_rules: bool, bases: tuple[str, ...]) -> None:
        for line, code in surface.codes:
            self._commands(deck, rel, line, code)
            if full_rules:
                self._paths(deck, rel, line, code, bases)
        for line, text in surface.segments:
            self._prose_command(deck, rel, line, text)
        if not full_rules:
            return
        self._marks(deck, rel, surface)
        full = dict(surface.lines(surface.full))
        for line, text in full.items():
            self._caps(deck, rel, line, text, own_spec)
        for line, text in surface.lines(surface.prose):
            for what, rx in HISTORY:
                hits = sorted(set(m.group(0) for m in rx.finditer(text)))
                if hits:
                    self.findings.append(finding(deck, rel, line, "history-marker",
                                                 f"{what}: {', '.join(hits[:3])}"))

    def _commands(self, deck: str, rel: str, line: int, code: str) -> None:
        for segment in _SEPARATORS.split(code):
            self._pixi_run(deck, rel, line, segment)
            # The first program in a segment is the command; a later one is its argument
            # (`mason doctor --format json` cites mason, not doctor).
            # A pixi environment name (`pixi run -e pyforge-atlas …`) can spell a console entry; it is the
            # value of -e/--environment, not a program.
            m = next((c for c in self.fleet.match_programs(segment)
                      if not _ENV_FLAG_BEFORE.search(segment[: c.start()])), None)
            if m is not None:
                program = " ".join(m.group(1).split())
                self._station_command(deck, rel, line, program, segment[m.end():])

    def _prose_command(self, deck: str, rel: str, line: int, text: str) -> None:
        """A prose segment outside code markup is judged as a command only when it begins
        with a station program followed by a verb-shaped word (``<td>steward estate
        refresh</td>``, an SVG ``<text>herald deck currency</text>``), each command of a
        ``·``- or ``→``-joined run judged on its own -- running text that only names a
        station is not a command."""
        for i, piece in enumerate(_SEPARATORS.split(text.strip())):
            piece = _PROMPT.sub("", piece.strip())
            m = next(iter(self.fleet.match_programs(piece)), None)
            words = piece[m.end():].split() if m is not None and m.start() == 0 else []
            program = " ".join(m.group(1).split()) if m is not None else ""
            if (not words or not _VERB.fullmatch(words[0]) or words[0] in _PROSE_WORDS
                    # `herald renders …`: the station is the subject of a sentence, not a program
                    or (_RUNNING_TEXT.search(words[0])
                        and words[0] not in self._known_verbs(self.fleet.station(program)))):
                if i == 0:
                    return  # the segment does not begin with a station command
                continue
            self._station_command(deck, rel, line, program, piece[m.end():])

    def _known_verbs(self, st: str) -> set[str]:
        return set(self.recorded.get(st, [])) | {p[0] for p in self.fleet.paths.get(st, set())}

    def _pixi_run(self, deck: str, rel: str, line: int, segment: str) -> None:
        m = re.search(r"(?<![\w-])pixi\s+run\b(.*)", segment)
        if not m or self.fleet.tasks is None:
            return
        tokens = m.group(1).split()
        i = 0
        while i < len(tokens) and tokens[i].startswith("-"):
            flag = tokens[i]
            if flag in ("-e", "--environment", "--manifest-path") and i + 1 < len(tokens):
                env = tokens[i + 1]
                if flag != "--manifest-path" and not _PLACEHOLDER.search(env) and env not in (self.fleet.envs or ()):
                    self.findings.append(finding(deck, rel, line, "cited-task",
                                                 f"`pixi run -e {env}`: pixi.toml declares no environment {env}"))
                i += 2
                continue
            if flag.startswith("--environment=") or flag.startswith("-e="):
                i += 1
                continue
            i += 1
        if i >= len(tokens):
            return
        task = tokens[i].strip("`'\".,)")
        if ("-" in task and _VERB.fullmatch(task) and task not in self.fleet.tasks
                and task not in NON_TASK_PROGRAMS and task not in self.fleet.programs):
            self.findings.append(finding(deck, rel, line, "cited-task",
                                         f"`pixi run {task}`: pixi.toml declares no task {task}"))

    def _station_command(self, deck: str, rel: str, line: int, program: str, rest: str) -> None:
        st = self.fleet.station(program)
        path: list[str] = []
        flags: list[str] = []
        open_path = True
        for tok in rest.split():
            tok = tok.strip("`'\".,)")
            if tok.startswith("-"):
                # verbs precede options; a word after an option is its value, not a verb
                open_path = False
                if tok.startswith("--"):
                    flags.append(tok.split("=", 1)[0])
                continue
            # `herald success validate: supply …` (a quoted message): the colon ends the command
            ends = tok.endswith(":")
            tok = tok.rstrip(":")
            if not tok:
                continue
            if open_path and _VERB.fullmatch(tok) and tok not in _PROSE_WORDS:
                path.append(tok)
            else:
                open_path = False
            if ends:
                open_path = False
        judged = self.fleet.allowed_flags(st, path)
        for flag in flags:
            if judged is not None and flag not in judged[0]:
                verb = " ".join([program, *judged[1]]) if judged[1] is not None else program
                where = f"for {verb}" if judged[1] is not None else "for any verb"
                self.findings.append(finding(deck, rel, line, "cited-flag",
                                             f"`{verb} … {flag}`: {st}'s contract.md names no {flag} {where}"))
        if not path:
            return
        recorded = self.recorded.get(st)
        known = self.fleet.paths.get(st) or set()
        tops = {p[0] for p in known}
        top = path[0]
        if (recorded and top not in recorded) or (tops and top not in tops):
            where = []
            if recorded and top not in recorded:
                where.append("the recorded verb list")
            if tops and top not in tops:
                where.append("contract.md")
            self.findings.append(finding(deck, rel, line, "cited-verb",
                                         f"`{program} {top}`: {st} has no verb {top} ({' or '.join(where)})"))
            return
        for d in range(1, len(path)):
            children = {p[d] for p in known if len(p) > d and p[:d] == tuple(path[:d])}
            if not children:
                return
            if path[d] not in children:
                cited = " ".join([program, *path[: d + 1]])
                self.findings.append(finding(deck, rel, line, "cited-verb",
                                             f"`{cited}`: contract.md lists no {' '.join(path[: d + 1])}"))
                return

    def _paths(self, deck: str, rel: str, line: int, code: str, bases: tuple[str, ...]) -> None:
        """A repository path cited in a code span: judged when its first segment is a
        top-level directory of the tree, and found when it exists from the repository
        root or from one of ``bases`` (the deck, the surface's own directory, the
        station's package -- decks cite package- and deck-relative paths)."""
        for m in _PATH_TOKEN.finditer(code):
            tok = m.group(0).rstrip(".:")
            tok = re.sub(r":\d+(?:-\d+)?$", "", tok)
            if tok.startswith("./"):
                tok = tok[2:]
            if "/" not in tok or _PLACEHOLDER.search(tok) or "://" in tok:
                continue
            if V6_PLANNING in tok:
                self.findings.append(finding(deck, rel, line, "moved-path",
                                             f"`{tok.rstrip('/')}`: a v6 planning path; the conversion moved it "
                                             "into the ticket tree"))
                continue
            if tok.split("/", 1)[0] not in self.tree.top:
                continue
            path = tok.rstrip("/")
            if not any(self.tree.has(f"{b}/{path}" if b else path) for b in ("", *bases)):
                self._path_candidates.append((deck, rel, line, path))

    def flush_paths(self) -> None:
        asked = sorted({q for *_, p in self._path_candidates for q in (p, p + "/")})
        ignored = {p.rstrip("/") for p in self.tree.ignored(asked)}
        for deck, rel, line, path in self._path_candidates:
            if path not in ignored:
                self.findings.append(finding(deck, rel, line, "missing-path",
                                             f"`{path}`: the tree holds no such path"))
        self._path_candidates = []

    def _marks(self, deck: str, rel: str, surface: Surface) -> None:
        rows = self.facts.get(deck, {})
        for line, fid, text in surface.marks:
            if not (fid == "guild_stations" or fid.endswith("_verbs")):
                continue
            row = rows.get(fid)
            if row is None:
                self.findings.append(finding(deck, rel, line, "mark-drift",
                                             f"marks {fid} \"{text}\": facts.yaml records no {fid} row"))
                continue
            literals = [str(row.get("value"))] + [str(s) for s in row.get("shown_as") or []]
            if text not in literals and " ".join(text.split()) not in literals:
                self.findings.append(finding(deck, rel, line, "mark-drift",
                                             f"marks {fid} \"{text}\"; recorded \"{row.get('value')}\""))

    def _caps(self, deck: str, rel: str, line: int, text: str, own_spec: str | None) -> None:
        if "retir" in text.lower():
            return
        for m in _CAP_REF.finditer(text):
            if _RANGE_TAIL.search(text[: m.start()]):
                continue
            hit = self.fleet.cited(m.group(1), m.group(2), int(m.group(3)), own_spec)
            if hit is not None and hit[1] == "retired":
                self.findings.append(finding(deck, rel, line, "retired-cap",
                                             f"{m.group(0)} is shown live; {ID_MAP}:{hit[2]} marks {hit[0]} "
                                             "retired"))

    # --- derived files ---------------------------------------------------------

    def judge_stamps(self, deck: str) -> None:
        base = f"{PRESENTATIONS}/{deck}/"
        for rel in sorted(f for f in self.tree.files if f.startswith(base) and f.endswith(".stamp.json")):
            try:
                stamp = json.loads(self.tree.text(rel) or "")
            except ValueError:
                self.unjudged.append({"deck": deck, "surface": rel, "reason": "stamp is not JSON"})
                continue
            inputs = stamp.get("inputs") if isinstance(stamp, dict) else None
            if not isinstance(inputs, dict) or not inputs:
                self.unjudged.append({"deck": deck, "surface": rel, "reason": "stamp records no input hashes"})
                continue
            kind = Path(rel).name
            if kind.endswith((".pptx.stamp.json", ".html.stamp.json")) and not any(
                str(src).endswith("fonts/fonts.json") for src in inputs
            ):
                self.findings.append(finding(
                    deck, rel, 1, "input-hash",
                    "stamp is missing the font manifest (fonts/fonts.json) its target kind records",
                ))
            for src, digest in sorted(inputs.items()):
                path = self.tree.root / str(src)
                if str(src) not in self.tree.files:
                    self.findings.append(finding(deck, rel, 1, "input-hash",
                                                 f"input {src} is gone; the derived file was made from it"))
                    continue
                now = hashlib.sha256(path.read_bytes()).hexdigest()
                if now != str(digest):
                    self.findings.append(finding(deck, rel, 1, "input-hash",
                                                 f"input {src} hashes {now[:12]}…, the stamp records "
                                                 f"{str(digest)[:12]}…: re-derive at the refresh"))


# --------------------------------------------------------------------- run

def judge(root: Path, decks: list[str] | None = None) -> dict:
    if not root.is_dir() or not os.access(root, os.R_OK | os.X_OK):
        raise CannotRun(f"--root {root} is not a readable directory")
    tree = Tree(root)
    if not any(f.startswith(PRESENTATIONS + "/") for f in tree.files):
        raise CannotRun(f"--root {root} holds no tracked {PRESENTATIONS}/ tree")
    fleet = Fleet(tree)
    judge_ = Judge(tree, fleet)
    all_decks = sorted({f.split("/")[1] for f in tree.files
                        if f.startswith(PRESENTATIONS + "/") and f.count("/") >= 2
                        and not f.split("/")[1].startswith(("_", "."))})
    unknown = sorted({d for d in decks or () if d not in all_decks and d != HERALD_DOCS})
    if unknown:
        raise CannotRun(f"--deck {', '.join(unknown)}: no such deck under {PRESENTATIONS}/ "
                        f"(a deck is {PRESENTATIONS}/<slug>/; {HERALD_DOCS} names herald's docs pages)")
    chosen = all_decks if decks is None else [d for d in all_decks if d in decks]
    # Every deck's facts are read first: a station deck's recorded verb list judges the
    # citations on every other deck, whichever decks this run judges.
    for slug in all_decks:
        judge_.load_facts(slug)
    for slug in chosen:
        full_rules = slug.startswith("pyforge-")
        judge_.judge_facts(slug)
        spec_name = f"spec-{slug}" if full_rules else None
        package = PACKAGE.format(st=slug[len("pyforge-"):]).rsplit("/", 1)[0]
        for rel in deck_surfaces(tree, slug):
            bases = (f"{PRESENTATIONS}/{slug}", rel.rsplit("/", 1)[0], package)
            judge_.judge_surface(slug, rel, spec_name, full_rules, bases)
        judge_.judge_stamps(slug)
    if decks is None or HERALD_DOCS in decks:
        herald_package = PACKAGE.format(st="herald").rsplit("/", 1)[0]
        for rel in HERALD_PAGES:
            if rel in tree.files:
                judge_.judge_surface(HERALD_DOCS, rel, "spec-pyforge-herald", True,
                                     (rel.rsplit("/", 1)[0], herald_package))
            else:
                judge_.findings.append(finding(HERALD_DOCS, rel, 1, "missing-path",
                                               "a herald docs page CAP-65 names is not in the tree"))
    judge_.flush_paths()
    findings = sorted(judge_.findings, key=lambda f: (f["deck"], f["surface"], f["line"], f["rule"], f["detail"]))
    counts: dict[str, dict[str, int]] = {}
    for slug in [*chosen, *([HERALD_DOCS] if decks is None or HERALD_DOCS in decks else [])]:
        counts[slug] = {"findings": sum(f["deck"] == slug for f in findings),
                        "volatile": sum(v["deck"] == slug for v in judge_.volatile)}
    return {
        "schema_version": SCHEMA_VERSION,
        "root": str(root.resolve()),
        "listing": tree.listing,
        "verdict": "drifted" if findings else "current",
        "findings": findings,
        "volatile": judge_.volatile,
        "unjudged": judge_.unjudged,
        "decks": counts,
    }


def render_text(report: dict) -> str:
    out = [f"{f['deck']}  {f['surface']}:{f['line']}  {f['rule']}  {f['detail']}" for f in report["findings"]]
    for v in report["volatile"]:
        out.append(f"volatile  {v['deck']}  {v['fact']}  recorded \"{v['recorded']}\", now \"{v['current']}\"")
    drifted = sum(1 for c in report["decks"].values() if c["findings"])
    out.append(f"verdict   {report['verdict']}: {len(report['findings'])} finding(s) in {drifted} of "
               f"{len(report['decks'])} deck(s); {len(report['volatile'])} volatile count(s) reported, "
               f"never a verdict; {len(report['unjudged'])} unjudged")
    return "\n".join(out) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="deck_currency.py", description=__doc__.splitlines()[0])
    ap.add_argument("--root", required=True, type=Path, help="the tree to judge (a checkout or clone)")
    ap.add_argument("--json", "-j", action="store_true", help="print one JSON report")
    ap.add_argument("--deck", action="append", metavar="SLUG",
                    help=f"judge only this deck (repeatable; `{HERALD_DOCS}` names herald's docs pages)")
    args = ap.parse_args(argv)
    try:
        report = judge(args.root, args.deck)
    except CannotRun as exc:
        print(f"deck_currency: cannot run: {exc}", file=sys.stderr)
        return 2
    except Exception as exc:  # noqa: BLE001 - any read error is "cannot run" (exit 2), never a verdict
        print(f"deck_currency: cannot run: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        sys.stdout.write(render_text(report))
    return 0


if __name__ == "__main__":
    sys.exit(main())
