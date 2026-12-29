# Planning artifact (bmad-tea-automate, spec only): acceptance criteria of Stories 230.1.
# Story 227.1 scaffolds this file into src/domains/pyforge-governed-analytics/tests/acceptance/features/.
@UJ_7
Feature: Skills by device flow
  As Kai, ML engineer
  I want sign a CLI in without a password prompt
  So that my agents can fetch skills

  @story_230_1 @P0 @e2e @estate_only
  Scenario: SKL-01 A CLI signs in by device flow
    Given skillsctl deployed with the IdP
    When Kai runs skillsctl login and approves the code in a browser
    Then skillsctl prints the user and groups
    And it exits 0

  @story_230_1 @P0 @integration @estate_only
  Scenario: SKL-02 A signed-in CLI fetches a skill
    Given a signed-in skillsctl and a published skill
    When Kai fetches the skill
    Then the skill's files are written at the requested version

  @story_230_1 @P1 @contract @negative @ci_only
  Scenario: SKL-03 An IdP without a device endpoint is named before deploy
    Given an IdP discovery document without device_authorization_endpoint
    When the pre-apply check runs
    Then it exits non-zero
    And it names the keycloak component as the remedy

  @story_230_1 @P2 @chaos
  Scenario: SKL-04 Skills survive a restart
    Given a published skill
    When the skillsctl pod is deleted and comes back
    Then the skill can still be fetched
