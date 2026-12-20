"""The landing's one status write marks the ticket's plan ``done`` on ``origin/main`` (marshal Story 139.6,
MARSHL-CAP-229 and MARSHL-CAP-277).

``dispatch_land.mark_plan_done_on_origin_main`` runs the ticket tree's own ``tickets.py mark`` (installed from this
checkout into a kit-built store, run through ``pyforge.core.ticket_tree``) in a throwaway worktree of the bare
remote's tip and pushes the plan it changed. The script runs, so the module is ``live_tree``.
"""

from __future__ import annotations

from pathlib import Path

import pytest
from _landing_store_support import STATION, git, scratch_landing, tip
from pyforge.core import ticket_tree

from pyforge.marshal.adapters.vcs_git import GitVcs
from pyforge.marshal.core.model import Severity
from pyforge.marshal.core.promotion import read_spec_status
from pyforge.marshal.core.verdict import Verdict, classify
from pyforge.marshal.dispatch_land import PLAN_MARK_FAILED_CODE, mark_plan_done_on_origin_main

pytestmark = pytest.mark.live_tree


def _checkout_root() -> Path:
    """This checkout, whose ``_bmad/method/scripts/tickets.py`` the scratch store runs."""
    here = Path(__file__).resolve()
    for candidate in here.parents:
        if (candidate / "pixi.toml").is_file() and (candidate / "_bmad").is_dir():
            return candidate
    raise AssertionError("could not locate the checkout root (pixi.toml + _bmad)")


def _plan_rel(clone: Path, ref: str) -> str:
    [row] = [row for row in ticket_tree.read_statuses(clone, STATION) if row.ref == ref]
    assert row.plan is not None
    return row.plan.relative_to(clone).as_posix()


def test_a_built_ticket_reads_done_on_origin_main_and_the_operator_checkout_is_untouched(tmp_path):
    remote, clone = scratch_landing(tmp_path, ["built", "in-progress"], script_from=_checkout_root())
    rel = _plan_rel(clone, "1.1")
    head = git(clone, "rev-parse", "HEAD").strip()
    before = tip(remote)

    finding = mark_plan_done_on_origin_main(GitVcs(), clone, STATION, "1.1")

    assert finding is None
    after = tip(remote)
    assert after != before
    assert read_spec_status(git(remote, "show", f"{after}:{rel}")) == "done"
    assert git(remote, "diff", "--name-only", before, after).split() == [rel]
    assert git(clone, "rev-parse", "HEAD").strip() == head
    assert read_spec_status((clone / rel).read_text(encoding="utf-8")) == "built"
    assert git(clone, "status", "--porcelain") == ""
    assert (
        len(
            [
                line
                for line in git(clone, "worktree", "list", "--porcelain").splitlines()
                if line.startswith("worktree ")
            ]
        )
        == 1
    )


def test_a_mark_the_script_refuses_is_a_registered_error_and_origin_main_is_as_it_was(tmp_path):
    remote, clone = scratch_landing(tmp_path, ["built"], script_from=_checkout_root())
    before = tip(remote)

    finding = mark_plan_done_on_origin_main(GitVcs(), clone, STATION, "1.9")

    assert finding is not None
    assert finding.code == PLAN_MARK_FAILED_CODE
    assert finding.severity is Severity.ERROR
    assert classify(finding.code) is Verdict.ERROR
    assert "1.9" in finding.message
    assert tip(remote) == before


def test_marking_a_plan_that_already_reads_done_on_origin_main_is_clean_and_pushes_nothing(tmp_path):
    """A re-run: the mark twice over the same remote, the second time from a checkout that was never pulled, is no
    finding, and the tip stays where the first mark put it (the retired ledger promotion was as idempotent)."""
    remote, clone = scratch_landing(tmp_path, ["built"], script_from=_checkout_root())
    assert mark_plan_done_on_origin_main(GitVcs(), clone, STATION, "1.1") is None
    marked_tip = tip(remote)

    assert mark_plan_done_on_origin_main(GitVcs(), clone, STATION, "1.1") is None

    assert tip(remote) == marked_tip
    assert read_spec_status((clone / _plan_rel(clone, "1.1")).read_text(encoding="utf-8")) == "built"
