"""The guards of the landing's one status write, ``dispatch_land.mark_plan_done_on_origin_main`` (marshal Story 139.6,
MARSHL-CAP-229 and MARSHL-CAP-277), and its re-run.

The ticket tree's script is not run here (``test_dispatch_land_marks_the_plan_live_tree.py`` runs the real one): a
stand-in for ``pyforge.core.ticket_tree.mark`` writes the status into the plan the way the script does, in the
throwaway worktree of a bare remote's tip. Real git, a kit-built store, nothing outside ``tmp_path``.
"""

from __future__ import annotations

from pathlib import Path

import pytest
from _landing_store_support import (
    STATION,
    git,
    install_refusing_pre_push_hook,
    scratch_landing,
    stand_in_ticket_mark,
    tip,
    with_status,
)
from pyforge.core import ticket_tree

from pyforge.marshal.adapters.vcs_git import GitVcs
from pyforge.marshal.core.model import Severity
from pyforge.marshal.core.promotion import read_spec_status
from pyforge.marshal.dispatch_land import PLAN_MARK_FAILED_CODE, mark_plan_done_on_origin_main


@pytest.fixture(autouse=True)
def _no_ambient_preflight_opt_out(monkeypatch):
    monkeypatch.delenv("PYFORGE_PREFLIGHT_SKIP", raising=False)
    monkeypatch.delenv("PYFORGE_PREFLIGHT_SKIP_REASON", raising=False)


def _plan_rel(clone: Path, ref: str) -> str:
    [row] = [row for row in ticket_tree.read_statuses(clone, STATION) if row.ref == ref]
    assert row.plan is not None
    return row.plan.relative_to(clone).as_posix()


def test_a_mark_that_leaves_the_plan_unfinished_is_an_error_even_though_it_was_pushed(tmp_path, monkeypatch):
    """The read-back: the publish went through, but the plan on ``origin/main`` does not read ``done``."""
    remote, clone = scratch_landing(tmp_path, ["built"])
    rel = _plan_rel(clone, "1.1")
    before = tip(remote)
    stand_in_ticket_mark(monkeypatch, "in-progress")

    finding = mark_plan_done_on_origin_main(GitVcs(), clone, STATION, "1.1")

    assert finding is not None
    assert finding.code == PLAN_MARK_FAILED_CODE
    assert finding.severity is Severity.ERROR
    assert "reads 'in-progress'" in finding.message and "not done" in finding.message
    assert finding.path == rel
    assert tip(remote) != before, "the write itself was published; only the read-back caught it"
    assert read_spec_status(git(remote, "show", f"{tip(remote)}:{rel}")) == "in-progress"


def test_the_mark_is_published_under_the_preflight_opt_out_and_the_hook_records_its_reason(tmp_path, monkeypatch):
    """The push opt-out: a hook that refuses unless ``PYFORGE_PREFLIGHT_SKIP=1`` lets the mark through, and the reason
    it journals names the sha, the plan's path and the story (CAP-277)."""
    remote, clone = scratch_landing(tmp_path, ["built"])
    rel = _plan_rel(clone, "1.1")
    skip_log = install_refusing_pre_push_hook(clone)
    before = tip(remote)
    stand_in_ticket_mark(monkeypatch, "done")

    finding = mark_plan_done_on_origin_main(GitVcs(), clone, STATION, "1.1")

    assert finding is None
    after = tip(remote)
    assert after != before
    assert read_spec_status(git(remote, "show", f"{after}:{rel}")) == "done"
    [logged] = skip_log.read_text(encoding="utf-8").splitlines()
    assert after in logged and rel in logged and "story 1.1" in logged
    assert git(clone, "status", "--porcelain") == ""


def test_marking_a_plan_that_already_reads_done_is_no_error_and_pushes_nothing(tmp_path, monkeypatch):
    remote, clone = scratch_landing(tmp_path, ["built"])
    asked = stand_in_ticket_mark(monkeypatch, "done")
    assert mark_plan_done_on_origin_main(GitVcs(), clone, STATION, "1.1") is None
    marked_tip = tip(remote)

    # The operator's checkout was never pulled: its own plan still reads `built`, `origin/main`'s reads `done`.
    again = mark_plan_done_on_origin_main(GitVcs(), clone, STATION, "1.1")

    assert again is None
    assert asked == ["1.1", "1.1"], "the second call did try the write; it changed nothing"
    assert tip(remote) == marked_tip
    assert (
        len([line for line in git(clone, "worktree", "list", "--porcelain").splitlines() if "worktree " in line]) == 1
    )


def test_a_plan_another_landing_already_marked_is_read_as_done_after_a_fresh_fetch(tmp_path, monkeypatch):
    """The checkout's ``origin/main`` is stale (another clone pushed the mark since its last fetch); the mark fetches
    again before it reads the plan, so a stale ref is never what it judges."""
    remote, clone = scratch_landing(tmp_path, ["built"])
    rel = _plan_rel(clone, "1.1")
    other = tmp_path / "other"
    git(tmp_path, "clone", "-q", str(remote), str(other))
    git(other, "config", "user.email", "t@example.com")
    git(other, "config", "user.name", "T")
    plan = other / rel
    plan.write_text(with_status(plan.read_text(encoding="utf-8"), "done"), encoding="utf-8")
    git(other, "commit", "-qam", "another landing marks it")
    git(other, "push", "-q", "origin", "main")
    stale = git(clone, "rev-parse", "origin/main").strip()
    assert stale != tip(remote)
    stand_in_ticket_mark(monkeypatch, "done")

    finding = mark_plan_done_on_origin_main(GitVcs(), clone, STATION, "1.1")

    assert finding is None
    assert git(clone, "rev-parse", "origin/main").strip() == tip(remote)


def test_a_write_that_changes_nothing_on_a_plan_not_yet_done_is_still_an_error(tmp_path, monkeypatch):
    """Only a plan that reads ``done`` on ``origin/main`` excuses an empty write: a script that did nothing to a
    ``built`` plan leaves the mark failed."""
    remote, clone = scratch_landing(tmp_path, ["built"])
    before = tip(remote)
    stand_in_ticket_mark(monkeypatch, "built")

    finding = mark_plan_done_on_origin_main(GitVcs(), clone, STATION, "1.1")

    assert finding is not None
    assert finding.code == PLAN_MARK_FAILED_CODE
    assert finding.severity is Severity.ERROR
    assert "changed nothing" in finding.message
    assert tip(remote) == before
