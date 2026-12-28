---
title: "Playwright spec: Dashboards"
status: draft
created: "2026-12-28"
feature: ../features/superset_dashboard.feature
produced_by: "bmad-tea-automate (Murat), spec output only; no implementation"
---

# Playwright spec: Dashboards

Journey UJ-5. The scenario text in `../features/superset_dashboard.feature` binds; this file says how a pytest-playwright step implementation drives and observes it. Stack, tags and targets: architecture spine pyforge-governed-analytics:AD-13, pyforge-governed-analytics:AD-14, pyforge-governed-analytics:AD-15.

## Page objects and locators

- Page objects: SupersetHome, Dashboard.
- Entry: `https://superset.<domain>/` (base URL from `--base-url`; the overlay supplies the domain).
- Locators, by the UX selector contract and roles only (no CSS paths, no XPath):
  - dashboard list by role `table`
  - chart containers by `data-test-chart-id`

## Fixtures

- `target` (`ci` | `microshift` | `deployed`), `base_url`, `browser_context` with a fresh storage state per scenario.
- `login_browser(user)`, `device_login(user)`, `client_token(client)` (pyforge-governed-analytics:AD-15); users `ga-ds`, `ga-ds2`, `ga-de`, `ga-bi`, `ga-ops`, `ga-none`.
- `flag(key, state)` sets a django-waffle switch or an environment flag through the admin API on `ci`/`microshift`; on `deployed` it only reads the state and skips scenarios whose state differs.
- `axe(page)` runs axe-playwright-python with WCAG 2.2 AA rules and fails on serious or critical findings.
- On failure: trace, screenshot and HAR kept in the run's report folder.

## Scenarios

| Id | Story | Tags | Targets |
|---|---|---|---|
| SST-01 | 236.1 | `@P0 @e2e` | ci, microshift, deployed, local |
| SST-02 | 236.1 | `@P1 @perf @estate_only` | ci, microshift, deployed |
| SST-03 | 236.1 | `@P0 @security @negative` | ci, microshift, deployed, local |
| SST-04 | 236.1 | `@P1 @security @negative` | ci, microshift, deployed, local |
| SST-05 | 236.1 | `@P1 @contract @ci_only` | ci |

### SST-01 — An analyst signs in and gets her role from groups

- **Arrange:** user ga-bi in group ga-bi.
- **Act:** ga-bi signs in to Superset.
- **Assert:** the dashboard list is shown.
- **And:** her role is the one mapped from ga-bi.
- **Timing:** record navigation timings in the report; a `@perf` assertion uses P95 over the nightly runs.

### SST-02 — A dashboard loads faster from cache

- **Arrange:** a dashboard on a sample dataset.
- **Act:** ga-bi opens it twice.
- **Assert:** the second load reads from the Redis cache.
- **Timing:** record navigation timings in the report; a `@perf` assertion uses P95 over the nightly runs.

### SST-03 — Superset refuses a default secret key

- **Arrange:** SUPERSET_SECRET_KEY unset.
- **Act:** the Superset pod starts.
- **Assert:** it exits with a message naming the key.
- **Evidence:** the final response status and the absence of a stack trace in the body.

### SST-04 — A user without the analysts group is refused

- **Arrange:** user ga-none.
- **Act:** ga-none signs in to Superset.
- **Assert:** access is refused.
- **Evidence:** the final response status and the absence of a stack trace in the body.

### SST-05 — The image takes Superset from PyPI and compiled parts from conda-forge

- **Arrange:** the ga-superset image.
- **Act:** its manifest is read.
- **Assert:** apache-superset 6.1.0 comes from the PyPI remote.
- **And:** pyarrow, pillow and psycopg2 come from conda-forge.
