---
id: 1
type: bug
title: "the speed budget warns over five seconds and fails over ten"
parent: epic-doctor-check-speed-budget-warns-over-five-seconds
covers: [REQ-01, REQ-02, REQ-05, REQ-03, REQ-04]
after: []
refined: true
hitl: false
risk: low
severity: P2
context: ["docs/dreams/pyforge-doctor.md", "docs/dreams/pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-check-speed-budget-warns-over-five-seconds/epic-doctor-check-speed-budget-warns-over-five-seconds.md", "docs/how-to/run-and-read-pr-preflight.md"]
surface: ["src/shared/packages/pyforge-doctor/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/specs/**", "_bmad-output/projects/pyforge-doctor/implementation-artifacts/**", ".gitignore", "pixi.toml", "pixi.lock", "environment.yaml", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/deferred-work-ledger.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "docs/how-to/run-and-read-pr-preflight.md"]
---

# the speed budget warns over five seconds and fails over ten

## Description

The speed-budget test fails when the median CPU is over five seconds. The operator ruled that five seconds is the target and ten seconds is the limit. The test shall warn over five seconds and fail over ten, locally and in CI.

## Reproduction

1. Run `pixi run -e pyforge-doctor pytest src/shared/packages/pyforge-doctor/tests/unit/test_check_speed_budget.py`.
2. The test asserts `median_cpu < 5.0`. A median CPU over five seconds fails, including in CI.

## Cause Hypothesis

The test still treats five seconds as a hard fail. The 2026-12-31 ruling changed the budget.

## Acceptance Criteria

- **BUG-01 — pass:** WHEN the median CPU of the five timed runs is at most 5 seconds, the speed-budget test shall pass and print no warning.
- **BUG-02 — warn:** WHEN the median CPU is over 5 seconds and at most 10 seconds, the speed-budget test shall pass and warn.
- **BUG-03 — names:** WHEN the test warns, it shall name the median CPU and the five runs.
- **BUG-04 — fail:** WHEN the median CPU is over 10 seconds, the speed-budget test shall fail.
- **BUG-05 — ci:** WHEN the test warns in CI, it shall also write a GitHub warning annotation.
- **BUG-06 — no-change proof:** IF the test already warns over 5 seconds and fails over 10, THEN the implementer shall record that proof in the result file.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-check-speed-budget-warns-over-five-seconds/epic-doctor-check-speed-budget-warns-over-five-seconds.md
- dream — docs/dreams/pyforge-steward.md, 2026-12-31
- how-to — docs/how-to/run-and-read-pr-preflight.md

## Notes

- Decision: 2026-12-31 — this bug is Wave 4 step 1f. The operator ruled: "Let's do the same for CI, let's use 10s and win when we go over 5s". The lead reads win as warn.
