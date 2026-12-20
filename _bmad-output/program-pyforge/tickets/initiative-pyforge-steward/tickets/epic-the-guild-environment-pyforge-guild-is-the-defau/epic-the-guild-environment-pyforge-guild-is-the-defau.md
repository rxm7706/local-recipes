---
type: epic
title: "The Guild environment — `pyforge-guild` is the default for every agent (spec-pyforge-steward CAP-5)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-5, STEWRD-CAP-152]
sources: []
companions: []
after: []
status: done
risk: low
---

# The Guild environment — `pyforge-guild` is the default for every agent (spec-pyforge-steward STEWRD-CAP-5)

## Description

Minted 2026-09-16 Dream-append-first from `docs/dreams/pyforge-steward.md` § *2026-09-16 — The
Guild environment* (no new Dream file, no satellite Spec; `spec-one-chain-per-station` CHNSTN-CAP-1).
Operator ruling: `local-recipes` (222 conda deps, 171 tasks, 10 GB) predates the Guild and is the
wrong default for pixi.toml, for Claude/Cursor/Copilot/Gemini and for Cursor Cloud Agents in
RXM-LOCAL-RECIPES. Measured at `41e29805b5`: 48 of its 171 tasks are Guild/planning work whose
scripts import only `pyforge.*`, `yaml`, `tomli`, `pixi_version_registry`; 86 are recipe-factory
(Mason's). **Tasks move, never duplicate** (Spec Constraint STEWRD-CAP-5). `local-recipes` keeps its name
and every task by *including* the new feature. Foundry mode `rebuild`. Do not touch `recipes/`; do
not invoke `conda-forge-expert`. `pixi.toml` changes: regenerate `environment.yaml` in the same PR
and run `pyforge-station-tests` (shared surface, all eight fire in CI).

## Outcome

Minted 2026-09-16 Dream-append-first from `docs/dreams/pyforge-steward.md` § *2026-09-16 — The Guild environment* (no new Dream file, no satellite Spec; `spec-one-chain-per-station` CHNSTN-CAP-1).

## Requirements

- STEWRD-CAP-5: `pyforge-guild`: one minimal environment is the default for every agent and harness
- STEWRD-CAP-152: no station code assumes the `local-recipes` environment at runtime

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-5, STEWRD-CAP-152 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 63` (ledger key `epic-63`: done).
