---
title: "Playwright spec: Notebook spawn"
status: draft
created: "2026-12-28"
feature: ../features/jupyterhub_spawn.feature
produced_by: "bmad-tea-automate (Murat), spec output only; no implementation"
---

# Playwright spec: Notebook spawn

Journey UJ-2. The scenario text in `../features/jupyterhub_spawn.feature` binds; this file says how a pytest-playwright step implementation drives and observes it. Stack, tags and targets: architecture spine pyforge-governed-analytics:AD-13, pyforge-governed-analytics:AD-14, pyforge-governed-analytics:AD-15.

## Page objects and locators

- Page objects: HubLogin, HubSpawner, JupyterLab.
- Entry: `https://jupyter.<domain>/hub/` (base URL from `--base-url`; the overlay supplies the domain).
- Locators, by the UX selector contract and roles only (no CSS paths, no XPath):
  - `env-option-<name>`
  - spawner Start button by role `button` name `Start`
  - JupyterLab kernel status by role `status`

## Fixtures

- `target` (`ci` | `microshift` | `deployed`), `base_url`, `browser_context` with a fresh storage state per scenario.
- `login_browser(user)`, `device_login(user)`, `client_token(client)` (pyforge-governed-analytics:AD-15); users `ga-ds`, `ga-ds2`, `ga-de`, `ga-bi`, `ga-ops`, `ga-none`.
- `flag(key, state)` sets a django-waffle switch or an environment flag through the admin API on `ci`/`microshift`; on `deployed` it only reads the state and skips scenarios whose state differs.
- `axe(page)` runs axe-playwright-python with WCAG 2.2 AA rules and fails on serious or critical findings.
- On failure: trace, screenshot and HAR kept in the run's report folder.

## Scenarios

| Id | Story | Tags | Targets |
|---|---|---|---|
| HUB-01 | 233.1 | `@P0 @e2e @estate_only` | ci, microshift, deployed |
| HUB-02 | 233.1 | `@P0 @security @estate_only` | ci, microshift, deployed |
| HUB-03 | 233.1 | `@P0 @chaos` | ci, microshift, deployed, local |
| HUB-04 | 233.1 | `@P1 @security @negative @estate_only` | ci, microshift, deployed |
| HUB-05 | 233.1 | `@P1 @security @negative` | ci, microshift, deployed, local |

### HUB-01 — A data scientist gets a running kernel in five minutes

- **Arrange:** ga-ds and a warm node.
- **Act:** ga-ds signs in to JupyterHub and starts a server.
- **Assert:** JupyterLab opens with a running kernel.
- **And:** the time from sign-in is recorded and is at most 300 seconds at P95.
- **Timing:** record navigation timings in the report; a `@perf` assertion uses P95 over the nightly runs.

### HUB-02 — A notebook pod cannot reach the Kubernetes API

- **Arrange:** ga-ds's running server.
- **Act:** a cell calls the Kubernetes API.
- **Assert:** the pod runs in platform-compute as workload-runner.
- **And:** the call fails.
- **Evidence:** the final response status and the absence of a stack trace in the body.

### HUB-03 — A hub restart keeps the session

- **Arrange:** ga-ds's running server with an open notebook.
- **Act:** the hub pod is deleted.
- **Assert:** the notebook keeps executing cells through the proxy.

### HUB-04 — An unverified email is never the identity

- **Arrange:** a token whose email matches another user and email_verified is false.
- **Act:** the user signs in.
- **Assert:** the hub names the user by the subject claim.
- **Evidence:** the final response status and the absence of a stack trace in the body.

### HUB-05 — A user in no allowed group cannot start a server

- **Arrange:** user ga-none.
- **Act:** ga-none signs in to JupyterHub.
- **Assert:** the hub refuses with a page naming the group.
- **Evidence:** the final response status and the absence of a stack trace in the body.
