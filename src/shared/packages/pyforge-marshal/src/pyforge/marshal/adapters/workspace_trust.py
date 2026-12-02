"""A dispatch profile's workspace trust: AD-11 write target (e) (marshal Story 136.2, spec-pyforge-marshal CAP-306 as
amended 2026-11-30; operator rulings D34, D38 and D47; Story 136.7's lock).

A harness may keep a list of the folders it trusts: agy 1.1.19 loaded the session's deny hook only in a folder on it and
blocked on an interactive dialog in any other; agy 1.5.22 in print mode does neither, and ruling D79 keeps the write
all the same, beside the pre-launch hook listing that shows the hook loads. A profile that declares
``[workspace_trust]`` names the JSON file and list key that hold its trust list, and ``trust_dispatch_worktree`` adds
exactly the path ``dispatch_worktree_path()`` returns for this run, once:

- **What it refuses, writing nothing.** A target that is not that path (the provisioned worktree sits elsewhere); the
  home directory; the primary checkout; the loop-home root ``pyforge.core.loop_home.loop_home_root()`` answers; a
  path-component ancestor of the run's worktree (an element of ``Path.parents``, never a string prefix, so
  ``...-136-2`` is neither a prefix of ``...-136-20`` nor matched by it). Every comparison is of resolved paths.
- **The settings file.** A leading ``~`` expands against ``HOME``; a path still relative after that, a missing file or
  a directory refuses before the lock, so the lock's ``mkdir`` never creates a directory.
- **The write, under a lock.** ``FsPort.acquire_advisory_lock`` on the settings file (Story 136.7's primitive: one
  holder at a time) is held across the read, the write and the read-back. The path is added once, never when it is
  there; the previous file is kept beside it (``<file>.bak``, as ``seed-claude-consent`` keeps ``~/.claude.json``);
  the write is atomic; no entry already there is changed or removed; a malformed file is left untouched.
- **It fails closed.** When the lock is not acquired, the file is missing or malformed, or the path is not in the
  list after the write, the result names the reason and the caller refuses the dispatch (``MRS-DISP-003``).

``recheck_trust`` reads the list once more, without the lock, as the caller's last step before the launch. Residual
risk, accepted (AD-11 target (e)): a writer that takes no lock -- agy itself, another tool, a hand edit -- can still
drop the entry after that re-read.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

from pyforge.core.errors import PyforgeError
from pyforge.core.loop_home import loop_home_root

from ..core.harness_profile import WorkspaceTrust
from ..ports.fs import FsPort
from .fs_local import FsError

#: How long the trust step waits for another dispatch's write before refusing.
TRUST_LOCK_TIMEOUT_S = 10.0

OUTCOME_ADDED = "added"
OUTCOME_ALREADY_PRESENT = "already-present"
OUTCOME_REFUSED = "refused"


@dataclass(frozen=True)
class TrustResult:
    """One trust step's outcome, journaled whole in the run's journal."""

    worktree: str
    settings_file: str
    outcome: str
    reason: str = ""

    @property
    def ok(self) -> bool:
        return self.outcome != OUTCOME_REFUSED

    def journal_payload(self) -> dict[str, object]:
        payload: dict[str, object] = {
            "worktree_path": self.worktree,
            "settings_file": self.settings_file,
            "outcome": self.outcome,
        }
        if self.reason:
            payload["reason"] = self.reason
        return payload


class _Malformed(PyforgeError, Exception):
    """The settings file is not a JSON object whose list key holds a list of strings."""


def settings_path(trust: WorkspaceTrust) -> Path:
    """The declared settings file with a leading ``~`` expanded against ``HOME``."""
    return Path(trust.settings_file).expanduser()


def _target_refusal(fs: FsPort, target: Path, dispatch_path: Path, repo_root: Path) -> str | None:
    """Why ``target`` may not be trusted for this run, or ``None`` when it is exactly the run's dispatch worktree."""
    resolved = fs.resolve_path(target)
    expected = fs.resolve_path(dispatch_path)
    forbidden: list[tuple[str, Path]] = [("the primary checkout", fs.resolve_path(repo_root))]
    try:
        forbidden.insert(0, ("the home directory", fs.resolve_path(Path.home())))
    except RuntimeError:
        pass
    try:
        forbidden.append(("the loop-home root", fs.resolve_path(loop_home_root())))
    except RuntimeError:
        pass
    for label, path in forbidden:
        if resolved == path:
            return f"refusing to trust {label} {str(resolved)!r}"
    if resolved in expected.parents:
        return f"refusing to trust {str(resolved)!r}, a path-component ancestor of the run's worktree"
    if resolved != expected:
        return (
            f"the run's worktree is provisioned at {str(resolved)!r}, not at its dispatch path {str(expected)!r}; "
            "only that exact path is trusted"
        )
    return None


def _read_list(fs: FsPort, path: Path, list_key: str) -> tuple[dict[str, object], list[str]]:
    """The settings document and its trust list; a missing key reads as an empty list. Raises ``_Malformed``."""
    text = fs.read_text(path)
    if text is None:
        raise _Malformed(f"the settings file {str(path)!r} does not exist")
    try:
        document = json.loads(text)
    except json.JSONDecodeError as exc:
        raise _Malformed(f"the settings file {str(path)!r} is not valid JSON: {exc}") from exc
    if not isinstance(document, dict):
        raise _Malformed(f"the settings file {str(path)!r} is not a JSON object")
    entries = document.get(list_key, [])
    if not isinstance(entries, list) or not all(isinstance(entry, str) for entry in entries):
        raise _Malformed(f"{list_key!r} in {str(path)!r} is not a list of paths")
    return document, list(entries)


def _listed(fs: FsPort, entries: list[str], target: Path) -> bool:
    return any(fs.resolve_path(Path(entry)) == target for entry in entries)


def trust_dispatch_worktree(
    fs: FsPort,
    trust: WorkspaceTrust,
    *,
    worktree: Path,
    dispatch_path: Path,
    repo_root: Path,
    lock_timeout_s: float = TRUST_LOCK_TIMEOUT_S,
) -> TrustResult:
    """Add ``dispatch_path`` to the profile's trust list once (see the module docstring); never raises on I/O."""
    settings = settings_path(trust)

    def refused(reason: str) -> TrustResult:
        return TrustResult(str(worktree), str(settings), OUTCOME_REFUSED, reason)

    try:
        refusal = _target_refusal(fs, worktree, dispatch_path, repo_root)
        if refusal is not None:
            return refused(refusal)
        target = fs.resolve_path(dispatch_path)
        if not settings.is_absolute():
            return refused(f"the settings file {trust.settings_file!r} is not absolute after '~' expansion")
        if not fs.exists(settings) or fs.is_dir(settings):
            return refused(f"the settings file {str(settings)!r} does not exist as a file; nothing was created")
        lock = fs.acquire_advisory_lock(settings, timeout_s=lock_timeout_s)
    except FsError as exc:
        return refused(f"cannot take the settings file's lock or read its path: {exc}")
    try:
        try:
            document, entries = _read_list(fs, settings, trust.list_key)
        except _Malformed as exc:
            return refused(f"{exc}; it is left untouched")
        if _listed(fs, entries, target):
            return TrustResult(str(target), str(settings), OUTCOME_ALREADY_PRESENT)
        document[trust.list_key] = [*entries, str(target)]
        fs.copy_file(settings, settings.with_name(settings.name + ".bak"))
        fs.write_text_atomic(settings, json.dumps(document, indent=2, ensure_ascii=False) + "\n")
        try:
            _document, written = _read_list(fs, settings, trust.list_key)
        except _Malformed as exc:
            return refused(f"the read-back failed: {exc}")
        if not _listed(fs, written, target):
            return refused(f"{str(target)!r} is not in {trust.list_key!r} after the write")
        return TrustResult(str(target), str(settings), OUTCOME_ADDED)
    except FsError as exc:
        return refused(f"cannot write the settings file: {exc}")
    finally:
        fs.release_advisory_lock(lock)


def recheck_trust(fs: FsPort, trust: WorkspaceTrust, *, dispatch_path: Path) -> str | None:
    """The launch's last check: why the run's worktree is no longer trusted, or ``None`` when it still is."""
    settings = settings_path(trust)
    try:
        _document, entries = _read_list(fs, settings, trust.list_key)
        target = fs.resolve_path(dispatch_path)
        if _listed(fs, entries, target):
            return None
    except (_Malformed, FsError) as exc:
        return f"the re-check right before the launch could not read the trust list: {exc}"
    return f"{str(target)!r} is no longer in {trust.list_key!r} of {str(settings)!r} at the re-check before the launch"
