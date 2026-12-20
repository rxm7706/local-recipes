---
type: epic
title: "The docs site and the herald pages share one menu (spec-pyforge-herald CAP-58)"
parent: initiative-pyforge-herald
covers: [HERALD-CAP-58, HERALD-REQ-34]
sources: []
companions: []
after: []
status: done
risk: low
---

# The docs site and the herald pages share one menu (spec-pyforge-herald HERALD-CAP-58)

## Description

Minted 2026-10-12 from the station Dream's Realization log entry of the same date (the docs home leads to the herald
pages), via `bmad-spec` (HERALD-CAP-58, FR-8.6, AD-21 amended). Since the unified Pages artifact the root is the docs shelf and
herald's pages live under `/herald/`, but the docs home links none of them, and herald's menu has no way back. Operator
rulings 2026-10-12: "Sidebar group + top menu (Recommended)", "Herald (Recommended)", "Seed on herald Dream
(Recommended)". Epic 39 stays reserved by `docs/intake/ci-pause-control-plane/PLAN-2026-10-12.md` (the CI surfaces tile).
**HARD boundaries:**
- One navigation list, `docsite/content/site.yml`. The docs site reads it as data at build time and never imports
  herald code (AD-21 amended).
- No page moves and no `/herald/` path changes. The quadrant order still comes from `docs/map.yaml`.
- Every menu link is built from the configured base path, so it resolves on every host (HERALD-CAP-56). `pages-check` and the
  docs validators stay the gates.

## Outcome

Minted 2026-10-12 from the station Dream's Realization log entry of the same date (the docs home leads to the herald pages), via `bmad-spec` (HERALD-CAP-58, FR-8.6, AD-21 amended).

## Requirements

- HERALD-CAP-58: the docs site and the herald pages share one menu
- HERALD-REQ-34 (FR-8.6): The docs site shall give every docs page and herald page one menu, drawn from the `docs/map.yaml` sections ← HERALD-CAP-58

## Done when

- Every story of this epic is done and requirements HERALD-CAP-58 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md, section Requirements

## Notes

- Converted from v6 `## Epic 40` (ledger key `epic-40`: done).
