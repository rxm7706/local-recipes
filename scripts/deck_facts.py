#!/usr/bin/env python3
"""Derive a deck's fact ledger, check its poster against it, and refresh it.

``presentations/<slug>/facts.yaml`` is the per-deck fact ledger (contract:
``spec-deck-family-currency`` CAP-2 / CAP-5 / CAP-6 -- herald Stories 20.2 and
20.14 -- shape in its ``facts-ledger.md``):
every count / version / status / date a poster shows has a row -- ``id``,
``value``, ``source``, ``method``, ``shown_as`` -- re-derived from TRACKED live
sources only. Nothing here reads ``implementation-artifacts/``, another poster,
or memory; a fact the derivation cannot source is omitted and named on stderr,
never guessed. The counts are the ticket tree's (herald Story 74.3): stories and
epics through ``pyforge.core.ticket_tree`` and the initiative breakdowns, a Spec's
capabilities from the initiative ticket it is folded into, and their markers from
the capability id map; every store path comes from ``pyforge.core.planning_store``.

Deterministic on purpose: facts are sorted by ``id``, ``tree`` is the HEAD sha
(suffixed ``-dirty`` when tracked files were uncommitted) and ``derived_at`` the
HEAD commit date. The ledger is rewritten only when a row (or the deck or persona)
moved: a re-derive whose only change would be ``tree`` / ``derived_at`` writes
nothing, so a refresh on unchanged inputs adds nothing to git (herald Story 67.5,
HERALD-CAP-21, HERALD-CAP-36), and a dirty tree is recorded, never refused.

Both verbs walk every MARKED surface of the deck (Story 21.3, CAP-2) -- the
poster (always, whether marked or not, as before), plus the
Infographic Deck, the exec summary and the three marp sources, each included
only when it exists AND already carries at least one ``data-fact`` occurrence
(``discover_surfaces``). A surface with no marks is invisible to both verbs, so
a deck where only the poster is marked -- the whole fleet as of this story --
behaves exactly as before.

``--check`` reads each walked surface's visible text (``<style>``/``<script>``/
``<title>`` skipped) and reports, per surface, one line per finding, headed by
which surface it is; a clean surface prints no block at all:

    <surface>: presentations/<slug>/<file>   only printed when that surface has a finding
    unmarked   a visible n/n, x.y.z (optional leading v) or YYYY-MM-DD token
               matching no row (per surface)
    mismatch   a ``data-fact="<id>"`` element whose text is neither the row's
               value nor one of its shown_as literals (per surface)
    drifted    a row whose fresh derivation differs from the file (ledger-wide,
               not surface-scoped)
    dated      a date row whose fresh derivation differs: reported, never
               counted as drift (a date never moves a verdict)
    unsourced  a row the current run could not derive (its omit reason follows;
               ledger-wide)
    unshown    a row neither marked nor shown anywhere across every walked
               surface (deck-wide)
    summary   <slug>: N unmarked, M mismatch, D drifted, U unsourced, S unshown; facts R/T

N/M/R/T above are summed across every walked surface, so this final line is
byte-identical to the pre-21.3 poster-only line whenever nothing but the poster
is marked.

``--refresh`` (CAP-6, herald Story 20.14; walked per surface since Story 21.3)
re-derives and writes the ledger, then rewrites the text of every
``data-fact="<id>"`` element -- on every walked surface -- whose text is
neither the fresh row's value nor one of its shown_as literals. The
replacement is the fresh literal with the OLD text's shape (``848/878`` ->
``852/878``, ``848 of 878`` -> ``852 of 878``, ``v0.11.1`` -> ``v0.11.2``), so
authored shapes survive; only the text inside a rewritten mark changes,
everything else stays byte-identical. Marks are located with the same tag
bookkeeping ``--check`` uses, so ``--refresh`` rewrites only what ``--check``
reads -- never a mark buried in a comment, a script/style/title body, another
mark, or a start tag that does not tokenize. One line per rewrite or skip per
surface, then one aggregate summary::

    <surface>: presentations/<slug>/<file>  the file about to be rewritten (every walked surface, even when clean)
    refreshed  <id>  "<old>" -> "<new>"
    skipped  <id>  nested mark      the span holds another tag: left to the author
    skipped  <id>  not a plain span void, self-closing, or never closed
    skipped  <id>  inside <comment|script|style|title>   markup to nobody
    skipped  <id>  inside nested mark   an inner mark of a skipped mark
    skipped  <id>  unparsed tag     the start tag does not tokenize
    skipped  <id>  entities         entity-encoded text: the bytes stay the author's
    skipped  <id>  no row           no fresh row for this id: never guessed
    unvisited  <id>  mark not reachable by --refresh   (a --check mark was missed, per surface)
    summary   <slug>: N refreshed, M skipped   (summed across every walked surface)

``--refresh --check`` runs the check after the refresh, against the ledger just
written.

The check and the refresh are advisory: exit 0 always. The only non-zero exit
is a usage error (unknown slug, ``--check`` before a ledger exists) -- exit 2.
This is NOT a detector (no ``DETECTOR`` marker, never in ``detectors``/
``detectors-ci``).

Structural rows (HERALD-CAP-15 as amended 2026-11-28, Story 67.6) are
what CAP-66's currency check (``scripts/deck_currency.py``) judges without running any
station: ``guild_stations`` (the roster's station names, in roster order) on every
deck; on a station deck, ``<station>_verbs`` (the verb or duty names the station's own
top-level ``--help`` lists, in order, recorded here at the refresh -- never a static
``add_parser`` scan, which miscounts dynamically registered verbs); and, where the
deck has its own Spec, ``caps_shipped`` / ``caps_ready`` / ``caps_retired`` (distinct
capability ids by their ``(shipped|ready|retired <date>`` marker). A deck tells no dated
history (CAP-65), so no ``dream_log_<date>`` row is derived; a date row
(``tree_commit_date``, ``poster_last_commit_date``) may be shown, marked, and its move
is reported ``dated`` by ``--check``, never counted as drift.

Usage (the ``scripts/deck_export.py`` precedent: one script, one pixi task)::

    pixi run -e pyforge-guild deck-facts <slug> [--check] [--refresh] [--with-tests]

``--with-tests`` adds a ``tests_collected`` row by running the station's own
``pytest --collect-only -q`` over its ``tests/`` in its own pixi env. A station deck's
run also asks the station's own ``--help`` (``pixi run --frozen -e pyforge-<station>
<entry> --help``) for its verb list; the rest of the run is offline, and it takes
seconds.
"""
from __future__ import annotations

import argparse
import fnmatch
import html
import json
import os
import re
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path

import tomllib
import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
# The two store modules (marshal Story 139.1), loaded from the checkout this script sits in: both import only the
# standard library, so the deriver needs nothing installed beyond PyYAML (herald Story 74.3).
_CORE_SRC = ROOT / "src" / "shared" / "packages" / "pyforge-core" / "src"
if _CORE_SRC.is_dir() and str(_CORE_SRC) not in sys.path:
    sys.path.insert(0, str(_CORE_SRC))
from pyforge.core import planning_store, ticket_tree

POSTER_SUFFIX = " Infographic standalone.html"
# The other surfaces Story 21.3 walks (spec-deck-family-lockstep CAP-2), mirroring
# scripts/deck_trio.py's own DECK suffix literal -- kept as a separate constant here
# rather than imported, matching this script's existing no-cross-import-between-scripts
# convention. The Design-wrapped head retired (HERALD-CAP-20 as amended;
# herald Story 67.7) and is no surface.
DECK_SUFFIX = " - Infographic Deck.dc.html"
EXEC_SUMMARY_SUFFIX = " - Executive Summary.dc.html"
# The three Standard-export-set marp sources (docs/how-to/presentation-deck.md
# "Marp sources"), in report order.
MARP_SOURCE_KINDS = ("deck", "executive-summary", "infographic")
STATION_PREFIX = "pyforge-"
# The one deck whose "own" ledger is another station's: the Unifying Strategy
# poster reports steward's initiative (spec-deck-family-currency
# facts-ledger.md). Its pair is the per-station `steward_*` pair every deck
# carries -- annotated, never duplicated under an unprefixed id.
LEDGER_PROXY = {"pyforge-unifying-strategy": "steward"}
# Herald Story 74.3: the capability id map (steward Story 164.4) names each Spec's prefix, initiative and companion
# folder, and keeps each capability's dated marker; it is read as data.
ID_MAP_REL = "docs/foundry/capability-id-map.yaml"
# The ninth initiative, which holds the four governance Specs: in every fleet total, never a station row.
GUILD = "guild"
# The facts.yaml shape and source catalog: herald's companion, wherever the fold carried it.
CATALOG_SPEC, CATALOG_NAME = "pyforge-herald", "facts-ledger.md"
CFE_SKILL_REL = ".agents/skills/conda-forge-expert/SKILL.md"
GROUNDTRUTH_SOURCE = "pixi run -e pyforge-guild bmad-groundtruth"
TREE_DATE_SOURCE = "git log -1 --format=%cs"
# The date class: shown only marked under the "as of" stamp, and never a verdict --
# --check reports their move as `dated`, never as `drifted` (CAP-15, Story 67.6).
DATE_ROWS = frozenset({"tree_commit_date", "poster_last_commit_date"})
# A station's own --help is asked for its verb list at the refresh; it may build an
# editable package first, so the bound is generous.
HELP_TIMEOUT_S = 600

# A capability line of an initiative ticket, as the fold and its repair leave it (herald Story 74.3):
# `- <PREFIX>-CAP-<n>:`. A requirement line a conversion derived from a PRD (`<PREFIX>-REQ-<n>`, or `R<n>`
# where the fold falls back to it) never matches, nor does a prose mention.
_CAP_LINE = re.compile(r"^- (?P<prefix>[A-Z][A-Z0-9]*)-CAP-(?P<n>\d+):", re.MULTILINE)
# A capability's marker (CHAIN-STANDARD section 4: three, closed): the first `(shipped <date>`,
# `(ready <date>` or `(retired <date>` of the dated marker the capability id map keeps for it.
_CAP_MARKER = re.compile(r"\((shipped|ready|retired) \d{4}-\d{2}-\d{2}")
CAP_MARKERS = ("shipped", "ready", "retired")
# A subcommand name as --help prints it (argparse, click, typer).
_VERB = re.compile(r"[a-z][a-z0-9_-]*")
# The environment the estate runs bmad-loop's operators in (marshal's and steward's verbs run under it): the lock's
# bmad-loop version for the decks where another environment locks another (herald Story 74.3).
LOOP_ENV = "pyforge-guild"
# `2132 tests collected in 1.3s` and `45/50 tests collected (5 deselected)` -> N.
_PYTEST_COLLECTED = re.compile(r"(\d+)(?:/\d+)? tests? collected")
# The visible fact tokens --check sweeps: n/n, x.y.z (optional leading v),
# YYYY-MM-DD. The boundaries keep "8" out of "2026-08-01" and "1.2" out of "1.2.3".
_TOKEN = re.compile(r"(?<![\w./-])v?(\d+\.\d+\.\d+|\d+/\d+|\d{4}-\d{2}-\d{2})(?![\w./-])")
_LEADING_V = re.compile(r"^v(?=\d)")
_SKIP_TAGS = frozenset(["style", "script", "title"])
_VOID_TAGS = frozenset(
    ["area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"]
)
# A block boundary always separates (`<td>a</td><td>b</td>` stays two tokens);
# an inline boundary joins with no separator ONLY when it falls inside a token --
# token characters on both sides, as in `<b>847</b>/878` -- and separates
# otherwise, so sibling chips `<span>The Proclaimer</span><span>4/27</span>`
# never fuse into "Proclaimer4/27".
_BLOCK_TAGS = frozenset(
    ["div", "p", "li", "td", "th", "tr", "h1", "h2", "h3", "h4", "h5", "h6",
     "section", "header", "footer", "br", "table", "ul", "ol"]
)
_INLINE_JOIN = "\x00"   # placeholder resolved by _join()
_INSIDE_TOKEN_JOIN = re.compile(r"(?<=[0-9./-])\x00+(?=[0-9./-])")
# --refresh splices raw bytes, so it needs each `data-fact` mark's offsets -- but a
# regex is the wrong locator: `[^>]*` stops at the first `>` even inside a quoted
# attribute (`title="a -> b"`), and it never sees the unquoted `data-fact=x` or
# spaced `data-fact = "x"` forms --check accepts. _MarkSpans (below) locates marks
# with _PosterText's own tag bookkeeping instead; this stays only as the post-hoc
# net for a start tag the parser could not tokenize at all.
_MARK_NET = re.compile(
    r"""<\w+\b[^<]*?\bdata-fact\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"'<>]*))""", re.IGNORECASE)
_DIGITS = re.compile(r"\d+")


# ----------------------------------------------------------------- primitives

def fact(fid: str, value: str, source: str, method: str,
         shown_as: list[str] | None = None) -> dict:
    literals = [value] + [s for s in (shown_as or []) if s != value]
    return {"id": fid, "value": value, "source": source, "method": method,
            "shown_as": literals}


def _git(root: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=root, check=True,
                          capture_output=True, text=True).stdout.strip()


def locked_versions(text: str, package: str) -> dict[str, set[str]]:
    """``{environment: versions}`` of the conda package ``package`` that ``pixi.lock``'s text locks, read from each
    package filename's version segment; the records outside ``environments:`` (the ``packages:`` list) under ``""``."""
    rx = re.compile(rf"/{re.escape(package)}-(\d[^-/]*)-[^-/]+\.(?:conda|tar\.bz2)\b")
    out: dict[str, set[str]] = {}
    env, in_envs = "", False
    for line in text.splitlines():
        if line and not line[0].isspace():
            in_envs, env = line.rstrip() == "environments:", ""
        elif in_envs and (m := re.match(r"^  ([^\s:#][^:]*):\s*$", line)):
            env = m.group(1)
        for version in rx.findall(line):
            out.setdefault(env, set()).add(version)
    return out


def head_info(root: Path) -> dict:
    """HEAD sha, commit date (ISO-8601 and YYYY-MM-DD) and whether tracked files
    are uncommitted -- the ledger's `tree` / `derived_at` / `tree_commit_date`."""
    return {
        "sha": _git(root, "rev-parse", "HEAD"),
        "date": _git(root, "log", "-1", "--format=%cI"),
        "short_date": _git(root, "log", "-1", "--format=%cs"),
        "dirty": bool(_git(root, "status", "--porcelain", "--untracked-files=no")),
    }


def poster_commit_date(root: Path, poster: Path) -> str | None:
    """The poster's last commit date (YYYY-MM-DD), None when it has none."""
    try:
        return _git(root, "log", "-1", "--format=%cs", "--", poster.relative_to(root).as_posix()) or None
    except subprocess.CalledProcessError:
        return None


def _frontmatter_split(path: Path) -> tuple[list[str], list[str]] | None:
    """(frontmatter lines, body lines) or None when the file has no frontmatter."""
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeDecodeError):
        return None
    if not lines or lines[0].strip() != "---":
        return None
    for i, ln in enumerate(lines[1:], 1):
        if ln.strip() == "---":
            return lines[1:i], lines[i + 1:]
    return lines[1:], []


def frontmatter_scalar(path: Path, key: str) -> str | None:
    """A top-level scalar from a file's `---` frontmatter, trailing comment and
    matching quotes stripped."""
    split = _frontmatter_split(path)
    if split is None:
        return None
    for ln in split[0]:
        if ln.startswith(f"{key}:"):
            val = ln.split(":", 1)[1].split("#", 1)[0].strip()
            if len(val) >= 2 and val[0] == val[-1] and val[0] in "\"'":
                val = val[1:-1]
            return val or None
    return None


GENESIS_DREAMS_SOURCE = "docs/dreams/*.md + archive/docs/dreams/*.md"


def genesis_dream_status_counts(root: Path) -> dict[str, int]:
    """Status buckets for the pyforge-genesis deck (CHAIN-STANDARD §11).

    Live ``docs/dreams/*.md`` files count by frontmatter ``status``. Archive-only
    slugs under ``archive/docs/dreams/`` count toward ``archived`` when they carry
    a status, never toward their frontmatter status bucket. A slug present in both
    directories is counted once from ``docs/dreams/``.
    """
    counts: dict[str, int] = {}
    live_slugs: set[str] = set()
    for md in sorted((root / "docs/dreams").glob("*.md")):
        st = frontmatter_scalar(md, "status")
        if st:
            live_slugs.add(md.stem)
            counts[st] = counts.get(st, 0) + 1
    archive = root / "archive/docs/dreams"
    if archive.is_dir():
        for md in sorted(archive.glob("*.md")):
            if md.stem in live_slugs:
                continue
            if frontmatter_scalar(md, "status"):
                counts["archived"] = counts.get("archived", 0) + 1
    return counts


def epic_statuses(root: Path, initiative: str) -> list[str]:
    """Each epic's own status, in the initiative's breakdown order: the ``status`` of the epic's file, empty when
    it states none."""
    folder = planning_store.initiative_dir(root, initiative)
    breakdown = folder / "tickets" / "tickets.toml"
    if not breakdown.is_file():
        return []
    out = []
    for epic in tomllib.loads(breakdown.read_text(encoding="utf-8")).get("epic", []):
        slug = str(epic.get("slug", ""))
        out.append((frontmatter_scalar(folder / "tickets" / slug / f"{slug}.md", "status") or "") if slug else "")
    return out


def initiative_counts(root: Path, initiative: str) -> tuple[str, str]:
    """('done/total' stories, 'done/total' epics) of one initiative, from the ticket tree.

    Stories are the tickets ``pyforge.core.ticket_tree.read_statuses`` reads, each at its plan's status; a
    ``dropped`` story is in neither figure and a ``built`` one is in the total, never done (operator rulings
    2026-12-07 (af) and (aw)). Epics are the initiative's ``[[epic]]`` tables, done where the epic's own file
    reads ``done``."""
    stories = [row.status for row in ticket_tree.read_statuses(root, initiative) if row.status != "dropped"]
    epics = epic_statuses(root, initiative)
    s_done = sum(s == "done" for s in stories)
    e_done = sum(s == "done" for s in epics)
    return f"{s_done}/{len(stories)}", f"{e_done}/{len(epics)}"


def id_map(root: Path) -> dict:
    """The capability id map as data (``prefixes`` and ``capabilities``), empty where it is missing."""
    path = root / ID_MAP_REL
    loaded = yaml.safe_load(path.read_text(encoding="utf-8")) if path.is_file() else None
    return loaded if isinstance(loaded, dict) else {}


def initiative_name(root: Path, folder_name: str) -> str | None:
    """The initiative (a station or ``guild``) whose folder ``pyforge.core.planning_store`` names ``folder_name``."""
    return next((n for n in planning_store.initiatives() if planning_store.initiative_dir(root, n).name == folder_name),
                None)


def spec_home(root: Path, spec: str) -> tuple[str, str, str] | None:
    """``(prefix, initiative, companions folder)`` of the Spec named ``spec`` in its own id space, from the map's
    ``prefixes``; ``None`` where the map names no such Spec or its initiative is none the resolver knows."""
    for row in id_map(root).get("prefixes") or []:
        if isinstance(row, dict) and row.get("spec") == spec and row.get("space", "CAP") == "CAP":
            name = initiative_name(root, str(row.get("initiative", "")))
            return (str(row["prefix"]), name, str(row.get("companions") or ".")) if name else None
    return None


def catalog_path(root: Path) -> str:
    """The companion ``facts-ledger.md`` (the facts.yaml shape and source catalog) where the conversion carried it,
    relative to ``root``; empty where it is not there."""
    home = spec_home(root, CATALOG_SPEC)
    if home is None:
        return ""
    path = planning_store.initiative_dir(root, home[1]) / home[2] / CATALOG_NAME
    return path.relative_to(root).as_posix() if path.is_file() else ""


def capability_markers(root: Path, ids: list[str]) -> dict[str, str]:
    """``{capability id: marker}`` for each of ``ids`` whose dated marker in the capability id map opens
    ``(shipped|ready|retired <date>``, the marker's first such word winning. An id with no such marker is absent --
    counted under no marker."""
    rows = {str(r.get("id")): r for r in id_map(root).get("capabilities") or [] if isinstance(r, dict)}
    found: dict[str, str] = {}
    for cid in ids:
        marker = _CAP_MARKER.search(str((rows.get(cid) or {}).get("marker") or ""))
        if marker:
            found[cid] = marker.group(1)
    return found


def roster(root: Path) -> list[str]:
    """The guild roster's station names in the roster's own order."""
    loaded = json.loads((root / "docs/governance/guild-roster.json").read_text(encoding="utf-8"))
    return list(loaded["stations"])


def stations(root: Path) -> list[str]:
    return sorted(roster(root))


def groundtruth(root: Path) -> dict | None:
    """The `bmad-groundtruth` JSON (the task's own command, run in-process env)."""
    proc = subprocess.run(
        [sys.executable, "-m", "pyforge.doctor.sources", "bmad-drift", "--groundtruth"],
        cwd=root, capture_output=True, text=True, check=False)
    if proc.returncode != 0:
        return None
    try:
        data = json.loads(proc.stdout)
    except json.JSONDecodeError:
        return None
    return data if isinstance(data, dict) else None


def tests_command(station: str) -> list[str]:
    """The station's own suite in its own env -- a repo-root collect would sweep
    build_artifacts/ and other envs' tests and error out."""
    return ["pixi", "run", "-e", f"pyforge-{station}", "pytest", "--collect-only", "-q",
            f"src/shared/packages/pyforge-{station}/tests"]


def tests_collected(root: Path, station: str) -> str | None:
    proc = subprocess.run(tests_command(station), cwd=root, capture_output=True, text=True, check=False)
    if proc.returncode != 0:
        return None
    for line in reversed(proc.stdout.splitlines()):
        m = _PYTEST_COLLECTED.search(line)
        if m:
            return m.group(1)
    return None


def help_command(station: str, entry: str) -> list[str]:
    """The station's own top-level --help, in its own env -- the command a
    ``<station>_verbs`` row names as its source."""
    return ["pixi", "run", "--frozen", "-e", f"pyforge-{station}", entry, "--help"]


def pixi_project(root: Path) -> Path:
    """The checkout whose ``.pixi`` pixi must run in. Environments are non-relocatable:
    a docs-site test build links ``.pixi`` into a copy, and pixi refuses that moved path."""
    pixi_dir = root / ".pixi"
    if pixi_dir.exists():
        return pixi_dir.resolve().parent
    return root


def station_help(root: Path, station: str, entry: str) -> str | None:
    """The station's --help stdout, or None when it did not run cleanly. A subprocess,
    never an import: this script imports no station package."""
    env = dict(os.environ, NO_COLOR="1", TERM="dumb", COLUMNS="200")
    try:
        proc = subprocess.run(help_command(station, entry), cwd=pixi_project(root), capture_output=True,
                              text=True, check=False, env=env, timeout=HELP_TIMEOUT_S)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return proc.stdout if proc.returncode == 0 else None


def _section(lines: list[str], start: int) -> list[str]:
    """The lines after ``lines[start]`` up to the next unindented, non-blank line."""
    out: list[str] = []
    for ln in lines[start + 1:]:
        if ln.strip() and not ln[0].isspace():
            break
        out.append(ln)
    return out


def parse_help_verbs(text: str) -> list[str]:
    """The subcommand names a top-level --help lists, in its own order.

    argparse: the ``{a,b,c}`` choices line of ``positional arguments:`` when the
    subparsers print one, else the names indented four spaces under it (a
    ``metavar`` hides the braces). click: the ``Commands:`` section. typer/rich: the
    rows of the ``Commands`` box. A help with none of them yields ``[]``.
    """
    lines = text.splitlines()
    for i, ln in enumerate(lines):
        if ln.strip() == "positional arguments:":
            body = _section(lines, i)
            for b in body:
                m = re.match(r"^ {2}\{([^}]*)\}", b)
                if m:
                    return [v.strip() for v in m.group(1).split(",") if _VERB.fullmatch(v.strip())]
            names = [m.group(1) for b in body if (m := re.match(r"^ {4}(\S+)(?: {2,}|$)", b))]
            return [n for n in names if _VERB.fullmatch(n)]
        if ln.strip() == "Commands:":
            names = [m.group(1) for b in _section(lines, i) if (m := re.match(r"^ {2}(\S+)(?: {2,}|$)", b))]
            return [n for n in names if _VERB.fullmatch(n)]
        if re.match(r"^\s*╭─+ Commands ─", ln):
            names = []
            for b in lines[i + 1:]:
                if b.lstrip().startswith("╰"):
                    break
                m = re.match(r"^\s*│ (\S+)(?: {2,}|\s*│?$)", b)
                if m and _VERB.fullmatch(m.group(1)):
                    names.append(m.group(1))
            return names
    return []


def poster_hits(root: Path, slug: str) -> list[Path]:
    return sorted((root / "presentations" / slug / "project").glob(f"*{POSTER_SUFFIX}"))


# ------------------------------------------------------------- surface walk
# Story 21.3 (spec-deck-family-lockstep CAP-2): `--check`/`--refresh` no longer
# read the poster alone -- they walk every "marked surface" of the deck, where
# marked means the file exists AND already carries at least one `data-fact`
# occurrence. The poster is the one mandatory exception (walked whether marked
# or not, as it always has been). A deck where nothing else is marked -- the
# whole fleet, as of this story -- therefore walks exactly what it always has,
# byte-for-byte: the gate is content-based, not merely file-existence-based.

def _has_marks(path: Path) -> bool:
    try:
        return b"data-fact" in path.read_bytes()
    except OSError:
        return False


def _suffix_hit(project: Path, suffix: str, notes: list[str]) -> Path | None:
    """The single ``project/*<suffix>`` file, or ``None``. Multiple matches are
    named in ``notes`` and the first (sorted) is used -- the same tolerance
    ``poster_hits``/``derive`` already give the poster itself."""
    hits = sorted(project.glob(f"*{suffix}")) if project.is_dir() else []
    if len(hits) > 1:
        notes.append(f"multiple matches for project/*{suffix}: "
                      f"{', '.join(p.name for p in hits)} -- using {hits[0].name}")
    return hits[0] if hits else None


def _marp_source(marp_dir: Path, slug: str, kind: str) -> Path | None:
    """The newest ``<slug>-<kind>-YYYY-MM-DD.md`` under ``marp_dir``, or ``None``.

    The date must anchor immediately after ``kind`` so, e.g.,
    ``pyforge-atlas-infographic-2026-07-24.md`` is never shadowed by the real
    sibling file ``pyforge-atlas-infographic-deck-narration-2026-07-31.md`` --
    a narration script, not one of the three Standard-export-set sources, that
    a looser ``{slug}-{kind}-*.md`` glob (deck_export.py's own ``find_source``
    pattern) would otherwise pick as "newest".
    """
    if not marp_dir.is_dir():
        return None
    pat = re.compile(rf"^{re.escape(slug)}-{re.escape(kind)}-\d{{4}}-\d{{2}}-\d{{2}}\.md$")
    hits = sorted(p for p in marp_dir.glob(f"{slug}-{kind}-*.md") if pat.match(p.name))
    return hits[-1] if hits else None


def discover_surfaces(root: Path, slug: str, notes: list[str]) -> list[tuple[str, Path | None]]:
    """``[(surface name, path)]`` in a fixed report order: ``poster`` first
    (``None`` when missing -- the one surface always reported on), then
    ``infographic-deck``, ``exec-summary``, ``marp-deck``,
    ``marp-executive-summary`` and ``marp-infographic`` -- each included only
    when it exists AND is marked (see ``_has_marks``). Ambiguous multi-hit
    globs are named in ``notes`` (the caller prints them to stderr).
    """
    project = root / "presentations" / slug / "project"
    marp_dir = root / "presentations" / slug / "src" / "marp"
    hits = poster_hits(root, slug)
    surfaces: list[tuple[str, Path | None]] = [("poster", hits[0] if hits else None)]
    for name, suffix in (("infographic-deck", DECK_SUFFIX), ("exec-summary", EXEC_SUMMARY_SUFFIX)):
        path = _suffix_hit(project, suffix, notes)
        if path is not None and _has_marks(path):
            surfaces.append((name, path))
    for kind in MARP_SOURCE_KINDS:
        path = _marp_source(marp_dir, slug, kind)
        if path is not None and _has_marks(path):
            surfaces.append((f"marp-{kind}", path))
    return surfaces


# ------------------------------------------------------------------- derive

def tracked_recipe_dirs(root: Path) -> list[str] | None:
    """Sorted names of TRACKED ``recipes/<name>/`` directories (``git ls-files``),
    minus dot-dirs and the staged-recipes templates -- or ``None`` when git
    cannot answer. The working tree is not a source: an untracked local recipe
    dir would otherwise inflate the count (7872 in a checkout with local scratch
    recipes vs 7864 tracked, seen 2026-09-13)."""
    proc = subprocess.run(["git", "-C", str(root), "ls-files", "-z", "--", "recipes"],
                          capture_output=True, text=True, check=False)
    if proc.returncode != 0:
        return None
    templates = {"example", "examples"}
    names: set[str] = set()
    for path in proc.stdout.split("\0"):
        parts = path.split("/")
        if (len(parts) > 2 and parts[0] == "recipes" and parts[1] not in templates
                and not parts[1].startswith(".")):
            names.add(parts[1])
    return sorted(names)


def derive(root: Path, slug: str, with_tests: bool = False) -> tuple[dict, list[str], list[tuple[list[str], str]]]:
    """(facts.yaml document, stderr notes, omitted-fact reasons) for `slug`.

    `omitted` pairs id patterns (fnmatch) with the reason they were not derived;
    --check uses it to tell an `unsourced` row from a `drifted` one.
    """
    facts: list[dict] = []
    notes: list[str] = []
    omitted: list[tuple[list[str], str]] = []
    guild = stations(root)
    rel = lambda p: p.relative_to(root).as_posix()

    def omit(ids: str, why: str, quiet: bool = False) -> None:
        omitted.append(([i.strip() for i in ids.split(",")], why))
        if not quiet:
            notes.append(f"omitted {ids}: {why}")

    hits = poster_hits(root, slug)
    poster = hits[0] if hits else None
    if len(hits) > 1:
        notes.append(f"multiple posters match presentations/{slug}/project/*{POSTER_SUFFIX}: "
                     f"{', '.join(p.name for p in hits)} -- using {poster.name}")
    if poster is None:
        notes.append(f"no poster: presentations/{slug}/project/*{POSTER_SUFFIX} -- persona left empty")

    # --- every deck: one pair of per-station rows and the fleet totals over them
    story_method = ("done/total stories of the initiative's ticket tree (pyforge.core.ticket_tree.read_statuses; "
                    "a built story in the total, never done; a dropped story in neither)")
    epic_method = "done/total epics of the initiative's breakdown (an epic's own file status `done`)"
    fleet = [0, 0, 0, 0]
    missing: list[str] = []
    own_pair: tuple[str, str, Path] | None = None
    station = slug[len(STATION_PREFIX):] if slug.startswith(STATION_PREFIX) else None
    # Every station's row, then the ninth initiative's into the fleet totals only (herald Story 74.3).
    for st in [*guild, GUILD]:
        folder = planning_store.initiative_dir(root, st)
        if not folder.is_dir():
            missing.append(st)
            if st != GUILD:
                omit(f"{st}_stories_done_total, {st}_epics_done_total", f"{rel(folder)} not found")
            continue
        s, e = initiative_counts(root, st)
        for i, part in enumerate(s.split("/") + e.split("/")):
            fleet[i] += int(part)
        if st == GUILD:
            continue
        proxy = " -- this deck's own ledger (LEDGER_PROXY)" if LEDGER_PROXY.get(slug) == st else ""
        facts.append(fact(f"{st}_stories_done_total", s, rel(folder), story_method + proxy,
                          [s.replace("/", " of ")]))
        facts.append(fact(f"{st}_epics_done_total", e, rel(folder), epic_method + proxy, [e.replace("/", " of ")]))
        if st == station:
            own_pair = (s, e, folder)
    store_src = rel(planning_store.store_root(root))
    if missing:
        omit("fleet_stories_done_total, fleet_epics_done_total", f"initiative missing for {', '.join(missing)}")
    else:
        facts.append(fact("fleet_stories_done_total", f"{fleet[0]}/{fleet[1]}", store_src,
                          f"sum over every initiative the program holds of {story_method}",
                          [f"{fleet[0]} of {fleet[1]}"]))
        facts.append(fact("fleet_epics_done_total", f"{fleet[2]}/{fleet[3]}", store_src,
                          f"sum over every initiative the program holds of {epic_method}",
                          [f"{fleet[2]} of {fleet[3]}"]))
    if own_pair:
        s, e, lp = own_pair
        facts.append(fact("stories_done_total", s, rel(lp), story_method, [s.replace("/", " of ")]))
        facts.append(fact("epics_done_total", e, rel(lp), epic_method, [e.replace("/", " of ")]))

    # --- every deck: tooling versions
    lock = root / "pixi.lock"
    lock_text = lock.read_text(encoding="utf-8") if lock.is_file() else ""
    # The v7 install keeps no manifest: the estate pins bmad-method in the lock (herald Story 74.3).
    method = sorted(set().union(*locked_versions(lock_text, "bmad-method").values()))
    if len(method) == 1:
        facts.append(fact("bmad_core_version", method[0], "pixi.lock",
                          "version segment of the locked bmad-method conda package filename (the install keeps no "
                          "manifest)"))
    else:
        omit("bmad_core_version", f"pixi.lock locks {len(method)} distinct bmad-method versions: {method or 'none'}")

    loop = locked_versions(lock_text, "bmad-loop")
    versions = sorted(loop[LOOP_ENV] if LOOP_ENV in loop else set().union(*loop.values()))
    if len(versions) == 1:
        facts.append(fact("bmad_loop_version", versions[0], "pixi.lock",
                          "version segment of the bmad-loop conda package filename the lock holds for the "
                          f"{LOOP_ENV} environment (every environment's where it names none)"))
    else:
        omit("bmad_loop_version", f"pixi.lock locks {len(versions)} distinct bmad-loop versions: {versions or 'none'}")

    skill = root / CFE_SKILL_REL
    cfe = frontmatter_scalar(skill, "version")
    if cfe:
        facts.append(fact("cfe_skill_version", cfe, rel(skill), "frontmatter version"))
    else:
        omit("cfe_skill_version", f"no frontmatter version in {rel(skill)}")

    gt = groundtruth(root)
    if gt is None:
        omit("groundtruth_*", f"`{GROUNDTRUTH_SOURCE}` did not return a JSON object")
    else:
        for key in sorted(gt):
            if gt[key] is None:
                omit(f"groundtruth_{key}", f"null in the `{GROUNDTRUTH_SOURCE}` JSON")
            else:
                facts.append(fact(f"groundtruth_{key}", str(gt[key]), GROUNDTRUTH_SOURCE, f"JSON key {key}"))

    tracked = tracked_recipe_dirs(root)
    if tracked is None:
        omit("recipes_count", "git ls-files -- recipes failed (not a git checkout?)")
    else:
        facts.append(fact("recipes_count", str(len(tracked)), "recipes/ (git ls-files)",
                          "count of TRACKED recipes/<name>/ directories (git ls-files -- recipes; "
                          "untracked local dirs and dot-dirs never count), excluding the "
                          "staged-recipes templates recipes/example/ and recipes/examples/"))

    # --- every deck: the date class
    head = head_info(root)
    facts.append(fact("tree_commit_date", head["short_date"], TREE_DATE_SOURCE, "HEAD commit date (YYYY-MM-DD)"))
    if poster is not None:
        pdate = poster_commit_date(root, poster)
        if pdate:
            facts.append(fact("poster_last_commit_date", pdate, rel(poster),
                              "git log -1 --format=%cs -- <poster> (last commit touching the poster)"))
        else:
            omit("poster_last_commit_date", f"{rel(poster)} has no commit yet")
    else:
        omit("poster_last_commit_date", "no poster")

    # --- every deck: the guild roster (structural, CAP-15 as amended 2026-11-28)
    roster_file = root / "docs/governance/guild-roster.json"
    order = roster(root)
    names = ", ".join(order)
    facts.append(fact("guild_stations", names, rel(roster_file),
                      "the roster's stations, in roster order (structural)", [str(len(order))]))

    # --- the deck's own chain: the Spec folded into its initiative ticket (status, capability lines and their
    # markers, herald Story 74.3), then the Dream's status
    home = spec_home(root, slug)
    if home is not None:
        prefix, initiative, _companions = home
        folder = planning_store.initiative_dir(root, initiative)
        ticket = folder / f"{folder.name}.md"
        status = frontmatter_scalar(ticket, "status")
        if status:
            facts.append(fact("spec_status", status, rel(ticket),
                              "frontmatter status of the initiative ticket the Spec is folded into"))
        else:
            omit("spec_status", f"no frontmatter status in {rel(ticket)}")
        text = ticket.read_text(encoding="utf-8") if ticket.is_file() else ""
        nums = sorted({int(m.group("n")) for m in _CAP_LINE.finditer(text) if m.group("prefix") == prefix})
        if nums:
            contiguous = nums == list(range(1, len(nums) + 1))
            first = f"{prefix}-CAP-1"
            shown = [f"{first}..{nums[-1]}", f"{first}..{prefix}-CAP-{nums[-1]}"] if contiguous else []
            facts.append(fact("spec_capabilities", str(len(nums)), rel(ticket),
                              f"distinct {prefix}-CAP-N capability lines of the initiative ticket, never a "
                              "requirement line or a prose mention", shown))
        else:
            omit("spec_capabilities", f"no {prefix}-CAP-N capability line in {rel(ticket)}")
        by_marker = capability_markers(root, [f"{prefix}-CAP-{n}" for n in nums])
        if by_marker:
            for marker in CAP_MARKERS:
                n = sum(1 for m in by_marker.values() if m == marker)
                facts.append(fact(f"caps_{marker}", str(n), ID_MAP_REL,
                                  f"distinct {prefix}-CAP-N capability lines whose dated marker in the map first "
                                  f"reads `({marker} <date>` (structural)"))
        else:
            omit("caps_shipped, caps_ready, caps_retired",
                 f"no `(shipped|ready|retired <date>` marker in {ID_MAP_REL} for a {prefix}-CAP-N line of "
                 f"{rel(ticket)}")
    else:
        omit("spec_status, spec_capabilities, caps_shipped, caps_ready, caps_retired",
             f"{ID_MAP_REL} names no Spec {slug} in its own CAP space")

    dream = root / "docs/dreams" / f"{slug}.md"
    if not dream.is_file():
        # CHNSTN-CAP-11 (CHAIN-STANDARD section 11): an archived
        # Dream has one home, archive/docs/dreams/<same name>; the reader follows the move.
        archived = root / "archive/docs/dreams" / f"{slug}.md"
        if archived.is_file():
            dream = archived
    dstatus = frontmatter_scalar(dream, "status")
    if dstatus:
        facts.append(fact("dream_status", dstatus, rel(dream), "frontmatter status"))
    else:
        omit("dream_status", f"{rel(dream)} missing or has no frontmatter status")
    # No `dream_log_<date>` rows: a deck tells no dated history (CAP-65, Story 67.6).

    # --- station decks: package, console entry, verbs from the station's own --help, test count
    if station in guild:
        pkg_dir = root / "src/shared/packages" / slug
        pyproject = pkg_dir / "pyproject.toml"
        if pyproject.is_file():
            proj = tomllib.loads(pyproject.read_text(encoding="utf-8")).get("project", {})
            if proj.get("version"):
                facts.append(fact("package_version", str(proj["version"]), rel(pyproject), "project.version"))
            else:
                omit("package_version", f"no project.version in {rel(pyproject)}")
            scripts = proj.get("scripts") or {}
            if scripts:
                name, entry = min(scripts.items())
                facts.append(fact("console_entry", name, rel(pyproject),
                                  "first [project.scripts] key (sorted)"))
                verbs_id = f"{station}_verbs"
                command = " ".join(help_command(station, name))
                text = station_help(root, station, name)
                verbs = parse_help_verbs(text) if text is not None else []
                if verbs:
                    facts.append(fact(verbs_id, ", ".join(verbs), command,
                                      "the verb or duty names the station's own top-level --help lists, "
                                      "in order, recorded at the refresh (structural; never a static "
                                      "add_parser scan)", [str(len(verbs))]))
                elif text is None:
                    omit(verbs_id, f"`{command}` did not run cleanly")
                else:
                    omit(verbs_id, f"`{command}` lists no subcommands this script can read")
            else:
                omit(f"console_entry, {station}_verbs", f"no [project.scripts] in {rel(pyproject)}")
        else:
            omit(f"package_version, console_entry, {station}_verbs", f"{rel(pyproject)} not found")

    if not with_tests:
        omit("tests_collected", "only derived under --with-tests", quiet=True)
    elif station in guild:
        n = tests_collected(root, station)
        if n is not None:
            facts.append(fact("tests_collected", n, " ".join(tests_command(station)),
                              "N from the trailing `N tests collected` line"))
        else:
            omit("tests_collected", f"`{' '.join(tests_command(station))}` failed or printed no count")
    else:
        omit("tests_collected", f"{slug} is not a station: no pyforge-<station> env to collect from")

    # --- genesis: the Dream tier
    if slug == "pyforge-genesis":
        counts = genesis_dream_status_counts(root)
        facts.append(fact("dreams_total", str(sum(counts.values())), GENESIS_DREAMS_SOURCE,
                          "count of Dreams with a frontmatter status (live by status; "
                          "archive-only slugs toward archived)"))
        for st in sorted(counts):
            if st == "archived":
                method = (
                    "count of Dreams under archive/docs/dreams/ with a frontmatter status "
                    "(archive location; not frontmatter status buckets)"
                )
            else:
                method = f"count of files whose frontmatter status is {st}"
            facts.append(fact(f"dreams_{st}", str(counts[st]), GENESIS_DREAMS_SOURCE, method))

    doc = {
        "deck": slug,
        "catalog": catalog_path(root),
        "persona": poster.name[: -len(POSTER_SUFFIX)] if poster else "",
        "derived_at": head["date"],
        "tree": head["sha"] + ("-dirty" if head["dirty"] else ""),
        "facts": sorted(facts, key=lambda f: f["id"]),
    }
    return doc, notes, omitted


def _ledger_rows_moved(current_text: str, fresh: dict) -> bool:
    """Whether the ledger on disk differs from ``fresh`` in anything but ``tree`` and
    ``derived_at`` -- those two move with every commit, and a rewrite for them alone
    would churn the ledger on unchanged inputs (herald Story 67.5). An unparseable
    ledger has moved."""
    try:
        loaded = yaml.safe_load(current_text)
    except yaml.YAMLError:
        return True
    if not isinstance(loaded, dict):
        return True
    same_header = {**fresh, "tree": loaded.get("tree"), "derived_at": loaded.get("derived_at")}
    return render_yaml(same_header) != current_text


def render_yaml(doc: dict) -> str:
    q = lambda s: json.dumps(s, ensure_ascii=False)
    out = [
        "# GENERATED by scripts/deck_facts.py -- do not hand-edit. Regenerate with:",
        f"#     pixi run -e pyforge-guild deck-facts {doc['deck']}",
        *([f"# Shape + source catalog: {doc['catalog']}"] if doc.get("catalog") else []),
        f"deck: {doc['deck']}",
        f"persona: {q(doc['persona'])}",
        f"derived_at: {q(doc['derived_at'])}",
        f"tree: {q(doc['tree'])}",
        "facts:" if doc["facts"] else "facts: []",
    ]
    for f in doc["facts"]:
        out += [
            f"  - id: {f['id']}",
            f"    value: {q(f['value'])}",
            f"    source: {q(f['source'])}",
            f"    method: {q(f['method'])}",
            f"    shown_as: [{', '.join(q(s) for s in f['shown_as'])}]",
        ]
    return "\n".join(out) + "\n"


# -------------------------------------------------------------------- check

def _norm(text: str) -> str:
    """Collapse whitespace and close up `94 / 95` so fractions compare as one token."""
    return re.sub(r"\s*/\s*", "/", " ".join(text.split()))


def _join(parts: list[str]) -> str:
    """Visible text from segments: inline boundaries inside a token vanish, every
    other boundary is a space (see _BLOCK_TAGS)."""
    text = _INSIDE_TOKEN_JOIN.sub("", "".join(parts))
    return _norm(text.replace(_INLINE_JOIN, " "))


class _PosterText(HTMLParser):
    """Visible text segments (style/script/title skipped) plus `data-fact` marks.

    Every tag boundary contributes a separator segment -- " " for a block tag,
    the _INLINE_JOIN placeholder otherwise -- which _join() resolves.
    """

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.segments: list[tuple[str, str | None]] = []   # (text, mark id or None)
        self.marks: list[tuple[str, str]] = []              # (id, normalized text)
        self._stack: list[str] = []
        self._skip = 0
        self._mark: tuple[str, int, list[str]] | None = None

    def _boundary(self, tag: str) -> None:
        if self._skip or tag in _SKIP_TAGS:
            return
        sep = " " if tag in _BLOCK_TAGS else _INLINE_JOIN
        self.segments.append((sep, self._mark[0] if self._mark else None))

    def handle_starttag(self, tag, attrs):
        if tag in _SKIP_TAGS:
            self._skip += 1
        self._boundary(tag)
        if tag in _VOID_TAGS:
            return
        self._stack.append(tag)
        attr = dict(attrs)
        if "data-fact" in attr and self._mark is None:
            self._mark = (attr["data-fact"] or "", len(self._stack), [])

    def handle_endtag(self, tag):
        if tag in _SKIP_TAGS and self._skip:
            self._skip -= 1
        if tag in _VOID_TAGS or tag not in self._stack:
            return
        while self._stack and self._stack.pop() != tag:
            pass
        if self._mark and len(self._stack) < self._mark[1]:
            fid, _, buf = self._mark
            self.marks.append((fid, _norm("".join(buf))))
            self._mark = None
        self._boundary(tag)

    def handle_data(self, data):
        if self._skip:
            return
        if self._mark:
            self._mark[2].append(data)
            self.segments.append((data, self._mark[0]))
        else:
            self.segments.append((data, None))


def _shown(literal: str, text: str) -> bool:
    v = "v?" if literal[:1].isdigit() else ""
    return re.search(rf"(?<![\w./-]){v}{re.escape(literal)}(?![\w./-])", text) is not None


def _literals(row: dict) -> list[str]:
    """[value, *shown_as] -- every text a mark for this row may show."""
    return [str(row["value"]), *(str(s) for s in row.get("shown_as") or [])]


def _check_surface(path: Path, rows: dict, literals: dict,
                    by_literal: dict) -> tuple[list[str], set[str], str, int, int, int, int]:
    """(lines, marked ids, visible text, resolved, shown, n_mismatch, n_unmarked)
    for one surface -- the mismatch check plus the unmarked-token sweep, reused
    per marked surface (poster, Infographic Deck, exec summary, a marp
    source). Identical to the poster-only logic this replaces."""
    lines: list[str] = []
    marked_ids: set[str] = set()
    resolved = shown = n_mismatch = n_unmarked = 0
    parser = _PosterText()
    parser.feed(path.read_text(encoding="utf-8"))
    parser.close()
    all_text = _join([t for t, _ in parser.segments])
    for fid, text in parser.marks:
        shown += 1
        marked_ids.add(fid)
        if fid not in rows:
            n_mismatch += 1
            lines.append(f'mismatch  {fid}  shows "{text}" -- no such row in facts.yaml')
        elif _LEADING_V.sub("", text) not in literals[fid]:
            n_mismatch += 1
            lines.append(f'mismatch  {fid}  shows "{text}", ledger "{rows[fid]["value"]}"')
        else:
            resolved += 1
    # Marked segments become a boundary so text on either side never fuses.
    sweep = _join([t if mark is None else " " for t, mark in parser.segments])
    seen: list[str] = []
    for m in _TOKEN.finditer(sweep):
        if m.group(1) not in seen:
            seen.append(m.group(1))
    for tok in seen:
        shown += 1
        if tok in by_literal:
            resolved += 1
        else:
            n_unmarked += 1
            lines.append(f"unmarked  {tok}  no facts.yaml row matches this visible token")
    return lines, marked_ids, all_text, resolved, shown, n_mismatch, n_unmarked


def check(root: Path, slug: str, ledger: dict, fresh: dict,
          omitted: list[tuple[list[str], str]] | None = None) -> list[str]:
    rows = {f["id"]: f for f in ledger.get("facts") or []}
    literals = {fid: _literals(f) for fid, f in rows.items()}
    by_literal: dict[str, str] = {}
    for fid in sorted(rows):
        for lit in literals[fid]:
            by_literal.setdefault(lit, fid)

    def omit_reason(fid: str) -> str | None:
        for patterns, why in omitted or []:
            if any(fnmatch.fnmatchcase(fid, p) for p in patterns):
                return why
        return None

    lines: list[str] = []
    n_unmarked = n_mismatch = n_drifted = n_unsourced = n_unshown = 0
    resolved = shown = 0
    all_marked_ids: set[str] = set()
    all_text: list[str] = []

    notes: list[str] = []
    for name, path in discover_surfaces(root, slug, notes):
        if path is None:
            lines.append(f"no poster: presentations/{slug}/project/*{POSTER_SUFFIX}")
            continue
        try:
            s_lines, marked_ids, text, s_resolved, s_shown, s_mismatch, s_unmarked = \
                _check_surface(path, rows, literals, by_literal)
        except UnicodeDecodeError:
            lines.append(f"skipped {name}: not UTF-8")
            continue
        n_mismatch += s_mismatch
        n_unmarked += s_unmarked
        resolved += s_resolved
        shown += s_shown
        all_marked_ids |= marked_ids
        all_text.append(text)
        if s_lines:
            lines.append(f"{name}: {path.relative_to(root).as_posix()}")
            lines.extend(s_lines)
    for note in notes:
        print(note, file=sys.stderr)

    fresh_rows = {f["id"]: f for f in fresh.get("facts") or []}
    for fid in sorted(set(rows) | set(fresh_rows)):
        lv = rows[fid]["value"] if fid in rows else None
        fv = fresh_rows[fid]["value"] if fid in fresh_rows else None
        if lv == fv:
            continue
        why = omit_reason(fid) if fv is None else None
        if fid in DATE_ROWS and lv is not None and fv is not None:
            # A date moves with every commit: reported, never counted as drift (CAP-15).
            lines.append(f'dated     {fid}  ledger "{lv}", fresh "{fv}" -- a date: never a verdict')
        elif why is not None:
            n_unsourced += 1
            lines.append(f'unsourced  {fid}  ledger "{lv}" -- not derived this run: {why}')
        else:
            n_drifted += 1
            show = lambda v: f'"{v}"' if v is not None else "absent"
            lines.append(f"drifted   {fid}  ledger {show(lv)}, fresh {show(fv)}")

    if all_text:  # at least one surface was actually read -- otherwise there is
                  # nothing to call a row "shown" against, so the finding is
                  # omitted rather than flooding every row as a false positive
        combined_text = " ".join(all_text)
        for fid in sorted(rows):
            if fid in all_marked_ids or any(_shown(lit, combined_text) for lit in literals[fid]):
                continue
            n_unshown += 1
            lines.append(f'unshown   {fid}  "{rows[fid]["value"]}"')

    lines.append(
        f"summary   {slug}: {n_unmarked} unmarked, {n_mismatch} mismatch, {n_drifted} drifted, "
        f"{n_unsourced} unsourced, {n_unshown} unshown; facts {resolved}/{shown}")
    return lines


# ------------------------------------------------------------------ refresh

class _MarkSpans(HTMLParser):
    """Raw offsets of every `data-fact` mark, and of the spans --check never reads.

    Mirrors _PosterText's tag bookkeeping -- the same _SKIP_TAGS / _VOID_TAGS rules
    and the same outer-mark-only guard -- but records offsets (`getpos()` +
    `get_starttag_text()`) instead of text, so --refresh splices exactly the span
    --check reported on. Being a real parser, a quoted `>` inside an attribute
    cannot cut a start tag short and `data-fact=x` / `data-fact = "x"` are the same
    mark they are to --check.

    Each mark carries `skip`: the reason it must be left alone, or None when its
    text is a plain, rewritable span. `regions` are the raw spans whose contents
    are never tokenized into tags (a comment, a <script>/<style>/<title> body) --
    a `data-fact` in there is markup to nobody, so --refresh must not rewrite it.
    """

    def __init__(self, text: str) -> None:
        super().__init__(convert_charrefs=True)
        self.text = text
        self._line_start = [0]
        i = text.find("\n")
        while i >= 0:
            self._line_start.append(i + 1)
            i = text.find("\n", i + 1)
        self.marks: list[dict] = []
        self.regions: list[tuple[int, int, str]] = []
        self._stack: list[str] = []
        self._skip: list[tuple[str, int]] = []   # open (skip tag, body start offset)
        self._mark: dict | None = None

    def _at(self) -> int:
        """The absolute offset of the construct being handled (getpos() is 1-based
        line + characters since the last \n, so \r\n endings stay exact)."""
        line, col = self.getpos()
        return self._line_start[line - 1] + col

    def _buried(self) -> str | None:
        return f"inside <{self._skip[-1][0]}>" if self._skip else None

    def _flat(self, attrs, tag: str, start: int, end: int) -> None:
        """A void or self-closing `data-fact` tag: there is no text span to rewrite."""
        if self._mark is not None:
            self._mark["plain"] = False
            return
        attr = dict(attrs)
        if "data-fact" not in attr:
            return
        self.marks.append({"id": attr["data-fact"] or "", "tag": tag, "start": start,
                           "text_start": end, "text_end": end, "span_end": end,
                           "plain": False, "skip": self._buried() or "not a plain span"})

    def _close(self, end_tag: str | None, text_end: int, span_end: int) -> None:
        mark = self._mark
        self._mark = None
        mark.update(text_end=text_end, span_end=span_end)
        if mark["skip"] is None:
            if end_tag != mark["tag"]:
                mark["skip"] = "not a plain span"   # never closed, or closed by another tag
            elif not mark["plain"]:
                mark["skip"] = "nested mark"
        self.marks.append(mark)

    def handle_starttag(self, tag, attrs):
        start = self._at()
        end = start + len(self.get_starttag_text() or "")
        if tag in _SKIP_TAGS:
            self._skip.append((tag, end))
        if tag in _VOID_TAGS:
            self._flat(attrs, tag, start, end)
            return
        self._stack.append(tag)
        if self._mark is not None:
            self._mark["plain"] = False
        elif "data-fact" in dict(attrs):
            self._mark = {"id": dict(attrs)["data-fact"] or "", "tag": tag, "start": start,
                          "text_start": end, "text_end": None, "span_end": None,
                          "depth": len(self._stack), "plain": True, "skip": self._buried()}

    def handle_startendtag(self, tag, attrs):
        start = self._at()
        self._flat(attrs, tag, start, start + len(self.get_starttag_text() or ""))

    def handle_endtag(self, tag):
        start = self._at()
        close = self.text.find(">", start)
        end = len(self.text) if close < 0 else close + 1
        if tag in _SKIP_TAGS and self._skip:
            open_tag, body_start = self._skip.pop()
            self.regions.append((body_start, start, f"inside <{open_tag}>"))
        if tag in _VOID_TAGS or tag not in self._stack:
            return
        while self._stack and self._stack.pop() != tag:
            pass
        if self._mark and len(self._stack) < self._mark["depth"]:
            self._close(tag, start, end)

    def handle_comment(self, data):
        start = self._at()
        close = self.text.find("-->", start)
        self.regions.append((start, len(self.text) if close < 0 else close + 3, "inside <comment>"))

    def close(self):
        super().close()
        if self._mark is not None:
            self._close(None, self._mark["text_start"], len(self.text))
        while self._skip:
            open_tag, body_start = self._skip.pop()
            self.regions.append((body_start, len(self.text), f"inside <{open_tag}>"))
        self.marks.sort(key=lambda m: m["start"])


def _mark_spans(poster_text: str) -> list[dict]:
    """Every `data-fact` mark in document order: `id`, `start`, the `text_start` /
    `text_end` of its span, and `skip` -- the reason to leave it alone, or None.

    The parser is authoritative. _MARK_NET is the post-hoc net for the marks it
    never visits -- one buried in a comment or a script/style/title body, an inner
    mark of a skipped mark, or a start tag it could not tokenize (an unterminated
    attribute quote swallows the rest of the file). None of those is a mark
    --check reads, so none of them may be rewritten blind.
    """
    scan = _MarkSpans(poster_text)
    scan.feed(poster_text)
    scan.close()
    marks = list(scan.marks)
    visited = {m["start"] for m in marks}
    buried = [(m["start"], m["span_end"]) for m in marks if m["skip"]]
    for net in _MARK_NET.finditer(poster_text):
        at = net.start()
        if at in visited:
            continue
        why = next((reason for lo, hi, reason in scan.regions if lo <= at < hi), None)
        if why is None and any(lo <= at < hi for lo, hi in buried):
            why = "inside nested mark"
        marks.append({"id": next((g for g in net.groups() if g is not None), ""), "start": at,
                      "text_start": None, "text_end": None, "skip": why or "unparsed tag"})
    marks.sort(key=lambda m: m["start"])
    return marks


def _shape(literal: str) -> str:
    return _DIGITS.sub("#", literal)


def _replacement(old: str, previous: dict | None, row: dict) -> str:
    """The fresh literal for a stale mark, chosen by the OLD text's shape.

    `old` is the mark's normalised text, leading `v` already stripped. The
    previous ledger's value maps to the fresh value and its shown_as[k] to the
    fresh shown_as[k] -- but only while that keeps the old text's digit pattern: a
    reordered shown_as would otherwise hand back a literal of another shape
    (prev `848 of 878` at k=2, fresh k=2 `852 done`). When the index result does
    not fit, or the old text matches nothing in the previous row -- facts.yaml was
    already re-derived, or the row is new -- the first fresh literal with the same
    digit pattern keeps the shape (`848 of 878` -> `852 of 878`); failing that, the
    fresh value. The result is always one of the fresh row's own literals.
    """
    fresh = _literals(row)
    prev = _literals(previous) if previous else []
    same_shape = next((lit for lit in fresh if _shape(lit) == _shape(old)), None)
    if old in prev:
        k = prev.index(old)
        by_index = fresh[k] if k < len(fresh) else fresh[0]
        if _shape(by_index) == _shape(old) or same_shape is None:
            return by_index
    return same_shape or fresh[0]


def refresh(previous: dict, fresh: dict, surface_text: str) -> tuple[str, list[str], int, int]:
    """(rewritten surface text, report lines, n_refreshed, n_skipped) -- CAP-6,
    reusable for any marked surface (poster, Infographic Deck, exec
    summary, a marp source) -- the caller names the surface and prints the
    aggregate summary; this is the per-surface splice.

    Every plain `data-fact` mark (`_mark_spans`) whose text -- normalised as
    --check normalises it, a leading `v` stripped and remembered -- is neither the
    fresh row's value nor one of its shown_as literals gets `_replacement`'s
    literal, the `v` restored and the span's own edge whitespace kept. A mark whose
    span is not plain text, whose text is entity-encoded, or whose id has no fresh
    row is reported and left alone; a mark that already resolves is neither touched
    nor printed. Everything outside the rewritten spans is returned byte-for-byte.

    Finally the marks --check reads are compared against the marks visited here:
    any --check mark this pass never reached is reported `unvisited`, so a `0
    skipped` summary can never hide a stale mark.
    """
    prev_rows = {f["id"]: f for f in previous.get("facts") or []}
    rows = {f["id"]: f for f in fresh.get("facts") or []}
    out: list[str] = []
    lines: list[str] = []
    n_refreshed = n_skipped = 0
    pos = 0
    visited: set[str] = set()
    for mark in _mark_spans(surface_text):
        fid = mark["id"]
        visited.add(fid)
        if mark["skip"]:
            n_skipped += 1
            lines.append(f"skipped  {fid}  {mark['skip']}")
            continue
        if fid not in rows:
            n_skipped += 1
            lines.append(f"skipped  {fid}  no row")
            continue
        raw = surface_text[mark["text_start"]:mark["text_end"]]
        shown = _norm(html.unescape(raw))
        bare = _LEADING_V.sub("", shown)
        if bare in _literals(rows[fid]):
            continue
        if html.unescape(raw) != raw:
            # Rewriting would flatten `&nbsp;`/`&#47;` to plain text, changing bytes
            # beyond the literal -- the author's encoding is the author's.
            n_skipped += 1
            lines.append(f"skipped  {fid}  entities")
            continue
        new = _replacement(bare, prev_rows.get(fid), rows[fid])
        if shown != bare and new[:1].isdigit():
            new = "v" + new
        lead = raw[: len(raw) - len(raw.lstrip())]
        trail = raw[len(raw.rstrip()):] if raw.strip() else ""
        out += [surface_text[pos: mark["text_start"]], lead + new + trail]
        pos = mark["text_end"]
        n_refreshed += 1
        lines.append(f'refreshed  {fid}  "{shown}" -> "{new}"')
    out.append(surface_text[pos:])

    seen = _PosterText()
    seen.feed(surface_text)
    seen.close()
    for fid in sorted({f for f, _ in seen.marks} - visited):
        lines.append(f"unvisited  {fid}  mark not reachable by --refresh")
    return "".join(out), lines, n_refreshed, n_skipped


# --------------------------------------------------------------------- main

def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("slug", help="deck directory under presentations/")
    ap.add_argument("--check", action="store_true",
                    help="read the poster against facts.yaml and report findings (advisory, exit 0)")
    ap.add_argument("--refresh", action="store_true",
                    help="re-derive, then rewrite every stale data-fact literal in the poster from "
                         "the fresh ledger, keeping its shape (advisory, exit 0)")
    ap.add_argument("--with-tests", action="store_true",
                    help="add a tests_collected row (runs the station's pytest --collect-only)")
    ap.add_argument("--root", type=Path, default=None,
                    help="the tree to derive from (default: this repository)")
    ap.add_argument("--emit", metavar="PATH",
                    help="write the derived ledger to PATH ('-': stdout); never the tracked facts.yaml")
    args = ap.parse_args(argv)

    root = args.root.resolve() if args.root is not None else ROOT
    deck_dir = root / "presentations" / args.slug
    if not deck_dir.is_dir():
        ap.error(f"presentations/{args.slug} not found")
    ledger_file = deck_dir / "facts.yaml"
    # The on-disk ledger before the re-derive: what --check reads, and the
    # "previous" side --refresh maps old literals through. A plain run is the
    # command that REGENERATES a corrupt ledger, so it never parses one; under
    # --check / --refresh an unparseable ledger is simply no previous ledger.
    previous = None
    if (args.check or args.refresh) and ledger_file.is_file():
        try:
            loaded = yaml.safe_load(ledger_file.read_text(encoding="utf-8"))
        except yaml.YAMLError as exc:
            print(f"presentations/{args.slug}/facts.yaml is not valid YAML -- treated as no "
                  f"previous ledger: {str(exc).splitlines()[0]}", file=sys.stderr)
        else:
            previous = loaded if isinstance(loaded, dict) else {}

    fresh, notes, omitted = derive(root, args.slug, with_tests=args.with_tests)
    for note in notes:
        print(note, file=sys.stderr)

    if args.emit:
        text = render_yaml(fresh)
        if args.emit == "-":
            sys.stdout.write(text)
        else:
            Path(args.emit).parent.mkdir(parents=True, exist_ok=True)
            Path(args.emit).write_text(text, encoding="utf-8")
        return 0

    if args.check and not args.refresh:
        if previous is None:
            ap.error(f"presentations/{args.slug}/facts.yaml not found -- run: "
                     f"pixi run -e pyforge-guild deck-facts {args.slug}")
        for line in check(root, args.slug, previous, fresh, omitted):
            print(line)
        return 0

    # Every marked surface's raw bytes are read BEFORE the ledger is written: a
    # surface that cannot be read must not leave the ledger advanced and that
    # surface stale with nothing left to compare it against (Story 20.14's
    # poster-only invariant, generalized to every surface Story 21.3 walks).
    surfaces: list[tuple[str, Path | None]] = []
    raw_by_name: dict[str, bytes] = {}
    discovery_notes: list[str] = []
    if args.refresh:
        surfaces = discover_surfaces(root, args.slug, discovery_notes)
        for name, path in surfaces:
            if path is not None:
                # Bytes in, bytes out: a surface's encoding and line endings are not ours.
                raw_by_name[name] = path.read_bytes()

    text = render_yaml(fresh)
    current = ledger_file.read_text(encoding="utf-8") if ledger_file.is_file() else None
    changed = current is None or _ledger_rows_moved(current, fresh)
    if changed and current != text:
        ledger_file.write_text(text, encoding="utf-8")
    print(f"{args.slug}: {'wrote' if changed else 'unchanged'} "
          f"presentations/{args.slug}/facts.yaml ({len(fresh['facts'])} facts)")
    if not args.refresh:
        return 0

    for note in discovery_notes:
        print(note, file=sys.stderr)

    n_refreshed = n_skipped = 0
    for name, path in surfaces:
        if path is None:
            print(f"no poster: presentations/{args.slug}/project/*{POSTER_SUFFIX}")
            continue
        raw = raw_by_name[name]
        try:
            surface_text = raw.decode("utf-8")
        except UnicodeDecodeError:
            print(f"skipped {name}: not UTF-8")
            continue
        print(f"{name}: {path.relative_to(root).as_posix()}")
        new_text, lines, refreshed, skipped = refresh(previous or {}, fresh, surface_text)
        n_refreshed += refreshed
        n_skipped += skipped
        new_raw = new_text.encode("utf-8")
        if new_raw != raw:
            # Temp file + os.replace: an interrupted write never truncates the
            # tracked file, and the glob cannot pick the temp file up.
            tmp = path.with_name(path.name + ".deck-facts.tmp")
            tmp.write_bytes(new_raw)
            os.replace(tmp, path)
        for line in lines:
            print(line)
    print(f"summary   {args.slug}: {n_refreshed} refreshed, {n_skipped} skipped")

    if args.check:
        ledger = yaml.safe_load(ledger_file.read_text(encoding="utf-8")) or {}
        for line in check(root, args.slug, ledger, fresh, omitted):
            print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
