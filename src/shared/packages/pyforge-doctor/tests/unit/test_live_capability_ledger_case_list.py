"""Story 56.2 -- the case-list reader's live proof (``REGEN-CAP-1``'s 54.1 list).

``parse_case_list_ids`` reads the first column of steward's ``case-list.md`` (a companion of the Spec, beside
steward's initiative ticket since the move to BMAD v7); this module proves it on the
repository's own file, read through an explicit path (no repository root is handed to a gather). Every other
capability-ledger test builds its own tree and runs in the package half (``test_capability_ledger.py``).
"""

from __future__ import annotations

from pathlib import Path

import pytest

from pyforge.doctor.sources import store
from pyforge.doctor.sources.capability_ledger import parse_case_list_ids

# Story 117.4 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree


def test_parse_case_list_ids_from_54_1_surface():
    repo = Path(__file__).resolve().parents[6]
    # Doctor Story 83.3: the case list is a companion of its Spec, in the folder steward's initiative keeps for it.
    text = (repo / store.initiative_rel("steward") / "foundry-regenerate-not-fold" / "case-list.md").read_text(
        encoding="utf-8"
    )
    ids = parse_case_list_ids(text)
    assert "k-core-cutover-default" in ids
    assert "k-steward-help" in ids
    assert "k-marshal-no-sysexit" in ids
