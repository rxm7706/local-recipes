---
type: epic
title: "A host that keeps failing costs a run a bounded time (spec-pyforge-atlas CAP-64, CAP-65; AD-13)"
parent: initiative-pyforge-atlas
covers: [ATLAS-CAP-64, ATLAS-CAP-65]
sources: []
companions: []
after: []
status: done
risk: low
---

# A host that keeps failing costs a run a bounded time (spec-pyforge-atlas ATLAS-CAP-64, ATLAS-CAP-65; AD-13)

## Description

Minted 2026-11-22 from the station Dream's Realization log entry of the same date on the operator, 2026-11-22: "Do this task here:
Fix the stalled Vizro dashboard export job". **HARD boundaries:**
- A refusal (a 404, a redirect refused) is the host's answer and never uses the budget.
- A stopped run never overwrites a row it did not reach, and never clears a staleness marker.
- No request, credential rule, endpoint or flag of Story 35.4 or 35.5 changes; the one catalog edit is the registries' 20 s request timeout (legacy Phase L's).

## Outcome

Minted 2026-11-22 from the station Dream's Realization log entry of the same date on the operator, 2026-11-22: "Do this task here: Fix the stalled Vizro dashboard export job".

## Requirements

- ATLAS-CAP-64: a plain run fills every dataset a public source serves
- ATLAS-CAP-65: VCS and registry fetches cover the full universe, credentialed on opt-in

## Done when

- Every story of this epic is done and requirements ATLAS-CAP-64, ATLAS-CAP-65 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md, section Requirements

## Notes

- Converted from v6 `## Epic 50` (ledger key `epic-50`: done).
