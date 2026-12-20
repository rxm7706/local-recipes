---
type: epic
title: "Every docs page renders its body and its links resolve (fix under spec-pyforge-herald CAP-52; no CAP)"
parent: initiative-pyforge-herald
covers: [HERALD-CAP-52]
sources: []
companions: []
after: []
status: done
risk: low
---

# Every docs page renders its body and its links resolve (fix under spec-pyforge-herald HERALD-CAP-52; no CAP)

## Description

Minted and fixed 2026-10-14 from the station Dream's Realization log entry of the same date (every docs page is empty).
The docs shelf on Pages published 70 pages with empty bodies from 2026-10-08: the shelf loader stored each page's
markdown and never rendered it, and no check read a shelf body or walked a shelf link. **HARD boundaries:**
- A fix: no CAP, no FR, no flag. No page moves; every URL stays.
- The five files already vendored from BMAD-METHOD stay byte-identical; the two link plugins added here are vendored
  byte-identical at the same recorded commit and pinned. Local link behaviour lives in a local plugin, never in a
  vendored file (Story 41.1's review).
- No third-party origin loads on any page (herald:AD-21).

## Outcome

Minted and fixed 2026-10-14 from the station Dream's Realization log entry of the same date (every docs page is empty).

## Requirements

- HERALD-CAP-52: the docs site matches BMAD-METHOD's pattern

## Done when

- Every story of this epic is done and requirements HERALD-CAP-52 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md, section Requirements

## Notes

- Converted from v6 `## Epic 44` (ledger key `epic-44`: done).
