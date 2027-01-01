---
id: 61
type: bug
title: "the interrupt test starts its timer after the handler is ready"
parent: epic-the-preflight-and-a-pr-s-ci-answer-within-a-meas
covers: [STEWRD-CAP-175]
after: []
refined: true
hitl: false
risk: low
severity: P2
context: ["docs/dreams/pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-preflight-and-a-pr-s-ci-answer-within-a-meas/epic-the-preflight-and-a-pr-s-ci-answer-within-a-meas.md"]
surface: ["src/shared/packages/pyforge-steward/**", "scripts/coverage_gates_ci.py", "scripts/station_suite_ci.py", "scripts/pre_push_preflight.sh", "scripts/ci_surface_gates.py", "scripts/guild_image_ci.sh", ".github/workflows/**", "docs/governance/ci-surfaces.yaml", "docs/governance/preflight-budgets.toml", "pixi.toml", "pixi.lock", "environment.yaml", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "tests/scripts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/**", "docs/dreams/pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/.memlog.md"]
---

# the interrupt test starts its timer after the handler is ready

## Description

`test_sigint_keeps_scratch_root` starts its timer before the interrupt handler is ready. Under load the test races the running lane and fails.

## Reproduction

1. Run `pixi run -e pyforge-steward pytest src/shared/packages/pyforge-steward/tests/unit/test_preflight_scratch.py::test_sigint_keeps_scratch_root` beside other preflight work.
2. The test can fail even when the interrupt path is intact. A quiet run can still exit 0.

## Cause Hypothesis

The timer starts before the handler is ready. The race is in the test, not in the scratch-root rule.

## Acceptance Criteria

- **BUG-01 — timer:** WHEN the interrupt test starts, its timer shall start after the handler is ready.
- **BUG-02 — scratch:** WHEN the interrupt arrives, the test shall still keep the scratch root.
- **BUG-03 — no-change proof:** IF the test already passes under load, THEN the implementer shall record that proof in the result file without editing this ticket.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-preflight-and-a-pr-s-ci-answer-within-a-meas/epic-the-preflight-and-a-pr-s-ci-answer-within-a-meas.md
- dream — docs/dreams/pyforge-steward.md, 2026-12-31
- test — src/shared/packages/pyforge-steward/tests/unit/test_preflight_scratch.py

## Notes

- Decision: 2026-12-31 — this bug is Wave 4 step 1e. It lands in the same PR as the other step 1 fixes.
