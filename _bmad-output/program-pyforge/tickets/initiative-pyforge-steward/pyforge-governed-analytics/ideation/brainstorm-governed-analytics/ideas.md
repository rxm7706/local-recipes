---
topic: 'governed-analytics: Nebari-class notebooks, pipelines and dashboards on a restricted OpenShift estate, as a reusable product'
goal: Find the shapes of v1 that survive restricted-v2, zero-Helm, estate-owned managed services and an air-gapped supply chain, and that a second estate can take unchanged (operator brief 2026-12-28).
mode: autonomous
created: 2026-12-28T03:19
status: complete
---

## Contents

- [Final Summary](#final-summary) (lines 21-34)
- [Constraints & Vetoes](#constraints--vetoes) (lines 36-39)
- [Open Questions](#open-questions) (lines 41-44)
- [Session Log](#session-log) (lines 46-75)
  - Technique: Constraint Mapping (line 50)
  - Technique: Reverse Brainstorming (line 55)
  - Technique: Chaos Engineering (line 60)
  - Technique: Role Playing (line 64)
  - Technique: One Feature Only (line 69)

## Final Summary

Headless brainstorm (mode autonomous) on governed-analytics. Five techniques produced 19 coach ideas and 3 insights. The strongest direction: treat the product as a contract (base manifests, an overlay required-keys schema, and an acceptance suite that proves an overlay before apply); make Wave 0 the supply chain plus the test harness; and ship first the one seam everything builds on, governed login and a locked notebook under restricted-v2.

**Chosen direction:**
- Product as contract: base + overlay schema + acceptance suite
- Wave 0 = supply chain + test harness
- First seam: OIDC login and a locked notebook under restricted-v2
- Boundary check that no estate name appears in base or src

**Secondary & pairing threads:**
- Chaos scenarios for hub, Redis and OIDC outages
- Config-API secret leak test
- No service-account token in user pods

## Constraints & Vetoes

- Locked defaults OQ-01..OQ-09 (operator, 2026-12-28)
- Infra topology in ADRs and overlays, never in runtime flags

## Open Questions

- Can CI prove SCC admission without a real OpenShift?
- Does the client's OIDC provider issue the device grant and flat groups?

## Session Log

- (direction by user) Constraint carried verbatim from the operator: locked defaults OQ-01..OQ-09 (generic corporate OIDC, device flow + flat groups, zero-Helm, two namespaces with a single-namespace fallback, two-tier AutoSys to Airflow 3, GHE git, S3 OpenLineage sink, skillsctl first, hybrid Superset 6.1).
- (direction by user) Veto carried verbatim: infra topology stays in ADRs and Kustomize overlays, never in runtime flags.
- (technique by coach) started Constraint Mapping
- (idea by coach) Real constraint: restricted-v2 (arbitrary UID, group 0, drop ALL). Imagined constraint: 'no Helm means no templating' — Kustomize components and replacements give overlays without Helm.
- (idea by coach) Real constraint: every package through Artifactory. Attack: one pixi.lock per image, built offline from an S3 rattler-index channel that Artifactory proxies; the lock is the bill of materials.
- (idea by coach) Real constraint: AutoSys is the scheduler of record. Attack: AutoSys HTTP job (compatibility 12) posts to one endpoint; Airflow keeps schedule=None so there is never a second schedule.
- (idea by coach) Imagined constraint: 'lineage needs Marquez'. Attack: OpenLineage file transport to s3:// with append false, one object per event; auditors read JSON with any tool.
- (technique by coach) started Reverse Brainstorming
- (idea by coach) How to make the second estate fail: hard-code the first estate's hostnames in base manifests. Counter: a boundary check that greps base/ and src/ for any name listed in the estate overlay.
- (idea by coach) How to leak credentials: put S3 keys in Airflow bundle kwargs (visible through the config API). Counter: Connections only; a test reads /api/v2/config and asserts no secret value.
- (idea by coach) How to give users cluster access by accident: mount the default service account token in user pods. Counter: workload-runner SA with automountServiceAccountToken false, and a test that execs in a user pod and expects no token file.
- (idea by coach) How to ship a CVE: pin cncf-kubernetes to the BRD's >=10.17.0. Counter: floors come from the advisory table (>=11.0.0), and a pin check fails the image build below it.
- (technique by coach) started Chaos Engineering
- (idea by coach) Kill the hub pod: users keep their servers because CHP runs separately and cleanup_servers is false; test it.
- (idea by coach) Kill Redis: the portal degrades to no cache, nobody loses a notebook; Airflow uses KubernetesExecutor, so no Celery broker depends on Redis.
- (idea by coach) OIDC provider down: existing sessions run to expiry; new logins fail closed with one clear page; device flow returns a typed error.
- (technique by coach) started Role Playing
- (idea by coach) Platform engineer: wants oc apply -k of one overlay and a dry-run that proves SCC admission before change control.
- (idea by coach) Auditor: wants one place that lists every image, its lock and its packages, and the lineage of a named run.
- (idea by coach) Data scientist: wants a notebook in under two minutes, and an app share that never becomes public by mistake.
- (idea by coach) Second estate's architect: wants the core untouched and a list of the overlay's required keys, each checked before apply.
- (technique by coach) started One Feature Only
- (idea by coach) If only one capability ships: governed login plus a notebook spawned from a locked image under restricted-v2. Everything else builds on that seam.
- (insight by coach) The product is a contract more than a code base: base manifests, a required-keys overlay schema, and a test suite that proves each estate's overlay before it is applied.
- (insight by coach) Acceptance tests are the portability proof: the same Gherkin scenarios run against the reference overlay in CI and against the client overlay after deploy.
- (insight by coach) Wave 0 is the supply chain and the test harness; no service wave starts before both exist.
- (question by coach) Can CI prove SCC admission without a real OpenShift (MicroShift-in-container vs a client test namespace)?
- (question by coach) Does the client's OIDC provider issue the device grant and a flat groups claim?
