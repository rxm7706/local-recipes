"""Doctor Story 58.1 (DOCTOR-CAP-97) -- the live-tree half of
``test_sources_board.py``.

These tests judge ``board``'s chain-completeness gather against this
repository's own planning store (restated by doctor Story 83.2 for the ticket
tree), so they run in the station's live-tree half.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from pyforge.doctor.sources import board, store

# Story 117.4 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree


def _require_repo_root() -> Path:
    """This repository's root, resolved when a test runs (never at import time)."""
    root = Path(__file__).resolve().parents[6]
    assert (root / ".claude").is_dir(), f"{root} is not the local-recipes checkout root (no .claude/)"
    return root


def test_live_tree_reads_all_nine_initiatives_and_every_entry_agrees_with_its_plan() -> None:
    """Doctor Story 83.2: chain-completeness reads the nine initiatives of the live store (no
    ``chain-completeness-unevaluable``), and INV-B and INV-D find nothing there: every entry with no plan reads
    ``planned`` or ``backlog``, every plan joins an entry, every ``[[epic]]`` has its folder and every epic folder its
    table (measured 2026-12-16: 2,276 entries, no orphan plan)."""
    repo_root = _require_repo_root()
    findings = board.gather_chain_completeness(repo_root)
    unevaluable = [f for f in findings if f.check == "chain-completeness-unevaluable"]
    assert not unevaluable, [f.message for f in unevaluable]
    projects = {f.evidence.get("project") for f in findings if f.check != "chain-completeness"}
    assert projects <= {f"pyforge-{name}" for name in store.initiatives(repo_root)}
    inv_b = [f for f in findings if f.evidence.get("inv") in ("INV-B", "INV-D")]
    assert not inv_b, "\n".join(f"{f.check}: {f.message}" for f in inv_b)


def test_live_tree_reports_no_capability_a_cover_names() -> None:
    """Doctor Story 83.2: over the live store's 969 capability lines, a capability any epic or entry of the nine
    initiatives names in its ``covers`` is never reported uncovered (the verbatim rule at the store's scale)."""
    repo_root = _require_repo_root()
    named: set[str] = set()
    for name in store.initiatives(repo_root):
        for epic in store.epics(repo_root, name):
            named.update(str(c) for c in epic.table.get("covers", []) or [])
        for entry in store.entries(repo_root, name):
            named.update(str(c) for c in entry.table.get("covers", []) or [])
    assert named, "the live store names no cover at all"
    reported = {
        capability
        for finding in board.gather_chain_completeness(repo_root)
        if finding.check == "spec-not-decomposed"
        for capability in finding.evidence["ids"]
    }
    assert not reported & named, sorted(reported & named)[:20]


#: The three codes that read a Spec's status, retired by doctor Story 83.2: the ticket tree keeps no per-Spec status.
_RETIRED_SPEC_STATUS_CODES = frozenset(
    {"spec-status-missing", "delivered-spec-not-decomposed", "spec-status-roster-degraded"}
)


def test_live_tree_reports_none_of_the_retired_spec_status_codes() -> None:
    """Doctor Story 84.5 (DW-doctor-83-2-7, restating the v6 ``spec-status-missing`` test, which could no longer fail):
    the ticket tree keeps no per-Spec status, so chain-completeness emits none of the three codes that read one."""
    repo_root = _require_repo_root()
    findings = board.gather_chain_completeness(repo_root)
    retired = [f for f in findings if f.check in _RETIRED_SPEC_STATUS_CODES]
    assert not retired, "chain-completeness emits a retired Spec-status code:\n  " + "\n  ".join(
        f"{f.check}: {f.message}" for f in retired
    )
