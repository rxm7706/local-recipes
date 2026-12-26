"""Meta-test: forward-dependency-check classifies coverage honestly on this repository's own store.

The detector exists to stop a loop dispatching a Story whose declared prerequisite lives later in build order. It is
``pyforge.doctor.sources.deps`` (doctor Story 83.2, DOCTOR-CAP-93): it judges each ticket's `after` on the
nine-initiative store. `coverage` is always the LAST finding the gather appends, on a red run too.
"""
from __future__ import annotations

from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[5]

fdc = pytest.importorskip(
    "pyforge.doctor.sources.deps",
    reason="pyforge.doctor not present (skill used standalone)",
)


def test_detector_exits_zero_on_the_live_tree():
    from pyforge.doctor.models import DoctorStatus
    findings = fdc.gather_forward_dependency(REPO_ROOT)
    fail = [f for f in findings if f.status is DoctorStatus.FAIL]
    assert not fail, "detector reported findings:\n" + "\n".join(
        f"[{f.check}] {f.message}" for f in fail)


def test_no_station_reads_unmeasured():
    findings = fdc.gather_forward_dependency(REPO_ROOT)
    unmeasured = [f for f in findings if f.check == "unmeasured"]
    assert not unmeasured, unmeasured


def test_last_line_carries_the_coverage_breakdown():
    findings = fdc.gather_forward_dependency(REPO_ROOT)
    last = findings[-1]
    assert last.check == "coverage"
    for word in ("measured", "partial", "no-dispatch", "unmeasured"):
        assert word in last.message, f"{word!r} missing from coverage message: {last.message!r}"
