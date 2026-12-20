"""Doctor Stories 83.11 and 84.3 (DOCTOR-CAP-105, DOCTOR-CAP-107): the source reads this repository's store.

Story 83.11 kept here the baseline's own test (a row whose gap had closed failed until it was removed). Story 84.3
retired the baseline: nothing is baselined once the count is zero, and the gate is the source's own FAIL on the real
tree, run as a blocking step of the Detectors job and as a row of ``detectors-ci``. What stays here is the one claim a
fixture cannot make: Doctor's checkout copy of the ticket tree's script runs over this repository's nine initiatives
and gives each a report. The test asserts nothing about the count, which the blocking step judges, so it does not turn
red while another station's rewrite is unmerged.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from pyforge.doctor.models import UNEVALUABLE_EVIDENCE_KEY
from pyforge.doctor.sources import store, ticket_trace

# Story 117.4 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree


def _require_repo_root() -> Path:
    """This repository's root, resolved when a test runs (never at import time)."""
    root = Path(__file__).resolve().parents[6]
    assert (root / ".claude").is_dir(), f"{root} is not the local-recipes checkout root (no .claude/)"
    return root


def test_the_source_reads_a_report_for_each_initiative_of_this_repository() -> None:
    root = _require_repo_root()

    findings = ticket_trace.gather(root, unevaluable_fails=True)

    unread = [f.message for f in findings if f.evidence.get(UNEVALUABLE_EVIDENCE_KEY) is True]
    assert unread == [], f"the trace could not be read for: {unread}"
    assert {f.evidence["initiative"] for f in findings} == {
        store.project_slug(name) for name in store.initiatives(root)
    }
