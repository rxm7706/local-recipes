---
id: 2
type: story
title: "nebi catalogues team environments behind the gateway"
parent: epic-pyforge-governed-analytics-gate-the-routes-and-catalogue-environments
covers: [GOVANL-CAP-4, GOVANL-REQ-26, GOVANL-REQ-27]
invariants: [INV-1, INV-10]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md]
after: [1, '228.2']
surface: ["src/domains/pyforge-governed-analytics/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# nebi catalogues team environments behind the gateway

## Description

nebi 0.16 serves behind the gateway, locks team environments and publishes bundles to zot; notebooks still spawn from static images when nebi is down.

## Requirements

- GOVANL-REQ-26 (FR-124): nebi shall serve behind the gateway and publish a locked workspace to zot. ← GOVANL-CAP-4
- GOVANL-REQ-27 (FR-125): IF nebi is down, THEN image builds and notebook spawns from static images shall still succeed. ← GOVANL-CAP-4

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml acceptance -- --target ci -m "story_229_2"` exits 0: NEB-01 (A team environment is locked and published); NEB-02 (Spawns from static images work with nebi down); NEB-03 (A non-member cannot see a team environment); `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml verify` and `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml test` exit 0.

## Acceptance criteria

Each criterion is a scenario of the feature file named, tagged `@story_229_2`; its id leads its name in the run report. Story 227.1 scaffolds the files into `src/domains/pyforge-governed-analytics/tests/acceptance/features/`, where an unimplemented step runs red.

### NEB-01 — A team environment is locked and published

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/nebi_catalogue.feature` · `@story_229_2 @P0 @e2e @estate_only`

- **Given** ga-ds is a member of team ds
- **When** ga-ds creates an environment for team ds in nebi
- **Then** the environment has a lock
- **And** its bundle is in zot

### NEB-02 — Spawns from static images work with nebi down

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/nebi_catalogue.feature` · `@story_229_2 @P1 @chaos`

- **Given** nebi scaled to zero
- **When** ga-ds starts a notebook on a static image
- **Then** the notebook starts

### NEB-03 — A non-member cannot see a team environment

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/nebi_catalogue.feature` · `@story_229_2 @P1 @security @negative`

- **Given** an environment of team ds
- **When** ga-bi lists environments in nebi
- **Then** the team ds environment is absent

## Feature Flag Pre-Build Gate

Filled before any code of this Story. The estate's flagd tree is out of scope (`flag-exempt: standalone-product`); this gate governs the product's own runtime switches (PRD, Runtime flags; INV-7).

| Field | Value |
| --- | --- |
| Flag key | none |
| Exemption | Infrastructure: OFF is the overlay component not applied; the dual state is `oc kustomize` of the reference overlay with and without it. Topology is never a runtime flag (INV-7). |
| Production default | not applicable |
| Legacy (OFF) path | not applicable |
| Cleanup criteria | not applicable |
| Tests | `-m "story_229_2"`, one state |

## Dual-state TEA spec

| Item | Value |
| --- | --- |
| ON state | the overlay component applied |
| OFF state | the component not applied; `oc kustomize` of the reference overlay renders and admits without it |
| Levels | e2e: NEB-01; security: NEB-03; chaos: NEB-02 |
| Priorities | P0: 1; P1: 2 |
| Targets | `ci` in CI; `deployed` after a deploy (G5) |
| Identities | `ga-bi`, `ga-ds` |
| Features | `nebi_catalogue.feature` |
| Playwright | `nebi_catalogue.spec.md` |
| Risk | high; see the test design's risk register |

## Verification commands

```bash
RUN="pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml"
$RUN verify
$RUN test
$RUN acceptance -- --target ci -m "story_229_2"
# after a deploy to the estate (G5)
$RUN acceptance -- --target deployed --base-url https://app.<domain> -m "story_229_2 and not mutating"
```

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-governed-analytics-gate-the-routes-and-catalogue-environments/epic-pyforge-governed-analytics-gate-the-routes-and-catalogue-environments.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, `pyforge-governed-analytics:AD-20`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
