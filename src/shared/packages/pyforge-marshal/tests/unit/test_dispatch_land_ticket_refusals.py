"""The landing reads the ticket's plan and refuses before any push (marshal Story 139.6, MARSHL-CAP-229
and CAP-244).

On a scratch repository with a bare remote and a kit-built store, ``execute_dispatch_land`` reads the ticket's plan in
the dispatch worktree through ``pyforge.core.ticket_tree``: a ticket with no plan, or whose plan reads a status the
status table does not let land, is refused with ``MRS-DISP-072``; a ticket whose plan already reads ``done`` on
``origin/main`` is refused with ``MRS-DISP-073``. In each case the branch never reaches the remote.
"""

from __future__ import annotations

from pathlib import Path

import pytest
from _landing_store_support import git, scratch_landing, tip

from pyforge.marshal.adapters.fs_local import LocalFs
from pyforge.marshal.adapters.vcs_git import GitVcs
from pyforge.marshal.core import policy
from pyforge.marshal.core.dispatch import dispatch_worktree_branch
from pyforge.marshal.core.dispatch_landing import DispatchLandingVerdict
from pyforge.marshal.core.dispatch_verification import DispatchVerificationVerdict
from pyforge.marshal.dispatch_land import (
    PLAN_ALREADY_DONE_CODE,
    PLAN_NOT_LANDABLE_CODE,
    execute_dispatch_land,
    ticket_plan_row,
)

SLUG = "pyforge-marshal"


class _NoForge:
    def __getattr__(self, name):
        raise AssertionError(f"a refused landing reached the forge ({name})")


class _NoProcess:
    def run(self, *args, **kwargs):
        raise AssertionError("a refused landing started a process")


def _dispatch_worktree(tmp_path: Path, clone: Path, ref: str) -> Path:
    wt = tmp_path / "wt"
    git(clone, "worktree", "add", "-q", "-b", dispatch_worktree_branch(SLUG, ref), str(wt), "main")
    git(wt, "config", "user.email", "t@example.com")
    git(wt, "config", "user.name", "T")
    return wt


def _land(clone: Path, wt: Path, ref: str):
    effective, _ = policy.compose(project_slug=SLUG, project={}, flags={})
    return execute_dispatch_land(
        project_slug=SLUG,
        story_key=ref,
        worktree=wt,
        repo_root=clone,
        verification_verdict=DispatchVerificationVerdict.VERIFIED,
        effective=effective,
        fs=LocalFs(),
        vcs=GitVcs(),
        forge=_NoForge(),
        process=_NoProcess(),
    )


def _remote_heads(remote: Path) -> list[str]:
    return sorted(
        line.split()[1] for line in git(remote, "for-each-ref", "--format=%(objectname) %(refname)").splitlines()
    )


def _codes(envelope) -> list[str]:
    return [finding.code for finding in envelope.findings]


# The tree's reader reads a status the script does not know as `blocked`, as the script does.
@pytest.mark.parametrize(
    ("statuses", "ref"),
    [(["in-progress"], "1.1"), (["ready-for-dev"], "1.1"), (["blocked"], "1.1"), (["shipped"], "1.1")],
)
def test_a_plan_the_table_does_not_let_land_is_refused_and_nothing_is_pushed(tmp_path, statuses, ref):
    remote, clone = scratch_landing(tmp_path, statuses)
    wt = _dispatch_worktree(tmp_path, clone, ref)
    before = (tip(remote), _remote_heads(remote))

    result, envelope = _land(clone, wt, ref)

    assert result.verdict is DispatchLandingVerdict.REFUSED
    assert PLAN_NOT_LANDABLE_CODE in _codes(envelope)
    assert (tip(remote), _remote_heads(remote)) == before


def test_a_ticket_with_no_plan_is_refused(tmp_path):
    remote, clone = scratch_landing(tmp_path, ["built", None])
    wt = _dispatch_worktree(tmp_path, clone, "1.2")
    before = _remote_heads(remote)

    result, envelope = _land(clone, wt, "1.2")

    assert result.verdict is DispatchLandingVerdict.REFUSED
    assert _codes(envelope) == [PLAN_NOT_LANDABLE_CODE]
    assert _remote_heads(remote) == before


def test_a_plan_already_done_on_origin_main_is_not_landed_again(tmp_path):
    remote, clone = scratch_landing(tmp_path, ["built"])
    wt = _dispatch_worktree(tmp_path, clone, "1.1")
    found = ticket_plan_row(clone, SLUG, "1.1")
    assert found is not None and found.plan is not None
    found.plan.write_text(found.plan.read_text(encoding="utf-8").replace('"built"', '"done"'), encoding="utf-8")
    git(clone, "commit", "-qam", "the ticket landed earlier")
    git(clone, "push", "-q", "origin", "main")
    before = _remote_heads(remote)

    result, envelope = _land(clone, wt, "1.1")

    assert result.verdict is DispatchLandingVerdict.REFUSED
    assert _codes(envelope) == [PLAN_ALREADY_DONE_CODE]
    assert _remote_heads(remote) == before
