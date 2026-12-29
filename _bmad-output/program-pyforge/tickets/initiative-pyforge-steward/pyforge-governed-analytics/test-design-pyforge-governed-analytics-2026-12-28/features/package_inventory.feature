# Planning artifact (bmad-tea-automate, spec only): acceptance criteria of Stories 231.3.
# Story 227.1 scaffolds this file into src/domains/pyforge-governed-analytics/tests/acceptance/features/.
@UJ_6
Feature: Package inventory
  As Omar, platform operator
  I want the packages of each pod
  So that I can answer what runs where

  @story_231_3 @P0 @e2e @flag_on @estate_only
  Scenario: INV-01 The inventory lists each pod's packages
    Given enable_nebi_pkg_inventory is on
    When ga-ops opens the inventory
    Then each running pod has a row
    And expanding a row lists the packages of its manifest

  @story_231_3 @P0 @e2e @flag_on @estate_only
  Scenario: INV-02 A pod whose manifest differs from its lock is marked first
    Given enable_nebi_pkg_inventory is on
    And one pod runs an image whose manifest differs from its lock
    When ga-ops opens the inventory
    Then that pod's row is marked as a mismatch
    And it is the first row

  @story_231_3 @P0 @integration @negative @flag_on @estate_only
  Scenario: INV-03 A denied API read gives a notice, not an error
    Given enable_nebi_pkg_inventory is on
    And the portal's Role cannot list pods
    When ga-ops opens the inventory
    Then the page returns 200
    And it says the inventory is unavailable

  @story_231_3 @P0 @e2e @flag_off
  Scenario: INV-04 The inventory is absent when the switch is off
    Given enable_nebi_pkg_inventory is off
    When ga-ops opens the inventory URL
    Then the response is 404

  @story_231_3 @P1 @security @negative @flag_on
  Scenario: INV-05 A non-operator cannot open the inventory
    Given enable_nebi_pkg_inventory is on
    When ga-ds opens the inventory
    Then the denied page is shown

  @story_231_3 @P2 @perf @flag_on @estate_only
  Scenario: INV-06 The inventory loads 500 pods in 3 seconds
    Given enable_nebi_pkg_inventory is on
    And 500 pods with manifests
    When ga-ops opens the inventory
    Then the table is loaded within 3 seconds at P95
