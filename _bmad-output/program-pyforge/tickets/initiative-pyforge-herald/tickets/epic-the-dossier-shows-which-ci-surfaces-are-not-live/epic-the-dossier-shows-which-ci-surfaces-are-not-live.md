---
type: epic
title: "The dossier shows which CI surfaces are not live (spec-pyforge-herald CAP-59)"
parent: initiative-pyforge-herald
covers: [HERALD-CAP-59, HERALD-REQ-44]
sources: []
companions: []
after: []
status: done
risk: low
---

# The dossier shows which CI surfaces are not live (spec-pyforge-herald HERALD-CAP-59)

## Description

Minted 2026-10-14 from the station Dream's Realization log entries of 2026-10-12 (ci surfaces on the dossier, the seed)
and 2026-10-14 (the same, specced), via `bmad-spec` (HERALD-CAP-59, FR-11.1; no AD added). Steward's CI pause control plane
(`pyforge-steward:STEWRD-CAP-166`, steward Epic 99) gave every CI surface one registry and one status command whose frozen
JSON names three readers; steward Story 99.3 landed that command on 2026-10-13, and the operator's order of that day
minted the readers, one chain each (`docs/intake/ci-pause-control-plane/PLAN-2026-10-12.md` § 5 and § 6; rulings Q1–Q8
of 2026-10-12). This epic number was reserved for the tile on 2026-10-12. **HARD boundaries:**
- Herald reads steward only through the stdout of `pyforge steward ci status --json`, kept as a committed snapshot. No
  herald module, docsite tool or test imports `pyforge.steward`, and nothing herald runs calls `gh`. The verdict is
  steward's; the tile renders it and never re-derives `drift`, `stuck` or `overdue`.
- The `site` env gains no pyforge dependency, `dashboard.yml` stays the one deploy caller (AD-21), and the CI-pause gate
  fragments on its jobs (`pyforge-steward:STEWRD-CAP-166`) are not edited.
- The registry `docs/governance/ci-surfaces.yaml`, the ci-status schema and the `steward ci` duty are steward's and do
  not change here.

## Outcome

Minted 2026-10-14 from the station Dream's Realization log entries of 2026-10-12 (ci surfaces on the dossier, the seed) and 2026-10-14 (the same, specced), via `bmad-spec` (HERALD-CAP-59, FR-11.1; no AD added).

## Requirements

- HERALD-CAP-59: the dossier shows which CI surfaces are not live, from the steward's own status answer
- HERALD-REQ-44 (FR-11.1): The dossier shall show every CI surface that is not live, read from steward's committed status snapshot ← HERALD-CAP-59

## Done when

- Every story of this epic is done and requirements HERALD-CAP-59 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md, section Requirements

## Notes

- Converted from v6 `## Epic 39` (ledger key `epic-39`: done).
