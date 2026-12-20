---
type: epic
title: "`pr-preflight` runs every step of the Detectors scripts lane (spec-pyforge-doctor CAP-42, CAP-43)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-42, DOCTOR-CAP-43]
sources: []
companions: []
after: []
status: done
risk: low
---

# `pr-preflight` runs every step of the Detectors scripts lane (spec-pyforge-doctor DOCTOR-CAP-42, DOCTOR-CAP-43)

## Description

Minted 2026-10-01 from the station Dream's entry of the same date (evening) and the operator's ruling of that date. A
defect of Story 38.5's CI step, so no CAP is minted; a new epic because Epic 38 is `done`. **HARD boundaries:**
`pyforge-ci` stays stdlib-only; no test is weakened or deleted.

## Outcome

Minted 2026-10-01 from the station Dream's entry of the same date (evening) and the operator's ruling of that date.

## Requirements

- DOCTOR-CAP-42: a fleet-wide hygiene sweep, generalizing the warden-only precedent
- DOCTOR-CAP-43: hygiene findings are reported, never auto-applied

## Done when

- Every story of this epic is done and requirements DOCTOR-CAP-42, DOCTOR-CAP-43 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Converted from v6 `## Epic 39` (ledger key `epic-39`: done).
- Decision: 2026-12-19 (doctor Story 84.2, `tickets.py status` `undeclared_after`): Story 39.1 waits on Story 38.5, so this Epic waits on Epic 38 in the initiative's `tickets.toml`, with `needs` naming the Stories. No id changes.
