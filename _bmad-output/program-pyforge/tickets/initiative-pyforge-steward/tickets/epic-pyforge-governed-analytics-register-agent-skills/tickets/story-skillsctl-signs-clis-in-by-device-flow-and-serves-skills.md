---
id: 1
type: story
title: "skillsctl signs CLIs in by device flow and serves skills"
parent: epic-pyforge-governed-analytics-register-agent-skills
covers: [GOVANL-CAP-5, GOVANL-REQ-28, GOVANL-REQ-29, GOVANL-REQ-30]
invariants: [INV-10]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md]
after: ['227.2', '227.5']
surface: ["src/domains/pyforge-governed-analytics/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# skillsctl signs CLIs in by device flow and serves skills

## Description

skillsctl 0.3.1 runs with native OIDC and the device grant on a 1Gi PVC; the pre-apply check names the Keycloak component when the IdP lacks a device endpoint.

## Requirements

- GOVANL-REQ-28 (FR-126): skillsctl shall sign a CLI in by the device grant against the IdP. ← GOVANL-CAP-5
- GOVANL-REQ-29 (FR-127): IF the IdP's discovery document lacks a device endpoint, THEN the pre-apply check shall fail and name the Keycloak overlay. ← GOVANL-CAP-5
- GOVANL-REQ-30 (FR-128): Skills shall survive a pod restart on the PVC. ← GOVANL-CAP-5

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml acceptance -- --target ci -m "story_230_1"` exits 0: SKL-01 (A CLI signs in by device flow); SKL-02 (A signed-in CLI fetches a skill); SKL-03 (An IdP without a device endpoint is named before deploy); SKL-04 (Skills survive a restart); `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml verify` and `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml test` exit 0.

## Acceptance criteria

Each criterion is a scenario of the feature file named, tagged `@story_230_1`; its id leads its name in the run report. Story 227.1 scaffolds the files into `src/domains/pyforge-governed-analytics/tests/acceptance/features/`, where an unimplemented step runs red.

### SKL-01 — A CLI signs in by device flow

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/skillsctl_device_login.feature` · `@story_230_1 @P0 @e2e @estate_only`

- **Given** skillsctl deployed with the IdP
- **When** Kai runs skillsctl login and approves the code in a browser
- **Then** skillsctl prints the user and groups
- **And** it exits 0

### SKL-02 — A signed-in CLI fetches a skill

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/skillsctl_device_login.feature` · `@story_230_1 @P0 @integration @estate_only`

- **Given** a signed-in skillsctl and a published skill
- **When** Kai fetches the skill
- **Then** the skill's files are written at the requested version

### SKL-03 — An IdP without a device endpoint is named before deploy

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/skillsctl_device_login.feature` · `@story_230_1 @P1 @contract @negative @ci_only`

- **Given** an IdP discovery document without device_authorization_endpoint
- **When** the pre-apply check runs
- **Then** it exits non-zero
- **And** it names the keycloak component as the remedy

### SKL-04 — Skills survive a restart

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/skillsctl_device_login.feature` · `@story_230_1 @P2 @chaos`

- **Given** a published skill
- **When** the skillsctl pod is deleted and comes back
- **Then** the skill can still be fetched

## Feature Flag Pre-Build Gate

Filled before any code of this Story. The estate's flagd tree is out of scope (`flag-exempt: standalone-product`); this gate governs the product's own runtime switches (PRD, Runtime flags; INV-7).

| Field | Value |
| --- | --- |
| Flag key | none |
| Exemption | Infrastructure: OFF is the overlay component not applied; the dual state is `oc kustomize` of the reference overlay with and without it. Topology is never a runtime flag (INV-7). |
| Production default | not applicable |
| Legacy (OFF) path | not applicable |
| Cleanup criteria | not applicable |
| Tests | `-m "story_230_1"`, one state |

## Dual-state TEA spec

| Item | Value |
| --- | --- |
| ON state | the overlay component applied |
| OFF state | the component not applied; `oc kustomize` of the reference overlay renders and admits without it |
| Levels | integration: SKL-02; contract: SKL-03; e2e: SKL-01; chaos: SKL-04 |
| Priorities | P0: 2; P1: 1; P2: 1 |
| Targets | `ci` in CI; `deployed` after a deploy (G5) |
| Identities | none (no sign-in) |
| Features | `skillsctl_device_login.feature` |
| Playwright | `skillsctl_device_login.spec.md` |
| Risk | medium; see the test design's risk register |

## Verification commands

```bash
RUN="pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml"
$RUN verify
$RUN test
$RUN acceptance -- --target ci -m "story_230_1"
# after a deploy to the estate (G5)
$RUN acceptance -- --target deployed --base-url https://app.<domain> -m "story_230_1 and not mutating"
```

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-governed-analytics-register-agent-skills/epic-pyforge-governed-analytics-register-agent-skills.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, `pyforge-governed-analytics:AD-2`, `pyforge-governed-analytics:AD-12`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
