# Planning artifact (bmad-tea-automate, spec only): acceptance criteria of Stories 233.1.
# Story 227.1 scaffolds this file into src/domains/pyforge-governed-analytics/tests/acceptance/features/.
@UJ_2
Feature: Notebook spawn
  As Priya, data scientist
  I want a running kernel on a pinned environment
  So that I start work in minutes

  @story_233_1 @P0 @e2e @estate_only
  Scenario: HUB-01 A data scientist gets a running kernel in five minutes
    Given ga-ds and a warm node
    When ga-ds signs in to JupyterHub and starts a server
    Then JupyterLab opens with a running kernel
    And the time from sign-in is recorded and is at most 300 seconds at P95

  @story_233_1 @P0 @security @estate_only
  Scenario: HUB-02 A notebook pod cannot reach the Kubernetes API
    Given ga-ds's running server
    When a cell calls the Kubernetes API
    Then the pod runs in platform-compute as workload-runner
    And the call fails

  @story_233_1 @P0 @chaos
  Scenario: HUB-03 A hub restart keeps the session
    Given ga-ds's running server with an open notebook
    When the hub pod is deleted
    Then the notebook keeps executing cells through the proxy

  @story_233_1 @P1 @security @negative @estate_only
  Scenario: HUB-04 An unverified email is never the identity
    Given a token whose email matches another user and email_verified is false
    When the user signs in
    Then the hub names the user by the subject claim

  @story_233_1 @P1 @security @negative
  Scenario: HUB-05 A user in no allowed group cannot start a server
    Given user ga-none
    When ga-none signs in to JupyterHub
    Then the hub refuses with a page naming the group
