---
type: epic
title: "Every version of a deck's outputs stays reachable (spec-pyforge-herald CAP-67)"
parent: initiative-pyforge-herald
covers: [HERALD-CAP-67, HERALD-REQ-60]
sources: []
companions: []
after: []
status: done
risk: low
---

# Every version of a deck's outputs stays reachable (spec-pyforge-herald HERALD-CAP-67)

## Description

Minted 2026-11-29 from the station Dream's entry of the same date on the operator's rulings of 2026-11-29: "add to this pr itself", "Both" and "Approve the render", after the question how to view or download an older version of an infographic, deck or poster.
**HARD boundaries:**
- Git is the history. No older version is copied into the tracked tree; the History pages are Pages build output.
- A deck's current outputs still state the present (HERALD-CAP-65); the history pages and the verb's listing are the only places a deck's past shows.
- Herald reaches git only through `pyforge.core.process` (the subprocess ratchet never grows).

## Outcome

Minted 2026-11-29 from the station Dream's entry of the same date on the operator's rulings of 2026-11-29: "add to this pr itself", "Both" and "Approve the render", after the question how to view or download an older version of an infographic, deck or poster.

## Requirements

- HERALD-CAP-67: every version of a deck's outputs stays reachable
- HERALD-REQ-60 (FR-16.7): `herald deck history` shall list every commit that changed a deck's outputs, and write the outputs as they were at a chosen commit ← HERALD-CAP-67

## Done when

- Every story of this epic is done and requirements HERALD-CAP-67 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md, section Requirements

## Notes

- Converted from v6 `## Epic 69` (ledger key `epic-69`: done).
