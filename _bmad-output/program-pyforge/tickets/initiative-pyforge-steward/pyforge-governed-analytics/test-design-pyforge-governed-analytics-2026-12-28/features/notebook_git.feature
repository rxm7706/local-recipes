# Planning artifact (bmad-tea-automate, spec only): acceptance criteria of Stories 233.3.
# Story 227.1 scaffolds this file into src/domains/pyforge-governed-analytics/tests/acceptance/features/.
@UJ_2
Feature: Notebook version control
  As Priya, data scientist
  I want commits without outputs
  So that no data leaks into git

  @story_233_3 @P1 @contract @ci_only
  Scenario: GIT-01 The git tools are in every user image
    Given the singleuser image
    When its manifest is read
    Then jupyterlab-git, nbdime and nbstripout are listed

  @story_233_3 @P0 @integration
  Scenario: GIT-02 A commit carries no cell output
    Given a notebook with outputs in a repository in ga-ds's server
    When ga-ds commits it
    Then the committed file has no outputs

  @story_233_3 @P1 @e2e @deployed_only @mutating
  Scenario: GIT-03 A notebook is pushed to GitHub Enterprise from JupyterLab
    Given a test repository on GitHub Enterprise
    When ga-ds pushes from the jupyterlab-git panel
    Then the commit is on the remote
