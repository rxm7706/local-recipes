---
type: epic
title: "A resolved row carries its proof, and its fix survives the branch (spec-pyforge-doctor CAP-29 amended; CAP-102)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-29, DOCTOR-CAP-102]
sources: []
companions: []
after: []
status: done
risk: low
---

# A resolved row carries its proof, and its fix survives the branch (spec-pyforge-doctor DOCTOR-CAP-29 amended; DOCTOR-CAP-102)

## Description

Minted 2026-11-29 from the station Dream's entry of the same date, "a resolved row carries its proof, and its fix survives the branch", on the operator's rulings D1 and D7 of 2026-11-29 (the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md`, sections 1, 3 and 6). The deferral burn-down of PR #2460 left 80 `resolution:` lines that cite no file, line or commit, and three fixes reverted by later commits while their rows stayed `resolved`; `deferred-work-check` reads `verified:` lines only. Phase 1 of the harness-parity effort; one branch (`harness-parity-gates`) and one PR with steward Epics 155 and 156, scribe Epic 42 and marshal Epic 135.

**HARD boundaries:**
- Both sources are read-only and keep Doctor's verdict model; the CI step that makes them block is steward Story 155.1's, by the operator's ruling D1, in the shape of the `ledger-regression` step.
- The citation cutoff is the landing date, so `main` stays green on its own ledgers; older lines are grandfathered and counted, never failed.
- Hunk survival reads plain git only: no station environment and no import of a station package.
- `flag-exempt: detector-or-gate` (a check that judges; a gated gate is a silent green).
- No hand edit of `SPEC.md` or `sprint-status-ledger.yaml`.

## Outcome

Minted 2026-11-29 from the station Dream's entry of the same date, "a resolved row carries its proof, and its fix survives the branch", on the operator's rulings D1 and D7 of 2026-11-29 (the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md`, sections 1, 3 and 6).

## Requirements

- DOCTOR-CAP-29: evidence-grounded verdict recording, four verdicts
- DOCTOR-CAP-102: a resolved row's fix survives the branch, and a test-only row touches only tests

## Done when

- Every story of this epic is done and requirements DOCTOR-CAP-29, DOCTOR-CAP-102 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Converted from v6 `## Epic 77` (ledger key `epic-77`: done).
