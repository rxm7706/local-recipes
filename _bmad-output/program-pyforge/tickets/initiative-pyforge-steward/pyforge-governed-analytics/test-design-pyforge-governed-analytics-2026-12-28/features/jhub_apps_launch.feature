# Planning artifact (bmad-tea-automate, spec only): acceptance criteria of Stories 233.2.
# Story 227.1 scaffolds this file into src/domains/pyforge-governed-analytics/tests/acceptance/features/.
@UJ_3
Feature: Published apps
  As Priya, data scientist
  I want to publish an app to my group
  So that colleagues use my work

  @story_233_2 @P0 @e2e
  Scenario: APP-01 A published app is opened by a colleague in the group
    Given ga-ds's running server
    When ga-ds publishes a Panel app shared with group ds
    And ga-ds2 opens it
    Then the app loads for ga-ds2

  @story_233_2 @P0 @security @estate_only
  Scenario: APP-02 Public sharing is absent in the estate
    Given the estate overlay
    When ga-ds opens the share panel of an app
    Then only groups can be chosen
    And no public option is shown

  @story_233_2 @P1 @security @negative
  Scenario: APP-03 A user outside the group cannot open the app
    Given an app shared with group ds
    When ga-bi opens its URL
    Then access is refused

  @story_233_2 @P2 @a11y
  Scenario: APP-04 The themed hub pages meet WCAG 2.2 AA
    Given the theme installed
    When axe scans the home, spawner and apps pages
    Then there is no serious or critical violation
