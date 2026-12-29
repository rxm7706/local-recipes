---
title: "Playwright spec: Published apps"
status: draft
created: "2026-12-28"
feature: ../features/jhub_apps_launch.feature
produced_by: "bmad-tea-automate (Murat), spec output only; no implementation"
---

# Playwright spec: Published apps

Journey UJ-3. The scenario text in `../features/jhub_apps_launch.feature` binds; this file says how a pytest-playwright step implementation drives and observes it. Stack, tags and targets: architecture spine pyforge-governed-analytics:AD-13, pyforge-governed-analytics:AD-14, pyforge-governed-analytics:AD-15.

## Page objects and locators

- Page objects: AppsLauncher, AppPage.
- Entry: `https://jupyter.<domain>/services/japps/` (base URL from `--base-url`; the overlay supplies the domain).
- Locators, by the UX selector contract and roles only (no CSS paths, no XPath):
  - Create app by role `button` name `Create app`
  - share panel by role `dialog` name `Share`
  - group picker by role `combobox`

## Fixtures

- `target` (`ci` | `microshift` | `deployed`), `base_url`, `browser_context` with a fresh storage state per scenario.
- `login_browser(user)`, `device_login(user)`, `client_token(client)` (pyforge-governed-analytics:AD-15); users `ga-ds`, `ga-ds2`, `ga-de`, `ga-bi`, `ga-ops`, `ga-none`.
- `flag(key, state)` sets a django-waffle switch or an environment flag through the admin API on `ci`/`microshift`; on `deployed` it only reads the state and skips scenarios whose state differs.
- `axe(page)` runs axe-playwright-python with WCAG 2.2 AA rules and fails on serious or critical findings.
- On failure: trace, screenshot and HAR kept in the run's report folder.

## Scenarios

| Id | Story | Tags | Targets |
|---|---|---|---|
| APP-01 | 233.2 | `@P0 @e2e` | ci, microshift, deployed, local |
| APP-02 | 233.2 | `@P0 @security @estate_only` | ci, microshift, deployed |
| APP-03 | 233.2 | `@P1 @security @negative` | ci, microshift, deployed, local |
| APP-04 | 233.2 | `@P2 @a11y` | ci, microshift, deployed, local |

### APP-01 — A published app is opened by a colleague in the group

- **Arrange:** ga-ds's running server.
- **Act:** ga-ds publishes a Panel app shared with group ds.
- **And:** ga-ds2 opens it.
- **Assert:** the app loads for ga-ds2.
- **Timing:** record navigation timings in the report; a `@perf` assertion uses P95 over the nightly runs.

### APP-02 — Public sharing is absent in the estate

- **Arrange:** the estate overlay.
- **Act:** ga-ds opens the share panel of an app.
- **Assert:** only groups can be chosen.
- **And:** no public option is shown.
- **Evidence:** the final response status and the absence of a stack trace in the body.

### APP-03 — A user outside the group cannot open the app

- **Arrange:** an app shared with group ds.
- **Act:** ga-bi opens its URL.
- **Assert:** access is refused.
- **Evidence:** the final response status and the absence of a stack trace in the body.

### APP-04 — The themed hub pages meet WCAG 2.2 AA

- **Arrange:** the theme installed.
- **Act:** axe scans the home, spawner and apps pages.
- **Assert:** there is no serious or critical violation.
- **Accessibility:** `axe(page)` on each page named.
