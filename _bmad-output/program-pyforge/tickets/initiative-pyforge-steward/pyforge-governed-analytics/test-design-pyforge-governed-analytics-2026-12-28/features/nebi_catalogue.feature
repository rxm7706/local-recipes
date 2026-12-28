# Planning artifact (bmad-tea-automate, spec only): acceptance criteria of Stories 229.2, 233.4.
# Story 227.1 scaffolds this file into src/domains/pyforge-governed-analytics/tests/acceptance/features/.
@UJ_11
Feature: Team environments
  As Priya, data scientist
  I want pinned team environments
  So that my notebook matches my colleague's

  @story_229_2 @P0 @e2e @estate_only
  Scenario: NEB-01 A team environment is locked and published
    Given ga-ds is a member of team ds
    When ga-ds creates an environment for team ds in nebi
    Then the environment has a lock
    And its bundle is in zot

  @story_229_2 @P1 @chaos
  Scenario: NEB-02 Spawns from static images work with nebi down
    Given nebi scaled to zero
    When ga-ds starts a notebook on a static image
    Then the notebook starts

  @story_229_2 @P1 @security @negative
  Scenario: NEB-03 A non-member cannot see a team environment
    Given an environment of team ds
    When ga-bi lists environments in nebi
    Then the team ds environment is absent

  @story_233_4 @P1 @e2e @flag_on
  Scenario: NEB-04 The spawner lists nebi environments when the flag is on
    Given ENABLE_NEBI_DYNAMIC_ENVS is true
    When ga-ds opens the spawner
    Then the environment cards are the team's nebi environments

  @story_233_4 @P1 @e2e @flag_off
  Scenario: NEB-05 The spawner lists static images when the flag is off
    Given ENABLE_NEBI_DYNAMIC_ENVS is false
    When ga-ds opens the spawner
    Then the environment cards are the overlay's static images

  @story_233_4 @P1 @chaos @flag_on
  Scenario: NEB-06 The spawner falls back when nebi is down
    Given ENABLE_NEBI_DYNAMIC_ENVS is true
    And nebi scaled to zero
    When ga-ds opens the spawner
    Then the static images are listed
    And a notice says environments from nebi are unavailable
