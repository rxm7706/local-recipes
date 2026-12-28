# Planning artifact (bmad-tea-automate, spec only): acceptance criteria of Stories 228.1, 228.2.
# Story 227.1 scaffolds this file into src/domains/pyforge-governed-analytics/tests/acceptance/features/.
@UJ_11
Feature: Local channel and bundle registry
  As Omar, platform operator
  I want a channel in S3 and bundles in zot
  So that images build from our packages

  @story_228_1 @P0 @integration @estate_only
  Scenario: CHN-01 Publishing indexes the channel in S3
    Given a local channel with built packages
    When CI runs rattler-index s3 against the channel prefix
    Then repodata.json, its zst form and the sharded index exist under the prefix

  @story_228_1 @P0 @integration @estate_only
  Scenario: CHN-02 pixi solves from the S3 channel
    Given the channel URL from the overlay
    When pixi solves an image environment that needs a local package
    Then the local package resolves from the S3 channel

  @story_228_1 @P1 @integration @negative @estate_only
  Scenario: CHN-03 A publish without credentials leaves the index unchanged
    Given a published channel
    When a publish runs with no S3 credentials
    Then it exits non-zero
    And the previous repodata.json is unchanged

  @story_228_2 @P0 @integration @estate_only
  Scenario: CHN-04 nebi pushes a bundle to zot
    Given zot backed by the zot-oci prefix
    When nebi's service account pushes a workspace bundle
    Then the bundle can be pulled by digest

  @story_228_2 @P0 @security @negative @estate_only
  Scenario: CHN-05 zot refuses clients outside platform-core
    Given a pod in platform-compute
    When it connects to the zot service
    Then the connection is refused

  @story_228_2 @P2 @chaos
  Scenario: CHN-06 zot keeps bundles across a restart
    Given a pushed bundle
    When the zot pod is deleted and comes back
    Then the bundle can still be pulled
