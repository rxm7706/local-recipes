---
type: epic
title: "The host lists its station portals at `/stations/` (feature under unifying CAP-3)"
parent: initiative-pyforge-steward
covers: []
sources: []
companions: []
after: []
status: done
risk: low
---

# The host lists its station portals at `/stations/` (feature under unifying STEWRD-CAP-3)

## Description

Minted 2026-10-11 from the station Dream's entry of that date (stations index) and the operator's ruling "Keep 37.1;
mint steward index (Recommended)", confirmed the same day with "lets do this", which asks for a flag dark in production
first, a Dream entry and the story's own review. Herald Story 37.1 keeps `/stations/` at its with-herald answer, a 404
from the Lane 1 catch-all, because nothing is mounted at the prefix. This epic gives the prefix a page: the station
portals a request may reach, each mounted or absent with the reason Story 87.1 records. A new page is a feature under
`spec-pyforge-unifying-strategy` UNIFY-CAP-3, with STEWRD-CAP-10's record, STEWRD-CAP-12's roles and STEWRD-CAP-13's flag, so no CAP is minted. It
opens a new epic because Epic 87 holds the host's boot fixes. **HARD boundaries:**
- `src/platform/` never imports `pyforge.*` (pap:AD-2). The index imports no station portal module and no
  `config.station_api` at module scope.
- With `pyforge.steward.stations_index` OFF, `/stations/` answers exactly as it does today. Staging and production stay
  OFF.
- Read-only: no model, migration, dependency, setting or environment variable. `django-pyforge` and every portal
  package are untouched.
- Herald's code, specs and ledger are herald's. The story waits on herald 37.1 as its own `blocked` row.

## Outcome

Minted 2026-10-11 from the station Dream's entry of that date (stations index) and the operator's ruling "Keep 37.1; mint steward index (Recommended)", confirmed the same day with "lets do this", which asks for a flag dark in production first, a Dream entry and the story's own review.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 91` (ledger key `epic-91`: done).
