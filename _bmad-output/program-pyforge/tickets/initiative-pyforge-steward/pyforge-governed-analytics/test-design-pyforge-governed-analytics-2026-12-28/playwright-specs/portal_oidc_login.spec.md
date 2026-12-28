---
title: "Playwright spec: Portal sign-in and navigation"
status: draft
created: "2026-12-28"
feature: ../features/portal_oidc_login.feature
produced_by: "bmad-tea-automate (Murat), spec output only; no implementation"
---

# Playwright spec: Portal sign-in and navigation

Journey UJ-1. The scenario text in `../features/portal_oidc_login.feature` binds; this file says how a pytest-playwright step implementation drives and observes it. Stack, tags and targets: architecture spine pyforge-governed-analytics:AD-13, pyforge-governed-analytics:AD-14, pyforge-governed-analytics:AD-15.

## Page objects and locators

- Page objects: PortalHome, DeniedPage, LegacyLogin.
- Entry: `https://app.<domain>/` (base URL from `--base-url`; the overlay supplies the domain).
- Locators, by the UX selector contract and roles only (no CSS paths, no XPath):
  - `tile-<service>` with `data-state`
  - `group-badge`
  - `denied`
  - `signin-redirect`
  - `status-banner` (`role=status`)

## Fixtures

- `target` (`ci` | `microshift` | `deployed`), `base_url`, `browser_context` with a fresh storage state per scenario.
- `login_browser(user)`, `device_login(user)`, `client_token(client)` (pyforge-governed-analytics:AD-15); users `ga-ds`, `ga-ds2`, `ga-de`, `ga-bi`, `ga-ops`, `ga-none`.
- `flag(key, state)` sets a django-waffle switch or an environment flag through the admin API on `ci`/`microshift`; on `deployed` it only reads the state and skips scenarios whose state differs.
- `axe(page)` runs axe-playwright-python with WCAG 2.2 AA rules and fails on serious or critical findings.
- On failure: trace, screenshot and HAR kept in the run's report folder.

## Scenarios

| Id | Story | Tags | Targets |
|---|---|---|---|
| PRT-01 | 231.1 | `@P0 @e2e @flag_on @estate_only` | ci, microshift, deployed |
| PRT-02 | 231.1 | `@P0 @e2e @flag_off` | ci, microshift, deployed, local |
| PRT-03 | 231.1 | `@P1 @e2e @negative @flag_on @estate_only` | ci, microshift, deployed |
| PRT-04 | 231.1 | `@P2 @a11y @flag_on` | ci, microshift, deployed, local |
| PRT-09 | 231.1 | `@P0 @security @negative @flag_on` | ci, microshift, deployed, local |
| PRT-10 | 231.1 | `@P0 @security @negative @flag_off` | ci, microshift, deployed, local |
| PRT-11 | 231.1 | `@P1 @security @flag_on` | ci, microshift, deployed, local |
| PRT-12 | 231.1 | `@P1 @security @flag_off` | ci, microshift, deployed, local |
| PRT-05 | 231.2 | `@P0 @e2e @flag_on` | ci, microshift, deployed, local |
| PRT-06 | 231.2 | `@P0 @e2e @flag_off` | ci, microshift, deployed, local |
| PRT-07 | 231.2 | `@P1 @e2e @flag_on` | ci, microshift, deployed, local |
| PRT-08 | 231.2 | `@P1 @a11y @flag_on` | ci, microshift, deployed, local |

### PRT-01 — Sign-in goes through the IdP when the switch is on

- **Arrange:** enable_nebari_oidc_sso is on.
- **Act:** ga-ds opens the portal.
- **Assert:** the browser goes to the IdP and back.
- **And:** the portal shows ga-ds signed in.
- **Timing:** record navigation timings in the report; a `@perf` assertion uses P95 over the nightly runs.

### PRT-02 — The legacy login works when the switch is off

- **Arrange:** enable_nebari_oidc_sso is off.
- **Act:** a legacy user signs in on the existing login page.
- **Assert:** the portal shows the user signed in.
- **And:** no request goes to the IdP.
- **Timing:** record navigation timings in the report; a `@perf` assertion uses P95 over the nightly runs.

### PRT-03 — A user in no allowed group sees who to ask

- **Arrange:** enable_nebari_oidc_sso is on.
- **Act:** ga-none signs in.
- **Assert:** the denied page names the group that grants access.
- **And:** it shows no stack trace.
- **Timing:** record navigation timings in the report; a `@perf` assertion uses P95 over the nightly runs.
- **Evidence:** the final response status and the absence of a stack trace in the body.

### PRT-04 — The sign-in pages meet WCAG 2.2 AA

- **Arrange:** enable_nebari_oidc_sso is on.
- **Act:** axe scans the hand-off and denied pages.
- **Assert:** there is no serious or critical violation.
- **Accessibility:** `axe(page)` on each page named.

### PRT-09 — A state-changing request without a CSRF token is refused when the switch is on

- **Arrange:** enable_nebari_oidc_sso is on and ga-ds is signed in.
- **Act:** a state-changing portal request is sent without a CSRF token.
- **Assert:** the portal refuses it.
- **Evidence:** the final response status.

### PRT-10 — A state-changing request without a CSRF token is refused when the switch is off

- **Arrange:** enable_nebari_oidc_sso is off and a legacy user is signed in.
- **Act:** a state-changing portal request is sent without a CSRF token.
- **Assert:** the portal refuses it.
- **Evidence:** the final response status.

### PRT-11 — A signed-in session expires after 12 hours when the switch is on

- **Arrange:** enable_nebari_oidc_sso is on and ga-ds signed in 12 hours ago.
- **Act:** ga-ds opens the portal.
- **Assert:** the session is expired and sign-in is required.

### PRT-12 — A signed-in session expires after 12 hours when the switch is off

- **Arrange:** enable_nebari_oidc_sso is off and a legacy user signed in 12 hours ago.
- **Act:** the user opens the portal.
- **Assert:** the session is expired and sign-in is required.

### PRT-05 — Tiles show only what the user's groups allow

- **Arrange:** enable_nebari_portal_nav is on.
- **Act:** ga-bi opens the portal home.
- **Assert:** the Superset tile is shown.
- **And:** the JupyterHub and Airflow tiles are absent.
- **Timing:** record navigation timings in the report; a `@perf` assertion uses P95 over the nightly runs.

### PRT-06 — The existing navigation stays when the switch is off

- **Arrange:** enable_nebari_portal_nav is off.
- **Act:** ga-bi opens the portal home.
- **Assert:** the existing navigation is shown.
- **And:** no service tile is present.
- **Timing:** record navigation timings in the report; a `@perf` assertion uses P95 over the nightly runs.

### PRT-07 — A down service shows its state on its tile

- **Arrange:** enable_nebari_portal_nav is on.
- **And:** Superset's health endpoint fails.
- **Act:** ga-bi opens the portal home.
- **Assert:** the Superset tile shows Down with an icon and the word.
- **Timing:** record navigation timings in the report; a `@perf` assertion uses P95 over the nightly runs.

### PRT-08 — The portal home meets WCAG 2.2 AA

- **Arrange:** enable_nebari_portal_nav is on.
- **Act:** axe scans the portal home.
- **Assert:** there is no serious or critical violation.
- **Accessibility:** `axe(page)` on each page named.
