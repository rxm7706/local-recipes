"""Unit tests for ``pyforge.doctor.sources.board`` invariants (Story 21.1; restated by doctor Story 83.2). The checks
against this repository's own planning store run in ``test_live_sources_board.py``."""

from __future__ import annotations

from pyforge.doctor.sources import board

# Doctor Story 58.1 (DOCTOR-CAP-97): no test here reads this repository, so the module runs in the
# package half; the tests that do run in test_live_sources_board.py.


def test_no_exemption_by_spec_status_or_slug_survives_the_move() -> None:
    """Doctor Story 83.2: the ticket tree keeps no per-Spec status, so INV-A judges every capability line, and the v6
    exemptions (``DEFERRED_SPECS`` by Spec slug, the open and delivered Spec-status sets read from
    ``guild-roster.json``) retire with the v6 INV-A. Story 21.1 pinned that list against silent regression; this pins
    that no exemption list comes back unseen."""
    for name in (
        "DEFERRED_SPECS",
        "OPEN_SPEC_STATUSES",
        "DELIVERED_SPEC_STATUSES",
        "DECOMPOSITION_OWED_STATUSES",
        "_spec_status_groups",
    ):
        assert not hasattr(board, name), f"board.{name} is back: an exemption INV-A no longer reads"
