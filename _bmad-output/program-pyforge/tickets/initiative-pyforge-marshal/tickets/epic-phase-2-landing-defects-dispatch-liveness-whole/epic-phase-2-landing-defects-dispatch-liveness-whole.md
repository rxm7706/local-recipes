---
type: epic
title: "Phase 2 landing defects: dispatch liveness, whole-tree checks, the landing heal and campaign holds"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-283, MARSHL-REQ-230]
sources: []
companions: []
after: []
status: done
risk: low
---

# Phase 2 landing defects: dispatch liveness, whole-tree checks, the landing heal and campaign holds

## Description

Minted 2026-10-02 (night) from the station Dream's entry of the same date, at the operator's request to chain the
defects found while landing Phase 2. Each story fixes one defect of shipped behaviour under the capability that shipped
it, so no CAP is minted and no flag is added; a new epic because those epics are `done`. Stories run most severe first.
**HARD boundaries:** a fix never widens what its parent capability promises, except Story 83.3, which widens MARSHL-CAP-283's
mechanical set to pure appends of whole rows in the station's own deferred-work ledger and nothing more; the heal is
never lossy; a liveness check never treats a stranger's process as the session; prelaunch work never blocks a launch.

## Outcome

Minted 2026-10-02 (night) from the station Dream's entry of the same date, at the operator's request to chain the defects found while landing Phase 2.

## Requirements

- MARSHL-CAP-283: a landing unions append-only memlogs instead of refusing
- MARSHL-REQ-230 (FR-230): WHEN a forge merge fails on append-only memlog conflicts, the landing shall union the memlogs instead of refusing ← MARSHL-CAP-283

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-283 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 83` (ledger key `epic-83`: done).
