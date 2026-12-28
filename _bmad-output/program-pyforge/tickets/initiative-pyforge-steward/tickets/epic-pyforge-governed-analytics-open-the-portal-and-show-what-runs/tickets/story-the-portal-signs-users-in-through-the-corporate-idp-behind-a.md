---
id: 1
type: story
title: "The portal signs users in through the corporate IdP behind a switch"
parent: epic-pyforge-governed-analytics-open-the-portal-and-show-what-runs
covers: [GOVANL-CAP-6, GOVANL-REQ-31, GOVANL-REQ-32, GOVANL-REQ-80, GOVANL-REQ-81, GOVANL-REQ-82]
invariants: [INV-7, INV-10]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md]
after: ['229.1']
surface: ["src/domains/pyforge-governed-analytics/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# The portal signs users in through the corporate IdP behind a switch

## Description

django-allauth's generic OIDC provider signs users in when `enable_nebari_oidc_sso` is on, mapping groups from `OIDC_GROUPS_CLAIM`; off, the legacy login is untouched. A state-changing request without a CSRF token is refused; a CSRF test fails when the token is omitted; a signed-in session expires after 12 hours.

## Requirements

- GOVANL-REQ-31 (FR-129): WHEN enable_nebari_oidc_sso is ON, Django shall sign users in through the IdP. ← GOVANL-CAP-6
- GOVANL-REQ-32 (FR-130): WHEN enable_nebari_oidc_sso is OFF, the legacy login shall work unchanged. ← GOVANL-CAP-6
- GOVANL-REQ-80 (FR-178): IF a state-changing portal request lacks a CSRF token, THEN the portal shall refuse it. ← GOVANL-CAP-6
- GOVANL-REQ-81 (FR-179): The portal CSRF test shall fail when a state-changing request omits the token. ← GOVANL-CAP-6
- GOVANL-REQ-82 (FR-180): A signed-in portal session shall expire after 12 hours. ← GOVANL-CAP-6

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml acceptance -- --target ci -m "story_231_1 and flag_on"` and `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml acceptance -- --target ci -m "story_231_1 and flag_off"` each exit 0: PRT-01 (Sign-in goes through the IdP when the switch is on); PRT-02 (The legacy login works when the switch is off); PRT-03 (A user in no allowed group sees who to ask); PRT-04 (The sign-in pages meet WCAG 2.2 AA); PRT-09 (A state-changing request without a CSRF token is refused when the switch is on); PRT-10 (A state-changing request without a CSRF token is refused when the switch is off); PRT-11 (A signed-in session expires after 12 hours when the switch is on); PRT-12 (A signed-in session expires after 12 hours when the switch is off); `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml verify` and `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml test` exit 0.

## Acceptance criteria

Each criterion is a scenario of the feature file named, tagged `@story_231_1`; its id leads its name in the run report. Story 227.1 scaffolds the files into `src/domains/pyforge-governed-analytics/tests/acceptance/features/`, where an unimplemented step runs red.

### PRT-01 — Sign-in goes through the IdP when the switch is on

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/portal_oidc_login.feature` · `@story_231_1 @P0 @e2e @flag_on @estate_only`

- **Given** enable_nebari_oidc_sso is on
- **When** ga-ds opens the portal
- **Then** the browser goes to the IdP and back
- **And** the portal shows ga-ds signed in

### PRT-02 — The legacy login works when the switch is off

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/portal_oidc_login.feature` · `@story_231_1 @P0 @e2e @flag_off`

- **Given** enable_nebari_oidc_sso is off
- **When** a legacy user signs in on the existing login page
- **Then** the portal shows the user signed in
- **And** no request goes to the IdP

### PRT-03 — A user in no allowed group sees who to ask

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/portal_oidc_login.feature` · `@story_231_1 @P1 @e2e @negative @flag_on @estate_only`

- **Given** enable_nebari_oidc_sso is on
- **When** ga-none signs in
- **Then** the denied page names the group that grants access
- **And** it shows no stack trace

### PRT-04 — The sign-in pages meet WCAG 2.2 AA

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/portal_oidc_login.feature` · `@story_231_1 @P2 @a11y @flag_on`

- **Given** enable_nebari_oidc_sso is on
- **When** axe scans the hand-off and denied pages
- **Then** there is no serious or critical violation

### PRT-09 — A state-changing request without a CSRF token is refused when the switch is on

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/portal_oidc_login.feature` · `@story_231_1 @P0 @security @negative @flag_on`

- **Given** enable_nebari_oidc_sso is on and ga-ds is signed in
- **When** a state-changing portal request is sent without a CSRF token
- **Then** the portal refuses it

### PRT-10 — A state-changing request without a CSRF token is refused when the switch is off

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/portal_oidc_login.feature` · `@story_231_1 @P0 @security @negative @flag_off`

- **Given** enable_nebari_oidc_sso is off and a legacy user is signed in
- **When** a state-changing portal request is sent without a CSRF token
- **Then** the portal refuses it

### PRT-11 — A signed-in session expires after 12 hours when the switch is on

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/portal_oidc_login.feature` · `@story_231_1 @P1 @security @flag_on`

- **Given** enable_nebari_oidc_sso is on and ga-ds signed in 12 hours ago
- **When** ga-ds opens the portal
- **Then** the session is expired and sign-in is required

### PRT-12 — A signed-in session expires after 12 hours when the switch is off

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/portal_oidc_login.feature` · `@story_231_1 @P1 @security @flag_off`

- **Given** enable_nebari_oidc_sso is off and a legacy user signed in 12 hours ago
- **When** the user opens the portal
- **Then** the session is expired and sign-in is required

## Feature Flag Pre-Build Gate

Filled before any code of this Story. The estate's flagd tree is out of scope (`flag-exempt: standalone-product`); this gate governs the product's own runtime switches (PRD, Runtime flags; INV-7).

| Field | Value |
| --- | --- |
| Flag key | `enable_nebari_oidc_sso` |
| Provider | django-waffle |
| Production default | FALSE |
| Legacy (OFF) path | the existing Django login page and session backend, unchanged |
| Cleanup criteria | delete the legacy auth path 14 days after cutover with zero legacy logins in the audit log |
| pytest, ON | `-m "story_231_1 and flag_on"`: PRT-01, PRT-03, PRT-04, PRT-09, PRT-11 |
| pytest, OFF | `-m "story_231_1 and flag_off"`: PRT-02, PRT-10, PRT-12 |
| Playwright | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/playwright-specs/portal_oidc_login.spec.md`, run in both states |

## Dual-state TEA spec

| Item | Value |
| --- | --- |
| ON state | `enable_nebari_oidc_sso` on: PRT-01, PRT-03, PRT-04, PRT-09, PRT-11 |
| OFF state | `enable_nebari_oidc_sso` off, legacy path intact: PRT-02, PRT-10, PRT-12 |
| Levels | e2e: PRT-01, PRT-02, PRT-03; a11y: PRT-04; security: PRT-09, PRT-10, PRT-11, PRT-12 |
| Priorities | P0: 4; P1: 3; P2: 1 |
| Targets | `ci` in CI; `deployed` after a deploy (G5) |
| Identities | `ga-ds`, `ga-none` |
| Features | `portal_oidc_login.feature` |
| Playwright | `portal_oidc_login.spec.md` |
| Risk | high; see the test design's risk register |

## Verification commands

```bash
RUN="pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml"
$RUN verify
$RUN test
$RUN acceptance -- --target ci -m "story_231_1 and flag_on"
$RUN acceptance -- --target ci -m "story_231_1 and flag_off"
# after a deploy to the estate (G5)
$RUN acceptance -- --target deployed --base-url https://app.<domain> -m "story_231_1 and not mutating"
```

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-governed-analytics-open-the-portal-and-show-what-runs/epic-pyforge-governed-analytics-open-the-portal-and-show-what-runs.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, `pyforge-governed-analytics:AD-2`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md

## Notes

- This Story waits on 229.1 and on the operator’s approval of its wording. CSRF, its test, and the 12-hour session lifetime are part of this Story.
