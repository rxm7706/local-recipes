"""An epic ticket's ``status:`` does not contradict the Stories it holds (Story 41.2, DW-FU-23-6; restated on the BMAD v7
ticket tree by the review fix of doctor Story 83.12).

Before the move, the tracked ``sprint-status-ledger.yaml`` was the source of truth for a Story's status and
``epics.md`` carried a ``**Status:**`` line on some Stories that lagged it (19 mismatches at the 2026-10-01 triage).
Both are dated records now, under ``archive-v6/`` (a Story's status is its plan's ``status:``, which upstream's
``tickets.py mark`` writes). What still carries a second statement of status is each epic ticket: ``<epic>.md``, whose
frontmatter ``status:`` is written by hand beside the Stories' plans. This test pairs the two, for doctor's own
initiative, and names an epic whose status contradicts its Stories in one of the two ways a claim can be plainly wrong:

* the epic reads ``done`` while a Story of it is not ``done`` or ``dropped``;
* the epic reads ``backlog`` or ``planned`` while a Story of it has moved past ``planned``, ``backlog`` and ``blocked``.

An epic that reads ``in-progress`` with every Story ``done`` is not a contradiction (an epic closes at its retrospective,
after its last Story), and an epic ticket with no ``status:`` asserts nothing and is not checked, as a Story with no
``**Status:**`` line asserted nothing before. The vocabulary is ``pyforge.doctor.sources.store``'s (``_ENTRY_TERMINAL``
and ``_ENTRY_UNSTARTED``), spelled out here so a change to it shows as a change to this test.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from pathlib import Path

import pytest

from pyforge.doctor.sources import store

# Story 117.4 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree

# tests/meta/test_x.py -> parents[3] is src/shared/packages/ (same arithmetic as the sibling meta-tests).
PACKAGES_ROOT = Path(__file__).resolve().parents[3]
REPO_ROOT = PACKAGES_ROOT.parents[2]

_TERMINAL = frozenset({"done", "dropped"})
_UNSTARTED = frozenset({"planned", "blocked", "backlog"})
_NOT_STARTED = frozenset({"backlog", "planned"})


def epic_status_contradictions(declared: Mapping[str, str | None], stories: Mapping[str, Sequence[str]]) -> list[str]:
    """One line per epic whose declared status is plainly wrong for the statuses of its Stories.

    ``declared`` maps an epic id to its ticket's ``status:`` (``None`` when it has none), ``stories`` the same id to the
    status of each Story entry of it."""
    problems: list[str] = []
    for epic, status in declared.items():
        if not status:
            continue
        statuses = list(stories.get(epic, ()))
        open_ = sorted({s for s in statuses if s not in _TERMINAL})
        started = sorted({s for s in statuses if s not in _UNSTARTED})
        if status == "done" and open_:
            problems.append(f"Epic {epic}: reads 'done' but a Story reads {open_}")
        elif status in _NOT_STARTED and started:
            problems.append(f"Epic {epic}: reads {status!r} but a Story reads {started}")
    return problems


def test_an_epic_that_agrees_with_its_stories_is_clean() -> None:
    declared = {"1": "done", "2": "in-progress", "3": "backlog", "4": None}
    stories = {
        "1": ["done", "dropped"],
        "2": ["done", "done"],
        "3": ["planned", "blocked", "backlog"],
        "4": ["done", "in-review"],
    }

    assert epic_status_contradictions(declared, stories) == []


def test_a_done_epic_with_an_open_story_and_an_unstarted_epic_with_a_started_one_are_each_named() -> None:
    declared = {"2": "done", "3": "backlog", "4": "planned"}
    stories = {
        "2": ["done", "in-review"],
        "3": ["planned", "in-progress"],
        "4": ["done"],
    }

    problems = epic_status_contradictions(declared, stories)

    assert len(problems) == 3
    assert "Epic 2" in problems[0] and "'in-review'" in problems[0]
    assert "Epic 3" in problems[1] and "'backlog'" in problems[1] and "'in-progress'" in problems[1]
    assert "Epic 4" in problems[2] and "'planned'" in problems[2] and "'done'" in problems[2]


def test_live_tree_every_doctor_epics_status_matches_the_ledger() -> None:
    """Every epic ticket of doctor's initiative that holds a ``status:`` agrees with its Stories' plans."""
    entries = store.entries(REPO_ROOT, "doctor", joins=False)
    assert entries, "doctor's initiative holds no Story entry"
    stories: dict[str, list[str]] = {}
    for entry in entries:
        stories.setdefault(entry.epic.id, []).append(entry.status)

    declared: dict[str, str | None] = {}
    for epic in store.epics(REPO_ROOT, "doctor"):
        ticket = epic.folder / f"{epic.slug}.md"
        status = (
            store.frontmatter_of(ticket.read_text(encoding="utf-8"), str(ticket)).get("status")
            if ticket.is_file()
            else None
        )
        declared[epic.id] = str(status).strip() if isinstance(status, str) else None

    assert any(declared.values()), "no epic ticket of doctor's initiative holds a status: the test judged nothing"
    assert epic_status_contradictions(declared, stories) == []
