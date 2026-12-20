"""Doctor Story 58.1 (DOCTOR-CAP-97) -- the live-tree half of
``test_sources_status_body_open_questions.py`` (``sources.status_body_consistency`` CAP-2 (Story 21.13)).

The live charter case runs ``gather_open_questions_reconcile`` over this
repository's Specs, so it runs in the station's live-tree half; the fixture
tests stay in ``test_sources_status_body_open_questions.py`` (the package half).
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from pyforge.doctor.models import DoctorStatus
from pyforge.doctor.sources import status_body_consistency as sbc
from pyforge.doctor.sources import store

# Story 117.4 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree


# What the real memlogs say, read without the rule under test: an entry line by its tag, nothing more.
_QUESTION_LINE = re.compile(r"^-\s+\((?:open|question)\b", re.IGNORECASE)
_DECISION_LINE = re.compile(r"^-\s+\(decision\b", re.IGNORECASE)


def test_gather_live_charter_case():
    """Doctor Story 83.13: over the nine initiatives' real memlogs, the finding is there exactly when a ticket lists
    fewer open questions than its memlog leaves open, and it names every one it leaves (the Charter's among them).

    The verdict is judged from the memlog text, not from the function the finding is built with: each entry the finding
    names is a question line of its memlog, every question line that no decision follows is among them, and some
    initiative leaves two or more, which a reader that keeps only the last question entry cannot report."""
    repo_root = Path(__file__).resolve().parents[6]
    findings = sbc.gather_open_questions_reconcile(repo_root)
    hits = {
        f.evidence["path"]: f
        for f in findings
        if f.check == sbc._CHECK_OPEN_QUESTIONS and f.status == DoctorStatus.WARN
    }
    stats = next((f.evidence for f in findings if "scanned_specs" in f.evidence), None)
    names = store.initiatives(repo_root)
    assert stats and stats["scanned_specs"] == len(names) > 0
    most_left = 0
    for name in names:
        ticket = store.initiative_ticket_path(repo_root, name)
        assert ticket is not None
        memlog_text = store.initiative_memlog(repo_root, name).read_text(encoding="utf-8")
        left = sbc.unclosed_memlog_questions(memlog_text)
        declared, _, _ = sbc.open_questions_frontmatter_count(ticket.read_text(encoding="utf-8"))
        rel = ticket.relative_to(repo_root).as_posix()
        assert (rel in hits) == (declared < len(left)), name
        if rel not in hits:
            continue
        evidence = hits[rel].evidence
        assert evidence["unclosed_count"] == len(left) == len(evidence["unclosed"]), name
        lines = memlog_text.splitlines()
        asked = {n for n, line in enumerate(lines, 1) if _QUESTION_LINE.match(line.strip())}
        decided = [n for n, line in enumerate(lines, 1) if _DECISION_LINE.match(line.strip())]
        reported = {entry["line"] for entry in evidence["unclosed"]}
        assert reported <= asked, name
        assert all(lines[entry["line"] - 1].rstrip() == entry["text"] for entry in evidence["unclosed"]), name
        assert {n for n in asked if not decided or n > decided[-1]} <= reported, name
        most_left = max(most_left, len(reported))
    assert most_left >= 2
