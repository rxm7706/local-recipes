---
title: "Test framework architecture: pyforge-governed-analytics"
status: draft
created: "2026-12-28"
updated: "2026-12-28"
produced_by: "bmad-tea-framework (Murat), spec only; Story 227.1 builds it"
sources:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
---

# Test framework architecture

The spec Story 227.1 builds. Decisions: pyforge-governed-analytics:AD-13 (stack), pyforge-governed-analytics:AD-14 (targets), pyforge-governed-analytics:AD-15 (identities). Nothing here is implemented in this
planning PR.

## Why this stack (the ADR in short)

| Option | For | Against | Verdict |
|---|---|---|---|
| Python: pytest + pytest-bdd 9 + pytest-playwright | one language with the product; one lock; pytest markers drive tags; fixtures shared with unit tests | no built-in retries, sharding or visual diffs | **chosen**; retries by `pytest-rerunfailures`, parallel by `pytest-xdist`, no visual diffs in v1 |
| TypeScript: playwright-bdd + Playwright Test | retries, sharding, trace viewer, visual diffs built in | second toolchain and lock; npm through JFrog; steps cannot share Python fixtures | kept for a later ADR if visual diffs become required |
| behave + Playwright | mature Gherkin runner | outside pytest; separate fixtures and reporting | rejected |

Sources: research Q8 (Playwright Python vs Node runner; pytest-bdd 9.0; playwright-bdd), party-mode takeaway 1.

## Layout

```text
src/domains/pyforge-governed-analytics/tests/
├── conftest.py                 # targets, base URL, identities, flag fixture, axe fixture, report hooks
├── pytest.ini                  # markers registered; --strict-markers; bdd_features_base_dir
├── unit/                       # plain pytest, per package
├── contract/                   # locks, manifests, overlay schema, AutoSys status form
├── acceptance/
│   ├── features/               # the 21 .feature files from the test design, including desktop_profile.feature, copied verbatim
│   ├── steps/                  # one module per feature: test_<feature>.py with scenarios() and step defs
│   ├── pages/                  # page objects (PortalHome, InventoryPage, AdminFlags, HubSpawner, AppsLauncher,
│   │                           #   AirflowHome, SupersetHome, NebiHome, DeniedPage, DeviceApproval, ProvenancePage)
│   └── support/                # auth.py (login_browser, device_login, client_token), flags.py, k8s.py, s3.py, timing.py
├── admission/                  # render + apply in a client test namespace on a real cluster; policy checks (fixed UID, capabilities, cluster kinds)
├── perf/                       # k6 scripts (spawn, inventory, trigger) and thresholds from NFR-3
└── fixtures/                   # keycloak realm export, sample data, DAGs, app, notebook, skill
```

## Configuration

- **Markers** registered in `pytest.ini` with `--strict-markers`: `story_<epic>_<n>` (generated list), `P0`–`P3`, the nine levels,
  `negative`, `flag_on`, `flag_off`, `ci_only`, `deployed_only`, `local_only`, `estate_only`, `mutating`, and `UJ_<n>`. pytest-bdd turns each Gherkin tag into a
  marker.
- **Tag check** (HAR-02): a collection hook fails the run when a scenario lacks a `story_*`, a priority or a level marker, or has a
  flag marker on a Story without a flag.
- **Options:** `--target {ci,microshift,deployed-test,deployed,local}`, `--base-url`, `--allow-mutation`, `--browser {chromium,firefox}`,
  `--reruns N` (from pytest-rerunfailures), `-n auto` (xdist; acceptance on `deployed` runs with `-n 4` at most).
- **Selection by target:** `ci_only` scenarios skip on other targets; `deployed_only` skip off `deployed`; `local_only` skip off
  `local`; on `local`, `estate_only`, `admission`, `chaos`, `deployed_only` and `ci_only` are deselected and listed in the report
  (DSK-23); `local` runs without xdist (SQLite); `mutating` skip unless `--allow-mutation`.

## Page objects

Each page object takes a Playwright `Page`, exposes intent methods (`open()`, `tiles()`, `tile(service)`, `mismatch_rows()`), and
locates only by `data-testid` from the UX selector contract or by role and accessible name. A page object never asserts; steps assert.
Upstream UIs (Airflow, Superset, JupyterLab, nebi) are located by role and name only, so an upstream upgrade breaks a page object, not
fifty steps.

## Authentication helpers (pyforge-governed-analytics:AD-15)

- `login_browser(page, user)`: follows the redirect to the IdP, fills the form by label, returns to the app; caches storage state per
  user per run.
- `device_login(user)`: starts the device grant, opens the verification URL in a second context, approves as the user, returns the
  CLI's tokens.
- `client_token(client)`: client-credentials grant; returns the access token and its decoded claims for assertions.
- On `ci`/`microshift` the IdP is the Keycloak realm; on `deployed` and `deployed-test` the issuer and secrets come from the runner's environment
  (`GA_TEST_*`), never from the tree. On `local`, option A is dummy sign-in; option B uses the portal's local OIDC provider.

## Targets and environments (pyforge-governed-analytics:AD-14)

| Target | Cluster | IdP | Backing services | Used by |
|---|---|---|---|---|
| `ci` | none, or kind for API-level checks | Keycloak container | PostgreSQL, Redis, MinIO containers | G1 |
| `microshift` | client test namespace on a real cluster, `restricted-v2` enforced; CI starts no privileged container | Keycloak in-cluster | same containers | G1 admission, G3 nightly |
| `deployed-test` | the estate's test namespace | corporate IdP, test users | managed services, test DBs and buckets | G5 admission, mutating runs |
| `deployed` | the estate | corporate IdP, test users | managed services | G5 post-deploy |
| `local` | none: the desktop profile on `localhost` (pyforge-governed-analytics:AD-25) | dummy sign-in (option A) or the portal's local OIDC provider (option B), with the seeded identities | SQLite, local caches, folders, optional moto | G0 inner loop, the `desktop` CI job |

The CI-only containers (Keycloak, MinIO, PostgreSQL, Redis) come from the internal registry mirror and are never part of
any overlay (INV-4 holds for the product). CI starts no privileged container and does not start MicroShift.

## CI pipeline (spec)

| Job | Trigger | Steps | Gate |
|---|---|---|---|
| `verify` | PR | `make verify` | G1 |
| `unit-contract` | PR | `pytest tests/unit tests/contract` | G1 |
| `acceptance-ci` | PR | start Keycloak + services; `acceptance --target ci -m "P0 or P1"` | G1 |
| `admission` | PR | render each overlay; apply in the client test namespace; check; start no privileged container | G1 |
| `nightly` | schedule | `--target microshift -m "P0 or P1 or P2" --reruns 1`; k6 | G3 |
| `release-trace` | tag | bmad-tea-trace gate over the JUnit results | G4 |
| `post-deploy` | after `make deploy` | `--target deployed -m "P0 and not mutating"` | G5 |
| `desktop` | PR touching E14 (ubuntu-latest, macos-latest) | `dev-init`; `dev-up` in the background; `dev-test`; footprint probe | G0 |

## Reporting and flake policy

JUnit XML and an HTML report per run, each result with its markers; Playwright traces, screenshots and HAR for failures; a flake report
listing every scenario that passed on retry. Flake rate above 2% over 7 nightly runs freezes new scenarios until fixed (PRD
counter-metric). A quarantined scenario keeps running and is reported, never deleted.

## Test data management

Fixtures create data with the prefix `ga-test-<run>` and remove it at teardown; `deployed` read-only scenarios use seeded data that the
operator approves once (a sample dataset, a sample DAG, a sample dashboard).
