# Planning artifact (bmad-tea-automate, spec only): acceptance criteria of Stories 227.3, 227.5, 238.1.
# Story 227.1 scaffolds this file into src/domains/pyforge-governed-analytics/tests/acceptance/features/.
@UJ_9
Feature: Admission under restricted-v2
  As Ade, security reviewer
  I want every manifest admitted with no privilege
  So that the review is a test report

  @story_227_3 @P0 @admission
  Scenario: ADM-01 Every rendered manifest is admitted under restricted-v2
    Given the base, the reference overlay and the estate overlay rendered with oc kustomize
    When each is applied in the client test namespace with the restricted-v2 SCC
    Then every object is admitted
    And every pod reaches Ready

  @story_227_3 @P0 @admission @negative
  Scenario: ADM-02 A fixed UID is refused by name
    Given a Deployment that sets runAsUser 1000
    When the admission tier applies it
    Then it is refused
    And the report names the Deployment and the field

  @story_227_3 @P0 @admission @negative
  Scenario: ADM-03 A cluster-scoped object is refused by name
    Given a rendered ClusterRole in any overlay
    When the admission tier scans the render
    Then the tier fails
    And the report names the ClusterRole

  @story_227_3 @P2 @admission
  Scenario: ADM-04 The admission tier runs in a client test namespace and CI starts no privileged container
    Given a client test namespace on a real cluster
    When the admission tier starts with --target microshift
    Then it applies the render to the named test namespace
    And the runner starts no privileged container

  @story_227_5 @P0 @security @estate_only
  Scenario: ADM-05 workload-runner pods hold no API token
    Given a pod in platform-compute running as workload-runner
    When it looks for a service account token and calls the Kubernetes API
    Then no token is mounted
    And the API call is refused

  @story_227_5 @P0 @security @negative @estate_only
  Scenario: ADM-06 Default deny blocks unlisted egress from compute
    Given a pod in platform-compute
    When it connects to the platform PostgreSQL host and to an unlisted address
    Then both connections fail
    And a connection to the S3 endpoint succeeds

  @story_227_5 @P1 @integration @estate_only
  Scenario: ADM-07 Services verify TLS to managed services with the CA bundle
    Given the enterprise CA bundle mounted in platform-core
    When a service connects to PostgreSQL with sslmode verify-full
    Then the connection succeeds
    And without the bundle it fails on certificate verification

  @story_238_1 @P2 @admission @negative
  Scenario: ADM-08 A collector given a cluster-scoped grant is refused
    Given the provenance-collector with a ClusterRoleBinding added
    When the admission tier scans the render
    Then the tier fails
    And the report names the binding
