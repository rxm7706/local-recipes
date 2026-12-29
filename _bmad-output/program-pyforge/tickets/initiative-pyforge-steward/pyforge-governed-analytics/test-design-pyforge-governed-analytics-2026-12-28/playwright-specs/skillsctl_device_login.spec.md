---
title: "Playwright spec: Skills by device flow"
status: draft
created: "2026-12-28"
feature: ../features/skillsctl_device_login.feature
produced_by: "bmad-tea-automate (Murat), spec output only; no implementation"
---

# Playwright spec: Skills by device flow

Journey UJ-7. The scenario text in `../features/skillsctl_device_login.feature` binds; this file says how a pytest-playwright step implementation drives and observes it. Stack, tags and targets: architecture spine pyforge-governed-analytics:AD-13, pyforge-governed-analytics:AD-14, pyforge-governed-analytics:AD-15.

## Page objects and locators

- Page objects: DeviceApproval (IdP page).
- Entry: verification URL printed by the CLI (base URL from `--base-url`; the overlay supplies the domain).
- Locators, by the UX selector contract and roles only (no CSS paths, no XPath):
  - user code field by label
  - approve button by role `button`

## Fixtures

- `target` (`ci` | `microshift` | `deployed`), `base_url`, `browser_context` with a fresh storage state per scenario.
- `login_browser(user)`, `device_login(user)`, `client_token(client)` (pyforge-governed-analytics:AD-15); users `ga-ds`, `ga-ds2`, `ga-de`, `ga-bi`, `ga-ops`, `ga-none`.
- `flag(key, state)` sets a django-waffle switch or an environment flag through the admin API on `ci`/`microshift`; on `deployed` it only reads the state and skips scenarios whose state differs.
- `axe(page)` runs axe-playwright-python with WCAG 2.2 AA rules and fails on serious or critical findings.
- On failure: trace, screenshot and HAR kept in the run's report folder.

## Scenarios

| Id | Story | Tags | Targets |
|---|---|---|---|
| SKL-01 | 230.1 | `@P0 @e2e @estate_only` | ci, microshift, deployed |
| SKL-02 | 230.1 | `@P0 @integration @estate_only` | ci, microshift, deployed |
| SKL-03 | 230.1 | `@P1 @contract @negative @ci_only` | ci |
| SKL-04 | 230.1 | `@P2 @chaos` | ci, microshift, deployed, local |

### SKL-01 — A CLI signs in by device flow

- **Arrange:** skillsctl deployed with the IdP.
- **Act:** Kai runs skillsctl login and approves the code in a browser.
- **Assert:** skillsctl prints the user and groups.
- **And:** it exits 0.
- **Timing:** record navigation timings in the report; a `@perf` assertion uses P95 over the nightly runs.

### SKL-02 — A signed-in CLI fetches a skill

- **Arrange:** a signed-in skillsctl and a published skill.
- **Act:** Kai fetches the skill.
- **Assert:** the skill's files are written at the requested version.

### SKL-03 — An IdP without a device endpoint is named before deploy

- **Arrange:** an IdP discovery document without device_authorization_endpoint.
- **Act:** the pre-apply check runs.
- **Assert:** it exits non-zero.
- **And:** it names the keycloak component as the remedy.
- **Evidence:** the final response status and the absence of a stack trace in the body.

### SKL-04 — Skills survive a restart

- **Arrange:** a published skill.
- **Act:** the skillsctl pod is deleted and comes back.
- **Assert:** the skill can still be fetched.
