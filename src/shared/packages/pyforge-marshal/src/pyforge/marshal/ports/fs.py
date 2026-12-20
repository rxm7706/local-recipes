"""``FsPort`` -- the filesystem seam ``cli/init.py`` depends on (Story 1.4,
architecture spine AD-11). Egress classification is ``core.egress.EGRESS_PORTS``.
A Protocol definition only (Structural Seed: ``ports/`` declares shapes, never
implementations); implemented solely by ``adapters/fs_local.py`` (AD-4).

Five methods, each a direct port of one piece of the retired switch launcher's
marker/symlink primitives (the design reference named by this story's
spec), generalized from that script's hardcoded ``_bmad-output/*`` paths to
plain ``Path`` arguments so ``cli/init.py`` can drive them against a
provisioned loop home instead of the repo root the launcher assumed:

- ``read_text``/``is_dir`` -- read-only probes (mirrors ``read_marker`` and
  the script's own ``.is_dir()`` checks); ``read_text`` returns ``None``
  rather than raising when the path is absent, matching
  the launcher's ``read_marker``'s own "missing file -> None" contract.
- ``read_symlink_target`` -- mirrors ``read_link_slugs``'s
  ``os.readlink``: returns the raw (typically relative) target, or ``None``
  if ``path`` is not a symlink.
- ``write_text_atomic``/``repoint_symlink_atomic`` -- the two writes, both
  temp-file/temp-link-then-``os.replace`` (mirrors ``cli/config.py``'s
  ``materialize``/``adapters/harness_bmadloop.py``'s own atomic-write idiom,
  and the launcher's ``repoint_links``'s identical tmp-symlink dance). Raises
  ``FsError`` on any I/O failure.

Story 1.5's ``tier3_backlink`` step (``cli/init.py``) adds two more
primitives, ported from the launcher's ``ensure_tier3_backlink``:

- ``ensure_dir`` -- ``mkdir(parents=True, exist_ok=True)``: idempotent,
  raises ``FsError`` on failure.
- ``remove_empty_dir`` -- returns ``True`` (removed) for a real, empty
  directory, or ``False`` (left untouched) for a real, non-empty one, so
  the caller can tell a safe refusal (``MRS-INIT-005``) apart from a real
  I/O failure (``FsError`` -> ``MRS-INIT-004``) structurally rather than by
  string-matching a message (see the spec's Design Notes).

Story 1.6 (``marshal homes``, FR-4) adds ``resolve_path``: the realpath
primitive its Tier-3 isolation check needs to compare a home's local backlink
against the canonical store BY REALPATH rather than the raw (typically
relative) symlink target string ``read_symlink_target`` returns -- closing a
gap the raw-string comparison ``cli/init.py``'s own ``tier3_backlink`` step
still has (see that story's spec Design Notes for why the gap stays open
there). It also adds ``exists``: the occupancy probe ``marshal homes`` needs
to tell "genuinely nothing at this path" (benign absence) apart from "a real,
non-symlink file or directory occupies it" (a violation to name) at the two
symlink locations it checks -- ``is_dir`` alone cannot see a regular-file
occupant (review finding).

Story 1.7 (``marshal preflight``, AD-21) adds ``copy_file``: seeding an
adapter's gitignored config into a loop home needs REAL bytes, never a
symlink (Design Notes -- a symlinked ``.claude/settings.json`` would mean an
edit inside the home silently mutates the main checkout's copy), so this is
a distinct primitive from ``repoint_symlink_atomic`` rather than a second
call to it.

Story 3.1 (the run journal writer, AD-25/AD-28/AD-30) adds two more
primitives: ``append_line`` -- AD-30's one serialized append protocol, a
single ``os.write()`` on an ``O_APPEND``-opened descriptor with no buffered
stream held open, so two uncoordinated writers can never interleave a
partial line -- and ``create_dir_exclusive`` -- AD-25's ``mkdir``, exclusive
by definition, so a run-directory collision is a hard finding, never an
append.

Story 4.9 (AD-42's second half -- an advisory lock serializes concurrent
writes to the shared, git-tracked ``planning-artifacts/specs/`` store) adds
``acquire_advisory_lock``/``release_advisory_lock``: a plain acquire/release
pair, not a ``contextlib`` context manager (no context manager exists
anywhere else in ``ports/``/``adapters/``, and this story does not introduce
the first one) -- a caller wraps the guarded section in its own
``try``/``finally``. Deliberately NOT a general-purpose distributed lock or
lock registry: a single POSIX ``fcntl.flock`` on a sibling ``.lock`` file.
Story 4.9 built it for ``run_promote``'s tracked ``specs/``; every marshal
lock now rides it -- the deferred-work writes, the machine-scoped probe and
smoke records, the fleet drain's cycle lock and the seed kit (marshal Story
139.6 retired its ledger writers: land and ``deploy reconcile-completions``
mark a ticket's plan through the ticket tree's own script) -- so Story
136.7 makes it admit one holder at a time: release unlinks the sidecar while
it still holds the lock, and acquire re-checks the path and reopens the
sidecar on a retry. The journal's own two-writer case (``append_line``
above) is a DIFFERENT, already-shipped concurrency answer (per-run-directory
isolation plus a single ``O_APPEND`` write) and stays untouched by this pair.

Story 82.4 (MARSHL-CAP-2, DW-FU-3-4-8) adds a held-descriptor
append family -- ``open_append``/``append_held``/``held_file_state``/
``close_append`` -- for the one writer that must outlive tampering with its own
journal: the supervisor sidecar. ``append_line`` re-resolves the path on every
call, so a journal the agent session replaced, removed or made read-only simply
turns the NEXT append into an error (or, worse, silently recreates it); a
descriptor opened once at attach keeps writing to the file the supervisor
attached to, and ``held_file_state`` lets it compare that file with whatever
the path names NOW. Like ``AdvisoryLock``, the handle is a plain
acquire/release pair with no context manager; ``append_held`` keeps
``append_line``'s AD-30 write protocol (one ``os.write``, no buffered stream).
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Protocol


@dataclass(frozen=True)
class AdvisoryLock:
    """Opaque handle returned by ``FsPort.acquire_advisory_lock``, passed
    back verbatim to ``release_advisory_lock`` (Story 4.9). ``path`` is the
    sibling lock file itself (not the path the caller originally passed --
    useful for a caller/operator inspecting a stuck lock); ``handle`` is the
    adapter-owned OS-level primitive (``LocalFs``'s own implementation
    stores the open file descriptor there) -- callers must treat it as
    opaque, never inspect or mutate it."""

    path: Path
    handle: object


@dataclass(frozen=True)
class AppendHandle:
    """Opaque handle returned by ``FsPort.open_append`` (Story 82.4), passed
    back verbatim to ``append_held``/``held_file_state``/``close_append``.
    ``path`` is the path the caller opened (what ``held_file_state`` compares
    the held file against); ``handle`` is the adapter-owned OS-level
    primitive (``LocalFs`` stores the open file descriptor there) -- callers
    must treat it as opaque, never inspect or mutate it."""

    path: Path
    handle: object


@dataclass(frozen=True)
class HeldFileState:
    """What ``FsPort.held_file_state`` reports about an ``AppendHandle``'s file
    versus what its path names right now (Story 82.4). ``present`` is
    ``False`` when nothing is at the path any more (``same_file``, ``size``
    and ``writable`` are then ``False``/``0``/``False``); ``same_file`` is
    ``True`` when the path still names the very file the handle holds (same
    device and inode); ``size`` is the byte size of the file AT THE PATH;
    ``writable`` is whether the path is currently writable by this process --
    a held descriptor keeps accepting appends after the path goes read-only,
    so the supervisor reads that fact here rather than from a failing write."""

    present: bool
    same_file: bool
    size: int
    writable: bool


class FsPort(Protocol):
    def read_text(self, path: Path) -> str | None:
        """The file's UTF-8 text, or ``None`` if ``path`` does not exist.
        Raises ``FsError`` for any other read failure (e.g. a
        permission error, or ``path`` naming a directory)."""
        ...

    def write_text_atomic(self, path: Path, content: str) -> None:
        """Write ``content`` to ``path`` via a temp-file-then-``os.replace``
        sequence, creating parent directories as needed. Raises
        ``FsError`` on failure."""
        ...

    def read_symlink_target(self, path: Path) -> Path | None:
        """The raw target of the symlink at ``path``, or ``None`` if
        ``path`` does not exist or is not a symlink."""
        ...

    def repoint_symlink_atomic(self, path: Path, target: Path) -> None:
        """Atomically make ``path`` a symlink pointing at ``target``
        (temp-symlink-then-``os.replace``), creating parent directories as
        needed. Refuses (raises ``FsError``) if ``path`` exists and is
        a real file/directory rather than a symlink -- that would destroy
        real content instead of moving a pointer."""
        ...

    def remove_symlink(self, path: Path) -> bool:
        """Story 6.2 (AD-12/AD-36): remove the symlink at ``path``.
        ``True`` if a symlink was removed; ``False`` if ``path`` did not
        exist at all (a safe no-op -- nothing to remove). Raises
        ``FsError`` if ``path`` exists and is NOT a symlink (refuses to
        destroy real content, mirroring ``repoint_symlink_atomic``'s
        identical refusal) or on an ``OSError`` unlink failure."""
        ...

    def is_dir(self, path: Path) -> bool:
        """``True`` if ``path`` exists and is a directory."""
        ...

    def list_dir(self, path: Path) -> tuple[str, ...]:
        """Story 136.4 (AD-36 amended): the names of ``path``'s entries, sorted, each named as it is -- a symlinked
        or dangling entry is never followed, since sync and conform judge each link of a per-skill tree by its own
        target. Raises ``FsError`` when ``path`` is not a readable directory."""
        ...

    def exists(self, path: Path) -> bool:
        """``True`` if ``path`` exists in any non-symlink-aware sense
        (mirrors ``pathlib.Path.exists()``: follows a symlink, so a
        DANGLING symlink reports ``False``). Callers that need to
        distinguish a symlink from a real occupant must probe
        ``read_symlink_target`` first -- ``marshal homes``'s occupancy
        checks (Story 1.6) do exactly that, then use this to catch a real
        file OR directory squatting where a symlink belongs."""
        ...

    def ensure_dir(self, path: Path) -> None:
        """Create ``path`` (and any missing parents) as a directory if it
        does not already exist. Idempotent -- a no-op when ``path`` is
        already a directory. Raises ``FsError`` on any I/O failure."""
        ...

    def remove_empty_dir(self, path: Path) -> bool:
        """Remove ``path`` and return ``True`` if it is a real directory
        with zero entries. Returns ``False`` and leaves ``path`` untouched
        if it is a real directory containing entries -- a safe refusal, not
        a failure. Raises ``FsError`` on any other I/O failure (e.g. ``path``
        does not exist, is not a directory at all, or is a symlink -- even
        one pointing at an empty directory: removal refuses to operate
        through a link, so callers must check for a symlink first)."""
        ...

    def resolve_path(self, path: Path) -> Path:
        """The full realpath of ``path``: every symlink resolved, normalized
        to an absolute path (mirrors ``os.path.realpath``). Non-strict --
        ``path`` (or any component of it) need not exist; a target that
        doesn't fully exist still resolves as far as possible rather than
        raising, since a broken/dangling backlink is exactly the violation
        ``marshal homes``'s Tier-3 realpath check (Story 1.6, FR-4) needs to
        name, not an error to abort the whole command on. This includes a
        symlink LOOP and a permission-denied ancestor: confirmed live
        (CPython's ``Path.resolve(strict=False)`` swallows both and returns
        a best-effort path rather than raising -- review finding, this
        module previously overclaimed an ``FsError`` here) -- either
        degrades to a realpath that will not match the expected canonical
        target, so the caller's ordinary equality comparison still surfaces
        it as a mismatch finding rather than this method raising. ``FsError``
        is reserved for the same convention as every other ``FsPort``
        method, kept for defense in depth against a future/alternate
        resolver that DOES raise, but is not currently reachable via the
        two scenarios above."""
        ...

    def copy_file(self, src: Path, dst: Path) -> None:
        """Copy ``src`` to ``dst`` as REAL bytes (never a symlink), creating
        ``dst``'s parent directories as needed. No exists-guard baked in --
        unconditionally overwrites/creates ``dst``; the caller decides
        skip-vs-copy (AD-21, reconcile-then-act) BEFORE calling this, exactly
        like ``remove_empty_dir``'s split between "safe refusal" and this
        port's own I/O. Raises ``FsError`` on any failure (``src`` missing,
        naming a directory, or unreadable; ``dst``'s parent unwritable)."""
        ...

    def append_line(self, path: Path, line: str, *, fsync: bool) -> None:
        """AD-30's one serialized append protocol: a single ``os.write()``
        of ``(line + "\\n").encode("utf-8")`` on a descriptor opened
        ``O_WRONLY | O_APPEND | O_CREAT`` (mode ``0o666``, matching
        ``_tmp_sibling``'s existing mode), ``fsync``ed only when
        ``fsync=True``, then closed -- no buffered stream (``open()``/
        ``fdopen()``) is ever held open across appends, so two uncoordinated
        writers can never interleave a partial line. Does **not** create
        ``path``'s parent directory (unlike ``write_text_atomic``): the run
        directory's existence is itself a meaningful precondition (see
        ``create_dir_exclusive`` below), so a missing parent is a real
        ``FsError``, not an auto-create. Raises ``FsError`` if ``line``
        contains an embedded newline, if the OS reports a short write (never
        silently retried -- see the implementation's own docstring for why),
        or on any other I/O failure. The concurrency guarantee is a
        LOCAL-filesystem property of ``O_APPEND``; not guaranteed atomic on
        every network filesystem."""
        ...

    def open_append(self, path: Path) -> AppendHandle:
        """Story 82.4: open ``path`` once for appending and return an opaque
        ``AppendHandle`` for ``append_held``/``held_file_state``/
        ``close_append``. Opened ``O_WRONLY | O_APPEND`` and deliberately NOT
        ``O_CREAT`` -- unlike ``append_line``: a journal that has been removed
        must never be silently recreated by the one writer whose job is to
        notice that. Raises ``FsError`` on any I/O failure, including a
        missing ``path``. The handle holds one descriptor for its whole life:
        pair every successful call with exactly one ``close_append``."""
        ...

    def append_held(self, handle: AppendHandle, line: str, *, fsync: bool) -> None:
        """Story 82.4: ``append_line``'s AD-30 write protocol on the
        descriptor ``handle`` already holds -- a single ``os.write()`` of
        ``(line + "\\n").encode("utf-8")``, ``fsync``ed only when
        ``fsync=True``. Raises ``FsError`` if ``line`` contains an embedded
        newline, on a short write (never retried), or on any other I/O
        failure. It writes to the file the handle was opened on, which is not
        necessarily the one ``handle.path`` names now -- see
        ``held_file_state``."""
        ...

    def held_file_state(self, handle: AppendHandle) -> HeldFileState:
        """Story 82.4: compare the file ``handle`` holds with whatever
        ``handle.path`` names right now (see ``HeldFileState``). Raises
        ``FsError`` when the state cannot be determined at all (an I/O error
        other than the path being absent)."""
        ...

    def close_append(self, handle: AppendHandle) -> None:
        """Story 82.4: close the descriptor ``open_append`` opened. Best
        effort and never raises. Call at most ONCE per successful
        ``open_append`` -- a second call operates on a descriptor number the
        OS may already have reassigned (the same caller-bug caveat as
        ``release_advisory_lock``)."""
        ...

    def create_dir_exclusive(self, path: Path) -> None:
        """A bare ``path.mkdir()`` (no ``parents=True``, no ``exist_ok``) --
        AD-25's ``mkdir``, not ``O_EXCL``: directories are already exclusive
        via ``mkdir(2)``'s own ``EEXIST``. Raises
        ``DirectoryAlreadyExistsError`` (a distinguishable ``FsError``
        subtype, defined on ``adapters.fs_local``) when ``path`` already
        exists -- a collision is a hard finding, never an append, and
        ``path`` is left untouched. Any other ``OSError`` raises plain
        ``FsError``."""
        ...

    def acquire_advisory_lock(self, path: Path, *, timeout_s: float) -> AdvisoryLock:
        """Acquires a POSIX advisory lock (Story 4.9, AD-42) on a sibling
        lock file at ``path.with_suffix(path.suffix + ".lock")``, creating
        it if absent -- ``path`` itself is never opened, locked, or
        modified. Blocks up to ``timeout_s`` (a bounded retry loop with a
        short sleep between attempts -- ``fcntl.flock`` itself has no
        timeout parameter; mirrors this package's own "never an unbounded
        block" convention, e.g. every ``ProcessPort.run`` call already
        carries an explicit timeout). Raises ``FsError`` if the lock cannot
        be acquired within ``timeout_s``, or on any other I/O failure (an
        unwritable parent directory, a permission error). Returns an opaque
        ``AdvisoryLock`` handle for ``release_advisory_lock``.

        Story 136.7 (ruling D50): a negative ``timeout_s``, and any call on
        win32 (no ``fcntl``; no second lock implementation exists), raise
        ``FsError`` before anything is created or opened. Once a poll takes
        the lock, the implementation checks that the sidecar's path still
        names the file it locked (device and inode); when the path is gone
        or names another file, it closes, checks the deadline and reopens
        the path, within the one ``timeout_s``. With release's order below,
        that admits one holder at a time among processes that run this
        code: the file at the path changes only when its holder releases
        it, and that holder unlinks before it unlocks. A process still on
        the code before Story 136.7 unlocks before it unlinks, so it can
        still let a second holder in until it restarts (AD-42's
        mixed-version window).

        The lock is ADVISORY, not mandatory: it only serializes two
        processes that both call this method on the same ``path`` -- it
        provides no protection against a writer that bypasses this
        primitive entirely."""
        ...

    def release_advisory_lock(self, lock: AdvisoryLock) -> None:
        """Releases ``lock`` (Story 4.9) in Story 136.7's order: when the
        sidecar's path still names the file ``lock`` holds, removes it while
        the lock is still held, then unlocks, then closes the descriptor.
        When the path is gone or names another file, it leaves that file to
        whoever opened it and only unlocks and closes. Call AT MOST ONCE
        per successful ``acquire_advisory_lock`` (code review, 2026-08-06:
        this is NOT idempotent -- a second call operates on an fd number
        the OS may already have reassigned to an unrelated open file
        elsewhere in this process, silently unlocking/closing the wrong
        resource rather than raising; double-release is a caller bug this
        method cannot detect or guard against). Never raises on a properly
        single-released lock (mirrors ``remove_empty_dir``'s own "the
        caller already knows this is safe" precondition shape). A caller
        MUST release via ``try``/``finally`` around the guarded section --
        no ``contextlib`` context manager exists for this pair (see this
        module's own docstring)."""
        ...
