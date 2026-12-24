"""Doctor Story 88.1 (DOCTOR-CAP-115, DOCTOR-REQ-44): the reader of plan statuses returns each result-only Story of
this repository.

A build of BMAD v7.3.0 writes ``story-<slug>-result.md`` where an earlier one wrote ``story-<slug>-plan.md``. A fixture
cannot say that the live tree's own result files are seen, so this module compares two readers of the real tree:
``pyforge.core.ticket_tree``, which joins a ticket's file by its ``ticket`` key whatever its name, and Doctor's
``plan_statuses_at``, which finds the files by name in one ``git grep``.
"""

from __future__ import annotations

import subprocess
from pathlib import Path

import pytest
from pyforge.core import ticket_tree

from pyforge.doctor.sources import ledger, store

# Story 117.4 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree

# A hook-set GIT_DIR/GIT_WORK_TREE would make git read another repository than the one this test names.
_LEAKY_GIT_VARS = ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_OBJECT_DIRECTORY", "GIT_COMMON_DIR")


@pytest.fixture(autouse=True)
def _isolate_git_env(monkeypatch: pytest.MonkeyPatch) -> None:
    for var in _LEAKY_GIT_VARS:
        monkeypatch.delenv(var, raising=False)


def _require_repo_root() -> Path:
    """This repository's root, resolved when a test runs (never at import time)."""
    root = Path(__file__).resolve().parents[6]
    assert (root / ".claude").is_dir(), f"{root} is not the local-recipes checkout root (no .claude/)"
    return root


def _result_only_stories(root: Path) -> dict[tuple[str, str], tuple[str, str]]:
    """``{(initiative, <epic>-<ticket>): (status, path)}`` for each Story of the working tree that the ticket tree
    joins to a result file; a Story with a plan beside it is an error of the ticket tree, which raises."""
    return {
        (name, row.ref.replace(".", "-")): (row.status, row.plan.relative_to(root).as_posix())
        for name in store.initiatives(root)
        for row in ticket_tree.read_statuses(root, name)
        if row.plan is not None and row.plan.name.endswith("-result.md")
    }


def test_each_result_only_story_of_this_repository_is_returned_with_its_status() -> None:
    root = _require_repo_root()
    expected = _result_only_stories(root)
    assert expected, "the ticket tree joins no Story to a result file, so this test would measure nothing"

    working = ledger.plan_statuses_at(root, None)

    assert working is not None, "git could not read the working tree's plans"
    returned = {key: working.get(key[0], {}).get(key[1]) for key in expected}
    assert returned == expected


def test_each_result_file_head_holds_is_returned_at_head() -> None:
    """``ledger-regression`` takes each status it compares from a revision; from the working tree it takes only the
    epic ids its keys are built with (``ledger.epic_ids``). This test reads the working tree too, for the Stories to
    look for, and expects those whose result file ``HEAD`` holds. The status is not compared: a working tree may hold
    one that is not committed yet."""
    root = _require_repo_root()
    listing = subprocess.run(
        ["git", "ls-tree", "-r", "-z", "--name-only", "HEAD", "--", store.store_rel()],
        cwd=root,
        capture_output=True,
        text=True,
        check=True,
    ).stdout.split("\0")
    held = {path for _status, path in _result_only_stories(root).values()} & set(listing)
    assert held, "HEAD holds no result file of a Story, so this test would measure nothing"

    at_head = ledger.plan_statuses_at(root, "HEAD")

    assert at_head is not None, "git could not read the plans at HEAD"
    assert held <= {path for rows in at_head.values() for _status, path in rows.values()}
