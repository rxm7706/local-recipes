---
type: epic
title: "A recommended follow-up review is carried, checked on every PR (spec-pyforge-doctor CAP-86)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-86, DOCTOR-REQ-19]
sources: []
companions: []
after: []
status: done
risk: low
---

# A recommended follow-up review is carried, checked on every PR (spec-pyforge-doctor DOCTOR-CAP-86)

## Description

Minted 2026-09-28 from the station Dream's entry of the same name (operator ruling of the same date). `spec-pyforge-marshal:MARSHL-CAP-275`
carries a recommended follow-up review into the deferred-work ledger at landing (Story 66.1) and backfills the ones already
landed, held by a marshal meta test (Story 66.2) that runs only in marshal's suite. Doctor's `deferred-work` source runs
in `detectors-ci` on every PR, so the invariant is held there too. A new epic because Epic 31 is `done`. **HARD
boundaries:** the predicate is marshal 66.2's, reimplemented (Doctor imports no station's internals); the source reads
tracked files only; `scripts/deferred_work_intake.py` is unchanged; the story waits on marshal Story 66.2 (its backfill
must land first or the check reds `main`), so its ledger key is minted `blocked` and the operator flips it (marshal's
`Deps:` parser is station-local; the herald 27.5 / steward 72.2 precedent). **FRs covered:** FR-19 (minted 2026-09-28 on
the PRD, citing DOCTOR-CAP-86).

## Outcome

Minted 2026-09-28 from the station Dream's entry of the same name (operator ruling of the same date).

## Requirements

- DOCTOR-CAP-86: a done story's recommended follow-up review is carried, and Doctor checks it on every PR
- DOCTOR-REQ-19 (FR-19): Doctor shall check on every PR that each done story's recommended follow-up review is carried in the deferred-work ledger. (spec-pyforge-doctor DOCTOR-CAP-86)

## Done when

- Every story of this epic is done and requirements DOCTOR-CAP-86 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Converted from v6 `## Epic 33` (ledger key `epic-33`: done).
