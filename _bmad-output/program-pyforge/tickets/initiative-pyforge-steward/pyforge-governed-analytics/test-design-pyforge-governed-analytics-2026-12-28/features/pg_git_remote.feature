# Planning artifact (bmad-tea-automate, spec only): acceptance criteria of Stories 232.1.
# Story 227.1 scaffolds this file into src/domains/pyforge-governed-analytics/tests/acceptance/features/.
@UJ_2
Feature: PostgreSQL git remote
  As Priya, data scientist
  I want a git remote inside the cluster
  So that my code never leaves the estate

  @story_232_1 @P1 @e2e @flag_on @estate_only
  Scenario: PGG-01 Clone and push work when the switch is on
    Given enable_pg_git_remote is on
    And a repository owned by group ds
    When ga-ds pushes a commit and clones it again
    Then the clone has the commit

  @story_232_1 @P1 @integration @flag_off
  Scenario: PGG-02 Nothing exists when the switch is off
    Given enable_pg_git_remote is off
    When a client calls the git endpoint
    Then the response is 404
    And the gitstore schema has no object

  @story_232_1 @P1 @security @negative @flag_on @estate_only
  Scenario: PGG-03 A push by another group is refused
    Given enable_pg_git_remote is on
    And a repository owned by group ds
    When ga-bi pushes to it
    Then the push is refused with 403

  @story_232_1 @P2 @security @negative @flag_on @estate_only
  Scenario: PGG-04 A hostile repository name is rejected
    Given enable_pg_git_remote is on
    When a client asks for a repository named with SQL syntax
    Then the response is 400
    And no query runs with the name inline
