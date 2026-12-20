---
type: epic
title: "The live writer-lock proof runs on a pull request into another base (spec-pyforge-doctor CAP-100)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-100]
sources: []
companions: []
after: []
status: done
risk: low
---

# The live writer-lock proof runs on a pull request into another base (spec-pyforge-doctor DOCTOR-CAP-100)

## Description

Minted 2026-12-11 from the station Dream's entry of the same date, "the live writer-lock proof fails on a pull request into the execution branch", on the operator's answers of that day ("Hold for a CI fix", then "fix the ci first").

**HARD boundaries:**
- The test and the writer-lock source do not change; the paths for a pull request into `main`, a push and a dispatch do not change. No flag (a fix).

## Outcome

Minted 2026-12-11 from the station Dream's entry of the same date, "the live writer-lock proof fails on a pull request into the execution branch", on the operator's answers of that day ("Hold for a CI fix", then "fix the ci first").

## Requirements

- DOCTOR-CAP-100: a chain write off the writer is named

## Done when

- Every story of this epic is done and requirements DOCTOR-CAP-100 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Converted from v6 `## Epic 85` (ledger key `epic-85`: done).
- Decision: 2026-12-19 (doctor Story 84.2, `tickets.py status` `undeclared_after`): Story 85.1 waits on Story 57.3, so this Epic waits on Epic 57 in the initiative's `tickets.toml`, with `needs` naming the Stories; Story 85.1 waits on Story 71.1, so this Epic waits on Epic 71 in the initiative's `tickets.toml`, with `needs` naming the Stories. No id changes.
