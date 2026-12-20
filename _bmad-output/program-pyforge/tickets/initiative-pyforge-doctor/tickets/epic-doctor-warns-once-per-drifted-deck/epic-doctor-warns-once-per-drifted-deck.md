---
type: epic
title: "Doctor warns once per drifted deck (spec-pyforge-doctor CAP-101 amended)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-101]
sources: []
companions: []
after: []
status: done
risk: low
---

# Doctor warns once per drifted deck (spec-pyforge-doctor DOCTOR-CAP-101 amended)

## Description

Minted 2026-11-29 from the station Dream's entry of the same date (doctor warns once per drifted deck) on the operator's rulings of 2026-11-29 on the two questions the doctor Epic 74 retrospective left: "One per drifted deck" (`DW-doctor-74-1-1`, this epic) and "Keep commit dating" (`DW-doctor-74-2-1`, closed as ruled with no code change: a page is judged against what landed).
**HARD boundaries:**
- The script decides what drift is: the source groups the report's findings by deck and filters, re-judges or adds none. The OK row and every could-not-run warning do not change; every finding is the OK row or a WARN, never a PR gate. No flag (a fix).

## Outcome

Minted 2026-11-29 from the station Dream's entry of the same date (doctor warns once per drifted deck) on the operator's rulings of 2026-11-29 on the two questions the doctor Epic 74 retrospective left: "One per drifted deck" (`DW-doctor-74-1-1`, this epic) and "Keep commit dating" (`DW-doctor-74-2-1`, closed as ruled with no code change: a page is judged against what landed).

## Requirements

- DOCTOR-CAP-101: doctor judges whether herald's outputs are current

## Done when

- Every story of this epic is done and requirements DOCTOR-CAP-101 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Converted from v6 `## Epic 75` (ledger key `epic-75`: done).
- Decision: 2026-12-19 (doctor Story 84.2, `tickets.py status` `undeclared_after`): Story 75.1 waits on Story 74.1, so this Epic waits on Epic 74 in the initiative's `tickets.toml`, with `needs` naming the Stories. No id changes.
