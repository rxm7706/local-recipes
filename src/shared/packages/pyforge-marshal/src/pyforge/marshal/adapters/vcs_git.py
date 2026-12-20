"""``GitVcs`` -- the sole implementation of ``ports.VcsPort`` (Story 1.4,
AD-4/AD-11): every ``git`` invocation this package makes lives here, via the
stdlib ``subprocess`` module. Directly ports ``scripts/bmad-loop-worktree``'s
git calls (that script's own docstring/comments carry the hard-won
rationale -- see this module's own docstrings for the specific mapping).

No new runtime dependency: ``git`` is invoked as an external process exactly
like the reference script does, never via a Python git library.

Story 4.12 (a landing leaves the loop home current with ``main``, FR-173)
adds ``fetch`` (``git fetch <remote> <ref>``, a network read) and
``fast_forward`` (``git merge --ff-only <ref>``, tree-mutating) --
``cli/land.py``'s own post-merge resync primitives, keeping a loop home's
station branch current with the base branch after a wave lands.

Story 1.6 adds ``list_worktrees`` (FR-8's full-enumeration primitive), which
shares ``worktree_path_for_branch``'s own ``git worktree list --porcelain``
block parser (``_iter_worktree_blocks``) rather than duplicating it -- the
two methods differ only in whether they stop at the first matching block or
return every block.

Story 1.8 (``marshal teardown``, NFR-6/AD-29) adds four more methods:
``has_uncommitted_changes`` (``git status --porcelain``),
``is_branch_merged`` (ancestry first, then a ``commit-tree``+``git cherry``
patch-CONTENT fallback -- see that method's own docstring for the full
rationale, live-verified during planning against a throwaway repo
reproducing this repo's own squash-merge convention), and the two writes
``remove_worktree``/``delete_branch``. ``is_branch_merged``'s internal
``commit-tree`` call pins its own ``user.name``/``user.email`` and disables
``commit.gpgsign`` via ``-c`` flags (never the operator's global git
config). Story 87.10 routes that object through a temporary
``GIT_OBJECT_DIRECTORY`` (alternates to the repo store) so ``git
count-objects`` on the repository itself is unchanged; the object is never
referenced by any ref and is removed with the temp directory when the call
returns.

Story 4.1 (story-spec promotion, AD-13/AD-24/AD-29/AD-33) adds
``commit_subjects`` (``git log <ref> --format=%s``, read-only) and
``commit_paths`` (the one real, PERSISTENT write this module adds since
``push``: one staging decision per named path via ``_git_add_named_path``
(``git add -u -- <path>`` when the index already tracks it, else ``git add
-- <path>`` -- Story 88.1), then ``git commit -m <message> -- <path> ...``,
unlike ``is_branch_merged``'s own throwaway ``commit-tree`` object -- this
commit is meant to survive, so it uses the operator's own git identity/signing
config, never a pinned fake one).
Story 4.3 (review-cap landing, FR-27/AD-24) adds ``merge_base``
(``git merge-base a b``, read-only), ``resolve_ref`` (``git rev-parse
--verify refs/heads/<ref>``, read-only), and ``merge_branch`` --
``cli/deploy.py``'s (``marshal deploy land-story``) own primitives. See
``ports/vcs.py``'s own docstring for the full rationale.

Code review (2026-08-06, P1, Blind Hunter + Edge Case Hunter, both
independently) redesigned ``merge_branch``: the ORIGINAL implementation ran
``git checkout into`` directly against ``repo_root`` -- this project's ONE
shared, currently-active working directory, not an isolated worktree, with
no dirty-tree precondition and no restoration of whatever was checked out
before. A ``land-story`` invocation could silently switch the operator's own
currently-checked-out branch, lose uncommitted context, or race with
concurrent work in that same checkout. ``merge_branch`` now NEVER checks out
or otherwise mutates ``repo_root``'s own active working tree: it performs
the merge in a throwaway DETACHED worktree instead (``git worktree add
--detach``), then advances the real ``into`` branch ref via a three-arg
``git update-ref refs/heads/<into> <new> <old>`` compare-and-swap -- which
also closes the P4 TOCTOU gap a blind ref update would leave (``into``
moving between when this method reads its tip and when it advances it) --
and finally removes the temp worktree in a ``finally`` block, on every exit
path, conflict or CAS failure included."""

from __future__ import annotations

import logging
import os
import re
import shutil
import subprocess
import tempfile
from collections.abc import Callable, Iterable, Iterator, Mapping
from contextlib import contextmanager
from pathlib import Path

from pyforge.core import planning_store
from pyforge.core.errors import PyforgeError
from pyforge.core.process import PosixProcess, ProcessError, ProcessResult
from pyforge.core.roster import STATIONS

from ..core.egress import Redacted
from ..core.refs import ORIGIN_MAIN, local_branch_ref, remote_tracking_ref
from ..ports.commit import VcsRef
from ..ports.vcs import WorktreeEntry

_LOGGER = logging.getLogger(__name__)
_COMMIT_PATHS_ONTO_REMOTE_TIP_MAX_ATTEMPTS = 3


def _publish_rejection_is_non_fast_forward(exc: VcsCommandError) -> bool:
    """True when a publish failed because ``origin/main`` moved after fetch (Story 86.4, CAP-277)."""
    message = str(exc).lower()
    return "non-fast-forward" in message or "not a descendant" in message


class VcsCommandError(PyforgeError, Exception):
    """Story 14.3, SPEC-pyforge-core CAP-5: gains ``PyforgeError`` as an
    additional base -- ``Exception`` stays in the MRO.

    Raised when a ``git`` invocation fails: a non-zero exit (locked
    index, a permission error, an ambiguous ref, ``start``/``repo_root`` not
    being inside a git repository, a worktree conflict), a missing ``git``
    executable, or a hung process exceeding its timeout tier
    (``_GIT_TIMEOUT_S`` for queries, ``_GIT_CHECKOUT_TIMEOUT_S`` for the
    tree-populating ``worktree add``). Carries the
    command's stderr (or the underlying exception) in the message; never
    lets a raw ``subprocess.CalledProcessError``, ``FileNotFoundError``, any
    other launch ``OSError`` (EACCES on a non-executable shim, ENOEXEC on a
    corrupt binary), or ``subprocess.TimeoutExpired`` escape this module
    (review finding: ``_run`` previously let all but the first propagate
    raw)."""


# Two tiers, not one flat value (review finding): a quick ref/worktree
# query hanging past 30s is a hung git, but `git worktree add` populates a
# FULL working tree -- on a large repo (this one is a staged-recipes fork)
# a cold-cache checkout can legitimately exceed 30s, and a timeout there
# SIGKILLs git mid-checkout, leaving a registered-but-partial worktree.
_GIT_TIMEOUT_S = 30.0
_GIT_CHECKOUT_TIMEOUT_S = 600.0
# `git push` is a NETWORK call, not a local tree-populating one -- reusing
# `_GIT_CHECKOUT_TIMEOUT_S` (sized for a cold-cache local `worktree add`)
# conflated the two (review finding). A dedicated, larger tier: this
# package's other timeouts are all sub-30s local-process budgets (see
# `_VERSION_TIMEOUT_S`/`_STOP_TIMEOUT_S` in `harness_bmadloop.py`), none of
# which touch a real network round-trip, so there is no existing
# network-call precedent to mirror -- 120s gives a slow/congested push
# plenty of headroom without leaving a hung push indefinitely blocking the
# tick loop's durability watcher.
_GIT_PUSH_TIMEOUT_S = 120.0
#: The full refname of origin/main -- never the short name, which git resolves to a local
#: branch or tag called `origin/main` first (Story 57.1 review 2).
_ORIGIN_MAIN_REF = ORIGIN_MAIN
#: A tree/object id as git prints it: 40 hex (SHA-1) or 64 hex (SHA-256 repositories).
_TREE_OID = re.compile(r"[0-9a-f]{40}|[0-9a-f]{64}")
# `git fetch` is likewise a network round-trip, not a local query -- mirrors
# `_GIT_PUSH_TIMEOUT_S`'s own reasoning exactly (Story 4.12, FR-173).
_GIT_FETCH_TIMEOUT_S = 120.0
# Story 87.10: merge-tree preview worktrees check out a synthetic commit that
# lives only in an ephemeral object directory. The directory outlives
# ``add_worktree_for_tree`` until ``remove_worktree`` drops the home (the
# worktree's HEAD must keep resolving). ``is_branch_merged`` uses a scoped
# context manager instead and deletes its store before returning.
_PREVIEW_EPHEMERAL_OBJECT_DIRS: dict[Path, tuple[Path, Path]] = {}


def _ephemeral_git_object_env_for(repo_root: Path) -> tuple[Mapping[str, str], Path]:
    """Build ``GIT_OBJECT_DIRECTORY`` + alternates env; caller owns ``tmp`` cleanup."""
    tmp = Path(tempfile.mkdtemp(prefix="marshal-ephemeral-git-objects-"))
    ephem_objects = tmp / "objects"
    ephem_objects.mkdir()
    (ephem_objects / "info").mkdir()
    (ephem_objects / "pack").mkdir()
    objects_path = _run(["git", "-C", str(repo_root), "rev-parse", "--git-path", "objects"])
    if objects_path.returncode != 0:
        shutil.rmtree(tmp, ignore_errors=True)
        raise VcsCommandError(f"cannot resolve git objects path for {repo_root}: {objects_path.stderr.strip()}")
    real_objects = (repo_root / objects_path.stdout.strip()).resolve()
    child_env = os.environ.copy()
    child_env["GIT_OBJECT_DIRECTORY"] = str(ephem_objects)
    child_env["GIT_ALTERNATE_OBJECT_DIRECTORIES"] = str(real_objects)
    return child_env, tmp


@contextmanager
def _ephemeral_git_object_env(repo_root: Path) -> Iterator[Mapping[str, str]]:
    """Story 87.10: throwaway ``commit-tree`` objects outside the repo store (deleted on exit)."""
    git_env, tmp = _ephemeral_git_object_env_for(repo_root)
    try:
        yield git_env
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def _repo_objects_info_dir(repo_root: Path) -> Path:
    info_path = _run(["git", "-C", str(repo_root), "rev-parse", "--git-path", "objects/info"])
    if info_path.returncode != 0:
        raise VcsCommandError(f"cannot resolve git objects/info path for {repo_root}: {info_path.stderr.strip()}")
    return (repo_root / info_path.stdout.strip()).resolve()


def _register_preview_alternate(repo_root: Path, ephem_objects: Path) -> Path:
    """Link preview-only objects through ``objects/info/alternates`` (not the primary store)."""
    alternates_file = _repo_objects_info_dir(repo_root) / "alternates"
    alternates_file.parent.mkdir(parents=True, exist_ok=True)
    line = str(ephem_objects.resolve())
    existing = alternates_file.read_text(encoding="utf-8") if alternates_file.exists() else ""
    lines = [entry for entry in existing.splitlines() if entry.strip() and entry.strip() != line]
    lines.append(line)
    alternates_file.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return alternates_file


def _unregister_preview_alternate(alternates_file: Path, ephem_objects: Path) -> None:
    if not alternates_file.is_file():
        return
    line = str(ephem_objects.resolve())
    remaining = [entry for entry in alternates_file.read_text(encoding="utf-8").splitlines() if entry.strip() != line]
    if remaining:
        alternates_file.write_text("\n".join(remaining) + "\n", encoding="utf-8")
    else:
        alternates_file.unlink(missing_ok=True)


def _discard_preview_ephemeral_object_dir(home: Path) -> None:
    entry = _PREVIEW_EPHEMERAL_OBJECT_DIRS.pop(home.resolve(), None)
    if entry is None:
        return
    ephem_tmp, alternates_file = entry
    _unregister_preview_alternate(alternates_file, ephem_tmp / "objects")
    shutil.rmtree(ephem_tmp, ignore_errors=True)


def _run(
    args: list[str],
    *,
    timeout_s: float = _GIT_TIMEOUT_S,
    env: Mapping[str, str] | None = None,
) -> ProcessResult:
    """Story 14.4, SPEC-pyforge-core CAP-6: delegates the actual launch to
    ``pyforge.core.process.PosixProcess().run(...)`` -- ``cwd=Path.cwd()``
    since every ``args`` list already carries its own ``-C <repo_root>``
    (git argument, never relying on the process's own working directory,
    exactly as this module's calls always have). ``PosixProcess.run`` wraps
    every launch failure (missing executable, timeout, other ``OSError``) in
    ONE ``ProcessError``, carrying the original exception as its own
    ``__cause__`` -- re-derives the SAME three ``VcsCommandError`` messages
    this method has always raised (``__cause__`` set to the ORIGINAL stdlib
    exception, not the intermediate ``ProcessError``, so
    ``add_worktree``'s own ``isinstance(exc.__cause__,
    subprocess.TimeoutExpired)`` branch keeps working unchanged -- this
    story's own I/O matrix)."""
    try:
        return PosixProcess().run(args, cwd=Path.cwd(), timeout_s=timeout_s, env=env)
    except ProcessError as exc:
        cause = exc.__cause__
        if isinstance(cause, FileNotFoundError):
            raise VcsCommandError(f"git executable not found: {cause}") from cause
        if isinstance(cause, subprocess.TimeoutExpired):
            raise VcsCommandError(f"git command timed out after {timeout_s}s: {' '.join(args)}") from cause
        # Launching git can fail with more than absence: EACCES on a
        # non-executable shim, ENOEXEC on a corrupt binary, an embedded NUL
        # byte -- all must land in the envelope, not escape raw (review
        # finding, pre-Story-14.4). `cause` is `None` for `PosixProcess`'s own
        # empty-argv guard (it raises with no `from` clause) -- `exc` itself
        # already carries that message, so fall back to it rather than
        # stringifying/chaining from a bare `None` (Story 14.4 review finding).
        raise VcsCommandError(f"cannot launch git: {cause or exc}") from (cause or exc)


#: Marshal Story 139.6 (CAP-277, amended): each station's initiative folder, repo-relative, with its trailing slash --
#: the place a landing's bookkeeping publish writes (the ticket's plan, the initiative's deferred-work ledger). Built
#: from the store's one resolver, never spelled here.
_INITIATIVE_PREFIXES: tuple[str, ...] = tuple(
    f"{planning_store.initiative_dir(Path('.'), station).as_posix()}/" for station in STATIONS
)


#: What the fence admits, as its refusal names it.
_FENCE_PLACE = "paths under a station's initiative folder"


def _is_initiative_path(rel: str) -> bool:
    """Is ``rel`` a normalized repo-relative POSIX path of a file under a station's initiative folder
    (``pyforge.core.planning_store.initiative_dir``)? Normalized: no leading slash, no empty, ``.`` or ``..``
    segment, no backslash, no control character (the hook's skip journal is tab-separated), no ``.git`` segment.
    The guild initiative is no station's and is not admitted. Marshal Story 139.6."""
    if not rel or any(not ch.isprintable() or ch == "\\" for ch in rel):
        return False
    for prefix in _INITIATIVE_PREFIXES:
        if rel.startswith(prefix):
            parts = rel[len(prefix) :].split("/")
            return all(part not in ("", ".", "..") and part.lower() != ".git" for part in parts)
    return False


def _is_planning_artifact_path(rel: str) -> bool:
    """Story 68.1 (CAP-277), moved by marshal Story 139.6: may a landing's bookkeeping publish write ``rel`` under
    the preflight opt-out? Only a path under a station's initiative folder (``_is_initiative_path``): the pre-move
    ``_bmad-output/projects/<slug>/planning-artifacts/`` place retired with the landing's last v6 publish."""
    return _is_initiative_path(rel)


def _preflight_skip_reason_text(new_sha: str, written: frozenset[str], reason: str) -> str:
    """The ``PYFORGE_PREFLIGHT_SKIP_REASON`` a checked bookkeeping publish carries (Story 68.1): the
    full new sha, the sorted written paths and the caller's reason, on one line -- the hook's
    journal writes it as the last tab-separated field, so no tab or newline may survive."""
    text = f"marshal landing publish {new_sha} [{', '.join(sorted(written))}]: {reason}"
    return " ".join("".join(ch if ch.isprintable() else " " for ch in text).split())


def _iter_worktree_blocks(stdout: str) -> Iterator[dict[str, str]]:
    """Parses ``git worktree list --porcelain``'s blank-line-delimited
    blocks of ``key value`` lines into per-worktree dicts. A valueless
    marker line (``detached``, ``bare`` -- no space, so no value) normalizes
    to ``"true"`` rather than being dropped, keeping every porcelain fact a
    block carries available to callers -- today's callers key off the
    ``branch``/``worktree`` lines only (``list_worktrees`` derives
    detached-HEAD purely from the ABSENT ``branch`` line and never reads the
    ``detached`` key -- review finding: an earlier version of this docstring
    overclaimed that it did). Shared by ``worktree_path_for_branch`` (Story
    1.4, the first caller, single-branch lookup) and ``list_worktrees``
    (Story 1.6, the full-enumeration generalization) so this parse lives in
    exactly one place."""
    for block in stdout.split("\n\n"):
        lines: dict[str, str] = {}
        for line in block.splitlines():
            if " " in line:
                key, value = line.split(" ", 1)
                lines[key] = value
            elif line:
                lines[line] = "true"
        if lines:
            yield lines


def _name_status_z_paths(stdout: str) -> set[str]:
    """Story 83.16: the live paths of ``git diff --name-status -z`` output.

    ``-z`` NUL-terminates every field and never quotes a path, so a path carrying a space, a quote, a
    tab, a newline, a backslash or a non-ASCII character arrives literally. A record is its status
    field, then one path -- or, for a rename (``R<score>``) or copy (``C<score>``), the source and then
    the destination, of which only the destination is live. A record cut short refuses rather than
    dropping a path a scope check would then never see."""
    fields = stdout.split("\0")
    paths: set[str] = set()
    index = 0
    while index < len(fields):
        status = fields[index]
        if not status:
            index += 1
            continue
        width = 3 if status[0] in "RC" else 2
        if index + width > len(fields) or not fields[index + width - 1]:
            raise VcsCommandError(f"unparseable 'git diff --name-status -z' record: {status!r} without its path")
        if status[0] in "RC" and width == 3:
            paths.add(fields[index + 1])
        paths.add(fields[index + width - 1])
        index += width
    return paths


def _porcelain_z_records(stdout: str) -> Iterator[tuple[str, str, str | None]]:
    """Story 83.16: ``(status, path, original)`` per record of ``git status --porcelain -z`` (v1) output.

    Each record is ``XY PATH``, NUL-terminated and never quoted -- unlike the line format, which wraps a
    path holding a space or other special byte in C-style quotes (the 2026-10-03 herald 35.1 finalize
    handed that quoted string to ``git add`` and stopped). A rename or copy (``R``/``C`` in either status
    column -- ``R `` staged, `` R`` an intent-to-add rename in the worktree) is followed by one more
    field, its ORIGINAL path, returned as ``original`` (``None`` for every other record). A record that is
    malformed, or a rename or copy cut short of its original, refuses rather than misreading the next."""
    fields = stdout.split("\0")
    index = 0
    while index < len(fields):
        record = fields[index]
        index += 1
        if not record:
            continue
        if len(record) < 4 or record[2] != " ":
            raise VcsCommandError(f"unparseable 'git status --porcelain -z' record: {record!r}")
        status, path = record[:2], record[3:]
        original: str | None = None
        if "R" in status or "C" in status:
            if index >= len(fields) or not fields[index]:
                raise VcsCommandError(
                    f"unparseable 'git status --porcelain -z' record: {record!r} without its original"
                )
            original = fields[index]
            index += 1
        yield status, path, original


def _porcelain_z_paths(stdout: str) -> set[str]:
    """Story 83.16: the live paths of ``git status --porcelain -z`` (v1) output -- a rename or copy keeps only
    its new path, its original is consumed and dropped (``_porcelain_z_records``)."""
    return {path for _status, path, _original in _porcelain_z_records(stdout)}


def _porcelain_z_all_paths(stdout: str) -> set[str]:
    """Story 83.24: every path named by porcelain output -- both sides of a rename or copy."""
    paths: set[str] = set()
    for _status, path, original in _porcelain_z_records(stdout):
        paths.add(path)
        if original is not None:
            paths.add(original)
    return paths


def _commit_status_facts(stdout: str, named: set[str]) -> tuple[frozenset[str], tuple[str, ...]]:
    """Story 83.16 landing review: what ``commit_paths`` must do beyond ``git add`` + ``git commit`` for the
    ``named`` paths, read off ``git status --porcelain -z`` taken before staging.

    * The named paths whose deletion is already staged (``D ``): ``git add -- <path>`` refuses a path in
      neither the index nor the worktree, so they are committed without being re-added.
    * The ORIGINAL path of every rename (``R`` in either column, never a copy -- a copy's source stays) whose
      new path is named and whose original is not: ``changed_files`` reports only a rename's new path, and a
      commit pathspec without the original leaves its deletion uncommitted (staged for ``git mv``, unstaged
      for the intent-to-add form) while the commit itself succeeds. It goes to the commit pathspec only --
      never to ``git add``, which refuses a staged rename's original outright."""
    staged_deletions: set[str] = set()
    sources: dict[str, None] = {}
    for status, path, original in _porcelain_z_records(stdout):
        if path not in named:
            continue
        if status == "D ":
            staged_deletions.add(path)
        if "R" in status and original is not None and original not in named:
            sources[original] = None
        # With status.renames/diff.renames off, ``changed_files`` names BOTH sides of a ``git mv`` (``A new``,
        # ``D old``) while this pinned read sees one ``R new\0old`` record: the named original's deletion is
        # already staged, so ``git add`` must never see it (delta review LOW-1).
        if status[0] == "R" and original is not None and original in named:
            staged_deletions.add(original)
    return frozenset(staged_deletions), tuple(sources)


def _repo_relative(repo_root: Path, path: Path) -> str:
    """``path`` as ``git status`` names it: repo-relative POSIX (an absolute path under ``repo_root`` is
    made relative; any other path is taken as already relative)."""
    if path.is_absolute():
        try:
            return path.relative_to(repo_root).as_posix()
        except ValueError:
            return path.as_posix()
    return path.as_posix()


def _index_tracked_paths(repo_root: Path, repo_relative_paths: Iterable[str]) -> frozenset[str]:
    """Which of the given repo-relative path literals the index already tracks (intent-to-add included)."""
    paths = tuple(repo_relative_paths)
    if not paths:
        return frozenset()
    result = _run(["git", "-C", str(repo_root), "ls-files", "-z", "--", *paths])
    if result.returncode != 0:
        return frozenset()
    return frozenset(entry for entry in result.stdout.split("\0") if entry)


def _git_add_named_path(repo_root: Path, path: Path | str, *, tracked_in_index: frozenset[str]) -> ProcessResult:
    """Stage one named path: ``git add -u --`` when the index tracks it, else ``git add --`` (Story 88.1)."""
    path_for_git = str(path)
    rel = _repo_relative(repo_root, Path(path)) if isinstance(path, Path) else path
    cmd = ["git", "-C", str(repo_root), "add"]
    if rel in tracked_in_index:
        cmd.append("-u")
    cmd.extend(["--", path_for_git])
    return _run(cmd)


def _require_redacted(value: object, name: str) -> Redacted:
    """``value`` as a ``Redacted``, or ``TypeError`` (Story 82.9, AD-34): the
    runtime half of ``CommitPort``'s "no bare ``str`` message" guarantee --
    ``ports/commit.py``'s annotations are the structural half, and
    ``LocalFs.write_redacted_atomic`` the precedent. The TYPE only, never the
    value: a wrongly-typed message is exactly the unredacted text this port
    refuses, and an exception message escapes as a raw traceback."""
    if not isinstance(value, Redacted):
        raise TypeError(f"{name} must be a Redacted instance, got {type(value).__name__}")
    return value


def _require_vcs_ref(value: object, name: str) -> str:
    """``value.value`` for a ``VcsRef``, or ``TypeError`` (type only, never the
    value -- see ``_require_redacted``)."""
    if not isinstance(value, VcsRef):
        raise TypeError(f"{name} must be a VcsRef instance, got {type(value).__name__}")
    return value.value


class GitVcs:
    """``ports.VcsPort``'s and ``ports.commit.CommitPort``'s sole implementation
    (Story 82.9: the commit-writing methods are ``CommitPort``'s, an egress
    port, so commit text arrives as ``Redacted``; one class serves both, as
    ``LocalFs`` serves ``FsPort`` and ``RecordPort``)."""

    def repo_common_root(self, start: Path) -> Path:
        """Mirrors ``scripts/bmad-loop-worktree``'s ``repo_root()``: the
        ``--git-common-dir`` is shared by every linked worktree of one repo
        (it always resolves to the MAIN checkout's ``.git``, regardless of
        which worktree ``start`` sits inside), so its parent is the one
        stable root every loop home provisions against."""
        result = _run(
            [
                "git",
                "-C",
                str(start),
                "rev-parse",
                "--path-format=absolute",
                "--git-common-dir",
            ]
        )
        if result.returncode != 0:
            raise VcsCommandError(f"not inside a git repository: {start} ({result.stderr.strip()})")
        return Path(result.stdout.strip()).parent

    def branch_exists(self, repo_root: Path, branch: str) -> bool:
        """Mirrors the reference script's ``has_branch`` check. Verifies
        against ``refs/heads/<branch>`` explicitly, not a bare ``<branch>``
        (review finding: a bare name lets ``rev-parse`` resolve a same-named
        TAG instead, which would make ``add_worktree`` attach in detached
        HEAD rather than create/use the intended branch)."""
        result = _run(
            [
                "git",
                "-C",
                str(repo_root),
                "rev-parse",
                "--verify",
                "--quiet",
                f"refs/heads/{branch}",
            ]
        )
        if result.returncode == 0:
            return True
        # --verify --quiet exits 1 for "ref does not exist" specifically;
        # any OTHER exit (128: not a repository, corrupt/unreadable refs, a
        # held lock) is a real failure, not absence -- conflating them made
        # add_worktree take the mint-new-branch path against an existing
        # branch, masking the real cause (review finding).
        if result.returncode == 1:
            return False
        raise VcsCommandError(
            f"git rev-parse --verify failed for refs/heads/{branch} (exit {result.returncode}): {result.stderr.strip()}"
        )

    def worktree_path_for_branch(self, repo_root: Path, branch: str) -> Path | None:
        """Mirrors the reference script's ``cmd_list``: parses
        ``git worktree list --porcelain`` (via ``_iter_worktree_blocks``) for
        the block whose ``branch`` line is exactly ``refs/heads/<branch>``."""
        result = _run(["git", "-C", str(repo_root), "worktree", "list", "--porcelain"])
        if result.returncode != 0:
            raise VcsCommandError(f"git worktree list failed: {result.stderr.strip()}")
        wanted = f"refs/heads/{branch}"
        for lines in _iter_worktree_blocks(result.stdout):
            if lines.get("branch") == wanted:
                worktree = lines.get("worktree")
                if worktree is None:
                    # A matching block with no `worktree` line (a path
                    # containing a blank line splits one block in two) must
                    # surface as the port's error, not a raw KeyError
                    # (review finding).
                    raise VcsCommandError(
                        f"unparseable 'git worktree list --porcelain' block for {wanted}: no worktree line"
                    )
                return Path(worktree)
        return None

    def list_worktrees(self, repo_root: Path) -> tuple[WorktreeEntry, ...]:
        """Story 1.6, FR-8: generalizes ``worktree_path_for_branch``'s
        single-branch lookup (same ``_iter_worktree_blocks`` parse) to return
        EVERY block instead of stopping at the first match -- the main
        working tree (always listed first by real ``git worktree list``)
        plus every linked worktree, ``loop/<slug>`` or otherwise.
        ``branch`` is stripped back to its bare name (porcelain always
        qualifies it ``refs/heads/<branch>``); ``None`` for a detached-HEAD
        block, which carries no ``branch`` line at all."""
        result = _run(["git", "-C", str(repo_root), "worktree", "list", "--porcelain"])
        if result.returncode != 0:
            raise VcsCommandError(f"git worktree list failed: {result.stderr.strip()}")
        entries: list[WorktreeEntry] = []
        for lines in _iter_worktree_blocks(result.stdout):
            worktree = lines.get("worktree")
            if worktree is None:
                # Same "no worktree line" defect class as
                # worktree_path_for_branch above -- surfaced here without a
                # specific wanted branch to name, since this method has none.
                raise VcsCommandError("unparseable 'git worktree list --porcelain' block: no worktree line")
            branch_ref = lines.get("branch")
            branch = branch_ref.removeprefix("refs/heads/") if branch_ref is not None else None
            entries.append(WorktreeEntry(path=Path(worktree), branch=branch))
        return tuple(entries)

    def add_worktree(self, repo_root: Path, home: Path, branch: str, *, base: str) -> None:
        """Mirrors the reference script's ``has_branch``-gated
        ``git worktree add`` call: a NEW branch is always minted FROM
        ``base`` (``-b branch home base``); an EXISTING branch attaches via
        the bare name (``add home branch``, no ``-b``) -- deliberately NOT
        the fully-qualified ``refs/heads/<branch>`` form: empirically,
        ``git worktree add`` recognizes a bare name matching a local branch
        and checks it out non-detached (with only a warning) even when a
        same-named tag also exists, while a fully-qualified ref is instead
        treated as an arbitrary commit-ish and checked out DETACHED --
        confirmed live (`git worktree add <path> refs/heads/<branch>` on a
        branch/tag collision produces detached HEAD; the bare form does
        not). ``branch_exists`` (the DETECTION step, not this write) is what
        needs the ``refs/heads/`` qualification, to avoid a same-named tag
        being mistaken for the branch's existence in the first place.

        The mint-new-branch form always passes ``--no-track``: git's own
        ``branch.autoSetupMerge`` default auto-configures the new branch's
        upstream to ``base`` whenever ``base`` is a remote-tracking ref
        (every dispatch/loop-home caller passes ``refs/remotes/origin/main`` or similar).
        Left alone, that silently makes ``push()``'s already-has-upstream
        path push ``<branch>:main`` instead of ``<branch>:<branch>`` --
        rejected by the remote as non-fast-forward, and indistinguishable
        from a real landing failure until someone inspects
        ``<branch>@{upstream}`` by hand (confirmed live: three concurrent
        dispatches all silently blocked on exactly this, 2026-08-30/31)."""
        if self.branch_exists(repo_root, branch):
            args = ["git", "-C", str(repo_root), "worktree", "add", str(home), branch]
        else:
            args = [
                "git",
                "-C",
                str(repo_root),
                "worktree",
                "add",
                "--no-track",
                "-b",
                branch,
                str(home),
                base,
            ]
        try:
            result = _run(args, timeout_s=_GIT_CHECKOUT_TIMEOUT_S)
        except VcsCommandError as exc:
            if isinstance(exc.__cause__, subprocess.TimeoutExpired):
                # The kill can land mid-checkout, leaving a registered
                # worktree with a partial tree. Per the spec's own edge-case
                # matrix, partial state is left as-is and NEVER auto-cleaned
                # -- the operator instruction rides in the message instead.
                raise VcsCommandError(
                    f"{exc} -- if a partial worktree remains at {home}, "
                    f"remove it with 'git worktree remove --force {home}' "
                    "and 'git worktree prune' before re-running"
                ) from exc.__cause__
            raise
        if result.returncode != 0:
            raise VcsCommandError(f"git worktree add failed: {result.stderr.strip()}")

    def has_uncommitted_changes(self, worktree_path: Path) -> bool:
        """``git status --porcelain`` against ``worktree_path`` -- its
        output already covers untracked files, so no separate check is
        needed (Story 1.8's own Boundaries & Constraints). ``-c
        status.showUntrackedFiles=normal`` pins the setting explicitly
        (review finding: an operator's global/local config setting it to
        ``no`` would otherwise hide untracked files from this exact check,
        silently defeating the refusal this method exists to drive) --
        mirrors ``is_branch_merged``'s own explicit-config-pin discipline
        below."""
        result = _run(
            [
                "git",
                "-C",
                str(worktree_path),
                "-c",
                "status.showUntrackedFiles=normal",
                "status",
                "--porcelain",
            ]
        )
        if result.returncode != 0:
            raise VcsCommandError(f"git status --porcelain failed in {worktree_path}: {result.stderr.strip()}")
        return bool(result.stdout.strip())

    def is_branch_merged(
        self,
        repo_root: Path,
        branch: str,
        *,
        into: str,
        into_ref: str | None = None,
    ) -> bool:
        """Tries cheap ancestry first (``git merge-base --is-ancestor``,
        exactly ``branch_exists``'s own exit-code discipline: only exit 1
        means "not an ancestor" specifically, any other non-zero exit is a
        real failure) -- covers plain fast-forward/real-merge workflows for
        free. Falls back to patch-CONTENT equivalence only when ancestry
        says no: builds a detached virtual commit (``branch``'s own tree,
        reparented onto ``merge-base(into, branch)`` via ``commit-tree``)
        and compares it against ``into`` via ``git cherry``'s patch-id
        matching -- confirmed live to correctly read this repo's own
        single-parent SQUASH-merge convention as merged, even after
        ``into`` has since advanced further (see this story's spec Design
        Notes for the live-verified walkthrough).

        ``into_ref`` (Story 72.1, CAP-280): a full refname used verbatim in
        place of ``refs/heads/{into}`` for every step above."""
        branch_ref = f"refs/heads/{branch}"
        # Story 72.1 (CAP-280): a full ref given as ``into_ref`` (e.g. a
        # remote-tracking ``refs/remotes/origin/main``) replaces
        # ``refs/heads/{into}`` verbatim for the ancestry check, the
        # merge-base and the ``git cherry`` patch-id fallback below.
        target_ref = into_ref if into_ref is not None else f"refs/heads/{into}"

        ancestry = _run(["git", "-C", str(repo_root), "merge-base", "--is-ancestor", branch_ref, target_ref])
        if ancestry.returncode == 0:
            return True
        if ancestry.returncode != 1:
            raise VcsCommandError(
                f"git merge-base --is-ancestor failed for {branch_ref}..{target_ref} "
                f"(exit {ancestry.returncode}): {ancestry.stderr.strip()}"
            )

        merge_base_result = _run(["git", "-C", str(repo_root), "merge-base", branch_ref, target_ref])
        if merge_base_result.returncode != 0:
            raise VcsCommandError(
                f"cannot find a merge base for {branch_ref} and {target_ref}: {merge_base_result.stderr.strip()}"
            )
        merge_base = merge_base_result.stdout.strip()

        tree_result = _run(["git", "-C", str(repo_root), "rev-parse", f"{branch_ref}^{{tree}}"])
        if tree_result.returncode != 0:
            raise VcsCommandError(f"cannot resolve the tree of {branch_ref}: {tree_result.stderr.strip()}")
        tree = tree_result.stdout.strip()

        base_tree_result = _run(["git", "-C", str(repo_root), "rev-parse", f"{merge_base}^{{tree}}"])
        if base_tree_result.returncode != 0:
            raise VcsCommandError(
                f"cannot resolve the tree of the merge base {merge_base}: {base_tree_result.stderr.strip()}"
            )
        if tree == base_tree_result.stdout.strip():
            # A net-zero branch (e.g. a change and its revert): the branch's
            # tree is IDENTICAL to the merge base's, so `into` already
            # reaches every byte the branch carries. The virtual-commit path
            # below cannot answer this case -- its commit would carry an
            # EMPTY diff, and `git cherry` reports an empty-diff commit as
            # "+" (no equivalent patch on `into`; live-verified), which
            # would spuriously refuse a branch with nothing to lose (review
            # finding). Answer by tree equality first.
            return True

        # -c user.name/user.email/commit.gpgsign=false: pinned explicitly so
        # this NEVER depends on (or blocks on) the operator's global git
        # config in an unattended context (Story 1.8's own Boundaries &
        # Constraints). Story 87.10: the virtual commit is written through
        # ``_ephemeral_git_object_env`` so it never enters the repository's
        # own object store (``git count-objects`` unchanged).
        with _ephemeral_git_object_env(repo_root) as git_env:
            commit_tree_result = _run(
                [
                    "git",
                    "-C",
                    str(repo_root),
                    "-c",
                    "user.name=marshal-teardown",
                    "-c",
                    "user.email=marshal-teardown@localhost",
                    "-c",
                    "commit.gpgsign=false",
                    "commit-tree",
                    tree,
                    "-p",
                    merge_base,
                    "-m",
                    "marshal teardown merged-check (not a real commit)",
                ],
                env=git_env,
            )
            if commit_tree_result.returncode != 0:
                raise VcsCommandError(
                    f"cannot build the virtual merged-check commit for {branch_ref}: "
                    f"{commit_tree_result.stderr.strip()}"
                )
            virtual_commit = commit_tree_result.stdout.strip()

            # _GIT_CHECKOUT_TIMEOUT_S, not the default query timeout: `git
            # cherry` computes a patch-id (a full diff) for every commit on
            # `into` since the merge base -- history-proportional work, and loop
            # homes routinely fork long before teardown, so on a large repo a
            # cold-cache scan can exceed 30s (review finding: the same
            # large-repo reasoning remove_worktree's own extended timeout
            # already applies).
            cherry_result = _run(
                ["git", "-C", str(repo_root), "cherry", target_ref, virtual_commit],
                timeout_s=_GIT_CHECKOUT_TIMEOUT_S,
                env=git_env,
            )
        if cherry_result.returncode != 0:
            raise VcsCommandError(
                f"git cherry failed comparing {branch_ref} against {target_ref}: {cherry_result.stderr.strip()}"
            )
        # "-" = a commit on `into` already carries an equivalent patch
        # (merged); "+" = no equivalent found on `into` (genuinely
        # unmerged). Every live trial during planning produced exactly one
        # line (the single virtual commit is never itself reachable from
        # `into`, by construction) -- an EMPTY result is therefore an
        # unproven shape, not a confirmed-safe one, so this fails loud
        # (review finding: `all()` over an empty sequence is vacuously
        # True, which would make a safety gate default to "safe to delete"
        # on input nobody has ever observed) rather than silently reporting
        # "merged".
        lines = [line for line in cherry_result.stdout.splitlines() if line.strip()]
        if not lines:
            raise VcsCommandError(
                f"git cherry produced no output comparing the virtual commit "
                f"for {branch_ref} against {target_ref} -- expected exactly one "
                "line for the one virtual commit; refusing to guess"
            )
        return all(line.startswith("-") for line in lines)

    def remove_worktree(self, repo_root: Path, home: Path, *, force: bool = False) -> None:
        """``git worktree remove``, optionally ``--force``. ``force`` is the
        caller's decision (``run_teardown``'s own refusal logic), never
        inferred here. Uses ``_GIT_CHECKOUT_TIMEOUT_S`` (review finding:
        removing a worktree deletes the SAME full tree ``add_worktree``
        populates -- this repo's own large-tree cold-cache rationale for
        that method's extended timeout applies symmetrically here; the
        default query timeout could SIGKILL a large removal mid-delete,
        leaving a partial worktree)."""
        args = ["git", "-C", str(repo_root), "worktree", "remove"]
        if force:
            args.append("--force")
        args.append(str(home))
        result = _run(args, timeout_s=_GIT_CHECKOUT_TIMEOUT_S)
        if result.returncode != 0:
            raise VcsCommandError(f"git worktree remove failed for {home}: {result.stderr.strip()}")
        _discard_preview_ephemeral_object_dir(home)

    def prune_worktrees(self, repo_root: Path) -> None:
        """``git worktree prune`` -- clears stale worktree registrations
        left behind when a worktree's directory was removed by some means
        other than ``remove_worktree`` (Story 51.1's best-effort cleanup
        fallback, mirroring ``merge_branch``'s own two-stage cleanup)."""
        result = _run(["git", "-C", str(repo_root), "worktree", "prune"])
        if result.returncode != 0:
            raise VcsCommandError(f"git worktree prune failed for {repo_root}: {result.stderr.strip()}")

    def delete_branch(self, repo_root: Path, branch: str, *, force: bool = False) -> None:
        """``git branch -d``/``-D``, selected by ``force``. See the port's
        own docstring for why a caller that already ran ``is_branch_merged``
        passes ``force=True`` rather than relying on git's own
        ancestry-only ``-d`` heuristic."""
        flag = "-D" if force else "-d"
        result = _run(["git", "-C", str(repo_root), "branch", flag, branch])
        if result.returncode != 0:
            raise VcsCommandError(f"git branch {flag} failed for {branch}: {result.stderr.strip()}")

    def has_remote(self, repo_root: Path, name: str) -> bool:
        """True when ``git remote`` lists ``name``. A failed listing is not a configured remote."""
        result = _run(["git", "-C", str(repo_root), "remote"])
        if result.returncode != 0:
            return False
        return name in result.stdout.split()

    def remote_branch_exists(self, repo_root: Path, branch: str, *, remote: str = "origin") -> bool:
        ref = f"refs/heads/{branch}"
        result = _run(["git", "-C", str(repo_root), "ls-remote", "--heads", remote, ref])
        if result.returncode != 0:
            raise VcsCommandError(f"git ls-remote --heads {remote} {ref} failed: {result.stderr.strip()}")
        return bool(result.stdout.strip())

    def is_commit_ancestor(self, repo_root: Path, ancestor: str, descendant: str) -> bool:
        result = _run(["git", "-C", str(repo_root), "merge-base", "--is-ancestor", ancestor, descendant])
        if result.returncode == 0:
            return True
        if result.returncode == 1:
            return False
        raise VcsCommandError(
            f"git merge-base --is-ancestor failed for {ancestor}..{descendant} "
            f"(exit {result.returncode}): {result.stderr.strip()}"
        )

    def commit_contained_in_tag_prefixes(self, repo_root: Path, commit: str, tag_prefixes: tuple[str, ...]) -> bool:
        for prefix in tag_prefixes:
            result = _run(
                [
                    "git",
                    "-C",
                    str(repo_root),
                    "for-each-ref",
                    "--contains",
                    commit,
                    "--format=%(refname)",
                    prefix,
                ]
            )
            if result.returncode != 0:
                raise VcsCommandError(
                    f"git for-each-ref --contains failed for {commit} under {prefix!r}: {result.stderr.strip()}"
                )
            if result.stdout.strip():
                return True
        return False

    def commit_contained_in_remote_refs(self, repo_root: Path, commit: str) -> bool:
        result = _run(
            [
                "git",
                "-C",
                str(repo_root),
                "for-each-ref",
                "--contains",
                commit,
                "--format=%(refname)",
                "refs/remotes/",
            ]
        )
        if result.returncode != 0:
            raise VcsCommandError(
                f"git for-each-ref --contains failed for {commit} under refs/remotes/: {result.stderr.strip()}"
            )
        return bool(result.stdout.strip())

    def tracked_paths_matching(self, repo_root: Path, pathspec: str) -> tuple[str, ...]:
        """Story 1.11 (FR-178): ``git ls-files -- <pathspec>``, read-only.

        A leading ``/`` (gitignore's "anchored at the repo root") is stripped,
        since ls-files pathspecs are already root-relative -- without that,
        every anchored rule would silently match nothing and the check would
        report a clean tree over a shadowed one. A failing invocation returns
        empty rather than raising: this is a diagnostic, and an unreadable
        answer must not turn preflight into a refusal."""
        spec = pathspec.lstrip("/") or "."
        result = _run(["git", "-C", str(repo_root), "ls-files", "--", spec])
        if result.returncode != 0:
            return ()
        return tuple(line for line in result.stdout.splitlines() if line.strip())

    def push(self, repo_root: Path, branch: str, *, proven_on_main_sha: str | None = None) -> None:
        """Story 3.8 (AD-46): resolves whether ``branch`` already has a
        configured upstream via ``git rev-parse --symbolic-full-name
        <branch>@{upstream}`` -- exit 0 means one exists, and the branch's
        own config then names the remote and the remote-side branch
        (``for-each-ref`` ``%(upstream:remotename)`` /
        ``%(upstream:remoteref)``), pushed EXPLICITLY,
        ``git push <remote> refs/heads/<branch>:refs/heads/<remote_branch>``);
        a non-zero exit whose stderr carries git's own "no upstream configured
        for branch" wording (128, the ordinary case for a brand-new
        station/per-story branch) falls back to ``git push origin
        refs/heads/<branch>:refs/heads/<branch>``, the branch's first push
        (Story 61.1: full refnames on both sides, so a tag named like the
        branch -- local or remote -- never makes the push ambiguous, and the
        target from config, so a local ``origin/<branch>`` cannot bend it).
        Any OTHER non-zero exit (an ambiguous ref, "no such
        branch" because ``branch`` itself does not exist locally, a
        corrupted repo) is NOT treated as "no upstream" -- silently falling
        back there would push to a remote/branch the caller never intended
        (review finding); it is raised as ``VcsCommandError`` instead, same
        as any other real failure. Both push forms name ``branch``
        EXPLICITLY as the source refspec (never a bare ``git push``, whose
        target depends on ``repo_root``'s own currently checked-out HEAD via
        ``push.default``) -- refs are shared across every worktree of one
        repo, so ``repo_root`` need not have ``branch`` checked out at all;
        any worktree of the same repo (typically ``repo_common_root``'s own
        result) resolves the same local ref. Deliberately never
        ``-u``/``--set-upstream``: that would silently rewrite the branch's
        own tracking config, which is the operator's choice to make, not
        this durability watcher's. Never ``--force``/``--force-with-lease``
        (the port's own contract) -- a rejected non-fast-forward push is a
        real failure, surfaced as ``VcsCommandError`` like any other. Uses
        ``_GIT_PUSH_TIMEOUT_S``, not ``_GIT_TIMEOUT_S``/
        ``_GIT_CHECKOUT_TIMEOUT_S`` -- a push is a network round-trip, not a
        local query or tree-populating checkout (review finding)."""
        # Story 61.1 (reviews 2 and 3): whether an upstream exists is read from
        # `<branch>@{upstream}`; WHERE it points is read from the branch's own config
        # (`%(upstream:remotename)` / `%(upstream:remoteref)`), never parsed out of the tracking
        # ref's name -- `--abbrev-ref` answered `remotes/origin/<b>` beside a local `origin/<b>`
        # shadow (a push to a remote called `remotes`), and a tracking namespace outside
        # `refs/remotes/` or a remote named with a `/` has no parseable name at all.
        upstream_check = _run(
            ["git", "-C", str(repo_root), "rev-parse", "--symbolic-full-name", f"{branch}@{{upstream}}"]
        )
        if upstream_check.returncode == 0:
            upstream = upstream_check.stdout.strip()
            head = local_branch_ref(branch)
            target = _run(
                [
                    "git",
                    "-C",
                    str(repo_root),
                    "for-each-ref",
                    "--format=%(refname)%00%(upstream:remotename)%00%(upstream:remoteref)",
                    head,
                ]
            )
            fields = next((line.split("\0") for line in target.stdout.splitlines() if line.startswith(f"{head}\0")), [])
            remote, remote_ref = (fields[1], fields[2]) if len(fields) == 3 else ("", "")
            remote_branch = remote_ref.removeprefix("refs/heads/")
            if target.returncode != 0 or remote in ("", ".") or remote_branch in ("", remote_ref):
                # An upstream on a local branch (remote `.`) or with no remote-side
                # branch is not something to push to -- refuse to guess rather than
                # push to a malformed target.
                raise VcsCommandError(f"cannot parse upstream {upstream!r} for {branch} into <remote>/<remote_branch>")
        elif "no upstream configured for branch" in upstream_check.stderr:
            remote, remote_branch = "origin", branch
        else:
            raise VcsCommandError(
                f"git rev-parse --symbolic-full-name {branch}@{{upstream}} failed "
                f"(exit {upstream_check.returncode}), and it is not the "
                f"ordinary no-upstream case: {upstream_check.stderr.strip()}"
            )
        # Story 61.1 (CAP-271): both sides by their full refname -- with a tag named like the
        # branch, locally or on the remote, a bare `<branch>:` source or `:<branch>` destination
        # is ambiguous and git refuses the push. The `<branch>@{upstream}` read above stays
        # bare: git takes it as a branch name, and `refs/heads/<branch>@{upstream}` fails.
        args = [
            "git",
            "-C",
            str(repo_root),
            "push",
            remote,
            f"{local_branch_ref(branch)}:{local_branch_ref(remote_branch)}",
        ]
        if proven_on_main_sha is not None:
            # Story 57.1 (CAP-267, review 2): re-check the proof here, against the full
            # refname (a local branch or tag named `origin/main` must not stand in), and
            # push exactly that commit -- never whatever `branch` points at by now.
            on_main = _run(
                ["git", "-C", str(repo_root), "merge-base", "--is-ancestor", proven_on_main_sha, _ORIGIN_MAIN_REF]
            )
            if on_main.returncode != 0:
                raise VcsCommandError(
                    f"refusing the preflight opt-out for {branch}: {proven_on_main_sha[:12]} is not on {_ORIGIN_MAIN_REF}"
                )
            args = ["git", "-C", str(repo_root), "push", remote, f"{proven_on_main_sha}:refs/heads/{remote_branch}"]
            # The pre-push hook's journaled opt-out, set for this one git process only:
            # the process port takes no environment, so the POSIX `env` utility carries
            # it. Where `env` does not exist (win-64), the push goes through the
            # preflight instead -- slower, never unchecked.
            if shutil.which("env") is not None:
                reason = (
                    f"marshal refresh: {branch} at {proven_on_main_sha[:12]} is a fast-forward to origin/main; "
                    "every pushed commit is already on origin/main"
                )
                args = ["env", "PYFORGE_PREFLIGHT_SKIP=1", f"PYFORGE_PREFLIGHT_SKIP_REASON={reason}", *args]
        result = _run(args, timeout_s=_GIT_PUSH_TIMEOUT_S)
        if result.returncode != 0:
            raise VcsCommandError(f"git push failed for {branch}: {result.stderr.strip()}")

    def changed_files(self, repo_root: Path, worktree_path: Path, *, base: str) -> tuple[str, ...]:
        """Story 2.3 (AD-27): the union of a committed diff and the
        working-tree's own dirty/untracked state, both run against
        ``worktree_path`` -- see the port's own docstring for why ``HEAD``
        must resolve from ``worktree_path``, never ``repo_root``.
        ``repo_root`` is accepted for interface parity with every other
        ``VcsPort`` method (and for a future caller that wants it echoed
        for provenance) but is not itself used to run either git
        invocation below.

        Every path comes back literally (Story 83.16): BOTH invocations run
        with ``-z``, which NUL-terminates each field and never quotes a path.
        Without it git C-quotes any path holding a space, a double quote, a
        tab, a newline or a backslash (``"docs/a b.md"`` -- the status line
        format quotes a space even under ``core.quotePath=false``) and, under
        its default ``core.quotePath=true``, every non-ASCII path too. A
        quoted path never matches its own glob in ``compute_effective_surface``
        /``check_scope``, and handed to ``git add`` it is a pathspec git
        refuses -- herald Story 35.1's supervisor finalize stopped on exactly
        that on 2026-10-03, every change uncommitted. ``-z`` replaces the
        ``core.quotePath=false`` pin this method carried before (the
        non-ASCII half of the same defect); porcelain text is never
        unquoted by hand."""
        diff_result = _run(
            [
                "git",
                "-C",
                str(worktree_path),
                "diff",
                # -M: rename detection (review finding, Edge Case Hunter).
                # Without it, a committed rename shows up as BOTH the old
                # (now-nonexistent) path and the new path as separate
                # "changed" entries -- the old, no-longer-real path would
                # then be judged against the effective/frozen surfaces
                # alongside the new one. --name-status (not --name-only)
                # is used so a rename's status prefix ("R100") can be
                # detected and only its NEW path kept.
                "-M",
                "--name-status",
                "-z",
                f"{base}...HEAD",
            ]
        )
        if diff_result.returncode != 0:
            raise VcsCommandError(
                f"git diff --name-status -M {base}...HEAD failed in {worktree_path}: {diff_result.stderr.strip()}"
            )
        committed = _name_status_z_paths(diff_result.stdout)

        # -c status.showUntrackedFiles=normal: same explicit-config-pin
        # discipline as has_uncommitted_changes above -- an operator's own
        # config setting it to "no" must not silently hide an untracked
        # change from this scope check.
        #
        # --untracked-files=all (review finding, Blind Hunter + Edge Case
        # Hunter, independently): git's own default
        # (--untracked-files=normal) collapses a wholly-new untracked
        # DIRECTORY into a single "dir/" porcelain line instead of listing
        # each file inside it -- that bare directory path never matches a
        # file-shaped glob (e.g. "recipes/newthing/*.yaml"), silently
        # breaking both the allowlist check and frozen-path protection for
        # every file inside a brand-new untracked directory.
        status_result = _run(
            [
                "git",
                "-C",
                str(worktree_path),
                "-c",
                "status.showUntrackedFiles=normal",
                "status",
                "--porcelain",
                "-z",
                "--untracked-files=all",
            ]
        )
        if status_result.returncode != 0:
            raise VcsCommandError(f"git status --porcelain failed in {worktree_path}: {status_result.stderr.strip()}")
        dirty = _porcelain_z_all_paths(status_result.stdout)

        return tuple(sorted(committed | dirty))

    def status_porcelain_z_records(self, worktree_path: Path) -> tuple[tuple[str, str, str | None], ...]:
        """Story 83.24: ``git status --porcelain -z`` as parsed records for CFE commit partitioning."""
        status_result = _run(
            [
                "git",
                "-C",
                str(worktree_path),
                "-c",
                "status.showUntrackedFiles=normal",
                "status",
                "--porcelain",
                "-z",
                "--untracked-files=all",
            ]
        )
        if status_result.returncode != 0:
            raise VcsCommandError(f"git status --porcelain failed in {worktree_path}: {status_result.stderr.strip()}")
        return tuple(_porcelain_z_records(status_result.stdout))

    def worktree_unified_patch(self, worktree_path: Path, *, baseline_sha: str) -> str:
        """Story 22.6: ``git diff baseline..HEAD`` plus dirty overlay vs baseline."""
        diff_result = _run(
            [
                "git",
                "-C",
                str(worktree_path),
                "-c",
                "core.quotePath=false",
                "diff",
                f"{baseline_sha}..HEAD",
            ]
        )
        if diff_result.returncode != 0:
            raise VcsCommandError(
                f"git diff {baseline_sha}..HEAD failed in {worktree_path}: {diff_result.stderr.strip()}"
            )
        parts: list[str] = []
        if diff_result.stdout:
            parts.append(diff_result.stdout)
        dirty_result = _run(
            [
                "git",
                "-C",
                str(worktree_path),
                "-c",
                "core.quotePath=false",
                "diff",
                baseline_sha,
            ]
        )
        if dirty_result.returncode != 0:
            raise VcsCommandError(f"git diff {baseline_sha} failed in {worktree_path}: {dirty_result.stderr.strip()}")
        if dirty_result.stdout:
            parts.append(dirty_result.stdout)
        return "".join(parts)

    def commit_subjects(self, repo_root: Path, ref: str) -> tuple[str, ...]:
        """Story 4.1 (AD-33): ``git log <ref> --format=%s``, read-only.
        ``ref`` is never resolved/validated ahead of time -- an unresolvable
        ref (no ``origin`` remote for ``"refs/remotes/origin/main"``, a
        corrupted repo missing ``"refs/heads/main"``) surfaces as an ordinary ``VcsCommandError``,
        which the caller (``cli/deploy.py``) treats differently per route:
        best-effort for the push route, a hard failure for the merge
        route -- a distinction this method itself has no opinion about."""
        result = _run(["git", "-C", str(repo_root), "log", ref, "--format=%s"])
        if result.returncode != 0:
            raise VcsCommandError(f"git log {ref} --format=%s failed: {result.stderr.strip()}")
        return tuple(result.stdout.splitlines())

    def commit_paths(self, repo_root: Path, paths: tuple[Path, ...], message: Redacted) -> str:
        """Story 4.1 (AD-29): stages exactly ``paths`` (one ``_git_add_named_path``
        per entry -- ``git add -u --`` when the index tracks the path, else
        ``git add --``; never ``git add -A``) then commits ONLY those
        paths (``git commit -m <message> -- <path> ...``, never a bare
        ``git commit`` that would sweep in a pre-existing index), returning
        ``git rev-parse HEAD``'s output. Refuses (``VcsCommandError``,
        before any git invocation) an empty ``paths`` -- a caller with
        nothing to promote must never reach this method; without the guard,
        ``git commit -m <message> --`` with no pathspec after ``--`` would
        either fail ambiguously or, worse, fall back to committing whatever
        happened to already be staged, exactly the "commits a pre-existing
        index" failure AD-29 forbids. ``message`` is ``Redacted`` (Story 82.9,
        AD-34); a bare ``str`` raises ``TypeError`` before any git invocation.

        Renames and staged deletions (Story 83.16 landing review): before
        staging, one ``git status --porcelain -z`` read (rename detection
        pinned on, so an operator's ``status.renames``/``diff.renames=false``
        cannot hide the pair) supplies ``_commit_status_facts``. A named
        rename destination brings its ORIGINAL path into the commit pathspec
        (``git add -- <new>``, then ``git commit -- <new>
        :(top,literal)<old>``), so the source's deletion is committed with
        it, for a ``git mv`` and for the intent-to-add form alike; the
        original is never handed to ``git add``. A named path whose deletion
        is already staged is committed without a ``git add``, which would
        refuse it."""
        commit_text = _require_redacted(message, "message").text
        if not paths:
            raise VcsCommandError("commit_paths requires at least one path, got none")
        status_result = _run(
            [
                "git",
                "-C",
                str(repo_root),
                "-c",
                "status.renames=true",
                "status",
                "--porcelain",
                "-z",
                "--untracked-files=no",
            ]
        )
        if status_result.returncode != 0:
            raise VcsCommandError(
                f"git status --porcelain -z failed in {repo_root} before committing: {status_result.stderr.strip()}"
            )
        named_relative = {_repo_relative(repo_root, path) for path in paths}
        staged_deletions, rename_sources = _commit_status_facts(status_result.stdout, named_relative)
        tracked_in_index = _index_tracked_paths(repo_root, named_relative)
        added: list[str] = []
        for path in paths:
            if _repo_relative(repo_root, path) in staged_deletions:
                continue
            add_result = _git_add_named_path(repo_root, path, tracked_in_index=tracked_in_index)
            if add_result.returncode != 0:
                # A later add failing must not leave the earlier named paths staged (the commit-failure branch
                # below unstages for the same reason).
                if added:
                    _run(["git", "-C", str(repo_root), "reset", "-q", "--", *added])
                raise VcsCommandError(f"git add -- {path} failed: {add_result.stderr.strip()}")
            added.append(str(path))
        commit_args = [
            "git",
            "-C",
            str(repo_root),
            "commit",
            "-m",
            commit_text,
            "--",
            *(str(path) for path in paths),
            # status names an original repo-relative and literally: say so to the pathspec, too.
            *(f":(top,literal){source}" for source in rename_sources),
        ]
        commit_result = _run(commit_args)
        if commit_result.returncode != 0:
            _run(["git", "-C", str(repo_root), "reset", "-q", "--", *(str(path) for path in paths)])
            raise VcsCommandError(
                f"git commit -- {' '.join(str(p) for p in paths)} failed: {commit_result.stderr.strip()}"
            )
        rev_result = _run(["git", "-C", str(repo_root), "rev-parse", "HEAD"])
        if rev_result.returncode != 0:
            raise VcsCommandError(f"git rev-parse HEAD failed after committing {paths}: {rev_result.stderr.strip()}")
        return rev_result.stdout.strip()

    def merge_base(self, repo_root: Path, a: str, b: str) -> str:
        """Story 4.3: ``git merge-base a b``, read-only. Shares its shape
        with ``is_branch_merged``'s own internal merge-base call above but
        is exposed as a standalone primitive here -- ``cli/deploy.py``'s
        ``land-story`` action needs the VALUE itself (its ``--since``
        default), not just a boolean derived from it."""
        result = _run(["git", "-C", str(repo_root), "merge-base", a, b])
        if result.returncode != 0:
            raise VcsCommandError(f"cannot find a merge base for {a} and {b}: {result.stderr.strip()}")
        return result.stdout.strip()

    def resolve_ref(self, repo_root: Path, ref: str) -> str:
        """Story 4.3 (code review, 2026-08-06, P4): ``git rev-parse --verify
        refs/heads/<ref>``, read-only -- resolves a local branch name to its
        current tip commit sha. ``land-story`` uses this to pin a branch's
        tip immediately after the gate evaluates it and to re-verify,
        immediately before merging, that the branch has not moved in the
        meantime (closing the window where a commit landing on the branch
        mid-gate-run would otherwise be merged as if the now-stale gate
        result still applied to it). Raises ``VcsCommandError`` if ``ref``
        does not resolve to a local branch."""
        result = _run(["git", "-C", str(repo_root), "rev-parse", "--verify", f"refs/heads/{ref}"])
        if result.returncode != 0:
            raise VcsCommandError(f"cannot resolve refs/heads/{ref} to a commit: {result.stderr.strip()}")
        return result.stdout.strip()

    def merge_branch(self, repo_root: Path, branch: str, *, into: str, subject: str) -> str:
        """Story 4.3 (FR-27, AD-24). Redesigned by code review (2026-08-06,
        P1, Blind Hunter + Edge Case Hunter, both independently): the
        ORIGINAL implementation ran ``git checkout into`` directly against
        ``repo_root`` -- this project's ONE shared, currently-active working
        directory, not an isolated worktree -- with no dirty-tree
        precondition and no restoration of whatever was checked out before.
        A ``land-story`` invocation could therefore silently switch the
        operator's own currently-checked-out branch, lose uncommitted
        context, or race with concurrent work in that same checkout.

        This method now NEVER checks out or otherwise mutates ``repo_root``'s
        own active working tree. It instead:

        1. Resolves ``into``'s CURRENT tip sha (``old_sha``) via
           ``resolve_ref``.
        2. ``git worktree add --detach <tmp> <old_sha>`` -- an isolated
           checkout at a throwaway path, pinned to the exact sha rather than
           the branch name (a bare branch name would collide with
           ``repo_root``'s own already-checked-out ``into``, since git
           refuses to check out the same branch into two worktrees at once;
           a detached sha checkout has no such restriction).
        3. ``git -C <tmp> merge --no-ff -m subject branch`` -- read-only
           against ``branch`` itself (never checked out, never modified);
           the only write is the merge commit created INSIDE ``<tmp>``.
        4. ``git -C repo_root update-ref refs/heads/<into> <new_sha>
           <old_sha>`` -- the THREE-ARG compare-and-swap form: atomically
           verifies ``into`` has not moved since step 1 before advancing it.
           This closes the P4 TOCTOU gap a blind two-arg ``update-ref``
           would leave open (``into`` moving concurrently between this
           method's own read and write of it). A CAS failure raises
           ``VcsCommandError`` naming the race, never silently overwriting
           a concurrent change.
        5. Removes ``<tmp>`` in a ``finally`` block -- on EVERY exit path,
           including a merge conflict or a failed CAS -- so no worktree
           registration or directory is ever leaked. The removal itself is
           best-effort and NEVER raises (a cleanup failure must not mask the
           real outcome above it): ``git worktree remove --force`` first,
           falling back to a raw ``shutil.rmtree`` plus ``git worktree
           prune`` if that fails.

        Uses ``_GIT_CHECKOUT_TIMEOUT_S`` for the worktree add and the merge
        itself (review precedent: both are tree-proportional work on this
        repo's own large tree, not a bounded metadata query). A merge
        conflict is a hard stop (``VcsCommandError``), never auto-aborted or
        auto-resolved -- the CONFLICT happens inside the throwaway ``<tmp>``
        worktree, which is then removed; ``repo_root``'s own working tree is
        never touched, so there are no conflict markers left behind for the
        operator to find there (they would have existed in ``<tmp>``, which
        no longer exists by the time this raises).

        Returns the new merge commit's sha. Raises ``VcsCommandError`` on
        any conflict, CAS failure, or other git failure -- a caller treats
        that as a hard stop: never retried, never auto-resolved."""
        old_sha = self.resolve_ref(repo_root, into)

        tmp_path = Path(tempfile.mkdtemp(prefix="marshal-land-"))
        # `git worktree add` refuses to reuse a directory it did not create
        # itself -- remove the empty dir `mkdtemp` already made so `add` can
        # create it fresh.
        tmp_path.rmdir()
        try:
            add_result = _run(
                [
                    "git",
                    "-C",
                    str(repo_root),
                    "worktree",
                    "add",
                    "--detach",
                    str(tmp_path),
                    old_sha,
                ],
                timeout_s=_GIT_CHECKOUT_TIMEOUT_S,
            )
            if add_result.returncode != 0:
                raise VcsCommandError(
                    f"git worktree add --detach {tmp_path} {old_sha} failed: {add_result.stderr.strip()}"
                )

            merge_result = _run(
                ["git", "-C", str(tmp_path), "merge", "--no-ff", "-m", subject, branch],
                timeout_s=_GIT_CHECKOUT_TIMEOUT_S,
            )
            if merge_result.returncode != 0:
                raise VcsCommandError(
                    f"git merge --no-ff -m {subject!r} {branch} into {into} "
                    f"(isolated detached worktree) failed: {merge_result.stderr.strip()}"
                )

            new_sha_result = _run(["git", "-C", str(tmp_path), "rev-parse", "HEAD"])
            if new_sha_result.returncode != 0:
                # The merge commit exists in <tmp> at this point, but
                # nothing has landed on `into` yet -- the CAS below is what
                # makes it durable -- so this is correctly a hard stop, not
                # a "succeeded but unlogged" landing (unlike a failure
                # AFTER a successful CAS, which this method's own `finally`
                # cleanup is deliberately built to never produce).
                raise VcsCommandError(
                    f"git rev-parse HEAD failed in the detached merge "
                    f"worktree after merging {branch} into {into}: "
                    f"{new_sha_result.stderr.strip()}"
                )
            new_sha = new_sha_result.stdout.strip()

            cas_result = _run(
                [
                    "git",
                    "-C",
                    str(repo_root),
                    "update-ref",
                    f"refs/heads/{into}",
                    new_sha,
                    old_sha,
                ]
            )
            if cas_result.returncode != 0:
                raise VcsCommandError(
                    f"refs/heads/{into} moved (or could not be updated) while "
                    f"landing {branch} -- expected it at {old_sha}, refusing "
                    f"to overwrite a concurrent change: {cas_result.stderr.strip()}"
                )
            return new_sha
        finally:
            # Best-effort, and this ENTIRE block is guarded, not just the
            # non-zero-returncode branch below: `_run` itself can raise
            # `VcsCommandError` (a launch failure, a timeout) rather than
            # merely returning a non-zero exit -- letting that escape this
            # `finally` would mask an already-successful merge+CAS above
            # (P5: a cosmetic cleanup failure must never be reported as an
            # unremarked failure of a landing that in fact already happened).
            try:
                remove_result = _run(
                    ["git", "-C", str(repo_root), "worktree", "remove", "--force", str(tmp_path)],
                    timeout_s=_GIT_CHECKOUT_TIMEOUT_S,
                )
                removed = remove_result.returncode == 0
            except VcsCommandError:
                removed = False
            if not removed:
                # Fallback (e.g. `add` above never completed, so there was
                # nothing registered to `remove`): a raw filesystem removal
                # plus `worktree prune`, both swallowing any failure of
                # their own -- nothing from this fallback path may raise
                # either.
                shutil.rmtree(tmp_path, ignore_errors=True)
                try:
                    _run(["git", "-C", str(repo_root), "worktree", "prune"])
                except VcsCommandError:
                    pass

    def worktree_head_sha(self, worktree_path: Path) -> str:
        """Story 4.4 (code review, 2026-08-06, P5): ``git rev-parse HEAD``,
        read-only, run inside ``worktree_path`` -- the commit that specific
        worktree is actually checked out at right now (as opposed to
        ``resolve_ref``'s ``refs/heads/<branch>`` read, a repo-wide ref, not
        a per-worktree fact -- see ``changed_files``'s own docstring for why
        the two can legitimately differ, e.g. a detached HEAD)."""
        result = _run(["git", "-C", str(worktree_path), "rev-parse", "HEAD"])
        if result.returncode != 0:
            raise VcsCommandError(f"git rev-parse HEAD failed in {worktree_path}: {result.stderr.strip()}")
        return result.stdout.strip()

    def fetch(self, repo_root: Path, remote: str, ref: str) -> None:
        """Story 4.12 (FR-173): ``git fetch <remote> <ref>`` against
        ``repo_root`` -- updates ONLY ``refs/remotes/<remote>/<ref>``, never
        any local branch. Uses ``_GIT_FETCH_TIMEOUT_S``, not
        ``_GIT_TIMEOUT_S``/``_GIT_CHECKOUT_TIMEOUT_S`` -- a network
        round-trip, mirroring ``push``'s own identical reasoning.

        ``ref`` is the remote's branch NAME; the fetch names it
        ``refs/heads/<ref>`` (Story 61.1 review 2). The remote resolves a
        short source like ``main`` to its tag ``main`` first, which lands in
        ``FETCH_HEAD`` only: the fetch exits 0 and ``refs/remotes/<remote>/<ref>``
        stays stale -- a false "0 behind", a heal probing an old tip, a
        publish rejected as non-fast-forward."""
        result = _run(
            ["git", "-C", str(repo_root), "fetch", remote, local_branch_ref(ref)],
            timeout_s=_GIT_FETCH_TIMEOUT_S,
        )
        if result.returncode != 0:
            raise VcsCommandError(f"git fetch {remote} {local_branch_ref(ref)} failed: {result.stderr.strip()}")

    def fast_forward(self, worktree_path: Path, ref: str) -> str:
        """Story 4.12 (FR-173): ``git merge --ff-only <ref>`` run inside
        ``worktree_path`` -- advances ``worktree_path``'s own checked-out
        branch to ``ref`` ONLY when it is already an ancestor of ``ref``.
        Never ``--no-ff``, never a rebase, never ``reset --hard`` -- git
        itself refuses cleanly (a real, non-zero exit) the moment the merge
        would not be a fast-forward, which this method surfaces as an
        ordinary ``VcsCommandError`` naming git's own reason (a diverged
        branch, a dirty working tree, a held lock). Uses
        ``_GIT_CHECKOUT_TIMEOUT_S`` -- tree-mutating, the same tier
        ``merge_branch``'s own merge step uses. Returns the new HEAD sha
        (``git rev-parse HEAD`` immediately after)."""
        result = _run(
            ["git", "-C", str(worktree_path), "merge", "--ff-only", ref],
            timeout_s=_GIT_CHECKOUT_TIMEOUT_S,
        )
        if result.returncode != 0:
            raise VcsCommandError(f"git merge --ff-only {ref} failed in {worktree_path}: {result.stderr.strip()}")
        rev_result = _run(["git", "-C", str(worktree_path), "rev-parse", "HEAD"])
        if rev_result.returncode != 0:
            raise VcsCommandError(
                f"git rev-parse HEAD failed in {worktree_path} after "
                f"fast-forwarding to {ref}: {rev_result.stderr.strip()}"
            )
        return rev_result.stdout.strip()

    def commits_behind(self, worktree_path: Path, tip_ref: str) -> int:
        """Story 15.1 (FR-133): ``git rev-list --count HEAD..<tip_ref>``
        inside ``worktree_path`` -- the home's behind-count vs ``tip_ref``
        (typically ``refs/remotes/origin/main`` after ``fetch``). Read-only."""
        result = _run(
            ["git", "-C", str(worktree_path), "rev-list", "--count", f"HEAD..{tip_ref}"],
        )
        if result.returncode != 0:
            raise VcsCommandError(
                f"git rev-list --count HEAD..{tip_ref} failed in {worktree_path}: {result.stderr.strip()}"
            )
        raw = result.stdout.strip()
        try:
            return int(raw)
        except ValueError as exc:
            raise VcsCommandError(f"git rev-list --count returned non-integer {raw!r} in {worktree_path}") from exc

    def merge_tree_conflict_paths(self, repo_root: Path, base: str, branch: str) -> tuple[str, ...]:
        """Story 28.20 / 58.1 (CAP-268): git's own conflicted-file list for merging ``branch``
        into ``base``. ``--write-tree --name-only -z --no-messages`` prints the merged tree's oid
        then one NUL-separated path per conflicted file -- content, modify/delete and add/add
        alike. Exit 0 is a clean merge; exit 1 with a tree oid first is a conflicted one; any
        other outcome (an unknown ref also exits 1, with no tree) is an error, never an empty
        list. A conflict that names no file (git's manual: "do NOT interpret an empty
        Conflicted file info list as a clean merge" -- some directory-rename splits) is an
        error too, so it can never read as clean (Story 58.1 review). The legacy three-arg
        form this replaced never prints a ``Merge conflict in`` line, so it read every real
        conflict as clean (found 2026-09-27)."""
        cmd = ["git", "-C", str(repo_root), "merge-tree", "--write-tree", "--name-only", "-z", "--no-messages"]
        result = _run([*cmd, base, branch], timeout_s=_GIT_CHECKOUT_TIMEOUT_S)
        fields = result.stdout.split("\0")
        if result.returncode in (0, 1) and _TREE_OID.fullmatch(fields[0]):
            if result.returncode == 0:
                return ()
            paths = tuple(sorted({path for path in fields[1:] if path}))
            if paths:
                return paths
            raise VcsCommandError(
                f"git merge-tree --write-tree {base} {branch}: a conflicted merge that names no file "
                "(a directory-rename conflict) -- not clean, and no path to heal or escalate"
            )
        raise VcsCommandError(
            f"git merge-tree --write-tree {base} {branch} failed (exit {result.returncode}): "
            f"{result.stderr.strip() or result.stdout.strip()}"
        )

    def merge_ref_resolving(
        self,
        worktree_path: Path,
        ref: VcsRef,
        *,
        resolutions: Mapping[str, str],
        message: Redacted,
    ) -> str:
        """Story 59.1 (CAP-269): ``git merge --no-ff --no-commit <ref>`` in ``worktree_path``, so
        git stops before committing whether or not it conflicts; the conflicted set is read from
        the index (``diff --name-only --diff-filter=U -z``), never parsed from merge's output.
        A conflicted path with no resolution -- or any failure or interrupt once the merge has
        started -- aborts the merge, leaving the worktree at its previous HEAD. An already-merged
        ``ref`` is a no-op that returns HEAD. Commits with ``-m <message>`` (hooks run, as in
        ``commit_paths``). A merge already in progress is someone else's: refused, never adopted
        or aborted; and the merge started must be exactly ``ref``'s commit (Story 59.1 review).
        ``ref`` is a ``VcsRef`` and ``message`` is ``Redacted`` (Story 82.9, AD-34); a bare
        ``str`` for either raises ``TypeError`` before any git invocation."""
        ref_name = _require_vcs_ref(ref, "ref")
        commit_text = _require_redacted(message, "message").text
        wt = str(worktree_path)

        def merge_head() -> str | None:
            probe = _run(["git", "-C", wt, "rev-parse", "-q", "--verify", "MERGE_HEAD"])
            return probe.stdout.strip() if probe.returncode == 0 else None

        if merge_head() is not None:
            raise VcsCommandError(
                f"a merge is already in progress in {worktree_path}; refusing to merge {ref_name} over it"
            )
        target = _run(["git", "-C", wt, "rev-parse", "--verify", "--end-of-options", f"{ref_name}^{{commit}}"])
        if target.returncode != 0:
            raise VcsCommandError(
                f"git merge --no-commit {ref_name} failed in {worktree_path}: {target.stderr.strip()}"
            )
        target_sha = target.stdout.strip()
        try:
            # --no-rerere-autoupdate: a recorded rerere resolution must not stage itself and slip
            # past `resolutions` (Story 59.1 review 2).
            merge = _run(
                ["git", "-C", wt, "merge", "--no-ff", "--no-commit", "--no-rerere-autoupdate", target_sha],
                timeout_s=_GIT_CHECKOUT_TIMEOUT_S,
            )
            started = merge_head()
            if started is None:
                if merge.returncode == 0:  # "Already up to date." -- nothing to merge
                    return self.worktree_head_sha(worktree_path)
                raise VcsCommandError(
                    f"git merge --no-commit {ref_name} failed in {worktree_path}: "
                    f"{merge.stderr.strip() or merge.stdout.strip()}"
                )
            if started != target_sha:
                raise VcsCommandError(f"the merge in progress in {worktree_path} is {started[:12]}, not {ref_name}")
            listed = _run(
                ["git", "-C", wt, "-c", "core.quotePath=false", "diff", "--name-only", "--diff-filter=U", "-z"]
            )
            if listed.returncode != 0:
                raise VcsCommandError(f"cannot list the conflicted paths in {worktree_path}: {listed.stderr.strip()}")
            conflicted = sorted({p for p in listed.stdout.split("\0") if p})
            unresolved = [p for p in conflicted if p not in resolutions]
            if unresolved:
                raise VcsCommandError(
                    f"merge of {ref_name} into {worktree_path} conflicts outside the resolvable paths: {', '.join(unresolved)}"
                )
            tracked_in_index = _index_tracked_paths(Path(wt), conflicted)
            for rel in conflicted:
                try:
                    (worktree_path / rel).parent.mkdir(parents=True, exist_ok=True)
                    (worktree_path / rel).write_text(resolutions[rel], encoding="utf-8")
                except OSError as exc:
                    raise VcsCommandError(f"cannot write the resolution of {rel} in {worktree_path}: {exc}") from exc
                added = _git_add_named_path(Path(wt), rel, tracked_in_index=tracked_in_index)
                if added.returncode != 0:
                    raise VcsCommandError(f"git add -- {rel} failed in {worktree_path}: {added.stderr.strip()}")
            committed = _run(["git", "-C", wt, "commit", "-m", commit_text])
            if committed.returncode != 0:
                raise VcsCommandError(
                    f"git commit of the merge of {ref_name} failed in {worktree_path}: {committed.stderr.strip()}"
                )
        except BaseException:
            # Abort only our own merge: one of another commit (someone else's, started in the
            # window after the pre-check) is theirs to finish (Story 59.1 review 2).
            try:
                if merge_head() == target_sha:
                    _run(["git", "-C", wt, "merge", "--abort"])
            except VcsCommandError:
                pass  # best effort -- the original failure is the one to report
            raise
        return self.worktree_head_sha(worktree_path)

    def file_text_at_ref(self, repo_root: Path, ref: str, path: str) -> str | None:
        """Story 28.20: ``git show ref:path`` read-only."""
        result = _run(["git", "-C", str(repo_root), "show", f"{ref}:{path}"])
        if result.returncode != 0:
            if "exists on disk, but not in" in result.stderr or "does not exist" in result.stderr:
                return None
            raise VcsCommandError(f"git show {ref}:{path} failed: {result.stderr.strip()}")
        return result.stdout

    def merge_file_diff3(self, repo_root: Path, base_text: str, main_text: str, branch_text: str) -> str:
        """Story 22.19: ``git merge-file -p --diff3 <main> <base> <branch>`` over three scratch files.
        Exit status is the number of conflicts (capped at 127), so 0..127 is a merge, conflicted or
        not; anything higher is git's own failure."""
        scratch = Path(tempfile.mkdtemp(prefix="marshal-merge-file-"))
        try:
            files = []
            for name, text in (("main", main_text), ("base", base_text), ("branch", branch_text)):
                path = scratch / name
                path.write_bytes(text.encode("utf-8"))
                files.append(str(path))
            result = _run(
                [
                    "git",
                    "-C",
                    str(repo_root),
                    "merge-file",
                    "-p",
                    "--diff3",
                    "-L",
                    "main",
                    "-L",
                    "base",
                    "-L",
                    "branch",
                    *files,
                ]
            )
        except OSError as exc:
            raise VcsCommandError(f"git merge-file could not stage its inputs: {exc}") from exc
        finally:
            shutil.rmtree(scratch, ignore_errors=True)
        if result.returncode < 0 or result.returncode > 127:
            raise VcsCommandError(
                f"git merge-file failed (exit {result.returncode}): {result.stderr.strip() or result.stdout.strip()}"
            )
        return result.stdout

    def merge_tree_write(self, repo_root: Path, base: str, branch: str) -> str | None:
        """Story 51.1: the modern two-arg ``--write-tree`` form (git computes
        the merge base itself), with the messages section left on so a
        ``"CONFLICT"`` line tells a conflicted merge from a failed one; it
        returns the resulting tree's oid, where ``merge_tree_conflict_paths``
        (the same form with ``--name-only -z --no-messages``, Story 58.1)
        returns the conflicted paths. On a real conflict
        git still exits with the toplevel tree's oid as its first output
        line (a tree carrying literal conflict markers) followed by
        ``"CONFLICT"`` sections -- that oid is not a clean merge result, so
        it is discarded in favor of ``None`` rather than returned."""
        result = _run(
            ["git", "-C", str(repo_root), "merge-tree", "--write-tree", base, branch],
            timeout_s=_GIT_CHECKOUT_TIMEOUT_S,
        )
        if result.returncode != 0 and "CONFLICT" not in result.stdout:
            raise VcsCommandError(
                f"git merge-tree --write-tree {base} {branch} failed: {result.stderr.strip() or result.stdout.strip()}"
            )
        if "CONFLICT" in result.stdout:
            return None
        tree_oid = result.stdout.strip().splitlines()[0] if result.stdout.strip() else ""
        if not tree_oid:
            raise VcsCommandError(f"git merge-tree --write-tree {base} {branch} produced no tree oid")
        return tree_oid

    def add_worktree_for_tree(
        self,
        repo_root: Path,
        home: Path,
        tree_oid: str,
        *,
        parent: str,
        second_parent: str | None = None,
    ) -> None:
        """Story 51.1: wraps ``tree_oid`` in a throwaway commit -- pinned
        ``user.name``/``user.email``/``commit.gpgsign=false`` via ``-c``
        flags, mirroring ``is_branch_merged``'s own ``commit-tree``
        discipline exactly -- with ``parent`` as its first parent (and
        ``second_parent`` when supplied, mirroring GitHub's merge commit),
        then checks it out DETACHED at ``home`` (``git worktree add --detach``,
        mirroring ``add_worktree``'s own invocation style). The synthetic
        commit is never referenced by any branch or tag; it exists solely
        so ``home`` has a commit-ish to check out."""
        commit_args = [
            "git",
            "-C",
            str(repo_root),
            "-c",
            "user.name=marshal-land-verify",
            "-c",
            "user.email=marshal-land-verify@localhost",
            "-c",
            "commit.gpgsign=false",
            "commit-tree",
            tree_oid,
            "-p",
            parent,
        ]
        if second_parent is not None:
            commit_args.extend(["-p", second_parent])
        commit_args.extend(["-m", "marshal merge-tree preview (not a real commit)"])
        git_env, ephem_tmp = _ephemeral_git_object_env_for(repo_root)
        try:
            commit_result = _run(commit_args, env=git_env)
            if commit_result.returncode != 0:
                raise VcsCommandError(
                    f"cannot build the merge-tree preview commit for tree "
                    f"{tree_oid} onto {parent}: {commit_result.stderr.strip()}"
                )
            synthetic_sha = commit_result.stdout.strip()

            add_result = _run(
                ["git", "-C", str(repo_root), "worktree", "add", "--detach", str(home), synthetic_sha],
                timeout_s=_GIT_CHECKOUT_TIMEOUT_S,
                env=git_env,
            )
            if add_result.returncode != 0:
                raise VcsCommandError(
                    f"git worktree add --detach {home} {synthetic_sha} failed: {add_result.stderr.strip()}"
                )
        except BaseException:
            shutil.rmtree(ephem_tmp, ignore_errors=True)
            raise
        _discard_preview_ephemeral_object_dir(home)
        try:
            alternates_file = _register_preview_alternate(repo_root, ephem_tmp / "objects")
            _PREVIEW_EPHEMERAL_OBJECT_DIRS[home.resolve()] = (ephem_tmp, alternates_file)
        except BaseException:
            remove_result = _run(
                ["git", "-C", str(repo_root), "worktree", "remove", "--force", str(home)],
                timeout_s=_GIT_CHECKOUT_TIMEOUT_S,
            )
            if remove_result.returncode != 0:
                raise VcsCommandError(
                    f"git worktree remove --force {home} failed after alternates registration error: "
                    f"{remove_result.stderr.strip()}"
                ) from None
            shutil.rmtree(ephem_tmp, ignore_errors=True)
            raise

    def _paths_changed_between(self, repo_root: Path, old_sha: str, new_sha: str) -> frozenset[str]:
        """Every path ``git diff`` names between two commits (Story 68.1). ``--no-renames`` so a
        rename reports BOTH ends -- the default would list only the new name and hide a deletion
        outside the written set -- and ``-z`` so no path is ever quoted or split."""
        result = _run(["git", "-C", str(repo_root), "diff", "--name-only", "--no-renames", "-z", old_sha, new_sha])
        if result.returncode != 0:
            raise VcsCommandError(f"git diff --name-only {old_sha} {new_sha} failed: {result.stderr.strip()}")
        return frozenset(name for name in result.stdout.split("\0") if name)

    def commit_paths_onto_remote_tip(
        self,
        repo_root: Path,
        *,
        remote: VcsRef,
        ref: VcsRef,
        writes: tuple[tuple[str, str], ...],
        message: Redacted,
        preflight_skip_reason: Redacted | None = None,
    ) -> str:
        """CAP-5: publish path writes onto ``refs/remotes/<remote>/<ref>`` from a throwaway
        detached worktree. Never checks out or commits in ``repo_root``. The tip is read by
        its full refname (Story 60.1 review): the short ``<remote>/<ref>`` resolves to a local
        branch or tag of that name first, and this path PUSHES -- it published a shadow's
        unverified commit onto the remote's branch in review.

        Story 68.1 (CAP-277): with ``preflight_skip_reason`` set, the push carries the
        ``pre-push`` hook's journaled opt-out (the way ``push`` does for Story 57.1) -- but
        only for a commit this method has checked: every written path is a normalized path
        under a station's initiative folder (refused before any write or fetch otherwise), and
        ``git diff --name-only <tip> <new>`` names nothing outside the written set (refused
        before any push otherwise). The opt-out is set for that one ``git push`` through the
        POSIX ``env`` utility, never process-wide; where ``env`` is absent the push runs the
        preflight. Without a reason the push is byte-identical to what it always was.

        Story 82.9 (AD-34): ``message`` and ``preflight_skip_reason`` are ``Redacted`` and
        ``remote``/``ref`` are ``VcsRef``; a bare ``str`` for any of them raises ``TypeError``
        before any git invocation.

        Story 86.4 (CAP-277): when fetch/build/push loses a race to a concurrent publish on
        ``origin/main``, retry up to three times (re-fetch, rebuild, re-push) before raising."""
        remote_name = _require_vcs_ref(remote, "remote")
        ref_name = _require_vcs_ref(ref, "ref")
        checked_message = _require_redacted(message, "message")
        skip_reason = (
            _require_redacted(preflight_skip_reason, "preflight_skip_reason").text
            if preflight_skip_reason is not None
            else None
        )
        if not writes:
            raise VcsCommandError("commit_paths_onto_remote_tip requires at least one write, got none")
        if skip_reason is not None:
            if not skip_reason.strip():
                raise VcsCommandError(
                    "refusing the preflight opt-out: the reason is empty, and every opt-out names its story"
                )
            outside = sorted(rel for rel, _text in writes if not _is_planning_artifact_path(rel))
            if outside:
                raise VcsCommandError(
                    f"refusing the preflight opt-out: written path(s) {outside!r} are not normalized {_FENCE_PLACE}"
                )
        last_error: VcsCommandError | None = None
        for attempt in range(1, _COMMIT_PATHS_ONTO_REMOTE_TIP_MAX_ATTEMPTS + 1):
            try:
                return self._commit_paths_onto_remote_tip_once(
                    repo_root,
                    remote_name=remote_name,
                    ref_name=ref_name,
                    writes=writes,
                    checked_message=checked_message,
                    skip_reason=skip_reason,
                )
            except VcsCommandError as exc:
                last_error = exc
                if (
                    not _publish_rejection_is_non_fast_forward(exc)
                    or attempt >= _COMMIT_PATHS_ONTO_REMOTE_TIP_MAX_ATTEMPTS
                ):
                    raise
                _LOGGER.info(
                    "commit_paths_onto_remote_tip non-fast-forward on attempt %s/%s: %s",
                    attempt,
                    _COMMIT_PATHS_ONTO_REMOTE_TIP_MAX_ATTEMPTS,
                    exc,
                )
        assert last_error is not None
        raise last_error

    def _commit_paths_onto_remote_tip_once(
        self,
        repo_root: Path,
        *,
        remote_name: str,
        ref_name: str,
        writes: tuple[tuple[str, str], ...],
        checked_message: Redacted,
        skip_reason: str | None,
    ) -> str:
        def apply(tmp_path: Path) -> tuple[str, ...]:
            for rel, content in writes:
                dest = tmp_path / rel
                try:
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    dest.write_text(content, encoding="utf-8")
                except OSError as exc:
                    raise VcsCommandError(f"cannot write {dest} in the publish worktree: {exc}") from exc
            return tuple(rel for rel, _content in writes)

        return self._publish_onto_remote_tip_once(
            repo_root,
            remote_name=remote_name,
            ref_name=ref_name,
            apply=apply,
            checked_message=checked_message,
            skip_reason=skip_reason,
        )

    def _publish_onto_remote_tip_once(
        self,
        repo_root: Path,
        *,
        remote_name: str,
        ref_name: str,
        apply: Callable[[Path], tuple[str, ...]],
        checked_message: Redacted,
        skip_reason: str | None,
    ) -> str:
        """One fetch, build and push of the commit ``apply`` makes in a throwaway detached worktree of the remote
        tip: ``apply`` writes there and returns the repo-relative paths it wrote, which the commit names."""
        self.fetch(repo_root, remote_name, ref_name)
        tip_ref = f"{remote_tracking_ref(ref_name, remote_name)}^{{commit}}"
        tip_result = _run(["git", "-C", str(repo_root), "rev-parse", "--verify", "--end-of-options", tip_ref])
        if tip_result.returncode != 0:
            raise VcsCommandError(f"cannot resolve {remote_name}/{ref_name} after fetch: {tip_result.stderr.strip()}")
        old_sha = tip_result.stdout.strip()

        try:
            tmp_path = Path(tempfile.mkdtemp(prefix="marshal-promote-"))
            tmp_path.rmdir()
        except OSError as exc:
            # Story 68.1 review: a full disk or a bad TMPDIR is a publish failure the caller journals
            # (AD-6), never a raw OSError that leaves its INTENT unpaired.
            raise VcsCommandError(f"cannot create the scratch directory for the publish worktree: {exc}") from exc
        try:
            add_result = _run(
                [
                    "git",
                    "-C",
                    str(repo_root),
                    "worktree",
                    "add",
                    "--detach",
                    str(tmp_path),
                    old_sha,
                ],
                timeout_s=_GIT_CHECKOUT_TIMEOUT_S,
            )
            if add_result.returncode != 0:
                raise VcsCommandError(
                    f"git worktree add --detach {tmp_path} {old_sha} failed: {add_result.stderr.strip()}"
                )
            written_rels = apply(tmp_path)
            if skip_reason is not None:
                outside = sorted(rel for rel in written_rels if not _is_planning_artifact_path(rel))
                if outside:
                    raise VcsCommandError(
                        "refusing the preflight opt-out: written path(s) "
                        f"{outside!r} are not normalized {_FENCE_PLACE}; nothing was "
                        "committed or pushed"
                    )
            new_sha = self.commit_paths(tmp_path, tuple(tmp_path / rel for rel in written_rels), checked_message)
            ancestor = _run(
                [
                    "git",
                    "-C",
                    str(repo_root),
                    "merge-base",
                    "--is-ancestor",
                    old_sha,
                    new_sha,
                ]
            )
            if ancestor.returncode != 0:
                raise VcsCommandError(
                    f"{new_sha} is not a descendant of {remote_name}/{ref_name} ({old_sha}); refusing to push a non-fast-forward"
                )
            push_args = [
                "git",
                "-C",
                str(repo_root),
                "push",
                remote_name,
                f"{new_sha}:refs/heads/{ref_name}",
            ]
            if skip_reason is not None:
                written = frozenset(written_rels)
                stray = sorted(self._paths_changed_between(repo_root, old_sha, new_sha) - written)
                if stray:
                    raise VcsCommandError(
                        f"refusing the preflight opt-out: {new_sha} names path(s) {stray!r} outside "
                        f"the written set {sorted(written)!r}; nothing was pushed"
                    )
                # The pre-push hook's journaled opt-out, set for this one git process only
                # (the process port takes no environment, so the POSIX `env` utility carries
                # it -- see `push`, Story 57.1). Where `env` does not exist (win-64), the push
                # goes through the preflight instead -- slower, never unchecked.
                if shutil.which("env") is not None:
                    reason = _preflight_skip_reason_text(new_sha, written, skip_reason)
                    push_args = [
                        "env",
                        "PYFORGE_PREFLIGHT_SKIP=1",
                        f"PYFORGE_PREFLIGHT_SKIP_REASON={reason}",
                        *push_args,
                    ]
            push_result = _run(push_args, timeout_s=_GIT_FETCH_TIMEOUT_S)
            if push_result.returncode != 0:
                raise VcsCommandError(
                    f"git push {remote_name} {new_sha}:refs/heads/{ref_name} failed: {push_result.stderr.strip()}"
                )
            return new_sha
        finally:
            try:
                remove_result = _run(
                    [
                        "git",
                        "-C",
                        str(repo_root),
                        "worktree",
                        "remove",
                        "--force",
                        str(tmp_path),
                    ],
                    timeout_s=_GIT_CHECKOUT_TIMEOUT_S,
                )
                removed = remove_result.returncode == 0
            except VcsCommandError:
                removed = False
            if not removed:
                shutil.rmtree(tmp_path, ignore_errors=True)
                try:
                    _run(["git", "-C", str(repo_root), "worktree", "prune"])
                except VcsCommandError:
                    pass

    def commit_onto_remote_tip(
        self,
        repo_root: Path,
        *,
        remote: VcsRef,
        ref: VcsRef,
        write: Callable[[Path], object],
        message: Redacted,
        preflight_skip_reason: Redacted | None = None,
    ) -> str:
        """Marshal Story 139.6 (CAP-229, CAP-233): ``commit_paths_onto_remote_tip`` for a write marshal does not
        compute itself -- the ticket tree's own ``mark``. ``write`` is called with the throwaway detached worktree of
        the fetched remote tip and writes there (it may raise; nothing is then committed or pushed, the worktree is
        removed and the exception goes to the caller unchanged); every path ``git status`` then names in that
        worktree is committed, and the commit is fast-forward-pushed to ``refs/heads/<ref>``. A write that changes
        nothing raises ``VcsCommandError`` before any commit. With ``preflight_skip_reason`` every changed path must
        pass the publish fence (``_is_planning_artifact_path``), checked after the write and before
        the commit, and the commit's diff against the tip must name nothing else -- the same checks and the same
        journaled opt-out as ``commit_paths_onto_remote_tip``. A push lost to a concurrent publish re-fetches and
        calls ``write`` again on the new tip, up to three times. Never touches ``repo_root``'s working tree, index or
        local branches."""
        remote_name = _require_vcs_ref(remote, "remote")
        ref_name = _require_vcs_ref(ref, "ref")
        checked_message = _require_redacted(message, "message")
        skip_reason = (
            _require_redacted(preflight_skip_reason, "preflight_skip_reason").text
            if preflight_skip_reason is not None
            else None
        )
        if skip_reason is not None and not skip_reason.strip():
            raise VcsCommandError(
                "refusing the preflight opt-out: the reason is empty, and every opt-out names its story"
            )

        def apply(tmp_path: Path) -> tuple[str, ...]:
            write(tmp_path)
            status = _run(
                ["git", "-C", str(tmp_path), "status", "--porcelain=v1", "-z", "--untracked-files=all"],
            )
            if status.returncode != 0:
                raise VcsCommandError(f"git status in the publish worktree failed: {status.stderr.strip()}")
            changed = tuple(sorted(_porcelain_z_all_paths(status.stdout)))
            if not changed:
                raise VcsCommandError("the write changed nothing on the remote tip; nothing was committed or pushed")
            return changed

        last_error: VcsCommandError | None = None
        for attempt in range(1, _COMMIT_PATHS_ONTO_REMOTE_TIP_MAX_ATTEMPTS + 1):
            try:
                return self._publish_onto_remote_tip_once(
                    repo_root,
                    remote_name=remote_name,
                    ref_name=ref_name,
                    apply=apply,
                    checked_message=checked_message,
                    skip_reason=skip_reason,
                )
            except VcsCommandError as exc:
                last_error = exc
                if (
                    not _publish_rejection_is_non_fast_forward(exc)
                    or attempt >= _COMMIT_PATHS_ONTO_REMOTE_TIP_MAX_ATTEMPTS
                ):
                    raise
                _LOGGER.info(
                    "commit_onto_remote_tip non-fast-forward on attempt %s/%s: %s",
                    attempt,
                    _COMMIT_PATHS_ONTO_REMOTE_TIP_MAX_ATTEMPTS,
                    exc,
                )
        assert last_error is not None
        raise last_error

    def line_blame_facts(
        self,
        *,
        repo_root: Path,
        path: str,
        worktree: Path | None = None,
        ref: str | None = None,
    ) -> dict[int, tuple[str, int]]:
        """Story 89.1 / 94.1: porcelain blame — every committed line carries its commit's time."""
        if (worktree is None) == (ref is None):
            raise VcsCommandError("line_blame_facts requires exactly one of worktree or ref")
        if worktree is not None:
            cmd = ["git", "-C", str(worktree), "blame", "--porcelain", "--", path]
        else:
            assert ref is not None
            cmd = ["git", "-C", str(repo_root), "blame", "--porcelain", ref, "--", path]
        result = _run(cmd)
        if result.returncode != 0:
            raise VcsCommandError(f"git blame failed for {path!r}: {result.stderr.strip()}")
        return _parse_blame_porcelain(result.stdout)


_UNCOMMITTED_BLAME_SHA = "0" * 40


def _parse_blame_porcelain(text: str) -> dict[int, tuple[str, int]]:
    """Map 1-based line numbers to (sha, committer_time).

    ``git blame --porcelain`` repeats commit metadata only on the first line of
    each commit in file order; later lines of the same commit are bare headers.
    Cache ``committer-time`` by sha (Story 94.1). Committed lines whose time
    cannot be read are omitted — never stored as time 0.
    """
    facts: dict[int, tuple[str, int]] = {}
    commit_times: dict[str, int] = {}
    shas_missing_time: set[str] = set()
    lines = text.splitlines()
    index = 0
    while index < len(lines):
        header = lines[index]
        index += 1
        if not header or header.startswith("\t"):
            continue
        parts = header.split()
        if len(parts) < 3:
            continue
        sha, _orig, final_line_s = parts[0], parts[1], parts[2]
        try:
            final_line = int(final_line_s)
        except ValueError:
            continue
        block_time: int | None = None
        saw_metadata = False
        while index < len(lines):
            line = lines[index]
            if line.startswith("\t"):
                index += 1
                break
            saw_metadata = True
            if line.startswith("committer-time "):
                try:
                    block_time = int(line.split()[1])
                except IndexError, ValueError:
                    block_time = None
            index += 1
        if block_time is not None:
            commit_times[sha] = block_time
        elif saw_metadata and sha != _UNCOMMITTED_BLAME_SHA:
            shas_missing_time.add(sha)
        if sha in shas_missing_time:
            continue
        if sha == _UNCOMMITTED_BLAME_SHA:
            facts[final_line] = (sha, block_time if block_time is not None else 0)
            continue
        if sha not in commit_times:
            continue
        facts[final_line] = (sha, commit_times[sha])
    return facts
