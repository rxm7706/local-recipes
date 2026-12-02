"""Marshal's ``_loop_home_root`` answers through ``pyforge.core.loop_home`` (marshal Story 136.1, AC5).

The override is read and anchored at the working directory when relative, as marshal always did; unset, the root is
``HOME/.bmad-loops``.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from pyforge.marshal.cli import init


def test_marshal_loop_home_root_reads_the_override(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("BMAD_LOOP_HOME_ROOT", str(tmp_path / "homes"))
    assert init._loop_home_root() == tmp_path / "homes"
    assert init._home_path("pyforge-x") == tmp_path / "homes" / "pyforge-x"


def test_marshal_loop_home_root_anchors_a_relative_override(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("BMAD_LOOP_HOME_ROOT", "rel")
    assert init._loop_home_root() == tmp_path / "rel"


def test_marshal_loop_home_root_reads_home_when_unset(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.delenv("BMAD_LOOP_HOME_ROOT", raising=False)
    assert init._loop_home_root() == tmp_path / ".bmad-loops"
