"""The land gate on five plans of the store that an earlier build wrote (marshal Story 142.1, MARSHL-CAP-314).

Each is a steward Story that reads ``done``. It has no ``review`` key, and a review section of it holds prose that
begins ``Verdict:``. The gate permitted all five at ``dab3ff93``, before the Story. The rule for a v7.3.0 build's review
is for a file with the ``review`` key, so the gate permits them still.

The module reads the ticket store of this checkout, so it carries the ``live_tree`` marker.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from pyforge.marshal.core.dispatch_harness_done import (
    LandOnlySpecGateVerdict,
    LineBlameFact,
    evaluate_land_only_spec_gate,
    iter_review_triage_heading_lines,
    parse_spec_status,
)

pytestmark = pytest.mark.live_tree

_EPICS = Path(__file__).resolve().parents[6] / "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets"
_PLANS = {
    "101.1": "epic-the-platform-ci-local-stubs-leak-no-process-and/tickets/"
    "story-the-platform-ci-local-stubs-leak-no-process-and-plan.md",
    "103.4": "epic-steward-s-ci-estate-and-environment-reports-say/tickets/"
    "story-the-ci-surface-gates-tests-write-their-fixtures-plan.md",
    "109.2": "epic-the-reset-bmad-marketplace-is-a-skill-store-on-t/tickets/"
    "story-three-pilot-skills-run-without-the-estate-enviro-plan.md",
    "109.3": "epic-the-reset-bmad-marketplace-is-a-skill-store-on-t/tickets/"
    "story-a-marketplace-tree-renders-a-pages-index-from-li-plan.md",
    "124.1": "epic-the-shared-surfaces-carry-what-every-station-s-c/tickets/"
    "story-every-suite-that-marked-its-live-tree-readers-ha-plan.md",
}


def _gate(text: str) -> LandOnlySpecGateVerdict:
    """None of the five has a ``## Review Triage Log``, the part of a file the gate dates by git's blame."""
    assert iter_review_triage_heading_lines(text) == ()
    return evaluate_land_only_spec_gate(
        spec_text=text,
        spec_status=parse_spec_status(text),
        blame=dict.fromkeys(range(1, text.count("\n") + 2), LineBlameFact(commit="c" * 40, committer_time=100)),
    )


@pytest.mark.parametrize("plan", _PLANS.values(), ids=_PLANS)
def test_a_plan_an_earlier_build_wrote_reads_as_it_did(plan: str) -> None:
    text = (_EPICS / plan).read_text(encoding="utf-8")
    assert _gate(text) == LandOnlySpecGateVerdict(
        permitted=True, spec_status="done", failed_heading=None, unevaluable=False
    )


@pytest.mark.parametrize("plan", _PLANS.values(), ids=_PLANS)
def test_the_review_key_alone_brings_it_under_the_rule(plan: str) -> None:
    text = (_EPICS / plan).read_text(encoding="utf-8")
    verdict = _gate(text.replace("\nstatus: done\n", "\nstatus: done\nreview: medium\n", 1))
    assert (verdict.permitted, verdict.refusal_code) == (False, "MRS-DISP-074")
    assert verdict.malformed_verdict is not None and verdict.malformed_verdict.startswith("Verdict: ")
