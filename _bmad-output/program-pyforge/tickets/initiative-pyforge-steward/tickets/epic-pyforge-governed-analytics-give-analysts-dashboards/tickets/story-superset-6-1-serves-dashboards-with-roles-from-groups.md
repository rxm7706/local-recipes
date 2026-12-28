---
id: 1
type: story
title: "Superset 6.1 serves dashboards with roles from groups"
parent: epic-pyforge-governed-analytics-give-analysts-dashboards
covers: [GOVANL-CAP-11, GOVANL-REQ-61, GOVANL-REQ-62, GOVANL-REQ-63]
invariants: [INV-10, INV-11]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md]
after: ['226.3', '229.1']
surface: ["src/domains/pyforge-governed-analytics/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# Superset 6.1 serves dashboards with roles from groups

## Description

The ga-superset image installs from the local recipe `superset` 6.1.0, or from the hybrid lock if that recipe is withdrawn; Superset signs users in through the IdP with authlib, maps roles from groups, caches in Redis `/2`, and refuses a default secret key.

## Requirements

- GOVANL-REQ-61 (FR-159): Superset 6.1 shall install from the local recipe superset 6.1.0, or from the hybrid lock if that recipe is withdrawn. ← GOVANL-CAP-11
- GOVANL-REQ-62 (FR-160): Superset shall sign users in through the IdP and map roles from groups. ← GOVANL-CAP-11
- GOVANL-REQ-63 (FR-161): IF SUPERSET_SECRET_KEY is unset or the default, THEN Superset shall refuse to start. ← GOVANL-CAP-11

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml acceptance -- --target ci -m "story_236_1"` exits 0: SST-01 (An analyst signs in and gets her role from groups); SST-02 (A dashboard loads faster from cache); SST-03 (Superset refuses a default secret key); SST-04 (A user without the analysts group is refused); SST-05 (The image installs Superset from the local recipe, or from the hybrid lock if withdrawn); `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml verify` and `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml test` exit 0.

## Acceptance criteria

Each criterion is a scenario of the feature file named, tagged `@story_236_1`; its id leads its name in the run report. Story 227.1 scaffolds the files into `src/domains/pyforge-governed-analytics/tests/acceptance/features/`, where an unimplemented step runs red.

### SST-01 — An analyst signs in and gets her role from groups

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/superset_dashboard.feature` · `@story_236_1 @P0 @e2e`

- **Given** user ga-bi in group ga-bi
- **When** ga-bi signs in to Superset
- **Then** the dashboard list is shown
- **And** her role is the one mapped from ga-bi

### SST-02 — A dashboard loads faster from cache

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/superset_dashboard.feature` · `@story_236_1 @P1 @perf @estate_only`

- **Given** a dashboard on a sample dataset
- **When** ga-bi opens it twice
- **Then** the second load reads from the Redis cache

### SST-03 — Superset refuses a default secret key

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/superset_dashboard.feature` · `@story_236_1 @P0 @security @negative`

- **Given** SUPERSET_SECRET_KEY unset
- **When** the Superset pod starts
- **Then** it exits with a message naming the key

### SST-04 — A user without the analysts group is refused

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/superset_dashboard.feature` · `@story_236_1 @P1 @security @negative`

- **Given** user ga-none
- **When** ga-none signs in to Superset
- **Then** access is refused

### SST-05 — The image installs Superset from the local recipe, or from the hybrid lock if withdrawn

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/superset_dashboard.feature` · `@story_236_1 @P1 @contract @ci_only`

- **Given** the ga-superset image
- **When** its manifest is read
- **Then** superset 6.1.0 comes from the local recipe, or apache-superset 6.1.0 from the hybrid lock if that recipe is withdrawn
- **And** pyarrow, pillow and psycopg2 come from conda-forge

## Feature Flag Pre-Build Gate

Filled before any code of this Story. The estate's flagd tree is out of scope (`flag-exempt: standalone-product`); this gate governs the product's own runtime switches (PRD, Runtime flags; INV-7).

| Field | Value |
| --- | --- |
| Flag key | none |
| Exemption | Infrastructure: OFF is the overlay component not applied; the dual state is `oc kustomize` of the reference overlay with and without it. Topology is never a runtime flag (INV-7). |
| Production default | not applicable |
| Legacy (OFF) path | not applicable |
| Cleanup criteria | not applicable |
| Tests | `-m "story_236_1"`, one state |

## Dual-state TEA spec

| Item | Value |
| --- | --- |
| ON state | the overlay component applied |
| OFF state | the component not applied; `oc kustomize` of the reference overlay renders and admits without it |
| Levels | contract: SST-05; e2e: SST-01; perf: SST-02; security: SST-03, SST-04 |
| Priorities | P0: 2; P1: 3 |
| Targets | `ci` in CI; `deployed` after a deploy (G5) |
| Identities | `ga-bi`, `ga-none`, `ga-superset` |
| Features | `superset_dashboard.feature` |
| Playwright | `superset_dashboard.spec.md` |
| Risk | medium; see the test design's risk register |

## Verification commands

```bash
RUN="pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml"
$RUN verify
$RUN test
$RUN acceptance -- --target ci -m "story_236_1"
# after a deploy to the estate (G5)
$RUN acceptance -- --target deployed --base-url https://app.<domain> -m "story_236_1 and not mutating"
```

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-governed-analytics-give-analysts-dashboards/epic-pyforge-governed-analytics-give-analysts-dashboards.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, `pyforge-governed-analytics:AD-8`, `pyforge-governed-analytics:AD-2`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md

## Notes

- This Story waits on 226.3 and 229.1, and on the operator’s approval of its wording. Install source is the local `superset` 6.1.0 recipe (pyforge-governed-analytics:AD-8); the hybrid lock is the fallback.
