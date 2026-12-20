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

- Converted from v6 `## Epic 32` (ledger key `epic-32`: done).
- Decision: 2026-12-19 (steward Story 166.2, `tickets.py trace` `epic-uncovered`): `STEWRD-REQ-44` (FR-44) leaves this Epic's `covers`. The conversion read `canopy:FR-44` of the Epic's Stories (`archive-v6/epics.md`, Stories 32.1 and 32.2 name `canopy:FR-43` and `canopy:FR-45`) as steward's own FR-44, a namespace artefact like mason's Epic 6; FR-44 is built by Story 109.3 (`FR-44 ← CAP-171`, `archive-v6/epics.md` line 7426), which Epic 109 now covers.
- Decision: 2026-12-19 (steward Story 166.2, operator-confirmed reading of the `STEWRD-REQ-44` fix above): `STEWRD-REQ-43` (FR-43) and `STEWRD-REQ-45` (FR-45) leave this Epic's `covers`, its entries' `covers` and its `## Requirements` list. The evidence is the same namespace artefact: Story 32.1's `**FR/AD:**` names `canopy:FR-43` and Story 32.2's `canopy:FR-45` (`archive-v6/epics.md` lines 1475 to 1477 and 1555 to 1557, canopy's FR list and coverage map: `canopy:FR-43` is Epic 32, `canopy:FR-45` is Epic 32.2 and its peers), canopy's own FR numbers, and steward's FR-43 and FR-45 are built by Stories 109.2 and 109.4 (`FR-43 ← CAP-170`, `FR-45 ← CAP-172`). The Decision above says the same of FR-44.
