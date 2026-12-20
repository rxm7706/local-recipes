---
type: epic
title: "Doctor stops letting deferrals and dead checks pile up (spec-pyforge-doctor CAP-29, CAP-88, CAP-42, CAP-1)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-1, DOCTOR-CAP-29, DOCTOR-CAP-42, DOCTOR-CAP-88, DOCTOR-REQ-21]
sources: []
companions: []
after: []
status: done
risk: low
---

# Doctor stops letting deferrals and dead checks pile up (spec-pyforge-doctor DOCTOR-CAP-29, DOCTOR-CAP-88, DOCTOR-CAP-42, DOCTOR-CAP-1)

## Description

Minted 2026-10-01 from the station Dream's entry of the same date and the operator's rulings of that date: the deferral
burn-down's "stop the inflow" changes run before its Phase 2, and `sources/hygiene.py` is wired in warn-only. Stories
38.1, 38.3 and 38.4 realize shipped or in-progress capabilities (DOCTOR-CAP-29, DOCTOR-CAP-42/43, DOCTOR-CAP-1); 38.2 is new (DOCTOR-CAP-88). A new
epic because Epic 37 is `done`. **HARD boundaries:** no existing `verified:` line is rewritten or reds the gate; the
dead-glob finding and the hygiene sweep are warnings, never gating; the env-hygiene walk prunes only paths git does not
track and still reports incomplete when the cap is truly hit.

## Outcome

Minted 2026-10-01 from the station Dream's entry of the same date and the operator's rulings of that date: the deferral burn-down's "stop the inflow" changes run before its Phase 2, and `sources/hygiene.py` is wired in warn-only.

## Requirements

- DOCTOR-CAP-1: An operator or Marshal can run `doctor check --env --engines` for a fast, tri-state pre-flight
- DOCTOR-CAP-29: evidence-grounded verdict recording, four verdicts
- DOCTOR-CAP-42: a fleet-wide hygiene sweep, generalizing the warden-only precedent
- DOCTOR-CAP-88: `spec-surface` names a Spec surface glob that matches nothing
- DOCTOR-REQ-21 (FR-21): Doctor's `spec-surface` source shall name each Spec `surface:` glob that matches no tracked file. (spec-pyforge-doctor DOCTOR-CAP-88)

## Done when

- Every story of this epic is done and requirements DOCTOR-CAP-1, DOCTOR-CAP-29, DOCTOR-CAP-42, DOCTOR-CAP-88 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Converted from v6 `## Epic 38` (ledger key `epic-38`: done).
