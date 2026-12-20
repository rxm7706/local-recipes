---
type: epic
title: "The Detectors scripts lane finishes inside its timeout (spec-pyforge-doctor CAP-42, CAP-43)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-42, DOCTOR-CAP-43]
sources: []
companions: []
after: []
status: done
risk: low
---

# The Detectors scripts lane finishes inside its timeout (spec-pyforge-doctor DOCTOR-CAP-42, DOCTOR-CAP-43)

## Description

Minted 2026-10-14 from the station Dream's entry of the same date, at the operator's ask "raise timeout-minutes for that
job (to about 25) and make those two test files faster". GitHub cancelled the Detectors `scripts-suite` job at its
15-minute limit on `main` at `8d04520770` and on PR #2204, in the `pyforge-doctor-aggregate-scripts-test` step Epic 39
made a named task. One test in that step spends 684.59 s of its 691.89 s locally, gathering every Doctor source twice
to check row counts. A defect of a shipped test and a CI limit, so no CAP and no flag; a new epic because Epic 39 is
`done`. Epic 45 is PR #2205's and Epic 46 is on `main`.
**HARD boundaries:**
- No assertion loses its intent, and no test is deleted or skipped under `pyforge-doctor`.
- `scripts/detectors.py` does not change; the `detectors` job still runs every real gather through `detectors-ci`.
- `pyforge-ci` gains no dependency (Epic 39).

## Outcome

Minted 2026-10-14 from the station Dream's entry of the same date, at the operator's ask "raise timeout-minutes for that job (to about 25) and make those two test files faster".

## Requirements

- DOCTOR-CAP-42: a fleet-wide hygiene sweep, generalizing the warden-only precedent
- DOCTOR-CAP-43: hygiene findings are reported, never auto-applied

## Done when

- Every story of this epic is done and requirements DOCTOR-CAP-42, DOCTOR-CAP-43 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Converted from v6 `## Epic 47` (ledger key `epic-47`: done).
