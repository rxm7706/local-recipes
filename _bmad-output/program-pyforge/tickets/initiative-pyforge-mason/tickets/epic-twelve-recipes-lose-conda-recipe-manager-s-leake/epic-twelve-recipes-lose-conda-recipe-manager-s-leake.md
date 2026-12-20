---
type: epic
title: "Twelve recipes lose conda-recipe-manager's leaked sentinel key, and CFE's validation refuses the next one (spec-pyforge-mason CAP-32)"
parent: initiative-pyforge-mason
covers: [MASON-CAP-32, MASON-REQ-54]
sources: []
companions: []
after: []
status: in-progress
risk: low
---

# Twelve recipes lose conda-recipe-manager's leaked sentinel key, and CFE's validation refuses the next one (spec-pyforge-mason MASON-CAP-32)

## Description

Minted 2026-09-28 (night) from the station Dream's entry of the same name and the operator's ruling of that night.
12 `recipes/*/recipe.yaml` files carry a YAML mapping key written as `<conda_recipe_manager.types.SentinelType object at
0x…>`, leaked by the 2026-08-16 bulk v0→v1 conversion (`20b2f459fa`) wherever a `meta.yaml` construct had no
translation. All 12 fail rattler-build's parse, and CFE's `validate_recipe` passes six of them. The two stories are
independent. Stories 22.3 and 22.4 were split from 22.1 on 2026-10-09 by two operator rulings: `ctng-compilers` waits on
rattler-build's output-graph render, `vc` on a named track feature, and 22.1 lands the other ten. **HARD boundaries:**
- Each recipe judgement goes through `conda-forge-expert` (Rule 1).
- `meta.yaml` stays beside each recipe: the feedstocks are still v0 (the local-mirror rule).
- A green render, validate and lint, and a local build where it is cheap, end Story 22.1. No feedstock, staged-recipes
  or upstream PR is opened without an explicit ask.
- Each story closes with its own `retro(cfe):` commit carrying a CFE `CHANGELOG.md` semver entry (Rule 2). Story 22.2's
  code lands in that commit, as Story 16.3's did.
- No story touches `src/shared/packages/pyforge-mason/`, `pixi.toml` or `pixi.lock`.
- 22.1 is `flag-exempt: recipe-build`; 22.2 is `flag-exempt: detector-or-gate` (`spec-feature-flag-governance` FTFLAG-CAP-1, Q2).

## Outcome

Minted 2026-09-28 (night) from the station Dream's entry of the same name and the operator's ruling of that night.

## Requirements

- MASON-CAP-32: Twelve recipes shall lose conda-recipe-manager's leaked sentinel key, and CFE's validation refuses the next one.
- MASON-REQ-54 (FR-54): CFE's validation shall refuse a `recipe.yaml` carrying a converter's leaked Python object, keeping the recipe corpus free of one. ← MASON-CAP-32

## Done when

- Every story of this epic is done and requirements MASON-CAP-32 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md, section Requirements

## Notes

- Converted from v6 `## Epic 22` (ledger key `epic-22`: in-progress).
