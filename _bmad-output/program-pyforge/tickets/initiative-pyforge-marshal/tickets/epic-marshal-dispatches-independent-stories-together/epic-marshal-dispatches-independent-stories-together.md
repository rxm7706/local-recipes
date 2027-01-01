---
type: epic
title: "Marshal dispatches independent Stories together (MARSHL-CAP-319)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-319]
sources: [docs/dreams/pyforge-marshal.md, docs/dreams/pyforge-steward.md]
companions: []
after: []
risk: high
refined: true
surface: ["src/shared/packages/pyforge-marshal/**", "src/shared/packages/pyforge-core/**", "docs/foundry/upstream-todos.yaml", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/test-architecture.md"]
updated: 2026-12-29
---

# Marshal dispatches independent Stories together (MARSHL-CAP-319)

## Description

Minted 2026-12-29 from the station Dream's entry of that date, "Marshal lands and dispatches parallel work without manual repair". Phase 2 and 5 of the parallel-work effort. Dispatch runs one Story per station, reads the primary checkout, and read-only ticket-store calls queue on one exclusive lock.

## Outcome

Independent Stories of one station build at the same time, within a fleet-wide cap of 4.

## Requirements

- MARSHL-CAP-319: Marshal shall dispatch independent Stories of one station together under a fleet-wide cap.

## Story Coverage Matrix

| Story | Slice | Requirements covered |
| --- | --- | --- |
| 146.1 | the ticket store is read in process without its lock | MARSHL-CAP-319 |

## Done when

- Two independent Stories on one station dispatch together.
- A detector run at --jobs 4 shows no ticket-store timeouts.
- A Story merged moments ago dispatches without updating the primary checkout.

## Boundaries

- Non-goal: Removing review separation.
- Non-goal: Editing _bmad/method/scripts/tickets.py in place; a patched copy run only by the estate's callers is the pre-approved fallback for the lock.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, MARSHL-CAP-319
- dream — docs/dreams/pyforge-marshal.md, 2026-12-29
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/capabilities-pyforge-marshal/capabilities-pyforge-marshal.md, MARSHL-CAP-319
- dream — docs/dreams/pyforge-steward.md, 2026-12-29

## Notes

- Decision: 2026-12-29 — MARSHL-CAP-319 declares the permanent flag `pyforge.marshal.parallel_dispatch`.
- Decision: 2026-12-29 — the operator asked for epics for every phase and detailed Stories only for the flag groundwork and Phase 1. This epic stays at epic level until its phase is taken up.
- Decision: 2026-12-29 — by the phase order of the steward Dream, this epic waits on steward Epic 241. Its Stories carry the matching needs lines when they are cut.
- Decision: 2026-12-31 — operator ruling: this epic waits on steward Epic 241 only for the CI merge gate. Steward Story 241.5 is deferred out of Epic 241.

Planned scope, to be cut into Stories when the epic is refined:

- Read-only ticket-store calls go through a caller-side queue and a content-keyed cache, with an upstream to-do for shared read locks (D4).
- Parallel dispatch within a station is the default; shared bookkeeping paths leave the overlap check and dependency refusals stay (D10).
- Tickets resolve from a fresh origin/main, and dispatch from a named integration branch is allowed (D11).
- Review after a conflict follows the Story's review mode of decision 10, which Epic 147 carries (MARSHL-CAP-320).
- A fleet-wide dispatch cap of 4 applies (D18).
- pyforge.marshal.one_in_flight_per_station turns off, and dispatch.max_parallel rises.
- Dispatch verification runs the station suite once and reverifies only on a code change.
- The drain lock is per station.
- Decision: 2026-12-31 — Story 146.1 is minted for Wave 4 step 4b. The remaining Epic 146 work stays for Wave 5.
