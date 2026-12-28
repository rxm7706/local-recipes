---
id: 1
type: story
title: "The gateway admits browsers and API clients by group"
parent: epic-pyforge-governed-analytics-gate-the-routes-and-catalogue-environments
covers: [GOVANL-CAP-4, GOVANL-REQ-23, GOVANL-REQ-24, GOVANL-REQ-25]
invariants: [INV-1, INV-10]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md]
after: ['227.2', '227.5']
surface: ["src/domains/pyforge-governed-analytics/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# The gateway admits browsers and API clients by group

## Description

oauth2-proxy 7.15 fronts gated routes: browsers go to the IdP and are admitted by `--allowed-group`; API calls pass with a bearer JWT (`--skip-jwt-bearer-tokens`); a missing group claim is denied.

## Requirements

- GOVANL-REQ-23 (FR-121): WHEN an unauthenticated browser opens a gated route, the gateway shall redirect it to the IdP and admit it only in an allowed group. ← GOVANL-CAP-4
- GOVANL-REQ-24 (FR-122): The gateway shall admit an API call with a valid bearer JWT from the IdP. ← GOVANL-CAP-4
- GOVANL-REQ-25 (FR-123): IF the groups claim is missing or maps to no allowed group, THEN the gateway shall deny with 403. ← GOVANL-CAP-4

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml acceptance -- --target ci -m "story_229_1"` exits 0: GW-01 (A browser in an allowed group passes the gateway); GW-02 (An API client with a bearer token passes); GW-03 (A user in no allowed group is denied); GW-04 (An expired bearer token is refused); `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml verify` and `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml test` exit 0.

## Acceptance criteria

Each criterion is a scenario of the feature file named, tagged `@story_229_1`; its id leads its name in the run report. Story 227.1 scaffolds the files into `src/domains/pyforge-governed-analytics/tests/acceptance/features/`, where an unimplemented step runs red.

### GW-01 — A browser in an allowed group passes the gateway

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/gateway.feature` · `@story_229_1 @P0 @e2e @estate_only`

- **Given** user ga-ds in an allowed group
- **When** ga-ds opens the nebi route
- **Then** the browser goes to the IdP and back
- **And** the nebi page loads

### GW-02 — An API client with a bearer token passes

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/gateway.feature` · `@story_229_1 @P0 @integration @estate_only`

- **Given** a valid access token for ga-ds
- **When** a client calls the nebi API with it as a bearer token
- **Then** the call returns 200

### GW-03 — A user in no allowed group is denied

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/gateway.feature` · `@story_229_1 @P0 @security @negative @estate_only`

- **Given** user ga-none
- **When** ga-none opens the nebi route
- **Then** the gateway answers 403

### GW-04 — An expired bearer token is refused

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/gateway.feature` · `@story_229_1 @P1 @security @negative @estate_only`

- **Given** an expired access token
- **When** a client calls the nebi API with it
- **Then** the call returns 401

## Feature Flag Pre-Build Gate

Filled before any code of this Story. The estate's flagd tree is out of scope (`flag-exempt: standalone-product`); this gate governs the product's own runtime switches (PRD, Runtime flags; INV-7).

| Field | Value |
| --- | --- |
| Flag key | none |
| Exemption | Infrastructure: OFF is the overlay component not applied; the dual state is `oc kustomize` of the reference overlay with and without it. Topology is never a runtime flag (INV-7). |
| Production default | not applicable |
| Legacy (OFF) path | not applicable |
| Cleanup criteria | not applicable |
| Tests | `-m "story_229_1"`, one state |

## Dual-state TEA spec

| Item | Value |
| --- | --- |
| ON state | the overlay component applied |
| OFF state | the component not applied; `oc kustomize` of the reference overlay renders and admits without it |
| Levels | integration: GW-02; e2e: GW-01; security: GW-03, GW-04 |
| Priorities | P0: 3; P1: 1 |
| Targets | `ci` in CI; `deployed` after a deploy (G5) |
| Identities | `ga-ds`, `ga-none` |
| Features | `gateway.feature` |
| Playwright | `gateway.spec.md` |
| Risk | high; see the test design's risk register |

## Verification commands

```bash
RUN="pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml"
$RUN verify
$RUN test
$RUN acceptance -- --target ci -m "story_229_1"
# after a deploy to the estate (G5)
$RUN acceptance -- --target deployed --base-url https://app.<domain> -m "story_229_1 and not mutating"
```

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-governed-analytics-gate-the-routes-and-catalogue-environments/epic-pyforge-governed-analytics-gate-the-routes-and-catalogue-environments.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, `pyforge-governed-analytics:AD-2`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
