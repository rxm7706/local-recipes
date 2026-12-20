---
type: epic
title: "The verdict on the Marshal's own row"
parent: initiative-pyforge-doctor
covers: [DOCTOR-REQ-14]
sources: []
companions: []
after: []
status: done
risk: low
---

# The verdict on the Marshal's own row

## Description

**Value delivered.** The station that owns the sprint ledger stops being the station
that grades it. Charter §6 has required this since 2026-07-28; nothing implemented it
until a real loss made the gap concrete.

## Outcome

Value delivered.

## Requirements

- DOCTOR-REQ-14 (FR-14): Verdict on the Marshal's durability (Charter §6) ← DOCTOR-CAP-9

## Done when

- Every story of this epic is done and requirements DOCTOR-REQ-14 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Converted from v6 `## Epic 5` (ledger key `epic-5`: done).
- Decision: 2026-12-19 (doctor Story 84.2, `tickets.py status` `undeclared_after` and `order_conflict`): Story 5.2 waits on Story 6.1, so this Epic waits on Epic 6 in the initiative's `tickets.toml`, with `needs` naming the Stories. The Epic's table also moves after Epic 6's: the build order now puts the Epic a Story waits on first. No id changes.
