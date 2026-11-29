"""``herald deck currency`` over the real script and the real tree (herald Story 67.4;
spec-pyforge-herald CAP-66): the wrapper prints the script's one JSON report and exits
0 on either verdict, and passes the script's 2 through for a ``--root`` that is not a
readable tree."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from pyforge.herald import cli

# Story 52.1 (spec-pyforge-steward:CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree


def _repo_root() -> Path:
    return Path(__file__).resolve().parents[6]


def test_the_wrapper_prints_the_scripts_report_and_exits_zero(
    monkeypatch: pytest.MonkeyPatch, capfd: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.chdir(_repo_root())
    assert cli.main(["deck", "currency", "--json", "--deck", "pyforge-herald"]) == 0
    report = json.loads(capfd.readouterr().out)
    assert report["verdict"] in {"current", "drifted"}
    assert set(report["decks"]) == {"pyforge-herald"}
    assert all({"deck", "surface", "line"} <= set(finding) for finding in report["findings"])


def test_a_root_that_is_not_a_readable_tree_passes_the_scripts_two_through(
    monkeypatch: pytest.MonkeyPatch, capfd: pytest.CaptureFixture[str], tmp_path: Path
) -> None:
    monkeypatch.chdir(_repo_root())
    assert cli.main(["deck", "currency", "-j", "--root", str(tmp_path / "nonexistent")]) == 2
    assert "cannot run" in capfd.readouterr().err


def test_an_unknown_deck_passes_the_scripts_two_through_naming_the_slug(
    monkeypatch: pytest.MonkeyPatch, capfd: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.chdir(_repo_root())
    assert cli.main(["deck", "currency", "--json", "--deck", "pyforge-no-such-deck"]) == 2
    captured = capfd.readouterr()
    assert captured.out == ""
    assert "pyforge-no-such-deck" in captured.err and "cannot run" in captured.err
