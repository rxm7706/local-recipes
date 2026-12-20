---
type: epic
title: "Pre-flight Check (walking skeleton)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-REQ-1, DOCTOR-REQ-2, DOCTOR-REQ-3, DOCTOR-REQ-9, DOCTOR-CAP-4]
sources: []
companions: []
after: []
status: done
risk: low
---

# Pre-flight Check (walking skeleton)

## Description

Stand up the `pyforge-doctor` package, freeze its `Finding`/`Source`/`DoctorReport` contract and exit-code module, then deliver `doctor check` end-to-end: warden's wrapped self-check, tri-state individually addressable checks, the new credential-hygiene detector, and JSON output. Every later epic's gather filters are producers against this story's frozen contract.

## Outcome

Stand up the `pyforge-doctor` package, freeze its `Finding`/`Source`/`DoctorReport` contract and exit-code module, then deliver `doctor check` end-to-end: warden's wrapped self-check, tri-state individually addressable checks, the new credential-hygiene detector, and JSON output.

## Requirements

- DOCTOR-REQ-1 (FR-1): Wrap warden's engine-availability self-check ← DOCTOR-CAP-1
- DOCTOR-REQ-2 (FR-2): Individually addressable, tri-state checks ← DOCTOR-CAP-1
- DOCTOR-REQ-3 (FR-3): Environment / credential-hygiene check category (new) ← DOCTOR-CAP-1
- DOCTOR-REQ-9 (FR-9): `--json` on every verb ← DOCTOR-CAP-4
- DOCTOR-CAP-4: WHEN an operator or agent passes `--json` to `check`, `monitor` or `diagnose`, Doctor shall emit one schema-validated `DoctorReport` carrying the human-readable output's information.

## Done when

- Every story of this epic is done and requirements DOCTOR-REQ-1, DOCTOR-REQ-2, DOCTOR-REQ-3, DOCTOR-REQ-9 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Converted from v6 `## Epic 1` (ledger key `epic-1`: done).
