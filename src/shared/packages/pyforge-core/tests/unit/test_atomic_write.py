"""Unit tests for ``pyforge.core.atomic_write`` (Story 14.2, CAP-2).

Covers the intent contract's I/O & Edge-Case Matrix: happy paths (text /
bytes / callback), missing-parent-dir creation, ``write_fn`` failure
cleanup, ``os.replace`` failure cleanup, the ``mode`` chmod-before-replace
behavior, the UMASK-RESPECTING default applied when ``mode`` is omitted
(never a silent narrowing to ``mkstemp``'s private ``0o600``), and -- the
review-pass-2 correction this story's re-derivation exists to prove -- that
the umask probe-and-restore pair is lock-guarded and cannot corrupt the
process-wide umask under concurrent callers.
"""

from __future__ import annotations

import os
import threading
from pathlib import Path

import pytest
from pyforge.core.atomic_write import (
    atomic_write,
    atomic_write_bytes,
    atomic_write_text,
)


def _leftovers(directory: Path, *keep: str) -> list[Path]:
    return [p for p in directory.iterdir() if p.name not in keep]


def test_atomic_write_text_happy_path_leaves_no_temp_file(tmp_path):
    target = tmp_path / "marker.txt"
    atomic_write_text(target, "hello\n")
    assert target.read_text(encoding="utf-8") == "hello\n"
    assert _leftovers(tmp_path, "marker.txt") == []


def test_atomic_write_bytes_happy_path_with_mode(tmp_path):
    target = tmp_path / "marker.bin"
    atomic_write_bytes(target, b"\x00\x01", mode=0o644)
    assert target.read_bytes() == b"\x00\x01"
    if os.name == "posix":
        assert target.stat().st_mode & 0o777 == 0o644
    assert _leftovers(tmp_path, "marker.bin") == []


def test_atomic_write_callback_happy_path_receives_unopened_path(tmp_path):
    target = tmp_path / "marker.json"
    seen: list[Path] = []

    def write_fn(tmp: Path) -> None:
        seen.append(tmp)
        # The primitive hands back a path that already exists (mkstemp) but
        # is empty -- the callback is free to open/populate it itself.
        assert tmp.exists()
        assert tmp.read_bytes() == b""
        tmp.write_text('{"a": 1}', encoding="utf-8")

    atomic_write(target, write_fn)
    assert seen and seen[0].parent == tmp_path
    assert target.read_text(encoding="utf-8") == '{"a": 1}'


def test_atomic_write_creates_missing_parent_dir(tmp_path):
    target = tmp_path / "nested" / "deeper" / "marker.txt"
    atomic_write_text(target, "x")
    assert target.read_text(encoding="utf-8") == "x"


def test_atomic_write_overwrites_existing_content(tmp_path):
    target = tmp_path / "marker.txt"
    target.write_text("old", encoding="utf-8")
    atomic_write_text(target, "new")
    assert target.read_text(encoding="utf-8") == "new"


def test_write_fn_raises_removes_temp_file_and_reraises_unchanged(tmp_path):
    target = tmp_path / "marker.txt"

    def boom(tmp: Path) -> None:
        raise ValueError("mid-write failure")

    with pytest.raises(ValueError, match="mid-write failure"):
        atomic_write(target, boom)
    assert not target.exists()
    assert _leftovers(tmp_path) == []


def test_os_replace_failure_removes_temp_file_and_reraises_oserror(tmp_path, monkeypatch):
    target = tmp_path / "marker.txt"

    def boom_replace(*_args, **_kwargs):
        raise OSError("simulated cross-device failure")

    monkeypatch.setattr(os, "replace", boom_replace)
    with pytest.raises(OSError, match="simulated cross-device failure"):
        atomic_write_text(target, "x")
    assert not target.exists()
    assert _leftovers(tmp_path) == []


def test_chmod_failure_removes_temp_file_and_reraises_oserror(tmp_path, monkeypatch):
    """The third documented failure source (Design Notes: "from write_fn,
    from the mode chmod, or from os.replace") gets the same cleanup as the
    other two -- review pass 3 finding: previously untested."""
    target = tmp_path / "marker.txt"

    def boom_chmod(*_args, **_kwargs):
        raise OSError("simulated chmod failure")

    monkeypatch.setattr(os, "chmod", boom_chmod)
    with pytest.raises(OSError, match="simulated chmod failure"):
        atomic_write_text(target, "x", mode=0o644)
    assert not target.exists()
    assert _leftovers(tmp_path) == []


def test_atomic_write_text_custom_encoding(tmp_path):
    target = tmp_path / "marker.txt"
    atomic_write_text(target, "héllo", encoding="utf-8")
    assert target.read_text(encoding="utf-8") == "héllo"


@pytest.mark.skipif(os.name != "posix", reason="umask semantics are POSIX-specific")
def test_atomic_write_no_mode_uses_umask_respecting_default_022(tmp_path):
    """Review-pass correction (Design Notes): ``mode=None`` (the default)
    must NOT leave the file at ``mkstemp``'s private ``0o600`` -- it must
    compute a umask-respecting default internally, exactly as if the temp
    file had been created via ``os.open(..., 0o666)`` in the first place."""
    old_umask = os.umask(0o022)
    try:
        target = tmp_path / "marker.txt"
        atomic_write_text(target, "x")
        assert target.stat().st_mode & 0o777 == 0o666 & ~0o022
        assert target.stat().st_mode & 0o777 != 0o600
    finally:
        os.umask(old_umask)


@pytest.mark.skipif(os.name != "posix", reason="umask semantics are POSIX-specific")
def test_atomic_write_no_mode_uses_umask_respecting_default_077(tmp_path):
    """Same guarantee under a stricter umask -- the default tracks whatever
    the CURRENT process umask is, not a fixed value."""
    old_umask = os.umask(0o077)
    try:
        target = tmp_path / "marker.bin"
        atomic_write_bytes(target, b"\x00")
        assert target.stat().st_mode & 0o777 == 0o666 & ~0o077
    finally:
        os.umask(old_umask)


@pytest.mark.skipif(os.name != "posix", reason="umask semantics are POSIX-specific")
def test_atomic_write_restores_the_process_umask_after_computing_the_default(tmp_path):
    """The umask probe (``os.umask(0)`` then restore) must leave the
    process-global umask exactly as it found it -- a leaked zero umask
    would loosen permissions for every other write in the process."""
    old_umask = os.umask(0o027)
    try:
        atomic_write_text(tmp_path / "marker.txt", "x")
        # Querying the umask is itself only possible via the same
        # set-and-read-back idiom; the probe must have restored 0o027.
        probed = os.umask(0)
        os.umask(probed)
        assert probed == 0o027
    finally:
        os.umask(old_umask)


def test_atomic_write_explicit_mode_still_overrides_the_default(tmp_path):
    """An explicit ``mode=`` (e.g. ``herald/registry.py`` preserving a
    pre-existing tracked file's bits) is unaffected by the umask-respecting
    default -- it always wins."""
    if os.name != "posix":
        pytest.skip("permission bits are POSIX-specific")
    old_umask = os.umask(0o022)
    try:
        target = tmp_path / "marker.txt"
        atomic_write_text(target, "x", mode=0o600)
        assert target.stat().st_mode & 0o777 == 0o600
    finally:
        os.umask(old_umask)


@pytest.mark.skipif(os.name != "posix", reason="umask semantics are POSIX-specific")
def test_concurrent_atomic_writes_with_no_mode_never_corrupt_the_process_umask(tmp_path):
    """Review pass 2's main fix, proven under a forced-concurrency stress
    run: many threads calling ``atomic_write_text`` with ``mode=None``
    (racing the shared ``_apply_default_mode`` probe-compute-chmod critical
    section) must NEVER leave the process umask corrupted, and every
    thread's file must still land with the correct umask-respecting mode.

    Without the module-level ``threading.Lock()`` guarding the probe, a
    legal interleaving (T1:umask(0), T2:umask(0), T1:restore(old),
    T2:restore(0)) permanently zeroes the process umask -- this test forces
    many threads through the probe concurrently and in a tight loop
    specifically to make that interleaving likely to occur if the lock were
    ever removed, then asserts the umask is provably unharmed afterward."""
    old_umask = os.umask(0o022)
    try:
        expected_mode = 0o666 & ~0o022
        n_threads = 32
        n_rounds = 25
        barrier = threading.Barrier(n_threads)
        errors: list[BaseException] = []
        errors_lock = threading.Lock()

        def worker(index: int) -> None:
            try:
                barrier.wait()
                for round_ in range(n_rounds):
                    target = tmp_path / f"marker-{index}-{round_}.txt"
                    atomic_write_text(target, "x")
                    mode = target.stat().st_mode & 0o777
                    if mode != expected_mode:
                        raise AssertionError(
                            f"thread {index} round {round_}: mode {oct(mode)} != "
                            f"expected {oct(expected_mode)} -- umask corrupted mid-run"
                        )
            except BaseException as exc:  # noqa: BLE001 - collected, not swallowed
                with errors_lock:
                    errors.append(exc)

        threads = [threading.Thread(target=worker, args=(i,)) for i in range(n_threads)]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(timeout=30)

        assert not errors, f"concurrent atomic_write_text failures: {errors}"

        # The process umask itself must be exactly what it was before the
        # concurrent run -- provable corruption, not just mis-permissioned
        # files, is what the lock exists to prevent.
        probed = os.umask(0)
        os.umask(probed)
        assert probed == 0o022, (
            f"process umask corrupted by concurrent atomic_write callers: "
            f"expected 0o022, found {oct(probed)}"
        )
    finally:
        os.umask(old_umask)
