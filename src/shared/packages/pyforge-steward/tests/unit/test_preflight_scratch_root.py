"""Story 155.2 (spec-pyforge-steward CAP-159, amended 2026-11-29; ruling D19): the preflight's scratch lands on disk.

``_mk_scratch_root`` with no ``scratch_parent`` used the system temp directory, which was tmpfs on 2026-11-29: herald's
built-site lane failed there and 60 of the next 72 pushes skipped the preflight. It now keeps an on-disk ``TMPDIR`` and
otherwise (``TMPDIR`` unset, or on tmpfs) creates ``~/.cache/pyforge-preflight-tmp`` and puts the scratch there. The
mount table is faked; nothing here reads the machine's.
"""

from __future__ import annotations

from pathlib import Path

from pyforge.steward import preflight


def _mounts(tmp_path: Path) -> str:
    return f"/dev/sda1 / ext4 rw 0 0\ntmpfs {tmp_path / 'ram'} tmpfs rw 0 0\n"


def _root(tmp_path: Path, environ: dict[str, str]) -> Path:
    home = tmp_path / "home"
    return preflight._mk_scratch_root(None, environ=environ, home=home, mounts=lambda: _mounts(tmp_path))


def test_scratch_root_moves_off_a_tmpfs_tmpdir_to_the_on_disk_default(tmp_path: Path) -> None:
    (tmp_path / "ram").mkdir()

    root = _root(tmp_path, {"TMPDIR": str(tmp_path / "ram")})

    assert root.parent == tmp_path / "home" / ".cache" / "pyforge-preflight-tmp"
    assert root.name.startswith(preflight.SCRATCH_DIR_PREFIX)
    assert root.is_dir()


def test_scratch_root_with_tmpdir_unset_uses_the_on_disk_default(tmp_path: Path) -> None:
    root = _root(tmp_path, {})

    assert root.parent == tmp_path / "home" / ".cache" / "pyforge-preflight-tmp"
    assert root.is_dir()


def test_scratch_root_keeps_an_on_disk_tmpdir(tmp_path: Path) -> None:
    disk = tmp_path / "disk"
    disk.mkdir()

    root = _root(tmp_path, {"TMPDIR": str(disk)})

    assert root.parent == disk
    assert not (tmp_path / "home" / ".cache").exists()


def test_scratch_root_named_by_the_caller_wins(tmp_path: Path) -> None:
    named = tmp_path / "named"

    root = preflight._mk_scratch_root(named, environ={}, home=tmp_path / "home", mounts=lambda: _mounts(tmp_path))

    assert root.parent == named
