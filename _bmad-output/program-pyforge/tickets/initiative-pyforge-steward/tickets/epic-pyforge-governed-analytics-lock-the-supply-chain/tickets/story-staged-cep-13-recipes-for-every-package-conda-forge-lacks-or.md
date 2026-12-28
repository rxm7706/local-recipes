---
id: 1
type: story
title: "Staged CEP-13 recipes for every package conda-forge lacks or lags"
parent: epic-pyforge-governed-analytics-lock-the-supply-chain
covers: [GOVANL-CAP-1, GOVANL-REQ-1]
invariants: [INV-3, INV-8, INV-9]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md]
after: []
surface: ["src/domains/pyforge-governed-analytics/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# Staged CEP-13 recipes for every package conda-forge lacks or lags

## Description

Delivered by the companion recipes PR, not by this tree's build: each inventory row whose source is local-new or local-pin gets a CEP-13 recipe at its pin, built for linux-64. Every other Wave 0 Story waits on it.

## Requirements

- GOVANL-REQ-1 (FR-99): WHEN Wave 0 starts, every inventory package conda-forge lacks or holds below its floor shall have a CEP-13 recipe for linux-64. ← GOVANL-CAP-1

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The companion PR `recipes(governed-analytics): conda-forge supply-chain recipes for the 48-package inventory` builds each recipe it adds with `pixi run -e linux build-linux` and its checks exit 0; the inventory's local-new and local-pin rows each have a recipe. Its scenarios pass: SUP-01 (Each companion recipe builds and tests at its pin); SUP-02 (The local channel serves every local package first); SUP-14 (A recipe whose own test fails reaches no channel).

## Acceptance criteria

Each criterion is a scenario of the feature file named, tagged `@story_226_1`; its id leads its name in the run report. Story 227.1 scaffolds the files into `src/domains/pyforge-governed-analytics/tests/acceptance/features/`, where an unimplemented step runs red.

### SUP-01 — Each companion recipe builds and tests at its pin

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/supply_chain.feature` · `@story_226_1 @P0 @contract @ci_only`

- **Given** the inventory rows whose source is local-new or local-pin
- **When** the companion recipes PR builds each recipe for linux-64
- **Then** each build produces one package whose version equals its pin
- **And** each package's own test passes

### SUP-02 — The local channel serves every local package first

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/supply_chain.feature` · `@story_226_1 @P1 @integration @ci_only`

- **Given** the companion packages are indexed into a local channel
- **When** pixi solves every ga image environment
- **Then** each local-pin package resolves from the local channel
- **And** every other package resolves from the conda-forge remote

### SUP-14 — A recipe whose own test fails reaches no channel

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/supply_chain.feature` · `@story_226_1 @P1 @contract @negative @ci_only`

- **Given** a companion recipe whose test command exits non-zero
- **When** the recipe is built
- **Then** the build exits non-zero
- **And** no package of it is indexed into the local channel

## Feature Flag Pre-Build Gate

Filled before any code of this Story. The estate's flagd tree is out of scope (`flag-exempt: standalone-product`); this gate governs the product's own runtime switches (PRD, Runtime flags; INV-7).

| Field | Value |
| --- | --- |
| Flag key | none |
| Exemption | Build-time: this Story adds no runtime code path; nothing to switch. Its checks run in CI on every PR. |
| Production default | not applicable |
| Legacy (OFF) path | not applicable |
| Cleanup criteria | not applicable |
| Tests | `-m "story_226_1"`, one state |

## Dual-state TEA spec

| Item | Value |
| --- | --- |
| States | one; build-time, no runtime path to switch |
| Levels | integration: SUP-02; contract: SUP-01, SUP-14 |
| Priorities | P0: 1; P1: 2 |
| Targets | `ci` in CI |
| Identities | none (no sign-in) |
| Features | `supply_chain.feature` |
| Playwright | none |
| Risk | high; see the test design's risk register |

## Verification commands

```bash
# in the companion recipes PR's worktree, never in this tree
pixi run -e linux build-linux      # builds each recipe the PR adds, for linux-64
gh pr checks <companion PR> --repo rxm7706/local-recipes
```

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-governed-analytics-lock-the-supply-chain/epic-pyforge-governed-analytics-lock-the-supply-chain.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, `pyforge-governed-analytics:AD-7`, `pyforge-governed-analytics:AD-22`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md

## Notes

- Delivered by the companion recipes PR `recipes(governed-analytics): conda-forge supply-chain recipes for the 48-package inventory`, [#61](https://github.com/rxm7706/local-recipes/pull/61) (operator steer 4); this planning PR touches nothing under `recipes/`. PR #61 (draft) builds three local higher-pin recipes and five new ones, plus three supporting recipes, each with exit 0 for `linux-64`; 40 of the 48 consume conda-forge (the package inventory's counts). The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
