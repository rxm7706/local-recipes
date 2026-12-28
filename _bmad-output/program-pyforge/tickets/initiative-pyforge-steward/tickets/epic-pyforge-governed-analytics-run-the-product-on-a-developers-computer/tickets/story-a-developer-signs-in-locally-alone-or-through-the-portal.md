---
id: 5
type: story
title: "A developer signs in locally, alone or through the portal"
parent: epic-pyforge-governed-analytics-run-the-product-on-a-developers-computer
covers: [GOVANL-CAP-14, GOVANL-REQ-75]
invariants: [INV-6, INV-11, INV-13]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md]
after: [2, '231.1']
surface: ["src/domains/pyforge-governed-analytics/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# A developer signs in locally, alone or through the portal

## Description

Option A: DummyAuthenticator, SimpleAuthManager, Superset AUTH_DB and the portal login with the seeded admin. Option B, behind `enable_portal_local_oidc_provider`: the portal is an OIDC provider through django-oauth-toolkit, and the hub, Airflow and Superset sign in through the estate's own OIDC client code pointed at localhost.

## Requirements

- GOVANL-REQ-75 (FR-173): A developer shall sign in by dummy sign-in, or through the portal as a local OIDC provider when enable_portal_local_oidc_provider is on. ← GOVANL-CAP-14

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml acceptance -- --target local -m "story_239_5 and flag_on"` and `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml acceptance -- --target local -m "story_239_5 and flag_off"` each exit 0: DSK-15 (Dummy sign-in opens every service as the seeded admin when the switch is off); DSK-16 (The portal signs a developer in to hub, Airflow and Superset when the switch is on); DSK-17 (The local provider refuses to run outside the desktop profile); DSK-18 (A user in no group sees the denied page through the local provider); `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml verify` and `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml test` exit 0.

## Acceptance criteria

Each criterion is a scenario of the feature file named, tagged `@story_239_5`; its id leads its name in the run report. Story 227.1 scaffolds the files into `src/domains/pyforge-governed-analytics/tests/acceptance/features/`, where an unimplemented step runs red.

### DSK-15 — Dummy sign-in opens every service as the seeded admin when the switch is off

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/desktop_profile.feature` · `@story_239_5 @P0 @e2e @flag_off @local_only`

- **Given** enable_portal_local_oidc_provider is off
- **When** the developer opens the portal, the hub, Airflow and Superset
- **Then** each signs the seeded admin in
- **And** no request goes to an OIDC endpoint

### DSK-16 — The portal signs a developer in to hub, Airflow and Superset when the switch is on

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/desktop_profile.feature` · `@story_239_5 @P0 @e2e @flag_on @local_only`

- **Given** enable_portal_local_oidc_provider is on and the test identities are seeded
- **When** ga-ds signs in at the portal and opens the hub, Airflow and Superset
- **Then** each shows ga-ds signed in without a second sign-in
- **And** Superset gives ga-ds the role that the ds group maps to

### DSK-17 — The local provider refuses to run outside the desktop profile

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/desktop_profile.feature` · `@story_239_5 @P0 @security @negative @flag_on`

- **Given** GA_PROFILE is estate and enable_portal_local_oidc_provider is on
- **When** the portal starts
- **Then** it exits non-zero
- **And** the message names enable_portal_local_oidc_provider

### DSK-18 — A user in no group sees the denied page through the local provider

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/desktop_profile.feature` · `@story_239_5 @P1 @security @negative @flag_on @local_only`

- **Given** enable_portal_local_oidc_provider is on
- **When** ga-none signs in and opens the hub
- **Then** the denied page names the group that grants access

## Feature Flag Pre-Build Gate

Filled before any code of this Story. The estate's flagd tree is out of scope (`flag-exempt: standalone-product`); this gate governs the product's own runtime switches (PRD, Runtime flags; INV-7).

| Field | Value |
| --- | --- |
| Flag key | `enable_portal_local_oidc_provider` |
| Provider | django-waffle |
| Production default | FALSE |
| Legacy (OFF) path | option A: dummy sign-in for each service, as the admin that `dev-init` seeds |
| Cleanup criteria | reviewed 14 days after Wave 2D GA: removed if no developer used option B in that window, else kept as a desktop switch; estate settings refuse it ON |
| pytest, ON | `-m "story_239_5 and flag_on"`: DSK-16, DSK-17, DSK-18 |
| pytest, OFF | `-m "story_239_5 and flag_off"`: DSK-15 |
| Playwright | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/playwright-specs/desktop_profile.spec.md`, run in both states |

## Dual-state TEA spec

| Item | Value |
| --- | --- |
| ON state | `enable_portal_local_oidc_provider` on: DSK-16, DSK-17, DSK-18 |
| OFF state | `enable_portal_local_oidc_provider` off, legacy path intact: DSK-15 |
| Levels | e2e: DSK-15, DSK-16; security: DSK-17, DSK-18 |
| Priorities | P0: 3; P1: 1 |
| Targets | `local` in CI; `deployed` after a deploy (G5) |
| Identities | `ga-ds`, `ga-none` |
| Features | `desktop_profile.feature` |
| Playwright | `desktop_profile.spec.md` |
| Risk | high; see the test design's risk register |

## Verification commands

```bash
RUN="pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml"
$RUN verify
$RUN test
$RUN acceptance -- --target local -m "story_239_5 and flag_on"
$RUN acceptance -- --target local -m "story_239_5 and flag_off"
# after a deploy to the estate (G5)
$RUN acceptance -- --target deployed --base-url https://app.<domain> -m "story_239_5 and not mutating"
```

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-governed-analytics-run-the-product-on-a-developers-computer/epic-pyforge-governed-analytics-run-the-product-on-a-developers-computer.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, `pyforge-governed-analytics:AD-28`, `pyforge-governed-analytics:AD-15`, `pyforge-governed-analytics:AD-26`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
