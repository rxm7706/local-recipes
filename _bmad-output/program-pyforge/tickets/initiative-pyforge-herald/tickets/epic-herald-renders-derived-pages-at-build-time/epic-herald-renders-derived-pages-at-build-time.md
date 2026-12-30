---
type: epic
title: "Herald renders derived pages at build time (HERALD-CAP-69)"
parent: initiative-pyforge-herald
covers: [HERALD-CAP-69]
sources: [docs/dreams/pyforge-herald.md, docs/dreams/pyforge-steward.md]
companions: []
after: []
risk: medium
refined: false
updated: 2026-12-29
---

# Herald renders derived pages at build time (HERALD-CAP-69)

## Description

Minted 2026-12-29 from the station Dream's entry of that date, "Herald renders the roadmap, dossier and deck facts when it builds". Phase 2 and 3 of the parallel-work effort. Every Story status change regenerates the tracked roadmap, and dossier statuses and deck facts are kept by hand or by stamps.

## Outcome

A reader sees the current roadmap, dossier and deck facts, and no branch commits them.

## Done when

- A status change touches no roadmap file, and the built site shows the new status.
- Retiring a capability needs no dossier edit.
- A second docs-site build in the same tree does not reinstall.

## Boundaries

- Non-goal: Changing the Pages deploy.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md, HERALD-CAP-69
- dream — docs/dreams/pyforge-herald.md, 2026-12-29
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/capabilities-pyforge-herald/capabilities-pyforge-herald.md, HERALD-CAP-69
- dream — docs/dreams/pyforge-steward.md, 2026-12-29

## Notes

- Decision: 2026-12-29 — HERALD-CAP-69 declares the permanent flag `pyforge.herald.gate.roadmap`.
- Decision: 2026-12-29 — the operator asked for epics for every phase and detailed Stories only for the flag groundwork and Phase 1. This epic stays at epic level until its phase is taken up.
- Decision: 2026-12-29 — by the phase order of the steward Dream, this epic waits on steward Epic 241. Its Stories carry the matching needs lines when they are cut.

Planned scope, to be cut into Stories when the epic is refined:

- The roadmap is rendered at the Pages build and on demand (A2, B4).
- The Pages build runs post-merge except for docs-site/** changes.
- Dossier statuses and deck facts are derived at build time, with content-hash stamps only on exported artifacts (A26, B16).
- Deck refresh runs on a schedule, and the deck test drops retired-cap.
- A docs-site build skips npm ci when the install matches the lockfile (D8).
- Herald's live-tree tests read the new formats (C7).
