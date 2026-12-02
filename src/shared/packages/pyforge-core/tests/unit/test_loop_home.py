"""``pyforge.core.loop_home``: the one loop-home root resolver (marshal Story 136.1, spec-pyforge-core:CAP-15)."""

from __future__ import annotations

from pathlib import Path

import pytest

from pyforge.core import loop_home


def test_an_absolute_override_is_the_root(tmp_path):
    assert loop_home.loop_home_root({"BMAD_LOOP_HOME_ROOT": str(tmp_path / "homes")}) == tmp_path / "homes"


def test_a_tilde_override_is_expanded(tmp_path, monkeypatch):
    monkeypatch.setenv("HOME", str(tmp_path))
    assert loop_home.loop_home_root({"BMAD_LOOP_HOME_ROOT": "~/homes"}) == tmp_path / "homes"


def test_a_relative_override_is_anchored_at_the_working_directory(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    root = loop_home.loop_home_root({"BMAD_LOOP_HOME_ROOT": "rel/homes"})
    assert root.is_absolute()
    assert root == tmp_path / "rel" / "homes"


def test_an_empty_override_reads_as_unset(tmp_path, monkeypatch):
    monkeypatch.setenv("HOME", str(tmp_path))
    assert loop_home.loop_home_root({"BMAD_LOOP_HOME_ROOT": ""}) == tmp_path / ".bmad-loops"


def test_a_whitespace_override_reads_as_unset(tmp_path, monkeypatch):
    monkeypatch.setenv("HOME", str(tmp_path))
    assert loop_home.loop_home_root({"BMAD_LOOP_HOME_ROOT": "  \t "}) == tmp_path / ".bmad-loops"
    assert loop_home.loop_home_root_override({"BMAD_LOOP_HOME_ROOT": "  \t "}) is None


def test_unset_reads_home_bmad_loops(tmp_path, monkeypatch):
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.delenv("BMAD_LOOP_HOME_ROOT", raising=False)
    assert loop_home.loop_home_root() == tmp_path / ".bmad-loops"
    assert loop_home.LOOP_HOME_DIRNAME == ".bmad-loops"
    assert loop_home.ENV_LOOP_HOME_ROOT == "BMAD_LOOP_HOME_ROOT"


def test_an_empty_environ_ignores_the_process_environment(tmp_path, monkeypatch):
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.setenv("BMAD_LOOP_HOME_ROOT", str(tmp_path / "override"))
    assert loop_home.loop_home_root(environ={}) == tmp_path / ".bmad-loops"
    assert loop_home.loop_home_root_override(environ={}) is None
    assert loop_home.loop_home_root() == tmp_path / "override"


def test_the_override_is_none_when_unset(monkeypatch):
    monkeypatch.delenv("BMAD_LOOP_HOME_ROOT", raising=False)
    assert loop_home.loop_home_root_override() is None


def test_no_home_raises_when_unset_and_the_override_wins_without_one(tmp_path, monkeypatch):

    def _no_home(cls=None):
        raise RuntimeError("Could not determine home directory.")

    monkeypatch.setattr(Path, "home", classmethod(_no_home))
    with pytest.raises(RuntimeError, match="home directory"):
        loop_home.loop_home_root({})
    assert loop_home.loop_home_root({"BMAD_LOOP_HOME_ROOT": str(tmp_path / "homes")}) == tmp_path / "homes"
