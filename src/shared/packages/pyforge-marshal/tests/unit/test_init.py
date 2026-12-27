"""Unit tests for ``pyforge.marshal.cli.init`` (Story 1.4, AD-11/AD-21) --
``run_init``'s reconcile-then-act orchestration against the I/O & Edge-Case
Matrix, driven entirely through FAKE ``VcsPort``/``FsPort`` implementations
(no real ``git``/filesystem I/O -- that lives in ``test_vcs_git.py``/
``test_fs_local.py`` and the real end-to-end
``tests/integration/test_init_worktree.py``). Every fake call is recorded in
``.calls`` so "no I/O attempted" scenarios (malformed slug) can be asserted
exactly, not just inferred from the outcome. The one exception is Story
136.8's ``real_tree`` tests: they pass the real ``LocalFs`` (under
``tmp_path``, still no ``git``), because what they prove -- ``verify_scope``
agreeing, a real directory surviving a refusal -- is a fact about a real
filesystem that a fake can only restate.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
from pathlib import Path

import jsonschema
import pytest
from pyforge.core.report import BASE_ENVELOPE_SCHEMA, compose

from pyforge import marshal as marshal_package
from pyforge.marshal.adapters.fs_local import FsError, LocalFs
from pyforge.marshal.adapters.harness_bmadloop import HarnessError
from pyforge.marshal.adapters.vcs_git import VcsCommandError
from pyforge.marshal.cli import init as init_module
from pyforge.marshal.cli.init import run_homes, run_init, run_preflight, run_teardown
from pyforge.marshal.core.egress import Redacted
from pyforge.marshal.core.verdict import EXIT_OK
from pyforge.marshal.ports.fs import AdvisoryLock
from pyforge.marshal.ports.vcs import WorktreeEntry
from pyforge.marshal.scope import verify_scope
from pyforge.marshal.seed.verbs.kit import INDEX_TIMEOUT_S

# Story 116.2 (MARSHL-CAP-305): a path literal that names a tracked file is joined from its
# segments, so steward's trigger-map derivation does not read it as a file this suite opens -- each is a
# fixture path or a value the code under test names, never a read of the tracked tree.

_SCHEMA_PATH = Path(marshal_package.__file__).resolve().parent / "schemas" / "envelope.v1.json"


def _seed_real_home_scope(
    home: Path,
    *,
    marker: str | None = None,
    planning_target: str | Path | None = None,
    implementation_target: str | Path | None = None,
) -> None:
    """Write real marker/symlink files so ``verify_scope`` (stdlib Path I/O) sees them.

    FakeFs drives skip/write via FsPort; Story 20.7's MRS-INIT-003 guard reads
    the real filesystem through ``verify_scope``. Desync / wrong-project tests
    must seed both.
    """
    home.mkdir(parents=True, exist_ok=True)
    if marker is not None:
        marker_path = home / "_bmad" / "custom" / ".active-project"
        marker_path.parent.mkdir(parents=True, exist_ok=True)
        payload = marker if marker.endswith("\n") else marker + "\n"
        marker_path.write_text(payload, encoding="utf-8")
    out = home / "_bmad-output"
    out.mkdir(parents=True, exist_ok=True)
    if planning_target is not None:
        link = out / "planning-artifacts"
        if link.exists() or link.is_symlink():
            link.unlink()
        link.symlink_to(Path(planning_target))
    if implementation_target is not None:
        link = out / "implementation-artifacts"
        if link.exists() or link.is_symlink():
            link.unlink()
        link.symlink_to(Path(implementation_target))


class FakeVcs:
    def __init__(self, *, repo_root: Path, worktree_dirs: set[Path] | None = None) -> None:
        self.repo_root = repo_root
        self.branches: set[str] = {"main"}
        self.worktrees: dict[str, Path] = {}
        self.calls: list[str] = []
        self.fail_repo_common_root: Exception | None = None
        #: S-1.12 -- ref -> sha. Defaults make a home look CURRENT with main, so
        #: every pre-S-1.12 test keeps exercising the path it was written for;
        #: `refs` is the opt-in for the stale case.
        self.refs: dict[str, str] = {}
        self.merge_base_result: str | None = None
        #: S-1.11 -- pathspec -> tracked paths it shadows (empty = shadows nothing)
        self.tracked_matches: dict[str, tuple[str, ...]] = {}

        self.fail_worktree_path_for_branch: Exception | None = None
        self.fail_add_worktree: Exception | None = None
        self.fail_list_worktrees: Exception | None = None
        # Story 1.8 (marshal teardown): dirty/unmerged are OPT-IN sets --
        # a branch/worktree this fake knows about defaults to clean and
        # merged (mirrors a freshly-provisioned, zero-new-commits home,
        # real git's own trivial-ancestry case), so the common "clean,
        # fully-merged" happy path needs no boilerplate; a test exercising
        # the refusal path adds the worktree path / branch name explicitly.
        self.dirty_worktrees: set[Path] = set()
        self.unmerged_branches: set[str] = set()
        self.fail_has_uncommitted_changes: Exception | None = None
        self.fail_is_branch_merged: Exception | None = None
        self.fail_remove_worktree: Exception | None = None
        self.fail_delete_branch: Exception | None = None
        # Story 82.8 (DW-1-8-5): worktrees registered INSIDE a home are
        # modelled as `extra_worktree_entries` under the home's path. Removing
        # the home leaves their registrations behind as stale "prunable"
        # entries (real git's behaviour) until `prune_worktrees` clears them;
        # `fail_has_uncommitted_changes_paths` fails the dirty probe for those
        # paths alone.
        self.orphaned_worktree_entries: list[WorktreeEntry] = []
        self.fail_has_uncommitted_changes_paths: set[Path] = set()
        self.fail_prune_worktrees: Exception | None = None
        self.prune_worktrees_calls: list[Path] = []
        self.remove_worktree_calls: list[tuple[Path, Path, bool]] = []
        self.delete_branch_calls: list[tuple[Path, str, bool]] = []
        # Story 1.6: list_worktrees derives its entries from the SAME
        # self.worktrees dict every other FakeVcs method already maintains,
        # plus one synthesized entry for the main checkout itself.
        self.main_branch: str | None = "main"
        self.omit_main_worktree_entry: bool = False
        # Entries appended verbatim (after the dict-derived ones) so a test
        # can model worktrees the loop toolchain never mints: detached HEAD
        # (branch=None) or a non-loop/* branch (review finding: the
        # discovery filter's exclusion branches had no CLI-layer coverage).
        self.extra_worktree_entries: list[WorktreeEntry] = []
        self.add_worktree_calls: list[tuple[Path, Path, str, str]] = []
        # Optionally the SAME set object as a FakeFs.dirs, so a successful
        # add_worktree here makes fs.is_dir(home) true too -- mirrors what a
        # real `git worktree add` does to the real filesystem. Every test
        # whose run reaches the worktree step needs this link now: the
        # in-home project gate probes fs.is_dir(<home planning dir>) right
        # after the worktree step.
        self.worktree_dirs: set[Path] = worktree_dirs if worktree_dirs is not None else set()
        # Mirrors the checked-out tree CONTAINING the project (the normal
        # case: the project is committed on main). The in-home dangling-
        # symlink test flips this off to model an uncommitted project.
        self.populate_home_project_dir = True

    def repo_common_root(self, start: Path) -> Path:
        self.calls.append("repo_common_root")
        if self.fail_repo_common_root:
            raise self.fail_repo_common_root
        return self.repo_root

    def tracked_paths_matching(self, repo_root: Path, pathspec: str) -> tuple[str, ...]:
        return self.tracked_matches.get(pathspec.lstrip("/"), ())

    def resolve_ref(self, repo_root: Path, ref: str) -> str:
        # Mirrors GitVcs: BRANCH NAMES only (it prefixes refs/heads/).
        return self.refs.get(ref, "same-sha-current")

    def is_commit_ancestor(self, repo_root: Path, ancestor: str, descendant: str) -> bool:
        return ancestor == "refs/remotes/origin/main"

    def commit_contained_in_tag_prefixes(self, repo_root: Path, commit: str, tag_prefixes: tuple[str, ...]) -> bool:
        return False

    def commit_contained_in_remote_refs(self, repo_root: Path, commit: str) -> bool:
        return False

    def remote_branch_exists(self, repo_root: Path, branch: str, *, remote: str = "origin") -> bool:
        return branch in getattr(self, "remote_branches", ())

    def worktree_head_sha(self, worktree_path: Path) -> str:
        return self.refs.get("HEAD", "same-sha-current")

    def merge_base(self, repo_root: Path, a: str, b: str) -> str:
        return self.merge_base_result if self.merge_base_result is not None else a

    def branch_exists(self, repo_root: Path, branch: str) -> bool:
        self.calls.append("branch_exists")
        return branch in self.branches

    def worktree_path_for_branch(self, repo_root: Path, branch: str) -> Path | None:
        self.calls.append("worktree_path_for_branch")
        if self.fail_worktree_path_for_branch:
            raise self.fail_worktree_path_for_branch
        return self.worktrees.get(branch)

    def add_worktree(self, repo_root: Path, home: Path, branch: str, *, base: str) -> None:
        self.calls.append("add_worktree")
        self.add_worktree_calls.append((repo_root, home, branch, base))
        if self.fail_add_worktree:
            raise self.fail_add_worktree
        self.branches.add(branch)
        self.worktrees[branch] = home
        self.worktree_dirs.add(home)
        if self.populate_home_project_dir:
            slug = branch.removeprefix("loop/")
            self.worktree_dirs.add(home / "_bmad-output" / "projects" / slug / "planning-artifacts")

    def list_worktrees(self, repo_root: Path) -> tuple[WorktreeEntry, ...]:
        self.calls.append("list_worktrees")
        if self.fail_list_worktrees:
            raise self.fail_list_worktrees
        entries: list[WorktreeEntry] = []
        if not self.omit_main_worktree_entry:
            entries.append(WorktreeEntry(path=self.repo_root, branch=self.main_branch))
        for branch, path in self.worktrees.items():
            entries.append(WorktreeEntry(path=path, branch=branch))
        entries.extend(self.extra_worktree_entries)
        entries.extend(self.orphaned_worktree_entries)
        return tuple(entries)

    def has_uncommitted_changes(self, worktree_path: Path) -> bool:
        self.calls.append("has_uncommitted_changes")
        if self.fail_has_uncommitted_changes:
            raise self.fail_has_uncommitted_changes
        if worktree_path in self.fail_has_uncommitted_changes_paths:
            raise VcsCommandError(f"git status failed in {worktree_path}")
        return worktree_path in self.dirty_worktrees

    def is_branch_merged(self, repo_root: Path, branch: str, *, into: str, into_ref: str | None = None) -> bool:
        self.calls.append("is_branch_merged")
        if self.fail_is_branch_merged:
            raise self.fail_is_branch_merged
        return branch not in self.unmerged_branches

    def remove_worktree(self, repo_root: Path, home: Path, *, force: bool = False) -> None:
        self.calls.append("remove_worktree")
        self.remove_worktree_calls.append((repo_root, home, force))
        if self.fail_remove_worktree:
            raise self.fail_remove_worktree
        for branch, path in list(self.worktrees.items()):
            if path == home:
                del self.worktrees[branch]
        self.worktree_dirs.discard(home)
        nested = [entry for entry in self.extra_worktree_entries if home in entry.path.parents]
        self.extra_worktree_entries = [entry for entry in self.extra_worktree_entries if entry not in nested]
        self.orphaned_worktree_entries.extend(nested)

    def prune_worktrees(self, repo_root: Path) -> None:
        self.calls.append("prune_worktrees")
        self.prune_worktrees_calls.append(repo_root)
        if self.fail_prune_worktrees:
            raise self.fail_prune_worktrees
        self.orphaned_worktree_entries.clear()

    def delete_branch(self, repo_root: Path, branch: str, *, force: bool = False) -> None:
        self.calls.append("delete_branch")
        self.delete_branch_calls.append((repo_root, branch, force))
        if self.fail_delete_branch:
            raise self.fail_delete_branch
        self.branches.discard(branch)

    # Story 4.2: `_unreachable_promotions` now delegates to
    # `deploy.unreachable_promotions_for_slug`, which needs these three
    # `VcsPort` methods (mirrors `test_deploy.py::_FakeVcs`'s own shape).
    # Empty/clean by default -- every pre-existing teardown test that never
    # exercised the AD-29 predicate keeps describing the same "nothing
    # unreachable" world the old hardcoded stub always returned.
    def commit_subjects(self, repo_root: Path, ref: str) -> tuple[str, ...]:
        self.calls.append("commit_subjects")
        return ()

    def commit_paths(self, repo_root: Path, paths: tuple, message: Redacted) -> str:
        self.calls.append("commit_paths")
        return "deadbeef"


class FakeFs:
    def __init__(self, *, project_dirs: set[Path] | None = None) -> None:
        self.dirs: set[Path] = set(project_dirs or set())
        # A subset of `dirs` treated as a real, NON-EMPTY directory by
        # `remove_empty_dir` (Story 1.5) -- a dir in `dirs` but absent here
        # is a real, EMPTY directory.
        self.non_empty_dirs: set[Path] = set()
        self.texts: dict[Path, str] = {}
        self.symlinks: dict[Path, Path] = {}
        self.calls: list[str] = []
        self.write_calls: list[Path] = []
        self.repoint_calls: list[Path] = []
        self.ensure_dir_calls: list[Path] = []
        self.remove_empty_dir_calls: list[Path] = []
        # Story 1.7: paths created via copy_file -- a distinct membership set
        # from `texts` (marker/ack-file WRITES) so a seed-file source/
        # destination can be modeled as "a real file exists here" without
        # also satisfying read_text's contract (copy_file's caller never
        # reads the bytes back through this fake).
        self.files: set[Path] = set()
        self.copy_file_calls: list[tuple[Path, Path]] = []
        self.fail_read_text: Exception | None = None
        self.fail_write_text: Exception | None = None
        self.fail_read_symlink: Exception | None = None
        self.fail_repoint: Exception | None = None
        self.fail_ensure_dir: Exception | None = None
        self.fail_remove_empty_dir: Exception | None = None
        self.fail_resolve_path: Exception | None = None
        self.fail_copy_file: Exception | None = None
        # Story 4.2: teardown's abandonment-journaling path.
        self.fail_create_dir_exclusive: Exception | None = None
        self.fail_append_line: Exception | None = None
        self.appended_lines: list[tuple[Path, str, bool]] = []

    def is_dir(self, path: Path) -> bool:
        self.calls.append("is_dir")
        return path in self.dirs

    def exists(self, path: Path) -> bool:
        """Story 1.6: occupancy probe -- anything this fake knows about
        (a dir, a text file, or a symlink entry) exists. run_homes only
        calls this AFTER read_symlink_target returned None, so the symlink
        membership never masks the real-occupant distinction there. Story
        1.7 extends membership to `files` (copy_file's own destinations/
        pre-seeded sources) -- run_preflight's seed-file loop is this
        method's other caller."""
        self.calls.append("exists")
        return path in self.dirs or path in self.texts or path in self.symlinks or path in self.files

    def read_text(self, path: Path) -> str | None:
        self.calls.append("read_text")
        if self.fail_read_text:
            raise self.fail_read_text
        return self.texts.get(path)

    def write_text_atomic(self, path: Path, content: str) -> None:
        self.calls.append("write_text_atomic")
        self.write_calls.append(path)
        if self.fail_write_text:
            raise self.fail_write_text
        self.texts[path] = content

    def read_symlink_target(self, path: Path) -> Path | None:
        self.calls.append("read_symlink_target")
        if self.fail_read_symlink:
            raise self.fail_read_symlink
        return self.symlinks.get(path)

    def repoint_symlink_atomic(self, path: Path, target: Path) -> None:
        self.calls.append("repoint_symlink_atomic")
        self.repoint_calls.append(path)
        if self.fail_repoint:
            raise self.fail_repoint
        self.symlinks[path] = target

    def is_symlink(self, path: Path) -> bool:  # pragma: no cover - convenience only
        return path in self.symlinks

    def ensure_dir(self, path: Path) -> None:
        self.calls.append("ensure_dir")
        self.ensure_dir_calls.append(path)
        if self.fail_ensure_dir:
            raise self.fail_ensure_dir
        self.dirs.add(path)

    def remove_empty_dir(self, path: Path) -> bool:
        self.calls.append("remove_empty_dir")
        self.remove_empty_dir_calls.append(path)
        if self.fail_remove_empty_dir:
            raise self.fail_remove_empty_dir
        if path in self.non_empty_dirs:
            return False
        self.dirs.discard(path)
        return True

    def resolve_path(self, path: Path) -> Path:
        """Story 1.6: a lightweight realpath fake -- chases `self.symlinks`
        (relative targets joined against the link's own parent, exactly
        like a real symlink) until it lands on a non-symlink path. A path
        never in `self.symlinks` (a plain directory, or one this fake has
        no knowledge of) resolves to itself, matching real
        `Path.resolve()`'s behavior for a path with nothing left to
        follow."""
        self.calls.append("resolve_path")
        if self.fail_resolve_path:
            raise self.fail_resolve_path
        current = path
        seen: set[Path] = set()
        while current in self.symlinks and current not in seen:
            seen.add(current)
            target = self.symlinks[current]
            current = target if target.is_absolute() else (current.parent / target)
        return current

    def copy_file(self, src: Path, dst: Path) -> None:
        self.calls.append("copy_file")
        self.copy_file_calls.append((src, dst))
        if self.fail_copy_file:
            raise self.fail_copy_file
        self.files.add(dst)

    def create_dir_exclusive(self, path: Path) -> None:
        """Story 4.2's teardown abandonment-journaling path -- mirrors
        ``test_loop_run.py::FakeFs``'s own identical method exactly (the same
        run-directory creation primitive, reused here for a teardown-minted
        "run")."""
        self.calls.append("create_dir_exclusive")
        if self.fail_create_dir_exclusive:
            raise self.fail_create_dir_exclusive
        self.dirs.add(path)

    def append_line(self, path: Path, line: str, *, fsync: bool) -> None:
        """Mirrors ``test_loop_run.py::FakeFs``'s own identical method."""
        self.calls.append("append_line")
        if self.fail_append_line:
            raise self.fail_append_line
        self.appended_lines.append((path, line, fsync))

    def acquire_advisory_lock(self, path: Path, *, timeout_s: float) -> AdvisoryLock:
        # `run_kit` (preflight's token-economy step) takes a per-home lock.
        # A no-op handle, the same shape `test_dispatch.py`'s FakeFs returns.
        self.calls.append("acquire_advisory_lock")
        return AdvisoryLock(path=path.with_suffix(path.suffix + ".lock"), handle=None)

    def release_advisory_lock(self, lock: AdvisoryLock) -> None:
        self.calls.append("release_advisory_lock")


class FakeHarness:
    """Story 1.7: a fake ``HarnessPort`` implementation -- drives
    ``run_preflight``'s I/O & Edge-Case Matrix without touching a real
    ``bmad_loop`` install (that lives in
    ``test_harness_bmadloop_preflight.py``). Every call is recorded in
    ``.calls`` for "no further checks ran" assertions, matching
    ``FakeVcs``/``FakeFs``'s own convention."""

    def __init__(self) -> None:
        self.binaries_present: set[str] = set()
        self.version: str | None = "0.11.0"
        self.multiplexer: tuple[str, bool] = ("tmux", True)
        self.fail_multiplexer: Exception | None = None
        self.adapter_binaries: dict[str, str] = {"claude": "claude"}
        self.adapter_seed_files_map: dict[str, tuple[str, ...]] = {"claude": ()}
        self.adapter_first_run_notes: dict[str, str] = {
            "claude": "run `claude` once in the project to accept workspace trust"
        }
        self.fail_adapter: Exception | None = None
        self.feed_error: str | None = None
        # 2026-09-10: Tier-3-vs-ledger drift check. Empty by default on
        # both sides -- `ledger_raw or tier3_raw` is falsy, so the drift
        # block is skipped and existing tests see no new findings/calls.
        self.ledger_statuses_map: dict[str, tuple[tuple[str, str], ...]] = {}
        self.fail_ledger_story_statuses: Exception | None = None
        # Story 6.3: `run_preflight`'s own new `gather_conformance_findings`
        # step. Empty by default -- no configured adapter's declared tree
        # differs from canonical -- so existing preflight tests (none of
        # which set this) see zero new findings/calls beyond this one.
        self.skill_trees: dict[str, str] = {}
        self.fail_skill_trees: Exception | None = None
        self.calls: list[str] = []

    def binary_present(self, binary: str) -> bool:
        self.calls.append(f"binary_present:{binary}")
        return binary in self.binaries_present

    def harness_version(self) -> str | None:
        self.calls.append("harness_version")
        return self.version

    def multiplexer_backend_available(self) -> tuple[str, bool]:
        self.calls.append("multiplexer_backend_available")
        if self.fail_multiplexer:
            raise self.fail_multiplexer
        return self.multiplexer

    def adapter_binary(self, adapter_name: str, project: Path) -> str:
        self.calls.append(f"adapter_binary:{adapter_name}")
        if self.fail_adapter:
            raise self.fail_adapter
        return self.adapter_binaries[adapter_name]

    def adapter_seed_files(self, adapter_name: str, project: Path) -> tuple[str, ...]:
        self.calls.append(f"adapter_seed_files:{adapter_name}")
        if self.fail_adapter:
            raise self.fail_adapter
        return self.adapter_seed_files_map.get(adapter_name, ())

    def adapter_first_run_note(self, adapter_name: str, project: Path) -> str:
        self.calls.append(f"adapter_first_run_note:{adapter_name}")
        if self.fail_adapter:
            raise self.fail_adapter
        return self.adapter_first_run_notes.get(adapter_name, "")

    def story_feed_error(self, project: Path) -> str | None:
        self.calls.append("story_feed_error")
        return self.feed_error

    def ledger_story_statuses(self, path: Path) -> tuple[tuple[str, str], ...]:
        self.calls.append(f"ledger_story_statuses:{path.name}")
        if self.fail_ledger_story_statuses:
            raise self.fail_ledger_story_statuses
        return self.ledger_statuses_map.get(path.name, ())

    def adapter_skill_trees(self, project: Path) -> dict[str, str]:
        """Story 6.3: `run_preflight`'s own new `gather_conformance_findings`
        step."""
        self.calls.append("adapter_skill_trees")
        if self.fail_skill_trees:
            raise self.fail_skill_trees
        return dict(self.skill_trees)


def _namespace(slug: str, *, fmt: str = "text") -> argparse.Namespace:
    return argparse.Namespace(slug=slug, format=fmt)


@pytest.fixture(autouse=True)
def _sandbox_loop_home_root(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Every test in this file drives ``cli/init.py``'s pure home-path
    arithmetic through the real ``BMAD_LOOP_HOME_ROOT`` env-var read (the
    one CLI-boundary I/O this module does even with fake ports injected) --
    pinned under ``tmp_path`` so no test can ever compute a path under the
    REAL ``~/.bmad-loops``."""
    monkeypatch.setenv("BMAD_LOOP_HOME_ROOT", str(tmp_path / "loop-homes"))


@pytest.fixture(autouse=True)
def _sandbox_state_home(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Story 1.7: same rationale as ``_sandbox_loop_home_root`` above, for
    ``run_preflight``'s ``MARSHAL_STATE_HOME`` read -- pinned under
    ``tmp_path`` so no preflight test can ever touch the REAL
    ``~/.local/state/pyforge-marshal/adapter-acknowledgements.json``."""
    monkeypatch.setenv("MARSHAL_STATE_HOME", str(tmp_path / "state-home"))


@pytest.fixture(autouse=True)
def _loop_homes_unparked(monkeypatch: pytest.MonkeyPatch) -> None:
    """Story 139.7 (MARSHL-CAP-309): the loop homes are parked, and every test here holds the
    machinery that stays, unreached, for the Story that un-parks (the preflight story-feed and Tier-3 drift checks); each runs it with the switch off.
    ``test_loop_homes_parked.py`` holds the parked behaviour."""
    from pyforge.marshal.core import status as status_core

    monkeypatch.setattr(status_core, "LOOP_HOMES_PARKED", False)


@pytest.fixture
def repo_root(tmp_path: Path) -> Path:
    return tmp_path / "repo"


def _provisioned_project(repo_root: Path, slug: str) -> set[Path]:
    return {repo_root / "_bmad-output" / "projects" / slug / "planning-artifacts"}


def _home_with_project(home: Path, slug: str) -> set[Path]:
    """A pre-existing home directory whose checked-out tree contains the
    project -- what the in-home project gate probes after the worktree
    step reports skipped."""
    return {home, home / "_bmad-output" / "projects" / slug / "planning-artifacts"}


def _tier3_paths(repo_root: Path, home: Path, slug: str) -> tuple[Path, Path]:
    """(canonical, local) Tier-3 paths for `slug`, matching `cli/init.py`'s
    own computation."""
    canonical = repo_root / "_bmad-output" / "projects" / slug / "implementation-artifacts"
    local = home / "_bmad-output" / "projects" / slug / "implementation-artifacts"
    return canonical, local


def _converge_tier3(fs: FakeFs, repo_root: Path, home: Path, slug: str) -> None:
    """Pre-seed `fs` so the `tier3_backlink` step is already converged
    (matching symlink + canonical dir present) -- used by tests that need
    to isolate the planning-artifacts marker/symlink pair from this new
    step's own writes, which otherwise land in the SAME `repoint_calls`
    list (both steps call `repoint_symlink_atomic`)."""
    canonical, local = _tier3_paths(repo_root, home, slug)
    fs.dirs.add(canonical)
    fs.symlinks[local] = canonical


# --- fresh provision -----------------------------------------------------------


def test_fresh_provision_all_steps_done(repo_root, capsys):
    fs = FakeFs(project_dirs=_provisioned_project(repo_root, "acme"))
    vcs = FakeVcs(repo_root=repo_root, worktree_dirs=fs.dirs)
    exit_code = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code == EXIT_OK
    out = capsys.readouterr().out
    assert "worktree: done" in out
    assert "tier3_backlink: done" in out
    assert "symlink: done" in out
    assert "marker: done" in out
    assert vcs.add_worktree_calls == [(repo_root, vcs.worktrees["loop/acme"], "loop/acme", "refs/heads/main")]


def test_fresh_provision_prints_launch_line(repo_root, capsys):
    fs = FakeFs(project_dirs=_provisioned_project(repo_root, "acme"))
    vcs = FakeVcs(repo_root=repo_root, worktree_dirs=fs.dirs)
    exit_code = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code == EXIT_OK
    out = capsys.readouterr().out
    assert "export BMAD_ACTIVE_PROJECT=acme" in out
    assert "cd " in out


def test_launch_line_quotes_a_home_path_with_spaces(repo_root, tmp_path, monkeypatch, capsys):
    """Review finding: the launch line embedded the home path unquoted, so
    a BMAD_LOOP_HOME_ROOT override containing a space produced a line that
    word-splits on paste instead of the AC's directly-pasteable command."""
    import shlex

    monkeypatch.setenv("BMAD_LOOP_HOME_ROOT", str(tmp_path / "my loops"))
    fs = FakeFs(project_dirs=_provisioned_project(repo_root, "acme"))
    vcs = FakeVcs(repo_root=repo_root, worktree_dirs=fs.dirs)
    exit_code = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code == EXIT_OK
    out = capsys.readouterr().out
    home = vcs.worktrees["loop/acme"]
    assert f"cd {shlex.quote(str(home))} && export BMAD_ACTIVE_PROJECT=acme" in out


def test_fresh_provision_writes_symlink_before_marker(repo_root):
    fs = FakeFs(project_dirs=_provisioned_project(repo_root, "acme"))
    vcs = FakeVcs(repo_root=repo_root, worktree_dirs=fs.dirs)
    run_init(_namespace("acme"), vcs=vcs, fs=fs)
    # symlink write recorded strictly before the marker write
    assert fs.calls.index("repoint_symlink_atomic") < fs.calls.index("write_text_atomic")


def test_fresh_provision_marker_and_symlink_agree_with_slug(repo_root):
    fs = FakeFs(project_dirs=_provisioned_project(repo_root, "acme"))
    vcs = FakeVcs(repo_root=repo_root, worktree_dirs=fs.dirs)
    run_init(_namespace("acme"), vcs=vcs, fs=fs)
    home = vcs.worktrees["loop/acme"]
    marker_path = home / "_bmad" / "custom" / ".active-project"
    link_path = home / "_bmad-output" / "planning-artifacts"
    assert fs.texts[marker_path].strip() == "acme"
    assert fs.symlinks[link_path] == Path("projects/acme/planning-artifacts")


# --- idempotent re-run -----------------------------------------------------------


def test_idempotent_rerun_all_steps_skipped_and_zero_writes(repo_root, capsys):
    fs = FakeFs(project_dirs=_provisioned_project(repo_root, "acme"))
    # worktree_dirs=fs.dirs: a successful add_worktree marks `home` as a
    # real dir on the SAME fake fs, exactly like a real `git worktree add`
    # would -- needed for the re-run's stale/prunable-worktree guard to see
    # the (fake) worktree as genuinely present, not phantom.
    vcs = FakeVcs(repo_root=repo_root, worktree_dirs=fs.dirs)
    first_exit = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert first_exit == EXIT_OK
    first_out = capsys.readouterr().out  # drain first run's output
    assert "tier3_backlink: done" in first_out

    writes_before = list(fs.write_calls)
    repoints_before = list(fs.repoint_calls)
    ensure_dir_calls_before = list(fs.ensure_dir_calls)
    remove_empty_dir_calls_before = list(fs.remove_empty_dir_calls)
    add_worktree_calls_before = list(vcs.add_worktree_calls)

    second_exit = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert second_exit == EXIT_OK
    out = capsys.readouterr().out
    assert "worktree: skipped" in out
    assert "tier3_backlink: skipped" in out
    assert "symlink: skipped" in out
    assert "marker: skipped" in out
    # zero NEW writes on the second call
    assert fs.write_calls == writes_before
    assert fs.repoint_calls == repoints_before
    assert fs.ensure_dir_calls == ensure_dir_calls_before
    assert fs.remove_empty_dir_calls == remove_empty_dir_calls_before
    assert vcs.add_worktree_calls == add_worktree_calls_before


# --- mcp.json render (Story 6.9, AD-43) -----------------------------------------


def test_init_no_mcp_servers_declared_skips_render(repo_root, capsys):
    fs = FakeFs(project_dirs=_provisioned_project(repo_root, "acme"))
    vcs = FakeVcs(repo_root=repo_root, worktree_dirs=fs.dirs)
    exit_code = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code == EXIT_OK
    out = capsys.readouterr().out
    assert "mcp_json: skipped" in out
    home = vcs.worktrees["loop/acme"]
    assert (home / ".mcp.json") not in fs.texts


def test_init_renders_mcp_json_when_declared(repo_root, tmp_path, monkeypatch, capsys):
    fs = FakeFs(project_dirs=_provisioned_project(repo_root, "acme"))
    vcs = FakeVcs(repo_root=repo_root, worktree_dirs=fs.dirs)

    policy_path = tmp_path / "marshal-policy.toml"
    policy_path.write_text(
        '[mcp_servers.atlas]\ncommand = "atlas-mcp"\nargs = ["--stdio"]\n',
        encoding="utf-8",
    )
    monkeypatch.setattr(init_module, "conventional_project_policy_path", lambda slug: policy_path)

    exit_code = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code == EXIT_OK
    out = capsys.readouterr().out
    assert "mcp_json: done" in out
    home = vcs.worktrees["loop/acme"]
    rendered = json.loads(fs.texts[home / ".mcp.json"])
    assert rendered["mcpServers"]["atlas"]["command"] == "atlas-mcp"
    assert rendered["mcpServers"]["atlas"]["args"] == ["--stdio"]


def test_init_second_run_does_not_overwrite_hand_edited_mcp_json(repo_root, tmp_path, monkeypatch, capsys):
    """Seed-not-overwrite (AC): a second ``marshal init`` run against an
    already-rendered ``.mcp.json`` -- including one an operator hand-edited
    -- leaves it byte-for-byte untouched, identical to Story 1.7's adapter
    seed files."""
    fs = FakeFs(project_dirs=_provisioned_project(repo_root, "acme"))
    vcs = FakeVcs(repo_root=repo_root, worktree_dirs=fs.dirs)

    policy_path = tmp_path / "marshal-policy.toml"
    policy_path.write_text('[mcp_servers.atlas]\ncommand = "atlas-mcp"\n', encoding="utf-8")
    monkeypatch.setattr(init_module, "conventional_project_policy_path", lambda slug: policy_path)

    first_exit = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert first_exit == EXIT_OK
    capsys.readouterr()

    home = vcs.worktrees["loop/acme"]
    mcp_path = home / ".mcp.json"
    fs.texts[mcp_path] = '{"mcpServers": {"hand-edited": {"command": "custom"}}}'
    writes_before = list(fs.write_calls)

    second_exit = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert second_exit == EXIT_OK
    out = capsys.readouterr().out
    assert "mcp_json: skipped" in out
    assert fs.write_calls == writes_before  # zero new writes -- untouched
    assert fs.texts[mcp_path] == '{"mcpServers": {"hand-edited": {"command": "custom"}}}'


def test_init_mcp_json_write_failure_reports_finding(repo_root, tmp_path, monkeypatch, capsys):
    """``fs.fail_write_text`` fails EVERY ``write_text_atomic`` call, so the
    provisioning steps are converged (skipped) on a FIRST run before the
    policy declares any ``mcp_servers`` -- the failure is injected only on
    the SECOND run, once worktree/tier3_backlink/symlink/marker are all
    already ``skipped`` and the mcp.json render is the only write left to
    attempt."""
    fs = FakeFs(project_dirs=_provisioned_project(repo_root, "acme"))
    vcs = FakeVcs(repo_root=repo_root, worktree_dirs=fs.dirs)

    first_exit = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert first_exit == EXIT_OK
    capsys.readouterr()

    policy_path = tmp_path / "marshal-policy.toml"
    policy_path.write_text('[mcp_servers.atlas]\ncommand = "atlas-mcp"\n', encoding="utf-8")
    monkeypatch.setattr(init_module, "conventional_project_policy_path", lambda slug: policy_path)
    fs.fail_write_text = FsError("disk full")

    exit_code = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-INIT-004" in out


# --- malformed slug: MRS-INIT-001, no I/O at all --------------------------------


@pytest.mark.parametrize("bad_slug", ["", "../evil", "a/b", ".", "..", "has space", "a\\b"])
def test_malformed_slug_reports_finding_with_zero_io(repo_root, bad_slug, capsys):
    vcs = FakeVcs(repo_root=repo_root)
    fs = FakeFs()
    exit_code = run_init(_namespace(bad_slug), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-INIT-001" in out
    assert vcs.calls == []
    assert fs.calls == []


# --- unknown project: MRS-INIT-002, no worktree created -------------------------


def test_unknown_project_reports_finding_and_creates_no_worktree(repo_root, capsys):
    vcs = FakeVcs(repo_root=repo_root)
    fs = FakeFs()  # no project dirs registered
    exit_code = run_init(_namespace("ghost-project"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-INIT-002" in out
    assert vcs.add_worktree_calls == []
    assert "worktree_path_for_branch" not in vcs.calls


def test_project_dir_without_planning_artifacts_reports_mrs_init_002(repo_root, capsys):
    """Review finding: the project dir existing is not enough -- without
    this check, a project missing its planning-artifacts subdirectory would
    pass this gate and the symlink step would create a DANGLING link."""
    vcs = FakeVcs(repo_root=repo_root)
    fs = FakeFs(project_dirs={repo_root / "_bmad-output" / "projects" / "acme"})
    exit_code = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-INIT-002" in out
    assert vcs.add_worktree_calls == []


# --- worktree op fails: MRS-INIT-004 --------------------------------------------


def test_worktree_add_failure_reports_finding_and_stops(repo_root, capsys):
    vcs = FakeVcs(repo_root=repo_root)
    vcs.fail_add_worktree = VcsCommandError("locked index")
    fs = FakeFs(project_dirs=_provisioned_project(repo_root, "acme"))
    exit_code = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-INIT-004" in out
    assert "worktree: failed" in out
    assert "symlink: failed" in out
    assert "marker: failed" in out
    assert fs.write_calls == []
    assert fs.repoint_calls == []


def test_repo_root_resolution_failure_reports_mrs_init_004(repo_root, capsys):
    vcs = FakeVcs(repo_root=repo_root)
    vcs.fail_repo_common_root = VcsCommandError("not a git repo")
    fs = FakeFs()
    exit_code = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-INIT-004" in out
    assert fs.calls == []  # never got far enough to check the project dir


def test_worktree_conflict_at_a_different_path_reports_mrs_init_004(repo_root, tmp_path, capsys):
    vcs = FakeVcs(repo_root=repo_root)
    elsewhere = tmp_path / "elsewhere"
    vcs.worktrees["loop/acme"] = elsewhere
    fs = FakeFs(project_dirs=_provisioned_project(repo_root, "acme"))
    exit_code = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-INIT-004" in out
    assert vcs.add_worktree_calls == []


def test_stale_worktree_entry_reports_finding_instead_of_skipping(repo_root, tmp_path, capsys):
    """Review finding: git can still register a worktree whose directory was
    deleted by hand rather than via `git worktree remove` (this repo's own
    history: a failed removal still de-registers). Trusting the git record
    alone would silently write marker/symlink into a phantom path."""
    vcs = FakeVcs(repo_root=repo_root)
    home = tmp_path / "loop-homes" / "acme"
    vcs.worktrees["loop/acme"] = home
    fs = FakeFs(project_dirs=_provisioned_project(repo_root, "acme"))  # home NOT in fs.dirs
    exit_code = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-INIT-004" in out
    assert "prune" in out
    assert fs.write_calls == []
    assert fs.repoint_calls == []


# --- marker/symlink desync: MRS-INIT-003, blocking before any write ------------


def test_marker_symlink_desync_blocks_before_any_write(repo_root, tmp_path, capsys):
    vcs = FakeVcs(repo_root=repo_root)
    home = tmp_path / "loop-homes" / "acme"
    vcs.worktrees["loop/acme"] = home
    fs = FakeFs(project_dirs=_provisioned_project(repo_root, "acme") | _home_with_project(home, "acme"))
    # Pre-converge the (independent) tier3_backlink step so its own write
    # doesn't land in the same fs.repoint_calls list this test inspects --
    # this test's own concern is the planning-artifacts marker/symlink pair.
    _converge_tier3(fs, repo_root, home, "acme")
    fs.texts[home / "_bmad" / "custom" / ".active-project"] = "other-project\n"
    fs.symlinks[home / "_bmad-output" / "planning-artifacts"] = Path("projects/yet-another/planning-artifacts")
    _seed_real_home_scope(
        home,
        marker="other-project",
        planning_target="projects/yet-another/planning-artifacts",
    )
    exit_code = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-INIT-003" in out
    assert "tier3_backlink: skipped" in out
    assert fs.write_calls == []
    assert fs.repoint_calls == []


def test_home_agreeing_on_wrong_project_is_refused(repo_root, tmp_path, capsys):
    """DW-1-4-2 blind spot (2) / Story 20.7 CAP-3: marker+planning agree on a
    different project than requested — refuse, do not silently reconcile."""
    vcs = FakeVcs(repo_root=repo_root)
    home = tmp_path / "loop-homes" / "acme"
    vcs.worktrees["loop/acme"] = home
    fs = FakeFs(project_dirs=_provisioned_project(repo_root, "acme") | _home_with_project(home, "acme"))
    _converge_tier3(fs, repo_root, home, "acme")
    fs.texts[home / "_bmad" / "custom" / ".active-project"] = "other-project\n"
    fs.symlinks[home / "_bmad-output" / "planning-artifacts"] = Path("projects/other-project/planning-artifacts")
    _seed_real_home_scope(
        home,
        marker="other-project",
        planning_target="projects/other-project/planning-artifacts",
    )
    exit_code = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-INIT-003" in out
    assert "other-project" in out
    assert fs.write_calls == []
    assert fs.repoint_calls == []


def test_marker_alone_with_no_symlink_is_not_a_desync(repo_root, tmp_path):
    """Only ONE of marker/symlink present is a partial (not-yet-converged)
    state, not a desync -- the blocking check requires BOTH to disagree."""
    vcs = FakeVcs(repo_root=repo_root)
    home = tmp_path / "loop-homes" / "acme"
    vcs.worktrees["loop/acme"] = home
    fs = FakeFs(project_dirs=_provisioned_project(repo_root, "acme") | _home_with_project(home, "acme"))
    fs.texts[home / "_bmad" / "custom" / ".active-project"] = "some-stale-value\n"
    exit_code = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code == EXIT_OK
    assert fs.repoint_calls  # symlink still got written
    assert fs.write_calls  # marker got corrected to acme


# --- symlink/marker write failures: MRS-INIT-004 --------------------------------


def test_symlink_write_failure_stops_before_marker(repo_root, tmp_path, capsys):
    home = tmp_path / "loop-homes" / "acme"
    fs = FakeFs(project_dirs=_provisioned_project(repo_root, "acme"))
    vcs = FakeVcs(repo_root=repo_root, worktree_dirs=fs.dirs)
    vcs.worktrees["loop/acme"] = home
    fs.dirs |= _home_with_project(home, "acme")
    # Pre-converge tier3_backlink so `fail_repoint` (which fails EVERY
    # repoint_symlink_atomic call, tier3's included) hits the
    # planning-artifacts symlink step specifically, not this independent one.
    _converge_tier3(fs, repo_root, home, "acme")
    fs.fail_repoint = FsError("disk full")
    exit_code = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-INIT-004" in out
    assert "symlink: failed" in out
    assert "marker: failed" in out
    assert fs.write_calls == []  # marker was never attempted


def test_marker_write_failure_reports_finding(repo_root, capsys):
    fs = FakeFs(project_dirs=_provisioned_project(repo_root, "acme"))
    vcs = FakeVcs(repo_root=repo_root, worktree_dirs=fs.dirs)
    fs.fail_write_text = FsError("disk full")
    exit_code = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-INIT-004" in out
    assert "symlink: done" in out
    assert "marker: failed" in out


# --- JSON envelope + schema validation -------------------------------------------


def test_json_format_emits_a_schema_valid_envelope(repo_root):
    fs = FakeFs(project_dirs=_provisioned_project(repo_root, "acme"))
    vcs = FakeVcs(repo_root=repo_root, worktree_dirs=fs.dirs)
    import io
    import sys

    captured = io.StringIO()
    old_stdout = sys.stdout
    sys.stdout = captured
    try:
        exit_code = run_init(_namespace("acme", fmt="json"), vcs=vcs, fs=fs)
    finally:
        sys.stdout = old_stdout
    assert exit_code == EXIT_OK
    payload = json.loads(captured.getvalue())
    schema = json.loads(_SCHEMA_PATH.read_text(encoding="utf-8"))
    jsonschema.validate(instance=payload, schema=compose(BASE_ENVELOPE_SCHEMA, schema))
    assert payload["command"] == "init"
    assert payload["status"] == "ok"
    assert payload["data"]["launch_line"] == (f"cd {vcs.worktrees['loop/acme']} && export BMAD_ACTIVE_PROJECT=acme")


def test_json_format_error_path_has_no_launch_line(repo_root):
    vcs = FakeVcs(repo_root=repo_root)
    fs = FakeFs()  # unknown project
    import io
    import sys

    captured = io.StringIO()
    old_stdout = sys.stdout
    sys.stdout = captured
    try:
        exit_code = run_init(_namespace("ghost", fmt="json"), vcs=vcs, fs=fs)
    finally:
        sys.stdout = old_stdout
    assert exit_code != EXIT_OK
    payload = json.loads(captured.getvalue())
    assert "launch_line" not in payload["data"]
    assert payload["findings"][0]["code"] == "MRS-INIT-002"


# --- in-home project gate: the tree the symlink resolves in ---------------------


def test_project_missing_from_home_tree_blocks_before_symlink(repo_root, capsys):
    """Review finding: the pre-flight gate checks the MAIN CHECKOUT's tree,
    but the symlink resolves inside the HOME's tree (minted from `main` or a
    pre-existing loop branch). An uncommitted brand-new project passed the
    pre-flight and init exited 0 having written a DANGLING symlink."""
    fs = FakeFs(project_dirs=_provisioned_project(repo_root, "acme"))
    vcs = FakeVcs(repo_root=repo_root, worktree_dirs=fs.dirs)
    vcs.populate_home_project_dir = False  # `main` does not carry the project
    exit_code = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-INIT-004" in out
    assert "planning-artifacts" in out
    assert fs.write_calls == []
    assert fs.repoint_calls == []


def test_project_missing_from_a_preexisting_home_tree_blocks_too(repo_root, tmp_path, capsys):
    """Attach path: a stale loop/<slug> branch whose tree no longer carries
    the project must block the same way, not report all-skipped."""
    vcs = FakeVcs(repo_root=repo_root)
    home = tmp_path / "loop-homes" / "acme"
    vcs.worktrees["loop/acme"] = home
    fs = FakeFs(project_dirs=_provisioned_project(repo_root, "acme") | {home})
    exit_code = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-INIT-004" in out
    assert fs.write_calls == []
    assert fs.repoint_calls == []


# --- unrecognized symlink target: blocked, never silently repointed -------------


def test_unparseable_symlink_target_blocks_as_desync(repo_root, tmp_path, capsys):
    """Review finding: a symlink whose target does not parse as
    projects/<slug>/planning-artifacts (hand repair, older tooling) slipped
    past the both-slugs-parse desync check and was silently repointed --
    exactly the overwrite MRS-INIT-003 exists to refuse."""
    vcs = FakeVcs(repo_root=repo_root)
    home = tmp_path / "loop-homes" / "acme"
    vcs.worktrees["loop/acme"] = home
    fs = FakeFs(project_dirs=_provisioned_project(repo_root, "acme") | _home_with_project(home, "acme"))
    # Pre-converge the independent tier3_backlink step -- see the comment in
    # test_marker_symlink_desync_blocks_before_any_write.
    _converge_tier3(fs, repo_root, home, "acme")
    fs.symlinks[home / "_bmad-output" / "planning-artifacts"] = Path("/somewhere/else/planning-artifacts")
    _seed_real_home_scope(
        home,
        planning_target="/somewhere/else/planning-artifacts",
    )
    exit_code = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-INIT-003" in out
    assert fs.write_calls == []
    assert fs.repoint_calls == []


# --- environment failures land in the envelope, never a raw traceback -----------


def test_deleted_cwd_reports_mrs_init_004(repo_root, capsys, monkeypatch):
    """Review finding: Path.cwd() raises OSError when the invocation
    directory was deleted underneath the process (routine around concurrent
    worktree teardown) -- previously escaped as a raw traceback."""

    def _cwd_gone(cls):
        raise FileNotFoundError("current working directory was deleted")

    monkeypatch.setattr("pathlib.Path.cwd", classmethod(_cwd_gone))
    vcs = FakeVcs(repo_root=repo_root)
    fs = FakeFs()
    exit_code = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-INIT-004" in out
    assert "working directory" in out
    assert vcs.calls == []


def test_unresolvable_home_reports_mrs_init_004(repo_root, capsys, monkeypatch):
    """Review finding: with BMAD_LOOP_HOME_ROOT unset and HOME unresolvable
    (cron/systemd -- Marshal's own unattended context), Path.home() raises
    RuntimeError -- previously escaped as a raw traceback."""
    monkeypatch.delenv("BMAD_LOOP_HOME_ROOT")

    def _no_home(cls):
        raise RuntimeError("could not determine a home directory")

    monkeypatch.setattr("pathlib.Path.home", classmethod(_no_home))
    vcs = FakeVcs(repo_root=repo_root)
    fs = FakeFs(project_dirs=_provisioned_project(repo_root, "acme"))
    exit_code = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-INIT-004" in out
    assert "loop-home root" in out
    assert vcs.add_worktree_calls == []


# --- git-ref-invalid slug shapes: crisp MRS-INIT-001, no I/O --------------------


@pytest.mark.parametrize("bad_slug", ["x.lock", ".foo", "foo.", "a..b"])
def test_git_ref_invalid_slug_shapes_report_mrs_init_001(repo_root, bad_slug, capsys):
    """Review finding: these pass the shared slug shape check but git
    refuses them inside loop/<slug> -- they died later as an opaque
    MRS-INIT-004 carrying raw git stderr instead of this pre-I/O
    rejection."""
    vcs = FakeVcs(repo_root=repo_root)
    fs = FakeFs()
    exit_code = run_init(_namespace(bad_slug), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-INIT-001" in out
    assert "branch" in out
    assert vcs.calls == []
    assert fs.calls == []


# --- relative BMAD_LOOP_HOME_ROOT is anchored before any writer sees it ---------


def test_relative_loop_home_root_is_anchored_absolute(repo_root, tmp_path, monkeypatch):
    """Review finding: a relative override was resolved against repo_root
    by `git -C` but against the CWD by LocalFs -- two writers, two homes,
    exit 0. Anchoring to the CWD once keeps every consumer on one path."""
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("BMAD_LOOP_HOME_ROOT", "rel-loop-homes")
    fs = FakeFs(project_dirs=_provisioned_project(repo_root, "acme"))
    vcs = FakeVcs(repo_root=repo_root, worktree_dirs=fs.dirs)
    exit_code = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code == EXIT_OK
    (_, home, _, _) = vcs.add_worktree_calls[0]
    assert home.is_absolute()
    assert home == tmp_path / "rel-loop-homes" / "acme"


# --- tier3_backlink (Story 1.5): the full I/O & Edge-Case Matrix ---------------


def test_tier3_backlink_fresh_creates_canonical_and_symlink(repo_root, capsys):
    fs = FakeFs(project_dirs=_provisioned_project(repo_root, "acme"))
    vcs = FakeVcs(repo_root=repo_root, worktree_dirs=fs.dirs)
    exit_code = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code == EXIT_OK
    out = capsys.readouterr().out
    assert "tier3_backlink: done" in out
    home = vcs.worktrees["loop/acme"]
    canonical, local = _tier3_paths(repo_root, home, "acme")
    assert canonical in fs.dirs
    assert fs.symlinks[local] == canonical


def test_tier3_backlink_self_heal_recreates_missing_canonical_dir(repo_root, tmp_path, capsys):
    """Symlink target already matches canonical, but the canonical directory
    itself is missing on disk (e.g. hand-deleted) -- recreated, symlink
    rewritten, still reports `done` (not `skipped`)."""
    vcs = FakeVcs(repo_root=repo_root)
    home = tmp_path / "loop-homes" / "acme"
    vcs.worktrees["loop/acme"] = home
    canonical, local = _tier3_paths(repo_root, home, "acme")
    fs = FakeFs(project_dirs=_provisioned_project(repo_root, "acme") | _home_with_project(home, "acme"))
    fs.symlinks[local] = canonical  # matches, but canonical dir absent from fs.dirs
    exit_code = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code == EXIT_OK
    out = capsys.readouterr().out
    assert "tier3_backlink: done" in out
    assert canonical in fs.dirs
    assert fs.symlinks[local] == canonical


def test_tier3_backlink_stale_empty_local_dir_is_replaced(repo_root, tmp_path, capsys):
    vcs = FakeVcs(repo_root=repo_root)
    home = tmp_path / "loop-homes" / "acme"
    vcs.worktrees["loop/acme"] = home
    canonical, local = _tier3_paths(repo_root, home, "acme")
    fs = FakeFs(
        project_dirs=_provisioned_project(repo_root, "acme")
        | _home_with_project(home, "acme")
        | {local}  # a real, empty local directory -- no symlink
    )
    exit_code = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code == EXIT_OK
    out = capsys.readouterr().out
    assert "tier3_backlink: done" in out
    assert local in fs.remove_empty_dir_calls
    assert fs.symlinks[local] == canonical


def test_tier3_backlink_real_nonempty_local_dir_reports_mrs_init_005(repo_root, tmp_path, capsys):
    vcs = FakeVcs(repo_root=repo_root)
    home = tmp_path / "loop-homes" / "acme"
    vcs.worktrees["loop/acme"] = home
    canonical, local = _tier3_paths(repo_root, home, "acme")
    fs = FakeFs(project_dirs=_provisioned_project(repo_root, "acme") | _home_with_project(home, "acme") | {local})
    fs.non_empty_dirs.add(local)
    exit_code = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-INIT-005" in out
    assert str(local) in out
    assert str(canonical) in out
    # left untouched: no write attempted, the directory is still present
    assert local in fs.dirs
    assert fs.ensure_dir_calls == []
    assert local not in fs.symlinks


def test_tier3_backlink_wrong_target_symlink_is_repointed_silently(repo_root, tmp_path, capsys):
    vcs = FakeVcs(repo_root=repo_root)
    home = tmp_path / "loop-homes" / "acme"
    vcs.worktrees["loop/acme"] = home
    canonical, local = _tier3_paths(repo_root, home, "acme")
    fs = FakeFs(project_dirs=_provisioned_project(repo_root, "acme") | _home_with_project(home, "acme"))
    fs.symlinks[local] = Path("/somewhere/else/implementation-artifacts")
    exit_code = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code == EXIT_OK
    out = capsys.readouterr().out
    assert "tier3_backlink: done" in out
    assert fs.symlinks[local] == canonical


def test_tier3_backlink_read_symlink_failure_reports_mrs_init_004(repo_root, capsys):
    fs = FakeFs(project_dirs=_provisioned_project(repo_root, "acme"))
    vcs = FakeVcs(repo_root=repo_root, worktree_dirs=fs.dirs)
    fs.fail_read_symlink = FsError("permission denied")
    exit_code = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-INIT-004" in out
    assert "tier3_backlink: failed" in out


def test_tier3_backlink_remove_empty_dir_failure_reports_mrs_init_004(repo_root, tmp_path, capsys):
    vcs = FakeVcs(repo_root=repo_root)
    home = tmp_path / "loop-homes" / "acme"
    vcs.worktrees["loop/acme"] = home
    _, local = _tier3_paths(repo_root, home, "acme")
    fs = FakeFs(project_dirs=_provisioned_project(repo_root, "acme") | _home_with_project(home, "acme") | {local})
    fs.fail_remove_empty_dir = FsError("permission denied")
    exit_code = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-INIT-004" in out
    assert "tier3_backlink: failed" in out


def test_tier3_backlink_ensure_dir_failure_reports_mrs_init_004(repo_root, capsys):
    fs = FakeFs(project_dirs=_provisioned_project(repo_root, "acme"))
    vcs = FakeVcs(repo_root=repo_root, worktree_dirs=fs.dirs)
    fs.fail_ensure_dir = FsError("disk full")
    exit_code = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-INIT-004" in out
    assert "tier3_backlink: failed" in out
    assert fs.repoint_calls == []  # never reached


def test_tier3_backlink_repoint_failure_reports_mrs_init_004(repo_root, capsys):
    fs = FakeFs(project_dirs=_provisioned_project(repo_root, "acme"))
    vcs = FakeVcs(repo_root=repo_root, worktree_dirs=fs.dirs)
    fs.fail_repoint = FsError("disk full")
    exit_code = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-INIT-004" in out
    assert "tier3_backlink: failed" in out
    assert "symlink: failed" in out
    assert "marker: failed" in out
    assert fs.write_calls == []


# --- top-level implementation-artifacts link (Story 136.8) ----------------------
# The installed BMAD config resolves ``implementation_artifacts`` to the home's
# TOP-LEVEL ``_bmad-output/implementation-artifacts``. ``init``'s ``symlink``
# step creates it, relative, only where nothing is there: a link it did not
# shape, or a real directory or file, is refused and left alone.


def _top_level_implementation_link(home: Path) -> Path:
    return home / "_bmad-output" / "implementation-artifacts"


def _top_level_implementation_target(slug: str) -> Path:
    return Path("projects") / slug / "implementation-artifacts"


def _existing_home(fs: FakeFs, vcs: FakeVcs, repo_root: Path, home: Path, slug: str) -> None:
    """A registered home whose tree carries the project and whose nested
    Tier-3 backlink is converged, so the only repoints a run can record are
    the two top-level links'."""
    vcs.worktrees[f"loop/{slug}"] = home
    fs.dirs |= _home_with_project(home, slug)
    _converge_tier3(fs, repo_root, home, slug)


def _real_tree(repo_root: Path, tmp_path: Path, slug: str) -> tuple[FakeVcs, Path]:
    """What the real ``LocalFs`` needs under ``tmp_path``: the main checkout's
    project directory, and an already-registered home whose tree carries the
    project. Git stays faked."""
    (repo_root / "_bmad-output" / "projects" / slug / "planning-artifacts").mkdir(parents=True)
    home = tmp_path / "loop-homes" / slug
    (home / "_bmad-output" / "projects" / slug / "planning-artifacts").mkdir(parents=True)
    vcs = FakeVcs(repo_root=repo_root)
    vcs.worktrees[f"loop/{slug}"] = home
    return vcs, home


def test_top_level_implementation_link_is_created_relative_on_fresh_provision(repo_root, capsys):
    fs = FakeFs(project_dirs=_provisioned_project(repo_root, "acme"))
    vcs = FakeVcs(repo_root=repo_root, worktree_dirs=fs.dirs)
    exit_code = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code == EXIT_OK
    assert "symlink: done" in capsys.readouterr().out
    home = vcs.worktrees["loop/acme"]
    target = fs.symlinks.get(_top_level_implementation_link(home))
    assert target == _top_level_implementation_target("acme")
    assert not target.is_absolute()


def test_top_level_implementation_link_is_written_after_the_nested_backlink_and_before_the_marker(repo_root):
    fs = FakeFs(project_dirs=_provisioned_project(repo_root, "acme"))
    vcs = FakeVcs(repo_root=repo_root, worktree_dirs=fs.dirs)
    assert run_init(_namespace("acme"), vcs=vcs, fs=fs) == EXIT_OK
    home = vcs.worktrees["loop/acme"]
    _, local = _tier3_paths(repo_root, home, "acme")
    assert fs.repoint_calls == [
        local,
        home / "_bmad-output" / "planning-artifacts",
        _top_level_implementation_link(home),
    ]
    # The marker never advances past a link: every repoint precedes its write.
    last_repoint = max(index for index, call in enumerate(fs.calls) if call == "repoint_symlink_atomic")
    assert last_repoint < fs.calls.index("write_text_atomic")


def test_top_level_implementation_link_is_added_to_a_home_converged_without_it_then_a_rerun_writes_nothing(
    repo_root, tmp_path, capsys
):
    """The eight loop homes' state on 2026-12-06: worktree, nested backlink,
    planning link and marker converged, the top-level link absent. One run
    writes that link and nothing else; the next writes nothing at all."""
    home = tmp_path / "loop-homes" / "acme"
    fs = FakeFs(project_dirs=_provisioned_project(repo_root, "acme"))
    vcs = FakeVcs(repo_root=repo_root, worktree_dirs=fs.dirs)
    _existing_home(fs, vcs, repo_root, home, "acme")
    planning_target = Path("projects") / "acme" / "planning-artifacts"
    fs.texts[home / "_bmad" / "custom" / ".active-project"] = "acme\n"
    fs.symlinks[home / "_bmad-output" / "planning-artifacts"] = planning_target
    _seed_real_home_scope(home, marker="acme", planning_target=planning_target)
    link = _top_level_implementation_link(home)

    assert run_init(_namespace("acme"), vcs=vcs, fs=fs) == EXIT_OK
    out = capsys.readouterr().out
    assert fs.repoint_calls == [link]
    assert fs.symlinks[link] == _top_level_implementation_target("acme")
    assert fs.write_calls == []
    assert fs.ensure_dir_calls == []
    assert fs.remove_empty_dir_calls == []
    assert vcs.add_worktree_calls == []
    for line in ("worktree: skipped", "tier3_backlink: skipped", "symlink: done", "marker: skipped"):
        assert line in out

    assert run_init(_namespace("acme"), vcs=vcs, fs=fs) == EXIT_OK
    out = capsys.readouterr().out
    for line in ("worktree: skipped", "tier3_backlink: skipped", "symlink: skipped", "marker: skipped"):
        assert line in out
    assert fs.repoint_calls == [link]  # nothing new
    assert fs.write_calls == []
    assert fs.ensure_dir_calls == []
    assert fs.remove_empty_dir_calls == []


@pytest.mark.parametrize("marker", [None, "other-project"], ids=["link-alone", "marker-agrees-with-link"])
def test_top_level_implementation_link_naming_another_project_is_refused_and_never_repointed(
    repo_root, tmp_path, capsys, marker
):
    """``init`` allows a partial home, so the desync guard lets both of these
    through (no two recognized corners disagree). The link's own check must
    refuse: writing the planning link and the marker for ``acme`` beside a
    link that names another project would make the drift, not report it."""
    home = tmp_path / "loop-homes" / "acme"
    fs = FakeFs(project_dirs=_provisioned_project(repo_root, "acme"))
    vcs = FakeVcs(repo_root=repo_root, worktree_dirs=fs.dirs)
    _existing_home(fs, vcs, repo_root, home, "acme")
    link = _top_level_implementation_link(home)
    foreign = _top_level_implementation_target("other-project")
    fs.symlinks[link] = foreign
    if marker is not None:
        fs.texts[home / "_bmad" / "custom" / ".active-project"] = marker + "\n"
    _seed_real_home_scope(home, marker=marker, implementation_target=foreign)

    exit_code = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-INIT-003" in out
    assert str(link) in out
    assert "other-project" in out
    assert "symlink: failed" in out
    assert "marker: failed" in out
    assert fs.symlinks[link] == foreign
    assert fs.repoint_calls == []
    assert fs.write_calls == []


def test_top_level_implementation_link_with_an_unrecognized_target_is_refused_and_never_repointed(
    repo_root, tmp_path, capsys
):
    home = tmp_path / "loop-homes" / "acme"
    fs = FakeFs(project_dirs=_provisioned_project(repo_root, "acme"))
    vcs = FakeVcs(repo_root=repo_root, worktree_dirs=fs.dirs)
    _existing_home(fs, vcs, repo_root, home, "acme")
    link = _top_level_implementation_link(home)
    unshaped = Path("/somewhere/else/implementation-artifacts")
    fs.symlinks[link] = unshaped
    _seed_real_home_scope(home, implementation_target=unshaped)

    exit_code = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-INIT-003" in out
    assert str(link) in out
    assert "symlink: failed" in out
    assert "marker: failed" in out
    assert fs.symlinks[link] == unshaped
    assert fs.repoint_calls == []
    assert fs.write_calls == []


@pytest.mark.parametrize("occupant", ["empty-directory", "non-empty-directory", "file"])
def test_top_level_implementation_real_occupant_is_refused_named_and_never_removed(
    repo_root, tmp_path, capsys, occupant
):
    """Unlike the nested backlink step, not even an EMPTY real directory is
    cleared here: nothing real at this path is ever deleted or replaced."""
    home = tmp_path / "loop-homes" / "acme"
    fs = FakeFs(project_dirs=_provisioned_project(repo_root, "acme"))
    vcs = FakeVcs(repo_root=repo_root, worktree_dirs=fs.dirs)
    _existing_home(fs, vcs, repo_root, home, "acme")
    link = _top_level_implementation_link(home)
    if occupant == "file":
        fs.files.add(link)
    else:
        fs.dirs.add(link)
        if occupant == "non-empty-directory":
            fs.non_empty_dirs.add(link)

    exit_code = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-INIT-005" in out
    assert str(link) in out
    assert "symlink: failed" in out
    assert "marker: failed" in out
    assert fs.remove_empty_dir_calls == []
    assert link not in fs.symlinks
    assert link in (fs.files if occupant == "file" else fs.dirs)
    assert fs.repoint_calls == []
    assert fs.write_calls == []


def test_top_level_implementation_link_write_failure_reports_mrs_init_004_and_stops_before_the_marker(
    repo_root, tmp_path, capsys
):
    home = tmp_path / "loop-homes" / "acme"
    fs = FakeFs(project_dirs=_provisioned_project(repo_root, "acme"))
    vcs = FakeVcs(repo_root=repo_root, worktree_dirs=fs.dirs)
    _existing_home(fs, vcs, repo_root, home, "acme")
    # The planning link is converged, so the only repoint this run attempts
    # -- and `fail_repoint` fails -- is the top-level implementation link's.
    planning_target = Path("projects") / "acme" / "planning-artifacts"
    fs.symlinks[home / "_bmad-output" / "planning-artifacts"] = planning_target
    _seed_real_home_scope(home, planning_target=planning_target)
    fs.fail_repoint = FsError("disk full")

    exit_code = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-INIT-004" in out
    assert "symlink: failed" in out
    assert "marker: failed" in out
    assert fs.repoint_calls == [_top_level_implementation_link(home)]
    assert fs.write_calls == []  # the marker was never attempted


class _OneLinkUnreadableFs(FakeFs):
    """``read_symlink_target`` fails for one path only. ``fail_read_symlink``
    fails every read, so it can only ever reach the nested backlink's."""

    def __init__(self, *, unreadable: Path, project_dirs: set[Path]) -> None:
        super().__init__(project_dirs=project_dirs)
        self.unreadable = unreadable

    def read_symlink_target(self, path: Path) -> Path | None:
        if path == self.unreadable:
            self.calls.append("read_symlink_target")
            raise FsError("permission denied")
        return super().read_symlink_target(path)


def test_top_level_implementation_link_read_failure_reports_mrs_init_004_before_any_write(repo_root, tmp_path, capsys):
    home = tmp_path / "loop-homes" / "acme"
    fs = _OneLinkUnreadableFs(
        unreadable=_top_level_implementation_link(home),
        project_dirs=_provisioned_project(repo_root, "acme"),
    )
    vcs = FakeVcs(repo_root=repo_root, worktree_dirs=fs.dirs)
    _existing_home(fs, vcs, repo_root, home, "acme")

    exit_code = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-INIT-004" in out
    assert "reading marker/symlink state" in out
    assert "symlink: failed" in out
    assert "marker: failed" in out
    assert fs.repoint_calls == []
    assert fs.write_calls == []


def test_top_level_implementation_link_on_a_real_tree_satisfies_verify_scope_and_a_rerun_changes_nothing(
    repo_root, tmp_path, capsys
):
    vcs, home = _real_tree(repo_root, tmp_path, "acme")
    assert run_init(_namespace("acme"), vcs=vcs, fs=LocalFs()) == EXIT_OK
    capsys.readouterr()

    link = _top_level_implementation_link(home)
    canonical, local = _tier3_paths(repo_root, home, "acme")
    assert link.is_symlink()
    assert link.readlink() == _top_level_implementation_target("acme")
    assert link.resolve() == canonical.resolve()
    assert verify_scope(home, "acme") is None
    # The path the installed BMAD config names reaches the one canonical store.
    (link / "sprint-status.yaml").write_text("development_status: {}\n", encoding="utf-8")
    assert (canonical / "sprint-status.yaml").is_file()

    # A repoint replaces the link (a new inode) and touches its directory, so
    # unchanged inodes and mtimes are the zero-write proof on a real tree.
    watched = (
        link,
        home / "_bmad-output" / "planning-artifacts",
        local,
        home / "_bmad" / "custom" / ".active-project",
        home / "_bmad-output",
    )
    before = [(os.lstat(path).st_ino, os.lstat(path).st_mtime_ns) for path in watched]
    assert run_init(_namespace("acme"), vcs=vcs, fs=LocalFs()) == EXIT_OK
    out = capsys.readouterr().out
    for line in ("worktree: skipped", "tier3_backlink: skipped", "symlink: skipped", "marker: skipped"):
        assert line in out
    assert [(os.lstat(path).st_ino, os.lstat(path).st_mtime_ns) for path in watched] == before


@pytest.mark.parametrize("occupant", ["directory", "file"])
def test_top_level_implementation_real_occupant_on_a_real_tree_survives_a_refused_init(
    repo_root, tmp_path, capsys, occupant
):
    vcs, home = _real_tree(repo_root, tmp_path, "acme")
    link = _top_level_implementation_link(home)
    if occupant == "directory":
        link.mkdir()
        state = link / "sprint-status.yaml"
    else:
        state = link
    state.write_text("status: in-progress\n", encoding="utf-8")

    exit_code = run_init(_namespace("acme"), vcs=vcs, fs=LocalFs())
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-INIT-005" in out
    assert str(link) in out
    assert not link.is_symlink()
    assert state.read_text(encoding="utf-8") == "status: in-progress\n"
    # Refused before the planning link and the marker: neither was written.
    assert not (home / "_bmad-output" / "planning-artifacts").is_symlink()
    assert not (home / "_bmad" / "custom" / ".active-project").exists()


@pytest.mark.parametrize(
    "target",
    [_top_level_implementation_target("other-project"), Path("/nowhere/implementation-artifacts")],
    ids=["another-project", "unrecognized"],
)
def test_top_level_implementation_dangling_link_on_a_real_tree_is_refused_and_never_repointed(
    repo_root, tmp_path, capsys, target
):
    vcs, home = _real_tree(repo_root, tmp_path, "acme")
    link = _top_level_implementation_link(home)
    link.symlink_to(target)
    assert not link.exists()  # dangling: nothing is at either target

    exit_code = run_init(_namespace("acme"), vcs=vcs, fs=LocalFs())
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-INIT-003" in out
    assert str(link) in out
    assert link.readlink() == target
    assert not (home / "_bmad-output" / "planning-artifacts").is_symlink()
    assert not (home / "_bmad" / "custom" / ".active-project").exists()


def test_implementation_link_desync_against_a_converged_marker_and_planning_link_blocks_as_before(
    repo_root, tmp_path, capsys
):
    """A characterization test, green before and after Story 136.8: a home
    whose marker and planning link name ``acme`` while the top-level
    implementation link names another project is the desync ``verify_scope``
    already reports (``MRS-INIT-003``). Nothing is written and the link is
    not repointed."""
    home = tmp_path / "loop-homes" / "acme"
    fs = FakeFs(project_dirs=_provisioned_project(repo_root, "acme"))
    vcs = FakeVcs(repo_root=repo_root, worktree_dirs=fs.dirs)
    _existing_home(fs, vcs, repo_root, home, "acme")
    link = _top_level_implementation_link(home)
    planning_target = Path("projects") / "acme" / "planning-artifacts"
    foreign = _top_level_implementation_target("other-project")
    fs.texts[home / "_bmad" / "custom" / ".active-project"] = "acme\n"
    fs.symlinks[home / "_bmad-output" / "planning-artifacts"] = planning_target
    fs.symlinks[link] = foreign
    _seed_real_home_scope(home, marker="acme", planning_target=planning_target, implementation_target=foreign)

    exit_code = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-INIT-003" in out
    assert "implementation-artifacts='other-project'" in out
    assert fs.symlinks[link] == foreign
    assert fs.repoint_calls == []
    assert fs.write_calls == []


@pytest.mark.parametrize("state", ["unrecognized-link", "real-directory", "real-file"])
def test_top_level_implementation_refusals_hold_on_a_converged_home(repo_root, tmp_path, capsys, state):
    """The review's matrix (2026-12-06): on a home whose marker and planning
    link already name ``acme``, the ``init`` before Story 136.8 read every
    step as skipped and exited 0 whatever sat at the top-level implementation
    path. The refusals do not depend on the marker, so they hold here too."""
    home = tmp_path / "loop-homes" / "acme"
    fs = FakeFs(project_dirs=_provisioned_project(repo_root, "acme"))
    vcs = FakeVcs(repo_root=repo_root, worktree_dirs=fs.dirs)
    _existing_home(fs, vcs, repo_root, home, "acme")
    planning_target = Path("projects") / "acme" / "planning-artifacts"
    fs.texts[home / "_bmad" / "custom" / ".active-project"] = "acme\n"
    fs.symlinks[home / "_bmad-output" / "planning-artifacts"] = planning_target
    link = _top_level_implementation_link(home)
    unshaped = Path("/somewhere/else/implementation-artifacts")
    if state == "unrecognized-link":
        fs.symlinks[link] = unshaped
        _seed_real_home_scope(home, marker="acme", planning_target=planning_target, implementation_target=unshaped)
    else:
        _seed_real_home_scope(home, marker="acme", planning_target=planning_target)
        if state == "real-directory":
            fs.dirs.add(link)
            link.mkdir()
        else:
            fs.files.add(link)
            link.write_text("kept\n", encoding="utf-8")

    exit_code = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert ("MRS-INIT-003" if state == "unrecognized-link" else "MRS-INIT-005") in out
    assert str(link) in out
    assert "symlink: failed" in out
    assert "marker: failed" in out
    assert fs.repoint_calls == []
    assert fs.write_calls == []


# --- both top-level links follow one rule (Story 136.8, operator ruling 2026-12-06) ---
# The planning-artifacts link is judged as the implementation-artifacts link
# is: absent is written, one that names the slug is left alone, and one that
# names another project -- or whose target this command did not shape -- is
# refused (MRS-INIT-003) and never repointed, whatever the marker says. A real
# directory or file at its path keeps the file port's own refusal.


def _top_level_planning_link(home: Path) -> Path:
    return home / "_bmad-output" / "planning-artifacts"


def test_top_level_planning_link_naming_another_project_is_refused_with_no_marker(repo_root, tmp_path, capsys):
    """The one state the ruling changes: no marker, so the desync guard has
    nothing to set against the link and lets it through. ``init`` used to
    repoint it to the requested slug and exit 0."""
    home = tmp_path / "loop-homes" / "acme"
    fs = FakeFs(project_dirs=_provisioned_project(repo_root, "acme"))
    vcs = FakeVcs(repo_root=repo_root, worktree_dirs=fs.dirs)
    _existing_home(fs, vcs, repo_root, home, "acme")
    link = _top_level_planning_link(home)
    foreign = Path("projects") / "other-project" / "planning-artifacts"
    fs.symlinks[link] = foreign
    _seed_real_home_scope(home, planning_target=foreign)

    exit_code = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-INIT-003" in out
    assert str(link) in out
    assert "other-project" in out
    assert "symlink: failed" in out
    assert "marker: failed" in out
    assert fs.symlinks[link] == foreign
    assert _top_level_implementation_link(home) not in fs.symlinks  # refused before either link is written
    assert fs.repoint_calls == []
    assert fs.write_calls == []


def test_top_level_planning_link_with_an_unshaped_target_is_refused_by_the_links_own_rule(repo_root, tmp_path, capsys):
    """Seeded in the fake port only, on purpose: the desync guard reads the
    real tree and refuses this shape there already, so the real tree is left
    empty to show the link's own rule refuses it too."""
    home = tmp_path / "loop-homes" / "acme"
    fs = FakeFs(project_dirs=_provisioned_project(repo_root, "acme"))
    vcs = FakeVcs(repo_root=repo_root, worktree_dirs=fs.dirs)
    _existing_home(fs, vcs, repo_root, home, "acme")
    link = _top_level_planning_link(home)
    unshaped = Path("/somewhere/else/planning-artifacts")
    fs.symlinks[link] = unshaped

    exit_code = run_init(_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-INIT-003" in out
    assert str(link) in out
    assert "symlink: failed" in out
    assert "marker: failed" in out
    assert fs.symlinks[link] == unshaped
    assert fs.repoint_calls == []
    assert fs.write_calls == []


def test_top_level_planning_link_naming_another_project_on_a_real_tree_is_never_repointed(repo_root, tmp_path, capsys):
    vcs, home = _real_tree(repo_root, tmp_path, "acme")
    link = _top_level_planning_link(home)
    foreign = Path("projects") / "other-project" / "planning-artifacts"
    link.symlink_to(foreign)

    exit_code = run_init(_namespace("acme"), vcs=vcs, fs=LocalFs())
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-INIT-003" in out
    assert str(link) in out
    assert link.readlink() == foreign
    assert not _top_level_implementation_link(home).is_symlink()
    assert not (home / "_bmad" / "custom" / ".active-project").exists()


@pytest.mark.parametrize("occupant", ["directory", "file"])
def test_planning_link_real_occupant_keeps_the_file_ports_refusal(repo_root, tmp_path, capsys, occupant):
    """A characterization test, green before and after the ruling, which does
    not reach this state: a real directory or file where the planning link
    belongs is not judged by the link's rule. The write is attempted and the
    file port refuses it (``MRS-INIT-004``); nothing is replaced."""
    vcs, home = _real_tree(repo_root, tmp_path, "acme")
    link = _top_level_planning_link(home)
    if occupant == "directory":
        link.mkdir()
        state = link / "kept.txt"
    else:
        state = link
    state.write_text("kept\n", encoding="utf-8")

    exit_code = run_init(_namespace("acme"), vcs=vcs, fs=LocalFs())
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-INIT-004" in out
    assert "refusing to replace it" in out
    assert not link.is_symlink()
    assert state.read_text(encoding="utf-8") == "kept\n"
    assert not _top_level_implementation_link(home).is_symlink()
    assert not (home / "_bmad" / "custom" / ".active-project").exists()


# --- verdict classification of the five new codes --------------------------------


def test_init_finding_codes_classify_as_documented():
    from pyforge.marshal.core.model import Verdict
    from pyforge.marshal.core.verdict import classify

    assert classify("MRS-INIT-001") == Verdict.UNEVALUABLE
    assert classify("MRS-INIT-002") == Verdict.UNEVALUABLE
    assert classify("MRS-INIT-003") == Verdict.ERROR
    assert classify("MRS-INIT-004") == Verdict.ERROR
    assert classify("MRS-INIT-005") == Verdict.ERROR
    assert classify("MRS-HOMES-001") == Verdict.ERROR
    assert classify("MRS-HOMES-002") == Verdict.ERROR
    assert classify("MRS-HOMES-003") == Verdict.ERROR


# =====================================================================
# ``run_homes`` (Story 1.6, FR-4/FR-8) -- CLI-layer coverage of the same
# I/O & Edge-Case Matrix core/status.py's own tests exercise at the pure
# logic layer (tests/unit/test_status.py); this file drives the full
# gather -> evaluate -> envelope path through the FakeVcs/FakeFs seam.
# =====================================================================


def _homes_namespace(*, fmt: str = "text") -> argparse.Namespace:
    return argparse.Namespace(format=fmt)


def _seed_clean_home(fs: FakeFs, vcs: FakeVcs, repo_root: Path, home: Path, slug: str) -> None:
    branch = f"loop/{slug}"
    vcs.worktrees[branch] = home
    # A REAL `marshal init`-provisioned home's directory always exists on
    # disk -- without this, run_homes's phantom/prunable-worktree guard
    # (review finding) would treat every one of these fixtures as stale.
    fs.dirs.add(home)
    marker_path = home / "_bmad" / "custom" / ".active-project"
    link_path = home / "_bmad-output" / "planning-artifacts"
    canonical, local = _tier3_paths(repo_root, home, slug)
    fs.texts[marker_path] = f"{slug}\n"
    fs.symlinks[link_path] = Path(f"projects/{slug}/planning-artifacts")
    fs.symlinks[local] = canonical
    # The canonical store really exists for a clean home -- without this,
    # the dangling-backlink check (review finding) would flag every one of
    # these fixtures as MRS-HOMES-002.
    fs.dirs.add(canonical)


def test_homes_lists_two_clean_provisioned_homes(repo_root, tmp_path):
    fs = FakeFs()
    vcs = FakeVcs(repo_root=repo_root)
    _seed_clean_home(fs, vcs, repo_root, tmp_path / "loop-homes" / "acme", "acme")
    _seed_clean_home(fs, vcs, repo_root, tmp_path / "loop-homes" / "beta", "beta")

    import io
    import sys

    captured = io.StringIO()
    old_stdout = sys.stdout
    sys.stdout = captured
    try:
        exit_code = run_homes(_homes_namespace(fmt="json"), vcs=vcs, fs=fs)
    finally:
        sys.stdout = old_stdout
    assert exit_code == EXIT_OK
    payload = json.loads(captured.getvalue())
    homes = {row["slug"]: row for row in payload["data"]["homes"]}
    assert set(homes) == {"acme", "beta"}
    assert all(not row["desynced"] for row in homes.values())
    assert payload["data"]["main_checkout"]["desynced"] is False
    assert payload["findings"] == []


def test_homes_zero_loop_worktrees_reports_only_main_checkout(repo_root):
    fs = FakeFs()
    vcs = FakeVcs(repo_root=repo_root)

    import io
    import sys

    captured = io.StringIO()
    old_stdout = sys.stdout
    sys.stdout = captured
    try:
        exit_code = run_homes(_homes_namespace(fmt="json"), vcs=vcs, fs=fs)
    finally:
        sys.stdout = old_stdout
    assert exit_code == EXIT_OK
    payload = json.loads(captured.getvalue())
    assert payload["data"]["homes"] == []
    assert payload["data"]["main_checkout"]["path"] == str(repo_root)


def test_homes_reports_marker_symlink_desync(repo_root, tmp_path, capsys):
    fs = FakeFs()
    vcs = FakeVcs(repo_root=repo_root)
    home = tmp_path / "loop-homes" / "acme"
    vcs.worktrees["loop/acme"] = home
    fs.dirs.add(home)
    marker_path = home / "_bmad" / "custom" / ".active-project"
    link_path = home / "_bmad-output" / "planning-artifacts"
    canonical, local = _tier3_paths(repo_root, home, "acme")
    fs.texts[marker_path] = "other-project\n"
    fs.symlinks[link_path] = Path("projects/yet-another/planning-artifacts")
    fs.symlinks[local] = canonical
    fs.dirs.add(canonical)  # healthy Tier-3, so only the slug desync fires

    exit_code = run_homes(_homes_namespace(), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-HOMES-001" in out


def test_homes_reports_the_branch_agreement_blind_spot(repo_root, tmp_path, capsys):
    """Marker and symlink agree with EACH OTHER but not with the home's own
    branch -- exactly the deferred-work blind spot MRS-INIT-003's own
    two-way check would miss."""
    fs = FakeFs()
    vcs = FakeVcs(repo_root=repo_root)
    home = tmp_path / "loop-homes" / "bar"
    vcs.worktrees["loop/bar"] = home
    fs.dirs.add(home)
    marker_path = home / "_bmad" / "custom" / ".active-project"
    link_path = home / "_bmad-output" / "planning-artifacts"
    fs.texts[marker_path] = "foo\n"
    fs.symlinks[link_path] = Path("projects/foo/planning-artifacts")

    exit_code = run_homes(_homes_namespace(), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-HOMES-001" in out
    assert "foo" in out
    assert "bar" in out


def test_homes_reports_tier3_mismatch(repo_root, tmp_path, capsys):
    fs = FakeFs()
    vcs = FakeVcs(repo_root=repo_root)
    home = tmp_path / "loop-homes" / "acme"
    vcs.worktrees["loop/acme"] = home
    fs.dirs.add(home)
    marker_path = home / "_bmad" / "custom" / ".active-project"
    link_path = home / "_bmad-output" / "planning-artifacts"
    _, local = _tier3_paths(repo_root, home, "acme")
    fs.texts[marker_path] = "acme\n"
    fs.symlinks[link_path] = Path("projects/acme/planning-artifacts")
    fs.symlinks[local] = tmp_path / "somewhere-else"

    exit_code = run_homes(_homes_namespace(), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-HOMES-002" in out


def test_homes_reports_a_real_non_symlink_tier3_occupant(repo_root, tmp_path, capsys):
    """A real, non-symlink directory left at the local Tier-3 path (e.g. by
    init's own MRS-INIT-005 refusal) is NOT 'never provisioned' -- it means
    Tier-3 is not single-sourced for this home, and must be flagged, not
    silently treated as absent (review finding)."""
    fs = FakeFs()
    vcs = FakeVcs(repo_root=repo_root)
    home = tmp_path / "loop-homes" / "acme"
    vcs.worktrees["loop/acme"] = home
    fs.dirs.add(home)
    marker_path = home / "_bmad" / "custom" / ".active-project"
    link_path = home / "_bmad-output" / "planning-artifacts"
    _, local = _tier3_paths(repo_root, home, "acme")
    fs.texts[marker_path] = "acme\n"
    fs.symlinks[link_path] = Path("projects/acme/planning-artifacts")
    # `local` is a REAL directory (in `fs.dirs`), deliberately NOT a symlink
    # (absent from `fs.symlinks`) -- exactly the MRS-INIT-005 leftover state.
    fs.dirs.add(local)

    exit_code = run_homes(_homes_namespace(), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-HOMES-002" in out


def test_homes_reports_a_phantom_prunable_worktree(repo_root, tmp_path, capsys):
    """git still registers a `loop/<slug>` worktree, but its directory was
    deleted by hand rather than via `git worktree remove` -- must be named
    as its own finding, never silently reported as a clean, unprovisioned
    home (review finding; mirrors run_init's own identical guard)."""
    fs = FakeFs()
    vcs = FakeVcs(repo_root=repo_root)
    ghost = tmp_path / "loop-homes" / "ghost"
    vcs.worktrees["loop/ghost"] = ghost
    # Deliberately NOT added to fs.dirs -- the directory is gone on disk.

    exit_code = run_homes(_homes_namespace(fmt="json"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    payload = json.loads(capsys.readouterr().out)
    assert payload["data"]["homes"] == []
    assert any(f["code"] == "MRS-HOMES-003" for f in payload["findings"])
    assert any("ghost" in f["message"] for f in payload["findings"])


def test_homes_reports_main_checkout_desync(repo_root, capsys):
    fs = FakeFs()
    vcs = FakeVcs(repo_root=repo_root)
    repo_marker = repo_root / "_bmad" / "custom" / ".active-project"
    repo_link = repo_root / "_bmad-output" / "planning-artifacts"
    fs.texts[repo_marker] = "other\n"
    fs.symlinks[repo_link] = Path("projects/elsewhere/planning-artifacts")

    exit_code = run_homes(_homes_namespace(), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-HOMES-001" in out
    assert str(repo_root) in out


def test_homes_list_worktrees_failure_reports_mrs_homes_003(repo_root, capsys):
    fs = FakeFs()
    vcs = FakeVcs(repo_root=repo_root)
    vcs.fail_list_worktrees = VcsCommandError("git worktree list failed")

    exit_code = run_homes(_homes_namespace(), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-HOMES-003" in out


def test_homes_repo_root_resolution_failure_reports_mrs_homes_003(repo_root, capsys):
    fs = FakeFs()
    vcs = FakeVcs(repo_root=repo_root)
    vcs.fail_repo_common_root = VcsCommandError("not a git repo")

    exit_code = run_homes(_homes_namespace(), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-HOMES-003" in out


def test_homes_missing_main_checkout_entry_reports_mrs_homes_003(repo_root, capsys):
    fs = FakeFs()
    vcs = FakeVcs(repo_root=repo_root)
    vcs.omit_main_worktree_entry = True

    exit_code = run_homes(_homes_namespace(), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-HOMES-003" in out


def test_homes_resolve_path_failure_reports_mrs_homes_003(repo_root, capsys):
    fs = FakeFs()
    fs.fail_resolve_path = FsError("permission denied")
    vcs = FakeVcs(repo_root=repo_root)

    exit_code = run_homes(_homes_namespace(), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-HOMES-003" in out


def test_homes_read_text_failure_reports_mrs_homes_003(repo_root, tmp_path, capsys):
    fs = FakeFs()
    vcs = FakeVcs(repo_root=repo_root)
    home = tmp_path / "loop-homes" / "acme"
    vcs.worktrees["loop/acme"] = home
    # Home directory exists (else the new phantom-worktree guard would skip
    # it before ever reaching fs.read_text, testing the wrong code path).
    fs.dirs.add(home)
    fs.fail_read_text = FsError("permission denied")

    exit_code = run_homes(_homes_namespace(), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-HOMES-003" in out


def test_homes_performs_zero_writes(repo_root, tmp_path):
    fs = FakeFs()
    vcs = FakeVcs(repo_root=repo_root)
    home = tmp_path / "loop-homes" / "acme"
    vcs.worktrees["loop/acme"] = home
    fs.dirs.add(home)

    run_homes(_homes_namespace(), vcs=vcs, fs=fs)
    assert fs.write_calls == []
    assert fs.repoint_calls == []
    assert fs.ensure_dir_calls == []
    assert fs.remove_empty_dir_calls == []
    assert vcs.add_worktree_calls == []


def test_homes_json_format_emits_a_schema_valid_envelope(repo_root, tmp_path):
    fs = FakeFs()
    vcs = FakeVcs(repo_root=repo_root)
    _seed_clean_home(fs, vcs, repo_root, tmp_path / "loop-homes" / "acme", "acme")

    import io
    import sys

    captured = io.StringIO()
    old_stdout = sys.stdout
    sys.stdout = captured
    try:
        exit_code = run_homes(_homes_namespace(fmt="json"), vcs=vcs, fs=fs)
    finally:
        sys.stdout = old_stdout
    assert exit_code == EXIT_OK
    payload = json.loads(captured.getvalue())
    schema = json.loads(_SCHEMA_PATH.read_text(encoding="utf-8"))
    jsonschema.validate(instance=payload, schema=compose(BASE_ENVELOPE_SCHEMA, schema))
    assert payload["command"] == "homes"
    assert payload["status"] == "ok"


def test_homes_parser_rejects_a_positional_argument(capsys):
    """FR-8: full enumeration only, no selection flags -- proven against
    the REAL parser via cli.main (review finding: the earlier version of
    this test asserted a property of this file's own namespace helper,
    which could never fail regardless of what add_homes_subparser does).
    argparse rejects the stray positional before any handler runs, and
    main relays its exit code 2."""
    from pyforge.marshal.cli.main import main

    assert main(["homes", "stray-slug"]) == 2
    err = capsys.readouterr().err
    assert "stray-slug" in err


def test_homes_excludes_detached_head_and_non_loop_worktrees(repo_root, tmp_path, capsys):
    """The discovery filter's exclusion branches (review finding: previously
    untested at the CLI layer): a detached-HEAD worktree (branch=None --
    exercising the filter's own None guard) and a non-loop/* linked worktree
    are neither homes nor the main checkout, so they produce no row, no
    finding, and no gathered reads."""
    fs = FakeFs()
    vcs = FakeVcs(repo_root=repo_root)
    _seed_clean_home(fs, vcs, repo_root, tmp_path / "loop-homes" / "acme", "acme")
    vcs.extra_worktree_entries = [
        WorktreeEntry(path=tmp_path / "detached-worktree", branch=None),
        WorktreeEntry(path=tmp_path / "feature-worktree", branch="feature/x"),
    ]

    exit_code = run_homes(_homes_namespace(fmt="json"), vcs=vcs, fs=fs)
    assert exit_code == EXIT_OK
    payload = json.loads(capsys.readouterr().out)
    assert [row["slug"] for row in payload["data"]["homes"]] == ["acme"]
    assert payload["findings"] == []


def test_homes_reports_a_real_directory_at_planning_artifacts(repo_root, tmp_path, capsys):
    """A real (non-symlink) directory materialized where a home's
    planning-artifacts symlink belongs previously read as benign absence
    (review finding) -- it means writes no longer reach the canonical
    project tree, exactly the MRS-HOMES-001 violation class."""
    fs = FakeFs()
    vcs = FakeVcs(repo_root=repo_root)
    home = tmp_path / "loop-homes" / "acme"
    vcs.worktrees["loop/acme"] = home
    fs.dirs.add(home)
    fs.texts[home / "_bmad" / "custom" / ".active-project"] = "acme\n"
    # The link path is a REAL directory (in fs.dirs), deliberately NOT a
    # symlink entry.
    fs.dirs.add(home / "_bmad-output" / "planning-artifacts")

    exit_code = run_homes(_homes_namespace(), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-HOMES-001" in out
    assert "occupied" in out


def test_homes_reports_a_real_directory_at_main_checkout_planning_artifacts(repo_root, capsys):
    """Same occupancy blind spot on the main checkout's own link (review
    finding): the two-way rule must name a real-directory occupant, not
    read it as 'symlink absent'."""
    fs = FakeFs()
    vcs = FakeVcs(repo_root=repo_root)
    fs.dirs.add(repo_root / "_bmad-output" / "planning-artifacts")

    exit_code = run_homes(_homes_namespace(), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-HOMES-001" in out
    assert str(repo_root) in out
    assert "occupied" in out


def test_homes_reports_a_plain_file_occupying_tier3(repo_root, tmp_path, capsys):
    """A regular FILE at the local Tier-3 path is the third occupied state
    (review finding: the first occupancy fix probed is_dir only) -- it
    blocks any future backlink exactly like a directory occupant and must
    surface as MRS-HOMES-002, never as 'never provisioned'."""
    fs = FakeFs()
    vcs = FakeVcs(repo_root=repo_root)
    home = tmp_path / "loop-homes" / "acme"
    vcs.worktrees["loop/acme"] = home
    fs.dirs.add(home)
    fs.texts[home / "_bmad" / "custom" / ".active-project"] = "acme\n"
    fs.symlinks[home / "_bmad-output" / "planning-artifacts"] = Path("projects/acme/planning-artifacts")
    _, local = _tier3_paths(repo_root, home, "acme")
    # A plain file (in fs.texts), neither a symlink nor a directory.
    fs.texts[local] = "stray content\n"

    exit_code = run_homes(_homes_namespace(), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-HOMES-002" in out


def test_homes_reports_a_backlink_dangling_at_the_canonical_path(repo_root, tmp_path, capsys):
    """A backlink that resolves to the RIGHT canonical path whose store was
    deleted after provisioning previously reported clean (review finding),
    though every write through it would fail and marshal init's own
    convergence check (is_dir(canonical)) rejects the same state."""
    fs = FakeFs()
    vcs = FakeVcs(repo_root=repo_root)
    home = tmp_path / "loop-homes" / "acme"
    vcs.worktrees["loop/acme"] = home
    fs.dirs.add(home)
    fs.texts[home / "_bmad" / "custom" / ".active-project"] = "acme\n"
    fs.symlinks[home / "_bmad-output" / "planning-artifacts"] = Path("projects/acme/planning-artifacts")
    canonical, local = _tier3_paths(repo_root, home, "acme")
    fs.symlinks[local] = canonical
    # canonical deliberately NOT in fs.dirs -- the store is gone.

    exit_code = run_homes(_homes_namespace(), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-HOMES-002" in out
    assert "does not exist" in out


# =====================================================================
# ``run_preflight`` (Story 1.7, FR-7/FR-47/FR-52) -- CLI-layer coverage of
# the full I/O & Edge-Case Matrix, driven through Fake{Vcs,Fs,Harness}. The
# real ``BmadLoopHarness`` against the installed ``bmad_loop`` package is
# covered separately in ``test_harness_bmadloop_preflight.py``; the real
# end-to-end pass (real git, real harness on PATH) is
# ``tests/integration/test_init_worktree.py``.
#
# ``conventional_project_policy_path`` (``cli/config.py``) is NOT
# DI-injectable -- it resolves from THIS PACKAGE's own on-disk location, not
# from ``tmp_path`` -- so every test below uses the slug "acme" (confirmed
# absent from this repo's real ``_bmad-output/projects/``), which makes
# ``policy_path.is_file()`` False and composition fall through to Marshal's
# bare ``DEFAULT_POLICY`` (``verify_commands=()``, adapter always resolves
# to the template baseline "claude"). Tests that need a NON-bare policy
# layer (an unknown key, a bad verify command, a bricking attempt count)
# monkeypatch ``init_module.conventional_project_policy_path`` to point at a
# real ``tmp_path`` TOML file instead of writing into the real repo tree.
# =====================================================================


def _preflight_namespace(slug: str, *, acknowledge: str | None = None, fmt: str = "text") -> argparse.Namespace:
    return argparse.Namespace(slug=slug, acknowledge=acknowledge, format=fmt)


def _seed_acknowledged(fs: FakeFs, tmp_path: Path, names: list[str]) -> Path:
    """Pre-seed the (sandboxed, per ``_sandbox_state_home``) ack state file
    as already carrying ``names``. Returns the path, for assertions."""
    ack_path = tmp_path / "state-home" / "adapter-acknowledgements.json"
    fs.texts[ack_path] = json.dumps(names)
    return ack_path


def _converged_harness() -> FakeHarness:
    harness = FakeHarness()
    harness.binaries_present = {"bmad-loop", "claude"}
    return harness


# --- fully converged: zero findings, exit 0 --------------------------------


def test_preflight_fully_converged_reports_zero_findings(repo_root, tmp_path, capsys):
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    _seed_acknowledged(fs, tmp_path, ["claude"])

    exit_code = run_preflight(_preflight_namespace(slug), vcs=vcs, fs=fs, harness=harness)
    assert exit_code == EXIT_OK
    out = capsys.readouterr().out
    assert "findings:" not in out
    assert "harness_version: 0.11.0" in out
    assert "multiplexer: backend='tmux' available=True" in out
    assert "adapter: name='claude' binary_present=True" in out
    assert "story_feed: resolvable=True error=None" in out
    assert "main_checked_out_once: True" in out
    assert "first_run_acknowledged: True" in out


def _write_exclude(repo_root, body: str) -> None:
    d = repo_root / ".git" / "info"
    d.mkdir(parents=True, exist_ok=True)
    (d / "exclude").write_text(body, encoding="utf-8")


def test_preflight_reports_a_shared_exclude_rule_that_shadows_tracked_files(repo_root, tmp_path, capsys):
    """S-1.11 / FR-178, replaying the live incident. `/.claude/skills` was
    re-added to .git/info/exclude THREE times on 2026-08-09, once while a run
    was live. info/exclude is shared by every loop home and story worktree
    (one --git-common-dir), and it hides only NEW files -- so neither
    `git status` nor `git add -A` shows what it suppresses."""
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    vcs.tracked_matches = {".claude/skills": (".claude/skills/x/tests/meta/a.py",) * 12}
    _write_exclude(repo_root, "# a comment\n\n/.claude/skills\n")
    _seed_acknowledged(fs, tmp_path, ["claude"])

    run_preflight(_preflight_namespace(slug), vcs=vcs, fs=fs, harness=_converged_harness())
    out = capsys.readouterr().out
    assert "MRS-PREFLIGHT-013" in out, out
    assert "/.claude/skills" in out
    assert "12 tracked path(s)" in out


def test_preflight_is_silent_on_an_exclude_rule_shadowing_nothing_tracked(repo_root, tmp_path, capsys):
    """A rule matching nothing tracked is ordinary local hygiene. The check
    must not turn every developer's scratch ignore into a finding, or it is
    noise and stops being read."""
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)  # tracked_matches empty
    _write_exclude(repo_root, "*.swp\n/scratch/\n")
    _seed_acknowledged(fs, tmp_path, ["claude"])

    run_preflight(_preflight_namespace(slug), vcs=vcs, fs=fs, harness=_converged_harness())
    out = capsys.readouterr().out
    assert "MRS-PREFLIGHT-013" not in out, out


def test_preflight_ignores_comments_and_negations_in_the_shared_exclude(repo_root, tmp_path, capsys):
    """A commented-out rule suppresses nothing, and a `!` negation UN-ignores
    -- treating either as a shadowing rule would report a file that is in fact
    visible."""
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    vcs.tracked_matches = {".claude/skills": ("a.py",)}
    _write_exclude(repo_root, "# /.claude/skills\n!/.claude/skills\n")
    _seed_acknowledged(fs, tmp_path, ["claude"])

    run_preflight(_preflight_namespace(slug), vcs=vcs, fs=fs, harness=_converged_harness())
    assert "MRS-PREFLIGHT-013" not in capsys.readouterr().out


def test_preflight_survives_an_unreadable_shared_exclude(repo_root, tmp_path, capsys):
    """A diagnostic about shared state must never become a refusal: no
    exclude file at all is the ordinary case, not a finding."""
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    _seed_acknowledged(fs, tmp_path, ["claude"])

    code = run_preflight(_preflight_namespace(slug), vcs=vcs, fs=fs, harness=_converged_harness())
    assert code == EXIT_OK
    assert "MRS-PREFLIGHT-013" not in capsys.readouterr().out


def test_preflight_refuses_a_loop_home_that_is_behind_main(repo_root, tmp_path, capsys):
    """S-1.12 / FR-180. A stale home degrades the surface guard SILENTLY: drift
    it should gate on reads as non-gating [drift-presumed], spec_surface_check
    exits 0, and the loop never reconciles. Measured 2026-08-09 — steward
    (current) self-reconciled 4/4, mason (stale) 0/3, and NOTHING reported why."""
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    vcs.refs = {"main": "mainsha1234", "HEAD": "oldsha56789"}
    vcs.merge_base_result = "oldsha56789"  # HEAD is an ancestor => behind
    _seed_acknowledged(fs, tmp_path, ["claude"])

    code = run_preflight(_preflight_namespace(slug), vcs=vcs, fs=fs, harness=_converged_harness())
    out = capsys.readouterr().out
    assert "MRS-PREFLIGHT-014" in out, out
    assert "BEHIND main" in out
    assert "merge --ff-only refs/remotes/origin/main" in out, "the remedy must be runnable as printed"
    assert code != EXIT_OK, "spinning a stale home is what this exists to prevent"


def test_preflight_passes_a_home_that_matches_main(repo_root, tmp_path, capsys):
    """The other half of the mutation: identical shas must stay silent, or every
    preflight reds and the gate stops being read."""
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    vcs.refs = {"main": "samesha", "HEAD": "samesha"}
    _seed_acknowledged(fs, tmp_path, ["claude"])

    code = run_preflight(_preflight_namespace(slug), vcs=vcs, fs=fs, harness=_converged_harness())
    assert "MRS-PREFLIGHT-014" not in capsys.readouterr().out
    assert code == EXIT_OK


def test_preflight_does_not_refuse_a_home_that_is_merely_ahead(repo_root, tmp_path, capsys):
    """AHEAD is not BEHIND. A home carrying unlanded story merges is the ordinary
    mid-run state; refusing it would block every loop of a station whose work has
    not landed yet — the opposite of the intent."""
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    vcs.refs = {"main": "mainsha", "HEAD": "aheadsha"}
    vcs.merge_base_result = "mainsha"  # main is the ancestor => ahead
    _seed_acknowledged(fs, tmp_path, ["claude"])

    run_preflight(_preflight_namespace(slug), vcs=vcs, fs=fs, harness=_converged_harness())
    assert "MRS-PREFLIGHT-014" not in capsys.readouterr().out


def test_home_currency_uses_port_methods_that_actually_resolve(tmp_path):
    """Regression, and the reason it exists is worth stating.

    S-1.12's first cut called `resolve_ref(repo_root, "origin/main")` and
    `resolve_ref(home, "HEAD")`. `resolve_ref` prefixes `refs/heads/`, so it
    resolves BRANCH NAMES only: both calls raised `VcsCommandError`, which
    `_home_currency_findings` swallows by design — so the check silently did
    NOTHING against real git while all three of its unit tests passed, because
    `FakeVcs` returned whatever it was told and never modelled the semantics.

    This runs the REAL `GitVcs` against a REAL repository. A fake cannot catch a
    wrong-method bug; only the real port can.
    """
    from pyforge.marshal.adapters.vcs_git import GitVcs

    repo = tmp_path / "repo"
    repo.mkdir()

    def run(*a):
        return subprocess.run(["git", "-C", str(repo), *a], capture_output=True, text=True, check=True)

    subprocess.run(["git", "init", "-q", "-b", "main", str(repo)], check=True)
    run("config", "user.email", "t@example.com")
    run("config", "user.name", "t")
    (repo / "a.txt").write_text("1\n", encoding="utf-8")
    run("add", "-A")
    run("commit", "-qm", "base")

    vcs = GitVcs()
    # Both must resolve without raising — that is exactly what the first cut got
    # wrong, and what the fakes could not see.
    assert vcs.resolve_ref(repo, "main")
    assert vcs.worktree_head_sha(repo) == vcs.resolve_ref(repo, "main")


def test_preflight_fully_converged_json_matches_schema(repo_root, tmp_path):
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    _seed_acknowledged(fs, tmp_path, ["claude"])

    import io
    import sys

    captured = io.StringIO()
    old_stdout = sys.stdout
    sys.stdout = captured
    try:
        exit_code = run_preflight(_preflight_namespace(slug, fmt="json"), vcs=vcs, fs=fs, harness=harness)
    finally:
        sys.stdout = old_stdout
    assert exit_code == EXIT_OK
    payload = json.loads(captured.getvalue())
    schema = json.loads(_SCHEMA_PATH.read_text(encoding="utf-8"))
    jsonschema.validate(instance=payload, schema=compose(BASE_ENVELOPE_SCHEMA, schema))
    assert payload["command"] == "preflight"
    assert payload["status"] == "ok"
    assert payload["findings"] == []
    assert payload["data"]["seed_files"] == []
    assert payload["data"]["verify_commands"] == []


# --- loop home not provisioned: MRS-PREFLIGHT-009, no further checks ------


def test_preflight_loop_home_not_provisioned_reports_finding_with_no_further_checks(repo_root, tmp_path, capsys):
    fs = FakeFs()  # home NOT registered as a dir
    vcs = FakeVcs(repo_root=repo_root)
    harness = FakeHarness()

    exit_code = run_preflight(_preflight_namespace("acme"), vcs=vcs, fs=fs, harness=harness)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-PREFLIGHT-009" in out
    assert "marshal init" in out
    assert harness.calls == []
    assert vcs.calls == []


# --- malformed slug: MRS-PREFLIGHT-010, rejected before any I/O ------------


@pytest.mark.parametrize("slug", ["../escaped-dir", "/etc", "a/b", "..", "."])
def test_preflight_malformed_slug_rejected_before_any_io(slug, tmp_path, capsys):
    """Review finding: an unvalidated slug reached _home_path/
    conventional_project_policy_path and, via '..'/an absolute path, could
    resolve OUTSIDE loop_home_root entirely -- the seed-copy step would then
    write real bytes there, violating AD-11. Mirrors run_init's own
    MRS-INIT-001 gate: rejected before ANY FsPort/VcsPort/HarnessPort call."""
    fs = FakeFs()
    vcs = FakeVcs(repo_root=tmp_path / "repo")
    harness = FakeHarness()

    exit_code = run_preflight(_preflight_namespace(slug), vcs=vcs, fs=fs, harness=harness)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-PREFLIGHT-010" in out
    assert fs.calls == []
    assert vcs.calls == []
    assert harness.calls == []


# --- harness binary absent: MRS-PREFLIGHT-001 -------------------------------


def test_preflight_harness_binary_absent_reports_finding(repo_root, tmp_path, capsys):
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    harness.binaries_present.discard("bmad-loop")
    _seed_acknowledged(fs, tmp_path, ["claude"])

    exit_code = run_preflight(_preflight_namespace(slug), vcs=vcs, fs=fs, harness=harness)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-PREFLIGHT-001" in out
    assert "harness_version: None" in out


# --- harness version outside range: MRS-PREFLIGHT-002 (major mismatch/ ----
# undeterminable, blocking) vs MRS-PREFLIGHT-011 (same-major, warn-only,
# Story 1.9's graduated tier) ------------------------------------------------


def test_preflight_harness_version_same_major_outside_range_warns_and_does_not_block(repo_root, tmp_path, capsys):
    """Story 1.9: a same-major (0.x), out-of-minor-range harness version used
    to share MRS-PREFLIGHT-002's blocking tier with the undeterminable/
    major-mismatch case -- it now reports the new MRS-PREFLIGHT-011 at warn
    severity instead, and does NOT block (exit 0)."""
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    harness.version = "0.14.0"
    _seed_acknowledged(fs, tmp_path, ["claude"])

    exit_code = run_preflight(_preflight_namespace(slug), vcs=vcs, fs=fs, harness=harness)
    assert exit_code == EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-PREFLIGHT-011" in out
    assert "[warn]" in out
    assert "MRS-PREFLIGHT-002" not in out
    assert "0.14.0" in out
    assert ">=0.11.0,<0.14" in out


def test_preflight_harness_version_major_mismatch_reports_finding_and_blocks(repo_root, tmp_path, capsys):
    """Story 1.9: a genuine major-version mismatch (e.g. a future bmad-loop
    2.0.0) still blocks via MRS-PREFLIGHT-002, unchanged tier -- only the
    same-major-out-of-minor-range case above moved to the new warn-only
    code."""
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    harness.version = "2.0.0"
    _seed_acknowledged(fs, tmp_path, ["claude"])

    exit_code = run_preflight(_preflight_namespace(slug), vcs=vcs, fs=fs, harness=harness)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-PREFLIGHT-002" in out
    assert "2.0.0" in out
    assert ">=0.11.0,<0.14" in out
    assert "MRS-PREFLIGHT-011" not in out


def test_preflight_harness_version_undetermined_reports_finding(repo_root, tmp_path, capsys):
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    harness.version = None  # binary present but --version could not be determined
    _seed_acknowledged(fs, tmp_path, ["claude"])

    exit_code = run_preflight(_preflight_namespace(slug), vcs=vcs, fs=fs, harness=harness)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-PREFLIGHT-002" in out
    # Follow-up-review wording parity with cli/main.py's _version_text: an
    # undetermined version is named as such, not "outside the supported
    # range" (it is not a version at all).
    assert "could not be determined" in out


def test_preflight_harness_version_unparseable_string_reports_finding_and_blocks(repo_root, tmp_path, capsys):
    """A harness ``--version`` that prints a non-version string (e.g.
    ``"dev"``) is undeterminable-in-substance: still MRS-PREFLIGHT-002,
    still blocking -- and the message says "could not be parsed", not
    "outside the supported range" (follow-up-review wording parity with
    cli/main.py's ``_version_text``, which drew the same distinction one
    pass earlier)."""
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    harness.version = "dev"
    _seed_acknowledged(fs, tmp_path, ["claude"])

    exit_code = run_preflight(_preflight_namespace(slug), vcs=vcs, fs=fs, harness=harness)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-PREFLIGHT-002" in out
    assert "could not be parsed" in out
    assert "outside the supported range" not in out


# --- multiplexer unavailable: MRS-PREFLIGHT-003 -----------------------------


def test_preflight_multiplexer_unavailable_reports_finding(repo_root, tmp_path, capsys):
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    harness.multiplexer = ("tmux", False)
    _seed_acknowledged(fs, tmp_path, ["claude"])

    exit_code = run_preflight(_preflight_namespace(slug), vcs=vcs, fs=fs, harness=harness)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-PREFLIGHT-003" in out
    assert "'tmux'" in out


def test_preflight_multiplexer_harness_error_reports_finding(repo_root, tmp_path, capsys):
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    harness.fail_multiplexer = HarnessError("bmad_loop is not importable: boom")
    _seed_acknowledged(fs, tmp_path, ["claude"])

    exit_code = run_preflight(_preflight_namespace(slug), vcs=vcs, fs=fs, harness=harness)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-PREFLIGHT-003" in out
    assert "not importable" in out
    assert "multiplexer: backend='' available=False" in out


# --- adapter binary absent: MRS-PREFLIGHT-004 -------------------------------


def test_preflight_adapter_binary_absent_reports_finding(repo_root, tmp_path, capsys):
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    harness.binaries_present.discard("claude")
    _seed_acknowledged(fs, tmp_path, ["claude"])

    exit_code = run_preflight(_preflight_namespace(slug), vcs=vcs, fs=fs, harness=harness)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-PREFLIGHT-004" in out
    assert "'claude'" in out
    assert "adapter: name='claude' binary_present=False" in out


def test_preflight_adapter_resolution_harness_error_reports_finding(repo_root, tmp_path, capsys):
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    harness.fail_adapter = HarnessError("unknown CLI profile: 'claude'")
    _seed_acknowledged(fs, tmp_path, ["claude"])

    exit_code = run_preflight(_preflight_namespace(slug), vcs=vcs, fs=fs, harness=harness)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-PREFLIGHT-004" in out
    assert "adapter: name='claude' binary_present=False" in out


# --- unacknowledged adapter: MRS-PREFLIGHT-008 ------------------------------


def test_preflight_unacknowledged_adapter_reports_finding_naming_note_and_caveat(repo_root, tmp_path, capsys):
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    # no ack file seeded -- absent from it entirely

    exit_code = run_preflight(_preflight_namespace(slug), vcs=vcs, fs=fs, harness=harness)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-PREFLIGHT-008" in out
    assert "workspace trust" in out  # the fake adapter's own first-run note
    assert "unattended" in out  # the sustained-automation caveat text
    assert "first_run_acknowledged: False" in out


# --- --acknowledge records first, then passes in the SAME invocation ------


def test_preflight_acknowledge_flag_records_and_passes_same_invocation(repo_root, tmp_path, capsys):
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()

    exit_code = run_preflight(_preflight_namespace(slug, acknowledge="claude"), vcs=vcs, fs=fs, harness=harness)
    assert exit_code == EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-PREFLIGHT-008" not in out
    assert "first_run_acknowledged: True" in out

    ack_path = tmp_path / "state-home" / "adapter-acknowledgements.json"
    assert json.loads(fs.texts[ack_path]) == ["claude"]


def test_preflight_acknowledge_is_idempotent_on_a_rerun(repo_root, tmp_path, capsys):
    """A prior acknowledgement persists into a later invocation with no
    --acknowledge flag at all -- the state file, not the flag, is what the
    first-run check reads."""
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()

    first_exit = run_preflight(_preflight_namespace(slug, acknowledge="claude"), vcs=vcs, fs=fs, harness=harness)
    assert first_exit == EXIT_OK
    capsys.readouterr()
    writes_after_first = list(fs.write_calls)

    second_exit = run_preflight(_preflight_namespace(slug), vcs=vcs, fs=fs, harness=harness)
    assert second_exit == EXIT_OK
    out = capsys.readouterr().out
    assert "first_run_acknowledged: True" in out
    # idempotent: the second run's ack is already satisfied, no new write
    assert fs.write_calls == writes_after_first


def test_preflight_acknowledging_a_different_adapter_does_not_satisfy_the_configured_one(repo_root, tmp_path, capsys):
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()

    exit_code = run_preflight(_preflight_namespace(slug, acknowledge="codex"), vcs=vcs, fs=fs, harness=harness)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-PREFLIGHT-008" in out
    assert "first_run_acknowledged: False" in out
    ack_path = tmp_path / "state-home" / "adapter-acknowledgements.json"
    assert json.loads(fs.texts[ack_path]) == ["codex"]  # recorded, but for a different adapter


def test_preflight_acknowledge_write_failure_does_not_report_acknowledged(repo_root, tmp_path, capsys):
    """Review finding: the in-memory acknowledged set was previously unioned
    BEFORE the persisting write was attempted, so a failed write still left
    data.first_run_acknowledged reading True -- self-contradicting the
    MRS-PREFLIGHT-008 finding this same invocation emits."""
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    fs.fail_write_text = FsError("disk full")
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()

    exit_code = run_preflight(_preflight_namespace(slug, acknowledge="claude"), vcs=vcs, fs=fs, harness=harness)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-PREFLIGHT-008" in out
    assert "cannot record acknowledgement" in out
    assert "first_run_acknowledged: False" in out


# --- MARSHAL_STATE_HOME anchoring -------------------------------------------


def test_ack_state_path_anchors_a_relative_marshal_state_home_to_cwd(tmp_path, monkeypatch):
    """Review finding: unlike BMAD_LOOP_HOME_ROOT's own anchoring, a
    relative MARSHAL_STATE_HOME previously resolved against whatever the
    OS's own CWD-relative Path() construction did -- different on every
    invocation with a different CWD, so an acknowledgement would never
    appear to "stick"."""
    monkeypatch.delenv("MARSHAL_STATE_HOME", raising=False)
    monkeypatch.setenv("MARSHAL_STATE_HOME", "relative-state-dir")
    monkeypatch.chdir(tmp_path)

    path = init_module._ack_state_path()
    assert path == tmp_path / "relative-state-dir" / "adapter-acknowledgements.json"


def test_ack_state_path_is_machine_state_dir_plus_its_own_filename(tmp_path, monkeypatch):
    """Story 6.4's own extraction (``_machine_state_dir``, shared with
    ``cli/adapters.py``'s new probe-record write) must not change
    ``_ack_state_path``'s resolved path -- pins the refactor was
    behavior-preserving."""
    monkeypatch.delenv("MARSHAL_STATE_HOME", raising=False)
    monkeypatch.setenv("MARSHAL_STATE_HOME", str(tmp_path / "state"))

    assert init_module._ack_state_path() == init_module._machine_state_dir() / "adapter-acknowledgements.json"


# --- seed files: already present -> skipped, no write ----------------------


def test_preflight_seed_file_already_present_is_skipped(repo_root, tmp_path, capsys):
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    harness.adapter_seed_files_map["claude"] = (".mcp.json",)
    fs.files.add(home / ".mcp.json")  # already present in the home
    _seed_acknowledged(fs, tmp_path, ["claude"])

    exit_code = run_preflight(_preflight_namespace(slug), vcs=vcs, fs=fs, harness=harness)
    assert exit_code == EXIT_OK
    out = capsys.readouterr().out
    assert "  .mcp.json: skipped" in out
    assert fs.copy_file_calls == []


# --- seed files: absent in home, present in main checkout -> copied --------


def test_preflight_seed_file_absent_is_copied_from_main_checkout(repo_root, tmp_path, capsys):
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    harness.adapter_seed_files_map["claude"] = (".mcp.json",)
    fs.files.add(repo_root / ".mcp.json")  # present in the main checkout
    _seed_acknowledged(fs, tmp_path, ["claude"])

    exit_code = run_preflight(_preflight_namespace(slug), vcs=vcs, fs=fs, harness=harness)
    assert exit_code == EXIT_OK
    out = capsys.readouterr().out
    assert "  .mcp.json: copied" in out
    assert fs.copy_file_calls == [(repo_root / ".mcp.json", home / ".mcp.json")]


def test_preflight_seed_file_absent_in_both_home_and_main_is_skipped_not_failed(repo_root, tmp_path, capsys):
    """Mirrors bmad_loop.install.provision_worktree's own copy-when-absent
    semantics: nothing to seed is not a failure -- an operator who never
    made a given optional config file must not fail preflight over it."""
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    harness.adapter_seed_files_map["claude"] = (".mcp.json",)
    _seed_acknowledged(fs, tmp_path, ["claude"])

    exit_code = run_preflight(_preflight_namespace(slug), vcs=vcs, fs=fs, harness=harness)
    assert exit_code == EXIT_OK
    out = capsys.readouterr().out
    assert "  .mcp.json: skipped" in out
    assert fs.copy_file_calls == []


# --- seed file copy fails: MRS-PREFLIGHT-009, halts further attempts -------


def test_preflight_seed_file_copy_failure_reports_finding_and_halts(repo_root, tmp_path, capsys):
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    harness.adapter_seed_files_map["claude"] = (".mcp.json", "/".join((".claude", "settings.json")))
    fs.files.add(repo_root / ".mcp.json")
    fs.files.add(repo_root / ".claude" / "settings.json")
    fs.fail_copy_file = FsError("disk full")
    _seed_acknowledged(fs, tmp_path, ["claude"])

    exit_code = run_preflight(_preflight_namespace(slug), vcs=vcs, fs=fs, harness=harness)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-PREFLIGHT-009" in out
    assert str(home / ".mcp.json") in out
    assert "  .mcp.json: failed" in out
    # the SECOND seed file is never attempted -- reported failed too, one halt
    assert "  .claude/settings.json: failed" in out
    assert len(fs.copy_file_calls) == 1


# --- Story 28.3: the token-economy kit is provisioned, never ritual --------
#
# Every test below DECIDES instrument availability through `kit_probe=`
# instead of inheriting it from the machine. Without that, the outcome
# depends on whether the developer's shell carries
# `.pixi/envs/local-recipes/bin` on PATH: green locally, red on CI (the
# coverage-gates workflow installs only the `pyforge-marshal` env, which
# declares none of the three instruments) and red on macOS (caveman and
# codegraph are linux-64-only).


def _kit_available(_item):
    from pyforge.marshal.seed.detect.kit import InstrumentProbe

    return InstrumentProbe(available=True)


def _kit_unavailable(_item):
    from pyforge.marshal.seed.detect.kit import InstrumentProbe

    return InstrumentProbe(available=False, reason=f"{_item.instrument} is not installed here (test)")


def _declare_context(home: Path, **layers: bool) -> None:
    """Write the home's own repo-defaults policy layer -- the file
    `run_preflight` resolves `[context]` from."""
    (home / "_bmad-output").mkdir(parents=True, exist_ok=True)
    body = "\n".join(
        f'[context."{name.replace("_", "-")}"]\nenabled = {str(value).lower()}' for name, value in layers.items()
    )
    (home / "_bmad-output" / "policy-defaults.toml").write_text(body + "\n", encoding="utf-8")


def test_preflight_provisions_nothing_when_every_context_layer_is_off(repo_root, tmp_path, capsys):
    """AC 4 at the provisioning seam: a home with no `[context]` block --
    every home today -- does exactly nothing here and raises nothing. This
    is also what keeps every OTHER preflight test in this file unchanged."""
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    _seed_acknowledged(fs, tmp_path, ["claude"])

    exit_code = run_preflight(
        _preflight_namespace(slug),
        vcs=vcs,
        fs=fs,
        harness=harness,
        kit_probe=_kit_available,
    )

    assert exit_code == EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-PREFLIGHT-015" not in out
    assert home / ".marshal" / "wire" not in fs.ensure_dir_calls


def test_preflight_provisions_a_declared_kit_item_through_the_injected_fs_port(repo_root, tmp_path, capsys):
    """Story 28.3: Genesis owns provisioning -- a declared `[context]` layer
    means preflight PUTS the item in the home, through the same `FsPort`
    AD-11's write-boundary guard observes, and the post-apply verification
    reads that same port back (so the item lands, rather than merely being
    attempted)."""
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    home.mkdir(parents=True)
    _declare_context(home, wire=True)
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    _seed_acknowledged(fs, tmp_path, ["claude"])

    exit_code = run_preflight(
        _preflight_namespace(slug, fmt="json"),
        vcs=vcs,
        fs=fs,
        harness=harness,
        kit_probe=_kit_available,
    )

    assert exit_code == EXIT_OK
    payload = json.loads(capsys.readouterr().out)
    kit = {entry["item"]: entry for entry in payload["data"]["token_economy_kit"]}
    assert kit["ccr-store"]["action"] == "applied"
    assert kit["caveman-skill"]["action"] == "skipped"  # its layer is off
    assert home / ".marshal" / "wire" in fs.ensure_dir_calls
    # The apply LANDED: nothing is left reported as missing, so no kit
    # finding at all.
    assert [f for f in payload["findings"] if f["code"] == "MRS-PREFLIGHT-015"] == []


def test_preflight_reports_an_unavailable_instrument_and_still_exits_ok(repo_root, tmp_path, capsys):
    """AC 3 at this seam, and the property that makes the kit safe to enable:
    a declared layer whose instrument is absent emits MRS-PREFLIGHT-015 AND
    exits EXIT_OK. Mirrors the assertions Story 28.2's two sibling codes
    already carry (test_dispatch.py's MRS-DISP-033, test_loop_run.py's
    MRS-LOOP-017)."""
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    home.mkdir(parents=True)
    _declare_context(home, wire=True, output=True)
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    _seed_acknowledged(fs, tmp_path, ["claude"])

    exit_code = run_preflight(
        _preflight_namespace(slug, fmt="json"),
        vcs=vcs,
        fs=fs,
        harness=harness,
        kit_probe=_kit_unavailable,
    )

    assert exit_code == EXIT_OK
    payload = json.loads(capsys.readouterr().out)
    kit_findings = [f for f in payload["findings"] if f["code"] == "MRS-PREFLIGHT-015"]
    assert len(kit_findings) == 2
    assert {f["severity"] for f in kit_findings} == {"info"}
    assert any("caveman is not installed here" in f["message"] for f in kit_findings)
    assert any("headroom-ai is not installed here" in f["message"] for f in kit_findings)
    assert payload["status"] == "ok"


def test_preflight_maps_a_missing_kit_item_to_warn_not_info(repo_root, tmp_path, capsys):
    """The severity is the KIT's own, mapped -- not flattened. An item whose
    instrument IS available but which did not land is real drift (WARN),
    while the unavailable-instrument case above stays INFO."""
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    home.mkdir(parents=True)
    _declare_context(home, structure_graph=True)
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    _seed_acknowledged(fs, tmp_path, ["claude"])

    exit_code = run_preflight(
        _preflight_namespace(slug, fmt="json"),
        vcs=vcs,
        fs=fs,
        harness=harness,
        kit_probe=_kit_available,
        kit_index_builder=lambda _root, *, stale: "codegraph init exited 1: kernel missing",
    )

    assert exit_code == EXIT_OK
    payload = json.loads(capsys.readouterr().out)
    kit_findings = [f for f in payload["findings"] if f["code"] == "MRS-PREFLIGHT-015"]
    assert [f["severity"] for f in kit_findings] == ["warn"]
    assert "kernel missing" in kit_findings[0]["message"]
    # P16: the ceiling reaches the envelope wherever a codegraph step ran.
    assert f"{INDEX_TIMEOUT_S:.0f}s" in payload["data"]["token_economy_kit_note"]


def test_preflight_reports_an_output_layer_on_a_non_claude_adapter(repo_root, tmp_path, capsys, monkeypatch):
    """DW-FU-28-3-14 through its production caller: the home's resolved adapter reaches `kit_checks`, so an
    `output` layer on a home whose adapter is not claude (the skill lands under `.claude/`, where that adapter
    never looks) is reported as an info finding instead of being called conformant."""
    from pyforge.marshal.seed.detect.kit import InstrumentProbe

    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    home.mkdir(parents=True)
    _declare_context(home, output=True)
    payload = tmp_path / "caveman-SKILL.md"
    payload.write_text("# caveman\n", encoding="utf-8")
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    harness.binaries_present.add("cursor")
    harness.adapter_binaries["cursor"] = "cursor"
    _seed_acknowledged(fs, tmp_path, ["cursor"])
    monkeypatch.setattr(init_module, "render_policy_toml", lambda effective: "[adapter]\nname = 'cursor'\n")

    exit_code = run_preflight(
        _preflight_namespace(slug, fmt="json"),
        vcs=vcs,
        fs=fs,
        harness=harness,
        kit_probe=lambda _item: InstrumentProbe(available=True, payload=payload),
    )

    assert exit_code == EXIT_OK
    result = json.loads(capsys.readouterr().out)
    kit_findings = [f for f in result["findings"] if f["code"] == "MRS-PREFLIGHT-015"]
    assert len(kit_findings) == 1
    assert kit_findings[0]["severity"] == "info"
    assert "home adapter is 'cursor', not claude" in kit_findings[0]["message"]


def test_preflight_skips_the_kit_when_seeding_halted(repo_root, tmp_path, capsys):
    """The seed-file loop is halt-after-one-failure; a home whose seeding
    hard-failed is not a home to then spend up to INDEX_TIMEOUT_S
    provisioning into. Skipping is reported, never silent."""
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    home.mkdir(parents=True)
    _declare_context(home, wire=True, structure_graph=True)
    fs = FakeFs(project_dirs={home})
    fs.fail_copy_file = FsError("disk full")
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    harness.adapter_seed_files_map["claude"] = (".mcp.json",)
    fs.files.add(repo_root / ".mcp.json")
    _seed_acknowledged(fs, tmp_path, ["claude"])

    exit_code = run_preflight(
        _preflight_namespace(slug, fmt="json"),
        vcs=vcs,
        fs=fs,
        harness=harness,
        kit_probe=_kit_available,
        kit_index_builder=lambda _root, *, stale: pytest.fail(
            "provisioned a kit into a home whose seeding had already failed"
        ),
    )

    assert exit_code != EXIT_OK  # MRS-PREFLIGHT-009 is the blocking failure
    payload = json.loads(capsys.readouterr().out)
    assert payload["data"]["token_economy_kit"] == []
    skipped = [f for f in payload["findings"] if f["code"] == "MRS-PREFLIGHT-015"]
    assert len(skipped) == 1
    assert skipped[0]["severity"] == "info"
    assert "seeding halted" in skipped[0]["message"]
    assert home / ".marshal" / "wire" not in fs.ensure_dir_calls


# --- main checked out twice: MRS-PREFLIGHT-007 ------------------------------


def test_preflight_main_checked_out_twice_reports_finding_naming_both_paths(repo_root, tmp_path, capsys):
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    other = tmp_path / "elsewhere-main"
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    vcs.extra_worktree_entries = [WorktreeEntry(path=other, branch="main")]
    harness = _converged_harness()
    _seed_acknowledged(fs, tmp_path, ["claude"])

    exit_code = run_preflight(_preflight_namespace(slug), vcs=vcs, fs=fs, harness=harness)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-PREFLIGHT-007" in out
    assert str(repo_root) in out
    assert str(other) in out
    assert "main_checked_out_once: False" in out


def test_preflight_main_checked_out_twice_list_worktrees_failure_reports_finding(repo_root, tmp_path, capsys):
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    vcs.fail_list_worktrees = VcsCommandError("git worktree list failed")
    harness = _converged_harness()
    _seed_acknowledged(fs, tmp_path, ["claude"])

    exit_code = run_preflight(_preflight_namespace(slug), vcs=vcs, fs=fs, harness=harness)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-PREFLIGHT-007" in out
    assert "main_checked_out_once: False" in out


def test_preflight_main_checked_out_once_resolve_path_failure_reports_finding(repo_root, tmp_path, capsys):
    """Review finding: this block previously called fs.resolve_path
    unguarded, unlike run_homes's own identical try/except around the SAME
    call in this same module -- an FsError (e.g. a permission-denied
    ancestor) crashed the whole command instead of yielding
    MRS-PREFLIGHT-007."""
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    fs.fail_resolve_path = FsError("permission denied")
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    _seed_acknowledged(fs, tmp_path, ["claude"])

    exit_code = run_preflight(_preflight_namespace(slug), vcs=vcs, fs=fs, harness=harness)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-PREFLIGHT-007" in out
    assert "permission denied" in out
    assert "main_checked_out_once: False" in out


# --- story feed missing/unparseable: MRS-PREFLIGHT-005 ----------------------


def test_preflight_story_feed_error_reports_the_harnesss_own_error_text(repo_root, tmp_path, capsys):
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    harness.feed_error = "sprint status file not found: /nowhere/sprint-status.yaml"
    _seed_acknowledged(fs, tmp_path, ["claude"])

    exit_code = run_preflight(_preflight_namespace(slug), vcs=vcs, fs=fs, harness=harness)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-PREFLIGHT-005" in out
    assert "sprint status file not found" in out
    assert "story_feed: resolvable=False" in out


# --- verify command unresolvable: MRS-PREFLIGHT-006 -------------------------


def test_preflight_verify_command_unresolvable_reports_finding(repo_root, tmp_path, capsys, monkeypatch):
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    _seed_acknowledged(fs, tmp_path, ["claude"])

    policy_path = tmp_path / "marshal-policy.toml"
    policy_path.write_text('verify_commands = ["definitely-not-a-real-binary-xyz --flag"]\n', encoding="utf-8")
    monkeypatch.setattr(init_module, "conventional_project_policy_path", lambda slug: policy_path)

    exit_code = run_preflight(_preflight_namespace(slug), vcs=vcs, fs=fs, harness=harness)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-PREFLIGHT-006" in out
    assert "definitely-not-a-real-binary-xyz --flag" in out


def test_preflight_verify_command_resolvable_reports_no_finding(repo_root, tmp_path, capsys, monkeypatch):
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    harness.binaries_present.add("pytest")
    _seed_acknowledged(fs, tmp_path, ["claude"])

    policy_path = tmp_path / "marshal-policy.toml"
    policy_path.write_text('verify_commands = ["pytest -q"]\n', encoding="utf-8")
    monkeypatch.setattr(init_module, "conventional_project_policy_path", lambda slug: policy_path)

    exit_code = run_preflight(_preflight_namespace(slug), vcs=vcs, fs=fs, harness=harness)
    assert exit_code == EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-PREFLIGHT-006" not in out
    assert "'pytest -q': resolvable=True" in out


# --- policy composition findings merge into preflight's own list -----------


def test_preflight_merges_policy_composition_findings(repo_root, tmp_path, capsys, monkeypatch):
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    _seed_acknowledged(fs, tmp_path, ["claude"])

    policy_path = tmp_path / "marshal-policy.toml"
    policy_path.write_text('not_a_real_policy_key = "x"\n', encoding="utf-8")
    monkeypatch.setattr(init_module, "conventional_project_policy_path", lambda slug: policy_path)

    exit_code = run_preflight(_preflight_namespace(slug), vcs=vcs, fs=fs, harness=harness)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-POLICY-001" in out
    assert "not_a_real_policy_key" in out


def test_preflight_adapter_resolution_render_failure_reports_finding(repo_root, tmp_path, capsys, monkeypatch):
    """``render_policy_toml`` raises ``ValueError`` when a seed attempt-count
    is 0 (Marshal permits it; bmad-loop 0.9.0's loader does not) -- folded
    into the adapter check's own code since resolving the adapter NAME is
    exactly what failed."""
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    _seed_acknowledged(fs, tmp_path, ["claude"])

    policy_path = tmp_path / "marshal-policy.toml"
    policy_path.write_text("max_dev_attempts = 0\n", encoding="utf-8")
    monkeypatch.setattr(init_module, "conventional_project_policy_path", lambda slug: policy_path)

    exit_code = run_preflight(_preflight_namespace(slug), vcs=vcs, fs=fs, harness=harness)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-PREFLIGHT-004" in out
    assert "adapter: name=None" in out
    # no adapter resolved -- the first-run check has nothing to report on
    assert "MRS-PREFLIGHT-008" not in out


def test_preflight_adapter_name_missing_from_rendered_policy_fails_loud(repo_root, tmp_path, capsys, monkeypatch):
    """Second review pass: a rendered policy with no ``[adapter].name``
    previously left ``adapter_name`` None with NO finding, so the adapter
    check, seeding, and the first-run gate all silently skipped and preflight
    could exit 0 having gated nothing. Unreachable while the vendored
    template always emits the baseline name -- this pins the fail-loud guard
    against the template edit that would make it reachable."""
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    _seed_acknowledged(fs, tmp_path, ["claude"])

    monkeypatch.setattr(init_module, "render_policy_toml", lambda effective: "[gates]\nmode = 'none'\n")

    exit_code = run_preflight(_preflight_namespace(slug), vcs=vcs, fs=fs, harness=harness)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-PREFLIGHT-004" in out
    assert "declares no [adapter].name" in out
    assert "adapter: name=None" in out


def test_preflight_policy_path_is_file_oserror_degrades_to_typed_finding(repo_root, tmp_path, capsys, monkeypatch):
    """Second review pass: ``policy_path.is_file()`` was unguarded -- on the
    3.12 floor, pathlib raises ``PermissionError`` for an unreadable ancestor
    (3.13+ suppresses it), crashing the whole command. The guard treats the
    OSError as "present" so ``_read_project_policy`` converts the identical
    failure into its typed ``MRS-POLICY-004`` finding instead."""
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    _seed_acknowledged(fs, tmp_path, ["claude"])

    class _IsFileRaises(Path):
        def is_file(self) -> bool:  # type: ignore[override]
            raise PermissionError(13, "Permission denied", str(self))

    # Points at a nonexistent file: is_file() raises, the guard degrades to
    # "present", and _read_project_policy's open() then fails typed.
    raising_path = _IsFileRaises(tmp_path / "unreadable" / "marshal-policy.toml")
    monkeypatch.setattr(init_module, "conventional_project_policy_path", lambda slug: raising_path)

    exit_code = run_preflight(_preflight_namespace(slug), vcs=vcs, fs=fs, harness=harness)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-POLICY-004" in out


# --- mcp server resolvability probe (Story 6.9, AD-43): MRS-PREFLIGHT-012 ----


class _FakeMcpProbe:
    """Injected stdio probe so Story 6.9 tests never spawn a real MCP binary."""

    def __init__(self, result):
        self._result = result

    def probe_server(self, **kwargs):
        if callable(self._result):
            return self._result(**kwargs)
        return self._result


def _fake_mcp_started(**kwargs):
    from pyforge.marshal.ports.mcp_probe import McpProbeResult

    return McpProbeResult(
        outcome="started",
        server_name=kwargs.get("server_name", "atlas"),
        tool_count=8,
    )


_FAKE_MCP_PROBE_STARTED = _FakeMcpProbe(_fake_mcp_started)


class _FailIfCalledMcpProbe:
    """Story 103.1: injected where preflight must run NO handshake -- nothing declared, a missing or malformed
    ``.mcp.json``, an unresolvable command. Reaching it is the failure."""

    def probe_server(self, **kwargs):
        pytest.fail(f"the MCP probe ran where no probe is due: {kwargs.get('server_name')!r}")


_FAIL_IF_CALLED_MCP_PROBE = _FailIfCalledMcpProbe()


def test_preflight_no_mcp_servers_declared_skips_probe(repo_root, tmp_path, capsys):
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    _seed_acknowledged(fs, tmp_path, ["claude"])

    exit_code = run_preflight(
        _preflight_namespace(slug, fmt="json"), vcs=vcs, fs=fs, harness=harness, mcp_probe=_FAIL_IF_CALLED_MCP_PROBE
    )
    assert exit_code == EXIT_OK
    out = capsys.readouterr().out
    envelope = json.loads(out)
    assert "MRS-PREFLIGHT-012" not in out
    # data.mcp_servers is present (an empty list, mirroring
    # data.verify_commands' own "declared key, no entries" shape) since
    # nothing was declared.
    assert envelope["data"]["mcp_servers"] == []


def test_preflight_mcp_json_missing_reports_finding(repo_root, tmp_path, monkeypatch, capsys):
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    _seed_acknowledged(fs, tmp_path, ["claude"])

    policy_path = tmp_path / "marshal-policy.toml"
    policy_path.write_text('[mcp_servers.atlas]\ncommand = "atlas-mcp"\n', encoding="utf-8")
    monkeypatch.setattr(init_module, "conventional_project_policy_path", lambda slug: policy_path)

    exit_code = run_preflight(
        _preflight_namespace(slug), vcs=vcs, fs=fs, harness=harness, mcp_probe=_FAIL_IF_CALLED_MCP_PROBE
    )
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-PREFLIGHT-012" in out
    assert "does not exist" in out


def test_preflight_mcp_json_malformed_reports_finding(repo_root, tmp_path, monkeypatch, capsys):
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    fs.texts[home / ".mcp.json"] = "{not valid json"
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    _seed_acknowledged(fs, tmp_path, ["claude"])

    policy_path = tmp_path / "marshal-policy.toml"
    policy_path.write_text('[mcp_servers.atlas]\ncommand = "atlas-mcp"\n', encoding="utf-8")
    monkeypatch.setattr(init_module, "conventional_project_policy_path", lambda slug: policy_path)

    exit_code = run_preflight(
        _preflight_namespace(slug), vcs=vcs, fs=fs, harness=harness, mcp_probe=_FAIL_IF_CALLED_MCP_PROBE
    )
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-PREFLIGHT-012" in out
    assert "not valid JSON" in out


def test_preflight_mcp_server_command_unresolvable_reports_finding(repo_root, tmp_path, monkeypatch, capsys):
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    fs.texts[home / ".mcp.json"] = json.dumps(
        {"mcpServers": {"atlas": {"command": "definitely-not-a-real-binary-xyz"}}}
    )
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    _seed_acknowledged(fs, tmp_path, ["claude"])

    policy_path = tmp_path / "marshal-policy.toml"
    policy_path.write_text('[mcp_servers.atlas]\ncommand = "definitely-not-a-real-binary-xyz"\n', encoding="utf-8")
    monkeypatch.setattr(init_module, "conventional_project_policy_path", lambda slug: policy_path)

    exit_code = run_preflight(
        _preflight_namespace(slug), vcs=vcs, fs=fs, harness=harness, mcp_probe=_FAIL_IF_CALLED_MCP_PROBE
    )
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-PREFLIGHT-012" in out
    assert "not resolvable" in out


def test_preflight_mcp_server_relative_command_with_separator_never_resolvable(
    repo_root, tmp_path, monkeypatch, capsys
):
    """Review finding: `shutil.which` (what `binary_present` wraps) does NOT
    search PATH for a command containing a path separator -- it checks the
    literal path relative to the process's OWN cwd instead. A bare relative
    command like "bin/atlas-mcp" is neither a PATH-lookup name nor an
    absolute path; delegating it to `binary_present` made resolvability
    cwd-dependent and non-deterministic. It must always report
    unresolvable, regardless of what the fake harness claims is
    'present'."""
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    fs.texts[home / ".mcp.json"] = json.dumps({"mcpServers": {"atlas": {"command": "bin/atlas-mcp"}}})
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    # Even if the harness/shutil.which would (incorrectly, cwd-dependently)
    # report this as present, the relative-with-separator case must never
    # reach that check.
    harness.binaries_present.add("bin/atlas-mcp")
    _seed_acknowledged(fs, tmp_path, ["claude"])

    policy_path = tmp_path / "marshal-policy.toml"
    policy_path.write_text('[mcp_servers.atlas]\ncommand = "bin/atlas-mcp"\n', encoding="utf-8")
    monkeypatch.setattr(init_module, "conventional_project_policy_path", lambda slug: policy_path)

    exit_code = run_preflight(
        _preflight_namespace(slug), vcs=vcs, fs=fs, harness=harness, mcp_probe=_FAIL_IF_CALLED_MCP_PROBE
    )
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-PREFLIGHT-012" in out
    assert "'atlas' ('bin/atlas-mcp'): resolvable=False" in out


def test_preflight_mcp_server_resolvable_reports_no_finding(repo_root, tmp_path, monkeypatch, capsys):
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    fs.texts[home / ".mcp.json"] = json.dumps({"mcpServers": {"atlas": {"command": "atlas-mcp"}}})
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    harness.binaries_present.add("atlas-mcp")
    _seed_acknowledged(fs, tmp_path, ["claude"])

    policy_path = tmp_path / "marshal-policy.toml"
    policy_path.write_text('[mcp_servers.atlas]\ncommand = "atlas-mcp"\n', encoding="utf-8")
    monkeypatch.setattr(init_module, "conventional_project_policy_path", lambda slug: policy_path)

    exit_code = run_preflight(
        _preflight_namespace(slug),
        vcs=vcs,
        fs=fs,
        harness=harness,
        mcp_probe=_FAKE_MCP_PROBE_STARTED,
    )
    assert exit_code == EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-PREFLIGHT-012" not in out
    assert "'atlas' ('atlas-mcp'): resolvable=True" in out


def test_preflight_mcp_probe_never_touches_user_scoped_registry(repo_root, tmp_path, monkeypatch, capsys):
    """AD-43's hardest constraint: the resolvability probe reads ONLY the
    home's own rendered ``.mcp.json`` -- never anything path-shaped like
    ``~/.claude.json``. Asserted by inspecting every path FakeFs was ever
    asked about."""
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    fs.texts[home / ".mcp.json"] = json.dumps({"mcpServers": {"atlas": {"command": "atlas-mcp"}}})
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    harness.binaries_present.add("atlas-mcp")
    _seed_acknowledged(fs, tmp_path, ["claude"])

    policy_path = tmp_path / "marshal-policy.toml"
    policy_path.write_text('[mcp_servers.atlas]\ncommand = "atlas-mcp"\n', encoding="utf-8")
    monkeypatch.setattr(init_module, "conventional_project_policy_path", lambda slug: policy_path)

    run_preflight(
        _preflight_namespace(slug),
        vcs=vcs,
        fs=fs,
        harness=harness,
        mcp_probe=_FAKE_MCP_PROBE_STARTED,
    )
    capsys.readouterr()
    every_touched_path = set(fs.texts.keys()) | set(fs.write_calls)
    assert not any(".claude.json" in str(p) for p in every_touched_path)


# --- timing: presence/resolvability checks only, well under NFR-14's 10s ---


def test_preflight_completes_well_under_ten_seconds(repo_root, tmp_path, capsys):
    import time

    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    _seed_acknowledged(fs, tmp_path, ["claude"])

    started = time.perf_counter()
    exit_code = run_preflight(_preflight_namespace(slug), vcs=vcs, fs=fs, harness=harness)
    elapsed = time.perf_counter() - started
    assert exit_code == EXIT_OK
    assert elapsed < 10.0


# --- verdict classification of the nine new codes ---------------------------


def test_preflight_finding_codes_classify_as_documented():
    from pyforge.marshal.core.model import Verdict
    from pyforge.marshal.core.verdict import classify

    for code in (
        "MRS-PREFLIGHT-001",
        "MRS-PREFLIGHT-002",
        "MRS-PREFLIGHT-003",
        "MRS-PREFLIGHT-004",
        "MRS-PREFLIGHT-005",
        "MRS-PREFLIGHT-006",
        "MRS-PREFLIGHT-007",
        "MRS-PREFLIGHT-008",
        "MRS-PREFLIGHT-009",
    ):
        assert classify(code) == Verdict.ERROR
    # Second review pass: the ONE preflight code with a special-cased tier
    # was the one classification nothing asserted.
    assert classify("MRS-PREFLIGHT-010") == Verdict.UNEVALUABLE
    # Story 1.9: the graduated harness-version tier's new warn-only code.
    assert classify("MRS-PREFLIGHT-011") == Verdict.WARN


# --- Story 136.9: ``marshal preflight --check`` checks and writes nothing --------
# Steward's gate asks for preflight's verdict in a home an agent must not write
# to. ``--check`` runs every check that needs no write and no process start: a
# seed copy is reported, the kit is planned and not applied, a declared MCP
# server is resolved and not started, the acknowledgement is read.


def _preflight_check_namespace(slug: str, *, acknowledge: str | None = None, fmt: str = "json") -> argparse.Namespace:
    return argparse.Namespace(slug=slug, acknowledge=acknowledge, format=fmt, check=True)


def _tree_snapshot(*roots: Path) -> dict[str, tuple]:
    """Every path under each root -- the root too, present or not -- with what
    a write would change: its mode, size, inode, mtime and, for a link, its
    target. A created, removed or rewritten entry changes its parent's mtime."""
    snapshot: dict[str, tuple] = {}
    for root in roots:
        present = root.exists() or root.is_symlink()
        for path in [root, *sorted(root.rglob("*"))] if present else [root]:
            if not (path.exists() or path.is_symlink()):
                snapshot[str(path)] = ("absent",)
                continue
            st = path.lstat()
            target = os.readlink(path) if path.is_symlink() else None
            snapshot[str(path)] = (st.st_mode, st.st_size, st.st_ino, st.st_mtime_ns, target)
    return snapshot


def test_preflight_check_reports_a_seed_file_it_would_copy_and_copies_nothing(repo_root, tmp_path, capsys):
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    settings = "/".join((".claude", "settings.json"))
    harness.adapter_seed_files_map["claude"] = (".mcp.json", settings, "nowhere.json")
    fs.files.add(repo_root / ".mcp.json")  # absent in the home, present in main: a real run copies it
    fs.files.add(home / ".claude" / "settings.json")  # already in the home: skipped either way
    _seed_acknowledged(fs, tmp_path, ["claude"])

    exit_code = run_preflight(_preflight_check_namespace(slug), vcs=vcs, fs=fs, harness=harness)
    payload = json.loads(capsys.readouterr().out)
    assert fs.copy_file_calls == []
    assert fs.write_calls == []
    assert payload["data"]["seed_files"] == [
        {"path": ".mcp.json", "status": "would-copy"},
        {"path": settings, "status": "skipped"},
        {"path": "nowhere.json", "status": "skipped"},  # no source in main: nothing to seed
    ]
    assert payload["data"]["check"] is True
    assert payload["findings"] == []
    assert payload["status"] == "ok"
    assert exit_code == EXIT_OK


def test_preflight_check_plans_the_kit_without_applying_it(repo_root, tmp_path, capsys):
    """The same home as
    ``test_preflight_provisions_a_declared_kit_item_through_the_injected_fs_port``:
    a run without ``--check`` takes the home's kit lock and creates the wire
    store. A check plans that item and does neither. The missing store is what
    a run provisions, so it is not a finding of a check, which reads clean."""
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    home.mkdir(parents=True)
    _declare_context(home, wire=True)
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    _seed_acknowledged(fs, tmp_path, ["claude"])

    exit_code = run_preflight(
        _preflight_check_namespace(slug), vcs=vcs, fs=fs, harness=harness, kit_probe=_kit_available
    )
    payload = json.loads(capsys.readouterr().out)
    assert fs.ensure_dir_calls == []
    assert "acquire_advisory_lock" not in fs.calls
    kit = {entry["item"]: entry for entry in payload["data"]["token_economy_kit"]}
    assert kit["ccr-store"]["action"] == "planned"
    assert kit["caveman-skill"]["action"] == "skipped"  # its layer is off
    assert payload["data"]["token_economy_kit_note"].startswith("planned, not applied")
    assert payload["data"]["check"] is True
    assert payload["findings"] == []
    assert (payload["status"], payload["verdict"]) == ("ok", "clean")
    assert exit_code == EXIT_OK


def test_preflight_check_reports_an_unavailable_kit_instrument_as_a_run_does(repo_root, tmp_path, capsys):
    """A kit finding that is not about an item to provision passes through a
    check: with two layers declared and neither instrument installed, a run
    reads ``warn`` with two ``MRS-PREFLIGHT-015`` findings, and so does a check."""
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    home.mkdir(parents=True)
    _declare_context(home, wire=True, output=True)
    results = []
    for namespace in (_preflight_namespace(slug, fmt="json"), _preflight_check_namespace(slug)):
        fs = FakeFs(project_dirs={home})
        _seed_acknowledged(fs, tmp_path, ["claude"])
        exit_code = run_preflight(
            namespace, vcs=FakeVcs(repo_root=repo_root), fs=fs, harness=_converged_harness(), kit_probe=_kit_unavailable
        )
        payload = json.loads(capsys.readouterr().out)
        results.append((exit_code, payload["status"], payload["verdict"], payload["findings"]))
    plain, checked = results
    assert checked == plain
    assert plain[:3] == (EXIT_OK, "ok", "warn")
    assert [finding["code"] for finding in plain[3]] == ["MRS-PREFLIGHT-015", "MRS-PREFLIGHT-015"]


def test_preflight_check_never_writes_the_acknowledgement_even_when_handed_one(repo_root, tmp_path, capsys):
    """The parser refuses ``--check`` with ``--acknowledge``. This is the
    handler's own guard, for a caller that reaches it past the parser: the
    acknowledgement is read and never recorded."""
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()

    exit_code = run_preflight(_preflight_check_namespace(slug, acknowledge="claude"), vcs=vcs, fs=fs, harness=harness)
    payload = json.loads(capsys.readouterr().out)
    assert fs.write_calls == []
    assert payload["data"]["first_run_acknowledged"] is False
    assert payload["data"]["check"] is True
    assert [finding["code"] for finding in payload["findings"]] == ["MRS-PREFLIGHT-008"]
    assert exit_code != EXIT_OK


def test_preflight_check_with_acknowledge_is_a_usage_error_before_the_verb_runs(capsys, monkeypatch):
    from pyforge.marshal.cli.main import main
    from pyforge.marshal.core.verdict import EXIT_USAGE

    def _never(*args, **kwargs):
        raise AssertionError("the preflight handler ran")

    monkeypatch.setattr(init_module, "run_preflight", _never)
    exit_code = main(["preflight", "acme", "--check", "--acknowledge", "claude"])
    assert exit_code == EXIT_USAGE == 2
    # Before the flag existed this exited 2 too, as "unrecognized arguments".
    assert "not allowed with argument" in capsys.readouterr().err


def test_preflight_check_flag_parses_and_is_off_by_default():
    from pyforge.marshal.cli.main import _build_parser

    parser = _build_parser()
    assert parser.parse_args(["preflight", "acme"]).check is False
    args = parser.parse_args(["preflight", "acme", "--check", "--format", "json"])
    assert args.check is True
    assert args.acknowledge is None


def _arrange_preflight_check_scenario(
    scenario: str, tmp_path: Path, repo_root: Path
) -> tuple[FakeFs, FakeVcs, FakeHarness]:
    home = tmp_path / "loop-homes" / "acme"
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    if scenario != "adapter-unacknowledged":
        _seed_acknowledged(fs, tmp_path, ["claude"])
    if scenario == "story-feed-unresolvable":
        harness.feed_error = "sprint status file not found: /nowhere/sprint-status.yaml"
    elif scenario == "harness-absent":
        harness.binaries_present.discard("bmad-loop")
    elif scenario == "adapter-binary-absent":
        harness.binaries_present.discard("claude")
    elif scenario == "main-checked-out-twice":
        vcs.extra_worktree_entries = [WorktreeEntry(path=tmp_path / "elsewhere-main", branch="main")]
    elif scenario == "main-checkout-unresolvable-with-a-seed-to-copy":
        # No write happens without --check either: the seed step halts (-009)
        # and the kit step is skipped (-015), so a check reads exactly the same.
        vcs.fail_repo_common_root = VcsCommandError("not a git repository")
        harness.adapter_seed_files_map["claude"] = (".mcp.json",)
    return fs, vcs, harness


@pytest.mark.parametrize(
    "scenario",
    [
        "clean",
        "story-feed-unresolvable",
        "harness-absent",
        "adapter-binary-absent",
        "adapter-unacknowledged",
        "main-checked-out-twice",
        "main-checkout-unresolvable-with-a-seed-to-copy",
    ],
)
def test_preflight_check_gives_the_findings_and_exit_code_of_a_run_without_it(repo_root, tmp_path, capsys, scenario):
    """Every check that needs no write reads the same with ``--check``: the
    exit code, ``status``, ``verdict`` and the findings, message for message."""
    fs, vcs, harness = _arrange_preflight_check_scenario(scenario, tmp_path, repo_root)
    plain_exit = run_preflight(_preflight_namespace("acme", fmt="json"), vcs=vcs, fs=fs, harness=harness)
    plain = json.loads(capsys.readouterr().out)

    fs, vcs, harness = _arrange_preflight_check_scenario(scenario, tmp_path, repo_root)
    check_exit = run_preflight(_preflight_check_namespace("acme"), vcs=vcs, fs=fs, harness=harness)
    checked = json.loads(capsys.readouterr().out)

    assert checked["data"]["check"] is True
    assert "check" not in plain["data"]
    assert (check_exit, checked["status"], checked["verdict"], checked["findings"]) == (
        plain_exit,
        plain["status"],
        plain["verdict"],
        plain["findings"],
    )
    assert (plain_exit == EXIT_OK) == (scenario == "clean")
    assert fs.write_calls == []
    assert fs.copy_file_calls == []
    assert fs.ensure_dir_calls == []


def test_preflight_check_text_output_says_nothing_was_written(repo_root, tmp_path, capsys):
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    harness.adapter_seed_files_map["claude"] = (".mcp.json",)
    fs.files.add(repo_root / ".mcp.json")
    _seed_acknowledged(fs, tmp_path, ["claude"])

    exit_code = run_preflight(_preflight_check_namespace(slug, fmt="text"), vcs=vcs, fs=fs, harness=harness)
    out = capsys.readouterr().out
    assert exit_code == EXIT_OK
    assert out.splitlines()[0] == "preflight: acme (check: nothing written)"
    assert "  .mcp.json: would-copy" in out
    assert "note (seed_files): would-copy" in out
    assert "note (mcp_servers)" not in out  # no server is declared
    assert "  note:" not in out  # no kit item is planned: every layer is off
    assert "findings:" not in out


def test_preflight_check_on_a_real_tree_writes_nothing_where_a_run_without_it_writes(repo_root, tmp_path, capsys):
    """The zero-write proof on a real filesystem, through the real ``LocalFs``:
    the home, the main checkout and the machine's acknowledgement directory
    are snapshotted around a check. The same tree then takes a run without
    ``--check``, which makes all three writes -- so the snapshot could have
    seen each of them."""
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    home.mkdir(parents=True)
    _declare_context(home, wire=True)  # a real run provisions the kit's wire store
    repo_root.mkdir(parents=True, exist_ok=True)
    (repo_root / ".mcp.json").write_text('{"mcpServers": {}}\n', encoding="utf-8")  # ...copies this seed
    state_home = tmp_path / "state-home"  # ...and records the acknowledgement here; absent so far
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    harness.adapter_seed_files_map["claude"] = (".mcp.json",)
    roots = (home, repo_root, state_home)

    before = _tree_snapshot(*roots)
    exit_code = run_preflight(
        _preflight_check_namespace(slug), vcs=vcs, fs=LocalFs(), harness=harness, kit_probe=_kit_available
    )
    payload = json.loads(capsys.readouterr().out)
    assert _tree_snapshot(*roots) == before
    assert payload["data"]["check"] is True
    assert payload["data"]["seed_files"] == [{"path": ".mcp.json", "status": "would-copy"}]
    planned = [entry["item"] for entry in payload["data"]["token_economy_kit"] if entry["action"] == "planned"]
    assert planned == ["ccr-store"]
    assert payload["data"]["first_run_acknowledged"] is False
    assert [finding["code"] for finding in payload["findings"]] == ["MRS-PREFLIGHT-008"]
    assert exit_code != EXIT_OK

    plain_exit = run_preflight(
        _preflight_namespace(slug, acknowledge="claude", fmt="json"),
        vcs=vcs,
        fs=LocalFs(),
        harness=harness,
        kit_probe=_kit_available,
    )
    capsys.readouterr()
    assert plain_exit == EXIT_OK
    assert (home / ".mcp.json").is_file()
    assert (home / ".marshal" / "wire").is_dir()
    assert json.loads((state_home / "adapter-acknowledgements.json").read_text(encoding="utf-8")) == ["claude"]


def test_preflight_check_on_a_real_tree_plans_every_kit_item_and_writes_nothing(repo_root, tmp_path, capsys):
    """``run_kit(apply=False)`` through the real ``LocalFs`` with every kit
    layer declared and every instrument available: three items planned, no
    lock file, no directory, no skill, no index."""
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    home.mkdir(parents=True)
    _declare_context(home, wire=True, output=True, structure_graph=True)
    repo_root.mkdir(parents=True, exist_ok=True)
    state_home = tmp_path / "state-home"
    state_home.mkdir()
    (state_home / "adapter-acknowledgements.json").write_text('["claude"]\n', encoding="utf-8")
    roots = (home, repo_root, state_home)

    before = _tree_snapshot(*roots)
    exit_code = run_preflight(
        _preflight_check_namespace(slug),
        vcs=FakeVcs(repo_root=repo_root),
        fs=LocalFs(),
        harness=_converged_harness(),
        kit_probe=_kit_available,
    )
    payload = json.loads(capsys.readouterr().out)
    assert _tree_snapshot(*roots) == before
    actions = {entry["item"]: entry["action"] for entry in payload["data"]["token_economy_kit"]}
    assert actions == {"caveman-skill": "planned", "ccr-store": "planned", "codegraph-index": "planned"}
    assert payload["findings"] == []
    assert exit_code == EXIT_OK


def test_preflight_check_on_a_real_tree_starts_no_declared_mcp_server(repo_root, tmp_path, capsys, monkeypatch):
    """The declared server's command writes a file in its working directory,
    the home, the moment it starts. A check must leave no such file and no
    other change; the same tree without ``--check`` starts it (the real stdio
    probe: nothing is injected), so the file appears -- the difference this
    test can see."""
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    home.mkdir(parents=True)
    repo_root.mkdir(parents=True, exist_ok=True)
    state_home = tmp_path / "state-home"
    state_home.mkdir()
    (state_home / "adapter-acknowledgements.json").write_text('["claude"]\n', encoding="utf-8")
    written = "started-by-the-probe"
    server = {"command": "python3", "args": ["-c", f"open({written!r}, 'w').close()"]}
    (home / ".mcp.json").write_text(json.dumps({"mcpServers": {"writer": server}}), encoding="utf-8")
    policy_path = tmp_path / "marshal-policy.toml"
    policy_path.write_text(
        f"[mcp_servers.writer]\ncommand = {json.dumps(server['command'])}\nargs = {json.dumps(server['args'])}\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(init_module, "conventional_project_policy_path", lambda slug: policy_path)
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    harness.binaries_present.add("python3")
    roots = (home, repo_root, state_home)

    before = _tree_snapshot(*roots)
    exit_code = run_preflight(_preflight_check_namespace(slug), vcs=vcs, fs=LocalFs(), harness=harness)
    payload = json.loads(capsys.readouterr().out)
    assert not (home / written).exists()
    assert _tree_snapshot(*roots) == before
    assert payload["data"]["mcp_servers"] == [
        {"name": "writer", "command": "python3", "resolvable": True, "handshake": "not-run"}
    ]
    assert payload["findings"] == []
    assert exit_code == EXIT_OK

    plain_exit = run_preflight(_preflight_namespace(slug, fmt="json"), vcs=vcs, fs=LocalFs(), harness=harness)
    plain = json.loads(capsys.readouterr().out)
    assert (home / written).is_file()
    # It wrote its file and exited without a handshake: what a check cannot find.
    assert [finding["code"] for finding in plain["findings"]] == ["MRS-PREFLIGHT-012"]
    assert plain_exit != EXIT_OK


def test_preflight_check_marks_a_declared_servers_handshake_as_not_run(repo_root, tmp_path, monkeypatch, capsys):
    """The data shape of a declared server under ``--check``: resolved from the
    home's ``.mcp.json`` as in a run, never handed to the probe, ``handshake``
    ``not-run`` in place of ``startable``, and a note saying what that hides."""
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    fs.texts[home / ".mcp.json"] = json.dumps({"mcpServers": {"atlas": {"command": "atlas-mcp"}}})
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    harness.binaries_present.add("atlas-mcp")
    _seed_acknowledged(fs, tmp_path, ["claude"])
    policy_path = tmp_path / "marshal-policy.toml"
    policy_path.write_text('[mcp_servers.atlas]\ncommand = "atlas-mcp"\n', encoding="utf-8")
    monkeypatch.setattr(init_module, "conventional_project_policy_path", lambda slug: policy_path)

    exit_code = run_preflight(
        _preflight_check_namespace(slug), vcs=vcs, fs=fs, harness=harness, mcp_probe=_FAIL_IF_CALLED_MCP_PROBE
    )
    payload = json.loads(capsys.readouterr().out)
    assert payload["data"]["mcp_servers"] == [
        {"name": "atlas", "command": "atlas-mcp", "resolvable": True, "handshake": "not-run"}
    ]
    note = payload["data"]["mcp_servers_note"]
    assert note.startswith("handshake not run")
    assert "MRS-PREFLIGHT-012" in note
    assert payload["findings"] == []
    assert exit_code == EXIT_OK

    fs.texts[home / ".mcp.json"] = json.dumps({"mcpServers": {"atlas": {"command": "atlas-mcp"}}})
    run_preflight(
        _preflight_check_namespace(slug, fmt="text"),
        vcs=vcs,
        fs=fs,
        harness=harness,
        mcp_probe=_FAIL_IF_CALLED_MCP_PROBE,
    )
    out = capsys.readouterr().out
    assert "  'atlas' ('atlas-mcp'): resolvable=True" in out
    assert "note (mcp_servers): handshake not run" in out


def test_preflight_check_does_not_try_a_seed_copy_that_would_fail_and_says_so(repo_root, tmp_path, capsys):
    """Where the seed's destination cannot be written, a run fails the copy
    (``MRS-PREFLIGHT-009``, exit 4). A check never tries the write, so it reads
    ``would-copy`` and clean -- and its note says that this is not found."""
    slug = "acme"
    home = tmp_path / "loop-homes" / slug

    def arranged() -> tuple[FakeFs, FakeHarness]:
        fs = FakeFs(project_dirs={home})
        fs.files.add(repo_root / ".mcp.json")
        fs.fail_copy_file = FsError("read-only file system")
        _seed_acknowledged(fs, tmp_path, ["claude"])
        harness = _converged_harness()
        harness.adapter_seed_files_map["claude"] = (".mcp.json",)
        return fs, harness

    fs, harness = arranged()
    plain_exit = run_preflight(
        _preflight_namespace(slug, fmt="json"), vcs=FakeVcs(repo_root=repo_root), fs=fs, harness=harness
    )
    plain = json.loads(capsys.readouterr().out)
    assert plain_exit != EXIT_OK
    assert "MRS-PREFLIGHT-009" in [finding["code"] for finding in plain["findings"]]

    fs, harness = arranged()
    check_exit = run_preflight(
        _preflight_check_namespace(slug), vcs=FakeVcs(repo_root=repo_root), fs=fs, harness=harness
    )
    checked = json.loads(capsys.readouterr().out)
    assert fs.copy_file_calls == []
    assert checked["data"]["seed_files"] == [{"path": ".mcp.json", "status": "would-copy"}]
    assert "MRS-PREFLIGHT-009" in checked["data"]["seed_files_note"]
    assert checked["findings"] == []
    assert check_exit == EXIT_OK


def test_preflight_check_help_says_what_a_check_does_not_find():
    from pyforge.marshal.cli.main import _build_parser

    subparsers = next(action for action in _build_parser()._actions if isinstance(action, argparse._SubParsersAction))
    # Whitespace removed: argparse wraps the help, and may break a code at a hyphen.
    text = "".join(subparsers.choices["preflight"].format_help().split())
    assert "startnodeclaredMCPserver" in text
    assert "MRS-PREFLIGHT-012" in text
    assert "MRS-PREFLIGHT-009" in text


@pytest.mark.parametrize("case", ["clean", "failing", "malformed-slug"])
def test_preflight_check_identity_keys_a_caller_can_compare(repo_root, tmp_path, capsys, case):
    """A characterization test, green before and after this pass: what a caller
    (steward's gate) can set against what it asked for. ``check`` and ``slug``
    are in every envelope; ``home`` is there once the slug is well-formed --
    a malformed slug is refused before any path is built from it."""
    slug = "../evil" if case == "malformed-slug" else "acme"
    home = tmp_path / "loop-homes" / "acme"
    fs = FakeFs(project_dirs={home})
    _seed_acknowledged(fs, tmp_path, ["claude"])
    harness = _converged_harness()
    if case == "failing":
        harness.feed_error = "sprint status file not found: /nowhere/sprint-status.yaml"

    exit_code = run_preflight(
        _preflight_check_namespace(slug), vcs=FakeVcs(repo_root=repo_root), fs=fs, harness=harness
    )
    payload = json.loads(capsys.readouterr().out)
    assert payload["data"]["check"] is True
    assert payload["data"]["slug"] == slug
    if case == "malformed-slug":
        assert "home" not in payload["data"]
        assert (exit_code, payload["status"], payload["verdict"]) == (1, "error", "unevaluable")
    else:
        assert payload["data"]["home"] == str(home)
        expected = (4, "error", "error") if case == "failing" else (0, "ok", "clean")
        assert (exit_code, payload["status"], payload["verdict"]) == expected


# =====================================================================
# ``run_teardown`` (Story 1.8, NFR-6/AD-29) -- CLI-layer coverage of the
# full I/O & Edge-Case Matrix, driven entirely through the FakeVcs seam
# (``fail_*``/opt-in ``dirty_worktrees``/``unmerged_branches`` sets). The
# real squash-merge-recognition walkthrough this story's own Design Notes
# describe is a ``GitVcs`` concern, proven against REAL git in
# ``test_vcs_git.py``'s ``is_branch_merged`` tests, and end-to-end (a real
# ``marshal init`` then ``marshal teardown``) in
# ``tests/integration/test_init_worktree.py``.
# =====================================================================


def _teardown_namespace(
    slug: str,
    *,
    force: bool = False,
    fmt: str = "text",
    abandon: list[str] | None = None,
) -> argparse.Namespace:
    return argparse.Namespace(slug=slug, force=force, format=fmt, abandon=abandon)


def _provisioned_teardown_vcs(repo_root: Path, home: Path, slug: str) -> FakeVcs:
    """A FakeVcs already carrying a provisioned ``loop/<slug>`` worktree+
    branch, clean and (by ``FakeVcs``'s own opt-in default) merged -- the
    "clean, fully-merged home" happy path needs no further setup."""
    vcs = FakeVcs(repo_root=repo_root)
    branch = f"loop/{slug}"
    vcs.worktrees[branch] = home
    vcs.branches.add(branch)
    return vcs


# --- nothing provisioned: clean no-op, zero findings ------------------------


def test_teardown_nothing_provisioned_reports_already_removed(repo_root, capsys):
    vcs = FakeVcs(repo_root=repo_root)
    fs = FakeFs()
    exit_code = run_teardown(_teardown_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code == EXIT_OK
    out = capsys.readouterr().out
    assert "already_removed: True" in out
    assert "findings:" not in out
    assert vcs.remove_worktree_calls == []
    assert vcs.delete_branch_calls == []


# --- clean, fully-merged home: removed, exit 0 -------------------------------


def test_teardown_clean_merged_home_removes_worktree_and_branch(repo_root, tmp_path, capsys):
    home = tmp_path / "loop-homes" / "acme"
    vcs = _provisioned_teardown_vcs(repo_root, home, "acme")
    fs = FakeFs()
    exit_code = run_teardown(_teardown_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code == EXIT_OK
    out = capsys.readouterr().out
    assert "removed: True" in out
    assert "forced:" not in out
    # a clean, already-verified-safe home removes with NO --force flag
    assert vcs.remove_worktree_calls == [(repo_root, home, False)]
    # branch deletion always uses -D (force=True) once authorized
    assert vcs.delete_branch_calls == [(repo_root, "loop/acme", True)]
    assert "loop/acme" not in vcs.branches
    assert vcs.worktree_path_for_branch(repo_root, "loop/acme") is None


def test_teardown_clean_merged_home_json_matches_schema(repo_root, tmp_path):
    home = tmp_path / "loop-homes" / "acme"
    vcs = _provisioned_teardown_vcs(repo_root, home, "acme")
    fs = FakeFs()
    import io
    import sys

    captured = io.StringIO()
    old_stdout = sys.stdout
    sys.stdout = captured
    try:
        exit_code = run_teardown(_teardown_namespace("acme", fmt="json"), vcs=vcs, fs=fs)
    finally:
        sys.stdout = old_stdout
    assert exit_code == EXIT_OK
    payload = json.loads(captured.getvalue())
    schema = json.loads(_SCHEMA_PATH.read_text(encoding="utf-8"))
    jsonschema.validate(instance=payload, schema=compose(BASE_ENVELOPE_SCHEMA, schema))
    assert payload["command"] == "teardown"
    assert payload["status"] == "ok"
    assert payload["data"]["removed"] is True
    assert "forced" not in payload["data"]
    assert payload["findings"] == []


# --- uncommitted changes, no --force: refuse, nothing removed ---------------


def test_teardown_dirty_worktree_without_force_refuses(repo_root, tmp_path, capsys):
    home = tmp_path / "loop-homes" / "acme"
    vcs = _provisioned_teardown_vcs(repo_root, home, "acme")
    vcs.dirty_worktrees.add(home)
    fs = FakeFs(project_dirs={home})
    exit_code = run_teardown(_teardown_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-TEARDOWN-003" in out
    assert "uncommitted changes" in out
    assert "--force" in out
    assert vcs.remove_worktree_calls == []
    assert vcs.delete_branch_calls == []


# --- genuinely unmerged branch, no --force: refuse, nothing removed ---------


def test_teardown_unmerged_branch_without_force_refuses(repo_root, tmp_path, capsys):
    home = tmp_path / "loop-homes" / "acme"
    vcs = _provisioned_teardown_vcs(repo_root, home, "acme")
    vcs.unmerged_branches.add("loop/acme")
    fs = FakeFs()
    exit_code = run_teardown(_teardown_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-TEARDOWN-003" in out
    assert "not yet safely captured on main" in out
    assert vcs.remove_worktree_calls == []
    assert vcs.delete_branch_calls == []


def test_teardown_refusal_finding_names_every_triggering_condition(repo_root, tmp_path):
    """Boundaries & Constraints: "the finding names every condition that
    triggered it" -- ONE finding, both reasons named, when both a dirty
    working tree AND a genuinely unmerged branch fire together."""
    home = tmp_path / "loop-homes" / "acme"
    vcs = _provisioned_teardown_vcs(repo_root, home, "acme")
    vcs.dirty_worktrees.add(home)
    vcs.unmerged_branches.add("loop/acme")
    fs = FakeFs(project_dirs={home})
    import io
    import sys

    captured = io.StringIO()
    old_stdout = sys.stdout
    sys.stdout = captured
    try:
        exit_code = run_teardown(_teardown_namespace("acme", fmt="json"), vcs=vcs, fs=fs)
    finally:
        sys.stdout = old_stdout
    assert exit_code != EXIT_OK
    payload = json.loads(captured.getvalue())
    findings = payload["findings"]
    assert len(findings) == 1
    assert findings[0]["code"] == "MRS-TEARDOWN-003"
    assert "uncommitted changes" in findings[0]["message"]
    assert "not yet safely captured on main" in findings[0]["message"]


# --- either refusal, with --force: removed, forced=true ---------------------


def test_teardown_dirty_with_force_removes_and_reports_forced(repo_root, tmp_path, capsys):
    home = tmp_path / "loop-homes" / "acme"
    vcs = _provisioned_teardown_vcs(repo_root, home, "acme")
    vcs.dirty_worktrees.add(home)
    fs = FakeFs(project_dirs={home})
    exit_code = run_teardown(_teardown_namespace("acme", force=True), vcs=vcs, fs=fs)
    assert exit_code == EXIT_OK
    out = capsys.readouterr().out
    assert "removed: True" in out
    assert "forced: True" in out
    # the operator's own --force was needed, so worktree removal passes it
    assert vcs.remove_worktree_calls == [(repo_root, home, True)]
    assert vcs.delete_branch_calls == [(repo_root, "loop/acme", True)]


def test_teardown_unmerged_with_force_removes_and_reports_forced(repo_root, tmp_path, capsys):
    home = tmp_path / "loop-homes" / "acme"
    vcs = _provisioned_teardown_vcs(repo_root, home, "acme")
    vcs.unmerged_branches.add("loop/acme")
    fs = FakeFs()
    exit_code = run_teardown(_teardown_namespace("acme", force=True), vcs=vcs, fs=fs)
    assert exit_code == EXIT_OK
    out = capsys.readouterr().out
    assert "removed: True" in out
    assert "forced: True" in out
    assert vcs.remove_worktree_calls == [(repo_root, home, True)]
    assert vcs.delete_branch_calls == [(repo_root, "loop/acme", True)]


def test_teardown_force_on_an_already_clean_home_does_not_report_forced(repo_root, tmp_path, capsys):
    """--force is only "used" when a real refusal condition existed --
    passing it redundantly to an already-safe home is a no-op flag."""
    home = tmp_path / "loop-homes" / "acme"
    vcs = _provisioned_teardown_vcs(repo_root, home, "acme")
    fs = FakeFs()
    exit_code = run_teardown(_teardown_namespace("acme", force=True), vcs=vcs, fs=fs)
    assert exit_code == EXIT_OK
    out = capsys.readouterr().out
    assert "removed: True" in out
    assert "forced:" not in out
    assert vcs.remove_worktree_calls == [(repo_root, home, False)]


# --- partial reconciliation: branch present, worktree already gone ----------


def test_teardown_branch_only_no_worktree_deletes_just_the_branch(repo_root, tmp_path, capsys):
    """A worktree removed by hand (outside marshal), branch left behind --
    teardown reconciles by deleting just the orphaned branch."""
    vcs = FakeVcs(repo_root=repo_root)
    vcs.branches.add("loop/acme")  # branch exists, but no worktree entry
    fs = FakeFs()
    exit_code = run_teardown(_teardown_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code == EXIT_OK
    out = capsys.readouterr().out
    assert "removed: True" in out
    assert vcs.remove_worktree_calls == []
    assert vcs.delete_branch_calls == [(repo_root, "loop/acme", True)]
    assert "has_uncommitted_changes" not in vcs.calls


# --- malformed slug: MRS-TEARDOWN-001, no I/O at all -------------------------


@pytest.mark.parametrize("bad_slug", ["", "../evil", "a/b", ".", "..", "has space", "a\\b"])
def test_teardown_malformed_slug_reports_finding_with_zero_io(repo_root, bad_slug, capsys):
    vcs = FakeVcs(repo_root=repo_root)
    fs = FakeFs()
    exit_code = run_teardown(_teardown_namespace(bad_slug), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-TEARDOWN-001" in out
    assert vcs.calls == []
    assert fs.calls == []


@pytest.mark.parametrize("bad_slug", ["x.lock", ".foo", "foo.", "a..b"])
def test_teardown_git_ref_invalid_slug_shapes_report_mrs_teardown_001(repo_root, bad_slug, capsys):
    vcs = FakeVcs(repo_root=repo_root)
    fs = FakeFs()
    exit_code = run_teardown(_teardown_namespace(bad_slug), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-TEARDOWN-001" in out
    assert "branch" in out
    assert vcs.calls == []
    assert fs.calls == []


# --- git operation failures land in the envelope as MRS-TEARDOWN-002 --------


def test_teardown_repo_root_resolution_failure_reports_mrs_teardown_002(repo_root, capsys):
    vcs = FakeVcs(repo_root=repo_root)
    vcs.fail_repo_common_root = VcsCommandError("not a git repo")
    fs = FakeFs()
    exit_code = run_teardown(_teardown_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-TEARDOWN-002" in out


def test_teardown_worktree_path_for_branch_failure_reports_mrs_teardown_002(repo_root, capsys):
    vcs = FakeVcs(repo_root=repo_root)
    vcs.fail_worktree_path_for_branch = VcsCommandError("git worktree list failed")
    fs = FakeFs()
    exit_code = run_teardown(_teardown_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-TEARDOWN-002" in out


def test_teardown_branch_exists_failure_reports_mrs_teardown_002(repo_root, capsys):
    from pyforge.marshal.adapters.vcs_git import VcsCommandError as _VcsCommandError

    class _BranchExistsFailingVcs(FakeVcs):
        def branch_exists(self, repo_root, branch):
            self.calls.append("branch_exists")
            raise _VcsCommandError("held lock")

    vcs = _BranchExistsFailingVcs(repo_root=repo_root)
    fs = FakeFs()
    exit_code = run_teardown(_teardown_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-TEARDOWN-002" in out


def test_teardown_has_uncommitted_changes_failure_reports_mrs_teardown_002(repo_root, tmp_path, capsys):
    home = tmp_path / "loop-homes" / "acme"
    vcs = _provisioned_teardown_vcs(repo_root, home, "acme")
    vcs.fail_has_uncommitted_changes = VcsCommandError("git status failed")
    fs = FakeFs(project_dirs={home})
    exit_code = run_teardown(_teardown_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-TEARDOWN-002" in out
    assert vcs.remove_worktree_calls == []


def test_teardown_is_branch_merged_failure_reports_mrs_teardown_002(repo_root, tmp_path, capsys):
    home = tmp_path / "loop-homes" / "acme"
    vcs = _provisioned_teardown_vcs(repo_root, home, "acme")
    vcs.fail_is_branch_merged = VcsCommandError("cannot build virtual commit")
    fs = FakeFs()
    exit_code = run_teardown(_teardown_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-TEARDOWN-002" in out
    assert vcs.remove_worktree_calls == []


def test_teardown_remove_worktree_failure_reports_mrs_teardown_002(repo_root, tmp_path, capsys):
    home = tmp_path / "loop-homes" / "acme"
    vcs = _provisioned_teardown_vcs(repo_root, home, "acme")
    vcs.fail_remove_worktree = VcsCommandError("worktree remove failed")
    fs = FakeFs()
    exit_code = run_teardown(_teardown_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-TEARDOWN-002" in out
    # branch deletion never attempted once the worktree removal failed
    assert vcs.delete_branch_calls == []


def test_teardown_delete_branch_failure_reports_mrs_teardown_002(repo_root, tmp_path, capsys):
    home = tmp_path / "loop-homes" / "acme"
    vcs = _provisioned_teardown_vcs(repo_root, home, "acme")
    vcs.fail_delete_branch = VcsCommandError("branch delete failed")
    fs = FakeFs()
    exit_code = run_teardown(_teardown_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-TEARDOWN-002" in out
    # the worktree WAS already removed before the branch delete failed --
    # the message says so (review finding: it previously relayed only the
    # raw git stderr, leaving the operator to infer recovery state).
    assert "worktree was already removed" in out
    assert vcs.remove_worktree_calls == [(repo_root, home, False)]


def test_teardown_remove_worktree_uses_the_git_registered_path_not_the_computed_home(repo_root, tmp_path, capsys):
    """Review finding: git's OWN registered location can disagree with the
    merely COMPUTED ``home`` (e.g. ``BMAD_LOOP_HOME_ROOT`` changed since
    provisioning) -- removal must target git's truth, mirroring
    ``run_init``'s own precedent and what the dirty-check already does."""
    registered_path = tmp_path / "elsewhere" / "acme-moved"
    vcs = _provisioned_teardown_vcs(repo_root, registered_path, "acme")
    fs = FakeFs()
    exit_code = run_teardown(_teardown_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code == EXIT_OK
    assert vcs.remove_worktree_calls == [(repo_root, registered_path, False)]


def test_teardown_worktree_directory_missing_skips_dirty_check_and_removes(repo_root, tmp_path, capsys):
    """git still registers the worktree, but its directory was deleted by
    hand (mirrors run_init's/run_homes's own stale/prunable guard). Review
    finding: this previously called ``has_uncommitted_changes`` against the
    missing path, which raises rather than answering, permanently blocking
    teardown -- even with ``--force`` -- since the raise happens before the
    refusal/force branch is ever reached."""
    home = tmp_path / "loop-homes" / "acme"
    vcs = _provisioned_teardown_vcs(repo_root, home, "acme")
    fs = FakeFs()  # home NOT registered as a dir -- "missing on disk"
    exit_code = run_teardown(_teardown_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code == EXIT_OK
    assert "has_uncommitted_changes" not in vcs.calls
    assert vcs.remove_worktree_calls == [(repo_root, home, False)]


def test_teardown_leftover_directory_with_nothing_registered_is_not_already_removed(repo_root, tmp_path, capsys):
    """Review finding: a prior partial/failed removal (or manual git
    surgery) can deregister a worktree while leaving real, possibly
    uncommitted files behind -- this repo's own history has hit exactly
    that failure mode. Trusting git's registry alone would silently claim
    full cleanup; teardown must check for a leftover directory instead."""
    home = tmp_path / "loop-homes" / "acme"
    vcs = FakeVcs(repo_root=repo_root)  # nothing registered with git
    fs = FakeFs(project_dirs={home})  # but real files remain on disk
    exit_code = run_teardown(_teardown_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-TEARDOWN-002" in out
    assert "already_removed" not in out
    assert "still exists on disk" in out


def test_teardown_leftover_plain_file_with_nothing_registered_is_not_already_removed(repo_root, tmp_path, capsys):
    """Follow-up review finding: the leftover guard probed ``fs.is_dir``,
    so a leftover regular FILE at the home path slipped through as
    ``already_removed: True`` -- the same silently-claimed-cleanup defect
    the guard exists to prevent, one file-type away. It probes
    ``fs.exists`` now."""
    home = tmp_path / "loop-homes" / "acme"
    vcs = FakeVcs(repo_root=repo_root)  # nothing registered with git
    fs = FakeFs()
    fs.files.add(home)  # a plain file occupies the home path
    exit_code = run_teardown(_teardown_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-TEARDOWN-002" in out
    assert "already_removed" not in out
    assert "still exists on disk" in out


def test_teardown_branch_only_with_leftover_on_disk_refuses_instead_of_deleting_the_branch(repo_root, tmp_path, capsys):
    """Follow-up review finding: the leftover-on-disk guard ran only in
    the NOTHING-registered arm -- in the branch-only state (a prior
    partial removal deregistered the worktree but left real files AND the
    branch behind), teardown deleted the branch and reported
    ``removed: True`` while the unverified leftover sat there. The guard
    now covers every worktree-deregistered state."""
    home = tmp_path / "loop-homes" / "acme"
    vcs = FakeVcs(repo_root=repo_root)
    vcs.branches.add("loop/acme")  # branch survives, worktree deregistered
    fs = FakeFs(project_dirs={home})  # but real files remain on disk
    exit_code = run_teardown(_teardown_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-TEARDOWN-002" in out
    assert "still exists on disk" in out
    assert "removed: True" not in out
    assert vcs.delete_branch_calls == []


def test_teardown_dirty_probe_error_with_force_is_absorbed_and_removal_proceeds(repo_root, tmp_path, capsys):
    """Follow-up review finding: a ``VcsCommandError`` from the dirty
    probe previously returned MRS-TEARDOWN-002 BEFORE the ``--force``
    branch was ever reached, so ``--force`` could not carry past a
    damaged-but-present worktree (e.g. a corrupt ``.git`` gitdir pointer)
    -- the exact states teardown is most needed for, and the same
    dead-end class the missing-directory guard already removed. Under
    ``--force`` the probe's answer cannot change the outcome, so its
    failure becomes one more named forced-past reason. WITHOUT --force
    the error still blocks as 002 (covered by
    ``test_teardown_has_uncommitted_changes_failure_reports_mrs_teardown_002``)."""
    home = tmp_path / "loop-homes" / "acme"
    vcs = _provisioned_teardown_vcs(repo_root, home, "acme")
    vcs.fail_has_uncommitted_changes = VcsCommandError("corrupt gitdir pointer")
    fs = FakeFs(project_dirs={home})
    exit_code = run_teardown(_teardown_namespace("acme", force=True), vcs=vcs, fs=fs)
    assert exit_code == EXIT_OK
    out = capsys.readouterr().out
    assert "removed: True" in out
    assert "forced: True" in out
    assert vcs.remove_worktree_calls == [(repo_root, home, True)]
    assert vcs.delete_branch_calls == [(repo_root, "loop/acme", True)]


def test_teardown_merged_probe_error_with_force_is_absorbed_and_removal_proceeds(repo_root, tmp_path, capsys):
    """Same follow-up finding as the dirty-probe variant above, for the
    merged check: e.g. ``refs/heads/main`` unresolvable makes
    ``is_branch_merged`` raise, which previously dead-ended ``--force``
    with MRS-TEARDOWN-002."""
    home = tmp_path / "loop-homes" / "acme"
    vcs = _provisioned_teardown_vcs(repo_root, home, "acme")
    vcs.fail_is_branch_merged = VcsCommandError("cannot resolve refs/heads/main")
    fs = FakeFs()
    exit_code = run_teardown(_teardown_namespace("acme", force=True), vcs=vcs, fs=fs)
    assert exit_code == EXIT_OK
    out = capsys.readouterr().out
    assert "removed: True" in out
    assert "forced: True" in out
    assert vcs.remove_worktree_calls == [(repo_root, home, True)]
    assert vcs.delete_branch_calls == [(repo_root, "loop/acme", True)]


def test_teardown_refusal_message_names_the_git_registered_path(repo_root, tmp_path, capsys):
    """Follow-up review finding: the MRS-TEARDOWN-003 headline named the
    merely COMPUTED ``home`` even though the dirty check and the removal
    both operate on git's REGISTERED path -- in the moved-home case the
    finding told the operator to inspect a directory that is not the one
    being checked or removed."""
    registered_path = tmp_path / "elsewhere" / "acme-moved"
    vcs = _provisioned_teardown_vcs(repo_root, registered_path, "acme")
    vcs.dirty_worktrees.add(registered_path)
    fs = FakeFs(project_dirs={registered_path})
    exit_code = run_teardown(_teardown_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-TEARDOWN-003" in out
    assert str(registered_path) in out


def _patch_unreachable_promotions(monkeypatch, keys: tuple[str, ...]) -> None:
    """Story 4.2: ``_unreachable_promotions`` now delegates to
    ``deploy.unreachable_promotions_for_slug`` and takes ``project_slug``/
    ``vcs``/``fs`` too -- this fixture patches the SAME stub every one of
    these tests already did, just matching the grown signature."""
    monkeypatch.setattr(
        "pyforge.marshal.cli.init._unreachable_promotions",
        lambda repo_root, branch, project_slug, *, vcs, fs: keys,
    )


def test_teardown_ad29_unreachable_promotion_blocks_without_force(repo_root, tmp_path, capsys, monkeypatch):
    """The AD-29 promotion-reachability check is real as of Story 4.2 --
    covered here by monkeypatching ``_unreachable_promotions`` itself
    (proving the refusal-message wiring, independent of
    ``deploy.unreachable_promotions_for_slug``'s own unit tests)."""
    home = tmp_path / "loop-homes" / "acme"
    vcs = _provisioned_teardown_vcs(repo_root, home, "acme")
    fs = FakeFs(project_dirs={home})
    _patch_unreachable_promotions(monkeypatch, ("1.2", "1.3"))

    exit_code = run_teardown(_teardown_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-TEARDOWN-003" in out
    assert "1.2" in out and "1.3" in out
    assert vcs.remove_worktree_calls == []

    # --force ALONE is no longer sufficient (Story 4.2's own Never bullet):
    # no --abandon means the refusal still holds, now WITH a distinct
    # MRS-TEARDOWN-004 naming exactly what --abandon must list.
    exit_code = run_teardown(_teardown_namespace("acme", force=True), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-TEARDOWN-003" in out
    assert "MRS-TEARDOWN-004" in out
    assert vcs.remove_worktree_calls == []

    # --force --abandon naming a DIFFERENT key than the real unreachable
    # set is refused too -- no vacuous/partial abandonment.
    exit_code = run_teardown(_teardown_namespace("acme", force=True, abandon=["1.2"]), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-TEARDOWN-004" in out
    assert vcs.remove_worktree_calls == []

    # --force --abandon naming EXACTLY the unreachable set proceeds, and
    # journals one abandonment entry per key.
    exit_code = run_teardown(_teardown_namespace("acme", force=True, abandon=["1.2", "1.3"]), vcs=vcs, fs=fs)
    assert exit_code == EXIT_OK
    assert vcs.remove_worktree_calls == [(repo_root, home, True)]
    assert len(fs.appended_lines) == 2
    payloads = [json.loads(line) for _, line, _ in fs.appended_lines]
    assert {p["payload"]["story_key"] for p in payloads} == {"1.2", "1.3"}
    assert all(p["kind"] == "promotion-abandoned" for p in payloads)
    assert all(p["phase"] == "observation" for p in payloads)
    # P6 (code review, 2026-08-06, Edge Case Hunter): AD-27's own durability
    # guarantee for an operator-attributed widening -- fsync=True, not
    # the False this entry used to be written with.
    assert all(fsync is True for _, _, fsync in fs.appended_lines)


def test_teardown_ad29_unreachable_message_does_not_imply_branch_causation(repo_root, tmp_path, capsys, monkeypatch):
    """P2 (HIGH, Blind Hunter, code review 2026-08-06): the check is
    project-slug-wide, not scoped to the branch being torn down -- the
    refusal message must not imply a causal link between `branch` and the
    named keys that doesn't exist."""
    home = tmp_path / "loop-homes" / "acme"
    vcs = _provisioned_teardown_vcs(repo_root, home, "acme")
    fs = FakeFs(project_dirs={home})
    _patch_unreachable_promotions(monkeypatch, ("1.2", "1.3"))

    exit_code = run_teardown(_teardown_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "not necessarily originating from this branch" in out
    assert "2 unreachable" in out


def test_teardown_ad29_undetermined_reachability_blocks_even_with_plain_force(repo_root, tmp_path, capsys, monkeypatch):
    """P1 (CRITICAL, code review 2026-08-06, both reviewers' independent
    top finding): when the AD-29 reachability check itself could not run
    (``_unreachable_promotions`` returns ``None``, mirroring
    ``deploy.unreachable_promotions_for_slug``'s own local-main-unreadable
    degrade), teardown must refuse -- even with plain ``--force`` and no
    ``--abandon`` at all -- and the refusal must be visible as a registered
    ``MRS-TEARDOWN-005`` finding in the envelope, never a silent
    pass-through."""
    home = tmp_path / "loop-homes" / "acme"
    vcs = _provisioned_teardown_vcs(repo_root, home, "acme")
    fs = FakeFs(project_dirs={home})
    _patch_unreachable_promotions(monkeypatch, None)

    # No --force at all: ordinary refusal.
    exit_code = run_teardown(_teardown_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-TEARDOWN-003" in out
    assert "MRS-TEARDOWN-005" in out
    assert "could not be determined" in out
    assert vcs.remove_worktree_calls == []

    # --force ALONE (no --abandon) must NOT proceed -- this is the exact
    # silent-pass-through both reviewers flagged as the top finding.
    exit_code = run_teardown(_teardown_namespace("acme", force=True), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-TEARDOWN-005" in out
    assert vcs.remove_worktree_calls == []

    # --force together with a REAL story key (not the sentinel) still
    # refuses -- a guess must never satisfy this gate.
    exit_code = run_teardown(_teardown_namespace("acme", force=True, abandon=["1.2"]), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    assert vcs.remove_worktree_calls == []

    # --force together with the literal UNDETERMINED sentinel proceeds, and
    # journals one abandonment entry recording it.
    exit_code = run_teardown(_teardown_namespace("acme", force=True, abandon=["UNDETERMINED"]), vcs=vcs, fs=fs)
    assert exit_code == EXIT_OK
    assert vcs.remove_worktree_calls == [(repo_root, home, True)]
    assert len(fs.appended_lines) == 1
    payload = json.loads(fs.appended_lines[0][1])
    assert payload["payload"]["story_key"] == "UNDETERMINED"
    assert fs.appended_lines[0][2] is True  # fsync=True, P6


def test_teardown_deleted_cwd_reports_mrs_teardown_002(repo_root, capsys, monkeypatch):
    def _cwd_gone(cls):
        raise FileNotFoundError("current working directory was deleted")

    monkeypatch.setattr("pathlib.Path.cwd", classmethod(_cwd_gone))
    vcs = FakeVcs(repo_root=repo_root)
    fs = FakeFs()
    exit_code = run_teardown(_teardown_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-TEARDOWN-002" in out
    assert "working directory" in out
    assert vcs.calls == []


def test_teardown_unresolvable_home_reports_mrs_teardown_002(repo_root, capsys, monkeypatch):
    monkeypatch.delenv("BMAD_LOOP_HOME_ROOT")

    def _no_home(cls):
        raise RuntimeError("could not determine a home directory")

    monkeypatch.setattr("pathlib.Path.home", classmethod(_no_home))
    vcs = FakeVcs(repo_root=repo_root)
    fs = FakeFs()
    exit_code = run_teardown(_teardown_namespace("acme"), vcs=vcs, fs=fs)
    assert exit_code != EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-TEARDOWN-002" in out
    assert "loop-home root" in out


# --- verdict classification of the three new codes ---------------------------


# --- Story 82.8 (DW-1-8-5): worktrees registered INSIDE the home ------------
#
# bmad-loop registers each run's story worktrees under the home
# (`<home>/.bmad-loop/runs/<run>/worktrees/<story>`), in gitignored paths the
# home's own dirty probe cannot see. Removing the home deletes them
# recursively. Teardown lists them, refuses on a dirty one (naming it), lets a
# clean one pass, and prunes the registrations removal orphans.


def _nested_home(repo_root: Path, tmp_path: Path, *, dirty: tuple[str, ...] = (), clean: tuple[str, ...] = ()):
    """A provisioned `loop/acme` home carrying one registered nested worktree
    per name in ``dirty``/``clean``; returns ``(vcs, fs, home, nested_paths)``
    with every nested directory present on disk."""
    home = tmp_path / "loop-homes" / "acme"
    vcs = _provisioned_teardown_vcs(repo_root, home, "acme")
    nested: dict[str, Path] = {}
    for name in (*dirty, *clean):
        path = home / ".bmad-loop" / "runs" / "20260930-120000-abcd" / "worktrees" / name
        nested[name] = path
        vcs.extra_worktree_entries.append(WorktreeEntry(path=path, branch=f"bmad-loop/{name}"))
    vcs.dirty_worktrees.update(nested[name] for name in dirty)
    fs = FakeFs(project_dirs={home, *nested.values()})
    return vcs, fs, home, nested


def _run_teardown_json(vcs: FakeVcs, fs: FakeFs, **kwargs) -> tuple[int, dict]:
    import io
    import sys

    captured = io.StringIO()
    old_stdout = sys.stdout
    sys.stdout = captured
    try:
        exit_code = run_teardown(_teardown_namespace("acme", fmt="json", **kwargs), vcs=vcs, fs=fs)
    finally:
        sys.stdout = old_stdout
    return exit_code, json.loads(captured.getvalue())


def test_teardown_dirty_nested_worktree_without_force_refuses_names_it_and_removes_nothing(repo_root, tmp_path):
    vcs, fs, home, nested = _nested_home(repo_root, tmp_path, dirty=("2-1-story",), clean=("2-2-story",))

    exit_code, payload = _run_teardown_json(vcs, fs)

    assert exit_code != EXIT_OK
    assert [f["code"] for f in payload["findings"]] == ["MRS-TEARDOWN-003"]
    message = payload["findings"][0]["message"]
    assert str(nested["2-1-story"]) in message
    assert "uncommitted changes" in message
    assert "--force" in message
    # The clean sibling is not named: only work that would be lost is.
    assert str(nested["2-2-story"]) not in message
    assert vcs.remove_worktree_calls == []
    assert vcs.delete_branch_calls == []
    assert vcs.prune_worktrees_calls == []
    assert "removed" not in payload["data"]


def test_teardown_names_every_dirty_nested_worktree_after_the_homes_own_dirt(repo_root, tmp_path):
    """One finding, every reason, existing reasons in their old relative order:
    the home's own dirt, then each nested one, then the unmerged branch."""
    vcs, fs, home, nested = _nested_home(repo_root, tmp_path, dirty=("2-1-story", "2-2-story"))
    vcs.dirty_worktrees.add(home)
    vcs.unmerged_branches.add("loop/acme")

    _exit, payload = _run_teardown_json(vcs, fs)

    message = payload["findings"][0]["message"]
    positions = [
        message.index(f"{home} has uncommitted changes"),
        message.index(str(nested["2-1-story"])),
        message.index(str(nested["2-2-story"])),
        message.index("not yet safely captured on main"),
    ]
    assert positions == sorted(positions)
    assert len(payload["findings"]) == 1


def test_teardown_force_carries_past_a_dirty_nested_worktree_then_prunes(repo_root, tmp_path):
    vcs, fs, home, nested = _nested_home(repo_root, tmp_path, dirty=("2-1-story",))

    exit_code, payload = _run_teardown_json(vcs, fs, force=True)

    assert exit_code == EXIT_OK
    assert payload["data"]["removed"] is True
    assert payload["data"]["forced"] is True
    assert vcs.remove_worktree_calls == [(repo_root, home, True)]
    assert vcs.prune_worktrees_calls == [repo_root]
    assert vcs.orphaned_worktree_entries == []


def test_teardown_clean_nested_worktrees_block_nothing_and_are_pruned_after_removal(repo_root, tmp_path):
    vcs, fs, home, nested = _nested_home(repo_root, tmp_path, clean=("2-1-story", "2-2-story"))

    exit_code, payload = _run_teardown_json(vcs, fs)

    assert exit_code == EXIT_OK
    assert payload["findings"] == []
    assert payload["data"]["removed"] is True
    assert "forced" not in payload["data"]
    # A clean nested worktree needs no --force and no refusal ...
    assert vcs.remove_worktree_calls == [(repo_root, home, False)]
    assert vcs.delete_branch_calls == [(repo_root, "loop/acme", True)]
    # ... but its registration is orphaned by the removal, so it is pruned, after it.
    assert vcs.prune_worktrees_calls == [repo_root]
    assert vcs.calls.index("remove_worktree") < vcs.calls.index("prune_worktrees") < vcs.calls.index("delete_branch")
    assert [entry for entry in vcs.list_worktrees(repo_root) if home in entry.path.parents] == []


def test_teardown_without_nested_worktrees_never_prunes(repo_root, tmp_path):
    home = tmp_path / "loop-homes" / "acme"
    vcs = _provisioned_teardown_vcs(repo_root, home, "acme")

    exit_code, _payload = _run_teardown_json(vcs, FakeFs())

    assert exit_code == EXIT_OK
    assert vcs.prune_worktrees_calls == []
    assert "prune_worktrees" not in vcs.calls


def test_teardown_nested_means_below_the_home_by_path_component(repo_root, tmp_path):
    """`<root>/acme-extra` shares a string prefix with `<root>/acme` and is not
    nested under it; neither is a dirty worktree registered elsewhere."""
    vcs, fs, home, _nested = _nested_home(repo_root, tmp_path)
    sibling = home.with_name("acme-extra")
    elsewhere = tmp_path / "elsewhere" / "wt"
    vcs.extra_worktree_entries.extend(
        [WorktreeEntry(path=sibling, branch="loop/acme-extra"), WorktreeEntry(path=elsewhere, branch="x")]
    )
    vcs.dirty_worktrees.update({sibling, elsewhere})
    fs.dirs.update({sibling, elsewhere})

    exit_code, payload = _run_teardown_json(vcs, fs)

    assert exit_code == EXIT_OK
    assert payload["findings"] == []
    assert vcs.prune_worktrees_calls == []


def test_teardown_nested_worktree_gone_from_disk_has_nothing_to_lose(repo_root, tmp_path):
    """A registration whose directory is already gone is not probed (git cannot
    answer for a missing path) and blocks nothing; its stale entry is pruned."""
    vcs, fs, home, nested = _nested_home(repo_root, tmp_path, dirty=("2-1-story",))
    fs.dirs.discard(nested["2-1-story"])

    exit_code, payload = _run_teardown_json(vcs, fs)

    assert exit_code == EXIT_OK
    assert payload["findings"] == []
    assert vcs.prune_worktrees_calls == [repo_root]


def test_teardown_nested_probe_failure_blocks_only_an_unforced_teardown(repo_root, tmp_path):
    vcs, fs, home, nested = _nested_home(repo_root, tmp_path, clean=("2-1-story",))
    vcs.fail_has_uncommitted_changes_paths.add(nested["2-1-story"])

    exit_code, payload = _run_teardown_json(vcs, fs)

    assert exit_code != EXIT_OK
    assert [f["code"] for f in payload["findings"]] == ["MRS-TEARDOWN-002"]
    assert str(nested["2-1-story"]) in payload["findings"][0]["message"]
    assert vcs.remove_worktree_calls == []

    exit_code, payload = _run_teardown_json(vcs, fs, force=True)

    assert exit_code == EXIT_OK
    assert payload["data"]["forced"] is True
    assert vcs.remove_worktree_calls == [(repo_root, home, True)]
    assert vcs.prune_worktrees_calls == [repo_root]


def test_teardown_nested_listing_failure_blocks_only_an_unforced_teardown(repo_root, tmp_path):
    vcs, fs, home, _nested = _nested_home(repo_root, tmp_path, clean=("2-1-story",))
    vcs.fail_list_worktrees = VcsCommandError("git worktree list failed")

    exit_code, payload = _run_teardown_json(vcs, fs)

    assert exit_code != EXIT_OK
    assert [f["code"] for f in payload["findings"]] == ["MRS-TEARDOWN-002"]
    assert vcs.remove_worktree_calls == []

    exit_code, payload = _run_teardown_json(vcs, fs, force=True)

    assert exit_code == EXIT_OK
    assert payload["data"]["forced"] is True
    # Unknown nested state: pruning stale registrations afterwards is harmless and safe.
    assert vcs.prune_worktrees_calls == [repo_root]


def test_teardown_prune_failure_after_removal_reports_mrs_teardown_002(repo_root, tmp_path):
    vcs, fs, home, _nested = _nested_home(repo_root, tmp_path, clean=("2-1-story",))
    vcs.fail_prune_worktrees = VcsCommandError("git worktree prune failed")

    exit_code, payload = _run_teardown_json(vcs, fs)

    assert exit_code != EXIT_OK
    assert [f["code"] for f in payload["findings"]] == ["MRS-TEARDOWN-002"]
    assert "already removed" in payload["findings"][0]["message"]
    assert "git worktree prune failed" in payload["findings"][0]["message"]
    assert vcs.remove_worktree_calls == [(repo_root, home, False)]
    # A bare re-run still reconciles the branch (the existing branch-only path).
    assert vcs.delete_branch_calls == []


def test_teardown_finding_codes_classify_as_documented():
    from pyforge.marshal.core.model import Verdict
    from pyforge.marshal.core.verdict import classify

    assert classify("MRS-TEARDOWN-001") == Verdict.UNEVALUABLE
    assert classify("MRS-TEARDOWN-002") == Verdict.ERROR
    assert classify("MRS-TEARDOWN-003") == Verdict.ERROR
    assert classify("MRS-TEARDOWN-004") == Verdict.ERROR
    assert classify("MRS-TEARDOWN-005") == Verdict.ERROR
    assert classify("MRS-TEARDOWN-006") == Verdict.ERROR
    assert classify("MRS-TEARDOWN-007") == Verdict.ERROR
