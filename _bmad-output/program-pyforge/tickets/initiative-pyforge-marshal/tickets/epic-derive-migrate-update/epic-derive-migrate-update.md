---
type: epic
title: "Derive, Migrate & Update"
parent: initiative-pyforge-marshal
covers: [MARSHL-REQ-136, MARSHL-REQ-137, MARSHL-REQ-138, MARSHL-REQ-139, MARSHL-REQ-116, MARSHL-REQ-120, MARSHL-REQ-121, MARSHL-REQ-122, MARSHL-REQ-123, MARSHL-REQ-117, MARSHL-REQ-147, MARSHL-REQ-149]
sources: []
companions: []
after: []
status: done
risk: low
---

# Derive, Migrate & Update

## Description

**Goal:** The generated class and the upgrade path — the reason the whole architecture exists.
After this epic an installed repo can take a later model version through a reviewable plan and
version-ordered migrations, with Tier-0/Tier-2 structurally unreachable.

## Outcome

Goal: The generated class and the upgrade path — the reason the whole architecture exists.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 11` (ledger key `epic-11`: done).
- Decision: 2026-12-19 (marshal Story 140.2, `tickets.py status` `undeclared_after` and `order_conflict`): this Epic waits on Epic 7, 8, 10 in the initiative's `tickets.toml`, so the breakdown puts it after those Epics; the epic-level `after` lines record the waits that its Stories' `after` already named.
