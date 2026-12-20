---
type: epic
title: "The shared surfaces carry what every station's cutover-readiness work needs (spec-pyforge-steward CAP-153, CAP-175; spec-pyforge-unifying-strategy CAP-4, CAP-14, CAP-16)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-153, STEWRD-CAP-175]
sources: []
companions: []
after: []
status: done
risk: low
---

# The shared surfaces carry what every station's cutover-readiness work needs (spec-pyforge-steward STEWRD-CAP-153, STEWRD-CAP-175; spec-pyforge-unifying-strategy UNIFY-CAP-4, UNIFY-CAP-14, UNIFY-CAP-16)

## Description

Minted 2026-11-10 with Epics 122 and 123. Steward owns `pixi.toml`, `pixi.lock`, `environment.yaml`, the station-tests workflow, the CI surfaces registry, the flag tree and the persona directories, so every station's cutover-readiness work asks this Epic for its shared-surface half: two task halves per split suite (STEWRD-CAP-175, Story 124.1) and a live CI job each (Story 124.2), the Python 3.14 floor in the package manifests with one re-lock (STEWRD-CAP-153, Story 124.3), the `pyforge.steward.cutover_ledger_write` registration control-plane's Stories 121.1 and 121.2 declare (fnd:CUTOVR-CAP-9, Story 124.4), and personas that name the MCP tools their station's face serves (`spec-pyforge-unifying-strategy` UNIFY-CAP-16, with STEWRD-CAP-4 and STEWRD-CAP-14 corrected; Story 124.5). The three host-Spec amendments were written to that Spec's memlog at mint; Story 124.5 re-derives it. No FR (fixes, chores and gates under existing capabilities), no AD moves, no product behaviour.

## Outcome

Minted 2026-11-10 with Epics 122 and 123.

## Requirements

- STEWRD-CAP-153: lint and types gate the ten `pyforge-*` packages, locally and on the runners alike
- STEWRD-CAP-175: the preflight and a PR's CI answer within a measured budget, and a station suite runs once, as its package-local and live-tree halves

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-153, STEWRD-CAP-175 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 124` (ledger key `epic-124`: done).
