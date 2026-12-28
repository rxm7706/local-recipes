---
id: 5
type: story
title: "The Makefile builds each wave and verifies the tree"
parent: epic-pyforge-governed-analytics-lock-the-supply-chain
covers: [GOVANL-CAP-1, GOVANL-REQ-8, GOVANL-REQ-83]
invariants: [INV-3, INV-8, INV-9]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md]
after: [2, 3, 4, 6]
surface: ["src/domains/pyforge-governed-analytics/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# The Makefile builds each wave and verifies the tree

## Description

The root Makefile has one target per wave image and `make verify`, which runs the boundary check, the floors check, the render and lint, and, after Story 226.6, the licence rule, the vulnerability scan and the static scan, naming the first that fails.

## Requirements

- GOVANL-REQ-8 (FR-106): The Makefile shall offer one target per wave image and make verify for boundary, lint and render checks. ← GOVANL-CAP-1
- GOVANL-REQ-83 (FR-181): make verify shall run a dependency licence rule, a vulnerability scan and a static scan. ← GOVANL-CAP-1

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml acceptance -- --target ci -m "story_226_5"` exits 0: SUP-12 (One Makefile target builds each wave image); SUP-13 (make verify names the first check that fails); SUP-19 (make verify runs the licence rule, the vulnerability scan and the static scan); `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml verify` and `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml test` exit 0.

## Acceptance criteria

Each criterion is a scenario of the feature file named, tagged `@story_226_5`; its id leads its name in the run report. Story 227.1 scaffolds the files into `src/domains/pyforge-governed-analytics/tests/acceptance/features/`, where an unimplemented step runs red.

### SUP-12 — One Makefile target builds each wave image

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/supply_chain.feature` · `@story_226_5 @P1 @integration @ci_only`

- **Given** the root Makefile
- **When** `make images WAVE=1A` runs
- **Then** each image of wave 1A is built from its lock

### SUP-13 — make verify names the first check that fails

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/supply_chain.feature` · `@story_226_5 @P1 @contract @negative @ci_only`

- **Given** a tree with one estate host outside the overlay
- **When** `make verify` runs
- **Then** it exits non-zero
- **And** it names the boundary check and the file

### SUP-19 — make verify runs the licence rule, the vulnerability scan and the static scan

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/supply_chain.feature` · `@story_226_5 @P1 @contract @ci_only`

- **Given** Story 226.6 has landed the three scans
- **When** `make verify` runs
- **Then** it runs the licence rule, the vulnerability scan and the static scan
- **And** a failing scan fails verify and is named

## Feature Flag Pre-Build Gate

Filled before any code of this Story. The estate's flagd tree is out of scope (`flag-exempt: standalone-product`); this gate governs the product's own runtime switches (PRD, Runtime flags; INV-7).

| Field | Value |
| --- | --- |
| Flag key | none |
| Exemption | Build-time: this Story adds no runtime code path; nothing to switch. Its checks run in CI on every PR. |
| Production default | not applicable |
| Legacy (OFF) path | not applicable |
| Cleanup criteria | not applicable |
| Tests | `-m "story_226_5"`, one state |

## Dual-state TEA spec

| Item | Value |
| --- | --- |
| States | one; build-time, no runtime path to switch |
| Levels | integration: SUP-12; contract: SUP-13, SUP-19 |
| Priorities | P1: 3 |
| Targets | `ci` in CI |
| Identities | none (no sign-in) |
| Features | `supply_chain.feature` |
| Playwright | none |
| Risk | medium; see the test design's risk register |

## Verification commands

```bash
RUN="pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml"
$RUN verify
$RUN test
$RUN acceptance -- --target ci -m "story_226_5"
```

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-governed-analytics-lock-the-supply-chain/epic-pyforge-governed-analytics-lock-the-supply-chain.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, `pyforge-governed-analytics:AD-7`, `pyforge-governed-analytics:AD-16`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md

## Notes

- This Story waits on 226.2, 226.3, 226.4 and 226.6, and on the operator’s approval of its wording. `make verify` runs the scans Story 226.6 lands.
