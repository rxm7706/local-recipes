---
title: "Playwright spec: Pipelines started by AutoSys"
status: draft
created: "2026-12-28"
feature: ../features/airflow_autosys_trigger.feature
produced_by: "bmad-tea-automate (Murat), spec output only; no implementation"
---

# Playwright spec: Pipelines started by AutoSys

Journey UJ-4. The scenario text in `../features/airflow_autosys_trigger.feature` binds; this file says how a pytest-playwright step implementation drives and observes it. Stack, tags and targets: architecture spine pyforge-governed-analytics:AD-13, pyforge-governed-analytics:AD-14, pyforge-governed-analytics:AD-15.

## Page objects and locators

- Page objects: AirflowHome.
- Entry: `https://airflow.<domain>/` (base URL from `--base-url`; the overlay supplies the domain).
- Locators, by the UX selector contract and roles only (no CSS paths, no XPath):
  - DAG list by role `table`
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
| AFL-01 | 234.1 | `@P0 @integration @estate_only` | ci, microshift, deployed |
| AFL-02 | 234.1 | `@P0 @integration @estate_only` | ci, microshift, deployed |
| AFL-03 | 234.1 | `@P0 @contract @negative @ci_only` | ci |
| AFL-04 | 234.1 | `@P0 @e2e @estate_only` | ci, microshift, deployed |
| AFL-05 | 234.1 | `@P1 @security @negative` | ci, microshift, deployed, local |
| AFL-06 | 234.4 | `@P0 @integration @estate_only` | ci, microshift, deployed |
| AFL-07 | 234.4 | `@P0 @security @negative @estate_only` | ci, microshift, deployed |
| AFL-08 | 234.4 | `@P1 @contract` | ci, microshift, deployed, local |

### AFL-01 — Tasks run in compute as workload-runner

- **Arrange:** the Airflow control plane in platform-core.
- **Act:** a DAG run starts.
- **Assert:** each task pod runs in platform-compute as workload-runner.

### AFL-02 — DAGs load from the archive bundle

- **Arrange:** a DAG archive published by CI to the dags prefix.
- **Act:** the dag-processor refreshes the bundle.
- **Assert:** the DAG appears at the archive's version.
- **And:** the bundle's configuration holds no credential.

### AFL-03 — A DAG with its own schedule fails the lint

- **Arrange:** a DAG that declares a cron schedule.
- **Act:** the bundle lint runs.
- **Assert:** it exits non-zero.
- **And:** it names the DAG.
- **Evidence:** the final response status and the absence of a stack trace in the body.

### AFL-04 — A data engineer signs in to Airflow through the gateway

- **Arrange:** user ga-de.
- **Act:** ga-de opens the Airflow route.
- **Assert:** the DAG list is shown.
- **Timing:** record navigation timings in the report; a `@perf` assertion uses P95 over the nightly runs.

### AFL-05 — A user without the pipelines group is refused

- **Arrange:** user ga-bi.
- **Act:** ga-bi opens the Airflow route.
- **Assert:** the gateway answers 403.
- **Evidence:** the final response status and the absence of a stack trace in the body.

### AFL-06 — An AutoSys HTTP job starts one DAG run

- **Arrange:** a client-credentials token for ga-scheduler.
- **Act:** the job posts to /api/v2/dags/{id}/dagRuns.
- **Assert:** one run starts.
- **And:** the response holds its run id.

### AFL-07 — A bad trigger token starts nothing

- **Arrange:** a missing, an expired and a wrong-group token.
- **Act:** each posts a DAG run.
- **Assert:** the answers are 401, 401 and 403.
- **And:** no run starts.
- **Evidence:** the final response status and the absence of a stack trace in the body.

### AFL-08 — AutoSys reads the end state of a run

- **Arrange:** a finished run.
- **Act:** the poll job gets the run.
- **Assert:** its state field matches the job's success criteria.
