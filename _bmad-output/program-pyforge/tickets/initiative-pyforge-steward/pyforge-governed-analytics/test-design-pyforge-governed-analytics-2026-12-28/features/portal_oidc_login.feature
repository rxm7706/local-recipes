# Planning artifact (bmad-tea-automate, spec only): acceptance criteria of Stories 231.1, 231.2.
# Story 227.1 scaffolds this file into src/domains/pyforge-governed-analytics/tests/acceptance/features/.
@UJ_1
Feature: Portal sign-in and navigation
  As Priya, data scientist
  I want one corporate sign-in and tiles for my groups
  So that I find my tools

  @story_231_1 @P0 @e2e @flag_on @estate_only
  Scenario: PRT-01 Sign-in goes through the IdP when the switch is on
    Given enable_nebari_oidc_sso is on
    When ga-ds opens the portal
    Then the browser goes to the IdP and back
    And the portal shows ga-ds signed in

  @story_231_1 @P0 @e2e @flag_off
  Scenario: PRT-02 The legacy login works when the switch is off
    Given enable_nebari_oidc_sso is off
    When a legacy user signs in on the existing login page
    Then the portal shows the user signed in
    And no request goes to the IdP

  @story_231_1 @P1 @e2e @negative @flag_on @estate_only
  Scenario: PRT-03 A user in no allowed group sees who to ask
    Given enable_nebari_oidc_sso is on
    When ga-none signs in
    Then the denied page names the group that grants access
    And it shows no stack trace

  @story_231_1 @P2 @a11y @flag_on
  Scenario: PRT-04 The sign-in pages meet WCAG 2.2 AA
    Given enable_nebari_oidc_sso is on
    When axe scans the hand-off and denied pages
    Then there is no serious or critical violation

  @story_231_1 @P0 @security @negative @flag_on
  Scenario: PRT-09 A state-changing request without a CSRF token is refused when the switch is on
    Given enable_nebari_oidc_sso is on and ga-ds is signed in
    When a state-changing portal request is sent without a CSRF token
    Then the portal refuses it

  @story_231_1 @P0 @security @negative @flag_off
  Scenario: PRT-10 A state-changing request without a CSRF token is refused when the switch is off
    Given enable_nebari_oidc_sso is off and a legacy user is signed in
    When a state-changing portal request is sent without a CSRF token
    Then the portal refuses it

  @story_231_1 @P1 @security @flag_on
  Scenario: PRT-11 A signed-in session expires after 12 hours when the switch is on
    Given enable_nebari_oidc_sso is on and ga-ds signed in 12 hours ago
    When ga-ds opens the portal
    Then the session is expired and sign-in is required

  @story_231_1 @P1 @security @flag_off
  Scenario: PRT-12 A signed-in session expires after 12 hours when the switch is off
    Given enable_nebari_oidc_sso is off and a legacy user signed in 12 hours ago
    When the user opens the portal
    Then the session is expired and sign-in is required

  @story_231_2 @P0 @e2e @flag_on
  Scenario: PRT-05 Tiles show only what the user's groups allow
    Given enable_nebari_portal_nav is on
    When ga-bi opens the portal home
    Then the Superset tile is shown
    And the JupyterHub and Airflow tiles are absent

  @story_231_2 @P0 @e2e @flag_off
  Scenario: PRT-06 The existing navigation stays when the switch is off
    Given enable_nebari_portal_nav is off
    When ga-bi opens the portal home
    Then the existing navigation is shown
    And no service tile is present

  @story_231_2 @P1 @e2e @flag_on
  Scenario: PRT-07 A down service shows its state on its tile
    Given enable_nebari_portal_nav is on
    And Superset's health endpoint fails
    When ga-bi opens the portal home
    Then the Superset tile shows Down with an icon and the word

  @story_231_2 @P1 @a11y @flag_on
  Scenario: PRT-08 The portal home meets WCAG 2.2 AA
    Given enable_nebari_portal_nav is on
    When axe scans the portal home
    Then there is no serious or critical violation
