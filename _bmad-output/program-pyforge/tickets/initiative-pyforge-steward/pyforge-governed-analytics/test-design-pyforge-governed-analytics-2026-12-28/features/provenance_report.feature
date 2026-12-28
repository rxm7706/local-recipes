# Planning artifact (bmad-tea-automate, spec only): acceptance criteria of Stories 238.1.
# Story 227.1 scaffolds this file into src/domains/pyforge-governed-analytics/tests/acceptance/features/.
@UJ_8
Feature: Provenance report
  As Ade, security reviewer
  I want a provenance view from the namespace alone
  So that I audit without cluster rights

  @story_238_1 @P2 @e2e
  Scenario: PRV-01 Each workload's provenance is reported
    Given the collector in platform-core
    When ga-ops opens the provenance page
    Then each workload shows its image digest, manifest and lineage pointer
