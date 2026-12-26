"""Unit tests for ``pyforge.marshal.adapters.fs_local`` (Story 1.4,
AD-4/AD-11) -- ``LocalFs`` against real ``tmp_path`` I/O.
"""

from __future__ import annotations

import fcntl
import json
import os
import stat
import subprocess
import sys
import threading
import time
from pathlib import Path

import pytest

from pyforge.marshal.adapters.fs_local import (
    DirectoryAlreadyExistsError,
    FsError,
    FsSyncError,
    LocalFs,
)
from pyforge.marshal.core.egress import Redacted
from pyforge.marshal.ports.fs import AdvisoryLock, AppendHandle, HeldFileState


@pytest.fixture
def fs() -> LocalFs:
    return LocalFs()


# --- read_text -----------------------------------------------------------------


def test_read_text_returns_none_for_missing_file(fs, tmp_path):
    assert fs.read_text(tmp_path / "absent.txt") is None


def test_read_text_returns_existing_content(fs, tmp_path):
    target = tmp_path / "marker"
    target.write_text("acme\n", encoding="utf-8")
    assert fs.read_text(target) == "acme\n"


def test_read_text_raises_fs_error_when_path_is_a_directory(fs, tmp_path):
    directory = tmp_path / "a-dir"
    directory.mkdir()
    with pytest.raises(FsError):
        fs.read_text(directory)


def test_read_text_wraps_undecodable_bytes(fs, tmp_path):
    """Review finding: UnicodeDecodeError is a ValueError, not an OSError --
    a corrupt (non-UTF-8) marker previously escaped as a raw traceback."""
    target = tmp_path / "marker"
    target.write_bytes(b"\xff\xfe not utf-8")
    with pytest.raises(FsError):
        fs.read_text(target)


def test_read_text_refuses_a_fifo(fs, tmp_path):
    """Story 86.3 (DW-FU-3-4-10): journal reads must not block on a FIFO."""
    fifo = tmp_path / "journal.jsonl"
    os.mkfifo(fifo, mode=0o600)
    with pytest.raises(FsError, match="not a regular file"):
        fs.read_text(fifo)


# --- write_text_atomic -----------------------------------------------------------


def test_write_text_atomic_creates_parent_dirs_and_writes(fs, tmp_path):
    target = tmp_path / "nested" / "deeper" / "marker"
    fs.write_text_atomic(target, "acme\n")
    assert target.read_text(encoding="utf-8") == "acme\n"


def test_write_text_atomic_overwrites_existing_content(fs, tmp_path):
    target = tmp_path / "marker"
    target.write_text("old\n", encoding="utf-8")
    fs.write_text_atomic(target, "new\n")
    assert target.read_text(encoding="utf-8") == "new\n"


def test_write_text_atomic_leaves_no_temp_file_behind(fs, tmp_path):
    target = tmp_path / "marker"
    fs.write_text_atomic(target, "acme\n")
    leftovers = [p for p in tmp_path.iterdir() if p.name != "marker"]
    assert leftovers == []


def test_write_text_atomic_raises_fs_error_on_unwritable_target(fs, tmp_path):
    blocked = tmp_path / "not-a-directory"
    blocked.write_text("occupied", encoding="utf-8")
    with pytest.raises(FsError):
        fs.write_text_atomic(blocked / "marker", "x")


# --- read_symlink_target -----------------------------------------------------------


def test_read_symlink_target_none_for_missing_path(fs, tmp_path):
    assert fs.read_symlink_target(tmp_path / "absent") is None


def test_read_symlink_target_none_for_a_real_file(fs, tmp_path):
    real = tmp_path / "real.txt"
    real.write_text("x", encoding="utf-8")
    assert fs.read_symlink_target(real) is None


def test_read_symlink_target_returns_raw_relative_target(fs, tmp_path):
    link = tmp_path / "link"
    os.symlink(Path("projects/acme/implementation-artifacts"), link)
    assert fs.read_symlink_target(link) == Path("projects/acme/implementation-artifacts")


# --- repoint_symlink_atomic -----------------------------------------------------


def test_repoint_symlink_atomic_creates_a_new_symlink(fs, tmp_path):
    link = tmp_path / "link"
    target = Path("projects/acme/implementation-artifacts")
    fs.repoint_symlink_atomic(link, target)
    assert link.is_symlink()
    assert Path(os.readlink(link)) == target


def test_repoint_symlink_atomic_repoints_an_existing_symlink(fs, tmp_path):
    link = tmp_path / "link"
    os.symlink(Path("projects/old/implementation-artifacts"), link)
    fs.repoint_symlink_atomic(link, Path("projects/new/implementation-artifacts"))
    assert Path(os.readlink(link)) == Path("projects/new/implementation-artifacts")


def test_repoint_symlink_atomic_creates_parent_dirs(fs, tmp_path):
    link = tmp_path / "nested" / "deeper" / "link"
    fs.repoint_symlink_atomic(link, Path("projects/acme/implementation-artifacts"))
    assert link.is_symlink()


def test_repoint_symlink_atomic_leaves_no_temp_symlink_behind(fs, tmp_path):
    link = tmp_path / "link"
    fs.repoint_symlink_atomic(link, Path("projects/acme/implementation-artifacts"))
    leftovers = [p for p in tmp_path.iterdir() if p.name != "link"]
    assert leftovers == []


def test_repoint_symlink_atomic_refuses_a_real_directory(fs, tmp_path):
    link = tmp_path / "link"
    link.mkdir()
    (link / "real-content.txt").write_text("keep me", encoding="utf-8")
    with pytest.raises(FsError):
        fs.repoint_symlink_atomic(link, Path("projects/acme/implementation-artifacts"))
    # the real directory and its content must survive the refusal
    assert (link / "real-content.txt").read_text(encoding="utf-8") == "keep me"


def test_repoint_symlink_atomic_refuses_a_real_file(fs, tmp_path):
    link = tmp_path / "link"
    link.write_text("real content", encoding="utf-8")
    with pytest.raises(FsError):
        fs.repoint_symlink_atomic(link, Path("projects/acme/implementation-artifacts"))
    assert link.read_text(encoding="utf-8") == "real content"


@pytest.mark.skipif(os.geteuid() == 0, reason="root ignores permission bits")
def test_repoint_symlink_atomic_wraps_an_unsearchable_ancestor(fs, tmp_path):
    """Review finding: the refuse-to-clobber guard ran BEFORE the try
    block, so on Python 3.12 an unsearchable ancestor made its pathlib
    probes escape as a raw PermissionError instead of FsError."""
    parent = tmp_path / "locked"
    link = parent / "link"
    parent.mkdir()
    parent.chmod(0o000)
    try:
        with pytest.raises(FsError):
            fs.repoint_symlink_atomic(link, Path("projects/acme/implementation-artifacts"))
    finally:
        parent.chmod(0o755)


# --- remove_symlink (Story 6.2, AD-12/AD-36) --------------------------------------


def test_remove_symlink_removes_an_existing_symlink(fs, tmp_path):
    link = tmp_path / "link"
    os.symlink(Path("projects/acme/implementation-artifacts"), link)
    assert fs.remove_symlink(link) is True
    assert not link.is_symlink()
    assert not link.exists()


def test_remove_symlink_is_a_no_op_when_nothing_exists(fs, tmp_path):
    link = tmp_path / "does-not-exist"
    assert fs.remove_symlink(link) is False


def test_remove_symlink_refuses_a_real_directory(fs, tmp_path):
    link = tmp_path / "link"
    link.mkdir()
    (link / "real-content.txt").write_text("keep me", encoding="utf-8")
    with pytest.raises(FsError):
        fs.remove_symlink(link)
    assert (link / "real-content.txt").read_text(encoding="utf-8") == "keep me"


def test_remove_symlink_refuses_a_real_file(fs, tmp_path):
    link = tmp_path / "link"
    link.write_text("real content", encoding="utf-8")
    with pytest.raises(FsError):
        fs.remove_symlink(link)
    assert link.read_text(encoding="utf-8") == "real content"


# --- is_dir ----------------------------------------------------------------------


def test_is_dir_true_for_a_directory(fs, tmp_path):
    assert fs.is_dir(tmp_path) is True


def test_is_dir_false_for_a_file(fs, tmp_path):
    target = tmp_path / "file.txt"
    target.write_text("x", encoding="utf-8")
    assert fs.is_dir(target) is False


def test_is_dir_false_for_missing_path(fs, tmp_path):
    assert fs.is_dir(tmp_path / "absent") is False


@pytest.mark.skipif(os.geteuid() == 0, reason="root ignores permission bits")
def test_is_dir_false_on_unsearchable_ancestor(fs, tmp_path):
    """Review finding: on Python 3.12 (this package's floor) pathlib
    propagates the PermissionError instead of returning False -- the
    adapter must report 'not a usable directory', never crash raw."""
    parent = tmp_path / "locked"
    child = parent / "inner"
    child.mkdir(parents=True)
    parent.chmod(0o000)
    try:
        assert fs.is_dir(child) is False
    finally:
        parent.chmod(0o755)


# --- ensure_dir (Story 1.5) -------------------------------------------------------


def test_ensure_dir_creates_missing_parents(fs, tmp_path):
    target = tmp_path / "nested" / "deeper" / "implementation-artifacts"
    fs.ensure_dir(target)
    assert target.is_dir()


def test_ensure_dir_is_idempotent_on_an_existing_dir(fs, tmp_path):
    target = tmp_path / "implementation-artifacts"
    target.mkdir()
    (target / "keep-me.txt").write_text("x", encoding="utf-8")
    fs.ensure_dir(target)
    assert target.is_dir()
    assert (target / "keep-me.txt").read_text(encoding="utf-8") == "x"


def test_ensure_dir_raises_fs_error_on_unwritable_target(fs, tmp_path):
    blocked = tmp_path / "not-a-directory"
    blocked.write_text("occupied", encoding="utf-8")
    with pytest.raises(FsError):
        fs.ensure_dir(blocked / "implementation-artifacts")


# --- remove_empty_dir (Story 1.5) -------------------------------------------------


def test_remove_empty_dir_removes_a_real_empty_dir(fs, tmp_path):
    target = tmp_path / "implementation-artifacts"
    target.mkdir()
    assert fs.remove_empty_dir(target) is True
    assert not target.exists()


def test_remove_empty_dir_leaves_a_real_nonempty_dir_untouched(fs, tmp_path):
    target = tmp_path / "implementation-artifacts"
    target.mkdir()
    (target / "run.log").write_text("x", encoding="utf-8")
    assert fs.remove_empty_dir(target) is False
    assert target.is_dir()
    assert (target / "run.log").read_text(encoding="utf-8") == "x"


def test_remove_empty_dir_raises_fs_error_when_path_is_missing(fs, tmp_path):
    with pytest.raises(FsError):
        fs.remove_empty_dir(tmp_path / "absent")


def test_remove_empty_dir_raises_fs_error_when_path_is_a_file(fs, tmp_path):
    target = tmp_path / "not-a-directory"
    target.write_text("x", encoding="utf-8")
    with pytest.raises(FsError):
        fs.remove_empty_dir(target)


# --- resolve_path (Story 1.6) -----------------------------------------------------


def test_resolve_path_matches_a_plain_non_symlink_path(fs, tmp_path):
    real = tmp_path / "real-dir"
    real.mkdir()
    assert fs.resolve_path(real) == real.resolve()


def test_resolve_path_resolves_a_real_symlink_chain(fs, tmp_path):
    target = tmp_path / "target"
    target.mkdir()
    middle = tmp_path / "middle"
    middle.symlink_to(target)
    link = tmp_path / "link"
    link.symlink_to(middle)
    assert fs.resolve_path(link) == target.resolve()


def test_resolve_path_tolerates_a_broken_dangling_target(fs, tmp_path):
    """Non-strict (mirrors pathlib.Path.resolve()'s own strict=False
    default): a symlink whose target does not exist still resolves rather
    than raising -- a broken backlink is exactly the violation
    marshal homes' Tier-3 check needs to name, not an error to abort on."""
    link = tmp_path / "dangling-link"
    link.symlink_to(tmp_path / "does-not-exist")
    resolved = fs.resolve_path(link)
    assert resolved == (tmp_path / "does-not-exist").resolve()


def test_resolve_path_tolerates_a_wholly_nonexistent_path(fs, tmp_path):
    absent = tmp_path / "never-created" / "nested"
    resolved = fs.resolve_path(absent)
    assert resolved == absent.resolve()


# --- exists (Story 1.6, review finding) -------------------------------------------


def test_exists_true_for_a_real_directory(fs, tmp_path):
    real = tmp_path / "real-dir"
    real.mkdir()
    assert fs.exists(real) is True


def test_exists_true_for_a_regular_file(fs, tmp_path):
    """The occupancy state is_dir cannot see -- the reason this primitive
    exists (a plain file squatting where a symlink belongs)."""
    target = tmp_path / "plain-file"
    target.write_text("x", encoding="utf-8")
    assert fs.exists(target) is True


def test_exists_false_for_an_absent_path(fs, tmp_path):
    assert fs.exists(tmp_path / "never-created") is False


def test_exists_false_for_a_dangling_symlink(fs, tmp_path):
    """Pathlib semantics (follows the link): a dangling symlink reports
    False -- callers probe read_symlink_target FIRST, so the symlink case
    never reaches this method; see the port docstring."""
    link = tmp_path / "dangling"
    link.symlink_to(tmp_path / "does-not-exist")
    assert fs.exists(link) is False


# --- copy_file (Story 1.7) --------------------------------------------------


def test_copy_file_copies_real_bytes(fs, tmp_path):
    src = tmp_path / "src" / ".mcp.json"
    src.parent.mkdir()
    src.write_text('{"mcpServers": {}}', encoding="utf-8")
    dst = tmp_path / "dst" / ".mcp.json"
    fs.copy_file(src, dst)
    assert dst.read_text(encoding="utf-8") == '{"mcpServers": {}}'
    assert not dst.is_symlink()


def test_copy_file_creates_parent_dirs(fs, tmp_path):
    src = tmp_path / "src.txt"
    src.write_text("x", encoding="utf-8")
    dst = tmp_path / "nested" / "deeper" / "dst.txt"
    fs.copy_file(src, dst)
    assert dst.read_text(encoding="utf-8") == "x"


def test_copy_file_overwrites_an_existing_destination(fs, tmp_path):
    src = tmp_path / "src.txt"
    src.write_text("new", encoding="utf-8")
    dst = tmp_path / "dst.txt"
    dst.write_text("old", encoding="utf-8")
    fs.copy_file(src, dst)
    assert dst.read_text(encoding="utf-8") == "new"


def test_copy_file_raises_fs_error_when_source_is_missing(fs, tmp_path):
    with pytest.raises(FsError):
        fs.copy_file(tmp_path / "absent.txt", tmp_path / "dst.txt")


def test_copy_file_raises_fs_error_when_source_is_a_directory(fs, tmp_path):
    src = tmp_path / "a-dir"
    src.mkdir()
    with pytest.raises(FsError):
        fs.copy_file(src, tmp_path / "dst.txt")


def test_copy_file_raises_fs_error_on_unwritable_destination_parent(fs, tmp_path):
    src = tmp_path / "src.txt"
    src.write_text("x", encoding="utf-8")
    blocked = tmp_path / "not-a-directory"
    blocked.write_text("occupied", encoding="utf-8")
    with pytest.raises(FsError):
        fs.copy_file(src, blocked / "dst.txt")


# --- write_redacted_atomic (Story 2.6, AD-34) ---------------------------------


def test_write_redacted_atomic_writes_the_payloads_text(fs, tmp_path):
    target = tmp_path / "gate-record.json"
    fs.write_redacted_atomic(target, Redacted(text='{"a": 1}'))
    assert target.read_text(encoding="utf-8") == '{"a": 1}'
    assert stat.S_IMODE(target.stat().st_mode) == 0o600


def test_write_redacted_atomic_asks_for_a_durable_write(tmp_path, monkeypatch):
    seen: dict[str, object] = {}

    def spy(path, text, *, encoding="utf-8", mode=None, durable=False):
        seen["durable"] = durable
        path.write_text(text, encoding=encoding)

    monkeypatch.setattr("pyforge.marshal.adapters.fs_local.atomic_write_text", spy)
    LocalFs().write_redacted_atomic(tmp_path / "gate-record.json", Redacted(text="{}"))
    assert seen["durable"] is True


def test_write_redacted_atomic_creates_parent_dirs(fs, tmp_path):
    target = tmp_path / "nested" / "deeper" / "gate-record.json"
    fs.write_redacted_atomic(target, Redacted(text="{}"))
    assert target.read_text(encoding="utf-8") == "{}"


def test_write_redacted_atomic_overwrites_existing_content(fs, tmp_path):
    target = tmp_path / "gate-record.json"
    target.write_text("old", encoding="utf-8")
    fs.write_redacted_atomic(target, Redacted(text="new"))
    assert target.read_text(encoding="utf-8") == "new"


def test_write_redacted_atomic_leaves_no_temp_file_behind(fs, tmp_path):
    target = tmp_path / "gate-record.json"
    fs.write_redacted_atomic(target, Redacted(text="{}"))
    leftovers = [p for p in tmp_path.iterdir() if p.name != "gate-record.json"]
    assert leftovers == []


def test_write_redacted_atomic_raises_fs_error_on_unwritable_target(fs, tmp_path):
    blocked = tmp_path / "not-a-directory"
    blocked.write_text("occupied", encoding="utf-8")
    with pytest.raises(FsError):
        fs.write_redacted_atomic(blocked / "gate-record.json", Redacted(text="{}"))


@pytest.mark.parametrize("bogus_payload", ["a bare str", None, {"text": "{}"}, 123])
def test_write_redacted_atomic_rejects_a_non_redacted_payload(fs, tmp_path, bogus_payload):
    """Regression (review finding, verified live): without a type check,
    a non-``Redacted`` payload crashed with a raw ``AttributeError`` on
    ``payload.text`` instead of the documented ``TypeError`` contract."""
    with pytest.raises(TypeError, match="Redacted"):
        fs.write_redacted_atomic(tmp_path / "gate-record.json", bogus_payload)


@pytest.mark.parametrize("bogus_path", ["a-bare-str-path", None, 123])
def test_write_redacted_atomic_rejects_a_non_path_path(fs, tmp_path, bogus_path):
    """Regression (follow-up review finding, verified live): the original
    guarded only ``payload``, so a ``str`` path escaped as a raw
    ``AttributeError: 'str' object has no attribute 'parent'`` -- the same
    failure class the ``payload`` guard exists to prevent."""
    with pytest.raises(TypeError, match="path must be a Path"):
        fs.write_redacted_atomic(bogus_path, Redacted(text="{}"))


@pytest.mark.parametrize("path", [Path("/"), Path(".")], ids=["root", "dot"])
def test_write_redacted_atomic_rejects_a_path_with_no_file_name(path):
    """Review finding, verified live: `_tmp_sibling` raised its own
    `ValueError: PosixPath('/') has an empty name`, which
    `write_text_atomic`'s `except OSError` does not catch -- so it escaped
    both failure modes `write_redacted_atomic` and `ports/record.py`
    document (`TypeError` or `FsError`)."""
    with pytest.raises(FsError, match="no file name"):
        LocalFs().write_redacted_atomic(path, Redacted(text="{}"))


def test_write_redacted_atomic_payload_diagnostic_does_not_echo_the_value(tmp_path):
    """Review finding: the diagnostic interpolated the rejected payload, which
    is precisely the unredacted object this port exists to refuse -- and it
    escapes as a raw traceback into the harness log."""
    secret = "ghp_" + "a" * 36
    with pytest.raises(TypeError) as excinfo:
        LocalFs().write_redacted_atomic(tmp_path / "r.json", secret)
    assert secret not in str(excinfo.value)
    assert "Redacted" in str(excinfo.value)


# --- append_line (Story 3.1, AD-30) -------------------------------------------


def test_append_line_creates_the_file_and_writes_one_line(fs, tmp_path):
    target = tmp_path / "journal.jsonl"
    fs.append_line(target, '{"a": 1}', fsync=False)
    assert target.read_text(encoding="utf-8") == '{"a": 1}\n'


def test_append_line_appends_subsequent_lines_without_truncating(fs, tmp_path):
    target = tmp_path / "journal.jsonl"
    fs.append_line(target, '{"a": 1}', fsync=False)
    fs.append_line(target, '{"a": 2}', fsync=False)
    fs.append_line(target, '{"a": 3}', fsync=False)
    assert target.read_text(encoding="utf-8") == '{"a": 1}\n{"a": 2}\n{"a": 3}\n'


def test_append_line_with_fsync_true_still_appends(fs, tmp_path):
    """The AD-30 rule is that fsync=True must not change the WRITE
    behavior -- only whether the data is flushed to disk before returning
    (the actual fsync CALL is verified separately below via monkeypatch)."""
    target = tmp_path / "journal.jsonl"
    fs.append_line(target, '{"a": 1}', fsync=True)
    assert target.read_text(encoding="utf-8") == '{"a": 1}\n'


def test_append_line_names_a_failed_sync_without_hiding_the_write(fs, tmp_path, monkeypatch):
    def _fail(fd):
        raise OSError("sync failed")

    monkeypatch.setattr(os, "fsync", _fail)
    target = tmp_path / "journal.jsonl"
    with pytest.raises(FsSyncError, match="written but not synced"):
        fs.append_line(target, '{"a": 1}', fsync=True)
    assert target.read_text(encoding="utf-8") == '{"a": 1}\n'


def test_append_line_calls_os_fsync_only_when_requested(fs, tmp_path, monkeypatch):
    """Review finding: nothing previously proved os.fsync was actually
    called (or skipped) -- a deleted or inverted `if fsync: os.fsync(fd)`
    line would have passed every prior test, since they only checked final
    file content."""
    calls = []
    real_fsync = os.fsync
    monkeypatch.setattr(os, "fsync", lambda fd: (calls.append(fd), real_fsync(fd))[1])

    target = tmp_path / "journal.jsonl"
    fs.append_line(target, '{"a": 1}', fsync=True)
    assert len(calls) == 1

    fs.append_line(target, '{"a": 2}', fsync=False)
    assert len(calls) == 1  # unchanged -- fsync=False must not call it


def test_append_line_raises_fs_error_when_parent_directory_is_missing(fs, tmp_path):
    """Does NOT auto-mkdir, unlike write_text_atomic -- a missing run
    directory is a real precondition failure, not something to create
    around (see create_dir_exclusive)."""
    target = tmp_path / "runs" / "run-1" / "journal.jsonl"
    with pytest.raises(FsError):
        fs.append_line(target, '{"a": 1}', fsync=False)


def test_append_line_leaves_no_temp_file_behind(fs, tmp_path):
    """AD-30: no buffered stream, no temp-file-then-replace -- append_line
    writes directly to the target, so nothing else should ever appear
    beside it."""
    target = tmp_path / "journal.jsonl"
    fs.append_line(target, '{"a": 1}', fsync=False)
    leftovers = [p for p in tmp_path.iterdir() if p.name != "journal.jsonl"]
    assert leftovers == []


def test_append_line_rejects_a_line_with_an_embedded_newline(fs, tmp_path):
    """Review finding: this primitive's entire contract is "one physical
    line per call" -- an unrejected embedded newline would silently split
    into two physical lines with no error raised anywhere."""
    target = tmp_path / "journal.jsonl"
    with pytest.raises(FsError, match="embedded newline"):
        fs.append_line(target, '{"a": 1}\n{"a": 2}', fsync=False)
    assert not target.exists()


def test_append_line_raises_fs_error_on_a_short_write(fs, tmp_path, monkeypatch):
    """Review finding: POSIX permits write() to consume fewer bytes than
    requested even for a regular file; a short write must be surfaced as a
    loud failure, never silently completed (a retry could let a different
    writer's complete line land in the gap) and never silently truncated."""
    target = tmp_path / "journal.jsonl"
    real_write = os.write
    monkeypatch.setattr(os, "write", lambda fd, data: real_write(fd, data[:1]) if data else 0)
    with pytest.raises(FsError, match="short write"):
        fs.append_line(target, '{"a": 1}', fsync=False)


# --- create_dir_exclusive (Story 3.1, AD-25) ----------------------------------


def test_create_dir_exclusive_creates_a_fresh_directory(fs, tmp_path):
    target = tmp_path / "run-1"
    fs.create_dir_exclusive(target)
    assert target.is_dir()


def test_create_dir_exclusive_raises_directory_already_exists_error_on_collision(fs, tmp_path):
    target = tmp_path / "run-1"
    target.mkdir()
    (target / "keep-me.txt").write_text("x", encoding="utf-8")
    with pytest.raises(DirectoryAlreadyExistsError):
        fs.create_dir_exclusive(target)
    # the real directory and its content must survive the collision
    assert (target / "keep-me.txt").read_text(encoding="utf-8") == "x"


def test_create_dir_exclusive_names_a_file_collision(fs, tmp_path):
    target = tmp_path / "run-1"
    target.write_text("x", encoding="utf-8")
    with pytest.raises(DirectoryAlreadyExistsError, match="is a file, not a run directory"):
        fs.create_dir_exclusive(target)


def test_directory_already_exists_error_is_an_fs_error(fs, tmp_path):
    target = tmp_path / "run-1"
    target.mkdir()
    with pytest.raises(FsError):
        fs.create_dir_exclusive(target)


def test_create_dir_exclusive_raises_plain_fs_error_when_parent_is_missing(fs, tmp_path):
    """No parents=True -- a missing parent is a different failure than a
    collision, and must NOT be misreported as DirectoryAlreadyExistsError."""
    target = tmp_path / "absent-parent" / "run-1"
    with pytest.raises(FsError) as excinfo:
        fs.create_dir_exclusive(target)
    assert not isinstance(excinfo.value, DirectoryAlreadyExistsError)


def test_create_dir_exclusive_does_not_create_parent_dirs(fs, tmp_path):
    target = tmp_path / "absent-parent" / "run-1"
    with pytest.raises(FsError):
        fs.create_dir_exclusive(target)
    assert not target.exists()


# --- append_line concurrency (Story 3.1, this story's headline AC) -----------


def test_append_line_is_safe_under_concurrent_writers(fs, tmp_path):
    """AD-30's own concurrency proof: one long-lived writer appending many
    lines in a loop, alongside several short-lived writers each appending a
    handful of lines then exiting, ALL targeting the same file concurrently,
    each thread owning its own writer_id and a LOCALLY-owned monotonic
    counter (no lock -- AD-28 requires none). After joining every thread,
    every line must parse as JSON (zero malformed lines -- proves
    atomicity) and the set of (writer_id, counter) pairs across every line
    must have zero duplicates and a size equal to the total append count
    (proves identity -- a malformed-line-only assertion would pass even if
    the id invariant were violated)."""
    target = tmp_path / "journal.jsonl"
    long_lived_line_count = 200
    short_lived_writer_count = 8
    short_lived_line_count = 15

    def write_lines(writer_id: str, count: int) -> None:
        for counter in range(count):
            line = json.dumps({"writer_id": writer_id, "counter": counter})
            fs.append_line(target, line, fsync=False)

    threads = [threading.Thread(target=write_lines, args=("long-lived", long_lived_line_count))]
    for index in range(short_lived_writer_count):
        threads.append(threading.Thread(target=write_lines, args=(f"short-lived-{index}", short_lived_line_count)))

    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()

    lines = target.read_text(encoding="utf-8").splitlines()
    total_expected = long_lived_line_count + short_lived_writer_count * short_lived_line_count
    assert len(lines) == total_expected

    pairs = []
    for line in lines:
        document = json.loads(line)  # raises if any line is malformed JSON
        pairs.append((document["writer_id"], document["counter"]))

    assert len(pairs) == len(set(pairs)) == total_expected


def test_append_line_is_safe_under_concurrent_writers_near_the_sidecar_threshold(fs, tmp_path):
    """Review finding: the test above only exercises very short lines --
    nothing proved the same atomicity/identity guarantee holds for lines
    near the 4 KiB sidecar boundary (core.journal.SIDECAR_THRESHOLD_BYTES),
    which is exactly the largest a real inlined journal line is ever meant
    to get and the likeliest place for a short write to actually surface."""
    target = tmp_path / "journal.jsonl"
    writer_count = 6
    lines_per_writer = 20
    padding = "x" * 3900  # each line lands comfortably under ~4 KiB total

    def write_lines(writer_id: str, count: int) -> None:
        for counter in range(count):
            line = json.dumps({"writer_id": writer_id, "counter": counter, "padding": padding})
            fs.append_line(target, line, fsync=False)

    threads = [
        threading.Thread(target=write_lines, args=(f"writer-{index}", lines_per_writer))
        for index in range(writer_count)
    ]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()

    lines = target.read_text(encoding="utf-8").splitlines()
    total_expected = writer_count * lines_per_writer
    assert len(lines) == total_expected

    pairs = []
    for line in lines:
        document = json.loads(line)  # raises if any line is malformed JSON
        assert document["padding"] == padding  # proves no cross-writer truncation/splicing
        pairs.append((document["writer_id"], document["counter"]))

    assert len(pairs) == len(set(pairs)) == total_expected


# --- acquire_advisory_lock / release_advisory_lock (Story 4.9, AD-42) ------


def test_acquire_advisory_lock_rejects_a_negative_timeout(fs, tmp_path):
    with pytest.raises(FsError, match="timeout_s must be >= 0"):
        fs.acquire_advisory_lock(tmp_path / "specs", timeout_s=-1)


def test_acquire_advisory_lock_returns_a_lock_and_creates_the_sibling_file(fs, tmp_path):
    target = tmp_path / "specs"
    target.mkdir()
    lock = fs.acquire_advisory_lock(target, timeout_s=1.0)
    try:
        assert isinstance(lock, AdvisoryLock)
        assert lock.path == tmp_path / "specs.lock"
        assert lock.path.is_file()
    finally:
        fs.release_advisory_lock(lock)


def test_acquire_advisory_lock_does_not_require_target_path_to_exist(fs, tmp_path):
    """The lock file is a SIBLING of ``path`` -- ``path`` itself is never
    opened, so it need not exist (``specs_dir`` may not exist yet on a
    fresh checkout, and this primitive still works)."""
    target = tmp_path / "does-not-exist"
    lock = fs.acquire_advisory_lock(target, timeout_s=1.0)
    try:
        assert lock.path == tmp_path / "does-not-exist.lock"
    finally:
        fs.release_advisory_lock(lock)


def test_release_advisory_lock_allows_a_subsequent_acquire_to_succeed(fs, tmp_path):
    target = tmp_path / "specs"
    lock = fs.acquire_advisory_lock(target, timeout_s=1.0)
    fs.release_advisory_lock(lock)

    second = fs.acquire_advisory_lock(target, timeout_s=1.0)
    fs.release_advisory_lock(second)


def test_second_acquire_times_out_behind_a_held_lock(fs, tmp_path):
    """Real ``fcntl.flock`` semantics, single process/thread, sequential:
    a SECOND ``LocalFs`` instance's acquire on the same path, while the
    first is still held, must raise ``FsError`` once ``timeout_s`` elapses
    -- proving the bounded-retry-loop timeout path actually blocks rather
    than silently double-granting the lock."""
    target = tmp_path / "specs"
    first_holder = LocalFs()
    lock = first_holder.acquire_advisory_lock(target, timeout_s=1.0)
    try:
        second_holder = LocalFs()
        start = time.monotonic()
        with pytest.raises(FsError):
            second_holder.acquire_advisory_lock(target, timeout_s=0.2)
        elapsed = time.monotonic() - start
        # Genuinely waited (not an immediate raise) but did not hang far
        # past the requested bound.
        assert 0.15 <= elapsed < 2.0
    finally:
        first_holder.release_advisory_lock(lock)


def test_acquire_advisory_lock_succeeds_once_the_holder_releases(fs, tmp_path):
    """Completes the timeout proof above: after the first holder releases,
    a subsequent acquire (even one that previously timed out against it)
    succeeds immediately."""
    target = tmp_path / "specs"
    first_holder = LocalFs()
    lock = first_holder.acquire_advisory_lock(target, timeout_s=1.0)

    second_holder = LocalFs()
    with pytest.raises(FsError):
        second_holder.acquire_advisory_lock(target, timeout_s=0.2)

    first_holder.release_advisory_lock(lock)

    third = second_holder.acquire_advisory_lock(target, timeout_s=1.0)
    second_holder.release_advisory_lock(third)


@pytest.mark.skipif(os.geteuid() == 0, reason="root ignores permission bits")
def test_acquire_advisory_lock_raises_fs_error_on_unwritable_parent(fs, tmp_path):
    parent = tmp_path / "readonly"
    parent.mkdir()
    parent.chmod(0o555)
    target = parent / "nested" / "specs"
    try:
        with pytest.raises(FsError):
            fs.acquire_advisory_lock(target, timeout_s=0.2)
    finally:
        parent.chmod(0o755)


def test_release_advisory_lock_never_raises_and_closes_the_descriptor(fs, tmp_path):
    """Idempotent-safe: releasing a lock this same process holds never
    raises (mirrors ``remove_empty_dir``'s own established convention),
    and the descriptor is actually closed -- a double-close would raise
    ``OSError`` from the raw ``os.close`` if the first close were skipped,
    so this also proves the descriptor was closed exactly once by checking
    a subsequent acquire/release cycle still works cleanly."""
    target = tmp_path / "specs"
    lock = fs.acquire_advisory_lock(target, timeout_s=1.0)
    fs.release_advisory_lock(lock)  # must not raise
    # A second acquire/release cycle proves the fd was actually released
    # at the OS level, not merely "didn't crash".
    second = fs.acquire_advisory_lock(target, timeout_s=1.0)
    fs.release_advisory_lock(second)


# --- one holder at a time (Story 136.7, AD-42, ruling D50) -------------------
#
# DW-marshal-phase3-review-2026-11-30-1: a release that unlocked and closed
# before it unlinked the sidecar let a waiter on the old inode and a caller
# that opened a fresh file both hold the lock once three contended.
# DW-FU-4-9: ``fcntl`` was imported at module level, so ``fs_local`` could not
# be imported on win-64. Each test below was shown red against the code before
# Story 136.7 (its Spec Change Log records the failing assertions).

# A worker process for the three-process test: imports only ``fs_local``, runs
# ``argv[2]`` rounds on the lock at ``argv[1]``, and exits 0 when every round
# saw no other holder inside the lock, 3 when the marker was already there
# (two holders overlapped), 4 when an acquire timed out.
_WORKER = """
import os
import sys
import time
from pathlib import Path

from pyforge.marshal.adapters.fs_local import FsError, LocalFs

target = Path(sys.argv[1])
rounds = int(sys.argv[2])
marker = target.with_name(target.name + ".inside")
fs = LocalFs()
for _ in range(rounds):
    try:
        lock = fs.acquire_advisory_lock(target, timeout_s=30.0)
    except FsError:
        sys.exit(4)
    try:
        try:
            fd = os.open(marker, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
        except FileExistsError:
            sys.exit(3)
        os.close(fd)
        time.sleep(0.001)
        os.remove(marker)
    finally:
        fs.release_advisory_lock(lock)
    time.sleep(0.002)
sys.exit(0)
"""

# A worker process for the no-fcntl test: makes every ``import fcntl`` raise
# ``ImportError`` and reports itself as win32, then imports ``fs_local`` and
# tries to lock ``argv[1]``. ``shutil`` and ``tempfile`` are imported before
# the patches: Python 3.14's ``shutil`` imports ``_winapi`` when
# ``sys.platform == "win32"``, and ``fs_local`` imports ``shutil`` (and
# ``pyforge.core.atomic_write`` imports ``tempfile``, which imports ``shutil``),
# so without them the import fails whatever ``fs_local`` does. Exits 0 when the
# import succeeds, acquire refuses naming the platform and no sidecar exists;
# 2 when the import raises ``ImportError``; 3 when acquire returns a lock,
# refuses without naming the platform, or leaves a sidecar. Anything else
# crashes with exit 1 and its traceback on stderr.
_NO_FCNTL_WORKER = """
import shutil
import sys
import tempfile
from pathlib import Path

sys.modules["fcntl"] = None
sys.platform = "win32"

try:
    from pyforge.marshal.adapters.fs_local import FsError, LocalFs
except ImportError as exc:
    print(f"import failed: {exc}", file=sys.stderr)
    sys.exit(2)

target = Path(sys.argv[1])
try:
    lock = LocalFs().acquire_advisory_lock(target, timeout_s=1.0)
except FsError as exc:
    if "win32" not in str(exc):
        print(f"refused without naming the platform: {exc}", file=sys.stderr)
        sys.exit(3)
else:
    print(f"acquire returned {lock!r}", file=sys.stderr)
    sys.exit(3)
if target.with_suffix(target.suffix + ".lock").exists():
    print("acquire left a sidecar", file=sys.stderr)
    sys.exit(3)
sys.exit(0)
"""


def _child_env() -> dict[str, str]:
    """The parent's ``sys.path`` as the child's ``PYTHONPATH``, so a worker
    process imports the same ``fs_local`` this test run imported."""
    return {**os.environ, "PYTHONPATH": os.pathsep.join(entry for entry in sys.path if entry)}


def _crash_line(stderr: str) -> str:
    lines = [line for line in stderr.strip().splitlines() if line.strip()]
    return lines[-1] if lines else "(no stderr)"


def test_three_contenders_never_hold_the_lock_at_once(fs, tmp_path, monkeypatch):
    """A holds the lock; B's acquire, in a thread, polls the sidecar; A
    releases; C acquires from the main thread. Exactly one of B and C may
    return a lock -- the other times out while that lock is held. ``flock``
    conflicts between open file descriptions even inside one process, so
    three descriptors in one process stand for three processes."""
    target = tmp_path / "ledger"
    holder_a = fs.acquire_advisory_lock(target, timeout_s=1.0)

    real_flock = fcntl.flock
    b_polled = threading.Event()
    outcomes: dict[str, object] = {}

    def _spy_flock(fd, operation):
        try:
            return real_flock(fd, operation)
        except OSError:
            if threading.current_thread() is contender_b and operation & fcntl.LOCK_NB:
                b_polled.set()
            raise

    def _acquire_b():
        try:
            outcomes["b"] = LocalFs().acquire_advisory_lock(target, timeout_s=1.0)
        except BaseException as exc:  # handed to the main thread, re-raised there
            outcomes["b"] = exc

    monkeypatch.setattr(fcntl, "flock", _spy_flock)
    contender_b = threading.Thread(target=_acquire_b, daemon=True)
    contender_b.start()
    assert b_polled.wait(timeout=5.0), "B never polled the held sidecar"

    fs.release_advisory_lock(holder_a)
    try:
        outcomes["c"] = LocalFs().acquire_advisory_lock(target, timeout_s=0.5)
    except FsError as exc:
        outcomes["c"] = exc
    contender_b.join(timeout=5.0)
    assert not contender_b.is_alive(), "B's acquire ran past its 1 s timeout"

    b, c = outcomes["b"], outcomes["c"]
    if isinstance(b, BaseException) and not isinstance(b, FsError):
        raise b
    locks = [outcome for outcome in (b, c) if isinstance(outcome, AdvisoryLock)]
    try:
        assert len(locks) == 1, f"B and C both hold the lock: B={b!r} C={c!r}"
        assert any(isinstance(outcome, FsError) and "timed out" in str(outcome) for outcome in (b, c)), (
            f"the contender without the lock did not time out: B={b!r} C={c!r}"
        )
    finally:
        for lock in locks:
            fs.release_advisory_lock(lock)


def test_three_processes_never_overlap_inside_the_lock(tmp_path):
    """Three worker processes, 100 rounds each, on one lock path: inside the
    lock each creates a marker with ``O_EXCL`` and removes it, so a second
    holder inside the lock finds the marker and exits 3. Workers are plain
    subprocesses (never ``multiprocessing``), so no start method, pickling or
    monkeypatch reaches them; they share one 120 s wall deadline. Not a row
    node: its red shows only when the race lands in a run."""
    target = tmp_path / "ledger"
    wall_s = 120.0
    workers = [
        subprocess.Popen(
            [sys.executable, "-c", _WORKER, str(target), "100"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            env=_child_env(),
        )
        for _ in range(3)
    ]
    deadline = time.monotonic() + wall_s
    results: list[tuple[int, str]] = []
    try:
        for worker in workers:
            _, stderr = worker.communicate(timeout=max(0.0, deadline - time.monotonic()))
            results.append((worker.returncode, stderr))
    except subprocess.TimeoutExpired:
        for worker in workers:
            worker.kill()
        for worker in workers:
            worker.communicate()
        pytest.fail(f"three lock workers ran past the {wall_s} s wall time")
    assert [code for code, _ in results] == [0, 0, 0], results


def test_release_unlinks_the_sidecar_before_it_unlocks(fs, tmp_path, monkeypatch):
    """Release removes the sidecar while it still holds the lock, then
    unlocks, then closes, and no sidecar is left behind."""
    lock = fs.acquire_advisory_lock(tmp_path / "ledger", timeout_s=1.0)
    events: list[str] = []
    real_unlink, real_remove, real_close, real_flock = os.unlink, os.remove, os.close, fcntl.flock

    def _unlink(path, *args, **kwargs):
        if Path(path) == lock.path:
            events.append("unlink")
        return real_unlink(path, *args, **kwargs)

    def _remove(path, *args, **kwargs):
        if Path(path) == lock.path:
            events.append("unlink")
        return real_remove(path, *args, **kwargs)

    def _close(fd):
        if fd == lock.handle:
            events.append("close")
        return real_close(fd)

    def _flock(fd, operation):
        if fd == lock.handle and operation == fcntl.LOCK_UN:
            events.append("unlock")
        return real_flock(fd, operation)

    with monkeypatch.context() as patch:
        patch.setattr(os, "unlink", _unlink)
        patch.setattr(os, "remove", _remove)
        patch.setattr(os, "close", _close)
        patch.setattr(fcntl, "flock", _flock)
        fs.release_advisory_lock(lock)

    assert events == ["unlink", "unlock", "close"]
    assert not lock.path.exists()


def test_release_leaves_a_sidecar_that_names_another_file(fs, tmp_path):
    """An old-code releaser's unlink by path, then a fresh caller's open,
    leave another file at the sidecar path. Release must leave that file
    alone -- it belongs to whoever opened it -- and still unlock and close
    its own descriptor."""
    lock = fs.acquire_advisory_lock(tmp_path / "ledger", timeout_s=1.0)
    lock.path.unlink()
    lock.path.write_text("", encoding="utf-8")
    other_inode = lock.path.stat().st_ino

    fs.release_advisory_lock(lock)

    assert lock.path.exists(), "release removed a file it does not hold"
    assert lock.path.stat().st_ino == other_inode
    with pytest.raises(OSError):
        os.fstat(lock.handle)  # the held descriptor is closed


def test_acquire_retries_when_the_locked_sidecar_was_unlinked(fs, tmp_path, monkeypatch):
    """A release landing between this acquire's open and its lock leaves it
    holding an inode no longer at the path; acquire must close it, reopen
    the path and lock the file the path names."""
    target = tmp_path / "ledger"
    sidecar = tmp_path / "ledger.lock"
    real_flock = fcntl.flock
    locked_inodes: list[int] = []

    def _flock(fd, operation):
        result = real_flock(fd, operation)
        if operation == fcntl.LOCK_EX | fcntl.LOCK_NB:
            locked_inodes.append(os.fstat(fd).st_ino)
            if len(locked_inodes) == 1:
                sidecar.unlink()
                sidecar.write_text("", encoding="utf-8")
        return result

    with monkeypatch.context() as patch:
        patch.setattr(fcntl, "flock", _flock)
        lock = fs.acquire_advisory_lock(target, timeout_s=1.0)
    try:
        assert len(locked_inodes) == 2, locked_inodes
        assert locked_inodes[0] != locked_inodes[1]
        assert os.fstat(lock.handle).st_ino == lock.path.stat().st_ino
    finally:
        fs.release_advisory_lock(lock)


def test_acquire_times_out_across_retries(fs, tmp_path, monkeypatch):
    """A sidecar replaced after every successful lock never names the held
    file, so acquire keeps retrying -- and still raises its timeout once
    ``timeout_s`` passes, never running past the deadline. The spy stops
    replacing the sidecar after 5 s, so an acquire that lost its deadline
    check returns a lock and fails here instead of hanging the suite (the
    independent review of Story 136.7, M1)."""
    sidecar = tmp_path / "ledger.lock"
    real_flock = fcntl.flock
    replaced: list[int] = []
    start = time.monotonic()

    def _flock(fd, operation):
        result = real_flock(fd, operation)
        if operation == fcntl.LOCK_EX | fcntl.LOCK_NB and time.monotonic() - start < 5.0:
            sidecar.unlink()
            sidecar.write_text("", encoding="utf-8")
            replaced.append(fd)
        return result

    with monkeypatch.context() as patch:
        patch.setattr(fcntl, "flock", _flock)
        with pytest.raises(FsError, match="timed out"):
            fs.acquire_advisory_lock(tmp_path / "ledger", timeout_s=0.3)
    elapsed = time.monotonic() - start
    assert len(replaced) >= 2, replaced
    assert elapsed < 2.0


def test_acquire_closes_a_mismatched_descriptor_before_it_reopens_and_never_sleeps(fs, tmp_path, monkeypatch):
    """On a mismatch acquire closes the descriptor it locked, then reopens the
    path at once: no descriptor that still holds a lock on an unlinked file is
    leaked, and no poll interval is slept between the close and the reopen
    (the independent review of Story 136.7, M1)."""
    sidecar = tmp_path / "ledger.lock"
    real_flock, real_close, real_open, real_sleep = fcntl.flock, os.close, os.open, time.sleep
    first: list[int] = []
    events: list[str] = []

    def _flock(fd, operation):
        result = real_flock(fd, operation)
        if operation == fcntl.LOCK_EX | fcntl.LOCK_NB and not first:
            first.append(fd)
            sidecar.unlink()
            sidecar.write_text("", encoding="utf-8")
        return result

    def _close(fd):
        if first and fd == first[0] and "close" not in events:
            events.append("close")
        return real_close(fd)

    def _open(path, flags, *args, **kwargs):
        if Path(path) == sidecar:
            events.append("open")
        return real_open(path, flags, *args, **kwargs)

    def _sleep(seconds):
        events.append("sleep")
        return real_sleep(seconds)

    with monkeypatch.context() as patch:
        patch.setattr(fcntl, "flock", _flock)
        patch.setattr(os, "close", _close)
        patch.setattr(os, "open", _open)
        patch.setattr(time, "sleep", _sleep)
        lock = fs.acquire_advisory_lock(tmp_path / "ledger", timeout_s=1.0)
    try:
        assert events == ["open", "close", "open"]
    finally:
        fs.release_advisory_lock(lock)


def test_acquire_closes_and_refuses_when_the_sidecar_cannot_be_checked(fs, tmp_path, monkeypatch):
    """A stat failure other than a missing path, once the lock is taken,
    closes the locked descriptor and refuses with ``FsError``, never a raw
    ``OSError`` (the independent review of Story 136.7, M1)."""
    sidecar = tmp_path / "ledger.lock"
    real_flock, real_close, real_stat = fcntl.flock, os.close, os.stat
    locked: list[int] = []
    closed: list[int] = []

    def _flock(fd, operation):
        result = real_flock(fd, operation)
        if operation == fcntl.LOCK_EX | fcntl.LOCK_NB:
            locked.append(fd)
        return result

    def _close(fd):
        closed.append(fd)
        return real_close(fd)

    def _stat(path, *args, **kwargs):
        if locked and Path(path) == sidecar:
            raise PermissionError(13, "Permission denied", str(path))
        return real_stat(path, *args, **kwargs)

    with monkeypatch.context() as patch:
        patch.setattr(fcntl, "flock", _flock)
        patch.setattr(os, "close", _close)
        patch.setattr(os, "stat", _stat)
        with pytest.raises(FsError, match="cannot check lock file"):
            fs.acquire_advisory_lock(tmp_path / "ledger", timeout_s=1.0)
    assert locked and locked[0] in closed


def test_acquire_refuses_on_win32_before_it_creates_the_parent(fs, tmp_path, monkeypatch):
    """The win32 refusal comes before the ``mkdir``: a lock path whose parent
    directory does not exist leaves no directory behind (the independent
    review of Story 136.7, M1)."""
    parent = tmp_path / "absent"
    with monkeypatch.context() as patch:
        patch.setattr(sys, "platform", "win32")
        with pytest.raises(FsError, match="win32"):
            fs.acquire_advisory_lock(parent / "ledger", timeout_s=1.0)
    assert not parent.exists()


def test_a_negative_timeout_opens_nothing(fs, tmp_path):
    """The negative-timeout refusal comes before the ``mkdir`` and the open,
    so it creates no directory, no sidecar and leaks no descriptor."""
    parent = tmp_path / "absent"
    with pytest.raises(FsError, match="timeout_s must be >= 0"):
        fs.acquire_advisory_lock(parent / "ledger", timeout_s=-1)
    assert not parent.exists()
    assert not (parent / "ledger.lock").exists()


def test_fs_local_imports_and_refuses_without_fcntl(tmp_path):
    """Where ``fcntl`` does not exist (win-64, which ``pyforge-foundry-full``
    installs marshal on), ``fs_local`` still imports and its acquire refuses
    naming the platform, leaving no sidecar (DW-FU-4-9)."""
    target = tmp_path / "ledger"
    child = subprocess.run(
        [sys.executable, "-c", _NO_FCNTL_WORKER, str(target)],
        capture_output=True,
        text=True,
        timeout=60,
        env=_child_env(),
    )
    assert child.returncode != 1, f"crash: {_crash_line(child.stderr)}"
    assert child.returncode == 0, f"worker exited {child.returncode}: {child.stderr.strip()}"


def test_acquire_refuses_on_win32_before_any_open(fs, tmp_path, monkeypatch):
    """On win32 marshal's locks refuse (no second lock implementation),
    before acquire creates a directory or opens a sidecar."""
    target = tmp_path / "ledger"
    with monkeypatch.context() as patch:
        patch.setattr(sys, "platform", "win32")
        with pytest.raises(FsError, match="win32"):
            fs.acquire_advisory_lock(target, timeout_s=1.0)
    assert not (tmp_path / "ledger.lock").exists()


# --- list_dir (Story 136.4, AD-36 amended) ------------------------------------


def test_list_dir_names_entries_without_following_links(fs, tmp_path):
    """A per-skill tree's entries are named as they are, a symlinked or dangling entry included: sync and conform
    judge each link by its own target, so ``list_dir`` never follows one."""
    tree = tmp_path / "skills"
    tree.mkdir()
    (tree / "plain").write_text("", encoding="utf-8")
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    (elsewhere / "inner").write_text("", encoding="utf-8")
    (tree / "linked").symlink_to(elsewhere)
    (tree / "dangling").symlink_to(tmp_path / "missing")
    assert fs.list_dir(tree) == ("dangling", "linked", "plain")


def test_list_dir_raises_fs_error_for_a_missing_directory(fs, tmp_path):
    with pytest.raises(FsError):
        fs.list_dir(tmp_path / "absent")


# --- open_append / append_held / held_file_state / close_append (Story 82.4) ----
#
# The supervisor's held-descriptor journal writer (DW-FU-3-4-8): one descriptor
# opened at attach, written through for the run's life, and compared against
# whatever the path names NOW.

_running_as_root = hasattr(os, "geteuid") and os.geteuid() == 0


@pytest.fixture
def held(fs, tmp_path):
    """An ``AppendHandle`` on a journal that already holds one line, closed
    after the test."""
    journal = tmp_path / "journal.jsonl"
    journal.write_text('{"seed": 1}\n', encoding="utf-8")
    handle = fs.open_append(journal)
    try:
        yield handle
    finally:
        fs.close_append(handle)


def test_open_append_returns_a_handle_on_the_path_and_appends_through_it(fs, tmp_path):
    journal = tmp_path / "journal.jsonl"
    journal.write_text('{"seed": 1}\n', encoding="utf-8")

    handle = fs.open_append(journal)
    try:
        assert isinstance(handle, AppendHandle)
        assert handle.path == journal
        fs.append_held(handle, '{"a": 1}', fsync=False)
        fs.append_held(handle, '{"a": 2}', fsync=True)
    finally:
        fs.close_append(handle)

    assert journal.read_text(encoding="utf-8") == '{"seed": 1}\n{"a": 1}\n{"a": 2}\n'


def test_open_append_never_creates_a_missing_file(fs, tmp_path):
    """No ``O_CREAT``: a journal that was removed must never be silently
    recreated by the one writer whose job is to notice that."""
    missing = tmp_path / "gone.jsonl"

    with pytest.raises(FsError):
        fs.open_append(missing)

    assert not missing.exists()


def test_open_append_raises_fs_error_for_an_unwritable_file(fs, tmp_path):
    if _running_as_root:
        pytest.skip("root bypasses file permissions")
    journal = tmp_path / "journal.jsonl"
    journal.write_text("seed\n", encoding="utf-8")
    journal.chmod(0o444)

    with pytest.raises(FsError):
        fs.open_append(journal)


def test_append_held_refuses_an_embedded_newline_and_writes_nothing(fs, held):
    with pytest.raises(FsError, match="embedded newline"):
        fs.append_held(held, "a\nb", fsync=False)

    assert held.path.read_text(encoding="utf-8") == '{"seed": 1}\n'


def test_append_held_raises_fs_error_on_a_short_write(fs, held, monkeypatch):
    monkeypatch.setattr(os, "write", lambda fd, data: len(data) - 1)

    with pytest.raises(FsError, match="short write"):
        fs.append_held(held, '{"a": 1}', fsync=False)


def test_append_held_calls_os_fsync_only_when_requested(fs, held, monkeypatch):
    calls: list[int] = []
    real_fsync = os.fsync
    monkeypatch.setattr(os, "fsync", lambda fd: (calls.append(fd), real_fsync(fd))[1])

    fs.append_held(held, '{"a": 1}', fsync=False)
    assert calls == []
    fs.append_held(held, '{"a": 2}', fsync=True)
    assert len(calls) == 1


def test_append_held_after_close_raises_fs_error_not_a_raw_oserror(fs, tmp_path):
    journal = tmp_path / "journal.jsonl"
    journal.write_text("seed\n", encoding="utf-8")
    handle = fs.open_append(journal)
    fs.close_append(handle)

    with pytest.raises(FsError):
        fs.append_held(handle, "x", fsync=False)


def test_close_append_never_raises_even_when_the_descriptor_is_already_closed(fs, tmp_path):
    journal = tmp_path / "journal.jsonl"
    journal.write_text("seed\n", encoding="utf-8")
    handle = fs.open_append(journal)
    fs.close_append(handle)

    fs.close_append(handle)  # a second close must be a no-op, never an exception
    fs.close_append(AppendHandle(path=journal, handle="not-a-descriptor"))


def test_held_file_state_is_healthy_for_an_untouched_journal(fs, held):
    state = fs.held_file_state(held)

    assert state == HeldFileState(present=True, same_file=True, size=len('{"seed": 1}\n'), writable=True)


def test_held_file_state_stays_the_same_file_after_other_writers_append(fs, held):
    """Other writers (a ``supervisor-spawn`` entry, a landing) only GROW the
    journal: same file, larger size."""
    before = fs.held_file_state(held)
    fs.append_line(held.path, '{"other": "writer"}', fsync=False)

    after = fs.held_file_state(held)

    assert after.present and after.same_file and after.writable
    assert after.size == before.size + len('{"other": "writer"}\n')


def test_held_file_state_counts_bytes_appended_through_the_handle_itself(fs, held):
    fs.append_held(held, '{"mine": 1}', fsync=False)

    assert fs.held_file_state(held).size == len('{"seed": 1}\n{"mine": 1}\n')


def test_held_file_state_reports_not_the_same_file_after_a_rename_over(fs, held, tmp_path):
    """The agent session replacing the journal -- ``mv`` a lookalike over it --
    leaves the supervisor holding the OLD inode."""
    impostor = tmp_path / "impostor.jsonl"
    impostor.write_text("x" * 5000, encoding="utf-8")
    os.replace(impostor, held.path)

    state = fs.held_file_state(held)

    assert state.present is True
    assert state.same_file is False
    assert state.size == 5000  # the PATH's size, not the held file's


def test_held_file_state_reports_absent_after_the_file_is_unlinked(fs, held):
    held.path.unlink()

    assert fs.held_file_state(held) == HeldFileState(present=False, same_file=False, size=0, writable=False)


def test_held_file_state_reports_a_smaller_size_after_a_truncate(fs, held):
    fs.append_held(held, '{"mine": 1}', fsync=False)
    full = fs.held_file_state(held).size

    os.truncate(held.path, 3)
    state = fs.held_file_state(held)

    assert state.same_file is True  # truncation keeps the inode
    assert state.size == 3 < full


@pytest.mark.skipif(_running_as_root, reason="root bypasses file permissions")
def test_held_file_state_reports_read_only_while_the_held_descriptor_still_accepts_appends(fs, held):
    """A held descriptor does not notice ``chmod``: the append below succeeds,
    which is exactly why read-only is read from ``writable`` and never from a
    failing write."""
    held.path.chmod(0o444)

    state = fs.held_file_state(held)
    fs.append_held(held, '{"still": "writes"}', fsync=False)  # must not raise

    assert state.present is True
    assert state.same_file is True
    assert state.writable is False
    assert held.path.read_text(encoding="utf-8").endswith('{"still": "writes"}\n')


def test_held_file_state_raises_fs_error_when_the_path_cannot_be_inspected(fs, held, monkeypatch):
    def _boom(path, *args, **kwargs):
        raise PermissionError(13, "Permission denied")

    monkeypatch.setattr(os, "stat", _boom)

    with pytest.raises(FsError):
        fs.held_file_state(held)
