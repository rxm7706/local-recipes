---
title: "Playwright spec: Lineage"
status: draft
created: "2026-12-28"
feature: ../features/lineage.feature
produced_by: "bmad-tea-automate (Murat), spec output only; no implementation"
---

# Playwright spec: Lineage

Journey UJ-4. The scenario text in `../features/lineage.feature` binds; this file says how a pytest-playwright step implementation drives and observes it. Stack, tags and targets: architecture spine pyforge-governed-analytics:AD-13, pyforge-governed-analytics:AD-14, pyforge-governed-analytics:AD-15.

## Page objects and locators

- Page objects: AirflowAssets.
- Entry: `https://airflow.<domain>/assets` (base URL from `--base-url`; the overlay supplies the domain).
- Locators, by the UX selector contract and roles only (no CSS paths, no XPath):
  - asset graph edges by accessible name

## Fixtures

- `target` (`ci` | `microshift` | `deployed`), `base_url`, `browser_context` with a fresh storage state per scenario.
- `login_browser(user)`, `device_login(user)`, `client_token(client)` (pyforge-governed-analytics:AD-15); users `ga-ds`, `ga-ds2`, `ga-de`, `ga-bi`, `ga-ops`, `ga-none`.
- `flag(key, state)` sets a django-waffle switch or an environment flag through the admin API on `ci`/`microshift`; on `deployed` it only reads the state and skips scenarios whose state differs.
- `axe(page)` runs axe-playwright-python with WCAG 2.2 AA rules and fails on serious or critical findings.
- On failure: trace, screenshot and HAR kept in the run's report folder.

## Scenarios

| Id | Story | Tags | Targets |
|---|---|---|---|
| LIN-01 | 234.2 | `@P0 @integration @estate_only` | ci, microshift, deployed |
| LIN-02 | 234.2 | `@P1 @e2e` | ci, microshift, deployed, local |
| LIN-03 | 234.2 | `@P1 @integration` | ci, microshift, deployed, local |
| LIN-04 | 234.3 | `@P2 @integration @flag_on @estate_only` | ci, microshift, deployed |
| LIN-05 | 234.3 | `@P2 @integration @flag_on @estate_only` | ci, microshift, deployed |
| LIN-06 | 234.3 | `@P2 @integration @flag_off @estate_only` | ci, microshift, deployed |

### LIN-01 — Each task event is its own object in S3

- **Arrange:** a DAG with three tasks.
- **Act:** it runs.
- **Assert:** the openlineage prefix holds one object per start and complete event.

### LIN-02 — Assets show the dependency between DAGs

- **Arrange:** a producer DAG and a consumer DAG on one asset.
- **Act:** ga-de opens the asset view.
- **Assert:** the edge from producer to consumer is shown.
- **Timing:** record navigation timings in the report; a `@perf` assertion uses P95 over the nightly runs.

### LIN-03 — Lineage events match task instances

- **Arrange:** ten runs of a three-task DAG.
- **Act:** the events are counted.
- **Assert:** there are sixty events.

### LIN-04 — The receiver stores events when the switch is on

- **Arrange:** enable_openlineage_receiver is on.
- **Act:** a DAG runs.
- **Assert:** its events are rows in the lineage table.
- **And:** the S3 objects are still written.

### LIN-05 — Partitions older than 90 days are dropped

- **Arrange:** enable_openlineage_receiver is on.
- **And:** a partition 91 days old.
- **Act:** the retention job runs.
- **Assert:** that partition is gone.

### LIN-06 — Only S3 is written when the switch is off

- **Arrange:** enable_openlineage_receiver is off.
- **Act:** a DAG runs.
- **Assert:** no lineage row is written.
- **And:** the S3 objects are written.
