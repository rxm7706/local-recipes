"""Unit tests for ``BmadLoopHarness.attach`` (Story 3.3, AD-3/AD-22): the argv, the inherited stdio, the relayed exit
code and the launch-failure mapping. ``subprocess.run`` is monkeypatched, since a real launch would need a live
bmad-loop run to attach to. ``test_loop_run.py`` covers the CLI-layer orchestration against a FAKE ``HarnessPort``."""

from __future__ import annotations

import subprocess

import pytest

import pyforge.marshal.adapters.harness_bmadloop as module
from pyforge.marshal.adapters.harness_bmadloop import BmadLoopHarness, HarnessError


@pytest.fixture
def harness() -> BmadLoopHarness:
    return BmadLoopHarness()


def test_attach_relays_the_real_returncode(harness, tmp_path, monkeypatch):
    calls: list[tuple[list[str], dict]] = []

    def _fake_run(argv, **kwargs):
        calls.append((list(argv), kwargs))
        return subprocess.CompletedProcess(args=argv, returncode=7)

    monkeypatch.setattr(module.subprocess, "run", _fake_run)
    assert harness.attach(tmp_path) == 7
    [(argv, kwargs)] = calls
    assert argv == ["bmad-loop", "attach"]
    assert kwargs["cwd"] == tmp_path
    # Inherits stdio -- no stdout/stderr/stdin override.
    assert "stdout" not in kwargs
    assert "stderr" not in kwargs
    assert "stdin" not in kwargs


def test_attach_raises_harness_error_on_launch_failure(harness, tmp_path, monkeypatch):
    def _fake_run(argv, **kwargs):
        raise FileNotFoundError("no such file: bmad-loop")

    monkeypatch.setattr(module.subprocess, "run", _fake_run)
    with pytest.raises(HarnessError, match="cannot launch bmad-loop attach"):
        harness.attach(tmp_path)


def test_attach_normalizes_a_negative_signal_returncode(harness, tmp_path, monkeypatch):
    """Review finding (Edge Case Hunter, verified live): a child killed by a
    signal reports a NEGATIVE ``returncode`` (POSIX convention, ``-N`` for
    signal ``N``) -- relayed raw, that gets OS-truncated by
    ``sys.exit``/``SystemExit`` into a different, misleading exit status.
    ``_normalize_returncode`` maps it to the standard ``128 + N`` shell
    convention instead."""

    def _fake_run(argv, **kwargs):
        return subprocess.CompletedProcess(args=argv, returncode=-9)  # SIGKILL

    monkeypatch.setattr(module.subprocess, "run", _fake_run)
    assert harness.attach(tmp_path) == 137
