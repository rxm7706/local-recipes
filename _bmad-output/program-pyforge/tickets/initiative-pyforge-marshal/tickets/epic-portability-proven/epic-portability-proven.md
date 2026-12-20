---
type: epic
title: "Portability proven"
parent: initiative-pyforge-marshal
covers: [MARSHL-REQ-77, MARSHL-REQ-80, MARSHL-REQ-70, MARSHL-REQ-71, MARSHL-REQ-72, MARSHL-REQ-73, MARSHL-REQ-74, MARSHL-REQ-75, MARSHL-REQ-87, MARSHL-REQ-5, MARSHL-REQ-78]
sources: []
companions: []
after: []
status: done
risk: low
---

# Portability proven

## Description

**Goal:** the operator can run the method on an agent other than the default, and hold a dated artifact that says so. This epic exists because 89 skills currently live only in one adapter's tree while four of six adapter profiles read from another — so "BMAD runs on any agent" is today an aspiration, not a fact.

## Outcome

Goal: the operator can run the method on an agent other than the default, and hold a dated artifact that says so.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 6` (ledger key `epic-6`: done).
- Decision: 2026-12-19 (marshal Story 140.2, `tickets.py status` `undeclared_after` and `order_conflict`): this Epic waits on Epic 1 in the initiative's `tickets.toml`, so the breakdown puts it after that Epic; the epic-level `after` lines record the waits that its Stories' `after` already named; Story 6.5's wait on Story 2.1 stays as a note on its entry, closing the loop of Epics 2, 3 and 6 as ruling (dr) closes a loop of two.
