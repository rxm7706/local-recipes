# Planning artifact (bmad-tea-automate, spec only): acceptance criteria of Stories 237.1.
# Story 227.1 scaffolds this file into src/domains/pyforge-governed-analytics/tests/acceptance/features/.
@UJ_7
Feature: Agent frames
  As Kai, ML engineer
  I want skills over MCP
  So that my agents use governed skills

  @story_237_1 @P2 @integration
  Scenario: FRM-01 Frames lists skills over MCP for a signed-in user
    Given nebari-frames and a published skill
    When an MCP client signed in as ga-ds lists skills
    Then the skill is listed

  @story_237_1 @P2 @security @negative
  Scenario: FRM-02 Frames refuses a write over MCP
    Given nebari-frames
    When an MCP client calls a tool that writes
    Then the call is refused
