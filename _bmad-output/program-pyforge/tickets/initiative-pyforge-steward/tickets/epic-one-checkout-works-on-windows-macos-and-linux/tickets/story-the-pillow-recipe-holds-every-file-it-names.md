---
id: 3
type: story
title: "the pillow recipe holds every file it names"
parent: epic-one-checkout-works-on-windows-macos-and-linux
covers: [STEWRD-CAP-217, STEWRD-REQ-90]
after: [1]
refined: false
hitl: false
risk: low
flag-exempt: recipe-build
surface: ["recipes/pillow/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md"]
---

# the pillow recipe holds every file it names

## Description

`recipes/pillow/recipe.yaml` (13.0.0) names files its folder lacks. They come from the current conda-forge feedstock and not from the removed 12.3.0 folder. The work uses the `conda-forge-expert` skill.

## Requirements

- **STEWRD-REQ-90 — files:** `recipes/pillow` shall hold each patch, build script and test image that its `recipe.yaml` names.
- **STEWRD-REQ-90 — source:** The result file shall name the feedstock commit that the files come from.
- **STEWRD-REQ-90 — validates:** `recipes/pillow/recipe.yaml` shall pass the recipe validation of the `conda-forge-expert` skill.
- **STEWRD-REQ-90 — build:** The result file shall record the outcome of one local linux-64 build.

## Invariants & Boundaries

- Non-goal: a pull request to the feedstock or to staged-recipes.
- A red local build is recorded with its cause; it does not hold the Story, because the recipe reads `cfe-local-build-status: failed` today.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| files | every path `recipe.yaml` names | exists in the folder | a script in the Story's proof, red before the files arrive |
| validates | `validate_recipe` on the folder | no error | the skill's validator |
| build | a local linux-64 build | outcome recorded | the build log |

Verify: no path that `recipes/pillow/recipe.yaml` names is missing; the recipe validates

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-one-checkout-works-on-windows-macos-and-linux/epic-one-checkout-works-on-windows-macos-and-linux.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md, STEWRD-CAP-217
- dream — docs/dreams/pyforge-steward.md, 2026-12-26
