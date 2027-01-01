---
type: epic
title: "Herald renders derived pages at build time (HERALD-CAP-69)"
parent: initiative-pyforge-herald
covers: [HERALD-CAP-69]
sources: [docs/dreams/pyforge-herald.md, docs/dreams/pyforge-steward.md]
companions: []
after: []
risk: medium
refined: true
surface: ["src/shared/packages/pyforge-herald/**", "scripts/docs_roadmap.py", "scripts/deck_facts.py", "docs-site/**", "docs/reference/roadmap.md", ".github/workflows/pages.yml", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/test-architecture.md"]
updated: 2026-12-30
---

# Herald renders derived pages at build time (HERALD-CAP-69)

## Description

Minted 2026-12-29 from the station Dream's entry of that date, "Herald renders the roadmap, dossier and deck facts when it builds". Phase 2 and 3 of the parallel-work effort. Every Story status change regenerates the tracked roadmap, and dossier statuses and deck facts are kept by hand or by stamps.

## Outcome

A reader sees the current roadmap, dossier and deck facts, and no branch commits them.

## Requirements

- HERALD-CAP-69: Herald shall render the roadmap, dossier statuses and deck facts at build time, so no branch commits them.

## Story Coverage Matrix

| Story | Slice | Requirements covered |
| --- | --- | --- |
| 77.1 | a status change commits no generated page | HERALD-CAP-69 |
| 77.2 | dossier facts and live tests follow the derived pages | HERALD-CAP-69 |
| 77.3 | deck facts are derived once per test run | HERALD-CAP-69 |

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
- Decision: 2026-12-30 — this epic is pulled forward and no longer waits on steward Epic 241. Generated pages stop being committed on status changes. Stories 77.1 and 77.2 do not wait on doctor Story 96.4. Epic 245 later puts the roadmap render behind the gate switch.
- Decision: 2026-12-30 — Stories 77.1 and 77.2 are minted for Wave 1.

Stories:

- The roadmap is rendered at the Pages build and on demand (A2, B4).
- The Pages build runs on push to main except for docs-site/** changes, which run on the pull request.
- Dossier statuses and deck facts are derived at build time, with content-hash stamps only on exported artifacts (A26, B16).
- Deck refresh runs on a schedule, and the deck test drops retired-cap.
- A docs-site build skips npm ci when the install matches the lockfile (D8).
- Herald's live-tree tests read the new formats (C7).
