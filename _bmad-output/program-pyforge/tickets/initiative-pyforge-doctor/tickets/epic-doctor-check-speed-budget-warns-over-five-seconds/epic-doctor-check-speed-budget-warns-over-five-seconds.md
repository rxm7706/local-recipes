---
type: epic
title: "Doctor check speed budget warns over five seconds and fails over ten (DOCTOR-CAP-1)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-1]
sources: [docs/dreams/pyforge-doctor.md, docs/dreams/pyforge-steward.md]
companions: []
after: []
risk: low
refined: true
surface: ["src/shared/packages/pyforge-doctor/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/specs/**", "_bmad-output/projects/pyforge-doctor/implementation-artifacts/**", ".gitignore", "pixi.toml", "pixi.lock", "environment.yaml", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/deferred-work-ledger.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "docs/how-to/run-and-read-pr-preflight.md"]
updated: 2026-12-31
---

# Doctor check speed budget warns over five seconds and fails over ten (DOCTOR-CAP-1)

## Description

Minted 2026-12-31 from the operator ruling on doctor's speed budget test. Five seconds is the target. Ten seconds is the limit. The test warns over 5 s and fails over 10 s, locally and in CI.

## Outcome

A warm median over five seconds warns, and a warm median over ten seconds fails, on a local run and in CI.

## Requirements

- **REQ-01 — pass:** WHEN the median CPU of the five timed runs is at most 5 seconds, the speed-budget test shall pass and print no warning.
- **REQ-02 — warn:** WHEN the median CPU is over 5 seconds and at most 10 seconds, the speed-budget test shall pass and warn.
- **REQ-05 — names:** WHEN the test warns, it shall name the median CPU and the five runs.
- **REQ-03 — fail:** WHEN the median CPU is over 10 seconds, the speed-budget test shall fail.
- **REQ-04 — ci:** WHEN the test warns in CI, it shall also write a GitHub warning annotation.

## Done when

- 4.9 s passes with no warning.
- 5.1 s passes with a warning that names the median and the five runs.
- 10.1 s fails.
- NFR-4 says five seconds is the target and ten is the limit.

## Boundaries

- Non-goal: Changing the CPU measure of Story 44.1.
- Non-goal: Reopening Epic 44, which is done.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, DOCTOR-CAP-1
- dream — docs/dreams/pyforge-doctor.md, 2026-12-31
- dream — docs/dreams/pyforge-steward.md, 2026-12-31
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/capabilities-pyforge-doctor/capabilities-pyforge-doctor.md, DOCTOR-CAP-1

## Notes

- Decision: 2026-12-31 — operator ruling: 'Let's do the same for CI, let's use 10s and win when we go over 5s'. The lead reads win as warn. Minted for Wave 4 step 1f. Epic 44 is done, so this fix sits in a new epic.
