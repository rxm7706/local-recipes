"""Steward's `workspace` duty — scratch worktrees (Stories 13.1–13.4).

Wraps ``git worktree`` plus a bookkeeping file. CAP-108's own-worktrees-only
rule is HARD: ``ls`` / ``status`` / ``clean`` operate only on entries this
tool recorded — Marshal loop homes and hand-made worktrees are invisible by
construction. Story 13.4 extends that HARD rule set-wide across repo-set
members.

CAP-104 ``start`` (single-repo or repo-set), CAP-105 ``ls``, CAP-106 ``status``
(pays per-worktree git cost), CAP-107 ``clean`` (archive-not-delete).
Story 13.3 adds declarative ``[projects.<slug>]`` repo sets and coordinated
multi-repo ``start`` with ``.code-workspace`` generation.
Story 13.4 adds set-level ``status`` / ``clean`` (dirty refusal naming the
member; ``--merged-only`` archive-not-delete per member).
"""

from __future__ import annotations

import argparse
import contextlib
import fcntl
import json
import os
import re
import shutil
import stat
import subprocess
import sys
import tarfile
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

import yaml
from pyforge.core import planning_store
from pyforge.core.atomic_write import atomic_write
from pyforge.core.cutover_root import LOCAL_DEV_RELATIVE
from pyforge.core.flags import read_boolean
from pyforge.core.preserve_refs import (
    PreserveGitError,
    PreserveRefError,
    PreserveTrailers,
    default_purge_list_path,
    normalize_ref,
    push_preserve_ref,
    render_preserve_ref,
    short_ref_name,
    snapshot_worktree_commit,
    tag_preserve,
)
from pyforge.core.roster import STATIONS

from pyforge.steward.narrowed_gates import remaining_checks_narrowed

from .interfaces import DutyResult
from .root_layout import STATION_PACKAGES

WORKSPACE_PRESERVE_TAG_FLAG = "pyforge.steward.workspace_preserve_tag"

_BMAD_LOOP_WORKTREE_RELATIVE_PATH = Path("scripts/bmad-loop-worktree")
_BOOKKEEPING_RELATIVE_PATH = Path(".steward/workspaces.yaml")
_ARCHIVE_RELATIVE_PATH = Path(".steward/workspace-archive")
_REPO_SETS_RELATIVE_PATH = Path(".steward/repo-sets.yaml")
_CODE_WORKSPACE_RELATIVE_DIR = Path(".steward/workspaces")
_DEFAULT_FROM = "origin/main"  # recorded as written; git reads it through _source_ref
_FEATURE_BRANCH_PREFIX = "f-"
_SLUG_PATTERN = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._/-]*$")
# Story 117.24: ``scripts/lint_types.py`` keeps one mypy cache per package per pixi environment, at
# ``<package>/.mypy_cache/<environment>/`` (its ``--cache-dir``), and mypy writes a Python-version directory inside it.
_MYPY_CACHE_PARENTS = f"{STATION_PACKAGES}/*/.mypy_cache"
_PYTHON_VERSION_DIR = re.compile(r"^\d+\.\d+$")


class WorkspaceError(RuntimeError):
    """A workspace verb failed in a duty-level (ok=False) way."""


@dataclass(frozen=True)
class WorkspaceRecord:
    """One tool-created scratch worktree — the bookkeeping unit."""

    slug: str
    path: str
    branch: str
    source: str
    created_at: str

    def to_dict(self) -> dict[str, str]:
        return {
            "slug": self.slug,
            "path": self.path,
            "branch": self.branch,
            "source": self.source,
            "created_at": self.created_at,
        }


@dataclass(frozen=True)
class WorkspaceStatus:
    """CAP-106 live git health for one owned worktree.

    When the path is missing or per-worktree git fails, ``error`` is set and
    the health fields are ``None`` (JSON null) so consumers cannot confuse an
    unreachable row with a clean equal-tip report. Other rows still list.
    """

    slug: str
    path: str
    branch: str
    source: str
    dirty: bool | None
    ahead: int | None
    behind: int | None
    merged: bool | None
    error: str | None = None

    def to_dict(self) -> dict[str, object]:
        out: dict[str, object] = {
            "slug": self.slug,
            "path": self.path,
            "branch": self.branch,
            "source": self.source,
            "dirty": self.dirty,
            "ahead": self.ahead,
            "behind": self.behind,
            "merged": self.merged,
        }
        if self.error is not None:
            out["error"] = self.error
        return out


def repo_root() -> Path:
    """Return the local-recipes checkout root (walk-up on ``scripts/bmad-loop-worktree``)."""
    here = Path(__file__).resolve()
    for ancestor in here.parents:
        if (ancestor / _BMAD_LOOP_WORKTREE_RELATIVE_PATH).is_file():
            return ancestor
    raise RuntimeError(
        f"workspace.py: could not locate {_BMAD_LOOP_WORKTREE_RELATIVE_PATH} "
        f"by walking up from {here} — this module must live inside a "
        "local-recipes checkout."
    )


def default_bookkeeping_path() -> Path:
    return repo_root() / _BOOKKEEPING_RELATIVE_PATH


def default_archive_dir() -> Path:
    return repo_root() / _ARCHIVE_RELATIVE_PATH


def default_repo_sets_path() -> Path:
    return repo_root() / _REPO_SETS_RELATIVE_PATH


@dataclass(frozen=True)
class RepoSetMember:
    """One registered repo in a declarative ``[projects.<slug>]`` set."""

    name: str
    declared_path: str


@dataclass(frozen=True)
class RepoSet:
    """A named multi-repo feature set from ``.steward/repo-sets.yaml``."""

    feature: str
    members: tuple[RepoSetMember, ...]


@dataclass(frozen=True)
class RepoSetStartResult:
    """Outcome of coordinated multi-repo ``workspace start`` (Story 13.3)."""

    feature: str
    branch: str
    workspace_file: str
    members: tuple[WorkspaceRecord, ...]


@dataclass(frozen=True)
class RepoSetMemberOpen:
    """One open (bookkeeping-recorded) member of a repo-set workspace."""

    name: str
    root: Path
    record: WorkspaceRecord


@dataclass(frozen=True)
class RepoSetMemberStatus:
    """CAP-77 (multi-repo): live status for one open set member."""

    member: str
    status: WorkspaceStatus

    def to_dict(self) -> dict[str, object]:
        out = self.status.to_dict()
        out["member"] = self.member
        return out


def resolve_repo_path(declared: str, *, anchor: Path) -> Path:
    """Expand ``~`` and resolve relative paths against *anchor*."""
    expanded = Path(declared).expanduser()
    if expanded.is_absolute():
        return expanded.resolve()
    return (anchor / expanded).resolve()


def load_repo_sets(path: str | Path | None = None) -> dict[str, RepoSet]:
    """Load declarative repo sets. Missing file → empty mapping."""
    path = Path(path) if path is not None else default_repo_sets_path()
    if not path.is_file():
        return {}
    try:
        raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        raise WorkspaceError(f"{path}: invalid YAML: {exc}") from exc
    if raw is None:
        raw = {}
    if not isinstance(raw, dict):
        raise WorkspaceError(f"{path}: top-level YAML must be a mapping")
    projects = raw.get("projects") or {}
    if not isinstance(projects, dict):
        raise WorkspaceError(f"{path}: 'projects' must be a mapping")
    out: dict[str, RepoSet] = {}
    for feature, body in projects.items():
        if not isinstance(body, dict):
            raise WorkspaceError(f"{path}: projects[{feature!r}] must be a mapping")
        repos = body.get("repos") or {}
        if not isinstance(repos, dict):
            raise WorkspaceError(f"{path}: projects[{feature!r}].repos must be a mapping")
        members: list[RepoSetMember] = []
        for name, repo_body in repos.items():
            if not isinstance(repo_body, dict):
                raise WorkspaceError(f"{path}: projects[{feature!r}].repos[{name!r}] must be a mapping")
            try:
                declared = str(repo_body["path"])
            except KeyError as exc:
                raise WorkspaceError(f"{path}: projects[{feature!r}].repos[{name!r}] missing path") from exc
            members.append(RepoSetMember(name=str(name), declared_path=declared))
        out[str(feature)] = RepoSet(feature=str(feature), members=tuple(members))
    return out


def feature_branch_name(feature: str) -> str:
    """Shared branch name for a repo-set feature."""
    _validate_slug(feature)
    return f"{_FEATURE_BRANCH_PREFIX}{feature}"


def _bookkeeping_for(root: Path) -> Path:
    return root / _BOOKKEEPING_RELATIVE_PATH


@contextlib.contextmanager
def _locked_bookkeeping(path: str | Path):
    """Exclusive flock on ``<path>.lock`` for one load-then-save of the workspace book."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    lock_path = path.parent / f".{path.name}.lock"
    fd = os.open(lock_path, os.O_CREAT | os.O_RDWR, 0o666)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        try:
            yield
        finally:
            fcntl.flock(fd, fcntl.LOCK_UN)
    finally:
        os.close(fd)


def _write_code_workspace(
    *,
    workspace_file: Path,
    folder_paths: tuple[str, ...],
    feature: str,
) -> None:
    workspace_file.parent.mkdir(parents=True, exist_ok=True)
    document = {
        "folders": [{"name": Path(p).name, "path": p} for p in folder_paths],
        "settings": {},
    }
    workspace_file.write_text(
        json.dumps(document, indent=2) + "\n",
        encoding="utf-8",
    )


def _rollback_repo_set_starts(
    records: tuple[WorkspaceRecord, ...],
    *,
    roots_by_path: dict[str, Path],
) -> None:
    """Best-effort undo of partial multi-repo start."""
    for record in reversed(records):
        wt_root = roots_by_path.get(record.path)
        if wt_root is None:
            continue
        wt = Path(record.path)
        if wt.exists():
            _git_ok("worktree", "remove", "--force", str(wt), cwd=wt_root)
        bookkeeping = _bookkeeping_for(wt_root)
        with _locked_bookkeeping(bookkeeping):
            remaining = tuple(r for r in load_bookkeeping(bookkeeping) if r.slug != record.slug)
            save_bookkeeping(bookkeeping, remaining)
        _git_ok("branch", "-D", record.branch, cwd=wt_root)


def start_repo_set(
    feature: str,
    *,
    from_ref: str = _DEFAULT_FROM,
    repo_sets_path: Path | None = None,
    anchor: Path | None = None,
) -> RepoSetStartResult:
    """Story 13.3: one worktree per registered repo on ``f-<feature>``."""
    _validate_slug(feature)
    anchor = anchor if anchor is not None else repo_root()
    sets = load_repo_sets(repo_sets_path)
    repo_set = sets.get(feature)
    if repo_set is None:
        raise WorkspaceError(f"repo set {feature!r} not found in {repo_sets_path or default_repo_sets_path()}")
    if not repo_set.members:
        raise WorkspaceError(f"repo set {feature!r} has no registered repos")

    branch = feature_branch_name(feature)
    missing: list[str] = []
    resolved: list[tuple[RepoSetMember, Path]] = []
    for member in repo_set.members:
        target = resolve_repo_path(member.declared_path, anchor=anchor)
        if not target.is_dir() or not (target / ".git").exists():
            missing.append(member.name)
        else:
            resolved.append((member, target))

    if missing:
        names = ", ".join(sorted(missing))
        raise WorkspaceError(f"repo set {feature!r}: missing local repos (not guessed): {names}")

    started: list[WorkspaceRecord] = []
    roots_by_path: dict[str, Path] = {}
    try:
        for member, member_root in resolved:
            dest = scratch_path_for(branch, root=member_root)
            record = start_workspace(
                branch,
                from_ref=from_ref,
                root=member_root,
                bookkeeping=_bookkeeping_for(member_root),
                path=dest,
            )
            started.append(record)
            roots_by_path[record.path] = member_root
    except Exception:
        _rollback_repo_set_starts(tuple(started), roots_by_path=roots_by_path)
        raise

    workspace_file = anchor / _CODE_WORKSPACE_RELATIVE_DIR / f"{branch}.code-workspace"
    _write_code_workspace(
        workspace_file=workspace_file,
        folder_paths=tuple(r.path for r in started),
        feature=feature,
    )
    return RepoSetStartResult(
        feature=feature,
        branch=branch,
        workspace_file=str(workspace_file.resolve()),
        members=tuple(started),
    )


def _resolve_member_root(
    member: RepoSetMember,
    *,
    anchor: Path,
) -> Path | None:
    """Return the member checkout root if it exists as a git repo, else None."""
    target = resolve_repo_path(member.declared_path, anchor=anchor)
    if not target.is_dir() or not (target / ".git").exists():
        return None
    return target


def open_repo_set_members(
    feature: str,
    *,
    repo_sets_path: Path | None = None,
    anchor: Path | None = None,
) -> tuple[RepoSetMemberOpen, ...]:
    """Story 13.4: bookkeeping-owned open members of a registered repo set.

    Own-worktrees-only is HARD set-wide: only rows this tool recorded under
    each member's ``.steward/workspaces.yaml`` for branch ``f-<feature>`` are
    returned. Foreign / Marshal loop-home worktrees are never discovered.
    """
    _validate_slug(feature)
    anchor = anchor if anchor is not None else repo_root()
    sets = load_repo_sets(repo_sets_path)
    repo_set = sets.get(feature)
    if repo_set is None:
        raise WorkspaceError(f"repo set {feature!r} not found in {repo_sets_path or default_repo_sets_path()}")
    branch = feature_branch_name(feature)
    opened: list[RepoSetMemberOpen] = []
    for member in repo_set.members:
        member_root = _resolve_member_root(member, anchor=anchor)
        if member_root is None:
            continue
        bookkeeping = _bookkeeping_for(member_root)
        for record in load_bookkeeping(bookkeeping):
            if record.slug == branch or record.branch == branch:
                opened.append(RepoSetMemberOpen(name=member.name, root=member_root, record=record))
                break
    return tuple(opened)


def status_repo_set(
    feature: str,
    *,
    repo_sets_path: Path | None = None,
    anchor: Path | None = None,
) -> tuple[RepoSetMemberStatus, ...]:
    """Story 13.4: dirty/unpushed across every open member of a repo set."""
    opened = open_repo_set_members(feature, repo_sets_path=repo_sets_path, anchor=anchor)
    return tuple(
        RepoSetMemberStatus(
            member=item.name,
            status=status_of(item.record, root=item.root),
        )
        for item in opened
    )


def clean_repo_set(
    feature: str,
    *,
    merged_only: bool = False,
    repo_sets_path: Path | None = None,
    anchor: Path | None = None,
    confirm=None,
) -> dict[str, list[dict[str, str]]]:
    """Story 13.4: tear down an open repo set safely.

    Refuses while any open member is dirty (names the dirty member). Otherwise
    archives each member with 13.1 archive-not-delete discipline; ``--merged-only``
    skips unmerged members per-repo. Own-worktrees-only: foreign trees ignored.
    """
    anchor = anchor if anchor is not None else repo_root()
    opened = open_repo_set_members(feature, repo_sets_path=repo_sets_path, anchor=anchor)
    if not opened:
        return {"archived": [], "skipped": []}

    dirty_names: list[str] = []
    for item in opened:
        st = status_of(item.record, root=item.root)
        if st.error is not None:
            raise WorkspaceError(f"repo set {feature!r}: cannot assess member {item.name!r}: {st.error}")
        if st.dirty:
            dirty_names.append(item.name)
    if dirty_names:
        named = ", ".join(sorted(dirty_names))
        raise WorkspaceError(f"repo set {feature!r}: refuse removal — dirty member(s): {named}")

    archived: list[dict[str, str]] = []
    skipped: list[dict[str, str]] = []
    for item in opened:
        # Re-check immediately before archive (TOCTOU): a member may have
        # become dirty after the set-wide gate above.
        st = status_of(item.record, root=item.root)
        if st.error is not None:
            raise WorkspaceError(f"repo set {feature!r}: cannot assess member {item.name!r}: {st.error}")
        if st.dirty:
            raise WorkspaceError(f"repo set {feature!r}: refuse removal — dirty member(s): {item.name}")
        result = clean_workspaces(
            merged_only=merged_only,
            slug=item.record.slug,
            root=item.root,
            bookkeeping=_bookkeeping_for(item.root),
            archive_dir=item.root / _ARCHIVE_RELATIVE_PATH,
            confirm=confirm,
        )
        for row in result["archived"]:
            archived.append({**row, "member": item.name})
        for row in result["skipped"]:
            skipped.append({**row, "member": item.name})

    # Drop the coordinated .code-workspace when nothing remains open for the set.
    still_open = open_repo_set_members(feature, repo_sets_path=repo_sets_path, anchor=anchor)
    if not still_open:
        branch = feature_branch_name(feature)
        ws_file = anchor / _CODE_WORKSPACE_RELATIVE_DIR / f"{branch}.code-workspace"
        if ws_file.is_file():
            ws_file.unlink()

    return {"archived": archived, "skipped": skipped}


def scratch_path_for(slug: str, *, root: Path | None = None) -> Path:
    """Conventional sibling path: ``<parent>/<repo>-wt-<safe-slug>``."""
    root = root if root is not None else repo_root()
    safe = slug.replace("/", "-")
    return root.parent / f"{root.name}-wt-{safe}"


def mypy_cache_dirs(tree: Path) -> list[Path]:
    """The per-environment mypy caches under ``tree``, relative to it (Story 117.24).

    Each is a child of a package's ``.mypy_cache/`` that holds a Python-version directory, as mypy writes under the
    ``--cache-dir`` ``scripts/lint_types.py`` passes. The version directories of mypy's default layout, directly under
    ``.mypy_cache/``, are not caches of this kind and are left alone.
    """
    found: list[Path] = []
    for parent in sorted(tree.glob(_MYPY_CACHE_PARENTS)):
        if not parent.is_dir() or parent.is_symlink():
            continue
        for child in sorted(parent.iterdir()):
            if (
                child.is_dir()
                and not child.is_symlink()
                and not _PYTHON_VERSION_DIR.match(child.name)
                and any(grand.is_dir() and _PYTHON_VERSION_DIR.match(grand.name) for grand in child.iterdir())
            ):
                found.append(child.relative_to(tree))
    return found


def copy_mypy_caches(source: Path, dest: Path) -> tuple[int, list[str]]:
    """Copy each per-environment mypy cache of ``source`` into ``dest``, replacing the one there (Story 117.24).

    A copy, never a link: mypy's cache takes one writer, so two worktrees never share one. mypy checks a cached module
    against its source's hash when the path or the mtime differ, so a copied entry is reused only where the source is
    the same. Each cache is copied beside its target and renamed into place, so a failed copy never leaves half a
    cache, and a package ``dest`` does not have is skipped. Returns the number copied and one line per failure: a
    failure never raises, since a cache only saves time.
    """
    copied = 0
    failures: list[str] = []
    for rel in mypy_cache_dirs(source):
        target = dest / rel
        if not target.parent.parent.is_dir():
            continue
        staging = target.with_name(f".{target.name}.copying-{os.getpid()}")
        try:
            target.parent.mkdir(exist_ok=True)
            shutil.rmtree(staging, ignore_errors=True)
            shutil.copytree(source / rel, staging, symlinks=True)
            if target.exists():
                shutil.rmtree(target)
            staging.rename(target)
            copied += 1
        except OSError as exc:
            shutil.rmtree(staging, ignore_errors=True)
            failures.append(f"{rel}: {exc}")
    return copied, failures


def _copy_mypy_caches_noting_failures(source: Path, dest: Path, *, verb: str) -> int:
    """:func:`copy_mypy_caches`, each failure printed to stderr: the verb goes on whatever the copy does."""
    copied, failures = copy_mypy_caches(source, dest)
    for line in failures:
        print(f"workspace {verb}: mypy cache not copied: {line}", file=sys.stderr)
    return copied


def _validate_slug(slug: str) -> None:
    if not _SLUG_PATTERN.match(slug):
        raise WorkspaceError(f"invalid slug {slug!r}: expected [A-Za-z0-9][A-Za-z0-9._/-]*")


def load_bookkeeping(path: str | Path) -> tuple[WorkspaceRecord, ...]:
    """Read the tool's own worktree set. Missing file → empty (never an error)."""
    path = Path(path)
    if not path.is_file():
        return ()
    try:
        raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        raise WorkspaceError(f"{path}: invalid YAML: {exc}") from exc
    if raw is None:
        raw = {}
    if not isinstance(raw, dict):
        raise WorkspaceError(f"{path}: top-level YAML must be a mapping")
    entries = raw.get("workspaces") or []
    if not isinstance(entries, list):
        raise WorkspaceError(f"{path}: 'workspaces' must be a list")
    out: list[WorkspaceRecord] = []
    for i, entry in enumerate(entries):
        if not isinstance(entry, dict):
            raise WorkspaceError(f"{path}: workspaces[{i}] must be a mapping")
        try:
            out.append(
                WorkspaceRecord(
                    slug=str(entry["slug"]),
                    path=str(entry["path"]),
                    branch=str(entry["branch"]),
                    source=str(entry["source"]),
                    created_at=str(entry["created_at"]),
                )
            )
        except KeyError as exc:
            raise WorkspaceError(f"{path}: workspaces[{i}] missing {exc}") from exc
    return tuple(out)


def save_bookkeeping(path: str | Path, records: tuple[WorkspaceRecord, ...]) -> None:
    path = Path(path)
    document = {"workspaces": [r.to_dict() for r in records]}

    def _write(tmp: Path) -> None:
        with tmp.open("w", encoding="utf-8") as f:
            yaml.safe_dump(document, f, sort_keys=False)

    atomic_write(path, _write)


def _git(*args: str, cwd: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args],
        cwd=cwd,
        check=True,
        capture_output=True,
        text=True,
    )


def _git_ok(*args: str, cwd: Path) -> subprocess.CompletedProcess[str]:
    # Story 13.6 reviews 10-12: git echoes paths, ref and remote names that need not be UTF-8; a strict decode raised
    # UnicodeDecodeError, which no sweep catches. surrogateescape keeps those bytes and never raises.
    return subprocess.run(
        ["git", *args],
        cwd=cwd,
        check=False,
        capture_output=True,
        text=True,
        errors="surrogateescape",
    )


def start_workspace(
    slug: str,
    *,
    from_ref: str = _DEFAULT_FROM,
    root: Path | None = None,
    bookkeeping: Path | None = None,
    path: Path | None = None,
) -> WorkspaceRecord:
    """CAP-104: create a scratch worktree and record it."""
    _validate_slug(slug)
    root = root if root is not None else repo_root()
    bookkeeping = bookkeeping if bookkeeping is not None else default_bookkeeping_path()
    dest = path if path is not None else scratch_path_for(slug, root=root)

    with _locked_bookkeeping(bookkeeping):
        existing = load_bookkeeping(bookkeeping)
        if any(r.slug == slug for r in existing):
            raise WorkspaceError(f"workspace {slug!r} already recorded in bookkeeping")
        if dest.exists():
            raise WorkspaceError(f"scratch path already exists: {dest}")

        try:
            _git("worktree", "add", str(dest), "-b", slug, _source_ref(from_ref), cwd=root)
        except subprocess.CalledProcessError as exc:
            detail = (exc.stderr or exc.stdout or str(exc)).strip()
            raise WorkspaceError(f"git worktree add failed: {detail}") from exc
        try:
            _link_tier3(dest, root)
        except OSError as exc:
            # CAP-104: never leave a half-made worktree outside bookkeeping.
            _git_ok("worktree", "remove", "--force", str(dest), cwd=root)
            raise WorkspaceError(f"Tier-3 link failed: {exc}") from exc

        record = WorkspaceRecord(
            slug=slug,
            path=str(dest.resolve()),
            branch=slug,
            source=from_ref,
            created_at=datetime.now(timezone.utc).isoformat(),
        )
        try:
            save_bookkeeping(bookkeeping, existing + (record,))
        except Exception:
            # CAP-104: never leave an orphan worktree outside bookkeeping.
            _git_ok("worktree", "remove", "--force", str(dest), cwd=root)
            raise
    # Story 117.24: the new worktree's first mypy run reads the caches the last cleaned one left in this checkout.
    _copy_mypy_caches_noting_failures(root, dest, verb="start")
    return record


def _link_tier3(dest: Path, root: Path) -> list[Path]:
    """Steward Story 165.8 (STEWRD-CAP-104, STEWRD-CAP-194): link each station's Tier-3 folder in the new worktree to the main
    checkout's, so a run there writes into the one Tier-3 store. The folder is the one
    ``pyforge.core.planning_store.execution_dir`` names, where Tier 3 stays (operator ruling 2026-12-07 (ae)); no
    other path is linked. A station whose folder the main checkout lacks gets no link (a fresh clone has none), and
    a path already in the new worktree is left as it is. Returns the links made."""
    main = _main_checkout(root) or root
    made: list[Path] = []
    for station in STATIONS:
        canonical = planning_store.execution_dir(main, station)
        local = planning_store.execution_dir(dest, station)
        if not canonical.is_dir() or os.path.lexists(local):
            continue
        local.parent.mkdir(parents=True, exist_ok=True)
        os.symlink(os.path.realpath(canonical), local)
        made.append(local)
    return made


def list_workspaces(
    *,
    bookkeeping: Path | None = None,
) -> tuple[WorkspaceRecord, ...]:
    """CAP-105: cheap enumeration — bookkeeping only, no per-worktree git."""
    bookkeeping = bookkeeping if bookkeeping is not None else default_bookkeeping_path()
    return load_bookkeeping(bookkeeping)


def _worktree_empty(wt: Path) -> bool:
    """Story 246.2: a worktree directory that exists and holds no entries is empty."""
    if not wt.is_dir():
        return False
    try:
        next(wt.iterdir())
    except StopIteration:
        return True
    except OSError:
        return False
    return False


def _worktree_dirty(wt: Path) -> bool:
    # Pinned, not read from config (Story 69.1 review 1): `status.showUntrackedFiles=no` hid an
    # untracked file and a submodule `ignore=all` hid a submodule's local commit -- both then read
    # as clean. Marshal's `has_uncommitted_changes` pins the same way.
    result = _git_ok(
        "-c", "status.showUntrackedFiles=normal", "status", "--porcelain", "--ignore-submodules=none", cwd=wt
    )
    if result.returncode != 0:
        detail = (result.stderr or result.stdout or "").strip()
        raise WorkspaceError(f"git status --porcelain failed in {wt} (exit {result.returncode}): {detail}")
    return bool((result.stdout or "").strip())


def _source_ref(source: str) -> str:
    """A recorded source as git must read it: ``origin/<b>`` as ``refs/remotes/origin/<b>``, anything else (a full
    ref, a sha, a local branch) unchanged. Git resolves a short name to a local branch or tag of that name before
    ``refs/remotes/<name>``; past a stray ``origin/main`` at an unmerged tip, ``clean --merged-only`` read the
    branch as merged, removed the worktree and deleted the branch (Story 70.1, CAP-158)."""
    return f"refs/remotes/{source}" if source.startswith("origin/") else source


def _branch_ref(branch: str) -> str:
    """A workspace branch as git must read it, ``refs/heads/<branch>``: a tag named like it never stands in. A
    record's branch is always the slug ``start`` created, so a slug that itself begins ``refs/`` is prefixed too
    (``worktree add -b refs/heads/x`` makes ``refs/heads/refs/heads/x``), as ``_archive_worktree`` does."""
    return f"refs/heads/{branch}"


def _ahead_behind(wt: Path, source: str, branch: str) -> tuple[int, int]:
    """Return (ahead, behind) of *branch* vs *source* via ``rev-list --left-right``.

    ``git rev-list --left-right --count <source>...<branch>``: left = behind,
    right = ahead (commits on branch not in source). Both by full refname (Story 70.1).
    """
    range_spec = f"{_source_ref(source)}...{_branch_ref(branch)}"
    result = _git_ok("rev-list", "--left-right", "--count", range_spec, cwd=wt)
    if result.returncode != 0:
        detail = (result.stderr or result.stdout or "").strip()
        raise WorkspaceError(
            f"git rev-list --left-right --count {range_spec} failed in {wt} (exit {result.returncode}): {detail}"
        )
    parts = (result.stdout or "").strip().split()
    if len(parts) != 2:
        raise WorkspaceError(f"unexpected rev-list output in {wt}: {result.stdout!r}")
    # left = commits reachable from source not in branch → behind
    # right = commits reachable from branch not in source → ahead
    try:
        behind, ahead = int(parts[0]), int(parts[1])
    except ValueError as exc:
        raise WorkspaceError(f"unexpected rev-list counts in {wt}: {parts!r}") from exc
    return ahead, behind


def _unreachable_status(record: WorkspaceRecord, message: str) -> WorkspaceStatus:
    return WorkspaceStatus(
        slug=record.slug,
        path=record.path,
        branch=record.branch,
        source=record.source,
        dirty=None,
        ahead=None,
        behind=None,
        merged=None,
        error=message,
    )


def status_of(record: WorkspaceRecord, *, root: Path) -> WorkspaceStatus:
    """CAP-106: live dirty / ahead / behind / merged for one owned record.

    Missing path / git failure → ``error`` set (never raises) so a multi-row
    ``status`` can still report reachable siblings.
    """
    wt = Path(record.path)
    try:
        is_dir = wt.is_dir()
    except OSError as exc:
        return _unreachable_status(record, str(exc))
    if not is_dir:
        return _unreachable_status(
            record,
            f"path missing or not a directory: {record.path}",
        )
    try:
        dirty = _worktree_dirty(wt)
        ahead, behind = _ahead_behind(wt, record.source, record.branch)
        merged = _branch_landed(root, record.branch, record.source)
    except WorkspaceError as exc:
        return _unreachable_status(record, str(exc))
    return WorkspaceStatus(
        slug=record.slug,
        path=record.path,
        branch=record.branch,
        source=record.source,
        dirty=dirty,
        ahead=ahead,
        behind=behind,
        merged=merged,
    )


def status_workspaces(
    slug: str | None = None,
    *,
    root: Path | None = None,
    bookkeeping: Path | None = None,
) -> tuple[WorkspaceStatus, ...]:
    """CAP-106: pay per-worktree git cost for owned worktrees (optional slug filter)."""
    root = root if root is not None else repo_root()
    bookkeeping = bookkeeping if bookkeeping is not None else default_bookkeeping_path()
    records = list_workspaces(bookkeeping=bookkeeping)
    if slug is not None:
        if not slug:
            raise WorkspaceError("invalid slug ''")
        matches = [r for r in records if r.slug == slug]
        if not matches:
            raise WorkspaceError(f"workspace {slug!r} not in bookkeeping")
        if len(matches) > 1:
            raise WorkspaceError(f"ambiguous slug {slug!r}: {len(matches)} bookkeeping rows")
        records = tuple(matches)
    return tuple(status_of(r, root=root) for r in records)


def _rev_merged_into(root: Path, rev: str, into: str, *, label: str) -> bool:
    """True when ``rev`` (a full ref or a sha; ``label`` names it in errors) is an ancestor of ``into``.

    A target naming a remote-tracking ref (``<remote>/<b>`` for a configured remote, or ``refs/remotes/...``) is
    compared by the commit that exact ref names (``_source_commit``), never by the name: when the ref is missing, git
    would read the name as a local branch or tag (Story 13.6 reviews: ``refs/heads/refs/remotes/origin/main`` proved
    an unlanded branch merged, and a workspace slugged like its source compared against itself). Any other target (a
    local branch, a sha) is passed as recorded, and a revision like ``origin/main~2`` through ``_source_ref`` as
    ``refs/remotes/origin/main~2``, so a local ref named ``origin/main`` never stands in (Story 70.1, review 7).
    """
    target = _source_ref(into)  # an ``origin/<b>~N`` revision stays under refs/remotes/, as before (Story 70.1)
    if _remote_tracking_name(into, root=root) is not None:
        resolved = _source_commit(into, root=root)
        if resolved is None:
            raise WorkspaceError(
                f"git merge-base --is-ancestor {label} {into} failed: {into} does not resolve to a remote-tracking ref"
            )
        target = resolved
    result = _git_ok("merge-base", "--is-ancestor", rev, target, cwd=root)
    if result.returncode == 0:
        return True
    if result.returncode == 1:
        return False
    detail = (result.stderr or result.stdout or "").strip()
    raise WorkspaceError(f"git merge-base --is-ancestor {label} {into} failed (exit {result.returncode}): {detail}")


def _branch_merged_into(root: Path, branch: str, into: str) -> bool:
    """True when ``branch`` is an ancestor of ``into`` (already merged). Both by full refname (Story 70.1).

    A branch whose tip is ``into`` is an ancestor of itself, so a fresh branch with no unique commits counts as
    merged. ``clean --merged-only`` archives that worktree."""
    return _rev_merged_into(root, _branch_ref(branch), into, label=branch)


def _landing_refs(source: str) -> tuple[str, ...]:
    """Where a workspace's branch counts as landed: its recorded source and, when that is not the trunk, the trunk.

    Story 13.6 (CAP-157 amended): ``start --from <branch>`` records that branch, which stops moving once the work
    lands on ``main``; judged against it alone, a landed stacked workspace read ``unmerged`` and ``clean`` refused it.
    The trunk is read like any ``origin/<b>`` source: by the commit its remote-tracking ref names (CAP-158).
    """
    return (source,) if source == _DEFAULT_FROM else (source, _DEFAULT_FROM)


def _rev_landed(root: Path, rev: str, source: str, *, label: str) -> bool:
    """True when ``rev`` is an ancestor of the recorded source or of the trunk (Story 13.6).

    The source is asked first and keeps its errors. The trunk only ever adds a landing: one git cannot resolve (a
    repo-set member with no ``origin/main``) answers "not landed there", never an error the source did not raise.
    """
    try:
        if _rev_merged_into(root, rev, source, label=label):
            return True
        source_error: WorkspaceError | None = None
    except WorkspaceError as exc:
        source_error = exc
    for trunk in _landing_refs(source)[1:]:
        try:
            if _rev_merged_into(root, rev, trunk, label=label):
                return True
        except WorkspaceError:
            pass
    if source_error is not None:
        raise source_error
    return False


def _branch_landed(root: Path, branch: str, source: str) -> bool:
    """True when ``branch`` is an ancestor of the recorded source or of the trunk (Story 13.6)."""
    return _rev_landed(root, _branch_ref(branch), source, label=branch)


_UNBORN_HEAD = "0" * 40


def _registered_head(root: Path, wt: Path) -> tuple[str, bool] | None:
    """The HEAD the repository records for worktree ``wt`` and whether it names a branch, or None when it lists none.

    Read from the root (``worktree list --porcelain -z``), it survives a worktree whose ``.git`` link is broken, where
    ``rev-parse HEAD`` inside the worktree fails (Story 13.6 review 3). An
    unborn HEAD reads as forty zeros with a ``branch`` line; zeros without one is a HEAD file git could not read
    (review 4). A listing git cannot give raises, so no caller mistakes it for "not listed".
    """
    listed = _git_bytes("worktree", "list", "--porcelain", "-z", cwd=root)
    if listed.returncode != 0:
        detail = os.fsdecode(listed.stderr or b"").strip()
        raise WorkspaceError(f"git worktree list --porcelain -z failed (exit {listed.returncode}): {detail}")
    try:
        want = os.path.realpath(wt)
    except ValueError as exc:  # a NUL in a hand-edited record's path (review 11)
        raise WorkspaceError(f"cannot resolve worktree path {wt!r}: {exc}") from exc
    current: str | None = None
    head: str | None = None
    on_branch = False
    for field in [*listed.stdout.split(b"\0"), b""]:
        line = os.fsdecode(field)
        if line.startswith("worktree "):
            try:
                current = os.path.realpath(line[len("worktree ") :])
            except ValueError:
                current = None
            head, on_branch = None, False
        elif line.startswith("HEAD "):
            head = line[len("HEAD ") :].strip()
        elif line.startswith("branch "):
            on_branch = True
        elif not line:
            if current == want and head is not None:
                return head, on_branch
            current, head, on_branch = None, None, False
    return None


def _worktree_head_landed(record: WorkspaceRecord, *, root: Path) -> bool:
    """True when the worktree directory is gone, or its HEAD is landed like its branch (Story 13.6 reviews).

    A detached HEAD can carry commits its branch does not. Removing such a worktree because the branch landed
    would leave them on no ref, so ``--merged-only`` and the preserve-tag check ask about HEAD too. HEAD is read as
    the repository records it (``worktree list --porcelain``), so a broken ``.git`` link still names its commit; an
    unborn HEAD (zeros with a branch line) names none. Any HEAD git cannot read or place, and a listing git cannot
    give, count as not landed. A directory that is gone answers True here; its callers judge it with
    ``_gone_branch_landed`` instead (reviews 7 and 8).
    """
    wt = Path(record.path)
    if not wt.is_dir():
        return True
    try:
        registered = _registered_head(root, wt)
    except WorkspaceError:
        return False
    if registered is None:
        try:
            head = _commit_of("HEAD", cwd=wt)
        except ValueError, OSError:  # a path git cannot be run in, or cannot enter (reviews 12 and 13)
            return False
        if head is None:
            return False
    else:
        head, on_branch = registered
        if head == _UNBORN_HEAD:
            return on_branch
    try:
        return _rev_landed(root, head, record.source, label="HEAD")
    except WorkspaceError:
        return False


def _admin_dir(root: Path, wt: Path) -> Path | None:
    """The ``.git/worktrees/<id>`` directory git keeps for worktree ``wt``, found by its ``gitdir`` back-pointer."""
    common = _git_bytes("rev-parse", "--git-common-dir", cwd=root)  # bytes: the path may not be UTF-8 (review 11)
    if common.returncode != 0:
        return None
    base = Path(os.fsdecode(common.stdout.strip()))
    base = base if base.is_absolute() else root / base
    try:
        want = os.path.realpath(wt / ".git")
    except ValueError:  # a NUL in a hand-edited record's path: no admin directory can match it
        return None
    try:
        entries = sorted((base / "worktrees").iterdir())
    except OSError:
        return None
    for entry in entries:
        try:
            pointer = os.fsdecode((entry / "gitdir").read_bytes()).strip()
        except OSError:
            continue
        # A relative pointer (worktree.useRelativePaths) is relative to the admin directory itself (review 9).
        try:
            resolved = os.path.realpath(os.path.join(entry, pointer))
        except ValueError:  # a NUL in a damaged pointer file: no match, never a crash of the sweep (review 10)
            continue
        if resolved == want:
            return entry
    return None


def _holds_per_worktree_refs(root: Path, wt: Path) -> bool:
    """Whether git keeps ``refs/worktree/*`` or ``refs/bisect/*`` for worktree ``wt``; unknown counts as yes.

    Removing the registration deletes them with it, so a commit only they hold would be lost (Story 13.6 review 8;
    CAP-157's proof refuses a present worktree with them for the same reason).
    """
    admin = _admin_dir(root, wt)
    if admin is None:
        return True
    listed = _git_bytes(
        f"--git-dir={admin}", "for-each-ref", "--format=%(refname)", "refs/worktree/", "refs/bisect/", cwd=root
    )  # bytes: a ref name git prints that is not UTF-8 is a ref, never a crash of the sweep (review 9)
    return listed.returncode != 0 or bool(listed.stdout.strip())


def _recorded_head_landed_or_absent(record: WorkspaceRecord, *, root: Path) -> bool:
    """For a missing directory: True when git records no HEAD for it, an unborn one, or one that is landed, and no
    per-worktree ref."""
    try:
        registered = _registered_head(root, Path(record.path))
    except WorkspaceError:
        return False
    if registered is None:
        return True
    if _holds_per_worktree_refs(root, Path(record.path)):
        return False
    head, on_branch = registered
    if head == _UNBORN_HEAD:
        return on_branch
    try:
        return _rev_landed(root, head, record.source, label="HEAD")
    except WorkspaceError:
        return False


def _gone_branch_landed(record: WorkspaceRecord, *, root: Path) -> bool:
    """Whether a workspace whose directory is gone has landed: on its source as before this story, or on the trunk
    only when the HEAD git still records for it is landed too (Story 13.6 review 7).

    A directory deleted by hand is out of this story's scope (operator ruling, 2026-10-23), so its verdict never
    loses what the baseline kept: a stacked branch landed through the trunk with a recorded HEAD detached past it
    gets the baseline's answer (not merged, or the source's error), and its record stays.
    """
    try:
        if _branch_merged_into(root, record.branch, record.source):
            return True
        source_error: WorkspaceError | None = None
    except WorkspaceError as exc:
        source_error = exc
    for trunk in _landing_refs(record.source)[1:]:
        try:
            on_trunk = _branch_merged_into(root, record.branch, trunk)
        except WorkspaceError:
            on_trunk = False
        if on_trunk and _recorded_head_landed_or_absent(record, root=root):
            return True
    if source_error is not None:
        raise source_error
    return False


def _branch_merged_into_or_unlanded(root: Path, branch: str, into: str) -> bool:
    """Like ``_branch_landed``, but an unprovable source counts as not merged (Story 85.5)."""
    try:
        return _branch_landed(root, branch, into)
    except WorkspaceError:
        return False


#: Reinstallable pixi dirs, relative to a worktree root: the environments
#: (rebuilt from `pixi.lock`) and the path-dependency build cache (rebuilt on
#: demand). They run to ~13 GB and 1-2 GB in a worktree that has run
#: `pr-preflight`, so an archive leaves them out; every other file under
#: `.pixi/` (the tracked `config.toml`) still archives (Story 68.1, CAP-155).
REINSTALLABLE_ENV_DIRS: tuple[str, ...] = (".pixi/envs", ".pixi/solve-group-envs", ".pixi/bld")


def _without_reinstallable_envs(arcroot: str):
    """A ``tarfile`` filter dropping ``REINSTALLABLE_ENV_DIRS`` (and everything
    beneath them) from an archive whose members are rooted at ``arcroot``."""
    prefixes = tuple(f"{arcroot}/{d}" for d in REINSTALLABLE_ENV_DIRS)

    def _filter(info: tarfile.TarInfo) -> tarfile.TarInfo | None:
        name = info.name
        if any(name == p or name.startswith(p + "/") for p in prefixes):
            return None
        return info

    return _filter


#: A git-ignored path under one of these prefixes that is a real file or directory -- not a
#: backlink symlink -- can hold Tier-3 work (story drafts, sprint feeds) that exists nowhere
#: else, so it forces a tarball (Story 69.1 review 1).
_IGNORED_WORK_PREFIXES: tuple[str, ...] = ("_bmad-output/",)
#: How many git-ignored paths (and skip-journal lines) a note lists before it counts the rest.
_NOTE_IGNORED_LIMIT = 200
#: The pre-push gate's per-worktree skip journal (CAP-156): a note copies its lines, since the
#: file itself is git-ignored and goes with the worktree (Story 69.1 review 2).
_SKIP_JOURNAL = Path(".steward/preflight-skips.log")


def _unregister_worktree(root: Path, path: str | Path) -> None:
    """Drop git's registration of the one worktree at ``path`` (its directory gone or moved aside).

    Story 13.6 review 8: a bare ``git worktree prune`` drops every registration whose directory is missing, so cleaning
    one workspace pruned another's, and with it the commits only that registration's HEAD or per-worktree refs held.
    ``remove --force`` touches this path alone; a path git does not list is a no-op, and a locked registration stays,
    as ``prune`` always left it (review 9: a second ``--force`` overrode the lock).
    """
    try:  # output unread: it may echo a non-UTF-8 path (review 10)
        _git_bytes("worktree", "remove", "--force", os.fspath(path), cwd=root)
    except ValueError:  # a NUL in a hand-edited record's path: git never registered it (review 11)
        return


def _git_bytes(*args: str, cwd: Path) -> subprocess.CompletedProcess[bytes]:
    """``_git_ok`` without text decoding, for NUL-separated (``-z``) output whose paths need
    not be valid UTF-8 -- one such name crashed the whole sweep (Story 69.1 review 2)."""
    return subprocess.run(["git", *args], cwd=cwd, check=False, capture_output=True)


def _commit_of(ref: str, *, cwd: Path) -> str | None:
    """``ref``'s commit, or None when git cannot resolve it."""
    result = _git_ok("rev-parse", "--verify", "--end-of-options", f"{ref}^{{commit}}", cwd=cwd)
    return result.stdout.strip() if result.returncode == 0 else None


def _source_commit(source: str, *, root: Path) -> str | None:
    """The commit ``source`` names when git resolves it to a remote-tracking ref, else None.
    A short name like ``origin/main`` resolves to a local branch or tag of that name first,
    with a warning that config can switch off and a locale can reword; so the proof asks git
    which ref won (``--symbolic-full-name``) -- only one under ``refs/remotes/`` is a landing
    (Story 69.1 reviews 1 and 2). ``origin/<b>`` is asked for by its full refname, so a shadow
    no longer turns a provable landing into a tarball (Story 70.1).

    Story 13.6 review 2: the full refname is looked up exactly (``show-ref --verify``), never through git's name
    lookup. ``rev-parse`` falls through to ``refs/heads/refs/remotes/<b>`` when the remote-tracking ref is missing,
    and when both exist it prints only "ambiguous" with exit 0, so a real landing read as unresolvable. Review 3: any
    configured remote counts, not only ``origin`` (``_remote_tracking_name``)."""
    name = _remote_tracking_name(source, root=root)
    if name is None:
        return None
    found = _git_bytes("show-ref", "--verify", "--hash", name, cwd=root)  # bytes: its error echoes the name
    sha = os.fsdecode(found.stdout.strip())
    if found.returncode != 0 or not sha or "\n" in sha:
        return None
    return _commit_of(sha, cwd=root)


def _remote_names(root: Path) -> frozenset[str]:
    """The repository's configured remotes; ``origin`` alone when git cannot list them."""
    listed = _git_bytes("remote", cwd=root)  # bytes: a remote named in non-UTF-8 never crashes a check (review 10)
    if listed.returncode != 0:
        return frozenset({"origin"})
    return frozenset(os.fsdecode(line.strip()) for line in listed.stdout.splitlines() if line.strip())


def _remote_tracking_name(source: str, *, root: Path) -> str | None:
    """The full remote-tracking refname ``source`` means, or None when it names no remote-tracking ref.

    ``refs/remotes/...`` as written, ``remotes/...`` under ``refs/``, or ``<remote>/<b>`` for ``origin`` (always, as
    ``_source_ref`` and CAP-158 read it) or any configured remote that prefixes the source up to a ``/`` (Story 13.6
    reviews 3 and 4: ``upstream/main`` and ``team/fork/main`` proved landings before this story and must still; the
    refname is ``refs/remotes/<source>`` whichever remote matches). A name that is not a valid refname -- a revision
    such as ``origin/main~2`` -- is None, so it is read through ``_source_ref``, as at the baseline.
    """
    if source.startswith("refs/remotes/"):
        full = source
    elif source.startswith("remotes/"):
        full = f"refs/{source}"
    else:
        remotes = _remote_names(root) | {"origin"}
        if not any(source.startswith(f"{r}/") and len(source) > len(r) + 1 for r in remotes):
            return None
        full = f"refs/remotes/{source}"
    if _git_ok("check-ref-format", full, cwd=root).returncode != 0:
        return None
    return full


def default_flags_path() -> Path:
    """The flag tree under this checkout's root: ``pyforge.core.cutover_root.LOCAL_DEV_RELATIVE`` (Story 123.2)."""
    return repo_root() / LOCAL_DEV_RELATIVE


def workspace_preserve_tag_enabled(*, flags_path: Path | None = None) -> bool:
    """Story 85.5: whether ``clean`` parks unlanded commits as a preserve tag first."""
    path = flags_path if flags_path is not None else default_flags_path()
    return read_boolean(WORKSPACE_PRESERVE_TAG_FLAG, default=False, flags_path=path)


def _feed_story_key(raw: str | None) -> str | None:
    if not raw:
        return None
    m = re.match(r"^(\d+)-(\d+)([a-z])?$", raw)
    if m:
        suffix = m.group(3) or ""
        return f"{m.group(1)}.{m.group(2)}{suffix}"
    return raw


def _story_key_from_branch(branch: str) -> str | None:
    seg = branch.split("/")[-1]
    m = re.search(r"-(%s)-(\d+)-(\d+)" % "|".join(STATIONS), seg)
    if m:
        return f"{m.group(2)}-{m.group(3)}"
    m = re.match(r"(?:story-)?([a-z]?\d+)[-.](\d+)[a-z]?(?:-|$)", seg)
    return f"{m.group(1)}-{m.group(2)}" if m else None


def _preserve_project_slug(record: WorkspaceRecord) -> str | None:
    branch = record.branch
    m = re.match(r"dispatch/pyforge-([a-z]+)/", branch)
    if m:
        return f"pyforge-{m.group(1)}"
    m = re.search(r"-(%s)-\d+-\d+" % "|".join(STATIONS), branch)
    if m:
        return f"pyforge-{m.group(1)}"
    return None


def _preserve_ref_parts(record: WorkspaceRecord) -> tuple[str | None, str | None]:
    """Return ``(project_slug, feed_story_key)`` for ``render_preserve_ref``, or unbound."""
    raw_story = _story_key_from_branch(record.branch)
    feed_story = _feed_story_key(raw_story)
    project = _preserve_project_slug(record)
    if project and feed_story:
        return project, feed_story
    return None, None


@dataclass(frozen=True)
class _PreserveParkOutcome:
    refname: str
    preserve_tag: str
    pushed: bool
    debt: str | None


@dataclass(frozen=True)
class ArchiveWorktreeResult:
    """Outcome of ``_archive_worktree`` — archive path, branch disposition, preserve metadata."""

    archive_path: Path
    branch_kept: bool
    preserve_tag: str | None = None
    preserve_debt: str | None = None
    host_local: bool = False
    failed: bool = False
    failure_reason: str | None = None


def _park_unlanded_preserve(
    record: WorkspaceRecord,
    *,
    wt: Path,
    root: Path,
) -> _PreserveParkOutcome:
    """Write a local ``preserve/…/workspace-<sha8>`` tag; push or record debt (Story 85.5)."""
    try:
        commit = snapshot_worktree_commit(wt)
    except PreserveGitError as exc:
        raise WorkspaceError(f"preserve snapshot failed: {exc}") from exc
    if commit is None:
        head = _commit_of("HEAD", cwd=wt)
        if head is None:
            raise WorkspaceError("preserve snapshot failed: cannot read HEAD")
        commit = head
    project, story = _preserve_ref_parts(record)
    refname = render_preserve_ref(
        commit_sha=commit,
        producer="workspace",
        project_slug=project,
        story_key=story,
    )
    source = normalize_ref(record.branch)
    trailers = PreserveTrailers(
        producer="workspace",
        provenance="machine",
        reason=f"steward workspace clean {record.slug!r}",
        source=source,
        run="",
        journal="",
        commit=commit,
    )
    try:
        tagged = tag_preserve(root, refname=refname, commit=commit, trailers=trailers)
    except (PreserveRefError, PreserveGitError) as exc:
        raise WorkspaceError(f"preserve tag refused: {exc}") from exc
    preserve_tag = short_ref_name(tagged.refname)
    pushed = False
    debt: str | None = None
    try:
        push_result = push_preserve_ref(root, tagged.refname, purge_list_path=default_purge_list_path(root))
        pushed = push_result.pushed
        if not pushed:
            debt = "; ".join(f.message for f in push_result.findings) or "content gate refused push"
    except PreserveGitError as exc:
        debt = str(exc)
    return _PreserveParkOutcome(tagged.refname, preserve_tag, pushed, debt)


def _git_ignored_relative_paths(wt: Path) -> list[str]:
    listed = _git_bytes("-c", "status.showUntrackedFiles=normal", "status", "--ignored", "--porcelain", "-z", cwd=wt)
    if listed.returncode != 0:
        raise WorkspaceError("could not list git-ignored paths for host-local archive")
    raw_ignored = [entry[3:] for entry in listed.stdout.split(b"\0") if entry.startswith(b"!! ")]
    return [raw.decode("utf-8", "backslashreplace") for raw in raw_ignored]


def _write_host_local_ignored_tarball(wt: Path, archive_path: Path, *, arcname: str) -> None:
    """Tar only git-ignored paths (Story 85.5); empty when there are none."""
    ignored = _git_ignored_relative_paths(wt)
    if not ignored:
        archive_path.write_text(
            f"workspace host-local archive: no git-ignored paths under {wt}\n",
            encoding="utf-8",
            errors="surrogateescape",
        )
        return
    with tarfile.open(archive_path, "w:gz") as tar:
        for rel in ignored:
            path = wt / rel.rstrip("/")
            if path.is_symlink() or not path.exists():
                continue
            tar.add(path, arcname=f"{arcname}/{rel}", recursive=path.is_dir())


def _landed_note_text(record: WorkspaceRecord, *, root: Path, stamp: str) -> str | None:
    """Story 69.1 (CAP-157): the note a worktree leaves instead of a tarball, or None when git
    cannot prove it holds nothing unlanded -- then it archives exactly as CAP-155 does. The
    proof, all of it (review 1 found each gap by probe):

    - ``status --porcelain`` is empty, pinned against config (``_worktree_dirty``);
    - no index entry is marked skip-worktree or assume-unchanged (``ls-files -v``) -- both hide
      an edited file from ``status``;
    - HEAD and the recorded branch (when it exists) are both ancestors of one landing ref -- the
      source or, for a workspace started from another branch, the trunk (Story 13.6) -- that
      resolves to a remote-tracking ref: cleanup deletes the branch, not HEAD, so a detached HEAD
      proves nothing about the branch;
    - no gitlink (a submodule's own ignored files would go unnamed) and no per-worktree ref
      (``refs/worktree/``, ``refs/bisect/``) that could hold a commit nothing else does;
    - the git-ignored listing succeeds with no warning naming a path under ``_bmad-output/`` (git
      leaves a directory it cannot open out of the listing, with only a warning; Story 13.7), and
      none of it is Tier-3 work under ``_bmad-output/`` other than a backlink symlink.

    Any command that fails, answers ambiguously, or prints what cannot be decoded is no proof
    (review 2: a non-UTF-8 ignored name crashed the sweep). Raises only if git cannot be
    launched at all, which the sweep reports as an error row and keeps the record."""
    wt = Path(record.path)
    try:
        return _landed_note_body(record, wt=wt, root=root, stamp=stamp)
    except WorkspaceError, ValueError:
        return None


@dataclass(frozen=True)
class _LandedProof:
    """What CAP-157's proof found for a worktree; ``tier3`` names real git-ignored paths under ``_bmad-output/``."""

    head_sha: str
    landing_ref: str
    source_sha: str
    ignored: list[str]
    tier3: list[str]
    journal: list[str]


def _landed_proof(record: WorkspaceRecord, *, wt: Path, root: Path) -> _LandedProof | str:
    """CAP-157's proof for ``wt``, or why there is none. Tier-3 paths are found, not refused: the note refuses them
    and ``--delete`` moves them to the main checkout (Story 13.7). ``not-merged`` is only a HEAD or branch on no
    landing ref; every other failure names its own cause (it was all ``not-merged`` before)."""
    if _worktree_dirty(wt):
        return "dirty"
    flags = _git_ok("ls-files", "-v", cwd=wt)
    if flags.returncode != 0 or any(
        line[:1].islower() or line[:1] == "S" for line in (flags.stdout or "").splitlines()
    ):
        return "dirty"
    staged = _git_ok("ls-files", "--stage", cwd=wt)
    if staged.returncode != 0:
        return "index listing failed"
    if any(line.startswith("160000 ") for line in (staged.stdout or "").splitlines()):
        return "holds a submodule"
    local_refs = _git_ok("for-each-ref", "--format=%(refname)", "refs/worktree/", "refs/bisect/", cwd=wt)
    if local_refs.returncode != 0:
        return "per-worktree ref listing failed"
    if (local_refs.stdout or "").strip():
        return "holds per-worktree refs"
    head_sha = _commit_of("HEAD", cwd=wt)
    if head_sha is None:
        return "HEAD unreadable"
    tips = [head_sha]
    if _git_ok("rev-parse", "--verify", "--quiet", f"refs/heads/{record.branch}", cwd=root).returncode == 0:
        branch_sha = _commit_of(f"refs/heads/{record.branch}", cwd=root)
        if branch_sha is None:
            return "branch unreadable"
        tips.append(branch_sha)
    # Story 13.6: the source, then the trunk; the first that resolves under refs/remotes/ and holds every tip.
    landed_on: tuple[str, str] | None = None
    for ref in _landing_refs(record.source):
        ref_sha = _source_commit(ref, root=root)
        if ref_sha is None:
            continue
        if all(_git_ok("merge-base", "--is-ancestor", tip, ref_sha, cwd=root).returncode == 0 for tip in tips):
            landed_on = (ref, ref_sha)
            break
    if landed_on is None:
        return "not-merged"
    landing_ref, source_sha = landed_on
    listed = _git_bytes("-c", "status.showUntrackedFiles=normal", "status", "--ignored", "--porcelain", "-z", cwd=wt)
    if listed.returncode != 0:
        return "git-ignored listing failed"
    # git leaves a directory it cannot open out of the listing, with only a warning and exit 0. Under _bmad-output/
    # it could hold Tier-3 work that would go with the worktree, so that warning is no proof (Story 13.7 reviews 1
    # and 2); anywhere else it is ignored content, which goes with the worktree as at the baseline.
    work_prefixes = tuple(prefix.encode() for prefix in _IGNORED_WORK_PREFIXES)
    warned = [line.strip() for line in listed.stderr.splitlines() if any(p in line for p in work_prefixes)]
    if warned:
        return f"git-ignored listing failed: {_shown(os.fsdecode(warned[0]))}"
    raw_ignored = [entry[3:] for entry in listed.stdout.split(b"\0") if entry.startswith(b"!! ")]
    tier3 = [
        os.fsdecode(raw.rstrip(b"/"))
        for raw in raw_ignored
        if raw.startswith(work_prefixes) and not (wt / os.fsdecode(raw.rstrip(b"/"))).is_symlink()
    ]
    ignored = [raw.decode("utf-8", "backslashreplace") for raw in raw_ignored]
    journal: list[str] = []
    journal_path = wt / _SKIP_JOURNAL
    if journal_path.is_file() and not journal_path.is_symlink():
        try:
            journal = journal_path.read_text(encoding="utf-8", errors="backslashreplace").splitlines()
        except OSError:
            return "skip journal unreadable"
    return _LandedProof(head_sha, landing_ref, source_sha, ignored, tier3, journal)


def _landed_note_body(record: WorkspaceRecord, *, wt: Path, root: Path, stamp: str) -> str | None:
    proof = _landed_proof(record, wt=wt, root=root)
    if isinstance(proof, str) or proof.tier3:
        return None
    head_sha, landing_ref, source_sha = proof.head_sha, proof.landing_ref, proof.source_sha
    ignored, journal = proof.ignored, proof.journal
    shown = ignored[:_NOTE_IGNORED_LIMIT]
    lines = [
        f"workspace {record.slug!r} cleaned {stamp}: nothing unlanded, so no archive was kept (Story 69.1).",
        f"branch: {record.branch}",
        f"path: {record.path}",
        f"HEAD: {head_sha}",
        f"on source: {landing_ref} at {source_sha}",
        *([f"recorded source: {record.source}"] if landing_ref != record.source else []),
        "working tree: clean (no tracked change, no untracked file, no hidden index entry)",
        f"git-ignored paths not kept ({len(ignored)}):",
        *(f"  {path}" for path in shown),
    ]
    if len(ignored) > len(shown):
        lines.append(f"  ... and {len(ignored) - len(shown)} more")
    if journal:
        lines.append(f"pre-push skip journal ({_SKIP_JOURNAL}), copied ({len(journal)} line(s)):")
        lines.extend(f"  {line}" for line in journal[-_NOTE_IGNORED_LIMIT:])
    return "\n".join(lines) + "\n"


def _archive_worktree(
    record: WorkspaceRecord,
    *,
    root: Path,
    archive_dir: Path,
    preserve_tag_enabled: bool | None = None,
) -> ArchiveWorktreeResult:
    """Archive-not-delete: tar the tree, then ``git worktree remove``.

    A worktree git proves already landed keeps a ``.landed.txt`` note instead
    of a tar (Story 69.1, CAP-157): there is no unlanded content to archive.
    Story 85.5: when ``preserve_tag_enabled``, an unlanded branch is tagged
    through ``pyforge.core.preserve_refs`` before remove; the tarball holds
    only git-ignored bytes (host-local). A tag that cannot be written keeps
    the worktree and reports ``branch_kept`` with the reason.
    """
    try:
        archive_dir.mkdir(parents=True, exist_ok=True)
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        safe = record.slug.replace("/", "-")
        wt = Path(record.path)
        note = _landed_note_text(record, root=root, stamp=stamp) if wt.is_dir() else None
        preserve_on = False
        unlanded_branch = False
        preserve_meta: _PreserveParkOutcome | None = None
        if note is None and wt.is_dir():
            preserve_on = workspace_preserve_tag_enabled() if preserve_tag_enabled is None else preserve_tag_enabled
            unlanded_branch = not (
                _branch_merged_into_or_unlanded(root, record.branch, record.source)
                and _worktree_head_landed(record, root=root)
            )
            if preserve_on and unlanded_branch:
                try:
                    preserve_meta = _park_unlanded_preserve(record, wt=wt, root=root)
                except WorkspaceError as exc:
                    return ArchiveWorktreeResult(
                        archive_path=archive_dir / f"{safe}-{stamp}.preserve-failed.txt",
                        branch_kept=True,
                        failed=True,
                        failure_reason=str(exc),
                    )

        host_local = False
        if note is not None:
            archive_path = archive_dir / f"{safe}-{stamp}.landed.txt"
            # A path or name git stored as non-UTF-8 bytes is written back as those bytes, never a crash (review 9).
            archive_path.write_text(note, encoding="utf-8", errors="surrogateescape")
        elif wt.is_dir():
            if preserve_on and unlanded_branch:
                archive_path = archive_dir / f"{safe}-{stamp}.host-local.tar.gz"
                host_local = True
                try:
                    _write_host_local_ignored_tarball(wt, archive_path, arcname=wt.name)
                except BaseException as exc:
                    archive_path.unlink(missing_ok=True)
                    if isinstance(exc, (OSError, tarfile.TarError, WorkspaceError)):
                        raise WorkspaceError(f"could not archive {record.path}: {exc}") from exc
                    raise
            else:
                archive_path = archive_dir / f"{safe}-{stamp}.tar.gz"
                try:
                    with tarfile.open(archive_path, "w:gz") as tar:
                        tar.add(wt, arcname=wt.name, filter=_without_reinstallable_envs(wt.name))
                except BaseException as exc:
                    archive_path.unlink(missing_ok=True)
                    if isinstance(exc, (OSError, tarfile.TarError)):
                        raise WorkspaceError(f"could not archive {record.path}: {exc}") from exc
                    raise
        else:
            archive_path = archive_dir / f"{safe}-{stamp}.missing.txt"
            archive_path.write_text(
                f"workspace {record.slug!r} path missing at clean: {record.path}\n",
                encoding="utf-8",
                errors="surrogateescape",
            )

        if wt.is_dir():
            # Story 117.24: the next ``start`` copies these into its new worktree.
            _copy_mypy_caches_noting_failures(wt, root, verb="clean")
        if wt.exists():
            result = _git_ok("worktree", "remove", "--force", str(wt), cwd=root)
            if result.returncode != 0:
                retired = archive_dir / f"{safe}-{stamp}-dir"
                try:
                    shutil.move(str(wt), str(retired))
                except OSError as exc:
                    raise WorkspaceError(
                        f"could not archive {record.path}: git remove failed "
                        f"({(result.stderr or '').strip()}) and move failed ({exc})"
                    ) from exc
                _unregister_worktree(root, wt)
        else:
            _unregister_worktree(root, wt)

        branch_kept = False
        if _git_ok("rev-parse", "--verify", "--quiet", f"refs/heads/{record.branch}", cwd=root).returncode == 0:
            if _branch_merged_into_or_unlanded(root, record.branch, record.source):
                _git_ok("branch", "-D", record.branch, cwd=root)
            else:
                branch_kept = True
        return ArchiveWorktreeResult(
            archive_path=archive_path,
            branch_kept=branch_kept,
            preserve_tag=preserve_meta.preserve_tag if preserve_meta else None,
            preserve_debt=preserve_meta.debt if preserve_meta and preserve_meta.debt else None,
            host_local=host_local,
        )
    except OSError as exc:
        raise WorkspaceError(f"could not archive {record.path}: {exc}") from exc


def _confirm_archive(slug: str) -> bool:
    if not sys.stdin.isatty():
        return False
    try:
        answer = input(f"archive workspace {slug}? [y/N] ")
    except EOFError:
        return False
    return answer.strip().lower() in ("y", "yes")


def _delete_eligibility(record: WorkspaceRecord, *, root: Path) -> str | None:
    """Return a skip reason, or ``None`` when ``--delete`` may drop the record."""
    wt = Path(record.path)
    try:
        wt_is_dir = wt.is_dir()
    except OSError as exc:
        raise WorkspaceError(f"could not read {record.path}: {exc}") from exc

    branch_exists = _git_ok("rev-parse", "--verify", "--quiet", _branch_ref(record.branch), cwd=root).returncode == 0

    if not wt_is_dir and not branch_exists:
        return None

    if not wt_is_dir and branch_exists:
        if _gone_branch_landed(record, root=root):
            return None
        return f"branch {record.branch} not on {' or '.join(_landing_refs(record.source))}"

    if wt_is_dir:
        entries = _worktree_entries(root)
        if entries is not None:
            wt_real = os.path.realpath(wt)
            keys = next((item_keys for path, item_keys in entries if path == wt_real), None)
            if keys is not None and "locked" in keys:
                return "locked"

    if _worktree_dirty(wt):
        return "dirty"
    flags = _git_ok("ls-files", "-v", cwd=wt)
    if flags.returncode != 0 or any(
        line[:1].islower() or line[:1] == "S" for line in (flags.stdout or "").splitlines()
    ):
        return "dirty"
    if not _branch_landed(root, record.branch, record.source):
        return "not-merged"
    proof = _landed_proof(record, wt=wt, root=root)
    if isinstance(proof, str):
        return proof
    if proof.tier3:
        planned = _tier3_moves(root, wt, proof.tier3)
        if isinstance(planned, str):
            return planned
    return None


def _shown(text: str) -> str:
    """A path for a reason or a row: bytes that are not UTF-8 shown escaped, so printing it never raises."""
    return text.encode("utf-8", "surrogateescape").decode("utf-8", "backslashreplace")


def _worktree_entries(root: Path) -> list[tuple[str, frozenset[str]]] | None:
    """Each worktree git lists, in its order (the main worktree first): its real path and the names of its fields
    (``bare``, ``locked``, ...); None when git cannot list them."""
    listed = _git_bytes("worktree", "list", "--porcelain", "-z", cwd=root)
    if listed.returncode != 0:
        return None
    entries: list[tuple[str, frozenset[str]]] = []
    path: str | None = None
    keys: set[str] = set()
    for field in [*listed.stdout.split(b"\0"), b""]:
        line = os.fsdecode(field)
        if line.startswith("worktree "):
            try:
                path = os.path.realpath(line[len("worktree ") :])
            except ValueError:
                path = None
            keys = set()
        elif line:
            keys.add(line.split(" ", 1)[0])
        elif path is not None:
            entries.append((path, frozenset(keys)))
            path = None
    return entries


def _main_checkout(root: Path) -> Path | None:
    """The main checkout, whose ``implementation-artifacts/`` is the Tier-3 store worktrees backlink to: the first
    worktree git lists, when it is not bare and is a checkout of this repository (it holds the file ``repo_root``
    looks for). For a ``--separate-git-dir`` repository git lists the git directory or its parent instead, so that
    is no checkout either (Story 13.7 review 1)."""
    entries = _worktree_entries(root)
    if not entries or "bare" in entries[0][1]:
        return None
    main = Path(entries[0][0])
    return main if (main / _BMAD_LOOP_WORKTREE_RELATIVE_PATH).is_file() else None


def _holds_data(path: Path) -> bool:
    """A regular file or a symlink; a FIFO or a socket holds no data and goes with the worktree (review 2)."""
    mode = path.lstat().st_mode
    return stat.S_ISREG(mode) or stat.S_ISLNK(mode)


def _tier3_files(wt: Path, rel: str) -> list[str]:
    """Every file and symlink at or under ``wt / rel``, relative to ``wt``; a symlink is never followed. An empty
    directory holds nothing and goes with the worktree. A directory or entry that cannot be read raises, so no file
    is left out of the move and then removed with the worktree."""
    top = wt / rel
    if top.is_symlink() or not top.is_dir():
        return [rel] if _holds_data(top) else []
    files: list[str] = []

    def _raise(exc: OSError) -> None:
        raise exc

    for dirpath, dirnames, filenames in os.walk(top, onerror=_raise):
        here, base = Path(dirpath), Path(dirpath).relative_to(wt)
        files.extend(str(base / name) for name in filenames if _holds_data(here / name))
        files.extend(str(base / name) for name in dirnames if (here / name).is_symlink())
    return sorted(files)


def _tier3_moves(root: Path, wt: Path, tier3: list[str]) -> tuple[Path, list[tuple[Path, Path]]] | str:
    """The main checkout and where each Tier-3 file goes in it (the same relative path), or why nothing can move:
    there is no main checkout, git does not list the worktree or lists it locked (its removal would then fail
    after the move), a directory cannot be read or written, a file is already there, the path cannot be a
    directory, or it resolves into the worktree."""
    first = _shown(tier3[0])
    entries = _worktree_entries(root)
    main = _main_checkout(root)
    wt_real = os.path.realpath(wt)
    if entries is None or main is None or os.path.realpath(main) == wt_real:
        return f"Tier-3 work: {first} (no main checkout to move it to)"
    keys = next((k for path, k in entries if path == wt_real), None)
    if keys is None:
        return f"Tier-3 work: {first} (git does not list the worktree)"
    if "locked" in keys:
        return f"Tier-3 work: {first} (the worktree is locked)"
    moves: list[tuple[Path, Path]] = []
    for rel in tier3:
        try:
            leaves = _tier3_files(wt, rel)
        except OSError as exc:
            return f"Tier-3 work: {_shown(rel)} cannot be read ({exc.strerror})"
        for leaf in leaves:
            # The move removes the file from here, so its directory must be writable, or the file would end up in
            # both places and every rerun would refuse it (review 2).
            if not os.access((wt / leaf).parent, os.W_OK | os.X_OK):
                return f"Tier-3 work: {_shown(leaf)} cannot move: its directory is not writable"
            dest = main / leaf
            if os.path.lexists(dest):
                return f"Tier-3 work: {_shown(leaf)} already in {_shown(str(main))}"
            parent = dest.parent
            while not os.path.lexists(parent):
                parent = parent.parent
            if not parent.is_dir():
                return f"Tier-3 work: {_shown(leaf)} cannot move: {_shown(str(parent))} is not a directory"
            real = os.path.realpath(dest)
            if real == wt_real or real.startswith(wt_real + os.sep):
                return f"Tier-3 work: {_shown(leaf)} would move into the worktree"
            moves.append((wt / leaf, dest))
    return main, moves


def _move_no_clobber(src: Path, dest: Path) -> None:
    """Move one file to a path that must not exist, by a call that itself fails when the path exists, so a file
    written there since the check is never overwritten: a hard link, a new symlink, or, where no hard link can be
    made (another filesystem), a copy into an exclusively created file. A special file is never copied."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    try:
        if src.is_symlink():
            os.symlink(os.readlink(src), dest)
        else:
            try:
                os.link(src, dest)
            except FileExistsError:
                raise
            except OSError:
                if not src.is_file():
                    raise WorkspaceError(
                        f"Tier-3 work: {_shown(str(src))} is not a regular file and cannot be copied"
                    ) from None
                with open(src, "rb") as reader, open(dest, "xb") as writer:
                    try:
                        shutil.copyfileobj(reader, writer)
                    except BaseException:
                        os.unlink(dest)
                        raise
                shutil.copystat(src, dest)
    except FileExistsError as exc:
        raise WorkspaceError(f"Tier-3 work: {_shown(str(dest))} appeared before the move") from exc
    try:
        os.unlink(src)
    except OSError as exc:
        os.unlink(dest)  # the file stays where it was, never in both places (review 2)
        raise WorkspaceError(f"Tier-3 work: {_shown(str(src))} could not be removed ({exc.strerror})") from exc


def _execute_delete(record: WorkspaceRecord, *, root: Path) -> tuple[Path, int] | None:
    """Remove a deletable worktree and its branch; never writes an archive artifact. Tier-3 files go to the main
    checkout first, and the result names it and how many moved (Story 13.7)."""
    wt = Path(record.path)
    present = wt.is_dir()
    branch_exists = _git_ok("rev-parse", "--verify", "--quiet", _branch_ref(record.branch), cwd=root).returncode == 0
    # Decided before the worktree goes: a gone directory's verdict reads the HEAD git still records (review 7).
    landed = branch_exists and (
        _branch_landed(root, record.branch, record.source) if present else _gone_branch_landed(record, root=root)
    )
    moved: tuple[Path, int] | None = None
    if present:
        # Read again, not trusted from the eligibility check: a file written since then moves too, or refuses.
        proof = _landed_proof(record, wt=wt, root=root)
        if isinstance(proof, str):
            raise WorkspaceError(f"no longer deletable: {proof}")
        if proof.tier3:
            planned = _tier3_moves(root, wt, proof.tier3)
            if isinstance(planned, str):
                raise WorkspaceError(planned)
            main, moves = planned
            for src, dest in moves:
                _move_no_clobber(src, dest)
            if moves:
                moved = (main, len(moves))
        # Story 117.24: the next ``start`` copies these into its new worktree.
        _copy_mypy_caches_noting_failures(wt, root, verb="clean")
        result = _git_ok("worktree", "remove", "--force", str(wt), cwd=root)
        if result.returncode != 0:
            detail = (result.stderr or result.stdout or "").strip()
            raise WorkspaceError(f"could not remove worktree {record.path}: {detail}")
    else:
        _unregister_worktree(root, wt)

    if landed:
        _git_ok("branch", "-D", record.branch, cwd=root)
    return moved


def clean_workspaces(
    *,
    merged_only: bool = False,
    delete: bool = False,
    slug: str | None = None,
    root: Path | None = None,
    bookkeeping: Path | None = None,
    archive_dir: Path | None = None,
    confirm=None,
) -> dict[str, list[dict[str, str]]]:
    """CAP-107: archive-not-delete owned worktrees; optional ``--merged-only`` / ``--delete`` / slug."""
    root = root if root is not None else repo_root()
    bookkeeping = bookkeeping if bookkeeping is not None else default_bookkeeping_path()
    archive_dir = archive_dir if archive_dir is not None else default_archive_dir()
    confirm_fn = confirm if confirm is not None else _confirm_archive

    with _locked_bookkeeping(bookkeeping):
        records = list(load_bookkeeping(bookkeeping))
        if slug is not None:
            if not slug:
                raise WorkspaceError("invalid slug ''")
            matches = [r for r in records if r.slug == slug]
            if not matches:
                raise WorkspaceError(f"workspace {slug!r} not in bookkeeping")
            if len(matches) > 1:
                raise WorkspaceError(f"ambiguous slug {slug!r}: {len(matches)} bookkeeping rows")
            # Keep non-matching rows in remaining; only consider the match for archive.
            others = [r for r in records if r.slug != slug]
            records = matches
        else:
            others = []

        archived: list[dict[str, str]] = []
        deleted: list[dict[str, str]] = []
        skipped: list[dict[str, str]] = []
        remaining: list[WorkspaceRecord] = list(others)
        pending = list(records)

        # The record being decided right now: popped from `pending` but not yet placed
        # in `remaining` or `archived`. The `finally` saves it back, so no exception --
        # not even a Ctrl-C at the confirm prompt -- can drop it (Story 68.1 review 1).
        in_flight: WorkspaceRecord | None = None
        try:
            while pending:
                record = pending.pop(0)
                in_flight = record
                # Story 68.1 (CAP-155): a record this sweep cannot decide (its branch
                # gone, an archive that fails) is reported and KEPT, and the sweep
                # goes on -- it used to abort here, and the `finally` below then
                # saved bookkeeping without the popped record, silently dropping it.
                try:
                    if delete:
                        reason = _delete_eligibility(record, root=root)
                        if reason is not None:
                            skipped.append({**record.to_dict(), "reason": reason})
                            remaining.append(record)
                            in_flight = None
                            continue
                        moved = _execute_delete(record, root=root)
                        in_flight = None
                        row = record.to_dict()
                        if moved is not None:
                            row["tier3_moved_to"], row["tier3_moved"] = _shown(str(moved[0])), str(moved[1])
                        deleted.append(row)
                        continue
                    if merged_only and not (
                        _branch_landed(root, record.branch, record.source) and _worktree_head_landed(record, root=root)
                        if Path(record.path).is_dir()
                        else _gone_branch_landed(record, root=root)
                    ):
                        skipped.append({**record.to_dict(), "reason": "not-merged"})
                        remaining.append(record)
                        in_flight = None
                        continue
                    if not merged_only and not confirm_fn(record.slug):
                        skipped.append({**record.to_dict(), "reason": "declined"})
                        remaining.append(record)
                        in_flight = None
                        continue
                    if remaining_checks_narrowed():
                        wt = Path(record.path)
                        if _worktree_empty(wt):
                            skipped.append({**record.to_dict(), "reason": "empty"})
                            remaining.append(record)
                            in_flight = None
                            continue
                        if wt.is_dir() and _worktree_dirty(wt):
                            skipped.append({**record.to_dict(), "reason": "dirty"})
                            remaining.append(record)
                            in_flight = None
                            continue
                    outcome = _archive_worktree(record, root=root, archive_dir=archive_dir)
                except (WorkspaceError, OSError, ValueError) as exc:
                    # CAP-155: a record this sweep cannot decide is reported and kept, and the sweep goes on -- also when
                    # the OS refuses a path or a name holds a NUL (Story 13.6 review 13).
                    skipped.append({**record.to_dict(), "reason": f"error: {exc}"})
                    remaining.append(record)
                    in_flight = None
                    continue
                in_flight = None
                if outcome.failed:
                    skipped.append(
                        {
                            **record.to_dict(),
                            "reason": outcome.failure_reason or "preserve tag refused",
                            "branch_kept": record.branch,
                        }
                    )
                    remaining.append(record)
                    continue
                row = {**record.to_dict(), "archive": str(outcome.archive_path)}
                if outcome.branch_kept:
                    row["branch_kept"] = record.branch  # unmerged: its commits exist nowhere else (Story 69.1)
                if outcome.preserve_tag:
                    row["preserve_tag"] = outcome.preserve_tag
                if outcome.preserve_debt:
                    row["preserve_debt"] = outcome.preserve_debt
                if outcome.host_local:
                    row["host_local"] = "true"
                archived.append(row)
        finally:
            # Persist removals already archived even if a later record fails —
            # otherwise archived trees stay listed in bookkeeping.
            kept_in_flight = [in_flight] if in_flight is not None else []
            save_bookkeeping(bookkeeping, tuple(remaining + kept_in_flight + pending))

        return {"archived": archived, "deleted": deleted, "skipped": skipped}


def format_start(record: WorkspaceRecord, *, as_json: bool) -> str:
    if as_json:
        return json.dumps(record.to_dict(), indent=2)
    return record.path


def format_repo_set_start(result: RepoSetStartResult, *, as_json: bool) -> str:
    if as_json:
        payload = {
            "feature": result.feature,
            "branch": result.branch,
            "workspace_file": result.workspace_file,
            "members": [r.to_dict() for r in result.members],
        }
        return json.dumps(payload, indent=2)
    lines = [result.workspace_file]
    for record in result.members:
        lines.append(f"{record.path}\t{record.branch}")
    return "\n".join(lines)


def format_ls(records: tuple[WorkspaceRecord, ...], *, as_json: bool) -> str:
    if as_json:
        return json.dumps([r.to_dict() for r in records], indent=2)
    if not records:
        return "workspace ls: no scratch workspaces open"
    lines = [f"{r.slug}\t{r.branch}\t{r.path}" for r in records]
    return "\n".join(lines)


def format_status(statuses: tuple[WorkspaceStatus, ...], *, as_json: bool) -> str:
    if as_json:
        return json.dumps([s.to_dict() for s in statuses], indent=2)
    if not statuses:
        return "workspace status: no scratch workspaces open"
    lines: list[str] = []
    for s in statuses:
        if s.error is not None:
            lines.append(f"{s.slug}\terror\t{s.error}\t{s.path}")
            continue
        dirt = "dirty" if s.dirty else "clean"
        merged = "merged" if s.merged else "unmerged"
        lines.append(f"{s.slug}\t{dirt}\tahead={s.ahead}\tbehind={s.behind}\t{merged}\t{s.path}")
    return "\n".join(lines)


def format_repo_set_status(statuses: tuple[RepoSetMemberStatus, ...], *, as_json: bool) -> str:
    if as_json:
        return json.dumps([s.to_dict() for s in statuses], indent=2)
    if not statuses:
        return "workspace status: no open members for repo set"
    lines: list[str] = []
    for row in statuses:
        s = row.status
        if s.error is not None:
            lines.append(f"{row.member}\t{s.slug}\terror\t{s.error}\t{s.path}")
            continue
        dirt = "dirty" if s.dirty else "clean"
        unpushed = (s.ahead or 0) > 0
        push = "unpushed" if unpushed else "pushed"
        merged = "merged" if s.merged else "unmerged"
        lines.append(f"{row.member}\t{s.slug}\t{dirt}\t{push}\tahead={s.ahead}\tbehind={s.behind}\t{merged}\t{s.path}")
    return "\n".join(lines)


def format_clean(result: dict[str, list[dict[str, str]]], *, as_json: bool) -> str:
    payload = {
        "archived": result.get("archived", []),
        "deleted": result.get("deleted", []),
        "skipped": result.get("skipped", []),
    }
    if as_json:
        return json.dumps(payload, indent=2)
    archived = payload["archived"]
    deleted = payload["deleted"]
    skipped = payload["skipped"]
    if not archived and not deleted and not skipped:
        return "workspace clean: nothing to do"
    lines: list[str] = []
    for item in archived:
        member = item.get("member")
        prefix = f"archived {member}/" if member else "archived "
        kept = f" (branch {item['branch_kept']} kept: not on its source)" if item.get("branch_kept") else ""
        tag = f" preserve={item['preserve_tag']}" if item.get("preserve_tag") else ""
        debt = f" debt={item['preserve_debt']}" if item.get("preserve_debt") else ""
        host = " host-local" if item.get("host_local") == "true" else ""
        lines.append(f"{prefix}{item['slug']} -> {item['archive']}{kept}{tag}{debt}{host}")
    for item in deleted:
        member = item.get("member")
        prefix = f"deleted {member}/" if member else "deleted "
        moved = (
            f" ({item['tier3_moved']} Tier-3 file(s) moved to {item['tier3_moved_to']})"
            if item.get("tier3_moved_to")
            else ""
        )
        lines.append(f"{prefix}{item['slug']}{moved}")
    for item in skipped:
        member = item.get("member")
        prefix = f"skipped {member}/" if member else "skipped "
        lines.append(f"{prefix}{item['slug']} ({item.get('reason', '?')})")
    return "\n".join(lines)


_WORKSPACE_VERBS: tuple[str, ...] = ("start", "ls", "status", "clean")


class WorkspaceDuty:
    """Duty adapter for ``steward workspace start|ls|status|clean``."""

    name = "workspace"

    def run(self, ns: argparse.Namespace) -> DutyResult:
        verb = getattr(ns, "workspace_verb", None)
        if verb not in _WORKSPACE_VERBS:
            return DutyResult(
                ok=True,
                summary=f"workspace: available verbs are {', '.join(_WORKSPACE_VERBS)}",
            )
        as_json = bool(getattr(ns, "json", False))
        try:
            if verb == "start":
                feature = ns.slug
                repo_sets = load_repo_sets()
                if feature in repo_sets:
                    result = start_repo_set(feature, from_ref=ns.from_ref or _DEFAULT_FROM)
                    return DutyResult(
                        ok=True,
                        summary=format_repo_set_start(result, as_json=as_json),
                    )
                record = start_workspace(feature, from_ref=ns.from_ref or _DEFAULT_FROM)
                return DutyResult(ok=True, summary=format_start(record, as_json=as_json))
            if verb == "ls":
                records = list_workspaces()
                return DutyResult(ok=True, summary=format_ls(records, as_json=as_json))
            if verb == "status":
                slug = getattr(ns, "slug", None)
                if slug is not None and slug in load_repo_sets():
                    statuses = status_repo_set(slug)
                    return DutyResult(
                        ok=True,
                        summary=format_repo_set_status(statuses, as_json=as_json),
                    )
                statuses = status_workspaces(slug)
                return DutyResult(ok=True, summary=format_status(statuses, as_json=as_json))
            # clean — optional slug targets a repo set or a single owned worktree
            slug = getattr(ns, "slug", None)
            merged_only = bool(getattr(ns, "merged_only", False))
            delete = bool(getattr(ns, "delete", False))
            from .cli import EXIT_USAGE

            if delete and merged_only:
                return DutyResult(
                    ok=False,
                    summary=self._render_error(
                        ns,
                        "workspace clean: --delete cannot be combined with --merged-only",
                    ),
                    details={"exit_code": EXIT_USAGE},
                )
            if delete and slug is not None and slug in load_repo_sets():
                return DutyResult(
                    ok=False,
                    summary=self._render_error(
                        ns,
                        f"workspace clean: --delete does not apply to repo-set feature {slug!r}",
                    ),
                    details={"exit_code": EXIT_USAGE},
                )
            # Story 68.1 review 1/2: a sweep finishes past a record it could not
            # decide, but that record is still a failure -- the exit code says so,
            # for a repo-set feature as for a single worktree or the fleet.
            if slug is not None and slug in load_repo_sets():
                cleaned = clean_repo_set(slug, merged_only=merged_only)
            else:
                cleaned = clean_workspaces(merged_only=merged_only, delete=delete, slug=slug)
            errored = any(row.get("reason", "").startswith("error: ") for row in cleaned["skipped"])
            refused = any(not row.get("reason", "").startswith("error: ") for row in cleaned["skipped"])
            if delete and slug is not None:
                ok = not errored and not refused
            else:
                ok = not errored
            return DutyResult(ok=ok, summary=format_clean(cleaned, as_json=as_json))
        except WorkspaceError as exc:
            return DutyResult(ok=False, summary=self._render_error(ns, str(exc)))
        except RuntimeError as exc:
            # e.g. repo_root() walk-up failure — duty-level, not an internal crash.
            return DutyResult(ok=False, summary=self._render_error(ns, str(exc)))
        except OSError as exc:
            return DutyResult(ok=False, summary=self._render_error(ns, str(exc)))
        except subprocess.CalledProcessError as exc:
            detail = (exc.stderr or exc.stdout or str(exc)).strip()
            return DutyResult(
                ok=False,
                summary=self._render_error(ns, f"workspace {verb}: git failed: {detail}"),
            )

    @staticmethod
    def _render_error(ns: argparse.Namespace, message: str) -> str:
        if getattr(ns, "json", False):
            return json.dumps({"error": message}, indent=2)
        return message
