---
type: epic
title: "Fleet Pulse (doctor monitor --fleet)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-REQ-4, DOCTOR-REQ-5, DOCTOR-REQ-9, DOCTOR-CAP-4]
sources: []
companions: []
after: []
status: done
risk: low
---

# Fleet Pulse (doctor monitor --fleet)

## Description

Deliver `doctor monitor --fleet` end-to-end: an atlas gather filter with the MCP-first/CLI-fallback rule proven on one axis, then extended to all three named Watch axes, then wired into the verb with `--json`. Builds on Epic 1's `Finding`/`DoctorReport` contract as a producer; does not require Epic 3.

## Outcome

Deliver `doctor monitor --fleet` end-to-end: an atlas gather filter with the MCP-first/CLI-fallback rule proven on one axis, then extended to all three named Watch axes, then wired into the verb with `--json`.

## Requirements

- DOCTOR-REQ-4 (FR-4): Fleet-wide watch-axis query ← DOCTOR-CAP-2
- DOCTOR-REQ-5 (FR-5): MCP-tool-first data access, CLI fallback ← DOCTOR-CAP-2
- DOCTOR-REQ-9 (FR-9): `--json` on every verb ← DOCTOR-CAP-4
- DOCTOR-CAP-4: WHEN an operator or agent passes `--json` to `check`, `monitor` or `diagnose`, Doctor shall emit one schema-validated `DoctorReport` carrying the human-readable output's information.

## Done when

- Every story of this epic is done and requirements DOCTOR-REQ-4, DOCTOR-REQ-5, DOCTOR-REQ-9 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Converted from v6 `## Epic 2` (ledger key `epic-2`: done).
