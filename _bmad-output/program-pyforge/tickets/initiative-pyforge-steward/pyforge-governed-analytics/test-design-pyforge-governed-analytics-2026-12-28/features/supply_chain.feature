# Planning artifact (bmad-tea-automate, spec only): acceptance criteria of Stories 226.1, 226.2, 226.3, 226.4, 226.5, 226.6.
# Story 227.1 scaffolds this file into src/domains/pyforge-governed-analytics/tests/acceptance/features/.
@UJ_9
Feature: Lock the supply chain
  As Omar, platform operator
  I want build every image offline from a lock
  So that nothing in a pod is taken on trust

  @story_226_1 @P0 @contract @ci_only
  Scenario: SUP-01 Each companion recipe builds and tests at its pin
    Given the inventory rows whose source is local-new or local-pin
    When the companion recipes PR builds each recipe for linux-64
    Then each build produces one package whose version equals its pin
    And each package's own test passes

  @story_226_1 @P1 @integration @ci_only
  Scenario: SUP-02 The local channel serves every local package first
    Given the companion packages are indexed into a local channel
    When pixi solves every ga image environment
    Then each local-pin package resolves from the local channel
    And every other package resolves from the conda-forge remote

  @story_226_2 @P0 @integration @ci_only
  Scenario: SUP-03 A build resolves only through the configured remotes
    Given network egress limited to the remotes the reference overlay names
    When every image lock is solved and installed
    Then every fetch goes to a configured remote
    And the build exits 0

  @story_226_2 @P0 @integration @negative @ci_only
  Scenario: SUP-04 A fetch outside the remotes fails by host
    Given a pixi manifest that names a channel on an unlisted host
    When the build runs
    Then the build exits non-zero
    And the message names the unlisted host

  @story_226_2 @P0 @contract @negative @ci_only
  Scenario: SUP-05 A lock below a security floor is refused
    Given a lock that pins apache-airflow-providers-cncf-kubernetes 10.17.0
    When `make verify` checks locks against images/floors.toml
    Then verify exits non-zero
    And the message names the package, its version and the floor 11.0.0

  @story_226_3 @P0 @contract @ci_only
  Scenario: SUP-06 Every image writes its package manifest
    Given an image built from Containerfile.pixi-ubi9 and a lock
    When the image's `/etc/pkg-manifest.json` is read
    Then it has schema 1, the image name and the lock's sha256
    And it lists every package of the lock with name, version, build and channel

  @story_226_3 @P0 @admission @ci_only
  Scenario: SUP-07 Every image runs as an arbitrary UID in group 0
    Given an image built from Containerfile.pixi-ubi9
    When it is started with a random UID above 1000000 and group 0
    Then its entrypoint starts
    And it can write to every path its service writes

  @story_226_3 @P1 @contract @ci_only
  Scenario: SUP-08 The manifest matches the lock it was built from
    Given an image and the lock it was built from
    When the manifest's lock hash is compared with the lock file
    Then they are equal

  @story_226_4 @P1 @integration @ci_only
  Scenario: SUP-09 Vendoring takes each upstream at its pinned commit
    Given UPSTREAM.lock.yaml with a repository, a ref and a commit for each upstream
    When scripts/bootstrap-vendor.sh runs on an empty src/
    Then each src/<name> is at its pinned commit

  @story_226_4 @P0 @contract @negative @ci_only
  Scenario: SUP-10 A direct edit under src/ is refused
    Given a vendored tree with one changed line under src/nebi
    When `scripts/sync-upstream.sh --verify` runs
    Then it exits non-zero
    And it names the changed file

  @story_226_4 @P2 @integration @ci_only
  Scenario: SUP-11 Syncing an upstream moves its pin in one commit
    Given a vendored upstream and a newer ref
    When `scripts/sync-upstream.sh <key> <ref>` runs
    Then src/<key> and its UPSTREAM.lock.yaml entry change together

  @story_226_5 @P1 @integration @ci_only
  Scenario: SUP-12 One Makefile target builds each wave image
    Given the root Makefile
    When `make images WAVE=1A` runs
    Then each image of wave 1A is built from its lock

  @story_226_5 @P1 @contract @negative @ci_only
  Scenario: SUP-13 make verify names the first check that fails
    Given a tree with one estate host outside the overlay
    When `make verify` runs
    Then it exits non-zero
    And it names the boundary check and the file

  @story_226_5 @P1 @contract @ci_only
  Scenario: SUP-19 make verify runs the licence rule, the vulnerability scan and the static scan
    Given Story 226.6 has landed the three scans
    When `make verify` runs
    Then it runs the licence rule, the vulnerability scan and the static scan
    And a failing scan fails verify and is named

  @story_226_6 @P0 @contract @negative @ci_only
  Scenario: SUP-16 The licence rule refuses a disallowed dependency
    Given a lock that names a package whose licence is outside the allowed set
    When the licence rule runs
    Then the rule exits non-zero
    And the message names the package and the licence

  @story_226_6 @P0 @contract @negative @ci_only
  Scenario: SUP-17 The vulnerability scan names a known CVE
    Given a lock that pins a package below a recorded CVE floor
    When the vulnerability scan runs
    Then the scan exits non-zero
    And the message names the CVE and the package

  @story_226_6 @P0 @contract @negative @ci_only
  Scenario: SUP-18 The static scan fails on a planted finding
    Given a planted static finding in a product package
    When the static scan runs
    Then the scan exits non-zero
    And the message names the file and the finding

  @story_226_6 @P1 @contract @ci_only
  Scenario: SUP-20 The report address is named
    Given the product tree
    When the threat model and the plan security section are read
    Then both name GitHub private vulnerability reporting on rxm7706/local-recipes

  @story_226_1 @P1 @contract @negative @ci_only
  Scenario: SUP-14 A recipe whose own test fails reaches no channel
    Given a companion recipe whose test command exits non-zero
    When the recipe is built
    Then the build exits non-zero
    And no package of it is indexed into the local channel

  @story_226_3 @P0 @admission @negative @ci_only
  Scenario: SUP-15 An image that writes a root-owned path fails the arbitrary-UID check
    Given an image whose entrypoint writes to a path owned by root:root
    When the container test starts it as an arbitrary UID in group 0
    Then the container test fails
    And the message names the path
