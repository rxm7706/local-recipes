"""Doctor Story 86.2 (DOCTOR-CAP-111): the source reads this repository's own documents and finds no citation.

A fixture cannot make this claim: that the live tree, after the Story's fixes, holds no citation of a file in a home
directory or of a file in an agent's private memory. The test judges the real tree, so it runs in the station's
live-tree half. It asserts what the blocking gate asserts (no FAIL) and that the source read the tree (it is not the
cannot-evaluate WARN).
"""

from __future__ import annotations

from pathlib import Path

import pytest

from pyforge.doctor.models import UNEVALUABLE_EVIDENCE_KEY, DoctorStatus
from pyforge.doctor.sources import home_path_citations

# Story 117.4 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree


def _require_repo_root() -> Path:
    """This repository's root, resolved when a test runs (never at import time)."""
    root = Path(__file__).resolve().parents[6]
    assert (root / ".claude").is_dir(), f"{root} is not the local-recipes checkout root (no .claude/)"
    return root


def test_the_real_tree_holds_no_citation_of_a_home_directory_or_private_memory_file() -> None:
    findings = home_path_citations.gather(_require_repo_root())

    unread = [f.message for f in findings if f.evidence.get(UNEVALUABLE_EVIDENCE_KEY) is True]
    assert unread == [], f"the tree could not be read: {unread}"
    fails = [f.message for f in findings if f.status is DoctorStatus.FAIL]
    assert fails == [], "\n".join(fails)


def test_the_source_read_the_skills_the_store_the_docs_and_team_memory() -> None:
    findings = home_path_citations.gather(_require_repo_root())

    summary = [f for f in findings if f.check == "home-path-citations"][0]
    assert summary.evidence["files_scanned"] > 1000
