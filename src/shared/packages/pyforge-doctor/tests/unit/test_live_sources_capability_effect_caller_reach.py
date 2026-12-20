"""Doctor Story 58.1 (DOCTOR-CAP-97) -- the live-tree half of
``test_sources_capability_effect_caller_reach.py``.

The live fleet proof runs ``capability_effect.gather_caller_reach`` over this
repository, so it runs in the station's live-tree half; every other caller-reach
test builds its own tree and stays in
``test_sources_capability_effect_caller_reach.py`` (the package half).

Doctor Story 83.3 restated the trees: each is a v7 program store built by the testing kit's builder. This module's
tree is the real one: the initiative tickets and the epics' ``tickets.toml`` of this checkout, whose capabilities
carry prefixed ids (``DOCTOR-CAP-22``).
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from pyforge.doctor.models import DoctorStatus
from pyforge.doctor.sources import capability_effect, store

# Story 117.4 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree

#: The checks ``gather_caller_reach`` raises (``capability_effect._CHECK_*``): one finding per capability surface that
#: names no line, names a path that is not there, names a document, or names a symbol no other file calls.
_CHECKS = frozenset(
    {
        "capability-effect-no-caller",
        "capability-effect-no-surface-line",
        "capability-effect-absent-surface-path",
        "capability-effect-document-surface",
    }
)


def _repo_root() -> Path:
    """This repository's root, found when a test runs (never at import time)."""
    here = Path(__file__).resolve()
    root = next((p for p in here.parents if (p / "pixi.toml").is_file() and (p / "_bmad-output").is_dir()), None)
    assert root is not None, "repo root not found"
    return root


def test_live_fleet_proves_capability_effect_no_caller_finding() -> None:
    """Live fleet proof — Story 21.3 caution: not a single synthetic join value.

    Restated by the review fix of doctor Story 83.12 (2026-12-17). The test required at least one live
    ``capability-effect-no-caller`` finding: the original target (2026-09-09) was ``spec-risk-tiered-review-depth``
    symbols ``classify_review_tier`` / ``resolve_review_cycles`` with zero callers outside ``core/gate.py`` and
    ``tests/unit/test_gate.py`` (a capability of the marshal initiative since the move to v7: ``MARSHL-CAP-220`` to
    ``MARSHL-CAP-223``). Marshal Story 33.5 wired ``cli/gate.py`` callers at ``cli/gate.py:701`` and ``:705``, and on
    the v7 tree the run yields hundreds of findings of the other three checks and none of that one, so a no-caller
    finding is no longer something the tree holds. The test now holds what the tree yields: the live run yields
    findings; each is one of the four checks, names its capability by the prefixed id its initiative ticket holds
    (the ticket of the project the finding names), and names the project by its slug; a no-caller finding, where the
    tree holds one again, stays a WARN, and one on the risk-tier symbols says it is a whole-word textual scan.
    """
    root = _repo_root()
    findings = capability_effect.gather_caller_reach(root)
    assert findings, "the caller-reach gather yields no finding on the real fleet"

    declared = {
        store.project_slug(initiative): {r.id for r in store.initiative_ticket(root, initiative).requirements}
        for initiative in store.initiatives(root)
    }

    for finding in findings:
        assert finding.check in _CHECKS, f"a caller-reach finding of an unknown check: {finding.check!r}"
        evidence = finding.evidence
        match = re.fullmatch(r"([A-Z][A-Z0-9]{0,5})-CAP-([0-9]+)", str(evidence.get("cap")))
        assert match, f"a caller-reach finding names no prefixed capability id: {evidence}"
        assert evidence.get("cap_n") == int(match[2])
        project = str(evidence.get("project"))
        assert project in declared, f"a caller-reach finding names a project that is no initiative: {evidence}"
        assert str(evidence["cap"]) in declared[project], f"{evidence['cap']} is no capability line of {project}"
        assert str(evidence["cap"]) in finding.message

    no_caller = [f for f in findings if f.check == "capability-effect-no-caller"]
    assert all(f.status is DoctorStatus.WARN for f in no_caller)
    risk_findings = [
        f
        for f in no_caller
        if f.evidence.get("project") == "pyforge-marshal"
        and f.evidence.get("symbol") in {"classify_review_tier", "resolve_review_cycles"}
    ]
    for finding in risk_findings:
        assert "whole-word textual scan" in finding.message
