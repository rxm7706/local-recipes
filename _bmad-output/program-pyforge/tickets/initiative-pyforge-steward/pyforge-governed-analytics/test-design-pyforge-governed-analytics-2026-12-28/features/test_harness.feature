# Planning artifact (bmad-tea-automate, spec only): acceptance criteria of Stories 227.1, 227.2, 227.6.
# Story 227.1 scaffolds this file into src/domains/pyforge-governed-analytics/tests/acceptance/features/.
@UJ_9
Feature: The acceptance harness
  As Murat, test architect
  I want run every journey against any target
  So that each Story ends in runnable tests

  @story_227_1 @P0 @unit @ci_only
  Scenario: HAR-01 An unimplemented scenario runs red
    Given a feature file whose steps have no implementation
    When the acceptance suite runs with --target ci
    Then the scenario fails as not implemented
    And the run exits non-zero

  @story_227_1 @P0 @unit @negative @ci_only
  Scenario: HAR-02 A scenario without its tags fails the run
    Given a scenario with no story, priority or level tag
    When the suite collects scenarios
    Then collection fails
    And the report names the scenario and each missing tag

  @story_227_1 @P1 @unit @ci_only
  Scenario: HAR-03 Each run writes a report readers can trace
    Given a run of three scenarios
    When the run ends
    Then a JUnit file and an HTML report exist
    And each result carries its story, priority, level and flag tags
    And each failure keeps a Playwright trace

  @story_227_1 @P2 @unit @ci_only
  Scenario: HAR-04 A retried pass is reported as a flake
    Given a scenario that fails once and then passes
    When the run ends with retries on
    Then the flake report lists the scenario
    And the flake rate is printed

  @story_227_1 @P0 @unit @ci_only
  Scenario: HAR-10 The harness accepts every named target and scaffolds all 21 feature files
    Given the acceptance suite after this Story
    When --target is ci, microshift, deployed-test, deployed or local
    Then each named target is accepted
    And all 21 feature files, including desktop_profile.feature, are present

  @story_227_2 @P0 @integration @ci_only
  Scenario: HAR-05 The browser helper signs a test user in with groups
    Given the CI Keycloak realm with user ga-ds in group ga-ds
    When the helper signs ga-ds in at a test app
    Then the app's session holds the user and the group ga-ds

  @story_227_2 @P0 @integration @ci_only
  Scenario: HAR-06 The device helper completes a device grant
    Given the CI realm with the device grant on
    When the helper starts a device login and approves the code as ga-ds
    Then the CLI side receives tokens for ga-ds

  @story_227_2 @P0 @integration @ci_only
  Scenario: HAR-07 The client helper gets a scheduler token
    Given the client ga-scheduler in the CI realm
    When the helper asks for a client-credentials token
    Then the token's audience and group claim name the scheduler

  @story_227_2 @P1 @integration @ci_only
  Scenario: HAR-08 A user in no group is available to deny
    Given the CI realm
    When the helper signs ga-none in
    Then the token has an empty groups claim

  @story_227_2 @P1 @integration @negative @ci_only
  Scenario: HAR-09 A helper sign-in with a wrong password fails loudly
    Given the CI realm
    When the browser helper signs ga-ds in with a wrong password
    Then the helper raises an error that names ga-ds
    And no session cookie is kept

  @story_227_6 @P0 @integration @deployed_only
  Scenario: HAR-11 The suite runs on the deployed estate
    Given release v1 deployed on the estate
    When the operator runs the acceptance suite with --target deployed
    Then the run exits 0
    And the JUnit report names every v1 Story

  @story_227_6 @P1 @e2e @deployed_only
  Scenario: HAR-12 Each journey is walked by hand once
    Given the deployed suite has passed
    When the operator walks each journey UJ-1 to UJ-11 by hand once
    Then the signed rehearsal record names each journey and its outcome

  @story_227_6 @P1 @contract @deployed_only
  Scenario: HAR-13 NFR-9 is rehearsed or the wait is recorded
    Given the hand walk is recorded
    When the NFR-9 disaster-recovery rehearsal runs, or cannot run
    Then the signed record holds the rehearsal result, or a dated reason why it waits
