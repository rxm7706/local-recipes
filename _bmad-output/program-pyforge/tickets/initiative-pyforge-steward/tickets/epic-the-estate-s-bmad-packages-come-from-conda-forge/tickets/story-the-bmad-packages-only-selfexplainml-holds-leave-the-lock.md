---
id: 2
type: story
title: "the bmad packages only SelfExplainML holds leave the lock"
parent: epic-the-estate-s-bmad-packages-come-from-conda-forge
covers: [STEWRD-CAP-214, STEWRD-REQ-82]
after: []
refined: false
hitl: false
risk: medium
flag-exempt: no-new-user-surface   # packages, their installers and one pixi task leave; none is added
---

# the bmad packages only SelfExplainML holds leave the lock

## Description

TEA's command-line package, `bmad-manticore`, `bmad-suite` and the seven deprecated members leave every dependency table, and the environment `bmad-suite-full` leaves with its feature. The `tea-test-review` lens runs the skill `bmad-tea-test-review` itself, and the pixi task of that name is removed; the provisioning backends that call the removed packages' installers are retired. The roster and every recipe stay.

## Requirements

Verify: a test that reads `pixi.lock` fails while a `bmad-*` or `mybmad-*` record comes from a channel other than conda-forge and passes after; `pixi lock --check` exits 0 with the pinned pixi; `bmad-estate-check` exits 0 on the regenerated estate page; `steward provision --list-modules` exits 0; the lens file names no command the lock no longer carries

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-estate-s-bmad-packages-come-from-conda-forge/epic-the-estate-s-bmad-packages-come-from-conda-forge.md
