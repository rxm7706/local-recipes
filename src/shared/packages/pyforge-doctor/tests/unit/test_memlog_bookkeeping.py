"""Doctor Story 95.1 (DOCTOR-CAP-123): a reader merges per-Story bookkeeping files.

The writer lives in ``scripts/memlog.py``. This package-half module covers the
read-only merge and the bookkeeping classifier.
"""

from __future__ import annotations

from pathlib import Path

from pyforge.doctor.memlog_bookkeeping import (
    bookkeeping_path,
    entry_is_bookkeeping,
    read_memlog,
)

_MEMLOG = """---
topic: fixture
updated: 2026-12-31T00:00
---

- (decision) keep this on the shared memlog
"""

_RECONCILE_A = "Surface reconcile 2026-12-31 (pyforge-doctor): pkg/a.py"


def _story_tree(root: Path) -> tuple[Path, Path]:
    tickets = root / "tickets" / "epic-one" / "tickets"
    tickets.mkdir(parents=True)
    memlog = root / ".memlog.md"
    memlog.write_text(_MEMLOG, encoding="utf-8")
    story = tickets / "story-alpha.md"
    story.write_text("---\nid: 1\ntype: story\n---\n# alpha\n", encoding="utf-8")
    return memlog, story


def test_bookkeeping_classifier_matches_surface_reconcile_and_landed() -> None:
    assert entry_is_bookkeeping("event", _RECONCILE_A)
    assert entry_is_bookkeeping("event by marshal", "Story 95.1 landed (merge 0123abcd)")
    assert not entry_is_bookkeeping("decision", "Surface reconcile noop")
    assert not entry_is_bookkeeping("event", "session complete")


def test_a_reader_merges_per_story_files_with_the_memlog(tmp_path: Path) -> None:
    memlog, story = _story_tree(tmp_path / "init")
    bookkeeping_path(story).write_text(f"- (event) {_RECONCILE_A}\n", encoding="utf-8")
    assert _RECONCILE_A not in memlog.read_text(encoding="utf-8")
    merged = read_memlog(memlog)
    assert "keep this on the shared memlog" in merged
    assert _RECONCILE_A in merged
