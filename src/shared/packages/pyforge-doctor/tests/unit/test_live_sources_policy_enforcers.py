"""Doctor Story 86.3 (DOCTOR-CAP-112): every AGENTS.md Policy bullet names its enforcer, on the live tree.

A fixture cannot make this claim: that this repository's own Policy section and its map,
``docs/governance/policy-enforcers.toml``, agree, and that every enforcer a row names exists. The test judges the real
tree, so it runs in the station's live-tree half. It asserts what the blocking gate asserts (no FAIL) and that the
source read the tree (it is not the cannot-evaluate WARN).
"""

from __future__ import annotations

from pathlib import Path

import pytest

from pyforge.doctor.models import UNEVALUABLE_EVIDENCE_KEY, DoctorStatus
from pyforge.doctor.sources import policy_enforcers

# Story 117.4 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree


def _require_repo_root() -> Path:
    """This repository's root, resolved when a test runs (never at import time)."""
    root = Path(__file__).resolve().parents[6]
    assert (root / ".claude").is_dir(), f"{root} is not the local-recipes checkout root (no .claude/)"
    return root


def test_every_policy_bullet_has_one_row_and_every_enforcer_exists() -> None:
    findings = policy_enforcers.gather(_require_repo_root())

    unread = [f.message for f in findings if f.evidence.get(UNEVALUABLE_EVIDENCE_KEY) is True]
    assert unread == [], f"the tree could not be read: {unread}"
    fails = [f.message for f in findings if f.status is DoctorStatus.FAIL]
    assert fails == [], "\n".join(fails)


def _policy_bullet_count(root: Path) -> int:
    """The ``- `` lines between ``## Policy`` and the next ``## `` heading of the live AGENTS.md, counted afresh here
    so the source's own reading is judged against another, never against a floor typed into this test."""
    count, inside = 0, False
    for line in (root / "AGENTS.md").read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            inside = line.strip() == "## Policy"
        elif inside and line.startswith("- "):
            count += 1
    return count


def test_the_source_read_the_policy_section() -> None:
    root = _require_repo_root()

    findings = policy_enforcers.gather(root)

    summary = [f for f in findings if f.check == "policy-enforcers"][0]
    assert summary.evidence["bullets"] == _policy_bullet_count(root) > 0
    assert summary.evidence["bullets"] == summary.evidence["rows"]
