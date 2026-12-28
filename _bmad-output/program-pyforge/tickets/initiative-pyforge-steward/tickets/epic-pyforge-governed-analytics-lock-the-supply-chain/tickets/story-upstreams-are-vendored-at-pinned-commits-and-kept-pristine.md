---
id: 4
type: story
title: "Upstreams are vendored at pinned commits and kept pristine"
parent: epic-pyforge-governed-analytics-lock-the-supply-chain
covers: [GOVANL-CAP-1, GOVANL-REQ-6, GOVANL-REQ-7]
invariants: [INV-3, INV-8, INV-9]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md]
after: [1]
surface: ["src/domains/pyforge-governed-analytics/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# Upstreams are vendored at pinned commits and kept pristine

## Description

`UPSTREAM.lock.yaml` pins each vendored upstream; `scripts/bootstrap-vendor.sh` vendors them by git subtree; `scripts/sync-upstream.sh` moves a pin and `--verify` refuses a direct edit under `src/`.

## Requirements

- GOVANL-REQ-6 (FR-104): WHEN bootstrap-vendor.sh runs, each upstream in UPSTREAM.lock.yaml shall vendor at its pinned commit. ← GOVANL-CAP-1
- GOVANL-REQ-7 (FR-105): sync-upstream.sh --verify shall fail on any direct edit under src/. ← GOVANL-CAP-1

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml acceptance -- --target ci -m "story_226_4"` exits 0: SUP-09 (Vendoring takes each upstream at its pinned commit); SUP-10 (A direct edit under src/ is refused); SUP-11 (Syncing an upstream moves its pin in one commit); `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml verify` and `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml test` exit 0.

## Acceptance criteria

Each criterion is a scenario of the feature file named, tagged `@story_226_4`; its id leads its name in the run report. Story 227.1 scaffolds the files into `src/domains/pyforge-governed-analytics/tests/acceptance/features/`, where an unimplemented step runs red.

### SUP-09 — Vendoring takes each upstream at its pinned commit

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/supply_chain.feature` · `@story_226_4 @P1 @integration @ci_only`

- **Given** UPSTREAM.lock.yaml with a repository, a ref and a commit for each upstream
- **When** scripts/bootstrap-vendor.sh runs on an empty src/
- **Then** each src/<name> is at its pinned commit

### SUP-10 — A direct edit under src/ is refused

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/supply_chain.feature` · `@story_226_4 @P0 @contract @negative @ci_only`

- **Given** a vendored tree with one changed line under src/nebi
- **When** `scripts/sync-upstream.sh --verify` runs
- **Then** it exits non-zero
- **And** it names the changed file

### SUP-11 — Syncing an upstream moves its pin in one commit

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/supply_chain.feature` · `@story_226_4 @P2 @integration @ci_only`

- **Given** a vendored upstream and a newer ref
- **When** `scripts/sync-upstream.sh <key> <ref>` runs
- **Then** src/<key> and its UPSTREAM.lock.yaml entry change together

## Feature Flag Pre-Build Gate

Filled before any code of this Story. The estate's flagd tree is out of scope (`flag-exempt: standalone-product`); this gate governs the product's own runtime switches (PRD, Runtime flags; INV-7).

| Field | Value |
| --- | --- |
| Flag key | none |
| Exemption | Build-time: this Story adds no runtime code path; nothing to switch. Its checks run in CI on every PR. |
| Production default | not applicable |
| Legacy (OFF) path | not applicable |
| Cleanup criteria | not applicable |
| Tests | `-m "story_226_4"`, one state |

## Dual-state TEA spec

| Item | Value |
| --- | --- |
| States | one; build-time, no runtime path to switch |
| Levels | integration: SUP-09, SUP-11; contract: SUP-10 |
| Priorities | P0: 1; P1: 1; P2: 1 |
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
$RUN acceptance -- --target ci -m "story_226_4"
```

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-governed-analytics-lock-the-supply-chain/epic-pyforge-governed-analytics-lock-the-supply-chain.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, `pyforge-governed-analytics:AD-23`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
