"""Unit tests for the speed-budget 5 s / 10 s judgment (doctor bug 99.1).

The live module still times a real ``doctor check``. These tests call the
judgment with made medians so the pass, warn and fail bands can be proved
without waiting for a loaded host. The live measurement is not mocked away.
"""

from __future__ import annotations

import io
import sys

import pytest
from test_check_speed_budget import judge_speed_budget

_FIVE_RUNS_CPU = (4.80, 4.90, 5.00, 5.10, 5.20)
_FIVE_RUNS_WALL = (4.81, 4.91, 5.01, 5.11, 5.21)
_WARN_RUNS_CPU = (5.10, 5.20, 5.10, 5.00, 5.30)
_WARN_RUNS_WALL = (5.11, 5.21, 5.11, 5.01, 5.31)


def test_median_at_most_five_seconds_passes_with_no_warning(capsys, monkeypatch):
    monkeypatch.delenv("GITHUB_ACTIONS", raising=False)
    judge_speed_budget(4.90, _FIVE_RUNS_CPU, _FIVE_RUNS_WALL)
    judge_speed_budget(5.00, _FIVE_RUNS_CPU, _FIVE_RUNS_WALL)
    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err == ""


def test_median_over_five_and_at_most_ten_seconds_passes_and_warns(capsys, monkeypatch):
    monkeypatch.delenv("GITHUB_ACTIONS", raising=False)
    judge_speed_budget(5.10, _WARN_RUNS_CPU, _WARN_RUNS_WALL)
    judge_speed_budget(10.00, _WARN_RUNS_CPU, _WARN_RUNS_WALL)
    captured = capsys.readouterr()
    assert "WARN" in captured.out
    assert captured.out.count("WARN") == 2


def test_a_warning_names_the_median_cpu_and_the_five_runs(capsys, monkeypatch):
    monkeypatch.delenv("GITHUB_ACTIONS", raising=False)
    judge_speed_budget(5.10, _WARN_RUNS_CPU, _WARN_RUNS_WALL)
    warning = capsys.readouterr().out
    assert "5.10" in warning
    for cpu, wall in zip(_WARN_RUNS_CPU, _WARN_RUNS_WALL, strict=True):
        assert f"{cpu:.2f}/{wall:.2f}" in warning


def test_median_over_ten_seconds_fails(monkeypatch):
    monkeypatch.delenv("GITHUB_ACTIONS", raising=False)
    with pytest.raises(AssertionError, match="10.10"):
        judge_speed_budget(10.10, (10.00, 10.10, 10.10, 10.20, 10.30), (10.01, 10.11, 10.11, 10.21, 10.31))


def test_a_warning_in_ci_writes_a_github_warning_annotation(capsys, monkeypatch):
    monkeypatch.setenv("GITHUB_ACTIONS", "true")
    annotation = io.StringIO()
    monkeypatch.setattr(sys, "__stdout__", annotation)
    judge_speed_budget(5.10, _WARN_RUNS_CPU, _WARN_RUNS_WALL)
    local = capsys.readouterr().out
    assert "WARN" in local
    written = annotation.getvalue()
    assert written.startswith("::warning")
    assert "5.10" in written
    for cpu, wall in zip(_WARN_RUNS_CPU, _WARN_RUNS_WALL, strict=True):
        assert f"{cpu:.2f}/{wall:.2f}" in written


def test_a_pass_in_ci_writes_no_github_warning_annotation(monkeypatch):
    monkeypatch.setenv("GITHUB_ACTIONS", "true")
    annotation = io.StringIO()
    monkeypatch.setattr(sys, "__stdout__", annotation)
    judge_speed_budget(4.90, _FIVE_RUNS_CPU, _FIVE_RUNS_WALL)
    assert annotation.getvalue() == ""
