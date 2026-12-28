---
id: 2
type: story
title: "Test identities and sign-in helpers stand in for the IdP"
parent: epic-pyforge-governed-analytics-prove-every-journey-and-every-manifest
covers: [GOVANL-CAP-2, GOVANL-REQ-11]
invariants: [INV-1, INV-5, INV-6, INV-12]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md]
after: [1]
surface: ["src/domains/pyforge-governed-analytics/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: true
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# Test identities and sign-in helpers stand in for the IdP

## Description

A Keycloak realm in CI with the device grant, users ga-ds, ga-de, ga-bi, ga-ops and ga-none in their groups, and a client-credentials client ga-scheduler; helpers for browser, device and client sign-in.

## Requirements

- GOVANL-REQ-11 (FR-109): In CI, a Keycloak realm shall stand in for the IdP with a device grant, a client-credentials client and test users in named groups. ← GOVANL-CAP-2

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml acceptance -- --target ci -m "story_227_2"` exits 0: HAR-05 (The browser helper signs a test user in with groups); HAR-06 (The device helper completes a device grant); HAR-07 (The client helper gets a scheduler token); HAR-08 (A user in no group is available to deny); HAR-09 (A helper sign-in with a wrong password fails loudly); `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml verify` and `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml test` exit 0.

## Acceptance criteria

Each criterion is a scenario of the feature file named, tagged `@story_227_2`; its id leads its name in the run report. Story 227.1 scaffolds the files into `src/domains/pyforge-governed-analytics/tests/acceptance/features/`, where an unimplemented step runs red.

### HAR-05 — The browser helper signs a test user in with groups

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/test_harness.feature` · `@story_227_2 @P0 @integration @ci_only`

- **Given** the CI Keycloak realm with user ga-ds in group ga-ds
- **When** the helper signs ga-ds in at a test app
- **Then** the app's session holds the user and the group ga-ds

### HAR-06 — The device helper completes a device grant

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/test_harness.feature` · `@story_227_2 @P0 @integration @ci_only`

- **Given** the CI realm with the device grant on
- **When** the helper starts a device login and approves the code as ga-ds
- **Then** the CLI side receives tokens for ga-ds

### HAR-07 — The client helper gets a scheduler token

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/test_harness.feature` · `@story_227_2 @P0 @integration @ci_only`

- **Given** the client ga-scheduler in the CI realm
- **When** the helper asks for a client-credentials token
- **Then** the token's audience and group claim name the scheduler

### HAR-08 — A user in no group is available to deny

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/test_harness.feature` · `@story_227_2 @P1 @integration @ci_only`

- **Given** the CI realm
- **When** the helper signs ga-none in
- **Then** the token has an empty groups claim

### HAR-09 — A helper sign-in with a wrong password fails loudly

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/test_harness.feature` · `@story_227_2 @P1 @integration @negative @ci_only`

- **Given** the CI realm
- **When** the browser helper signs ga-ds in with a wrong password
- **Then** the helper raises an error that names ga-ds
- **And** no session cookie is kept

## Feature Flag Pre-Build Gate

Filled before any code of this Story. The estate's flagd tree is out of scope (`flag-exempt: standalone-product`); this gate governs the product's own runtime switches (PRD, Runtime flags; INV-7).

| Field | Value |
| --- | --- |
| Flag key | none |
| Exemption | Build-time: this Story adds no runtime code path; nothing to switch. Its checks run in CI on every PR. |
| Production default | not applicable |
| Legacy (OFF) path | not applicable |
| Cleanup criteria | not applicable |
| Tests | `-m "story_227_2"`, one state |

## Dual-state TEA spec

| Item | Value |
| --- | --- |
| States | one; build-time, no runtime path to switch |
| Levels | integration: HAR-05, HAR-06, HAR-07, HAR-08, HAR-09 |
| Priorities | P0: 3; P1: 2 |
| Targets | `ci` in CI |
| Identities | `ga-ds`, `ga-none`, `ga-scheduler` |
| Features | `test_harness.feature` |
| Playwright | none |
| Risk | high; see the test design's risk register |

## Verification commands

```bash
RUN="pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml"
$RUN verify
$RUN test
$RUN acceptance -- --target ci -m "story_227_2"
```

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-governed-analytics-prove-every-journey-and-every-manifest/epic-pyforge-governed-analytics-prove-every-journey-and-every-manifest.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, `pyforge-governed-analytics:AD-15`, `pyforge-governed-analytics:AD-2`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md

## Notes

- Nothing is open. The Story waits for the Stories named in `after`. Until IAM issues the deployed test users and the client-credentials client as CI secrets, `deployed` scenarios stay unrun while `ci`, `microshift` and `local` run.
