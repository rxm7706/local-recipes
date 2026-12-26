#!/usr/bin/env python3
"""The fleet scan: every chain of the repository with the state of each of its stages.

Its importers are Doctor's chain-layers audit (``pyforge.doctor.sources.board``), the chain-currency sweep it
serves, and scribe's memlog guard. The scan reads the ticket store: each stage of a chain is found in its station's
initiative through ``pyforge.core.planning_store``, and a station's stories and their statuses through
``pyforge.core.ticket_tree``, counted through marshal's one status table (marshal Story 139.14).
"""
from __future__ import annotations

import glob
import json
import re
import subprocess
import sys
from pathlib import Path

import tomllib

def _discover_repo_root() -> Path:
    here = Path(__file__).resolve()
    for ancestor in here.parents:
        if (ancestor / "pixi.toml").is_file() and (ancestor / "docs" / "dreams").is_dir():
            return ancestor
    if here.parent.name == "scripts":
        return here.parent.parent
    return here.parent  # fixture / non-checkout load; callers overwrite REPO_ROOT


HERE = Path(__file__).resolve().parent
REPO_ROOT = _discover_repo_root()

_CORE_SRC = HERE.parent / "src" / "shared" / "packages" / "pyforge-core" / "src"
if str(_CORE_SRC) not in sys.path:
    sys.path.insert(0, str(_CORE_SRC))

from pyforge.core import planning_store, ticket_tree  # noqa: E402

# Marshal's one status table (`pyforge.marshal.core.ticket_status`, Story 139.11) counts the
# statuses the ticket tree reports; the scan reaches it from this checkout's source, as it
# reaches pyforge-core's, so an environment that installs no pyforge-marshal still loads it.
# `_ticket_status` puts it back for the import when a caller restored `sys.path` after loading
# this file (Doctor's loader does) and the count runs later.
_MARSHAL_SRC = HERE.parent / "src" / "shared" / "packages" / "pyforge-marshal" / "src"
if _MARSHAL_SRC.is_dir() and str(_MARSHAL_SRC) not in sys.path:
    sys.path.append(str(_MARSHAL_SRC))

sys.path.insert(0, str(REPO_ROOT / "scripts"))


# ---- dreams ------------------------------------------------------------------

DREAMS_DIR = REPO_ROOT / "docs" / "dreams"


def _dream_files() -> list[Path]:
    """Every Dream file, ``docs/dreams/*.md``, its README aside."""
    return [f for f in sorted(DREAMS_DIR.glob("*.md")) if f.name != "README.md"]


# The Guild's own vocabulary, read from its single home rather than restated.
# See docs/governance/guild-roster.json for why it lives beside the governance
# kernel and not inside either consumer (Doctor Story 6-8).
_GUILD_ROSTER = json.loads(
    (REPO_ROOT / "docs" / "governance" / "guild-roster.json").read_text(encoding="utf-8")
)

STATIONS = tuple(_GUILD_ROSTER["stations"])


# ---- fleet view (Dream -> Code, per project: stage, recency, version) --------

# Display-name overrides. Everything else uses the slug with any `pyforge-` prefix
# dropped — the roster is DERIVED (see `_fleet_chains`), so this holds only the handful
# of names that read better short.
FLEET_LABELS = {
    "presenton-pixi-image": "presenton",
    "unity-data-stack": "unity",
    "wasm-analytics-stack": "wasm",
}
# Lifecycle order — the Dream-to-Code chain, left to right. Grown from 9 to 15 because
# several dots stood for a whole artifact SET or hid a distinct gate: `research` is three
# disciplines, `deck` is the six-artifact family contract, `epics` and `code` each hid a
# second question (is it drivable? does it verify?), and `ux` / `context` / `gates` /
# `retro` are real chain artifacts that had no dot at all.
FLEET_STAGES = ("dream", "deck", "spec", "research", "brief", "prd", "ux", "arch",
                "context", "epics", "sprint", "tea", "gates", "code", "verify", "retro")
# Stages whose dot stands for a SET: {stage: the artifacts that must all be present}.
RESEARCH_TYPES = ("domain", "market", "technical")
DECK_FAMILY = ("prototype", "exec", "infographic", "marp", "standalone", "pptx")
FLEET_SUBSCORE = {"research": RESEARCH_TYPES, "deck": DECK_FAMILY}
# Stages a CHAIN legitimately does not have (depth chosen at planning time). Keyed by
# CHAIN slug, matching the fleet row key — it used to be read with the PROJECT slug, so it
# matched nothing and every row rendered `na: []`, which is why unity-data-stack and
# wasm-analytics-stack both reported a complete 9/9 chain while owning neither epics nor
# code. `ux` is n/a everywhere except chains that declare a UI surface.
FLEET_NA = {
    "pyforge-charter": {"research", "brief", "context"},  # constitutive (Charter §5), precedes stations
    "unity-data-stack": {"epics"},
    "wasm-analytics-stack": {"epics"},
    "regenerable-factory": {"prd", "arch", "brief", "context"},  # shipped practice-type, no brief/UX by design
}
FLEET_UX = {"presenton-pixi-image", "unity-data-stack", "wasm-analytics-stack"}
# Verify gate task-name aliases: chains whose test task doesn't follow {slug}-test pattern.
FLEET_VERIFY_ALIAS = {"pyforge-atlas": ("kedro-test",)}
_STALE_DAYS = 30
# Shelf life in days, per stage. A global default keeps this usable with no configuration;
# override only where the artifact really ages differently. `None` = never goes stale: a
# Dream is a standing aspiration and a Spec is a contract — neither expires by the calendar,
# they expire when something downstream contradicts them, which is what the
# stale-by-dependency check is for.
_SHELF_LIFE_DEFAULT = 90
_SHELF_LIFE = {"dream": None, "spec": None, "context": None, "tea": None, "retro": None}

def _frontmatter_scalars(path: Path, keys: tuple[str, ...]) -> dict[str, str]:
    """The named top-level scalars from a file's `---` frontmatter, comments stripped."""
    out: dict[str, str] = {}
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeDecodeError):
        return out
    if not lines or lines[0].strip() != "---":
        return out
    for ln in lines[1:]:
        if ln.strip() == "---":
            break
        for k in keys:
            if ln.startswith(f"{k}:"):
                out[k] = _strip_yaml_comment(ln.split(":", 1)[1])
    return out


def _initiative_project(name: str) -> str:
    """The fleet's project key for initiative `name`: `pyforge-<station>` for a station, the name for the guild."""
    return f"pyforge-{name}" if name in STATIONS else name


def _initiative_name(project: str) -> str | None:
    """The initiative a fleet project key names (`_initiative_project`'s inverse), else None."""
    return next((n for n in planning_store.initiatives() if _initiative_project(n) == project), None)


def _initiative_rel(name: str) -> str:
    """Initiative `name`'s folder, relative to REPO_ROOT, as `pyforge.core.planning_store` resolves it."""
    return planning_store.initiative_dir(REPO_ROOT, name).relative_to(REPO_ROOT).as_posix()


# A requirement line derived from a PRD: `- <PREFIX>-REQ-<n> (FR-<n>): …`.
_REQUIREMENT_LINE = re.compile(r"^-\s+\S+\s+\(FR-\d+\):", re.MULTILINE)


def _holds_requirements(ticket: Path) -> bool:
    """True when an initiative ticket carries requirement lines derived from a PRD."""
    try:
        return bool(_REQUIREMENT_LINE.search(ticket.read_text(encoding="utf-8")))
    except (OSError, UnicodeDecodeError):
        return False


def _initiative_globs(i: str, slug: str, primary: bool) -> dict[str, list[str]]:
    """Where each stage the ticket store holds lives for ONE chain of the initiative at `i`.

    A planning document sits at the initiative's top level as a unit: a run folder named for the
    document and its date, its main file named like the folder
    (`prd-<chain>-<date>/prd-<chain>-<date>.md`, the same for the brief and the architecture, each
    research report and each readiness report), and the epics and stories in the ticket tree
    (`tickets/`). A station's Spec is its initiative ticket, with the initiative's `.memlog.md`
    as its change log. Chain scoping is as `_stage_globs` says: a chain claims the station's own
    documents only when it is PRIMARY.
    """
    ticket = f"{i}/{Path(i).name}.md"
    # The breakdowns `tickets.py` reads, and each epic's own file (never a retrospective
    # beside it, which `epic-*.md` would also match).
    breakdowns = [f"{i}/tickets/tickets.toml", f"{i}/tickets/epic-*/tickets/tickets.toml"]
    epic_files = [f"{i}/tickets/{d.name}/{d.name}.md"
                  for d in sorted((REPO_ROOT / i / "tickets").glob("epic-*")) if d.is_dir()]
    g: dict[str, list[str]] = {
        "spec":     [ticket, f"{i}/.memlog.md"] if primary else [],
        # Station research is INHERITED by its satellites, and marked as such (see
        # `_subscore`). The three disciplines were commissioned once per station and the
        # satellite chains genuinely draw on them; calling that a gap on 23 chains would
        # invent work that was already done. A chain that commissions its own research
        # names itself in the filename and stops being marked inherited.
        "research": [f"{i}/{t}-*/*.md" for t in RESEARCH_TYPES] + [f"{i}/research/*.md"],
        "brief":    [f"{i}/brief-{slug}-*/brief*.md", f"{i}/product-brief-{slug}*.md"],
        "prd":      [f"{i}/prd-{slug}-*/prd*.md", f"{i}/prd-{slug}/prd*.md"],
        "ux":       [f"{i}/ux-{slug}*.md", f"{i}/ux/{slug}*.md"],
        "arch":     [f"{i}/architecture-{slug}-*/*.md", f"{i}/architecture-{slug}/*.md"],
        "epics":    [f"{i}/epics-{slug}.md"],
        "sprint":   [],
        "gates":    [f"{i}/implementation-readiness-report*{slug}*/*.md",
                     f"{i}/validation-report-PRD*{slug}*.md"],
        "retro":    [f"{i}/retros/*{slug}*.md"],
    }
    if primary:
        g["brief"] += [f"{i}/product-brief*.md"]
        g["prd"] += [f"{i}/PRD.md"]
        # One ticket holding the Spec and the PRD: no PRD document of its own, and the
        # initiative ticket carries the PRD's requirement lines.
        if not _resolve(g["prd"]) and _holds_requirements(REPO_ROOT / ticket):
            g["prd"] = [ticket]
        g["ux"] += [f"{i}/ux*.md"]
        g["epics"] += breakdowns + epic_files
        # The statuses `tickets.py status` reports are read from these same breakdowns (and the
        # plans they join), so the sprint stage is one with the epics and `_merged_stages`
        # reports it so.
        g["sprint"] = list(breakdowns)
        g["gates"] += [f"{i}/implementation-readiness-report*/*.md", f"{i}/validation-report-PRD*.md"]
        g["retro"] += [f"{i}/retros/*.md", f"{i}/tickets/epic-*/*-retrospective.md"]
    return g


def _merged_stages(files: dict[str, list[str]]) -> dict[str, str]:
    """`{stage: earlier stage}` for each stage that is no file of its own (marshal Story 139.14).

    One file can hold two stages: the initiative ticket can hold the Spec and the PRD, and the
    ticket tree's breakdowns hold both the epics and the statuses. A stage every file of which an earlier stage also holds is reported as
    merged into that stage, never as missing (operator ruling 2026-12-07 (al): 'Only where both
    ends are files (Recommended)'). A stage with no file is not merged: it is a gap.
    """
    merged: dict[str, str] = {}
    for k, st in enumerate(FLEET_STAGES):
        own = set(files.get(st) or ())
        if not own or st == "verify":
            continue
        into = next((e for e in FLEET_STAGES[:k]
                     if e not in merged and own <= set(files.get(e) or ())), None)
        if into:
            merged[st] = into
    return merged


def _ticket_status():
    """Marshal's status table, `pyforge.marshal.core.ticket_status`, installed or else from this checkout's source.

    The checkout's source is on `sys.path` for the import and no longer: the module stays imported, and the path
    a caller restored after loading this file (Doctor's loader does) is left as it restored it.
    """
    src = str(_MARSHAL_SRC)
    added = _MARSHAL_SRC.is_dir() and src not in sys.path
    if added:
        sys.path.append(src)
    try:
        from pyforge.marshal.core import ticket_status
    finally:
        if added and src in sys.path:
            sys.path.remove(src)
    return ticket_status


def _story_counts(initiative: str) -> dict | None:
    """The tickets of one initiative counted by status (marshal Story 139.14).

    Statuses come from `pyforge.core.ticket_tree.read_statuses` and are counted through
    marshal's one status table, `pyforge.marshal.core.ticket_status` (Story 139.11): `built`
    is a count of its own and in no `done` total (operator ruling 2026-12-07 (aw): 'Its own
    count, never done (Recommended)'). None, with a warning, when the tree cannot be read.
    """
    try:
        rows = ticket_tree.read_statuses(REPO_ROOT, initiative)
    except ticket_tree.TicketTreeError as exc:
        print(f"[fleet] WARN initiative {initiative!r}: its ticket tree cannot be read ({exc})")
        return None
    if not rows:
        # Nothing to count, so the table is not reached: a tree that holds no store (doctor's
        # fixtures copy this script alone into one) loads without pyforge-marshal.
        return {"total": 0, "done": 0, "built": 0, "inFlight": 0, "notStarted": 0, "blocked": 0,
                "dropped": 0, "unknown": []}
    ticket_status = _ticket_status()
    tally = ticket_status.tally(row.status for row in rows)
    count = ticket_status.Count
    return {"total": len(rows), "done": tally.counts[count.DONE], "built": tally.counts[count.BUILT],
            "inFlight": tally.counts[count.IN_FLIGHT], "notStarted": tally.counts[count.NOT_STARTED],
            "blocked": tally.counts[count.BLOCKED], "dropped": tally.counts[count.DROPPED],
            "unknown": sorted(set(tally.unknown))}


def _fleet_chains() -> list[tuple[str, str, str, str]]:
    """Every chain in the repo as `(slug, project, owner, dream_status)` — DERIVED.

    A hardcoded roster omits exactly the newest thing; deriving it and warning on what cannot
    be placed is the standing rule here.

    A chain is a Dream (`docs/dreams/<slug>.md`) OR an initiative of the ticket store. The UNION
    on purpose: a Dream with no initiative and an initiative with no Dream are both real
    conditions worth seeing, and taking either side alone would hide one of them.

    Every initiative `pyforge.core.planning_store.initiatives()` names is a chain of its own,
    named as its project (`_initiative_project`), so each station has its row, and the guild
    initiative, which has no Dream of that name, gets one (marshal Story 139.14; operator ruling
    2026-12-07 (ai)).
    """
    initiative_owner = {
        _initiative_project(name): name
        for name in planning_store.initiatives()
        if planning_store.initiative_dir(REPO_ROOT, name).is_dir()
    }
    dreams = {f.stem: _frontmatter_scalars(f, ("owner", "status")) for f in _dream_files()}
    out = []
    for slug in sorted(set(initiative_owner) | set(dreams)):
        meta = dreams.get(slug, {})
        owner = meta.get("owner") or initiative_owner.get(slug, "")
        project = slug if slug in initiative_owner else ""
        if not project and owner and owner != "guild":
            project = f"pyforge-{owner}"
        if not project:
            print(f"[fleet] WARN chain {slug!r}: no initiative of its own and no station owner — "
                  f"its artifact lookups have nowhere to look")
        if not owner:
            print(f"[fleet] WARN chain {slug!r}: no owner — no Dream of its own names one; "
                  f"the Charter §7 gate will refuse it")
        out.append((slug, project, owner, meta.get("status", "")))
    # Stations first (a chain whose slug names its own project), then satellites grouped
    # under the station that owns them — the reading order the hand-written roster had.
    return sorted(out, key=lambda c: (c[0] != c[1], c[2], c[0]))


_ISO = re.compile(r"(\d{4}-\d{2}-\d{2})")
# Every path a stage glob can resolve MUST sit under one of these, or _artifact_dates()
# returns ("", "") for it and scan_fleet reads the stage as never reached even though
# _resolve() found the file. Root AGENTS.md joined 2026-09-20: Story 30.2 (2026-09-06)
# repointed the `context` stage at it without widening this tuple, and every station
# except atlas (whose child AGENTS.md sits under src/shared/packages) carried a phantom
# `context` gap — the CAP-3 layers checkpoint read `fail` beside "15/15 layers present".
# The doctor's test_every_stage_glob_is_inside_the_git_date_index pins the invariant.
_GIT_SCOPES = ("docs/dreams", "_bmad-output", "presentations", "src/shared/packages", "AGENTS.md")
_GIT_FIRST: dict[str, str] = {}
_GIT_LAST: dict[str, str] = {}


def _build_git_index() -> None:
    """First-seen and last-touched dates for every tracked path, in ONE git pass.

    This used to be one `git log` per matched path. At 13 chains x 9 stages that was
    tolerable; at 34 x 15, with two dates per artifact, it is ~500 subprocesses on every CI
    deploy. One `--name-only` walk over the scoped paths indexes ~3,900 paths from ~480
    commits in about a tenth of a second. `git log` is newest-first, so a path's FIRST
    sighting is its last-touched and its LAST sighting is when it was added.
    """
    if _GIT_FIRST:
        return
    r = subprocess.run(["git", "log", "--format=%x00%ad", "--date=short", "--name-only",
                        "--", *_GIT_SCOPES],
                       capture_output=True, text=True, cwd=REPO_ROOT)
    when = ""
    for line in r.stdout.splitlines():
        if line.startswith("\0"):
            when = line[1:]
        elif line.strip():
            _GIT_LAST.setdefault(line, when)
            _GIT_FIRST[line] = when


# What a rewrite of citations changes in a file: the capability ids a line cites (`CAP-3` becomes
# `ATLAS-CAP-3`, `R7` becomes `ATLAS-REQ-7`) and the paths it cites a file by.
_CITED_PATH = re.compile(r"(?:_bmad-output/)?[\w./@~-]*\.md\b|_bmad-output/[\w./@~-]+")
# An id with the name of its owner before it: a Spec's name and a space or a colon, or a short tag and a colon, then the
# bare id. `cap_citation_rewrite.py` writes the plain prefixed id in its place, so the name goes with the id. The groups name what the mask hides and the check reads back (doctor Story 83.16): the qualifier, and
# the number of an id (`R7` and `ATLAS-REQ-7` both carry 7).
_CITED_ID = re.compile(
    r"(?P<qualifier>\bspec-[\w.-]+[: ]\s*|\b[a-z]{2,5}:)?\b(?:[A-Z][A-Z0-9]*-)?(?:CAP|REQ)-(?P<number>\d+)\b"
    r"|\bR(?P<short>\d+)\b"
)


def _read_citations(line: str) -> tuple[str, list[tuple[str, str]]]:
    """`(masked, cited)` for one line: the line with each cited `.md` path and each cited id read as one token, and
    `(qualifier, number)` for each id, in the order they stand. The qualifier is the Spec's name or the tag, without its
    separator, and is empty for an id that has none."""
    cited: list[tuple[str, str]] = []

    def take(match: re.Match[str]) -> str:
        qualifier = (match["qualifier"] or "").strip().rstrip(":").strip()
        cited.append((qualifier, match["number"] or match["short"]))
        return "ID"

    return _CITED_ID.sub(take, _CITED_PATH.sub("PATH", line)), cited


def _is_citation_rewrite(removed: list[str], added: list[str]) -> bool:
    """True when one hunk's removed and added lines differ only in the ids and the paths they cite.

    A line for a line, in the order the diff has them, and each pair the same once each cited id and each cited `.md`
    path reads as one token. What the mask hides is compared too, so no change of what a line says passes as
    bookkeeping: an id keeps its number (`CAP-12` is written as `<PREFIX>-CAP-12`, `R7` as `<PREFIX>-REQ-7`), and a
    qualifier the new line keeps names the same Spec or tag (a rewrite drops the Spec's name with the id it stood
    before, and never writes one). Reordered lines, swapped lines and a line moved out of the hunk are no rewrite. A
    cited path swapped for another is not told from a rewrite of a path, so it still reads as one.
    """
    if not removed or len(removed) != len(added):
        return False
    for before, after in zip(removed, added):
        masked_before, cited_before = _read_citations(before)
        masked_after, cited_after = _read_citations(after)
        if masked_before != masked_after or len(cited_before) != len(cited_after):
            return False
        for (qualifier_before, number_before), (qualifier_after, number_after) in zip(cited_before, cited_after):
            if number_before != number_after or (qualifier_after and qualifier_after != qualifier_before):
                return False
    return True


def _is_citation_rewrite_commit(hunks: list[tuple[list[str], list[str]]]) -> bool:
    """True when a commit's every hunk is a citation rewrite (`_is_citation_rewrite`); a line a commit moves from one
    hunk to another leaves one side of it in each, so it is never one."""
    return bool(hunks) and all(_is_citation_rewrite(removed, added) for removed, added in hunks)


def _commit_patches(log: str) -> list[tuple[str, str, list[tuple[list[str], list[str]]]]]:
    """`(date, kind, hunks)` for each commit of a `git log --follow -p -U0 --format=%x01%ad` output.

    `kind` is `new` for a file the commit adds, `move` for one it only renames, else `edit`. `hunks` holds the
    `(removed, added)` lines of each hunk, in the order the diff has them: a line moved or reordered shows as lines in
    different hunks, or in a different order, and a flat list per commit would hide it.

    A log whose header carries the parents (`--format=%x01%ad%x02%P`) names a root commit by an empty date: with no
    parent it changed nothing, it only holds the tree (a repository reset to one commit holds all of it), so it dates
    no file.
    """
    out: list[tuple[str, str, list[tuple[list[str], list[str]]]]] = []
    for block in log.split("\x01")[1:]:
        head, _, patch = block.partition("\n")
        when, has_parents_field, parents = head.partition("\x02")
        head = "" if has_parents_field and not parents.strip() else when
        hunks: list[tuple[list[str], list[str]]] = []
        removed: list[str] = []
        added: list[str] = []
        in_hunk = False
        kind = "move"
        for line in patch.splitlines():
            if line.startswith("diff --git "):
                in_hunk = False
            elif line.startswith("new file mode"):
                kind = "new"
            elif line.startswith("@@"):
                in_hunk = True
                removed, added = [], []
                hunks.append((removed, added))
                if kind != "new":
                    kind = "edit"
            elif in_hunk and line.startswith("-"):
                removed.append(line[1:])
            elif in_hunk and line.startswith("+"):
                added.append(line[1:])
        out.append((head.strip(), kind, hunks))
    return out


_CONTENT_TOUCHED: dict[tuple[str, str], str] = {}


def _content_touched(rel: str) -> str:
    """The day of the last commit that changed what `rel` says, followed across a move; "" if none.

    A commit that only moves the file or only rewrites the ids and the paths it cites is bookkeeping, as
    `_memlog_entry_is_bookkeeping` reads a memlog's reconcile lines: git's last-touched date for such a file is the
    day a sweep ran, not the day the file was last written.
    A station's satellite chains share its files, so each answer is kept for the run.
    """
    key = (str(REPO_ROOT), rel)
    if key not in _CONTENT_TOUCHED:
        _CONTENT_TOUCHED[key] = _content_touched_uncached(rel)
    return _CONTENT_TOUCHED[key]


def _content_touched_uncached(rel: str) -> str:
    limit = 8
    while True:
        r = subprocess.run(
            ["git", "log", "--follow", "-p", "-U0", "--no-ext-diff", "--no-textconv", "--format=%x01%ad%x02%P",
             "--date=short", "-n", str(limit), "--", rel],
            capture_output=True, text=True, cwd=REPO_ROOT)
        if r.returncode != 0:
            return ""
        patches = _commit_patches(r.stdout)
        for when, kind, hunks in patches:
            if not when or kind == "move" or (kind == "edit" and _is_citation_rewrite_commit(hunks)):
                continue
            return when
        if len(patches) < limit:
            return ""
        limit *= 8


def _artifact_dates(rel: str, *, content: bool = False) -> tuple[str, str]:
    """`(created, updated)` for one tracked path, as full ISO. `("", "")` if unknown.

    TWO clocks, because the board asks two different questions and one date cannot answer
    both: `created` orders the chain (is this backfilled?), `updated` judges currency (is
    this still true?).

    The PATH date wins, per the adopted convention — a date in the filename or directory
    name is the artifact's own "as of" claim, it is universal here (every one of the 38
    dated artifact directories carries it), and it cannot silently drift from the file the
    way a frontmatter field can. Frontmatter is consulted next, git only as a last resort:
    git-add is the one source measured to lie, differing from the path date on 86 paths by
    up to ~88 days, because the 2026-07-29 spec-recovery wave committed artifacts authored
    in May.

    A path date is fixed at creation and so cannot express an update; for the `updated`
    clock it is therefore a FLOOR, taking whichever of it and git's last-touched is later.
    Full ISO throughout: the old `%m-%d` format discarded the year, which made the
    chain-ordering comparison behind `backfilled` year-blind.

    `content=True` dates a file that declares no date by `_content_touched` (the last commit that changed what it
    says, across a move) where git's last-touched would name the day a sweep of the tree ran.
    """
    _build_git_index()
    m = _ISO.search(rel)
    path_date = m.group(1) if m else ""
    fm = {}
    p = REPO_ROOT / rel
    if p.is_file() and p.suffix in (".md", ".yaml", ".yml"):
        try:
            fm = _frontmatter_scalars(p, ("created", "updated", "date"))
        except OSError:
            fm = {}
    fm = {k: v.strip("'\"") for k, v in fm.items()}
    created = path_date or fm.get("created") or fm.get("date") or _GIT_FIRST.get(rel, "")
    # STRICT precedence, never max(). An explicit `updated:` is the only field that can
    # express a refresh, so it leads; the path date is next per the adopted convention;
    # git is the last resort. Taking the max let git's last-touched win, and a bulk commit
    # is not a refresh: the 2026-07-29 spec-recovery wave re-committed most of the tree in
    # one go, which made 41 of 45 currency findings report that wave rather than any real
    # staleness. If an artifact declares a date, that date IS its currency.
    git_last = _GIT_LAST.get(rel, "")
    if content and not (fm.get("updated") or path_date or fm.get("date")):
        # Undated when no commit changed it but a root commit: that commit holds the tree and dates nothing, and
        # the day of a sweep (git's last-touched) or of the first sighting (`created`) is no answer either.
        return created, _content_touched(rel)
    updated = (fm.get("updated") or path_date or fm.get("date")
               or git_last or created)
    return created, updated


def _resolve(patterns: list[str]) -> list[str]:
    """Repo-relative paths matching any of the globs, deduped and sorted."""
    out: set[str] = set()
    for pat in patterns:
        for path in glob.glob(str(REPO_ROOT / pat), recursive=True):
            p = Path(path)
            if p.is_file():
                out.add(str(p.resolve().relative_to(REPO_ROOT)))
    return sorted(out)


def _stage_dates(paths: list[str], *, content: bool = False) -> tuple[str, str]:
    """`(created, updated)` for a STAGE, across every file that satisfies it.

    EARLIEST created, because a stage is reached when its first artifact appears; LATEST
    updated, because the stage is only as current as its most recently refreshed piece.
    `content` is `_artifact_dates`'s: the date of a file with none of its own by what it says.
    """
    pairs = [_artifact_dates(p, content=content) for p in paths]
    created = [a for a, _ in pairs if a]
    updated = [b for _, b in pairs if b]
    return (min(created) if created else "", max(updated) if updated else "")


_MEMLOG_ITEM = re.compile(r"^-\s+\(([^)]+)\)\s+(.*)$")
_STORY_LANDED = re.compile(r"Story \d+\.\d+ landed")


def _memlog_entry_is_bookkeeping(tag_inner: str, text: str) -> bool:
    """True for surface-reconcile and marshal landing `(event…)` lines (Story 6.13)."""
    kind = tag_inner.split(" by ", 1)[0].strip()
    if kind != "event":
        return False
    body = text.lstrip()
    return body.startswith("Surface reconcile") or bool(_STORY_LANDED.match(body))


def _parse_memlog_body(body: str) -> list[tuple[str, str, str]]:
    """Each memlog bullet as `(full_line, tag_inner, text)`."""
    out: list[tuple[str, str, str]] = []
    for line in body.splitlines():
        m = _MEMLOG_ITEM.match(line.strip())
        if m:
            out.append((line, m.group(1), m.group(2)))
    return out


def _later_iso(a: str, b: str) -> str:
    """The later of two ISO-ish date strings; empty string is never chosen over a date."""
    if not a:
        return b
    if not b:
        return a
    return a if a[:10] >= b[:10] else b


def _git_blame_lines(rel: str, line_numbers: list[int]) -> dict[int, str]:
    """Map 1-based line numbers in `rel` to the date (`YYYY-MM-DD`) of the commit that wrote each, or {} on failure.

    A line a root commit wrote maps to "": that commit holds the tree and dates nothing, as `_commit_patches` says.
    """
    if not line_numbers:
        return {}
    lo, hi = min(line_numbers), max(line_numbers)
    r = subprocess.run(
        ["git", "blame", "--line-porcelain", "-L", f"{lo},{hi}", "--", rel],
        capture_output=True,
        text=True,
        cwd=REPO_ROOT,
    )
    if r.returncode != 0:
        return {}
    dates: dict[int, str] = {}
    num = lo - 1
    boundary = False
    committer_time: str | None = None
    for line in r.stdout.splitlines():
        if line == "boundary":
            boundary = True
        elif line.startswith("committer-time "):
            committer_time = line.split(" ", 1)[1].strip()
        elif line.startswith("\t"):
            num += 1
            if num in line_numbers and committer_time:
                try:
                    from datetime import UTC, datetime

                    ts = int(committer_time)
                    dates[num] = "" if boundary else datetime.fromtimestamp(ts, UTC).strftime("%Y-%m-%d")
                except (ValueError, OSError):
                    pass
            committer_time, boundary = None, False
    return dates


def _memlog_contract_updated(rel: str, today) -> str:
    """Memlog date for the spec→prd edge: contract entries only (Story 6.13)."""
    from datetime import date

    p = REPO_ROOT / rel
    fm_updated = _artifact_dates(rel)[1]
    if not p.is_file():
        return fm_updated
    try:
        raw = p.read_text(encoding="utf-8")
    except OSError:
        return fm_updated
    try:
        meta, body = _split_memlog(raw)
    except ValueError:
        return fm_updated
    fm_updated = (meta.get("updated") or fm_updated or "").strip()
    entries = _parse_memlog_body(body)
    if not entries:
        return fm_updated or _artifact_dates(rel)[1]
    _full, tag, text = entries[-1]
    if not _memlog_entry_is_bookkeeping(tag, text):
        return fm_updated or _artifact_dates(rel)[1]
    run_day = today.isoformat() if isinstance(today, date) else str(today)[:10]
    contract_lines: list[int] = []
    for i, line in enumerate(raw.splitlines(), start=1):
        m = _MEMLOG_ITEM.match(line.strip())
        if m and not _memlog_entry_is_bookkeeping(m.group(1), m.group(2)):
            contract_lines.append(i)
    if not contract_lines:
        return fm_updated or _artifact_dates(rel)[1]
    blame = _git_blame_lines(rel, contract_lines)
    if not blame:
        return fm_updated or _artifact_dates(rel)[1]
    # An uncommitted line is dated by the run. An entry a root commit wrote has no date; when every contract entry is
    # one, the memlog says nothing about when the contract last changed.
    best = ""
    for ln in contract_lines:
        best = _later_iso(best, blame.get(ln, run_day))
    return best


def _split_memlog(text: str) -> tuple[dict[str, str], str]:
    """Frontmatter dict and body for a `.memlog.md` file."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError("no frontmatter")
    end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
    if end is None:
        raise ValueError("unterminated frontmatter")
    meta: dict[str, str] = {}
    for line in lines[1:end]:
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    body = "\n".join(lines[end + 1:]).lstrip("\n")
    return meta, body


def _spec_feeds_updated(spec_paths: list[str], today) -> str:
    """Spec stage date for the `spec→prd` feeds pair only (Story 6.13); "" when nothing dates it.

    A Spec is an initiative ticket, and a change of its requirement or invariant lines is recorded in the memlog
    beside it first, so the memlog's last contract entry dates the Spec (marshal Story 139.14). The ticket's own date
    is the day anything in it last moved, its frontmatter and its notes among them, and dates only a Spec with no
    memlog.
    """
    memlogs = [rel for rel in spec_paths if rel.endswith(".memlog.md")]
    best = ""
    for rel in memlogs or spec_paths:
        best = _later_iso(best, _memlog_contract_updated(rel, today) if memlogs else _artifact_dates(rel)[1])
    return best


def _last_touched(prefixes: list[str]) -> str:
    """Most recent commit date (ISO) under any of the given path prefixes."""
    _build_git_index()
    keys = [p.rstrip("/") for p in prefixes]
    best = ""
    for rel, when in _GIT_LAST.items():
        if when > best and any(rel == k or rel.startswith(k + "/") for k in keys):
            best = when
    return best


def _pixi_tasks() -> set[str]:
    """Every task name declared in the workspace manifest (all feature tables)."""
    global _PIXI_TASKS
    if _PIXI_TASKS is None:
        try:
            data = tomllib.loads((REPO_ROOT / "pixi.toml").read_text(encoding="utf-8"))
        except (OSError, tomllib.TOMLDecodeError):
            data = {}
        names = set(data.get("tasks", {}))
        for feat in (data.get("feature") or {}).values():
            names |= set((feat or {}).get("tasks") or {})
        _PIXI_TASKS = names
    return _PIXI_TASKS


_PIXI_TASKS: set[str] | None = None


def _pkg_version(slug: str) -> str:
    f = REPO_ROOT / "src" / "shared" / "packages" / slug / "pyproject.toml"
    if not f.is_file():
        return ""
    m = re.search(r'^version\s*=\s*"([^"]+)"', f.read_text(encoding="utf-8"), re.MULTILINE)
    return m.group(1) if m else ""


def _strip_yaml_comment(value: str) -> str:
    """Drop a trailing `# …` comment from a scalar, honouring quotes.

    `open_questions: []   # all four resolved 2026-07-25` is the live shape in
    spec-pyforge-atlas, and a naive reader calls that an unrecognised value and warns about
    a file that is perfectly well-formed. A `#` inside quotes is content, not a comment.
    """
    quote = None
    for i, ch in enumerate(value):
        if quote:
            if ch == quote:
                quote = None
        elif ch in "\"'":
            quote = ch
        elif ch == "#" and (i == 0 or value[i - 1].isspace()):
            return value[:i].strip()
    return value.strip()


def _stage_globs(slug: str, project: str, primary: bool) -> dict[str, list[str]]:
    """Where each stage's artifacts live for ONE chain.

    Chain-scoped first, always. A chain may claim its initiative's own artifacts (the
    initiative ticket, `PRD.md`, the `tickets.toml` breakdowns and epic files, every
    readiness report and retrospective, the package, the deck) only when it is PRIMARY —
    its slug names its own project, i.e. it is the station's own chain.
    Those belong to the station, not to every chain parked in its tree; crediting them to
    satellites is what let unity-data-stack and wasm-analytics-stack each report a complete
    9/9 chain while owning neither epics nor code.

    `research`, `gates` and `retro` have no chain component in the repo's naming convention
    yet (unlike prd/arch/brief/epics, which all carry `-<chain>-`), so the chain-scoped
    globs here match a slug ANYWHERE in the name and will start resolving as the migration
    adds it. Until then those artifacts answer only for the primary chain, and
    `unattributed` below reports what that leaves unaccounted for.
    """
    name = _initiative_name(project)
    # A project that is no initiative of the store (a Dream-only chain whose station could not
    # be told) holds no store stage: its globs stay empty and those stages unreached.
    store = (_initiative_globs(_initiative_rel(name), slug, primary) if name
             else {st: [] for st in ("spec", "research", "brief", "prd", "ux", "arch", "epics",
                                     "sprint", "gates", "retro")})
    g: dict[str, list[str]] = {
        "dream":    [f"docs/dreams/{slug}.md"],
        "deck":     [f"presentations/{slug}/project/*.html"],
        # Each store stage lives in the chain's initiative (`_initiative_globs`).
        **store,
        # The project-context surface is a `bmad:context` managed block (D1, Story 30.2), not a
        # per-station rulebook file. Every chain resolves the shared root AGENTS.md; a station whose
        # content warranted `bmad-project-context`'s "child" split (subtree-exclusive,
        # substantial -- pyforge-atlas is the first) also gets its own block at
        # src/shared/packages/<slug>/AGENTS.md, so both paths count.
        "context":  ["AGENTS.md", f"src/shared/packages/{slug}/AGENTS.md"],
        # CAP-1, spec-pyforge-testing-charter (2026-08-02): real tests live at the
        # canonical src/shared/packages/pyforge-<slug>/tests/ location per the root
        # AGENTS.md's `bmad:context` block's workspace-package convention -- NOT under
        # _bmad-output/projects/<slug>/tests/, which holds only planning-scaffold
        # mocks/fixtures.
        "tea":      [f"src/shared/packages/{slug}/tests/**/test_*.py",
                     f"src/shared/packages/{slug}/tests/**/*.spec.ts"],
        "code":     [f"src/shared/packages/{slug}/pyproject.toml"],
        "verify":   [],   # not a file — a declared gate; resolved in scan_fleet
    }
    if primary:
        g["deck"] += [f"presentations/{project}/project/*.html"]
    return {st: g[st] for st in FLEET_STAGES}


def _subscore(stage: str, slug: str, project: str, primary: bool,
              paths: list[str], pitch: dict) -> dict | None:
    """`{have, of, missing}` for a stage whose dot stands for a SET, else None.

    A single green dot for `research` hid five projects missing an entire discipline, and a
    single green dot for `deck` hid a partial family. A set-valued stage reports partial.
    """
    if stage == "research":
        have = {t: any(Path(p).name.startswith(t + "-") for p in paths)
                for t in RESEARCH_TYPES}
        own = [p for p in paths if slug in Path(p).name]
        return {"have": have, "n": sum(have.values()), "of": len(have),
                "missing": sorted(k for k, v in have.items() if not v),
                "inherited": bool(paths) and not own and not primary}
    elif stage == "deck":
        card = pitch.get(slug) or (pitch.get(project) if primary else None)
        have = dict(card["have"]) if card else {k: False for k in DECK_FAMILY}
    else:
        return None
    return {"have": have, "n": sum(have.values()), "of": len(have),
            "missing": sorted(k for k, v in have.items() if not v)}


def _dream_chain_orphan_index() -> dict[str, list[str]]:
    """Once-per-``scan_fleet`` map: project slug -> failing dream-chain kinds."""
    try:
        from pyforge.doctor.sources.chain import dream_chain_orphan_index

        return dream_chain_orphan_index(REPO_ROOT)
    except Exception as exc:  # noqa: BLE001 -- dashboard still renders
        print(f"[fleet] WARN dream-chain orphan index unavailable: {exc}")
        return {}


def _chain_audit_verdict(row: dict, orphan_kinds: list[str]) -> dict:
    """CAP-3 pass/fail per checkpoint — live row signals + dream-chain orphans.

    Story 21.1 / FR-192 CAP-3: extends layer-presence (17.3) with
    coherence, staleness, and orphan-freedom. Never a cached per-station table.
    """
    gaps = row.get("gaps") or []
    partial = row.get("partial") or []
    stale_by = row.get("staleBy") or []
    layers_pass = not gaps and not partial
    coherence_pass = not row.get("noDream") and not row.get("unowned")
    staleness_pass = not stale_by
    orphans_pass = not orphan_kinds
    checkpoints = {
        "layers": {"pass": layers_pass, "gaps": gaps, "partial": partial},
        "coherence": {
            "pass": coherence_pass,
            "noDream": bool(row.get("noDream")),
            "unowned": bool(row.get("unowned")),
        },
        "staleness": {"pass": staleness_pass, "staleBy": stale_by},
        "orphans": {"pass": orphans_pass, "kinds": sorted(set(orphan_kinds))},
    }
    verdict = all(cp["pass"] for cp in checkpoints.values())
    return {"verdict": "pass" if verdict else "fail", "checkpoints": checkpoints}


def scan_fleet(projects: dict, pitch_cards: list[dict] | None = None) -> dict:
    """Per-CHAIN Dream-to-Code state: stages, sub-scores, currency, gaps, version.

    `projects` is no longer read and stays for its callers: a station's story counts come
    from its initiative's ticket tree (`_story_counts`, marshal Story 139.14). A stage that
    shares every file with an earlier one is in the row's `merged` map, carries that stage's
    dates and is never a gap (`_merged_stages`).
    """
    from datetime import date
    today = date.today()
    pitch = {c["slug"]: c for c in (pitch_cards or [])}
    tasks = _pixi_tasks()
    orphan_index = _dream_chain_orphan_index()
    rows, unattributed = [], []
    for slug, project, owner, dstatus in _fleet_chains():
        primary = (slug == project)
        globs = _stage_globs(slug, project, primary)
        stages, updated_at, files = {}, {}, {}
        for st in FLEET_STAGES:
            if st == "verify":
                # Not a file. A chain verifies when the workspace declares a gate for it.
                candidates = [f"{slug}-test", f"{project}-test"] + list(FLEET_VERIFY_ALIAS.get(slug, ()))
                gate = next((t for t in candidates if t in tasks), "")
                stages[st] = stages.get("code", "") if gate else ""
                updated_at[st] = updated_at.get("code", "")
                files[st] = [gate] if gate else []
                continue
            found = _resolve(globs[st])
            files[st] = found
            # The up end of a feeds edge is read by what its files say: a sweep of the tree is
            # not a touch. The Spec's own date is `_spec_feeds_updated`'s.
            stages[st], updated_at[st] = _stage_dates(found, content=st in _CONTENT_DATED)
        merged = _merged_stages(files)
        for st, into in merged.items():
            stages[st], updated_at[st] = stages[into], updated_at[into]
        na = set(FLEET_NA.get(slug, set())) | (set() if slug in FLEET_UX else {"ux"})
        # Deck-on-demand (operator ruling 2026-08-27, from the pyforge-unifying-strategy
        # pilot): a deck is REQUIRED only for a station flagship chain or where one
        # already exists. Every other chain reads n/a rather than a standing gap — the
        # pilot showed deck cost scales with the grounding corpus, and a chain without a
        # rich SPEC pack yields a thin deck or forces invention. DERIVED, not declared:
        # a satellite that gains presentations/<slug>/ is measured again automatically.
        if not primary and not files["deck"]:
            na |= {"deck"}
        sub = {st: s for st in FLEET_SUBSCORE
               if (s := _subscore(st, slug, project, primary, files[st], pitch))}
        reached = [s for s in FLEET_STAGES if stages[s]]
        furthest = reached[-1] if reached else "dream"
        # REQUIRED = every stage up to and including the furthest one reached. A chain that
        # got to `code` owes everything before it; a chain that only reached `spec` is judged
        # on dream/deck/spec alone. That turns the row from "how far along" into "is this
        # chain sound", and it self-scales instead of showing a dreamt chain 13 red dots.
        cut = FLEET_STAGES.index(furthest)
        required = [s for s in FLEET_STAGES[:cut + 1] if s not in na and s not in merged]
        gaps = [s for s in required if not stages[s]]
        partial = [st for st, s in sub.items() if s["n"] and s["n"] < s["of"]]
        name = _initiative_name(project)
        project_path = [_initiative_rel(name)] if name else []
        updated = _last_touched([f"docs/dreams/{slug}.md", *project_path]
                                + ([f"presentations/{project}", f"src/shared/packages/{project}"]
                                   if primary else [f"presentations/{slug}"]))
        age = ""
        if updated:
            try:
                y, m, d = (int(x) for x in updated.split("-"))
                age = (today - date(y, m, d)).days
            except ValueError:
                age = ""
        stories = _story_counts(name) if primary and name else None
        prog = f"{stories['done']}/{stories['total']}" if stories and stories["total"] else ""
        # Ordering is judged on the chain's OWN artifacts. An inherited stage carries the
        # station's date, not this chain's, so counting it invented ordering inversions —
        # it took `backfilled` from 16 chains to 25 the moment research inheritance landed,
        # which is the signal decaying into noise rather than 9 chains becoming backfilled.
        inherited = {st for st, s in sub.items() if s.get("inherited")}
        seq = [stages[s] for s in FLEET_STAGES if stages[s] and s not in inherited]
        backfilled = seq != sorted(seq)
        spec_feeds = _spec_feeds_updated(files.get("spec") or [], today)
        stale_by = _currency(slug, stages, updated_at, na, today,
                             realized=(dstatus == "realized"),
                             spec_feeds_updated=spec_feeds)
        if (sub.get("research") or {}).get("inherited"):
            unattributed.append(slug)
        row = {
            "label": FLEET_LABELS.get(slug) or slug.removeprefix("pyforge-"),
            "slug": slug, "project": project, "dream": slug, "owner": owner,
            "stages": stages, "updatedAt": updated_at, "sub": sub,
            "archived": dstatus == "archived", "dreamStatus": dstatus,
            "noDream": not stages["dream"],
            "unowned": not owner,
            "backfilled": backfilled,
            "na": sorted(na), "required": required, "gaps": gaps, "partial": sorted(partial),
            "staleBy": stale_by, "furthest": furthest, "updated": updated, "age": age,
            "stale": isinstance(age, int) and age > _STALE_DAYS,
            "version": _pkg_version(project) if primary else "", "progress": prog,
            "stories": stories, "merged": merged,
            "complete": len(required) - len(gaps), "of": len(required),
        }
        row["chainAudit"] = _chain_audit_verdict(
            row, orphan_index.get(project, []) if project else []
        )
        rows.append(row)
    live = [r for r in rows if not r["archived"]]
    sound = [r for r in live if not r["gaps"] and not r["partial"] and not r["staleBy"]]
    flags = {k: [r["slug"] for r in live if r[k]]
             for k in ("noDream", "unowned", "backfilled")}
    reached = sum(1 for r in live if not r["gaps"])
    print(f"[fleet] {len(rows)} chains ({len(live)} live, {len(rows) - len(live)} archived) · "
          f"{len(sound)} sound · {reached} no-gap · {sum(len(r['gaps']) for r in live)} gap(s) · "
          f"{sum(len(r['partial']) for r in live)} partial set(s) · "
          f"{sum(len(r['staleBy']) for r in live)} currency finding(s)")
    for k, v in flags.items():
        if v:
            print(f"[fleet]   {k}: {', '.join(v)}")
    if unattributed:
        print(f"[fleet]   research inherited from the station (no chain-scoped research of "
              f"its own): {len(unattributed)} chain(s)")
    return {"stages": list(FLEET_STAGES), "staleDays": _STALE_DAYS,
            "shelfLife": {s: _SHELF_LIFE.get(s, _SHELF_LIFE_DEFAULT) for s in FLEET_STAGES},
            "sound": len(sound), "live": len(live), "reached": reached,
            "gaps": sum(len(r["gaps"]) for r in live),
            "findings": sum(len(r["staleBy"]) for r in live),
            "rows": rows}


# Which stage must not be older than which. A chain is a pipeline: research feeds the
# brief, the brief the PRD, the PRD the architecture, and so on. An upstream artifact
# DATED AFTER the thing built from it means the input moved and the output was never
# re-derived — the live defect `backfilled` deliberately does not cover, because
# `backfilled` describes true history (a chain retro-fitted after the fact) while this
# describes a contract that has quietly gone out of date.
_FEEDS = (("research", "brief"), ("brief", "prd"), ("prd", "arch"), ("spec", "prd"),
          ("arch", "epics"), ("code", "retro"))
# `("epics", "sprint")` deliberately excluded: both stages are the ticket tree's own breakdowns
# (`_merged_stages`), so the edge would compare a file with itself. The sprint stage still counts
# for layer presence and shelf life.
# `("prd", "gates")` deliberately excluded: a readiness report is a point-in-time snapshot
# of a check that ran once, not a living document meant to track the PRD's every touch --
# an administrative PRD bump does not mean the check needs re-running. `_SHELF_LIFE_DEFAULT`
# (90 days) already covers the real question, "has this gate gone stale on its own merits."

# A spec's `.memlog.md` gets a fresh `updated:` on every append -- routine corrections,
# validation passes, cross-reference fixes -- far more often than its PRD is touched. A
# same-day or next-day gap is that normal cadence, not "the input moved and the output was
# never re-derived". Below this many days, a feed pair does not count as stale; the same
# "always red, gets ignored" trap this module already suppresses for `behind-code`.
_FEEDS_GRACE_DAYS = 2
# The stages whose files are dated by what they say where they declare no date: the up ends of the feeds edges
# (`spec` is dated by `_spec_feeds_updated`). `code` is one: a station's `pyproject.toml` carries no date, and a
# citation rewrite re-commits it with no change to the code.
_CONTENT_DATED = frozenset(up for up, _ in _FEEDS) - {"spec"}


def _currency(slug: str, stages: dict, updated_at: dict, na: set, today,
              realized: bool = False, *, spec_feeds_updated: str | None = None) -> list[dict]:
    """Every way this chain's artifacts are out of date. Empty list when current.

    `spec_feeds_updated` is the Spec's date for the `spec→prd` edge (`_spec_feeds_updated`): "" when nothing dates
    the Spec, and None when the caller gives none, so the stage's own date stands.
    """
    from datetime import date
    out = []
    for up, down in _FEEDS:
        u, d = updated_at.get(up, ""), updated_at.get(down, "")
        if up == "spec" and down == "prd" and spec_feeds_updated is not None:
            u = spec_feeds_updated
        if u and d and u > d and up not in na and down not in na:
            try:
                uy, um, ud = (int(x) for x in u[:10].split("-"))
                dy, dm, dd = (int(x) for x in d[:10].split("-"))
                gap_days = (date(uy, um, ud) - date(dy, dm, dd)).days
            except ValueError:
                gap_days = _FEEDS_GRACE_DAYS + 1  # unparseable date: don't silently suppress
            if gap_days > _FEEDS_GRACE_DAYS:
                out.append({"kind": "feeds", "stage": up, "than": down, "at": u, "other": d})
    for st in FLEET_STAGES:
        life = _SHELF_LIFE.get(st, _SHELF_LIFE_DEFAULT)
        when = updated_at.get(st, "")
        if life is None or not when or st in na:
            continue
        try:
            y, m, dd = (int(x) for x in when.split("-"))
        except ValueError:
            continue
        days = (today - date(y, m, dd)).days
        if days > life:
            out.append({"kind": "shelf", "stage": st, "at": when, "days": days, "life": life})
    # The contract has fallen behind the implementation: a spec/PRD/architecture older than
    # the last change to the code it governs.
    #
    # SUPPRESSED once the Dream is `realized`. A shipped chain's code goes on moving —
    # bug fixes, follow-up reviews, dependency bumps — so this would pin warden and atlas
    # permanently red for behaving normally, and a board that is always red gets ignored.
    # The signal is aimed at chains still being built, where a contract falling behind the
    # code means the contract stopped being the thing that drives it. Stale-by-dependency
    # still applies to realized chains, because THAT compares two contracts and stays
    # meaningful after ship.
    code = updated_at.get("code", "")
    if not realized:
        for st in ("spec", "prd", "arch"):
            when = updated_at.get(st, "")
            if code and when and when < code and st not in na:
                out.append({"kind": "behind-code", "stage": st, "at": when, "other": code})
    return out


# ---- pitch roster (the deck family) ------------------------------------------

PITCH_TITLES = {"agentic-sdlc": "Agentic AI across the SDLC"}
# the 6-artifact family standard, per docs/how-to/presentation-deck.md
_PITCH_CHECK = ("prototype", "exec", "infographic", "marp", "standalone", "pptx")
# spec-design-sync-loop CAP-2 (Story 23.2): presentations/_design-systems/ is
# a library home (Modernist/Broadsheet/Nocturne, mirrored not authored), not
# a deck; llm-knowledge-bases/ is a local twin that does not follow the
# deck-family build pipeline either (its own README says so) -- scoring either
# against the 6-artifact standard would report a permanent, meaningless partial
# "deck". The infographic is the Infographic Deck with its standalone poster.
_NOT_A_DECK = frozenset({"_design-systems", "llm-knowledge-bases"})


def scan_pitch() -> list[dict]:
    cards: list[dict] = []
    for deck_dir in sorted((REPO_ROOT / "presentations").iterdir()):
        if not deck_dir.is_dir() or deck_dir.name in _NOT_A_DECK:
            continue
        slug = deck_dir.name
        proj, marp, pptx = deck_dir / "project", deck_dir / "src" / "marp", deck_dir / "src" / "pptx"
        names = [f.name for f in proj.glob("*.html")] if proj.is_dir() else []
        marp_md = list(marp.glob("*.md")) if marp.is_dir() else []
        pptx_files = list(pptx.glob("*.pptx")) if pptx.is_dir() else []
        have = {
            "prototype": any(n.endswith(".dc.html") and "Executive Summary" not in n
                             and "Infographic" not in n for n in names),
            "exec": any("Executive Summary" in n for n in names),
            "infographic": (any("Infographic Deck" in n for n in names)
                            and any("Infographic standalone" in n for n in names)),
            "marp": len(marp_md) >= 3,
            "standalone": bool(list(marp.glob("*standalone*.html"))) if marp.is_dir() else False,
            "pptx": len(pptx_files) >= 2,
        }
        dates = re.findall(r"(\d{4}-\d{2}-\d{2})", " ".join(f.name for f in pptx_files))
        title = PITCH_TITLES.get(slug) or "PyForge " + slug.removeprefix("pyforge-").capitalize()
        cards.append({"slug": slug, "title": title, "have": have,
                      "n": sum(have.values()), "of": len(_PITCH_CHECK),
                      "export": max(dates) if dates else "",
                      "path": f"presentations/{slug}"})
    full = sum(1 for c in cards if c["n"] == c["of"])
    print(f"[pitch] {len(cards)} decks scanned ({full} with the full family)")
    return cards
