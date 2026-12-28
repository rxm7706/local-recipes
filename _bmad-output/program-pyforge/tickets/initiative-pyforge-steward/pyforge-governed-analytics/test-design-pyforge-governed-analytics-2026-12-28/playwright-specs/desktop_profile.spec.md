---
title: "Playwright spec: The desktop developer profile"
status: draft
created: "2026-12-28"
feature: ../features/desktop_profile.feature
produced_by: "bmad-tea-automate (Murat), spec output only; no implementation"
---

# Playwright spec: The desktop developer profile

Journey UJ-12. The scenario text in `../features/desktop_profile.feature` binds; this file says how a pytest-playwright step implementation drives and observes it. Stack, tags and targets: architecture spine pyforge-governed-analytics:AD-13, pyforge-governed-analytics:AD-14, pyforge-governed-analytics:AD-15.

## Page objects and locators

- Page objects: DesktopHome, PortalHome, HubSpawner, AirflowHome, SupersetHome, LocalProviderSignIn.
- Entry: `http://localhost:8000/` (base URL from `--base-url`; the overlay supplies the domain).
- Locators, by the UX selector contract and roles only (no CSS paths, no XPath):
  - `profile-banner` (`role=status`)
  - `tile-<service>` with `data-state`
  - `denied`
  - sign-in form fields by label

## Fixtures

- `target` (`ci` | `microshift` | `deployed`), `base_url`, `browser_context` with a fresh storage state per scenario.
- `login_browser(user)`, `device_login(user)`, `client_token(client)` (pyforge-governed-analytics:AD-15); users `ga-ds`, `ga-ds2`, `ga-de`, `ga-bi`, `ga-ops`, `ga-none`.
- `flag(key, state)` sets a django-waffle switch or an environment flag through the admin API on `ci`/`microshift`; on `deployed` it only reads the state and skips scenarios whose state differs.
- `axe(page)` runs axe-playwright-python with WCAG 2.2 AA rules and fails on serious or critical findings.
- On failure: trace, screenshot and HAR kept in the run's report folder.

## Scenarios

| Id | Story | Tags | Targets |
|---|---|---|---|
| DSK-01 | 239.1 | `@P0 @contract` | ci, microshift, deployed, local |
| DSK-02 | 239.1 | `@P0 @contract @negative` | ci, microshift, deployed, local |
| DSK-03 | 239.1 | `@P1 @contract @negative @ci_only` | ci |
| DSK-04 | 239.2 | `@P0 @integration @local_only` | local |
| DSK-05 | 239.2 | `@P1 @integration @negative @local_only` | local |
| DSK-06 | 239.2 | `@P1 @e2e @local_only` | local |
| DSK-07 | 239.2 | `@P2 @integration @local_only` | local |
| DSK-08 | 239.2 | `@P1 @security @local_only` | local |
| DSK-09 | 239.3 | `@P0 @integration @local_only` | local |
| DSK-10 | 239.3 | `@P1 @integration @local_only` | local |
| DSK-11 | 239.3 | `@P2 @integration @local_only` | local |
| DSK-12 | 239.4 | `@P0 @integration @local_only` | local |
| DSK-13 | 239.4 | `@P0 @e2e @local_only` | local |
| DSK-14 | 239.4 | `@P1 @contract @ci_only` | ci |
| DSK-15 | 239.5 | `@P0 @e2e @flag_off @local_only` | local |
| DSK-16 | 239.5 | `@P0 @e2e @flag_on @local_only` | local |
| DSK-17 | 239.5 | `@P0 @security @negative @flag_on` | ci, microshift, deployed, local |
| DSK-18 | 239.5 | `@P1 @security @negative @flag_on @local_only` | local |
| DSK-19 | 239.6 | `@P0 @integration @local_only` | local |
| DSK-20 | 239.6 | `@P1 @integration @local_only` | local |
| DSK-21 | 239.6 | `@P1 @integration @local_only` | local |
| DSK-22 | 239.6 | `@P1 @integration @negative @local_only` | local |
| DSK-23 | 239.7 | `@P0 @unit @ci_only` | ci |
| DSK-24 | 239.7 | `@P1 @perf @local_only` | local |
| DSK-25 | 239.7 | `@P1 @integration @local_only` | local |
| DSK-26 | 239.8 | `@P1 @contract @ci_only` | ci |
| DSK-27 | 239.8 | `@P2 @contract @ci_only` | ci |

### DSK-01 — Every service reads its backing services from settings

- **Arrange:** the desktop settings and the reference estate settings.
- **Act:** each service's configuration is loaded with each.
- **Assert:** its database, cache, storage, lineage transport and sign-in come from the settings keys.
- **And:** no module outside the settings package branches on the profile.

### DSK-02 — A desktop-only setting outside the desktop profile stops the service

- **Arrange:** GA_PROFILE is estate and DATABASE_URL names a SQLite file.
- **Act:** the portal starts.
- **Assert:** it exits non-zero.
- **And:** the message names DATABASE_URL.
- **Evidence:** the final response status and the absence of a stack trace in the body.

### DSK-03 — An overlay that carries a desktop key is refused

- **Arrange:** the reference overlay with AUTH_MODE set to dummy.
- **Act:** `make verify` runs.
- **Assert:** it exits non-zero.
- **And:** it names AUTH_MODE and the overlay file.
- **Evidence:** the final response status and the absence of a stack trace in the body.

### DSK-04 — dev-init and dev-up bring every service up from a fresh clone

- **Arrange:** a fresh clone on a computer whose only added program is pixi.
- **Act:** the developer runs `pixi run dev-init` and then `pixi run dev-up`.
- **Assert:** the portal, the hub, Airflow, Superset and nebi each pass their readiness probe on localhost.
- **And:** the time from clone to ready is at most 30 minutes.

### DSK-05 — A port already in use stops dev-up and names the port

- **Arrange:** another program listens on the hub's port.
- **Act:** the developer runs `pixi run dev-up`.
- **Assert:** dev-up exits non-zero.
- **And:** the message names the port and the service that needs it.
- **Evidence:** the final response status and the absence of a stack trace in the body.

### DSK-06 — The front door routes each service and shows the desktop banner

- **Arrange:** every desktop service is up.
- **Act:** the developer opens http://localhost:8000/.
- **Assert:** the portal home shows the banner "Desktop profile: not the estate".
- **And:** /hub/, /airflow/ and /superset/ each answer.
- **Timing:** record navigation timings in the report; a `@perf` assertion uses P95 over the nightly runs.

### DSK-07 — dev-reset returns the computer to a fresh clone

- **Arrange:** the desktop profile has run.
- **Act:** the developer runs `pixi run dev-reset --yes`.
- **Assert:** the .ga-dev folder is gone and no desktop process is left.
- **And:** `pixi run dev-init` succeeds again.

### DSK-08 — No desktop service listens beyond localhost

- **Arrange:** every desktop service is up.
- **Act:** the listening sockets of the profile's processes are read.
- **Assert:** each is bound to 127.0.0.1.
- **Evidence:** the final response status and the absence of a stack trace in the body.

### DSK-09 — pixi solves a local package from the folder channel

- **Arrange:** a package built into .ga-dev/channel and indexed by rattler-index.
- **Act:** a desktop environment is solved.
- **Assert:** the package comes from the folder channel.

### DSK-10 — Stores write to the local folder through fsspec

- **Arrange:** STORAGE_URL is a file URL under .ga-dev/store.
- **Act:** a notebook is saved and an Airflow task writes its log.
- **Assert:** both files are under the store folder.

### DSK-11 — The S3 path runs against moto when parity is asked

- **Arrange:** moto_server is started by `pixi run dev-up moto` and STORAGE_URL names its bucket.
- **Act:** the same notebook and log are written.
- **Assert:** both objects are in the moto bucket.

### DSK-12 — Each service migrates an empty SQLite file

- **Arrange:** an empty .ga-dev/data folder.
- **Act:** `pixi run dev-init` runs.
- **Assert:** Django, JupyterHub, Airflow and Superset each report their schema at head.
- **And:** each SQLite file is in WAL mode.

### DSK-13 — Each service passes its smoke check on SQLite

- **Arrange:** every desktop service is up.
- **Act:** the smoke journey opens the portal, starts a server, triggers the example DAG and opens a dashboard.
- **Assert:** each step succeeds.
- **Timing:** record navigation timings in the report; a `@perf` assertion uses P95 over the nightly runs.

### DSK-14 — The developer guide states each SQLite limit

- **Arrange:** the limits that research Q9 records.
- **Act:** the docs check reads the developer guide.
- **Assert:** it finds one line per service naming its limit and the estate-only scenario that covers it.

### DSK-15 — Dummy sign-in opens every service as the seeded admin when the switch is off

- **Arrange:** enable_portal_local_oidc_provider is off.
- **Act:** the developer opens the portal, the hub, Airflow and Superset.
- **Assert:** each signs the seeded admin in.
- **And:** no request goes to an OIDC endpoint.
- **Timing:** record navigation timings in the report; a `@perf` assertion uses P95 over the nightly runs.

### DSK-16 — The portal signs a developer in to hub, Airflow and Superset when the switch is on

- **Arrange:** enable_portal_local_oidc_provider is on and the test identities are seeded.
- **Act:** ga-ds signs in at the portal and opens the hub, Airflow and Superset.
- **Assert:** each shows ga-ds signed in without a second sign-in.
- **And:** Superset gives ga-ds the role that the ds group maps to.
- **Timing:** record navigation timings in the report; a `@perf` assertion uses P95 over the nightly runs.

### DSK-17 — The local provider refuses to run outside the desktop profile

- **Arrange:** GA_PROFILE is estate and enable_portal_local_oidc_provider is on.
- **Act:** the portal starts.
- **Assert:** it exits non-zero.
- **And:** the message names enable_portal_local_oidc_provider.
- **Evidence:** the final response status and the absence of a stack trace in the body.

### DSK-18 — A user in no group sees the denied page through the local provider

- **Arrange:** enable_portal_local_oidc_provider is on.
- **Act:** ga-none signs in and opens the hub.
- **Assert:** the denied page names the group that grants access.
- **Evidence:** the final response status and the absence of a stack trace in the body.

### DSK-19 — A CLI-triggered DAG runs on LocalExecutor from the local bundle

- **Arrange:** the example DAG in deploy/desktop/dags.
- **Act:** the developer runs `airflow dags trigger ga_example`.
- **Assert:** the run succeeds.
- **And:** its executor is LocalExecutor and its bundle is the local dags folder.

### DSK-20 — Each task writes one lineage event to the local folder

- **Arrange:** LINEAGE_TRANSPORT is file.
- **Act:** the example DAG runs.
- **Assert:** the lineage folder holds one file per task event.
- **And:** their count equals the run's task instances.

### DSK-21 — The AutoSys proxy pointed at local Airflow starts one run per key

- **Arrange:** the AutoSys proxy runs on the desktop with its bridge switch on.
- **Act:** two triggers with Idempotency-Key DEV.1 are posted.
- **Assert:** one DAG run starts.
- **And:** both responses carry the same run id.

### DSK-22 — PostgreSQL-only features stay off on SQLite

- **Arrange:** the desktop profile on SQLite.
- **Act:** enable_pg_git_remote is switched on.
- **Assert:** the portal refuses the switch.
- **And:** the message says the feature needs PostgreSQL.
- **Evidence:** the final response status and the absence of a stack trace in the body.

### DSK-23 — The local target deselects every estate-only scenario and lists it

- **Arrange:** the acceptance suite.
- **Act:** it is collected with `--target local`.
- **Assert:** no scenario tagged estate_only, admission, chaos, deployed_only or ci_only is selected.
- **And:** the report lists each deselected id with its reason.

### DSK-24 — The desktop stays inside 8 GB with every service and one notebook

- **Arrange:** every desktop service is up and ga-ds runs one notebook server.
- **Act:** the resident memory of process-compose's processes is summed.
- **Assert:** it is at most 8 GB.
- **And:** with only the portal and the hub up it is at most 4 GB.
- **Timing:** record navigation timings in the report; a `@perf` assertion uses P95 over the nightly runs.

### DSK-25 — The local suite finishes inside the inner-loop budget

- **Arrange:** every desktop service is up.
- **Act:** the developer runs `pixi run dev-test`.
- **Assert:** it ends within 10 minutes.
- **And:** it writes a JUnit report.

### DSK-26 — Every command in the developer guide runs as written

- **Arrange:** the developer guide's commands marked runnable.
- **Act:** the docs job runs them in a fresh clone.
- **Assert:** each exits 0.

### DSK-27 — The guide says why Windows runs through WSL2

- **Arrange:** the developer guide.
- **Act:** the docs check reads its platform section.
- **Assert:** it says that JupyterHub and Airflow do not support native Windows.
- **And:** it links the WSL2 set-up steps.
