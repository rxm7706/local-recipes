# Planning artifact (bmad-tea-automate, spec only): acceptance criteria of Stories 227.4.
# Story 227.1 scaffolds this file into src/domains/pyforge-governed-analytics/tests/acceptance/features/.
@UJ_10
Feature: The overlay contract
  As Rin, a second estate's architect
  I want an overlay validated against a schema
  So that I adopt the core without changing it

  @story_227_4 @P0 @contract @ci_only
  Scenario: OVL-01 The reference overlay validates and renders
    Given deploy/overlays/reference
    When the pre-apply check validates it against overlay.schema.json and renders it
    Then validation passes
    And the render contains no estate value

  @story_227_4 @P0 @contract @negative @ci_only
  Scenario: OVL-02 A missing overlay key is refused by name
    Given an overlay without the key oidc.groups_claim
    When the pre-apply check runs
    Then it exits non-zero
    And it names oidc.groups_claim

  @story_227_4 @P0 @contract @negative @ci_only
  Scenario: OVL-03 An estate value outside the overlay fails with file and line
    Given an estate host name written in deploy/base
    When the boundary check runs
    Then it exits non-zero
    And it prints the file and line

  @story_227_4 @P1 @contract @ci_only
  Scenario: OVL-04 The single-namespace overlay keeps the same isolation
    Given the reference overlay with the single-namespace component
    When it is rendered
    Then it has the workload-runner account with no token mount
    And it has the same NetworkPolicies selected by pod label
