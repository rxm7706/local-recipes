---
type: epic
title: "One plugin API for eight stations"
parent: initiative-pyforge-steward
covers: [UNIFY-CAP-18]
sources: []
companions: []
after: []
status: done
risk: low
---

# One plugin API for eight stations

## Description

Canopy Epics 18–30 do not implement STEWRD-CAP-18. This epic is the shared contract (canopy:FR-43) plus
steward's own process retrofit (canopy:FR-45). Warden Epic 9 implements canopy:FR-44. Peer stations
mint their own process-hook stories that **depend on S-32.1**. Lands in existing
`pyforge-core` (marshal Epic 14 floor); steward owns the Canopy FR. **Not a scorecard.**

## Outcome

Canopy Epics 18–30 do not implement STEWRD-CAP-18.

## Requirements

- UNIFY-CAP-18: A shared contract in `pyforge-core` shall name how a process publishes hook specifications and how a plugin registers to implement or replace a layer.

## Done when

- Every story of this epic is done and requirement UNIFY-CAP-18 holds.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Decision: 2026-12-19 (steward Story 166.2, `tickets.py trace` `epic-uncovered`): `STEWRD-REQ-44` (FR-44) leaves this Epic's `covers`.
- Decision: 2026-12-19 (steward Story 166.2, operator-confirmed reading of the `STEWRD-REQ-44` fix above): `STEWRD-REQ-43` (FR-43) and `STEWRD-REQ-45` (FR-45) leave this Epic's `covers`, its entries' `covers` and its `## Requirements` list. The Decision above says the same of FR-44.
