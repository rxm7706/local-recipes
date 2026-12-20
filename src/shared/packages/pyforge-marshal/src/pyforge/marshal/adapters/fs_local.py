"""``LocalFs`` -- the sole implementation of ``ports.FsPort`` (Story 1.4,
AD-4/AD-11), over ``os``/``pathlib``. Every write is
temp-path-then-``os.replace`` (atomic on the same filesystem), mirroring
``adapters/harness_bmadloop.py::write_policy_toml``'s and
``cli/config.py::materialize``'s own idiom, generalized from
the retired switch launcher's hardcoded ``_bmad-output/*`` paths to plain
``Path`` arguments.

Story 1.5 adds ``ensure_dir``/``remove_empty_dir``, porting
the retired switch launcher's ``ensure_tier3_backlink``'s ``mkdir(parents=True,
exist_ok=True)``/empty-dir-removal primitives the same way.

Story 1.6 adds ``resolve_path`` -- a thin wrapper over
``pathlib.Path.resolve()`` (non-strict by default, so it never requires
``path`` to exist), with the same "wrap OSError into FsError" convention as
every other method here -- and ``exists``, a thin wrapper over
``pathlib.Path.exists()`` with the same suppress-OSError-to-``False``
convention as ``is_dir``.

Story 1.7 adds ``copy_file`` -- real-bytes ``shutil.copy2`` (preserves
mtime/permissions), not the temp-file-then-``os.replace`` dance the other
writers here use: seeding a gitignored adapter config is a plain
copy-when-absent (the caller already checked absence), not a repoint of a
name already in use by a live reader.

Story 2.6 adds ``write_redacted_atomic`` -- ``ports.record.RecordPort``'s
sole implementation (AD-34). It delegates entirely to ``write_text_atomic``:
no new write mechanics, only a type boundary that accepts a
``core.egress.Redacted`` payload instead of a bare ``str``.

Story 3.1 adds ``append_line``/``create_dir_exclusive`` -- AD-30's/AD-25's
physical protocols, both genuinely new write mechanics (a raw ``os.write()``
on an ``O_APPEND`` descriptor; a bare ``mkdir()``), unlike every prior
method added here since Story 1.4, which all delegate to or vary the same
temp-file-then-``os.replace`` idiom. It also adds
``DirectoryAlreadyExistsError``, a distinguishable ``FsError`` subtype for
``create_dir_exclusive``'s collision case.

Story 4.9 adds ``acquire_advisory_lock``/``release_advisory_lock`` (AD-42,
``ports.fs.AdvisoryLock``): a POSIX ``fcntl.flock`` on a sibling ``.lock``
file, held open for the ``AdvisoryLock``'s own lifetime -- another genuinely
new primitive (this package's first use of ``fcntl``), not a variant of the
temp-file-then-``os.replace`` idiom every write method above uses. Every
marshal lock rides this one pair (promotion, the ledger and deferred-work
writes, the probe and smoke records, the drain's cycle lock, the seed kit),
not ``run_promote`` alone. Story 136.7 makes it admit one holder at a time:
release unlinks the sidecar while it still holds the lock, and only when the
path still names the held file; acquire re-checks that the path still names
the file it locked and, when it does not, closes and reopens the sidecar
within the same deadline. ``fcntl`` is imported only off win32, where
acquire refuses, so the module imports on win-64 (DW-FU-4-9).

Story 82.4 adds ``open_append``/``append_held``/``held_file_state``/
``close_append`` (``ports.fs.AppendHandle``/``HeldFileState``, DW-FU-3-4-8):
``append_line``'s AD-30 write protocol on ONE descriptor held for the
handle's life, opened without ``O_CREAT`` so a removed file is never
recreated, plus an ``fstat``-versus-``stat`` comparison of the held file with
whatever its path names now -- the supervisor's tamper check. The same
"descriptor held open across calls, closed by an explicit release" shape as
``AdvisoryLock``.
"""

from __future__ import annotations

import errno
import os
import shutil
import stat
import sys
import threading
import time
from pathlib import Path

if sys.platform != "win32":
    import fcntl

from pyforge.core.atomic_write import atomic_write_text
from pyforge.core.errors import PyforgeError

from ..core.egress import Redacted
from ..ports.fs import AdvisoryLock, AppendHandle, HeldFileState


class FsError(PyforgeError, Exception):
    """Raised by any ``LocalFs`` method on I/O failure -- reads and writes
    alike (review finding: the class began life as ``FsWriteError``, a
    misnomer once ``read_text``/``read_symlink_target`` raised it too): an
    unreadable or undecodable path (other than simple absence), an
    unwritable parent directory, or a ``repoint_symlink_atomic`` target that
    is a real file/directory rather than a symlink. Never lets a raw
    ``OSError`` or ``UnicodeDecodeError`` escape this module.

    Story 14.3, SPEC-pyforge-core CAP-5: gains ``PyforgeError`` as an
    additional base -- ``Exception`` stays in the MRO."""


class DirectoryAlreadyExistsError(FsError):
    """Raised by ``create_dir_exclusive`` when ``path`` already exists
    (Story 3.1, AD-25): ``mkdir`` is exclusive by definition, so a run
    directory collision is a hard finding, never an append. A distinguishable
    ``FsError`` subtype -- not folded into the generic message -- so a
    caller can structurally tell a collision apart from any other I/O
    failure, matching ``remove_empty_dir``'s own "safe refusal vs. real
    failure" split."""


class FsSyncError(FsError):
    """The line is on disk and the following ``fsync`` failed. A retry must
    not append it again."""


# Story 4.9: fcntl.flock has no timeout parameter, so
# acquire_advisory_lock polls with a short sleep between LOCK_NB attempts
# instead -- mirrors this package's own "never an unbounded block"
# convention (every ProcessPort.run call already carries an explicit
# timeout). Short enough that a real acquisition (the common case) is not
# meaningfully delayed, long enough not to busy-loop.
_ADVISORY_LOCK_POLL_INTERVAL_S = 0.05


def _path_names_held_file(fd: int, path: Path) -> bool:
    """Story 136.7 (AD-42): whether ``path`` still names the file ``fd``
    holds, by device and inode. ``False`` when the path is gone; any other
    ``OSError`` from either stat propagates to the caller."""
    held = os.fstat(fd)
    try:
        current = os.stat(path)
    except FileNotFoundError:
        return False
    return (held.st_dev, held.st_ino) == (current.st_dev, current.st_ino)


def _tmp_sibling(path: Path) -> Path:
    """A pid+thread-id-suffixed temp path beside ``path``: no two LIVE
    writers can ever share this name (same pid + same native thread id is
    the same thread). A stale leftover CAN reuse the name after pid
    recycling, so ``repoint_symlink_atomic`` -- the SOLE remaining caller
    since Story 14.2, CAP-2 -- unlinks any pre-existing file at this path
    before creating its symlink there. ``write_text_atomic`` no longer uses
    this naming scheme at all: it delegates to the shared, ``mkstemp``-based
    ``pyforge.core.atomic_write_text``, whose collision-free temp names make
    this pid+thread-id/pre-unlink dance unnecessary for content writes."""
    return path.with_name(f".{path.name}.tmp.pid{os.getpid()}.t{threading.get_native_id()}")


class LocalFs:
    """Sole implementation of BOTH ``ports.FsPort`` and -- since Story 2.6 --
    the egress-classified ``ports.RecordPort`` (``write_redacted_atomic``).

    That dual role is deliberate (one atomic-write mechanism, two typed
    entry points) but it means the AD-34 egress boundary on this class is
    exactly one method call wide: ``write_text_atomic`` reaches the same
    durable sink accepting a bare ``str``. Tracked in ``deferred-work.md``
    (the ``FsPort``/``VcsPort`` classification entry); named here because
    this docstring is where a reader learns what the adapter implements."""

    def read_text(self, path: Path) -> str | None:
        try:
            fd = os.open(path, os.O_RDONLY | os.O_NONBLOCK)
        except FileNotFoundError:
            return None
        except OSError as exc:
            raise FsError(f"cannot read {path}: {exc}") from exc
        try:
            mode = os.fstat(fd).st_mode
            if not stat.S_ISREG(mode):
                raise FsError(f"cannot read {path}: not a regular file")
            with os.fdopen(fd, "r", encoding="utf-8") as handle:
                return handle.read()
        except UnicodeDecodeError as exc:
            raise FsError(f"cannot read {path}: {exc}") from exc
        except OSError as exc:
            raise FsError(f"cannot read {path}: {exc}") from exc

    def write_text_atomic(self, path: Path, content: str) -> None:
        # Story 14.2, CAP-2: delegates to the one shared
        # temp-file-then-`os.replace` primitive (mkstemp-based) --
        # `_tmp_sibling`'s pid+thread-id naming (below) is used ONLY by
        # `repoint_symlink_atomic` now, a different primitive (atomic
        # symlink repoint, not content write) out of this story's scope.
        try:
            atomic_write_text(path, content)
        except OSError as exc:
            raise FsError(f"cannot write {path}: {exc}") from exc

    def read_symlink_target(self, path: Path) -> Path | None:
        # is_symlink() sits INSIDE the try: on Python 3.12 (this package's
        # floor) pathlib propagates a PermissionError from an unsearchable
        # ancestor instead of returning False (review finding).
        try:
            if not path.is_symlink():
                return None
            return Path(os.readlink(path))
        except OSError as exc:
            raise FsError(f"cannot read symlink {path}: {exc}") from exc

    def repoint_symlink_atomic(self, path: Path, target: Path) -> None:
        tmp_path = _tmp_sibling(path)
        try:
            # Mirrors the retired switch launcher's repoint_links: refuse to clobber
            # a real (non-symlink) file/directory -- that would destroy
            # content rather than move a pointer. is_symlink() probes first
            # (lstat, never follows the link), and BOTH probes sit inside
            # the try: on Python 3.12 either raises PermissionError from an
            # unsearchable ancestor, and exists() additionally follows a
            # symlink into its (possibly unreadable) target -- previously
            # the guard ran before the try and escaped as a raw traceback
            # (review finding).
            if not path.is_symlink() and path.exists():
                raise FsError(f"{path} is a real file/directory, not a symlink -- refusing to replace it")
            path.parent.mkdir(parents=True, exist_ok=True)
            if tmp_path.is_symlink() or tmp_path.exists():
                tmp_path.unlink()
            os.symlink(target, tmp_path)
            os.replace(tmp_path, path)  # atomic; replaces any prior symlink in place
        except OSError as exc:
            # The cleanup probe itself must not raise a second, raw
            # exception out of this handler (same 3.12 pathlib class as
            # above); tmp_path is this process's private name, so an
            # unconditional unlink is safe.
            try:
                tmp_path.unlink(missing_ok=True)
            except OSError:
                pass
            raise FsError(f"cannot repoint symlink {path} -> {target}: {exc}") from exc

    def remove_symlink(self, path: Path) -> bool:
        # is_symlink() sits INSIDE the try, mirroring read_symlink_target's
        # own 3.12-pathlib PermissionError caveat (an unsearchable ancestor
        # raises rather than returning False).
        try:
            if not path.is_symlink():
                if path.exists():
                    raise FsError(f"{path} is a real file/directory, not a symlink -- refusing to remove it")
                return False
            path.unlink()
            return True
        except FsError:
            raise
        except OSError as exc:
            raise FsError(f"cannot remove symlink {path}: {exc}") from exc

    def is_dir(self, path: Path) -> bool:
        # Suppress OSError to False (Python 3.13+ pathlib semantics,
        # backported for the 3.12 floor): an unreadable ancestor must report
        # "not a usable directory" through the envelope, not crash raw
        # (review finding). Callers treat False as the safe answer.
        try:
            return path.is_dir()
        except OSError:
            return False

    def ensure_dir(self, path: Path) -> None:
        try:
            path.mkdir(parents=True, exist_ok=True)
        except OSError as exc:
            raise FsError(f"cannot create directory {path}: {exc}") from exc

    def list_dir(self, path: Path) -> tuple[str, ...]:
        """Story 136.4: ``os.listdir``, sorted -- names only, so no entry is followed."""
        try:
            return tuple(sorted(os.listdir(path)))
        except OSError as exc:
            raise FsError(f"cannot list directory {path}: {exc}") from exc

    def exists(self, path: Path) -> bool:
        # Same suppress-OSError-to-False convention as is_dir above: an
        # unreadable ancestor reports "not usably present", never a raw
        # traceback. Follows symlinks (pathlib semantics) -- callers probe
        # read_symlink_target first; see the port docstring.
        try:
            return path.exists()
        except OSError:
            return False

    def resolve_path(self, path: Path) -> Path:
        # strict=False (the default): a broken/dangling target is exactly
        # the violation marshal homes' Tier-3 check exists to name, not an
        # error to raise on -- see this method's own port docstring.
        try:
            return path.resolve()
        except OSError as exc:
            raise FsError(f"cannot resolve {path}: {exc}") from exc

    def remove_empty_dir(self, path: Path) -> bool:
        # Mirrors the retired switch launcher's ensure_tier3_backlink: `any(iterdir())`
        # distinguishes "real but empty" (removed, returns True) from "real
        # and occupied" (left alone, returns False -- not raised, so the
        # caller can tell this safe refusal apart from a real I/O failure
        # structurally, rather than by matching a message string; see
        # ports/fs.py's docstring).
        try:
            if any(path.iterdir()):
                return False
            path.rmdir()
            return True
        except OSError as exc:
            raise FsError(f"cannot remove directory {path}: {exc}") from exc

    def copy_file(self, src: Path, dst: Path) -> None:
        try:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
        except OSError as exc:
            raise FsError(f"cannot copy {src} to {dst}: {exc}") from exc

    def write_redacted_atomic(self, path: Path, payload: Redacted) -> None:
        """``RecordPort``'s sole implementation (Story 2.6): delegates
        entirely to ``write_text_atomic`` -- the same atomic write; the
        only difference is the accepted TYPE (``Redacted``, never a bare
        ``str``), enforced structurally by ``ports/record.py``'s own
        annotation and the AD-34 meta-test. Raises ``TypeError`` if
        ``payload`` is not a ``Redacted`` instance (a contract violation --
        review finding, verified live: without this check, a caller passing
        e.g. a bare ``str`` or ``None`` crashed with a raw
        ``AttributeError`` on ``payload.text``, not the ``FsError``
        contract this method's own docstring promised). ``path`` is guarded
        the same way for the same reason (follow-up review finding, verified
        live: the original guarded only one of the two parameters, so a
        ``str`` path still escaped as ``AttributeError: 'str' object has no
        attribute 'parent'``). A ``Path`` with no file name (``Path("/")``,
        ``Path(".")``) raises ``FsError`` explicitly, upfront (follow-up
        review finding, verified live against the pre-Story-14.2
        ``_tmp_sibling``-based implementation: an empty name reached the
        naming logic and escaped as a raw, uncaught exception rather than
        this method's own ``FsError`` contract). ``write_text_atomic`` now
        delegates to the shared ``pyforge.core.atomic_write_text`` (Story
        14.2, CAP-2), whose ``mkstemp``-based naming derives its temp-file
        prefix from ``path.name`` too -- this guard stays so an empty name
        is still refused with a clear, on-topic ``FsError`` rather than
        whatever lower-level failure the primitive's own naming might
        otherwise surface. Otherwise raises ``FsError`` on failure, identical
        to ``write_text_atomic``."""
        if not isinstance(path, Path):
            raise TypeError(f"path must be a Path, got {path!r}")
        if not isinstance(payload, Redacted):
            # The TYPE only, never the value: a `Redacted` is safe to print
            # but a wrongly-typed payload is exactly the unredacted object
            # this port exists to refuse, and an exception message escapes as
            # a raw traceback (`cli/main.py` catches only SystemExit /
            # KeyboardInterrupt) into the harness log. Review finding.
            raise TypeError(f"payload must be a Redacted instance, got {type(payload).__name__}")
        if not path.name:
            raise FsError(f"cannot write {path}: path has no file name")
        try:
            atomic_write_text(path, payload.text, mode=0o600, durable=True)
        except OSError as exc:
            raise FsError(f"cannot write {path}: {exc}") from exc

    def append_line(self, path: Path, line: str, *, fsync: bool) -> None:
        """AD-30's one serialized append protocol (Story 3.1): a single
        ``os.write()`` of ``line``'s UTF-8 bytes plus a trailing newline, on
        a descriptor opened ``O_WRONLY | O_APPEND | O_CREAT`` (mode
        ``0o666``, matching ``_tmp_sibling``'s existing mode), ``fsync``ed
        only when ``fsync=True``, then closed -- no buffered stream
        (``open()``/``fdopen()``) is held open across the call, so two
        uncoordinated writers targeting the same path can never interleave a
        partial line. Does NOT create ``path``'s parent directory (unlike
        ``write_text_atomic``): a missing run directory is a real
        precondition failure here, not something to auto-create around (see
        ``create_dir_exclusive``).

        Raises ``FsError`` if ``line`` contains an embedded newline (review
        finding: this primitive's entire contract is "one physical line per
        call" -- a caller-supplied string that already contains ``\\n``
        would silently split into multiple physical lines with no error) or
        if the OS reports a short write (review finding: POSIX permits
        ``write()`` to consume fewer bytes than requested even for a regular
        file; retrying the remainder would risk a second, unretried writer's
        complete line landing in between the two partial writes of this
        call, which is worse than failing loudly -- so a short write is
        surfaced as a hard failure instead, never silently completed or
        silently truncated).

        This method's concurrency guarantee is a LOCAL-filesystem property
        of ``O_APPEND`` (POSIX write(2)); it is not guaranteed atomic on
        every network filesystem (e.g. classic NFS), where two writers can
        still interleave. Marshal's canonical Tier-3 store is a local path
        on the host running the loop home (review finding: this caveat was
        previously undocumented)."""
        if "\n" in line:
            raise FsError(f"cannot append to {path}: line must not contain an embedded newline")
        try:
            fd = os.open(path, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o666)
            try:
                data = (line + "\n").encode("utf-8")
                written = os.write(fd, data)
                if written != len(data):
                    raise OSError(
                        f"short write: wrote {written} of {len(data)} bytes -- "
                        "never retried (see this method's own docstring)"
                    )
                if fsync:
                    try:
                        os.fsync(fd)
                    except OSError as exc:
                        raise FsSyncError(f"{path} written but not synced") from exc
            finally:
                os.close(fd)
        except OSError as exc:
            raise FsError(f"cannot append to {path}: {exc}") from exc

    def open_append(self, path: Path) -> AppendHandle:
        """Story 82.4: one ``os.open(path, O_WRONLY | O_APPEND)`` whose
        descriptor lives until ``close_append``. No ``O_CREAT`` (unlike
        ``append_line``): the journal's one long-lived writer must never
        paper over a removed journal by recreating it. A NUL in ``path``
        raises a plain ``ValueError`` out of ``os.open``, which -- like every
        other method here -- is let through rather than translated. Python's
        descriptors are non-inheritable by default, so the held descriptor
        never leaks into a child the supervisor spawns."""
        try:
            fd = os.open(path, os.O_WRONLY | os.O_APPEND)
        except OSError as exc:
            raise FsError(f"cannot open {path} for appending: {exc}") from exc
        return AppendHandle(path=path, handle=fd)

    def append_held(self, handle: AppendHandle, line: str, *, fsync: bool) -> None:
        """Story 82.4: ``append_line``'s protocol -- same embedded-newline and
        short-write guards, same single ``os.write()`` -- on the descriptor
        ``handle`` holds. Writes to the file the handle was opened on, which
        keeps accepting appends after its path was replaced, truncated or made
        read-only (that is the point of holding it)."""
        path = handle.path
        if "\n" in line:
            raise FsError(f"cannot append to {path}: line must not contain an embedded newline")
        fd = handle.handle
        if not isinstance(fd, int):
            raise FsError(f"cannot append to {path}: not an open append handle")
        try:
            data = (line + "\n").encode("utf-8")
            written = os.write(fd, data)
            if written != len(data):
                raise OSError(
                    f"short write: wrote {written} of {len(data)} bytes -- never retried (see append_line's docstring)"
                )
            if fsync:
                os.fsync(fd)
        except OSError as exc:
            raise FsError(f"cannot append to {path}: {exc}") from exc

    def held_file_state(self, handle: AppendHandle) -> HeldFileState:
        """Story 82.4: ``os.fstat`` on the held descriptor against ``os.stat``
        on its path. ``present`` is ``False`` when the path names nothing
        (``FileNotFoundError`` / ``NotADirectoryError``); ``same_file`` is
        ``(st_dev, st_ino)`` equality; ``size`` is the PATH's ``st_size``;
        ``writable`` is ``os.access(path, os.W_OK)`` -- a held descriptor
        keeps accepting appends after a ``chmod 0o444``, so a read-only
        journal shows up here and never as a failing write. Any other
        ``OSError`` is an ``FsError``: the state could not be determined."""
        path = handle.path
        fd = handle.handle
        if not isinstance(fd, int):
            raise FsError(f"cannot stat {path}: not an open append handle")
        try:
            held = os.fstat(fd)
        except OSError as exc:
            raise FsError(f"cannot stat the file held for {path}: {exc}") from exc
        try:
            current = os.stat(path)
        except FileNotFoundError, NotADirectoryError:
            return HeldFileState(present=False, same_file=False, size=0, writable=False)
        except OSError as exc:
            raise FsError(f"cannot stat {path}: {exc}") from exc
        return HeldFileState(
            present=True,
            same_file=(held.st_dev, held.st_ino) == (current.st_dev, current.st_ino),
            size=current.st_size,
            writable=os.access(path, os.W_OK),
        )

    def close_append(self, handle: AppendHandle) -> None:
        """Story 82.4: close the held descriptor; best effort, never raises
        (mirrors ``release_advisory_lock``). At most once per ``open_append``."""
        fd = handle.handle
        if not isinstance(fd, int):
            return
        try:
            os.close(fd)
        except OSError:
            pass

    def create_dir_exclusive(self, path: Path) -> None:
        """AD-25's ``mkdir``, not ``O_EXCL`` (Story 3.1, F-31): a bare
        ``path.mkdir()`` with no ``parents=True``/``exist_ok`` --
        ``mkdir(2)`` already fails ``EEXIST``. Raises
        ``DirectoryAlreadyExistsError`` when ``path`` already exists,
        leaving it untouched; any other ``OSError`` raises plain
        ``FsError``."""
        try:
            path.mkdir()
        except FileExistsError as exc:
            if path.is_dir():
                message = f"{path} already exists"
            else:
                message = f"{path} is a file, not a run directory"
            raise DirectoryAlreadyExistsError(message) from exc
        except OSError as exc:
            raise FsError(f"cannot create directory {path}: {exc}") from exc

    def acquire_advisory_lock(self, path: Path, *, timeout_s: float) -> AdvisoryLock:
        """Story 4.9 (AD-42): a POSIX ``fcntl.flock(LOCK_EX)`` on a sibling
        lock file at ``path.with_suffix(path.suffix + ".lock")``, created if
        absent. ``fcntl.flock`` has no timeout parameter, so this polls with
        ``LOCK_EX | LOCK_NB`` every ``_ADVISORY_LOCK_POLL_INTERVAL_S`` until
        it succeeds or ``timeout_s`` elapses (``time.monotonic()``-measured,
        immune to a wall-clock adjustment mid-wait). The descriptor is kept
        open across the whole locked section -- ``release_advisory_lock``
        drops the kernel lock; a crashed holder's descriptor closes when its
        process exits, so a stale lock file is never itself a blocker (its
        mere existence never blocks -- only a live ``flock`` hold does).

        Story 136.7 (ruling D50): on win32, which has no ``fcntl``, this
        refuses with ``FsError`` before it creates or opens anything (no
        second lock implementation exists), and so does a negative
        ``timeout_s``. Once a poll takes the lock, it checks that the
        sidecar's path still names the file it locked (``st_dev`` and
        ``st_ino``). When the path is gone or names another file -- a
        holder released and unlinked the file between this call's open and
        its lock -- it closes the descriptor, checks the deadline, and
        reopens the path at once, all within the one ``timeout_s``. One
        holder at a time follows: the file at the path changes only when its
        holder releases it, and release unlinks before it unlocks, so a
        caller that holds a file still at the path is its only holder. This
        holds among processes that run this code; a process started on the
        code before Story 136.7 can still unlink a held sidecar (AD-42's
        mixed-version window)."""
        lock_path = path.with_suffix(path.suffix + ".lock")
        if sys.platform == "win32":
            raise FsError(f"cannot lock {lock_path}: advisory locks need fcntl, which win32 lacks")
        if timeout_s < 0:
            raise FsError(f"timeout_s must be >= 0, got {timeout_s}")
        deadline = time.monotonic() + timeout_s
        while True:
            try:
                lock_path.parent.mkdir(parents=True, exist_ok=True)
                fd = os.open(lock_path, os.O_WRONLY | os.O_CREAT, 0o666)
            except OSError as exc:
                raise FsError(f"cannot open lock file {lock_path}: {exc}") from exc
            while True:
                try:
                    fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                except OSError as exc:
                    if exc.errno not in (errno.EACCES, errno.EAGAIN):
                        os.close(fd)
                        raise FsError(f"cannot acquire lock on {lock_path}: {exc}") from exc
                    if time.monotonic() >= deadline:
                        os.close(fd)
                        raise FsError(f"timed out acquiring lock on {lock_path} after {timeout_s}s")
                    time.sleep(_ADVISORY_LOCK_POLL_INTERVAL_S)
                else:
                    break
            try:
                held = _path_names_held_file(fd, lock_path)
            except OSError as exc:
                os.close(fd)
                raise FsError(f"cannot check lock file {lock_path}: {exc}") from exc
            if held:
                return AdvisoryLock(path=lock_path, handle=fd)
            os.close(fd)
            if time.monotonic() >= deadline:
                raise FsError(f"timed out acquiring lock on {lock_path} after {timeout_s}s")

    def release_advisory_lock(self, lock: AdvisoryLock) -> None:
        """Story 4.9, reordered by Story 136.7 (ruling D50): when the
        sidecar's path still names the file this lock holds, unlink it while
        the lock is still held, then ``fcntl.flock(LOCK_UN)``, then close the
        descriptor. Unlinking first means a waiter that already opened this
        file and takes it once it is unlocked finds it gone from the path, so
        its acquire reopens the path; unlocking first (the order before Story
        136.7) let that waiter and a caller that created a fresh file both
        hold the lock. When the path is gone or names another file -- only a
        releaser on the code before Story 136.7 can do that, by unlinking by
        path -- the file there belongs to whoever opened it next, so this
        leaves it alone and only unlocks and closes. A clean release leaves
        no sidecar behind (code review, 2026-08-06: without the unlink,
        ``specs.lock`` accumulated inside the TRACKED ``planning-artifacts/``
        directory, one `git add -A` away from being committed). Never raises
        -- a release is always called on a lock this SAME process just
        acquired, so there is nothing for a caller to meaningfully react to
        on failure here; the unlink, the unlock and the close are each
        best-effort. Call at most ONCE per successful
        ``acquire_advisory_lock`` -- a second call operates on an fd number
        the OS may already have reassigned to an unrelated open file
        elsewhere in this process, so double-release is a caller bug this
        method does not (and cannot) guard against."""
        fd = lock.handle
        try:
            if _path_names_held_file(fd, lock.path):
                lock.path.unlink()
        except OSError:
            pass
        try:
            fcntl.flock(fd, fcntl.LOCK_UN)
        except OSError:
            pass
        try:
            os.close(fd)
        except OSError:
            pass
