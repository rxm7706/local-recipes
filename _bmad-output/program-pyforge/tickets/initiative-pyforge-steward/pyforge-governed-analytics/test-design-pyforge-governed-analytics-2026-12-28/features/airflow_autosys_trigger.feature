# Planning artifact (bmad-tea-automate, spec only): acceptance criteria of Stories 234.1, 234.4.
# Story 227.1 scaffolds this file into src/domains/pyforge-governed-analytics/tests/acceptance/features/.
@UJ_4
Feature: Pipelines started by AutoSys
  As Dev, data engineer
  I want DAGs that AutoSys starts
  So that there is one enterprise clock

  @story_234_1 @P0 @integration @estate_only
  Scenario: AFL-01 Tasks run in compute as workload-runner
    Given the Airflow control plane in platform-core
    When a DAG run starts
    Then each task pod runs in platform-compute as workload-runner

  @story_234_1 @P0 @integration @estate_only
  Scenario: AFL-02 DAGs load from the archive bundle
    Given a DAG archive published by CI to the dags prefix
    When the dag-processor refreshes the bundle
    Then the DAG appears at the archive's version
    And the bundle's configuration holds no credential

  @story_234_1 @P0 @contract @negative @ci_only
  Scenario: AFL-03 A DAG with its own schedule fails the lint
    Given a DAG that declares a cron schedule
    When the bundle lint runs
    Then it exits non-zero
    And it names the DAG

  @story_234_1 @P0 @e2e @estate_only
  Scenario: AFL-04 A data engineer signs in to Airflow through the gateway
    Given user ga-de
    When ga-de opens the Airflow route
    Then the DAG list is shown

  @story_234_1 @P1 @security @negative
  Scenario: AFL-05 A user without the pipelines group is refused
    Given user ga-bi
    When ga-bi opens the Airflow route
    Then the gateway answers 403

  @story_234_4 @P0 @integration @estate_only
  Scenario: AFL-06 An AutoSys HTTP job starts one DAG run
    Given a client-credentials token for ga-scheduler
    When the job posts to /api/v2/dags/{id}/dagRuns
    Then one run starts
    And the response holds its run id

  @story_234_4 @P0 @security @negative @estate_only
  Scenario: AFL-07 A bad trigger token starts nothing
    Given a missing, an expired and a wrong-group token
    When each posts a DAG run
    Then the answers are 401, 401 and 403
    And no run starts

  @story_234_4 @P1 @contract
  Scenario: AFL-08 AutoSys reads the end state of a run
    Given a finished run
    When the poll job gets the run
    Then its state field matches the job's success criteria
