---
type: epic
title: "The env-hygiene scan stops growing with the test suite (spec-pyforge-doctor CAP-1, NFR-4)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-1]
sources: []
companions: []
after: []
status: done
risk: low
---

# The env-hygiene scan stops growing with the test suite (spec-pyforge-doctor DOCTOR-CAP-1, NFR-4)

## Description

Minted 2026-10-12 from the station Dream's entry of the same date. It closes Story 44.1's deferral `DW-doctor-44-1`, at
the operator's ruling "Single pass + skip tests (Recommended)". `doctor check` spends 2.75 s of CPU against its 5 s
budget, about 1.25x headroom under load. A second alias walk and the test suite's files cost about 1.0 s of it. A fix
restoring NFR-4's margin, so no CAP and no flag. Epic 45 stays reserved by `docs/intake/ci-pause-control-plane/PLAN-2026-10-12.md`.
**HARD boundaries:**
- The detector's verdicts on non-test code do not change, and neither do its messages, statuses or evidence shape.
- No cache, write or subprocess is added to the scan (NFR-1). The 5 s budget and Story 44.1's CPU measure stay.

## Outcome

Minted 2026-10-12 from the station Dream's entry of the same date.

## Requirements

- DOCTOR-CAP-1: An operator or Marshal can run `doctor check --env --engines` for a fast, tri-state pre-flight

## Done when

- Every story of this epic is done and requirements DOCTOR-CAP-1 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Converted from v6 `## Epic 46` (ledger key `epic-46`: done).
