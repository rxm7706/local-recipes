---
type: epic
title: "The Managed-Region Engine"
parent: initiative-pyforge-marshal
covers: [MARSHL-REQ-130, MARSHL-REQ-132, MARSHL-REQ-133, MARSHL-REQ-134]
sources: []
companions: []
after: []
status: done
risk: low
---

# The Managed-Region Engine

## Description

**Goal:** The one genuinely bespoke algorithm in the product — marker-delimited spans inside
repo-owned files. Built early and tested hardest because AR-1 (region corruption) is the
project's top risk and K-01 (managed-region merge proves unreliable) is a stated kill
criterion.

## Outcome

Goal: The one genuinely bespoke algorithm in the product — marker-delimited spans inside repo-owned files.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 8` (ledger key `epic-8`: done).
- Decision: 2026-12-19 (marshal Story 140.2, `tickets.py status` `undeclared_after` and `order_conflict`): this Epic waits on Epic 7 in the initiative's `tickets.toml`, so the breakdown puts it after that Epic; the epic-level `after` lines record the waits that its Stories' `after` already named; Story 8.5's wait on Story 10.2 stays as a note on its entry by ruling (dr).
