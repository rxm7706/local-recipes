# Planning artifact (bmad-tea-automate, spec only): acceptance criteria of Stories 235.1.
# Story 227.1 scaffolds this file into src/domains/pyforge-governed-analytics/tests/acceptance/features/.
@UJ_4
Feature: AutoSys trigger proxy
  As Dev, data engineer
  I want retries that start one run
  So that AutoSys retries are safe

  @story_235_1 @P1 @integration @flag_on
  Scenario: ASP-01 A keyed trigger starts one run
    Given enable_autosys_trigger_bridge is on
    When AutoSys posts a trigger with Idempotency-Key JOB.1
    Then one run starts
    And the response holds its run id

  @story_235_1 @P1 @integration @flag_on
  Scenario: ASP-02 A retried key starts nothing new
    Given a run started with Idempotency-Key JOB.1
    When AutoSys posts again with JOB.1
    Then the response holds the same run id
    And no second run starts

  @story_235_1 @P1 @contract @flag_on
  Scenario: ASP-03 Status comes back in the form AutoSys reads
    Given a finished run started through the proxy
    When AutoSys calls the status route
    Then the body has the state field its success criteria read

  @story_235_1 @P1 @integration @flag_off
  Scenario: ASP-04 The proxy is absent when the switch is off
    Given enable_autosys_trigger_bridge is off
    When AutoSys posts a trigger
    Then the response is 404

  @story_235_1 @P2 @contract @negative @flag_on
  Scenario: ASP-05 A trigger without a key is refused
    Given enable_autosys_trigger_bridge is on
    When AutoSys posts without an Idempotency-Key
    Then the response is 400
