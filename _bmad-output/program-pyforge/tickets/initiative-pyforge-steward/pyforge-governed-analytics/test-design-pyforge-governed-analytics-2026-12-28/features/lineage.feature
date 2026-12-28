# Planning artifact (bmad-tea-automate, spec only): acceptance criteria of Stories 234.2, 234.3.
# Story 227.1 scaffolds this file into src/domains/pyforge-governed-analytics/tests/acceptance/features/.
@UJ_4
Feature: Lineage
  As Ade, security reviewer
  I want an event per task run
  So that I can trace what produced a dataset

  @story_234_2 @P0 @integration @estate_only
  Scenario: LIN-01 Each task event is its own object in S3
    Given a DAG with three tasks
    When it runs
    Then the openlineage prefix holds one object per start and complete event

  @story_234_2 @P1 @e2e
  Scenario: LIN-02 Assets show the dependency between DAGs
    Given a producer DAG and a consumer DAG on one asset
    When ga-de opens the asset view
    Then the edge from producer to consumer is shown

  @story_234_2 @P1 @integration
  Scenario: LIN-03 Lineage events match task instances
    Given ten runs of a three-task DAG
    When the events are counted
    Then there are sixty events

  @story_234_3 @P2 @integration @flag_on @estate_only
  Scenario: LIN-04 The receiver stores events when the switch is on
    Given enable_openlineage_receiver is on
    When a DAG runs
    Then its events are rows in the lineage table
    And the S3 objects are still written

  @story_234_3 @P2 @integration @flag_on @estate_only
  Scenario: LIN-05 Partitions older than 90 days are dropped
    Given enable_openlineage_receiver is on
    And a partition 91 days old
    When the retention job runs
    Then that partition is gone

  @story_234_3 @P2 @integration @flag_off @estate_only
  Scenario: LIN-06 Only S3 is written when the switch is off
    Given enable_openlineage_receiver is off
    When a DAG runs
    Then no lineage row is written
    And the S3 objects are written
