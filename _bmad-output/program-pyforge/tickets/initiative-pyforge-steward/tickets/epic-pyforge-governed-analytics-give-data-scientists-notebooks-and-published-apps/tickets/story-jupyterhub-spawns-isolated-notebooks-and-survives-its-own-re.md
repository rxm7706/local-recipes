---
id: 1
type: story
title: "JupyterHub spawns isolated notebooks and survives its own restart"
parent: epic-pyforge-governed-analytics-give-data-scientists-notebooks-and-published-apps
covers: [GOVANL-CAP-8, GOVANL-REQ-41, GOVANL-REQ-42, GOVANL-REQ-43]
invariants: [INV-1, INV-5, INV-10]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md]
after: ['229.1', '227.5']
surface: ["src/domains/pyforge-governed-analytics/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# JupyterHub spawns isolated notebooks and survives its own restart

## Description

JupyterHub 6.3 with GenericOAuthenticator (groups, never unverified email), KubeSpawner into platform-compute as workload-runner, and CHP as its own Deployment.

## Requirements

- GOVANL-REQ-41 (FR-139): JupyterHub shall sign users in with GenericOAuthenticator, admit by group, and never take email as identity without email_verified. ← GOVANL-CAP-8
- GOVANL-REQ-42 (FR-140): A hub restart shall leave running notebooks reachable through the split CHP. ← GOVANL-CAP-8
- GOVANL-REQ-43 (FR-141): Spawned pods shall run in platform-compute as workload-runner and fail to reach the Kubernetes API. ← GOVANL-CAP-8

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml acceptance -- --target ci -m "story_233_1"` exits 0: HUB-01 (A data scientist gets a running kernel in five minutes); HUB-02 (A notebook pod cannot reach the Kubernetes API); HUB-03 (A hub restart keeps the session); HUB-04 (An unverified email is never the identity); HUB-05 (A user in no allowed group cannot start a server); `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml verify` and `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml test` exit 0.

## Acceptance criteria

Each criterion is a scenario of the feature file named, tagged `@story_233_1`; its id leads its name in the run report. Story 227.1 scaffolds the files into `src/domains/pyforge-governed-analytics/tests/acceptance/features/`, where an unimplemented step runs red.

### HUB-01 — A data scientist gets a running kernel in five minutes

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/jupyterhub_spawn.feature` · `@story_233_1 @P0 @e2e @estate_only`

- **Given** ga-ds and a warm node
- **When** ga-ds signs in to JupyterHub and starts a server
- **Then** JupyterLab opens with a running kernel
- **And** the time from sign-in is recorded and is at most 300 seconds at P95

### HUB-02 — A notebook pod cannot reach the Kubernetes API

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/jupyterhub_spawn.feature` · `@story_233_1 @P0 @security @estate_only`

- **Given** ga-ds's running server
- **When** a cell calls the Kubernetes API
- **Then** the pod runs in platform-compute as workload-runner
- **And** the call fails

### HUB-03 — A hub restart keeps the session

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/jupyterhub_spawn.feature` · `@story_233_1 @P0 @chaos`

- **Given** ga-ds's running server with an open notebook
- **When** the hub pod is deleted
- **Then** the notebook keeps executing cells through the proxy

### HUB-04 — An unverified email is never the identity

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/jupyterhub_spawn.feature` · `@story_233_1 @P1 @security @negative @estate_only`

- **Given** a token whose email matches another user and email_verified is false
- **When** the user signs in
- **Then** the hub names the user by the subject claim

### HUB-05 — A user in no allowed group cannot start a server

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/jupyterhub_spawn.feature` · `@story_233_1 @P1 @security @negative`

- **Given** user ga-none
- **When** ga-none signs in to JupyterHub
- **Then** the hub refuses with a page naming the group

## Feature Flag Pre-Build Gate

Filled before any code of this Story. The estate's flagd tree is out of scope (`flag-exempt: standalone-product`); this gate governs the product's own runtime switches (PRD, Runtime flags; INV-7).

| Field | Value |
| --- | --- |
| Flag key | none |
| Exemption | Infrastructure: OFF is the overlay component not applied; the dual state is `oc kustomize` of the reference overlay with and without it. Topology is never a runtime flag (INV-7). |
| Production default | not applicable |
| Legacy (OFF) path | not applicable |
| Cleanup criteria | not applicable |
| Tests | `-m "story_233_1"`, one state |

## Dual-state TEA spec

| Item | Value |
| --- | --- |
| ON state | the overlay component applied |
| OFF state | the component not applied; `oc kustomize` of the reference overlay renders and admits without it |
| Levels | e2e: HUB-01; security: HUB-02, HUB-04, HUB-05; chaos: HUB-03 |
| Priorities | P0: 3; P1: 2 |
| Targets | `ci` in CI; `deployed` after a deploy (G5) |
| Identities | `ga-ds`, `ga-none` |
| Features | `jupyterhub_spawn.feature` |
| Playwright | `jupyterhub_spawn.spec.md` |
| Risk | high; see the test design's risk register |

## Verification commands

```bash
RUN="pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml"
$RUN verify
$RUN test
$RUN acceptance -- --target ci -m "story_233_1"
# after a deploy to the estate (G5)
$RUN acceptance -- --target deployed --base-url https://app.<domain> -m "story_233_1 and not mutating"
```

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-governed-analytics-give-data-scientists-notebooks-and-published-apps/epic-pyforge-governed-analytics-give-data-scientists-notebooks-and-published-apps.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, `pyforge-governed-analytics:AD-2`, `pyforge-governed-analytics:AD-4`, `pyforge-governed-analytics:AD-9`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
