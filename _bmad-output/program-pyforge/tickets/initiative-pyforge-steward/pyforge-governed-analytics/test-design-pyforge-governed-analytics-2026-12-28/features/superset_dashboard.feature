# Planning artifact (bmad-tea-automate, spec only): acceptance criteria of Stories 236.1.
# Story 227.1 scaffolds this file into src/domains/pyforge-governed-analytics/tests/acceptance/features/.
@UJ_5
Feature: Dashboards
  As Lena, BI analyst
  I want dashboards behind my corporate login
  So that groups decide what I see

  @story_236_1 @P0 @e2e
  Scenario: SST-01 An analyst signs in and gets her role from groups
    Given user ga-bi in group ga-bi
    When ga-bi signs in to Superset
    Then the dashboard list is shown
    And her role is the one mapped from ga-bi

  @story_236_1 @P1 @perf @estate_only
  Scenario: SST-02 A dashboard loads faster from cache
    Given a dashboard on a sample dataset
    When ga-bi opens it twice
    Then the second load reads from the Redis cache

  @story_236_1 @P0 @security @negative
  Scenario: SST-03 Superset refuses a default secret key
    Given SUPERSET_SECRET_KEY unset
    When the Superset pod starts
    Then it exits with a message naming the key

  @story_236_1 @P1 @security @negative
  Scenario: SST-04 A user without the analysts group is refused
    Given user ga-none
    When ga-none signs in to Superset
    Then access is refused

  @story_236_1 @P1 @contract @ci_only
  Scenario: SST-05 The image takes Superset from PyPI and compiled parts from conda-forge
    Given the ga-superset image
    When its manifest is read
    Then apache-superset 6.1.0 comes from the PyPI remote
    And pyarrow, pillow and psycopg2 come from conda-forge
