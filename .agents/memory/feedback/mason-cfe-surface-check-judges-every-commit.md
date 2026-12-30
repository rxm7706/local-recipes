---
name: "mason-cfe-surface-check-judges-every-commit"
description: "mason_cfe_surface_check no longer runs; mason seam tests still fail on a planted fork of the wrapped skill"
metadata:
  type: feedback
---

mason Story 54.1 retired `scripts/mason_cfe_surface_check.py` from detectors-ci and CI (`DETECTOR = None`). Mason's seam with conda-forge-expert is held by its live seam tests, which still fail on a planted fork of the wrapped skill.

**Why:** on 2026-09-19 (PR #1529, doctor Story 30.1) a branch whose first commit added a CFE file beside a mason README, and whose review commit removed it, had no net CFE diff yet two findings.

**How to apply:** keep mason's seam tests; a planted fork of the wrapped skill must still fail them. Do not put `mason_cfe_surface_check` back into detectors-ci.

Enforcement: detector — src/shared/packages/pyforge-mason/tests/meta/test_finished_cfe_history_checks_go.py
