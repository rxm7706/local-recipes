---
title: "Playwright spec: Team environments"
status: draft
created: "2026-12-28"
feature: ../features/nebi_catalogue.feature
produced_by: "bmad-tea-automate (Murat), spec output only; no implementation"
---

# Playwright spec: Team environments

Journey UJ-11. The scenario text in `../features/nebi_catalogue.feature` binds; this file says how a pytest-playwright step implementation drives and observes it. Stack, tags and targets: architecture spine pyforge-governed-analytics:AD-13, pyforge-governed-analytics:AD-14, pyforge-governed-analytics:AD-15.

## Page objects and locators

- Page objects: NebiHome, HubSpawner.
- Entry: `https://nebi.<domain>/` (base URL from `--base-url`; the overlay supplies the domain).
- Locators, by the UX selector contract and roles only (no CSS paths, no XPath):
  - environment list by role `list`
  - `env-option-<name>`
  - `status-banner`

## Fixtures

- `target` (`ci` | `microshift` | `deployed`), `base_url`, `browser_context` with a fresh storage state per scenario.
- `login_browser(user)`, `device_login(user)`, `client_token(client)` (pyforge-governed-analytics:AD-15); users `ga-ds`, `ga-ds2`, `ga-de`, `ga-bi`, `ga-ops`, `ga-none`.
- `flag(key, state)` sets a django-waffle switch or an environment flag through the admin API on `ci`/`microshift`; on `deployed` it only reads the state and skips scenarios whose state differs.
- `axe(page)` runs axe-playwright-python with WCAG 2.2 AA rules and fails on serious or critical findings.
- On failure: trace, screenshot and HAR kept in the run's report folder.

## Scenarios

| Id | Story | Tags | Targets |
|---|---|---|---|
| NEB-01 | 229.2 | `@P0 @e2e @estate_only` | ci, microshift, deployed |
| NEB-02 | 229.2 | `@P1 @chaos` | ci, microshift, deployed, local |
| NEB-03 | 229.2 | `@P1 @security @negative` | ci, microshift, deployed, local |
| NEB-04 | 233.4 | `@P1 @e2e @flag_on` | ci, microshift, deployed, local |
| NEB-05 | 233.4 | `@P1 @e2e @flag_off` | ci, microshift, deployed, local |
| NEB-06 | 233.4 | `@P1 @chaos @flag_on` | ci, microshift, deployed, local |

### NEB-01 — A team environment is locked and published

- **Arrange:** ga-ds is a member of team ds.
- **Act:** ga-ds creates an environment for team ds in nebi.
- **Assert:** the environment has a lock.
- **And:** its bundle is in zot.
- **Timing:** record navigation timings in the report; a `@perf` assertion uses P95 over the nightly runs.

### NEB-02 — Spawns from static images work with nebi down

- **Arrange:** nebi scaled to zero.
- **Act:** ga-ds starts a notebook on a static image.
- **Assert:** the notebook starts.

### NEB-03 — A non-member cannot see a team environment

- **Arrange:** an environment of team ds.
- **Act:** ga-bi lists environments in nebi.
- **Assert:** the team ds environment is absent.
- **Evidence:** the final response status and the absence of a stack trace in the body.

### NEB-04 — The spawner lists nebi environments when the flag is on

- **Arrange:** ENABLE_NEBI_DYNAMIC_ENVS is true.
- **Act:** ga-ds opens the spawner.
- **Assert:** the environment cards are the team's nebi environments.
- **Timing:** record navigation timings in the report; a `@perf` assertion uses P95 over the nightly runs.

### NEB-05 — The spawner lists static images when the flag is off

- **Arrange:** ENABLE_NEBI_DYNAMIC_ENVS is false.
- **Act:** ga-ds opens the spawner.
- **Assert:** the environment cards are the overlay's static images.
- **Timing:** record navigation timings in the report; a `@perf` assertion uses P95 over the nightly runs.

### NEB-06 — The spawner falls back when nebi is down

- **Arrange:** ENABLE_NEBI_DYNAMIC_ENVS is true.
- **And:** nebi scaled to zero.
- **Act:** ga-ds opens the spawner.
- **Assert:** the static images are listed.
- **And:** a notice says environments from nebi are unavailable.
