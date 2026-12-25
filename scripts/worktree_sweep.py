#!/usr/bin/env python3
"""Repeatable worktree + branch hygiene sweep for this repo (operator tool).

Dry-run by default: classifies every registered git worktree and prints a
verdict per worktree. ``--execute`` applies the safe verdicts. The rule set is
the one settled in the 2026-09-05 shutdown sweep (memory:
`project_pixi_sweep_and_hygiene_2026-09-05.md`); the permanent home for this
logic is ``scripts/worktree_sweep.py`` (Phase 3 ruling 2026-10-03,
DW-HYGIENE-2026-09-05-1). ``marshal retire`` retires per-story branches; it
does not replace the sweeper.

Protected local branch prefixes (never deleted by ``--delete-merged-local-branches``):
``attempt-preserve/``, ``loop/``, ``recover/``, ``rescue/`` — aligned with
``docs/governance/guild-roster.json`` ``protected_refs`` branch entries. Tag
families ``preserve/``, ``archive/``, ``rescue/`` under ``refs/tags/`` are
server-side rules; this tool never deletes tags.

A story's status is read from its station's initiative in the ticket tree
(``pyforge.core.ticket_tree``) and judged through marshal's status table
(``pyforge.marshal.core.ticket_status``): "ledger-``done``" below means a status
the table counts as done, and "live" one it counts as not started, in flight,
built or blocked (marshal Story 139.18; the v6 ledger twins before). A station
whose tree cannot be read has no statuses, so its worktrees with unmerged commits or tracked edits (lock and
manifest churn aside) go to INSPECT.

Verdicts, in priority order (first match wins):

  KEEP        primary checkout, a loop home (``~/.bmad-loops/<station>``), a
              live agent lock, a worktree with a live process cwd inside it,
              or an unmerged story that is not ledger-``done``.
  STALE-LOCK  locked worktree whose lock names a dead pid or a pid whose start
              time no longer matches the lock (merged/unmerged evidence in the
              reason). Merged STALE-LOCK worktrees are removable on ``--execute``;
              unmerged ones downgrade to INSPECT until preserve exists (87.8).
  PRUNE       registered path no longer exists -> ``git worktree prune``.
  DELETE      clean tree AND HEAD is an ancestor of main; or unmerged commits
              whose story is ledger-``done`` AND the branch is on origin; or
              the only dirt is untracked files / lock+manifest churn on a
              merged branch; or a merged STALE-LOCK worktree after unlock.
  PRESERVE-THEN-DELETE
              unmerged commits (story done, branch NOT on origin) or tracked
              uncommitted edits on a done story: ``git format-patch main..HEAD``
              plus ``git diff`` are written under --preserve-dir, then the
              worktree is removed. The branch is never deleted.
  DELETE-WORKTREE-KEEP-BRANCH
              an ``attempt-preserve/*`` branch: the branch is policy-protected,
              the worktree is disposable once the branch is on origin.
  INSPECT     unmerged/dirty with no ledger key to decide against; non-empty
              orphan directories; unmerged STALE-LOCK.
  ORPHAN-DIR  unregistered directory under ``.claude/worktrees/``,
              ``.cursor/worktrees/``, or ``~/.cursor/worktrees/`` (never
              ``~/.bmad-loops/``). Empty -> DELETE on ``--execute``; non-empty
              -> INSPECT.

Never touched: branches (this tool removes WORKTREES only, unless
``--delete-merged-local-branches`` is given, which safe-deletes local branches
that are ancestors of main, excluding protected prefixes), ``loop/<station>``
heads, ``attempt-preserve/*``, and the loop-home remotes (``marshal-home``,
``mason-home``) beyond ``git remote prune``.

Usage:
  python scripts/worktree_sweep.py                 # dry run, text table
  python scripts/worktree_sweep.py --format json   # machine-readable
  python scripts/worktree_sweep.py --format json \\
      > _bmad-output/projects/pyforge-marshal/implementation-artifacts/worktree-verdicts-$(date +%F).json
      # the dated Tier-3 record of a sweep (bmad-drift classifies it `local:sweep-verdicts`)
  python scripts/worktree_sweep.py --execute       # apply DELETE / PRESERVE-THEN-DELETE / D-W-K-B
  python scripts/worktree_sweep.py --execute --delete-merged-local-branches --prune-home-remotes
  python scripts/worktree_sweep.py --remote              # dry run: verdict per origin branch
  python scripts/worktree_sweep.py --remote --execute    # delete DELETE verdicts on origin (manifest first)
  python scripts/worktree_sweep.py --retire branch/name  # explicit-name retirement (never patterns)
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from dataclasses import asdict, dataclass, field
from collections.abc import Callable
from datetime import datetime, timezone
from pathlib import Path
from typing import Protocol

REPO_ROOT = Path(__file__).resolve().parents[1]
_CORE_SRC = REPO_ROOT / "src" / "shared" / "packages" / "pyforge-core" / "src"
if str(_CORE_SRC) not in sys.path:
    sys.path.insert(0, str(_CORE_SRC))
# Marshal Story 139.18: marshal's status table (stdlib-only, as pyforge-core is), by path beside it.
_MARSHAL_SRC = REPO_ROOT / "src" / "shared" / "packages" / "pyforge-marshal" / "src"
if str(_MARSHAL_SRC) not in sys.path:
    sys.path.insert(1, str(_MARSHAL_SRC))
if str(REPO_ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(REPO_ROOT / "scripts"))

import _protected_refs_ruleset_lib as pr_rules
from pyforge.core import planning_store, preserve_refs, ticket_tree
from pyforge.core.flags import read_boolean
from pyforge.core.loop_home import loop_home_root
from pyforge.core.roster import STATIONS as ROSTER_STATIONS
from pyforge.marshal.core import ticket_status

PRESERVE_REFS_FLAG = "pyforge.marshal.preserve_refs"
# Marshal Story 61.1 (review 3): `main` by its full refname -- a stray tag `main` on a feature
# commit made that feature read as merged, its worktree swept and its branch deleted.
MAIN_REF = "refs/heads/main"
ORIGIN_MAIN_REF = preserve_refs.ORIGIN_MAIN
ROSTER_PATH = REPO_ROOT / "docs" / "governance" / "guild-roster.json"
PROTECTED_CODE_FLOOR = frozenset({"refs/heads/main", "refs/heads/loop/", "refs/tags/"})
RULESET_OPERATOR_ACT = (
    "Protected refs are not deleted from an agent session — hand the operator the branch "
    "to retire, and remove a loop home only after an explicit operator decision."
)
HOME = Path.home()
LOOP_HOMES_ROOT = loop_home_root()  # marshal Story 136.1: the one resolver
DEFAULT_PRESERVE_DIR = HOME / ".local" / "state" / "pyforge-marshal" / "worktree-preserve"
#: The roster's stations in name order, which is not the roster's own order. ``load_ledgers`` fills its maps in this
#: order, so ``ledger_status_for_branch`` names the holders of a shared key in it.
STATIONS = tuple(sorted(ROSTER_STATIONS))
PROTECTED_BRANCH_PREFIXES = ("attempt-preserve/", "loop/", "recover/", "rescue/")
#: Marshal Story 139.18: the statuses the table counts as done, and those whose unmerged work may be the live attempt
#: (not started, in flight, built and awaiting landing, or blocked); a dropped story's is neither.
DONE_STATUSES = ticket_status.spellings_where(lambda r: r.count is ticket_status.Count.DONE)
LIVE_STATUSES = ticket_status.spellings_where(
    lambda r: r.count
    in (
        ticket_status.Count.NOT_STARTED,
        ticket_status.Count.IN_FLIGHT,
        ticket_status.Count.BUILT,
        ticket_status.Count.BLOCKED,
    )
)
CHURN_FILES = ("pixi.lock", "pyproject.toml", "pixi.toml")

# Claude Code agent worktree lock: `claude agent agent-<id> (pid N start T)`
_AGENT_LOCK_RE = re.compile(
    r"^claude agent agent-[^(]+ \(pid (\d+) start (\d+)\)$"
)

# Injected in tests: pid -> starttime from /proc (None = process absent)
ProcessStartLookup = Callable[[int], int | None]


def _default_process_start(pid: int) -> int | None:
    stat_path = Path(f"/proc/{pid}/stat")
    if not stat_path.is_file():
        return None
    try:
        # Field 22 (1-based) is starttime after the comm field in parentheses.
        parts = stat_path.read_text(encoding="utf-8").split()
        return int(parts[21])
    except (OSError, IndexError, ValueError):
        return None


def _git(*args: str, cwd: Path | None = None) -> tuple[str, int]:
    r = subprocess.run(["git", *args], capture_output=True, text=True, cwd=str(cwd or REPO_ROOT))
    return r.stdout.strip(), r.returncode


@dataclass
class Worktree:
    path: str
    branch: str
    category: str
    exists: bool = True
    prunable: bool = False
    locked: bool = False
    lock_reason: str = ""
    dirty_files: list[str] = field(default_factory=list)
    merged: bool | None = None
    unmerged_commits: int = 0
    unmerged_subjects: list[str] = field(default_factory=list)
    live_cwd: bool = False
    station: str | None = None
    story_key: str | None = None
    ledger_status: str = "n/a"
    branch_on_origin: bool = False
    last_commit: str = ""
    verdict: str = ""
    reason: str = ""


@dataclass
class OrphanDir:
    path: str
    empty: bool
    verdict: str = ""
    reason: str = ""


@dataclass
class EngineScratchRow:
    refname: str
    commit: str
    verdict: str
    reason: str = ""


@dataclass
class PreserveToTagOutcome:
    refname: str
    pushed: bool
    debt: str = ""


def _flags_path() -> Path:
    return REPO_ROOT / "src/platform/config/flags.json"


def preserve_refs_flag_on() -> bool:
    return read_boolean(PRESERVE_REFS_FLAG, default=False, flags_path=_flags_path())


def _feed_story_key(story_key: str | None) -> str | None:
    if not story_key:
        return None
    m = re.match(r"^(\d+)-(\d+)([a-z])?$", story_key)
    if m:
        suffix = m.group(3) or ""
        return f"{m.group(1)}.{m.group(2)}{suffix}"
    return story_key


def _project_slug(station: str | None) -> str | None:
    return f"pyforge-{station}" if station else None


# ---------------------------------------------------------------- discovery
def list_worktrees() -> list[Worktree]:
    out, _ = _git("worktree", "list", "--porcelain")
    items: list[Worktree] = []
    for block in [b for b in out.split("\n\n") if b.strip()]:
        d: dict[str, str | bool] = {}
        lock_reason = ""
        for line in block.splitlines():
            if line.startswith("locked "):
                d["locked"] = True
                lock_reason = line[len("locked ") :]
                continue
            k, _, v = line.partition(" ")
            d[k] = v if v else True
        path = str(d.get("worktree", ""))
        branch = str(d.get("branch", "(detached)")).replace("refs/heads/", "")
        items.append(
            Worktree(
                path=path,
                branch=branch,
                category=categorize(path),
                exists=os.path.isdir(path),
                prunable="prunable" in d,
                locked="locked" in d,
                lock_reason=lock_reason,
            )
        )
    return items


def categorize(path: str) -> str:
    p = Path(path)
    if p == REPO_ROOT:
        return "primary"
    if str(p).startswith(str(LOOP_HOMES_ROOT) + "/"):
        rel = str(p)[len(str(LOOP_HOMES_ROOT)) + 1 :]
        if "/" not in rel:
            return "loop-home"
        return "loop-run-worktree" if "/.bmad-loop/runs/" in str(p) else "loop-home-other"
    if "/.claude/worktrees/.retired-worktrees" in path:
        return "claude-retired"
    if "/.claude/worktrees/" in path:
        return "claude-worktrees"
    if "/.cursor/worktrees/" in path:
        return "cursor-worktrees"
    if "/.worktrees/" in path:
        return "dispatch"
    if "/local-recipes-wt-" in path:
        return "sibling"
    return "other"


def live_cwds() -> list[str]:
    cwds: set[str] = set()
    for proc in glob.glob("/proc/[0-9]*"):
        try:
            cwds.add(os.readlink(f"{proc}/cwd"))
        except OSError:
            continue
    return sorted(cwds)


class Ledgers(dict[str, dict[str, str]]):
    """``load_ledgers``' maps by station; ``unreadable`` names each station whose ticket list or tree it could not
    read."""

    def __init__(self) -> None:
        super().__init__()
        self.unreadable: list[str] = []


def load_ledgers() -> Ledgers:
    """Each station's story statuses keyed ``<epic>-<entry>``, read from its initiative in the ticket tree (marshal
    Story 139.18; the v6 ledger twins before -- the name stays, as the verdicts' wording does). A station whose
    initiative folder or ticket list (``tickets/tickets.toml``) the checkout lacks, or whose tree cannot be read, has no
    map; it is named on stderr and in ``unreadable``. Without its list a station would read as holding no key (doctor
    bug 89.6)."""
    ledgers = Ledgers()
    for station in STATIONS:
        ticket_list = planning_store.initiative_dir(REPO_ROOT, station) / "tickets" / "tickets.toml"
        try:
            if not ticket_list.is_file():
                raise ticket_tree.TicketTreeError(f"no ticket list at {ticket_list}")
            rows = ticket_tree.read_statuses(REPO_ROOT, station)
        except (ticket_tree.TicketTreeError, OSError) as exc:
            print(f"worktree_sweep: {station}: could not read its ticket tree ({exc})", file=sys.stderr)
            ledgers.unreadable.append(station)
            continue
        ledgers[station] = {row.ref.replace(".", "-", 1): row.status for row in rows}
    return ledgers


def origin_heads() -> set[str]:
    out, rc = _git("ls-remote", "--heads", "origin")
    if rc != 0:
        return set()
    return {line.split()[1].removeprefix("refs/heads/") for line in out.splitlines() if line.strip()}


def parse_agent_lock(lock_reason: str) -> tuple[int, int] | None:
    m = _AGENT_LOCK_RE.match(lock_reason.strip())
    if not m:
        return None
    return int(m.group(1)), int(m.group(2))


def lock_is_live(lock_reason: str, lookup: ProcessStartLookup) -> bool | None:
    """True = live lock, False = stale, None = not an agent lock (caller decides)."""
    parsed = parse_agent_lock(lock_reason)
    if parsed is None:
        return None
    pid, recorded_start = parsed
    live_start = lookup(pid)
    if live_start is None:
        return False
    return live_start == recorded_start


def stale_lock_reason(lock_reason: str, lookup: ProcessStartLookup) -> str:
    parsed = parse_agent_lock(lock_reason)
    if parsed is None:
        return "locked (non-agent lock; treated as live)"
    pid, recorded_start = parsed
    live_start = lookup(pid)
    if live_start is None:
        return f"agent lock pid {pid} is not running"
    return f"agent lock pid {pid} start time {live_start} != recorded {recorded_start}"


def orphan_scan_roots() -> list[Path]:
    return [
        REPO_ROOT / ".claude" / "worktrees",
        REPO_ROOT / ".cursor" / "worktrees",
        HOME / ".cursor" / "worktrees",
    ]


def list_orphan_dirs(registered_paths: set[str]) -> list[OrphanDir]:
    orphans: list[OrphanDir] = []
    seen: set[str] = set()
    for root in orphan_scan_roots():
        if not root.is_dir():
            continue
        if str(root).startswith(str(LOOP_HOMES_ROOT)):
            continue
        try:
            children = list(root.iterdir())
        except OSError:
            continue
        for child in sorted(children):
            if not child.is_dir():
                continue
            path = str(child.resolve())
            if path in registered_paths or path in seen:
                continue
            seen.add(path)
            try:
                empty = not any(child.iterdir())
            except OSError:
                empty = False
            orphans.append(OrphanDir(path=path, empty=empty))
    return orphans


def verdict_for_orphan(od: OrphanDir) -> tuple[str, str]:
    if od.empty:
        return "ORPHAN-DIR", "empty unregistered worktree directory"
    return "INSPECT", "non-empty unregistered worktree directory"


# ---------------------------------------------------------------- mapping
def station_of(path: str, branch: str) -> str | None:
    m = (
        re.match(re.escape(str(LOOP_HOMES_ROOT)) + r"/pyforge-([a-z]+)/", path)
        or re.match(r"(%s)/" % "|".join(STATIONS), branch)
        or re.match(r"dispatch/pyforge-([a-z]+)/", branch)
        or re.search(r"-(%s)-\d+-\d+" % "|".join(STATIONS), branch)
    )
    return m.group(1) if m else None


def story_key_of(branch: str) -> str | None:
    seg = branch.split("/")[-1]
    m = re.search(r"-(%s)-(\d+)-(\d+)" % "|".join(STATIONS), seg)
    if m:
        return f"{m.group(2)}-{m.group(3)}"
    m = re.match(r"(?:story-)?([a-z]?\d+)[-.](\d+)[a-z]?(?:-|$)", seg)
    return f"{m.group(1)}-{m.group(2)}" if m else None


# ---------------------------------------------------------------- verdict
def verdict_for(wt: Worktree, *, lookup: ProcessStartLookup = _default_process_start) -> tuple[str, str]:
    """Pure rule engine over an already-gathered Worktree."""
    if wt.category in ("primary", "loop-home"):
        return "KEEP", f"{wt.category}: never swept"
    if wt.prunable or not wt.exists:
        return "PRUNE", "registered path no longer exists"
    if wt.locked:
        live = lock_is_live(wt.lock_reason, lookup)
        if live is None or live:
            return "KEEP", "worktree is locked"
        merged_ev = "merged" if wt.merged else "unmerged"
        detail = stale_lock_reason(wt.lock_reason, lookup)
        suffix = "eligible for removal" if wt.merged else "INSPECT until preserve exists (87.8)"
        return "STALE-LOCK", f"{detail}; {merged_ev} ({suffix})"
    if wt.live_cwd:
        return "KEEP", "a live process has its cwd inside this worktree"
    dirty = wt.dirty_files
    unmerged = wt.unmerged_commits
    done = wt.ledger_status in DONE_STATUSES
    if wt.branch.startswith("attempt-preserve/"):
        if wt.branch_on_origin:
            return "DELETE-WORKTREE-KEEP-BRANCH", "attempt-preserve branch is policy-protected and already on origin; the worktree is disposable"
        return "KEEP", "attempt-preserve branch not yet on origin; push it before dropping the worktree"
    if not dirty and not unmerged and wt.merged:
        return "DELETE", "clean tree, HEAD is an ancestor of main"
    if unmerged and done and wt.branch_on_origin:
        return "DELETE", "story is ledger-done on main by another path and the branch is on origin, so the commits stay reachable"
    if unmerged and done:
        return "PRESERVE-THEN-DELETE", "story is ledger-done on main by another path; export main..HEAD as patches first"
    if unmerged and wt.ledger_status in LIVE_STATUSES:
        return "KEEP", f"story is {wt.ledger_status}: this may be the live attempt"
    if unmerged:
        return "INSPECT", "unmerged commits with no ledger key to decide against"
    if dirty and all(f.startswith("??") for f in dirty):
        return "DELETE", "only untracked scratch on a merged branch"
    if dirty and all(any(c in f for c in CHURN_FILES) for f in dirty):
        return "DELETE", "only lock/manifest churn on a merged branch"
    if dirty and done:
        return "PRESERVE-THEN-DELETE", "tracked edits on a merged branch of a done story; save the diff first"
    return "INSPECT", "tracked edits whose story is not done or has no ledger key"


def effective_execute_verdict(wt: Worktree) -> str:
    """Map display verdicts to removal actions."""
    if wt.verdict == "STALE-LOCK" and wt.merged:
        return "DELETE"
    return wt.verdict


def gather(wt: Worktree, cwds: list[str], ledgers: dict, heads: set[str]) -> Worktree:
    if wt.category in ("primary", "loop-home") or not wt.exists or wt.prunable:
        return wt
    p = Path(wt.path)
    wt.live_cwd = any(c == wt.path or c.startswith(wt.path.rstrip("/") + "/") for c in cwds)
    st, _ = _git("status", "--porcelain", "--untracked-files=normal", cwd=p)
    wt.dirty_files = [line for line in st.splitlines() if line.strip()]
    _, rc = _git("merge-base", "--is-ancestor", "HEAD", MAIN_REF, cwd=p)
    wt.merged = rc == 0
    cnt, _ = _git("rev-list", "--count", f"{MAIN_REF}..HEAD", cwd=p)
    wt.unmerged_commits = int(cnt or 0)
    if wt.unmerged_commits:
        subj, _ = _git("log", "--format=%s", f"{MAIN_REF}..HEAD", cwd=p)
        wt.unmerged_subjects = subj.splitlines()[:3]
    wt.last_commit, _ = _git("log", "-1", "--format=%ad", "--date=short", cwd=p)
    wt.station = station_of(wt.path, wt.branch)
    wt.story_key = story_key_of(wt.branch)
    if wt.station and wt.story_key:
        wt.ledger_status = ledgers.get(wt.station, {}).get(wt.story_key, "not-in-ledger")
    wt.branch_on_origin = wt.branch in heads
    return wt


def unlock_worktree(path: str) -> bool:
    _, rc = _git("worktree", "unlock", path)
    return rc == 0


# ---------------------------------------------------------------- patch-id branch check (ancestor fallback only)
def branch_merged_by_patch_id(branch: str) -> bool:
    branch_ref = f"refs/heads/{branch}"
    ancestry, rc = _git("merge-base", "--is-ancestor", branch_ref, MAIN_REF)
    if rc == 0:
        return True
    if rc != 1:
        return False
    merge_base, rc = _git("merge-base", branch_ref, MAIN_REF)
    if rc != 0 or not merge_base:
        return False
    tree, rc = _git("rev-parse", f"{branch_ref}^{{tree}}")
    if rc != 0:
        return False
    base_tree, rc = _git("rev-parse", f"{merge_base}^{{tree}}")
    if rc != 0:
        return False
    if tree == base_tree:
        return True
    r = subprocess.run(
        [
            "git",
            "-c",
            "user.name=worktree-sweep",
            "-c",
            "user.email=worktree-sweep@localhost",
            "-c",
            "commit.gpgsign=false",
            "commit-tree",
            tree,
            "-p",
            merge_base,
            "-m",
            "worktree-sweep patch-id check",
        ],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
    )
    commit_tree = r.stdout.strip()
    if r.returncode != 0 or not commit_tree:
        return False
    cherry, rc = _git("cherry", MAIN_REF, commit_tree)
    if rc != 0:
        return False
    for line in cherry.splitlines():
        if line.startswith("- "):
            return True
    return False


# ---------------------------------------------------------------- actions
def preserve(wt: Worktree, preserve_dir: Path) -> Path:
    slug = re.sub(r"[^A-Za-z0-9._-]+", "_", wt.branch)
    dest = preserve_dir / slug
    dest.mkdir(parents=True, exist_ok=True)
    p = Path(wt.path)
    if wt.unmerged_commits:
        subprocess.run(["git", "format-patch", "-o", str(dest), f"{MAIN_REF}..HEAD"], capture_output=True, text=True, cwd=str(p))
    diff, _ = _git("diff", cwd=p)
    if diff:
        (dest / "uncommitted.diff").write_text(diff + "\n", encoding="utf-8")
    untracked, _ = _git("ls-files", "--others", "--exclude-standard", cwd=p)
    if untracked:
        (dest / "untracked-files.txt").write_text(untracked + "\n", encoding="utf-8")
    (dest / "origin.json").write_text(json.dumps(asdict(wt), indent=1), encoding="utf-8")
    return dest


def preserve_worktree_as_tag(wt: Worktree) -> PreserveToTagOutcome:
    """Write a local ``sweep`` preserve tag (and try push) before worktree removal."""
    p = Path(wt.path)
    commit: str | None = None
    try:
        commit = preserve_refs.snapshot_worktree_commit(p)
    except preserve_refs.PreserveGitError:
        commit = None
    if commit is None:
        head, rc = _git("rev-parse", "HEAD", cwd=p)
        if rc != 0:
            raise preserve_refs.PreserveGitError(f"cannot read HEAD in {wt.path}")
        commit = head
    project = _project_slug(wt.station)
    story = _feed_story_key(wt.story_key)
    refname = preserve_refs.render_preserve_ref(
        commit_sha=commit,
        producer="sweep",
        project_slug=project,
        story_key=story,
    )
    source = preserve_refs.normalize_ref(wt.branch)
    trailers = preserve_refs.PreserveTrailers(
        producer="sweep",
        provenance="machine",
        reason=wt.reason or "worktree-sweep PRESERVE-THEN-DELETE",
        source=source,
        run="",
        journal="",
        commit=commit,
    )
    tagged = preserve_refs.tag_preserve(REPO_ROOT, refname=refname, commit=commit, trailers=trailers)
    pushed = False
    debt = ""
    purge_path = preserve_refs.default_purge_list_path(REPO_ROOT)
    try:
        push_result = preserve_refs.push_preserve_ref(REPO_ROOT, tagged.refname, purge_list_path=purge_path)
        pushed = push_result.pushed
        if not pushed:
            debt = "; ".join(f.message for f in push_result.findings) or "content gate refused push"
    except preserve_refs.PreserveGitError as exc:
        debt = str(exc)
    return PreserveToTagOutcome(refname=tagged.refname, pushed=pushed, debt=debt)


def _iter_engine_scratch_refs() -> list[tuple[str, str]]:
    fmt = "%(refname)\x1f%(objectname)"
    out, rc = _git(
        "for-each-ref",
        f"--format={fmt}",
        f"refs/heads/{preserve_refs.ATTEMPT_PRESERVE_BRANCH_PREFIX}",
        preserve_refs.ATTEMPT_PRESERVE_DIRTY_PREFIX,
    )
    if rc != 0:
        return []
    refs: list[tuple[str, str]] = []
    for line in out.splitlines():
        if "\x1f" not in line:
            continue
        refname, commit = line.split("\x1f", 1)
        refname, commit = refname.strip(), commit.strip()
        if refname and commit:
            refs.append((refname, commit))
    return sorted(refs)


def _engine_scratch_promoted(refname: str, commit: str) -> bool:
    want = preserve_refs.normalize_ref(refname)
    short = preserve_refs.short_ref_name(want)
    for rec in preserve_refs.list_preserves(REPO_ROOT):
        src = rec.trailers.source
        if src not in (want, short, refname, preserve_refs.short_ref_name(refname)):
            continue
        _, rc = _git("merge-base", "--is-ancestor", commit, rec.object_sha)
        if rc == 0:
            return True
    return False


def verdict_for_engine_scratch(refname: str, commit: str) -> tuple[str, str]:
    if not preserve_refs_flag_on():
        return "KEEP", "engine scratch (flag off)"
    try:
        promoted = _engine_scratch_promoted(refname, commit)
    except preserve_refs.PreserveRefError as exc:
        # Story 87.20 (review N3): an unreadable preserve tag proves nothing, so the scratch stays.
        return "KEEP", f"cannot read the preserve tags: {exc}"
    if promoted:
        return "DELETE", "promoted engine scratch"
    return "KEEP", "unpromoted scratch"


def classify_engine_scratch_refs() -> list[EngineScratchRow]:
    rows: list[EngineScratchRow] = []
    for refname, commit in _iter_engine_scratch_refs():
        verdict, reason = verdict_for_engine_scratch(refname, commit)
        rows.append(EngineScratchRow(refname=refname, commit=commit, verdict=verdict, reason=reason))
    return rows


def _delete_local_ref(refname: str) -> bool:
    if refname.startswith("refs/heads/"):
        _, rc = _git("branch", "-D", refname.removeprefix("refs/heads/"))
        return rc == 0
    _, rc = _git("update-ref", "-d", refname)
    return rc == 0


def retire_promoted_engine_scratch(*, apply: bool) -> tuple[list[EngineScratchRow], list[str]]:
    rows = classify_engine_scratch_refs()
    retired: list[str] = []
    for row in rows:
        if row.verdict != "DELETE" or not apply:
            continue
        if _delete_local_ref(row.refname):
            retired.append(row.refname)
    return rows, retired


def _local_ref_is_tag(name: str) -> bool:
    _, rc = _git("rev-parse", "--verify", "--quiet", f"refs/tags/{name}^{{}}")
    return rc == 0


def remove_worktree(wt: Worktree, *, unlock_first: bool = False) -> bool:
    """Re-check the verdict-relevant facts immediately before removal."""
    p = Path(wt.path)
    if not p.is_dir():
        return False
    if unlock_first and wt.locked and not unlock_worktree(wt.path):
        return False
    st, _ = _git("status", "--porcelain", "--untracked-files=normal", cwd=p)
    exec_v = effective_execute_verdict(wt)
    if exec_v == "DELETE" and not wt.dirty_files and st.strip():
        return False  # became dirty since classification
    _, rc = _git("worktree", "remove", "--force", wt.path)
    if rc != 0:
        subprocess.run(["chmod", "-R", "u+w", wt.path], capture_output=True)
        _, rc = _git("worktree", "remove", "--force", wt.path)
    return rc == 0 and not p.exists()


def remove_orphan_dir(od: OrphanDir) -> bool:
    p = Path(od.path)
    if not p.is_dir():
        return False
    try:
        if any(p.iterdir()):
            return False
    except OSError:
        return False
    try:
        shutil.rmtree(p)
    except OSError:
        return False
    return not p.exists()


def delete_merged_local_branches(
    *, apply: bool = True, reasons: dict[str, str] | None = None
) -> tuple[int, list[str], list[str]]:
    """Safe-delete local branches merged into main; ``reasons`` (when given) gets why each kept one stays (Story 87.22)."""
    reasons = reasons if reasons is not None else {}
    out, _ = _git("branch", "--merged", MAIN_REF, "--format=%(refname:lstrip=2) %(worktreepath)")
    deleted, kept, patch_equivalent = 0, [], []
    flag_on = preserve_refs_flag_on()
    for line in out.splitlines():
        name, _, wtpath = line.partition(" ")
        if name == "main" or wtpath.strip() or name.startswith(PROTECTED_BRANCH_PREFIXES):
            continue
        if _local_ref_is_tag(name):
            continue
        _, rc = _git("merge-base", "--is-ancestor", f"refs/heads/{name}", MAIN_REF)
        if rc != 0:
            if branch_merged_by_patch_id(name):
                patch_equivalent.append(name)
            else:
                kept.append(name)
                reasons[name] = "not an ancestor of refs/heads/main when re-checked"
            continue
        if apply:
            if flag_on:
                tip, tip_rc = _git("rev-parse", f"refs/heads/{name}")
                if tip_rc == 0 and deletion_would_orphan_commits(tip):
                    archive_ref, err = ensure_local_archive_twin(name, tip)
                    if not archive_ref and err:
                        kept.append(name)
                        reasons[name] = err
                        continue
            _, rc = _git("branch", "-D", name)
            deleted += 1 if rc == 0 else 0
    return deleted, kept, patch_equivalent


# ---------------------------------------------------------------- remote + retire (Story 87.1)
class PrStateReader(Protocol):
    def __call__(self, branch: str) -> dict[str, str] | None:
        """Return PR facts for ``branch`` (keys: state, head) or None if no PR."""


@dataclass
class RemoteBranchRow:
    branch: str
    sha: str
    verdict: str
    reason: str
    archive_tag: str = ""


@dataclass
class SweepFinding:
    branch: str
    code: str
    message: str


def ref_matches_prefix(refname: str, prefix: str) -> bool:
    if refname == prefix:
        return True
    if prefix.endswith("/") and refname.startswith(prefix):
        return True
    if not prefix.endswith("/") and refname.startswith(prefix + "/"):
        return True
    return False


def ref_matches_any_prefix(refname: str, prefixes: frozenset[str] | set[str]) -> bool:
    return any(ref_matches_prefix(refname, p) for p in prefixes)


def branch_head_refname(branch: str) -> str:
    branch = branch.strip()
    if branch.startswith("refs/heads/"):
        return branch
    return f"refs/heads/{branch}"


def load_roster() -> dict:
    try:
        return json.loads(ROSTER_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}


def roster_deletion_protected_prefixes(roster: dict | None = None) -> frozenset[str]:
    roster = roster if roster is not None else load_roster()
    entries = roster.get("protected_refs")
    if not isinstance(entries, list):
        return frozenset()
    out: set[str] = set()
    for entry in entries:
        if not isinstance(entry, dict):
            continue
        refname = entry.get("refname")
        rules = entry.get("rules")
        if not isinstance(refname, str) or not isinstance(rules, list):
            continue
        if "deletion" in rules and refname.startswith("refs/heads/"):
            out.add(refname)
    return frozenset(out)


def effective_protected_prefixes(roster: dict | None = None) -> frozenset[str]:
    return PROTECTED_CODE_FLOOR | roster_deletion_protected_prefixes(roster)


def is_protected_branch_name(branch: str, *, protected_prefixes: frozenset[str] | None = None) -> bool:
    prefixes = protected_prefixes if protected_prefixes is not None else effective_protected_prefixes()
    head = branch_head_refname(branch)
    if ref_matches_any_prefix(head, prefixes):
        return True
    if branch == "main" or branch.startswith("loop/"):
        return True
    if branch.startswith(PROTECTED_BRANCH_PREFIXES):
        return True
    return False


def ruleset_deletion_refusal(branch: str, roster: dict | None = None) -> tuple[str, str] | None:
    """If GitHub ruleset forbids deleting this branch, return (ruleset_name, operator_act)."""
    roster = roster if roster is not None else load_roster()
    head = branch_head_refname(branch)
    for entry in roster.get("protected_refs", []):
        if not isinstance(entry, dict):
            continue
        refname = entry.get("refname")
        if not isinstance(refname, str) or not refname.startswith("refs/heads/"):
            continue
        if not ref_matches_prefix(head, refname):
            continue
        rules = pr_rules.expected_rules_for_entry(entry)
        if "deletion" not in rules:
            continue
        name = pr_rules._ruleset_name_for_branch_rules(rules)
        return name, RULESET_OPERATOR_ACT
    return None


def branches_in_worktrees() -> set[str]:
    branches: set[str] = set()
    for wt in list_worktrees():
        b = wt.branch
        if b and b != "(detached)":
            branches.add(b)
    return branches


def _dispatch_run_terminal_kinds() -> frozenset[str]:
    return frozenset(
        {
            "dispatch-finalize",
            "dispatch-land",
            "dispatch-blocked",
        }
    )


def live_dispatch_branches() -> set[str]:
    """Branches belonging to a dispatch run whose journal has no terminal finalize/land."""
    live: set[str] = set()
    terminal = _dispatch_run_terminal_kinds()
    # Marshal Story 139.18: each station's dispatch runs, where pyforge.core.planning_store says its Tier-3 folder is.
    journals = [
        journal
        for station in STATIONS
        for journal in sorted((planning_store.execution_dir(REPO_ROOT, station) / "dispatch-runs").glob("*/journal.jsonl"))
    ]
    for path in journals:
        try:
            lines = [ln for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
        except OSError:
            continue
        if not lines:
            continue
        run_live = True
        branch: str | None = None
        for line in lines:
            try:
                entry = json.loads(line)
            except json.JSONDecodeError:
                continue
            kind = entry.get("kind", "")
            if kind in terminal:
                payload = entry.get("payload") or {}
                if kind == "dispatch-finalize" and payload.get("ok") is True:
                    run_live = False
                if kind == "dispatch-land" and payload.get("verdict") in ("landed", "already_landed"):
                    run_live = False
                if kind == "dispatch-blocked":
                    run_live = False
            if kind == "dispatch-launch":
                payload = entry.get("payload") or {}
                branch = payload.get("worktree_branch") or payload.get("branch")
        if run_live and branch:
            live.add(str(branch).removeprefix("refs/heads/"))
    return live


def flat_ledger() -> dict[str, str]:
    merged: dict[str, str] = {}
    for keys in load_ledgers().values():
        merged.update(keys)
    return merged


def ledger_status_for_branch(branch: str, ledgers: dict[str, dict[str, str]]) -> str:
    """The status of the Story key a branch name carries.

    A branch that names its station reads that station's status. Two stations can number a Story alike, so a branch
    that names none is answered by every station that holds the key (doctor bug 89.4). A station in
    ``ledgers.unreadable`` may hold it too. The result is a holder's status where one holder is not done and there is
    no other, or where every holder is done and no station is unreadable. Otherwise it is each holder with its status,
    or ``not-in-ledger`` where no station read holds the key, followed by each unreadable station. None of those is a
    done status, so ``verdict_for_remote_branch`` reads INSPECT for a closed pull request and its reason says who holds
    what.
    """
    story = story_key_of(branch)
    if not story:
        return "not-in-ledger"
    station = station_of("", branch)
    if station:
        return ledgers.get(station, {}).get(story, "not-in-ledger")
    holders = {name: keys[story] for name, keys in ledgers.items() if story in keys}
    unreadable = getattr(ledgers, "unreadable", [])
    done = all(status in DONE_STATUSES for status in holders.values())
    if holders and ((done and not unreadable) or (not done and len(holders) == 1)):
        return next(iter(holders.values()))
    named = [f"{status} at {name}" for name, status in holders.items()] or ["not-in-ledger"]
    return ", ".join([*named, *(f"unreadable at {name}" for name in unreadable)])


GITHUB_REPO = "rxm7706/local-recipes"
#: The most pull requests one ``gh pr list`` call asks for.
PR_LIST_LIMIT = 5000


class PrStates(dict[str, dict[str, str]]):
    """``load_pr_states_from_github``'s facts by head branch.

    ``incomplete`` says why an open pull request may be missing from them: the list reached ``PR_LIST_LIMIT``, or it
    could not be read. It is empty for a list read whole (doctor bug 89.6).
    """

    def __init__(self) -> None:
        super().__init__()
        self.incomplete = ""


def _unread_pr_list(how: str) -> str:
    return f"the pull request list could not be read from gh ({how}), so an open pull request may be missing from it: check gh"


def load_pr_states_from_github(*, timeout: int = 120) -> PrStates:
    """Head branch name -> ``{state, head}`` (operator tool; tests inject instead).

    A merged or closed pull request from a fork is not counted, and a branch with no other has no entry. A branch reads
    ``open`` when any of its pull requests is open, and otherwise the state of the counted one with the highest number,
    which is the one opened last, whatever order the list comes in (doctor bug 89.6). ``updatedAt`` would not do, since
    a later change to an old pull request moves it. Where ``gh`` cannot be run, times out, exits non-zero or does not
    answer with a JSON list, the result holds no branch and its ``incomplete`` says so.
    """
    by_head = PrStates()
    try:
        result = subprocess.run(
            [
                "gh",
                "pr",
                "list",
                "--repo",
                GITHUB_REPO,
                "--state",
                "all",
                "--limit",
                str(PR_LIST_LIMIT),
                "--json",
                "headRefName,state,number,isCrossRepository",
            ],
            cwd=str(REPO_ROOT),
            capture_output=True,
            text=True,
            timeout=timeout,
            check=True,
        )
        payload = json.loads(result.stdout)
    except (subprocess.SubprocessError, json.JSONDecodeError, OSError) as exc:
        by_head.incomplete = _unread_pr_list(type(exc).__name__)
        return by_head
    if not isinstance(payload, list):
        by_head.incomplete = _unread_pr_list("the answer is not a list")
        return by_head
    if len(payload) >= PR_LIST_LIMIT:
        by_head.incomplete = (
            f"the pull request list reached its limit of {PR_LIST_LIMIT}, so an open pull request may be missing from it"
        )
    ranks: dict[str, tuple[bool, int]] = {}
    for entry in payload:
        if not isinstance(entry, dict):
            continue
        head = entry.get("headRefName")
        state_raw = entry.get("state")
        if not isinstance(head, str) or not head or not isinstance(state_raw, str):
            continue
        normalized = state_raw.lower()
        if normalized not in ("open", "merged", "closed"):
            normalized = "closed"
        if normalized != "open" and entry.get("isCrossRepository"):
            continue  # a fork's branch of the same name: its commits are not the ones here
        number = entry.get("number")
        rank = (normalized == "open", number if isinstance(number, int) else 0)
        if head not in ranks or rank > ranks[head]:
            ranks[head] = rank
            by_head[head] = {"state": normalized, "head": head}
    return by_head


def default_pr_reader() -> PrStateReader:
    def _read(branch: str) -> dict[str, str] | None:
        return None

    return _read


def github_pr_reader(states: dict[str, dict[str, str]] | None = None) -> PrStateReader:
    cached = states if states is not None else load_pr_states_from_github()
    incomplete = getattr(cached, "incomplete", "")

    def _read(branch: str) -> dict[str, str] | None:
        facts = cached.get(branch)
        if incomplete and (facts is None or facts["state"] != "open"):
            return {"state": "unknown", "head": branch, "incomplete": incomplete}
        return facts

    return _read


def tip_is_ancestor_of_origin_main(tip_sha: str) -> bool:
    _, rc = _git("merge-base", "--is-ancestor", tip_sha, ORIGIN_MAIN_REF)
    return rc == 0


def commit_reachable_from_preserve_or_archive_tag(tip_sha: str) -> bool:
    out, rc = _git(
        "for-each-ref",
        "--contains",
        tip_sha,
        "--format=%(refname)",
        preserve_refs.PRESERVE_REF_PREFIX,
        preserve_refs.ARCHIVE_REF_PREFIX,
    )
    return rc == 0 and bool(out.strip())


def deletion_would_orphan_commits(tip_sha: str) -> bool:
    if tip_is_ancestor_of_origin_main(tip_sha):
        return False
    if commit_reachable_from_preserve_or_archive_tag(tip_sha):
        return False
    return True


def remote_branch_map() -> dict[str, str]:
    out, rc = _git("ls-remote", "--heads", "origin")
    if rc != 0:
        return {}
    mapping: dict[str, str] = {}
    for line in out.splitlines():
        if not line.strip():
            continue
        try:
            sha, ref = line.split(maxsplit=1)
        except ValueError:
            continue
        mapping[ref.removeprefix("refs/heads/")] = sha
    return mapping


def verdict_for_remote_branch(
    branch: str,
    sha: str,
    *,
    pr_reader: PrStateReader,
    checked_out: set[str],
    dispatch_live: set[str],
    ledgers: dict[str, dict[str, str]],
    protected_prefixes: frozenset[str],
) -> tuple[str, str]:
    if branch == "main":
        return "KEEP", "main is never deleted"
    if is_protected_branch_name(branch, protected_prefixes=protected_prefixes):
        return "KEEP", "protected prefix or code floor"
    if branch in checked_out:
        return "KEEP", "branch checked out in a worktree"
    if branch in dispatch_live:
        return "KEEP", "live dispatch run branch"
    pr = pr_reader(branch)
    if pr and pr.get("state") == "open":
        return "KEEP", "open pull request head"
    if pr and pr.get("incomplete"):
        return "INSPECT", pr["incomplete"]
    if tip_is_ancestor_of_origin_main(sha):
        return "DELETE", "tip is an ancestor of origin/main"
    if pr and pr.get("state") == "merged":
        return "DELETE", "pull request merged"
    if pr and pr.get("state") == "closed":
        status = ledger_status_for_branch(branch, ledgers)
        if status in DONE_STATUSES:
            return "DELETE", "pull request closed and ledger story is done"
        return "INSPECT", f"pull request closed but story is {status}"
    return "INSPECT", "unmerged with no open PR and no ledger decision"


def classify_remote_branches(
    *,
    pr_reader: PrStateReader | None = None,
    roster: dict | None = None,
) -> list[RemoteBranchRow]:
    reader = pr_reader if pr_reader is not None else github_pr_reader()
    protected = effective_protected_prefixes(roster)
    checked_out = branches_in_worktrees()
    dispatch_live = live_dispatch_branches()
    ledgers = load_ledgers()
    rows: list[RemoteBranchRow] = []
    for branch, sha in sorted(remote_branch_map().items()):
        verdict, reason = verdict_for_remote_branch(
            branch,
            sha,
            pr_reader=reader,
            checked_out=checked_out,
            dispatch_live=dispatch_live,
            ledgers=ledgers,
            protected_prefixes=protected,
        )
        rows.append(RemoteBranchRow(branch=branch, sha=sha, verdict=verdict, reason=reason))
    return rows


def write_sweep_manifest(rows: list[RemoteBranchRow], preserve_dir: Path) -> Path:
    preserve_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    dest = preserve_dir / f"remote-sweep-manifest-{stamp}.json"
    payload = {
        "written_at": stamp,
        "rows": [asdict(r) for r in rows],
    }
    dest.write_text(json.dumps(payload, indent=1) + "\n", encoding="utf-8")
    return dest


def _archive_tag_message(branch: str, commit: str) -> str:
    trailers = preserve_refs.PreserveTrailers(
        producer="sweep",
        provenance="machine",
        reason="worktree-sweep archive twin before branch delete",
        source=branch,
        run="",
        journal="",
        commit=commit,
    )
    return trailers.format_message()


_HAND_ROUTE = (
    "archive the tip by hand as an annotated archive/heads tag with no date in its name (the full branch "
    "name and tip in the annotation), send that tag to origin as well for an origin branch, then delete "
    "the branch"
)
# Story 87.21 (review round 3, R3-N1): a twin name another commit holds cannot be moved (the ruleset forbids
# updating refs/tags/archive/ on origin, and no sweep moves a preserve or archive tag), so every later run
# refuses the same way; the finding names the one way out.
_TAKEN_NAME_ROUTE = (
    "that tag is never moved, so archive this tip by hand as another annotated archive/heads tag (no date "
    "in its name; the full branch name and tip in the annotation), send that tag to origin as well for an "
    "origin branch, then delete the branch"
)


def ensure_local_archive_twin(
    branch: str,
    tip_sha: str,
    *,
    origin_tags: dict[str, tuple[str, str]] | None = None,
) -> tuple[str | None, str]:
    """Create a local ``archive/heads`` twin when deletion would orphan commits.

    ``(None, reason)`` keeps the branch (Story 87.20): a name the grammar refuses (AD-81 bars a
    date from it), a local twin name that holds any commit but the tip, and (for an origin delete)
    a twin name origin serves for a commit that does not contain the tip are each a finding, never
    an exception and never a delete. A local twin is reused only at the tip itself: one at a
    descendant would push commits that never left this machine (review round 2, R2-B1), and CAP-287
    lets only-local content reach origin only after the operator reviews it.

    ``origin_tags`` (the origin delete's read of ``ls-remote``, refname -> (object, commit)) means
    the twin is for an origin delete: a local tag that holds the tip is then no reason to skip the
    twin, since origin may not have it (the caller has already asked ``origin_holder_of_tip``,
    which reads origin's own twin at a descendant as a hold, R2-N1).
    """
    if origin_tags is None and not deletion_would_orphan_commits(tip_sha):
        return "", ""
    try:
        refname = preserve_refs.render_archive_heads_ref(branch)
    except preserve_refs.PreserveRefError as exc:
        return None, f"{exc}; {_HAND_ROUTE}"
    if origin_tags is not None and refname in origin_tags:
        served = origin_tags[refname][1]
        _, have_rc = _git("cat-file", "-e", f"{served}^{{commit}}")
        if have_rc != 0:
            return None, (
                f"origin's {refname} holds {served[:8]}, which this clone does not have, so it cannot tell "
                f"whether that commit contains this tip {tip_sha[:8]}; fetch that tag from origin and re-run"
            )
        return None, f"origin's {refname} holds {served[:8]}, not this tip {tip_sha[:8]}; {_TAKEN_NAME_ROUTE}"
    short_ref = refname.removeprefix("refs/tags/")
    held, rc = _git("rev-parse", "--verify", "--quiet", f"{refname}^{{commit}}")
    if rc == 0:
        if held == tip_sha:
            return refname, ""
        _, contains_rc = _git("merge-base", "--is-ancestor", tip_sha, held)
        if contains_rc == 0:
            extra, _ = _git("rev-list", "--count", f"{tip_sha}..{held}")
            return None, (
                f"the local {refname} holds {held[:8]}, {extra or 'some'} commit(s) past this tip {tip_sha[:8]} that "
                "this sweep will not publish; review that tag and push it by hand, or delete the stale local tag, "
                "then re-run"
            )
        return None, f"{refname} already holds {held[:8]}, not this tip {tip_sha[:8]}; {_TAKEN_NAME_ROUTE}"
    msg = _archive_tag_message(branch, tip_sha)
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", suffix=".txt", delete=False) as tf:
        tf.write(msg)
        msg_path = tf.name
    try:
        _, tag_rc = _git("tag", "-a", "-F", msg_path, short_ref, tip_sha)
    finally:
        try:
            os.unlink(msg_path)
        except OSError:
            pass
    if tag_rc != 0:
        return None, (
            f"failed to create local archive tag {short_ref} (git tag -a refused it); the branch stays: "
            "check the clone, then re-run"
        )
    return refname, ""


def origin_preserve_and_archive_tags() -> dict[str, tuple[str, str]] | None:
    """Every preserve and archive tag ``git ls-remote origin`` lists, refname -> (object, commit); None if unreadable."""
    # --tags sends ref-prefix refs/tags/, so origin lists its tags, not every pull ref (review round 2, R2-N2).
    out, rc = _git(
        "ls-remote",
        "--tags",
        "origin",
        f"{preserve_refs.PRESERVE_REF_PREFIX}*",
        f"{preserve_refs.ARCHIVE_REF_PREFIX}*",
    )
    if rc != 0:
        return None
    objects: dict[str, str] = {}
    peeled: dict[str, str] = {}
    for line in out.splitlines():
        sha, _, name = line.partition("\t")
        name = name.strip()
        if not name:
            continue
        if name.endswith("^{}"):
            peeled[name[: -len("^{}")]] = sha
        else:
            objects[name] = sha
    return {name: (sha, peeled.get(name, sha)) for name, sha in objects.items()}


def origin_holder_of_tip(
    tip_sha: str,
    origin_tags: dict[str, tuple[str, str]],
    twin_ref: str | None = None,
) -> str | None:
    """CAP-287: deleting a ref on origin needs the content on origin, confirmed by ``git ls-remote``.

    Returns what holds the tip on origin, or ``None`` when nothing does: ``""`` when the tip is an
    ancestor of ``origin/main``; otherwise the refname of the tag that holds it, so the manifest can
    name it (Story 87.21, review round 3, R3-N3). A tag holds the tip when origin serves it at the
    tip itself, when it is a local preserve or archive tag that contains the tip and that origin
    serves as the same object, or when it is origin's own ``twin_ref`` at a commit this clone has
    and that contains the tip (R2-N1). A local tag origin does not serve is no hold (Story 87.20,
    review B1: a twin the content gate kept local used to let the next run delete the branch).
    """
    if tip_is_ancestor_of_origin_main(tip_sha):
        return ""
    for name, (_obj, commit) in sorted(origin_tags.items()):
        if commit == tip_sha:
            return name
    out, rc = _git(
        "for-each-ref",
        "--contains",
        tip_sha,
        "--format=%(refname) %(objectname)",
        preserve_refs.PRESERVE_REF_PREFIX,
        preserve_refs.ARCHIVE_REF_PREFIX,
    )
    if rc == 0:
        for line in out.splitlines():
            name, _, obj = line.partition(" ")
            if name in origin_tags and origin_tags[name][0] == obj.strip():
                return name
    if twin_ref is not None and twin_ref in origin_tags:
        _, anc_rc = _git("merge-base", "--is-ancestor", tip_sha, origin_tags[twin_ref][1])
        if anc_rc == 0:
            return twin_ref
    return None


def write_and_push_archive_twin(branch: str, tip_sha: str) -> tuple[str | None, str]:
    """Hold the tip on origin before an origin delete; return (refname, error_reason).

    ``("", "")``: the tip is an ancestor of ``origin/main``; ``(refname, "")``: that tag holds the
    tip on origin, whether origin already served it or this call pushed it; ``(None, reason)``: keep
    the branch.
    """
    origin_tags = origin_preserve_and_archive_tags()
    if origin_tags is None:
        return None, (
            "cannot read origin's preserve and archive tags (git ls-remote failed); the branch stays: "
            "check that origin can be read, then re-run"
        )
    try:
        twin_ref: str | None = preserve_refs.render_archive_heads_ref(branch)
    except preserve_refs.PreserveRefError:
        twin_ref = None  # a dated name: a tag the operator archived by hand may still hold the tip
    holder = origin_holder_of_tip(tip_sha, origin_tags, twin_ref)
    if holder is not None:
        return holder, ""
    _, have_rc = _git("cat-file", "-e", f"{tip_sha}^{{commit}}")
    if have_rc != 0:
        # Story 87.21 (review round 3, R3-N2): no local tag can be written at a tip this clone lacks.
        return None, (
            f"this clone does not have the tip {tip_sha[:8]} (the branch was never fetched here), so no "
            "archive tag can be written for it; fetch the branch from origin and re-run"
        )
    refname, err = ensure_local_archive_twin(branch, tip_sha, origin_tags=origin_tags)
    if err or not refname:
        return None, err or "no archive twin was written"
    try:
        purge_path = preserve_refs.default_purge_list_path(REPO_ROOT)
        push_result = preserve_refs.push_preserve_ref(REPO_ROOT, refname, purge_list_path=purge_path)
    except preserve_refs.PreserveRefError as exc:  # PreserveGitError and the name refusals alike
        return None, f"{exc}; {refname} stays local and the branch stays: re-run once the push can succeed"
    if not push_result.pushed:
        detail = "; ".join(f.message for f in push_result.findings) or "content gate refused push"
        return None, (
            f"the content gate keeps {refname} local ({detail}), so the branch stays: deal with what the gate "
            "names, then re-run; a purge-listed or secret-bearing commit is never sent, so that branch is the "
            "operator's to decide"
        )
    return refname, ""


def _delete_refused_message(del_err: str, *, retire: bool) -> str:
    """A delete that did not go names its next step (Story 87.22); the sweep never forces it.

    Only a confirmed refusal (origin still lists the branch) is blamed on a ruleset, branch protection
    or permission; a push that merely failed is a re-run (review F1 of PR #2483). On ``--retire`` the
    retirement already is the operator's act, so the way out is on GitHub, not back to them (N3).
    """
    if del_err == DELETE_REFUSED:
        if retire:
            return (
                "origin refused the delete and still lists the branch (a ruleset, branch protection or a "
                "permission); any archive twin stays pushed: lift that rule or use credentials that may delete "
                "the branch, then re-run --retire"
            )
        return (
            "origin refused the delete and still lists the branch (a ruleset, branch protection or a "
            "permission); any archive twin stays pushed: hand the operator the branch to retire"
        )
    return (
        "the delete did not complete and the sweep could not confirm whether origin still lists the branch; "
        "any archive twin is already pushed, so check that origin can be reached, then re-run (the next run "
        "reads that twin as the hold)"
    )


# What delete_remote_branch reports when the delete does not go: origin refused it and still lists the
# branch, or the push failed and the sweep could not confirm the branch's state (Story 87.22, review F1).
DELETE_REFUSED = "git push delete refused (branch still on origin)"
DELETE_FAILED = "git push delete failed"


def delete_remote_branch(branch: str) -> tuple[bool, str]:
    ref = branch_head_refname(branch)
    _, rc = _git("push", "origin", f":{ref}")
    if rc == 0:
        return True, ""
    _, verify_rc = _git("ls-remote", "--heads", "origin", ref)
    if verify_rc == 0:
        out, _ = _git("ls-remote", "--heads", "origin", ref)
        if out.strip():
            return False, DELETE_REFUSED
    return False, DELETE_FAILED


def execute_remote_deletes(
    rows: list[RemoteBranchRow],
    *,
    apply: bool,
    preserve_dir: Path,
) -> tuple[list[SweepFinding], list[RemoteBranchRow]]:
    """Apply DELETE rows; mutates row archive_tag fields. Returns findings and updated rows."""
    findings: list[SweepFinding] = []
    delete_rows = [r for r in rows if r.verdict == "DELETE"]
    manifest_path: Path | None = None
    if apply and delete_rows:
        manifest_path = write_sweep_manifest(rows, preserve_dir)  # full table before the first delete
    try:
        for row in delete_rows:
            if not apply:
                continue
            archive_ref, err = write_and_push_archive_twin(row.branch, row.sha)
            if err:
                # Story 87.20 (review N1): a kept row reads REFUSE, as the retire path's does, not DELETE.
                row.verdict = "REFUSE"
                row.reason = f"{row.reason}; archive twin refused: {err}"
                findings.append(
                    SweepFinding(row.branch, "archive-twin-refused", err),
                )
                continue
            if archive_ref:
                row.archive_tag = archive_ref
            ok, del_err = delete_remote_branch(row.branch)
            if not ok:
                row.verdict = "REFUSE"
                message = _delete_refused_message(del_err, retire=False)
                row.reason = f"{row.reason}; {message}"
                findings.append(SweepFinding(row.branch, "github-delete-refused", message))
    finally:
        if manifest_path is not None:
            _rewrite_sweep_manifest(manifest_path, rows)
    return findings, rows


def _rewrite_sweep_manifest(manifest_path: Path, rows: list[RemoteBranchRow]) -> None:
    """Rewrite the manifest's rows with each row's outcome; runs even when a row raised (Story 87.20, review N2)."""
    payload = json.loads(manifest_path.read_text(encoding="utf-8"))
    payload["rows"] = [asdict(r) for r in rows]
    manifest_path.write_text(json.dumps(payload, indent=1) + "\n", encoding="utf-8")


def run_retire_branches(
    names: list[str],
    *,
    apply: bool,
    preserve_dir: Path,
    roster: dict | None = None,
) -> tuple[list[RemoteBranchRow], list[SweepFinding]]:
    roster = roster if roster is not None else load_roster()
    remote = remote_branch_map()
    rows: list[RemoteBranchRow] = []
    findings: list[SweepFinding] = []
    for raw in names:
        branch = raw.strip()
        if (
            not branch
            or branch != raw
            or any(c in branch for c in "*?[]\\")
        ):
            findings.append(SweepFinding(branch or raw, "invalid-name", "retire requires an explicit branch name, never a pattern"))
            continue
        if branch_head_refname(branch) == MAIN_REF:
            # Story 87.20: no roster entry covers refs/heads/main and the code floor marks it protected,
            # so it passed both checks below and only GitHub's default-branch refusal stopped the push.
            findings.append(SweepFinding(branch, "main-refused", "main is never retired"))
            rows.append(RemoteBranchRow(branch, remote.get("main", ""), "REFUSE", "main is never retired"))
            continue
        if branch not in remote:
            findings.append(SweepFinding(branch, "missing-branch", "branch not found on origin"))
            rows.append(RemoteBranchRow(branch, "", "REFUSE", "branch not found on origin"))
            continue
        sha = remote[branch]
        refusal = ruleset_deletion_refusal(branch, roster)
        if refusal:
            ruleset_name, operator_act = refusal
            msg = f"ruleset {ruleset_name}: {operator_act}"
            findings.append(SweepFinding(branch, ruleset_name, msg))
            rows.append(RemoteBranchRow(branch, sha, "REFUSE", msg))
            continue
        protected = is_protected_branch_name(branch, protected_prefixes=effective_protected_prefixes(roster))
        legacy_protected = branch.startswith(PROTECTED_BRANCH_PREFIXES)
        if not protected and not legacy_protected:
            findings.append(
                SweepFinding(
                    branch,
                    "not-protected",
                    "only protected branches are retired via --retire; use --remote for ordinary branches",
                )
            )
            rows.append(RemoteBranchRow(branch, sha, "REFUSE", "not a protected branch name"))
            continue
        rows.append(RemoteBranchRow(branch, sha, "RETIRE", "explicit --retire"))
    manifest_path: Path | None = None
    if apply and rows:
        manifest_path = write_sweep_manifest(rows, preserve_dir)
    try:
        for row in rows:
            if row.verdict != "RETIRE" or not apply:
                continue
            archive_ref, err = write_and_push_archive_twin(row.branch, row.sha)
            if err:
                row.verdict = "REFUSE"
                row.reason = f"archive twin refused: {err}"
                findings.append(SweepFinding(row.branch, "archive-twin-refused", err))
                continue
            if archive_ref:
                row.archive_tag = archive_ref
            ok, del_err = delete_remote_branch(row.branch)
            if not ok:
                row.verdict = "REFUSE"
                row.reason = _delete_refused_message(del_err, retire=True)
                findings.append(SweepFinding(row.branch, "github-delete-refused", row.reason))
    finally:
        if manifest_path is not None:
            _rewrite_sweep_manifest(manifest_path, rows)
    return rows, findings


# ---------------------------------------------------------------- main
def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--execute", action="store_true", help="apply DELETE / PRESERVE-THEN-DELETE / DELETE-WORKTREE-KEEP-BRANCH / PRUNE")
    ap.add_argument("--delete-merged-local-branches", action="store_true", help="also safe-delete local branches that are ancestors of main (never protected prefixes)")
    ap.add_argument("--prune-home-remotes", action="store_true", help="git remote prune every non-origin remote (loop homes)")
    ap.add_argument("--preserve-dir", type=Path, default=DEFAULT_PRESERVE_DIR)
    ap.add_argument("--format", choices=("text", "json"), default="text")
    ap.add_argument("--remote", action="store_true", help="classify (and optionally delete) origin branches")
    ap.add_argument(
        "--retire",
        nargs="+",
        default=[],
        metavar="BRANCH",
        help="retire explicit protected branch names on origin (never patterns)",
    )
    args = ap.parse_args(argv)

    remote_results: dict[str, object] | None = None
    retire_results: dict[str, object] | None = None
    if args.remote:
        remote_rows = classify_remote_branches()
        remote_findings, remote_rows = execute_remote_deletes(
            remote_rows, apply=args.execute, preserve_dir=args.preserve_dir
        )
        remote_results = {
            "remote_branches": [asdict(r) for r in remote_rows],
            "findings": [asdict(f) for f in remote_findings],
        }
    if args.retire:
        retire_rows, retire_findings = run_retire_branches(
            args.retire, apply=args.execute, preserve_dir=args.preserve_dir
        )
        retire_results = {
            "retire_branches": [asdict(r) for r in retire_rows],
            "findings": [asdict(f) for f in retire_findings],
        }
    if args.remote or args.retire:
        if args.format == "json":
            print(json.dumps({"remote": remote_results, "retire": retire_results}, indent=1))
        else:
            if remote_results:
                counts: dict[str, int] = {}
                for row in remote_results["remote_branches"]:  # type: ignore[index]
                    v = row["verdict"]
                    counts[v] = counts.get(v, 0) + 1
                print(
                    f"remote-sweep: {len(remote_results['remote_branches'])} origin branch(es); "  # type: ignore[index]
                    + ", ".join(f"{k} {v}" for k, v in sorted(counts.items()))
                )
                for row in remote_results["remote_branches"]:  # type: ignore[index]
                    if row["verdict"] == "KEEP" and row["branch"] == "main":
                        continue
                    print(f"  {row['verdict']:8s} {row['branch'][:56]:56s} {row['sha'][:8]}  {row['reason']}")
                for f in remote_results.get("findings") or []:  # type: ignore[union-attr]
                    print(f"  FINDING {f['code']}: {f['branch']} — {f['message']}")
            if retire_results:
                for row in retire_results["retire_branches"]:  # type: ignore[index]
                    print(f"  retire {row['verdict']:8s} {row['branch']} — {row['reason']}")
                for f in retire_results.get("findings") or []:  # type: ignore[union-attr]
                    print(f"  FINDING {f['code']}: {f['branch']} — {f['message']}")
            if not args.execute:
                print("dry run: re-run with --execute to apply remote deletes / retirements")
        remote_findings = (remote_results or {}).get("findings") or []  # type: ignore[union-attr]
        retire_findings = (retire_results or {}).get("findings") or []  # type: ignore[union-attr]
        if args.execute and (remote_findings or retire_findings):
            return 1
        return 0

    cwds, ledgers, heads = live_cwds(), load_ledgers(), origin_heads()
    items = [gather(wt, cwds, ledgers, heads) for wt in list_worktrees()]
    for wt in items:
        wt.verdict, wt.reason = verdict_for(wt)
    registered = {str(Path(wt.path).resolve()) for wt in items}
    orphans = list_orphan_dirs(registered)
    for od in orphans:
        od.verdict, od.reason = verdict_for_orphan(od)

    actionable = [
        wt
        for wt in items
        if effective_execute_verdict(wt) in ("DELETE", "PRESERVE-THEN-DELETE", "DELETE-WORKTREE-KEEP-BRANCH", "PRUNE")
    ]
    orphan_actionable = [od for od in orphans if od.verdict == "ORPHAN-DIR"]

    scratch_rows = classify_engine_scratch_refs() if preserve_refs_flag_on() else []
    results: dict[str, object] = {
        "executed": args.execute,
        "removed": [],
        "preserved": [],
        "preserve_tags": [],
        "preserve_debt": [],
        "failed": [],
        "orphans_removed": [],
        "orphans_failed": [],
        "branches_deleted": 0,
        "branches_kept": [],
        "branches_kept_reasons": {},
        "patch_equivalent_branches": [],
        "engine_scratch": [asdict(r) for r in scratch_rows],
        "engine_scratch_retired": [],
    }
    if args.execute:
        for wt in actionable:
            if wt.verdict == "PRUNE":
                continue
            exec_v = effective_execute_verdict(wt)
            unlock = wt.verdict == "STALE-LOCK" and wt.merged
            if exec_v == "PRESERVE-THEN-DELETE":
                if preserve_refs_flag_on():
                    try:
                        outcome = preserve_worktree_as_tag(wt)
                        results["preserve_tags"].append(outcome.refname)  # type: ignore[union-attr]
                        if outcome.debt:
                            results["preserve_debt"].append(  # type: ignore[union-attr]
                                {"ref": outcome.refname, "reason": outcome.debt}
                            )
                    except (preserve_refs.PreserveRefError, preserve_refs.PreserveGitError) as exc:
                        results["failed"].append(wt.path)  # type: ignore[union-attr]
                        results["preserve_debt"].append({"ref": wt.branch, "reason": str(exc)})  # type: ignore[union-attr]
                        continue
                else:
                    results["preserved"].append(str(preserve(wt, args.preserve_dir)))  # type: ignore[union-attr]
            removed = remove_worktree(wt, unlock_first=unlock)
            (results["removed"] if removed else results["failed"]).append(wt.path)  # type: ignore[union-attr]
        if preserve_refs_flag_on():
            _, retired = retire_promoted_engine_scratch(apply=True)
            results["engine_scratch_retired"] = retired  # type: ignore[assignment]
        for od in orphan_actionable:
            (results["orphans_removed"] if remove_orphan_dir(od) else results["orphans_failed"]).append(od.path)  # type: ignore[union-attr]
        _git("worktree", "prune")
        if args.delete_merged_local_branches:
            kept_reasons: dict[str, str] = {}
            deleted, kept, patch_eq = delete_merged_local_branches(reasons=kept_reasons)
            results["branches_deleted"] = deleted
            results["branches_kept"] = kept  # Story 87.20: a refused archive twin keeps its branch
            results["branches_kept_reasons"] = kept_reasons  # Story 87.22: and says why
            results["patch_equivalent_branches"] = patch_eq
        if args.prune_home_remotes:
            remotes, _ = _git("remote")
            for r in remotes.split():
                if r != "origin":
                    _git("remote", "prune", r)
    elif args.delete_merged_local_branches:
        _, _, patch_eq = delete_merged_local_branches(apply=False)
        results["patch_equivalent_branches"] = patch_eq

    if args.format == "json":
        print(
            json.dumps(
                {
                    "worktrees": [asdict(w) for w in items],
                    "orphan_dirs": [asdict(o) for o in orphans],
                    "results": results,
                },
                indent=1,
            )
        )
    else:
        counts: dict[str, int] = {}
        for wt in items:
            counts[wt.verdict] = counts.get(wt.verdict, 0) + 1
        for od in orphans:
            counts[od.verdict] = counts.get(od.verdict, 0) + 1
        print(
            f"worktree-sweep: {len(items)} registered, {len(orphans)} orphan dir(s); "
            + ", ".join(f"{k} {v}" for k, v in sorted(counts.items()))
        )
        for wt in items:
            if wt.verdict == "KEEP" and wt.category in ("primary", "loop-home"):
                continue
            print(
                f"  {wt.verdict:28s} {wt.category:18s} {wt.last_commit:10s} +{wt.unmerged_commits:<2} "
                f"dirty={len(wt.dirty_files):<2} {(wt.station or '-'):8s} {(wt.story_key or '-'):7s} "
                f"{wt.ledger_status:14s} origin={'y' if wt.branch_on_origin else 'n'} {wt.branch[:56]}"
            )
            print(f"  {'':28s} -> {wt.reason}")
        for od in orphans:
            print(f"  {od.verdict:28s} orphan-dir         {'':10s} empty={'y' if od.empty else 'n'} {od.path}")
            print(f"  {'':28s} -> {od.reason}")
        patch_eq = results.get("patch_equivalent_branches") or []
        if patch_eq:
            print(f"patch-equivalent (reported, not deleted): {', '.join(patch_eq)}")
        kept_local = results.get("branches_kept") or []
        if kept_local:
            print(f"local branches kept, not deleted: {', '.join(kept_local)}")
            kept_reasons_out = results.get("branches_kept_reasons") or {}
            for name in kept_local:
                print(f"  kept {name}: {kept_reasons_out.get(name, 'no reason recorded')}")
        if scratch_rows:
            for row in scratch_rows:
                print(
                    f"  scratch {row.verdict:8s} {row.refname} "
                    f"{row.commit[:8]}  {row.reason}"
                )
        if args.execute:
            tag_n = len(results.get("preserve_tags") or [])
            patch_n = len(results.get("preserved") or [])
            debt_n = len(results.get("preserve_debt") or [])
            print(
                f"executed: removed {len(results['removed'])}, "
                f"preserve tags {tag_n}, format-patch dirs {patch_n}, preserve debt {debt_n}, "
                f"failed {len(results['failed'])}, "
                f"orphans removed {len(results['orphans_removed'])}, "
                f"local branches deleted {results['branches_deleted']}, "
                f"engine scratch retired {len(results.get('engine_scratch_retired') or [])}"
            )
            for f in results["failed"]:  # type: ignore[union-attr]
                print(f"  FAILED: {f}")
        else:
            print(
                f"dry run: {len(actionable)} worktree(s) and {len(orphan_actionable)} orphan(s) "
                f"would be acted on; re-run with --execute"
            )
    return 0


if __name__ == "__main__":
    sys.exit(main())
