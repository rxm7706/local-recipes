---
type: epic
title: "Five-tier roster drain"
parent: initiative-pyforge-steward
covers: [UNIFY-CAP-15, UNIFY-CAP-16]
sources: []
companions: []
after: []
status: done
risk: low
---

# Five-tier roster drain

## Description

The eight 03 stations are complete. Mason's skill cell is `conda-forge-expert`
(Epic 11: CFE stays). Declaring the roster complete makes a missing cell fail CI.

## Outcome

The eight 03 stations are complete.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 37` (ledger key `epic-37`: done).
- Decision: 2026-12-19 (steward Story 166.2, `tickets.py status` `undeclared_after` and `order_conflict`): Stories of this Epic wait on Stories of Epic 29, so this Epic declares each wait in `after` in the initiative's `tickets.toml` and its table moves after theirs: the build order puts the Epics a Story waits on first. No id changes.
