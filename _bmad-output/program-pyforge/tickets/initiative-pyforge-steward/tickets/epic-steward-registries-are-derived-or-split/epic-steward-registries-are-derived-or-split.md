---
type: epic
title: "Steward's shared registries are derived or split (STEWRD-CAP-220)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-220]
sources: [docs/dreams/pyforge-steward.md]
companions: []
after: []
risk: high
refined: false
updated: 2026-12-29
---

# Steward's shared registries are derived or split (STEWRD-CAP-220)

## Description

Minted 2026-12-29 from the station Dream's entry of that date, "Planning and building run in parallel without constant merge conflicts". Phase 3 of the parallel-work effort. The capability id map, the capability ledger, the oracle map, the pixi-derived pages and the CI configuration are each one shared file that unrelated branches rewrite.

## Outcome

Two branches that change unrelated capabilities, tests or CI jobs touch different registry files.

## Done when

- Finishing a Story needs no id-map edit.
- Two capability mints touch different ledger files.
- A pixi task edit changes only pixi.toml.

## Boundaries

- Non-goal: Splitting skills-lock.json or the durations files, which go through marshal's sync command.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, STEWRD-CAP-220
- dream — docs/dreams/pyforge-steward.md, 2026-12-29
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md, STEWRD-CAP-220

## Notes

- Decision: 2026-12-29 — STEWRD-CAP-220 declares the permanent flag `pyforge.steward.derived_registries`.
- Decision: 2026-12-29 — the operator asked for epics for every phase and detailed Stories only for the flag groundwork and Phase 1. This epic stays at epic level until its phase is taken up.
- Decision: 2026-12-29 — this epic waits on Epic 241 for the CI merge gate and the summary jobs.

Planned scope, to be cut into Stories when the epic is refined:

- The capability id map is derived from the initiative tickets, and hand-decided fields are stored per capability (A10, B12).
- Capability-ledger decisions are stored one file per capability, without the updated and source_sha header; derived rows are written post-merge by Epic 247 (A11, B11).
- The oracle map is derived from test metadata, and contracts are split per capability (A17).
- Pixi-derived pages and the env matrix are rendered on demand; pixi.lock and environment.yaml stay tracked (A22, B15).
- The CI surface registry and the preflight budgets are split per workflow or station (A27).
- Steward's live-tree tests read the new record formats (C7).
