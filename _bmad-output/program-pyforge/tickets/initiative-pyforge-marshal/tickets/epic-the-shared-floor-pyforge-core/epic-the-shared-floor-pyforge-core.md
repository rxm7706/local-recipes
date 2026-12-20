---
type: epic
title: "The shared floor — pyforge-core"
parent: initiative-pyforge-marshal
covers: [MARSHL-REQ-179, MARSHL-REQ-180, MARSHL-REQ-181, MARSHL-REQ-182, MARSHL-REQ-183, MARSHL-REQ-184, MARSHL-REQ-185, CORE-CAP-2, CORE-CAP-3, CORE-CAP-4]
sources: []
companions: []
after: []
status: done
risk: low
---

# The shared floor — pyforge-core

## Description

**Goal:** FR-157..FR-163 (`spec-pyforge-core`): the five primitives written 3-20× across
eight stations become one enforced leaf. **SEQUENCING (PRD § 16.8): S-14.1 and S-14.2 land
BEFORE seed stories S-7.2/S-7.3**, which would otherwise mint copy #21 of atomic write and
copy #6 of the verdict lattice. Decomposed 2026-08-10 from the audit's AF-R8 finding
(operator-directed); convergence-checked — nothing here is already covered. Realizes
`spec-pyforge-core` CORE-CAP-1..CORE-CAP-7: FR-157→MARSHL-CAP-1, FR-158→MARSHL-CAP-2, FR-159..161→MARSHL-CAP-3/MARSHL-CAP-4/MARSHL-CAP-5,
FR-162..163→MARSHL-CAP-6/MARSHL-CAP-7.

## Outcome

Goal: FR-157..FR-163 (`spec-pyforge-core`): the five primitives written 3-20× across eight stations become one enforced leaf.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 14` (ledger key `epic-14`: done).
- Decision: 2026-12-19 (marshal Story 140.2, `tickets.py status` `undeclared_after` and `order_conflict`): Epic 7, 19 wait on it in the initiative's `tickets.toml`, so the breakdown puts it before those Epics; the epic-level `after` lines record the waits that its Stories' `after` already named.
