---
name: "mason-story-54-1-mason-cfe-surface-check-and-cfe-rebuild-gua"
description: "Retire mason_cfe_surface_check and the CFE rebuild guard from detectors-ci; keep mason seam tests"
metadata:
  type: feedback
---

mason Story 54.1: mason_cfe_surface_check and cfe_rebuild_guard_check leave detectors-ci and CI (DETECTOR = None, pixi tasks and the blocking Detectors step gone). Mason seam tests stay and still fail on a planted fork. MASON-REQ-45 is retired. Flag pyforge.mason.gate.cfe_seam is registered; Epic 245 later puts the remaining seam tests behind it. Steward 246.1 owns steward duplicate-gate removals, not these two mason checks.

Enforcement: detector — src/shared/packages/pyforge-mason/tests/meta/test_finished_cfe_history_checks_go.py, src/shared/packages/pyforge-mason/tests/unit/test_cfe_seam_flag.py
