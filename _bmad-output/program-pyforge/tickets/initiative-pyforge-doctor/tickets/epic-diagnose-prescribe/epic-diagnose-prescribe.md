---
type: epic
title: "Diagnose & Prescribe (doctor diagnose --prescribe)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-REQ-6, DOCTOR-REQ-7, DOCTOR-REQ-8, DOCTOR-REQ-9, DOCTOR-CAP-4]
sources: []
companions: []
after: []
status: done
risk: low
---

# Diagnose & Prescribe (doctor diagnose --prescribe)

## Description

Deliver `diagnose --target … --prescribe` end-to-end: partition, then rank, then root-cause naming, then CLI wiring with `--json`. Consumes Epic 1's `check` gather filter and Epic 2's `atlas` gather filter as already-shipped inputs — adds zero new subprocess/MCP calls of its own (AD-4).

## Outcome

Deliver `diagnose --target … --prescribe` end-to-end: partition, then rank, then root-cause naming, then CLI wiring with `--json`.

## Requirements

- DOCTOR-REQ-6 (FR-6): Partition findings by actionability ← DOCTOR-CAP-3
- DOCTOR-REQ-7 (FR-7): Rank the actionable partition ← DOCTOR-CAP-3
- DOCTOR-REQ-8 (FR-8): Root-cause naming ← DOCTOR-CAP-3
- DOCTOR-REQ-9 (FR-9): `--json` on every verb ← DOCTOR-CAP-4
- DOCTOR-CAP-4: WHEN an operator or agent passes `--json` to `check`, `monitor` or `diagnose`, Doctor shall emit one schema-validated `DoctorReport` carrying the human-readable output's information.

## Done when

- Every story of this epic is done and requirements DOCTOR-REQ-6, DOCTOR-REQ-7, DOCTOR-REQ-8, DOCTOR-REQ-9 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Converted from v6 `## Epic 3` (ledger key `epic-3`: done).
