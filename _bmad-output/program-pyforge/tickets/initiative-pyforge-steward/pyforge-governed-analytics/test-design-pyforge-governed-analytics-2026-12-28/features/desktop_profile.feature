# Planning artifact (bmad-tea-automate, spec only): acceptance criteria of Stories 239.1, 239.2, 239.3, 239.4, 239.5, 239.6, 239.7, 239.8.
# Story 227.1 scaffolds this file into src/domains/pyforge-governed-analytics/tests/acceptance/features/.
@UJ_12
Feature: The desktop developer profile
  As Desi, product developer
  I want every service on my own computer from pixi alone
  So that I build, test and refine before the estate

  @story_239_1 @P0 @contract
  Scenario: DSK-01 Every service reads its backing services from settings
    Given the desktop settings and the reference estate settings
    When each service's configuration is loaded with each
    Then its database, cache, storage, lineage transport and sign-in come from the settings keys
    And no module outside the settings package branches on the profile

  @story_239_1 @P0 @contract @negative
  Scenario: DSK-02 A desktop-only setting outside the desktop profile stops the service
    Given GA_PROFILE is estate and DATABASE_URL names a SQLite file
    When the portal starts
    Then it exits non-zero
    And the message names DATABASE_URL

  @story_239_1 @P1 @contract @negative @ci_only
  Scenario: DSK-03 An overlay that carries a desktop key is refused
    Given the reference overlay with AUTH_MODE set to dummy
    When `make verify` runs
    Then it exits non-zero
    And it names AUTH_MODE and the overlay file

  @story_239_2 @P0 @integration @local_only
  Scenario: DSK-04 dev-init and dev-up bring every service up from a fresh clone
    Given a fresh clone on a computer whose only added program is pixi
    When the developer runs `pixi run dev-init` and then `pixi run dev-up`
    Then the portal, the hub, Airflow, Superset and nebi each pass their readiness probe on localhost
    And the time from clone to ready is at most 30 minutes

  @story_239_2 @P1 @integration @negative @local_only
  Scenario: DSK-05 A port already in use stops dev-up and names the port
    Given another program listens on the hub's port
    When the developer runs `pixi run dev-up`
    Then dev-up exits non-zero
    And the message names the port and the service that needs it

  @story_239_2 @P1 @e2e @local_only
  Scenario: DSK-06 The front door routes each service and shows the desktop banner
    Given every desktop service is up
    When the developer opens http://localhost:8000/
    Then the portal home shows the banner "Desktop profile: not the estate"
    And /hub/, /airflow/ and /superset/ each answer

  @story_239_2 @P2 @integration @local_only
  Scenario: DSK-07 dev-reset returns the computer to a fresh clone
    Given the desktop profile has run
    When the developer runs `pixi run dev-reset --yes`
    Then the .ga-dev folder is gone and no desktop process is left
    And `pixi run dev-init` succeeds again

  @story_239_2 @P1 @security @local_only
  Scenario: DSK-08 No desktop service listens beyond localhost
    Given every desktop service is up
    When the listening sockets of the profile's processes are read
    Then each is bound to 127.0.0.1

  @story_239_3 @P0 @integration @local_only
  Scenario: DSK-09 pixi solves a local package from the folder channel
    Given a package built into .ga-dev/channel and indexed by rattler-index
    When a desktop environment is solved
    Then the package comes from the folder channel

  @story_239_3 @P1 @integration @local_only
  Scenario: DSK-10 Stores write to the local folder through fsspec
    Given STORAGE_URL is a file URL under .ga-dev/store
    When a notebook is saved and an Airflow task writes its log
    Then both files are under the store folder

  @story_239_3 @P2 @integration @local_only
  Scenario: DSK-11 The S3 path runs against moto when parity is asked
    Given moto_server is started by `pixi run dev-up moto` and STORAGE_URL names its bucket
    When the same notebook and log are written
    Then both objects are in the moto bucket

  @story_239_4 @P0 @integration @local_only
  Scenario: DSK-12 Each service migrates an empty SQLite file
    Given an empty .ga-dev/data folder
    When `pixi run dev-init` runs
    Then Django, JupyterHub, Airflow and Superset each report their schema at head
    And each SQLite file is in WAL mode

  @story_239_4 @P0 @e2e @local_only
  Scenario: DSK-13 Each service passes its smoke check on SQLite
    Given every desktop service is up
    When the smoke journey opens the portal, starts a server, triggers the example DAG and opens a dashboard
    Then each step succeeds

  @story_239_4 @P1 @contract @ci_only
  Scenario: DSK-14 The developer guide states each SQLite limit
    Given the limits that research Q9 records
    When the docs check reads the developer guide
    Then it finds one line per service naming its limit and the estate-only scenario that covers it

  @story_239_5 @P0 @e2e @flag_off @local_only
  Scenario: DSK-15 Dummy sign-in opens every service as the seeded admin when the switch is off
    Given enable_portal_local_oidc_provider is off
    When the developer opens the portal, the hub, Airflow and Superset
    Then each signs the seeded admin in
    And no request goes to an OIDC endpoint

  @story_239_5 @P0 @e2e @flag_on @local_only
  Scenario: DSK-16 The portal signs a developer in to hub, Airflow and Superset when the switch is on
    Given enable_portal_local_oidc_provider is on and the test identities are seeded
    When ga-ds signs in at the portal and opens the hub, Airflow and Superset
    Then each shows ga-ds signed in without a second sign-in
    And Superset gives ga-ds the role that the ds group maps to

  @story_239_5 @P0 @security @negative @flag_on
  Scenario: DSK-17 The local provider refuses to run outside the desktop profile
    Given GA_PROFILE is estate and enable_portal_local_oidc_provider is on
    When the portal starts
    Then it exits non-zero
    And the message names enable_portal_local_oidc_provider

  @story_239_5 @P1 @security @negative @flag_on @local_only
  Scenario: DSK-18 A user in no group sees the denied page through the local provider
    Given enable_portal_local_oidc_provider is on
    When ga-none signs in and opens the hub
    Then the denied page names the group that grants access

  @story_239_6 @P0 @integration @local_only
  Scenario: DSK-19 A CLI-triggered DAG runs on LocalExecutor from the local bundle
    Given the example DAG in deploy/desktop/dags
    When the developer runs `airflow dags trigger ga_example`
    Then the run succeeds
    And its executor is LocalExecutor and its bundle is the local dags folder

  @story_239_6 @P1 @integration @local_only
  Scenario: DSK-20 Each task writes one lineage event to the local folder
    Given LINEAGE_TRANSPORT is file
    When the example DAG runs
    Then the lineage folder holds one file per task event
    And their count equals the run's task instances

  @story_239_6 @P1 @integration @local_only
  Scenario: DSK-21 The AutoSys proxy pointed at local Airflow starts one run per key
    Given the AutoSys proxy runs on the desktop with its bridge switch on
    When two triggers with Idempotency-Key DEV.1 are posted
    Then one DAG run starts
    And both responses carry the same run id

  @story_239_6 @P1 @integration @negative @local_only
  Scenario: DSK-22 PostgreSQL-only features stay off on SQLite
    Given the desktop profile on SQLite
    When enable_pg_git_remote is switched on
    Then the portal refuses the switch
    And the message says the feature needs PostgreSQL

  @story_239_7 @P0 @unit @ci_only
  Scenario: DSK-23 The local target deselects every estate-only scenario and lists it
    Given the acceptance suite
    When it is collected with `--target local`
    Then no scenario tagged estate_only, admission, chaos, deployed_only or ci_only is selected
    And the report lists each deselected id with its reason

  @story_239_7 @P1 @perf @local_only
  Scenario: DSK-24 The desktop stays inside 8 GB with every service and one notebook
    Given every desktop service is up and ga-ds runs one notebook server
    When the resident memory of process-compose's processes is summed
    Then it is at most 8 GB
    And with only the portal and the hub up it is at most 4 GB

  @story_239_7 @P1 @integration @local_only
  Scenario: DSK-25 The local suite finishes inside the inner-loop budget
    Given every desktop service is up
    When the developer runs `pixi run dev-test`
    Then it ends within 10 minutes
    And it writes a JUnit report

  @story_239_8 @P1 @contract @ci_only
  Scenario: DSK-26 Every command in the developer guide runs as written
    Given the developer guide's commands marked runnable
    When the docs job runs them in a fresh clone
    Then each exits 0

  @story_239_8 @P2 @contract @ci_only
  Scenario: DSK-27 The guide says why Windows runs through WSL2
    Given the developer guide
    When the docs check reads its platform section
    Then it says that JupyterHub and Airflow do not support native Windows
    And it links the WSL2 set-up steps
