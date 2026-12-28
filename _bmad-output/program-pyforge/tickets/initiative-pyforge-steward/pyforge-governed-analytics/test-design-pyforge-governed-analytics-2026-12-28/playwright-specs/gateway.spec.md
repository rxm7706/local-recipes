---
title: "Playwright spec: The OIDC gateway"
status: draft
created: "2026-12-28"
feature: ../features/gateway.feature
produced_by: "bmad-tea-automate (Murat), spec output only; no implementation"
---

# Playwright spec: The OIDC gateway

Journey UJ-11. The scenario text in `../features/gateway.feature` binds; this file says how a pytest-playwright step implementation drives and observes it. Stack, tags and targets: architecture spine pyforge-governed-analytics:AD-13, pyforge-governed-analytics:AD-14, pyforge-governed-analytics:AD-15.

## Page objects and locators

- Page objects: GatewaySignIn.
- Entry: `https://nebi.<domain>/` (base URL from `--base-url`; the overlay supplies the domain).
- Locators, by the UX selector contract and roles only (no CSS paths, no XPath):
  - IdP form fields by label
  - HTTP status of the final response

## Fixtures

- `target` (`ci` | `microshift` | `deployed`), `base_url`, `browser_context` with a fresh storage state per scenario.
- `login_browser(user)`, `device_login(user)`, `client_token(client)` (pyforge-governed-analytics:AD-15); users `ga-ds`, `ga-ds2`, `ga-de`, `ga-bi`, `ga-ops`, `ga-none`.
- `flag(key, state)` sets a django-waffle switch or an environment flag through the admin API on `ci`/`microshift`; on `deployed` it only reads the state and skips scenarios whose state differs.
- `axe(page)` runs axe-playwright-python with WCAG 2.2 AA rules and fails on serious or critical findings.
- On failure: trace, screenshot and HAR kept in the run's report folder.

## Scenarios

| Id | Story | Tags | Targets |
|---|---|---|---|
| GW-01 | 229.1 | `@P0 @e2e @estate_only` | ci, microshift, deployed |
| GW-02 | 229.1 | `@P0 @integration @estate_only` | ci, microshift, deployed |
| GW-03 | 229.1 | `@P0 @security @negative @estate_only` | ci, microshift, deployed |
| GW-04 | 229.1 | `@P1 @security @negative @estate_only` | ci, microshift, deployed |

### GW-01 — A browser in an allowed group passes the gateway

- **Arrange:** user ga-ds in an allowed group.
- **Act:** ga-ds opens the nebi route.
- **Assert:** the browser goes to the IdP and back.
- **And:** the nebi page loads.
- **Timing:** record navigation timings in the report; a `@perf` assertion uses P95 over the nightly runs.

### GW-02 — An API client with a bearer token passes

- **Arrange:** a valid access token for ga-ds.
- **Act:** a client calls the nebi API with it as a bearer token.
- **Assert:** the call returns 200.

### GW-03 — A user in no allowed group is denied

- **Arrange:** user ga-none.
- **Act:** ga-none opens the nebi route.
- **Assert:** the gateway answers 403.
- **Evidence:** the final response status and the absence of a stack trace in the body.

### GW-04 — An expired bearer token is refused

- **Arrange:** an expired access token.
- **Act:** a client calls the nebi API with it.
- **Assert:** the call returns 401.
- **Evidence:** the final response status and the absence of a stack trace in the body.
