---
type: epic
title: "The host's Django pages load without herald installed"
parent: initiative-pyforge-herald
covers: [HERALD-REQ-41]
sources: []
companions: []
after: []
status: done
risk: low
---

# The host's Django pages load without herald installed

## Description

Minted 2026-10-11 from the station Dream's Realization log entry of the same date (portal without herald): the
operator's ruling "Mint a herald fix story (Recommended)". One `fix` story, no CAP, no flag. Story 19.2's landing review
found the defect (`DW-herald-19-2-1`, recorded when 19.2 landed as PR #2123): the django-herald portal imports
`pyforge.herald` at module load, so under `platform-dev` the host's URLconf cannot load. Epic 30 (HERALD-CAP-55, which added
the import) is `done`, so the fix opens this epic.
**HARD boundaries:**
- `src/platform/` never imports `pyforge.*` (pap:AD-2), and `src/platform/config/**`, the settings and
  `django-pyforge`'s portal discovery do not change.
- The herald portal app stays installed: its models, migrations and MCP mount do not move.
- The webhook forward and steward Story 87.1's station-API skip do not change, and neither does herald's behaviour
  with herald installed.

## Outcome

Minted 2026-10-11 from the station Dream's Realization log entry of the same date (portal without herald): the operator's ruling "Mint a herald fix story (Recommended)".

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md, section Requirements

## Notes

- Converted from v6 `## Epic 37` (ledger key `epic-37`: done).
