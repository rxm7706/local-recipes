---
title: "Playwright spec: Package inventory"
status: draft
created: "2026-12-28"
feature: ../features/package_inventory.feature
produced_by: "bmad-tea-automate (Murat), spec output only; no implementation"
---

# Playwright spec: Package inventory

Journey UJ-6. The scenario text in `../features/package_inventory.feature` binds; this file says how a pytest-playwright step implementation drives and observes it. Stack, tags and targets: architecture spine pyforge-governed-analytics:AD-13, pyforge-governed-analytics:AD-14, pyforge-governed-analytics:AD-15.

## Page objects and locators

- Page objects: InventoryPage, DeniedPage.
- Entry: `https://app.<domain>/platform/inventory/` (base URL from `--base-url`; the overlay supplies the domain).
- Locators, by the UX selector contract and roles only (no CSS paths, no XPath):
  - `inventory-table`
  - `inventory-row-<pod>` with `data-mismatch`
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
| INV-01 | 231.3 | `@P0 @e2e @flag_on @estate_only` | ci, microshift, deployed |
| INV-02 | 231.3 | `@P0 @e2e @flag_on @estate_only` | ci, microshift, deployed |
| INV-03 | 231.3 | `@P0 @integration @negative @flag_on @estate_only` | ci, microshift, deployed |
| INV-04 | 231.3 | `@P0 @e2e @flag_off` | ci, microshift, deployed, local |
| INV-05 | 231.3 | `@P1 @security @negative @flag_on` | ci, microshift, deployed, local |
| INV-06 | 231.3 | `@P2 @perf @flag_on @estate_only` | ci, microshift, deployed |

### INV-01 — The inventory lists each pod's packages

- **Arrange:** enable_nebi_pkg_inventory is on.
- **Act:** ga-ops opens the inventory.
- **Assert:** each running pod has a row.
- **And:** expanding a row lists the packages of its manifest.
- **Timing:** record navigation timings in the report; a `@perf` assertion uses P95 over the nightly runs.

### INV-02 — A pod whose manifest differs from its lock is marked first

- **Arrange:** enable_nebi_pkg_inventory is on.
- **And:** one pod runs an image whose manifest differs from its lock.
- **Act:** ga-ops opens the inventory.
- **Assert:** that pod's row is marked as a mismatch.
- **And:** it is the first row.
- **Timing:** record navigation timings in the report; a `@perf` assertion uses P95 over the nightly runs.

### INV-03 — A denied API read gives a notice, not an error

- **Arrange:** enable_nebi_pkg_inventory is on.
- **And:** the portal's Role cannot list pods.
- **Act:** ga-ops opens the inventory.
- **Assert:** the page returns 200.
- **And:** it says the inventory is unavailable.
- **Evidence:** the final response status and the absence of a stack trace in the body.

### INV-04 — The inventory is absent when the switch is off

- **Arrange:** enable_nebi_pkg_inventory is off.
- **Act:** ga-ops opens the inventory URL.
- **Assert:** the response is 404.
- **Timing:** record navigation timings in the report; a `@perf` assertion uses P95 over the nightly runs.

### INV-05 — A non-operator cannot open the inventory

- **Arrange:** enable_nebi_pkg_inventory is on.
- **Act:** ga-ds opens the inventory.
- **Assert:** the denied page is shown.
- **Evidence:** the final response status and the absence of a stack trace in the body.

### INV-06 — The inventory loads 500 pods in 3 seconds

- **Arrange:** enable_nebi_pkg_inventory is on.
- **And:** 500 pods with manifests.
- **Act:** ga-ops opens the inventory.
- **Assert:** the table is loaded within 3 seconds at P95.
- **Timing:** record navigation timings in the report; a `@perf` assertion uses P95 over the nightly runs.
