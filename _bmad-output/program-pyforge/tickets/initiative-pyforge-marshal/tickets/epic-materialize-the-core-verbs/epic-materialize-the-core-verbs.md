---
type: epic
title: "Materialize & the Core Verbs"
parent: initiative-pyforge-marshal
covers: [MARSHL-REQ-107, MARSHL-REQ-108, MARSHL-REQ-109, MARSHL-REQ-110, MARSHL-REQ-111, MARSHL-REQ-112, MARSHL-REQ-113, MARSHL-REQ-114, MARSHL-REQ-115, MARSHL-REQ-101, MARSHL-REQ-102, MARSHL-REQ-103, MARSHL-REQ-104, MARSHL-REQ-105, MARSHL-REQ-106, MARSHL-REQ-100, MARSHL-REQ-94, MARSHL-REQ-95, MARSHL-REQ-96, MARSHL-REQ-97, MARSHL-REQ-98, MARSHL-REQ-99]
sources: []
companions: []
after: []
status: done
risk: low
---

# Materialize & the Core Verbs

## Description

**Goal:** Add writes. The Copier seam, the apply runner, the state store, the preconditions,
and then the three verbs in dependency order — `check` (no writes), `adopt` (writes), `init`
(adopt against an empty target). **Gated on S-7.6 (Spike-0).**

## Outcome

Goal: Add writes.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 10` (ledger key `epic-10`: done).
- Decision: 2026-12-19 (marshal Story 140.2, `tickets.py status` `undeclared_after` and `order_conflict`): this Epic waits on Epic 7, 8, 9 in the initiative's `tickets.toml`, so the breakdown puts it after those Epics; the epic-level `after` lines record the waits that its Stories' `after` already named.
