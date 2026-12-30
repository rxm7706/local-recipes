---
type: epic
title: "Steward's shared registries are derived or split (STEWRD-CAP-220)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-220]
sources: [docs/dreams/pyforge-steward.md]
companions: []
after: []
risk: high
refined: true
surface: ["src/shared/packages/pyforge-steward/**", "scripts/bmad_v7_fold.py", "docs/foundry/**", "docs/governance/**", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/test-architecture.md", "_bmad-output/program-pyforge/tickets/**/initiative-*.md", "pixi.toml", "pixi.lock", "environment.yaml", "docs/how-to/pixi-tasks.md", "docs/reference/environments.md", "docs/dreams/pyforge-unifying-strategy.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md"]
updated: 2026-12-30
---

# Steward's shared registries are derived or split (STEWRD-CAP-220)

## Description

Minted 2026-12-29 from the station Dream's entry of that date, "Planning and building run in parallel without constant merge conflicts". Phase 3 of the parallel-work effort. The capability id map, the capability ledger, the oracle map, the pixi-derived pages and the CI configuration are each one shared file that unrelated branches rewrite.

## Outcome

Two branches that change unrelated capabilities, tests or CI jobs touch different registry files.

## Requirements

- STEWRD-CAP-220: Steward shall derive or split each shared registry that unrelated branches rewrite.

## Story Coverage Matrix

| Story | Slice | Requirements covered |
| --- | --- | --- |
| 243.1 | the capability id map and ledger stop being one shared rewrite | STEWRD-CAP-220 |
| 243.2 | oracle, pixi pages and CI config stop being one shared rewrite | STEWRD-CAP-220 |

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
- Decision: 2026-12-30 — this epic is pulled forward and no longer waits on Epic 241. Shared registries stop being committed on status changes.
- Decision: 2026-12-30 — Stories 243.1 and 243.2 are minted for Wave 1.

Stories:

- The capability id map is derived from the initiative tickets, and hand-decided fields are stored per capability (A10, B12).
- Capability-ledger decisions are stored one file per capability, without the updated and source_sha header; derived rows stay on the landing path (A11, B11).
- The oracle map is derived from test metadata, and contracts are split per capability (A17).
- Pixi-derived pages and the env matrix are rendered on demand; pixi.lock and environment.yaml stay tracked (A22, B15).
- The CI surface registry and the preflight budgets are split per workflow or station (A27).
- Steward's live-tree tests read the new record formats (C7).
