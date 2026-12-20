---
type: epic
title: "Pages hygiene before the rework (fix under spec-pyforge-herald CAP-52 and CAP-44; no CAP)"
parent: initiative-pyforge-herald
covers: [HERALD-CAP-44, HERALD-CAP-52]
sources: []
companions: []
after: []
status: done
risk: low
---

# Pages hygiene before the rework (fix under spec-pyforge-herald HERALD-CAP-52 and HERALD-CAP-44; no CAP)

## Description

Minted 2026-10-14 from the station Dream's Realization log entry of 2026-10-13 (the Pages deployment, redesigned; M1),
via `bmad-spec`. The trigger and cost half of M1 is steward's (`pyforge-steward:STEWRD-CAP-168`, Story 102.1: the path filter,
`fetch-depth: 1`, the sparse checkout, the schedule); this epic is the herald half: the defects the analysis found on
the way and the one ritual the operator ruled in. **HARD boundaries:**
- A fix: no CAP, no FR, no flag. No page moves and no URL changes.
- `docs/MAP.md` is doctor's (`pyforge-doctor:DOCTOR-CAP-90`, Story 48.1) and is not edited here; the docs pages this story
  corrects are shelf pages governed by `docs/map.yaml`, named in the memlog reconcile.
- The redirects stay (operator ruling 2026-10-13); nothing under `/herald/` changes path.

## Outcome

Minted 2026-10-14 from the station Dream's Realization log entry of 2026-10-13 (the Pages deployment, redesigned; M1), via `bmad-spec`.

## Requirements

- HERALD-CAP-44: one Pages deployment: the dossier at root, Kedro-Viz at `/kedro-viz/`
- HERALD-CAP-52: the docs site matches BMAD-METHOD's pattern

## Done when

- Every story of this epic is done and requirements HERALD-CAP-44, HERALD-CAP-52 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md, section Requirements

## Notes

- Converted from v6 `## Epic 41` (ledger key `epic-41`: done).
