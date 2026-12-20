"""Doctor Story 58.1 (DOCTOR-CAP-97) -- the live-tree half of
``test_sources_chain_source_spec_resolution.py``.

The herald ``DW-FU-15-1`` regression resolves its ``source_spec`` against this
repository's own tree, so it runs in the station's live-tree half; every other
resolution case builds its own tree and stays in
``test_sources_chain_source_spec_resolution.py`` (the package half).

Restated by the review fix of doctor Story 83.12 (2026-12-17): the row's ``source_spec`` is the v6 project-relative
spelling of herald's Story 15.1 story spec, and that file exists nowhere on the v7 tree (the Story's plan is a
``story-*-plan.md`` in its epic's folder), so the regression pins what the resolver says of it now: ``ABSENT``, with
the v6 spelling kept in ``normalized``, where it once pinned ``PRESENT`` from the project root.
"""

from __future__ import annotations

from pathlib import Path

import pytest
from test_sources_chain_source_spec_resolution import _HERALD_DW_FU_15_1_SOURCE_SPEC, _HERALD_SPEC_REL

from pyforge.doctor.sources import chain, store

# Story 117.4 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree


def _repo_root() -> Path:
    """This repository's root, resolved when a test runs (never at import time)."""
    root = Path(__file__).resolve().parents[6]
    assert (root / ".claude").is_dir(), f"{root} is not the local-recipes checkout root (no .claude/)"
    return root


def test_herald_dw_fu_15_1_live_regression() -> None:
    """Regression fixture built from herald's real ``DW-FU-15-1`` ledger row: its v6 spelling resolves to ABSENT."""
    repo_root = _repo_root()
    spec_name = Path(_HERALD_SPEC_REL).name
    assert list((repo_root / "_bmad-output").rglob(spec_name)) == [], (
        f"{spec_name} is back in the tree: the row resolves again, so this pin is to be restated"
    )

    resolution = chain.resolve_source_spec(
        _HERALD_DW_FU_15_1_SOURCE_SPEC,
        repo_root=repo_root,
        project="pyforge-herald",
    )

    assert resolution.status is chain.SourceSpecResolutionStatus.ABSENT
    assert resolution.resolved_path is None
    assert resolution.resolution_basis is None
    assert resolution.normalized == _HERALD_SPEC_REL
    assert chain.source_spec_verdict_phrase(resolution) == "spec absent at HEAD"
    assert chain.source_spec_mechanical_still_open_eligible(resolution) is True


def test_the_regression_reads_heralds_live_row() -> None:
    """Doctor Story 84.5 (DW-doctor-83-12-6): the fixture's ``source_spec`` is herald's live ``DW-FU-15-1`` row's, read
    from herald's ledger through the store adapter, so a change of that row reds here rather than going unseen."""
    ledger = store.deferred_work_ledger(_repo_root(), "herald")
    assert ledger is not None, "herald's initiative holds no deferred-work ledger"
    text = ledger.read_text(encoding="utf-8")
    start = text.index("### DW-FU-15-1:")
    end = text.find("\n### ", start + 1)
    row = text[start : end if end >= 0 else len(text)]
    (line,) = [line for line in row.splitlines() if line.lstrip("- ").startswith("source_spec:")]
    assert line.split("source_spec:", 1)[1].strip() == _HERALD_DW_FU_15_1_SOURCE_SPEC
