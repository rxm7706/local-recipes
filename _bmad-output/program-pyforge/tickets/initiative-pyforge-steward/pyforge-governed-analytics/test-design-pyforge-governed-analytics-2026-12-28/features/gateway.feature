# Planning artifact (bmad-tea-automate, spec only): acceptance criteria of Stories 229.1.
# Story 227.1 scaffolds this file into src/domains/pyforge-governed-analytics/tests/acceptance/features/.
@UJ_11
Feature: The OIDC gateway
  As Priya, data scientist
  I want routes that know my groups
  So that I sign in once and see what I may use

  @story_229_1 @P0 @e2e @estate_only
  Scenario: GW-01 A browser in an allowed group passes the gateway
    Given user ga-ds in an allowed group
    When ga-ds opens the nebi route
    Then the browser goes to the IdP and back
    And the nebi page loads

  @story_229_1 @P0 @integration @estate_only
  Scenario: GW-02 An API client with a bearer token passes
    Given a valid access token for ga-ds
    When a client calls the nebi API with it as a bearer token
    Then the call returns 200

  @story_229_1 @P0 @security @negative @estate_only
  Scenario: GW-03 A user in no allowed group is denied
    Given user ga-none
    When ga-none opens the nebi route
    Then the gateway answers 403

  @story_229_1 @P1 @security @negative @estate_only
  Scenario: GW-04 An expired bearer token is refused
    Given an expired access token
    When a client calls the nebi API with it
    Then the call returns 401
