---
title: "Product brief: pyforge-governed-analytics"
template: brief
version: 1.4.0
status: draft
created: "2026-12-28"
updated: "2026-12-28"
produced_by: "bmad-agent-analyst (Mary) via bmad-facilitate, headless"
sources:
  - docs/dreams/pyforge-governed-analytics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/research/seed-brd-nebari-ocp-path-a-zero-helm.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/research/research-governed-analytics-stack/research-governed-analytics-stack.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ideation/brainstorm-governed-analytics/ideas.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ideation/party-mode-roundtable-governed-analytics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ideation/advanced-elicitation-locked-defaults/advanced-elicitation-locked-defaults.md
---

# Product brief: pyforge-governed-analytics

## Executive summary

pyforge-governed-analytics is a governed analytics platform — notebooks, published apps, pipelines, dashboards, an environment
catalogue and an agent-skills registry — that a regulated enterprise runs inside its own OpenShift namespaces with no cluster-admin
rights, no Helm charts and no image pulled from the public internet. Every package in every image comes from a lock file served by the
enterprise's own artifact proxy, and every running pod can say exactly what it contains.

It is built twice over on purpose. First, for one estate: OCP 4.x under `restricted-v2`, managed PostgreSQL, StorageGRID S3, managed
Redis, JFrog Artifactory, GitHub Enterprise, AutoSys and the corporate OIDC provider. Second, as a product another estate can take: a
core that names no estate, and an estate overlay that holds every estate-specific value. An acceptance suite of user journeys, written
before the code, runs unchanged against either.

What makes it compelling is not a feature: the parts are open source and known. It is the combination of restrictions it
meets at once — zero privilege, zero Helm, zero public pulls, zero in-cluster databases — and the proof it carries: each release is
shown working by automated user and functional tests against a deployed namespace.

## Problem

Data scientists and data engineers in a regulated estate wait weeks for an environment and then work around it. The pieces they want
exist upstream, but each arrives as a Helm chart that asks for privileges the namespace will not grant, pulls images from registries
the estate blocks, and brings its own database. The platform team cannot approve what it cannot inventory. Scheduling already lives in
AutoSys, identity in the corporate IdP, and code in GitHub Enterprise; a platform that ignores them creates a second clock, a second
login and a second forge. The cost of the status quo is slow delivery and shadow tooling that nobody can audit.

## Solution

A set of services deployed with plain manifests (`oc apply -k`), each built from a `pixi.lock` into a UBI9 image that writes its
package manifest at build time:

- **Wave 0 — supply chain and proof:** staged CEP-13 recipes, the JFrog channel configuration, one shared `Containerfile.pixi-ubi9`,
  an upstream lock and sync scripts, a Makefile, and the acceptance test harness.
- **Wave 1 — the governed base:** an S3-indexed conda channel and an OCI registry for environment bundles; a gateway with OIDC
  groups and the device flow; nebi as the environment catalogue; skillsctl for agent skills; the Django portal with a live package
  inventory; an optional PostgreSQL git remote.
- **Wave 2 — the work surfaces:** JupyterHub with a split proxy, jhub-apps and the branded theme; Airflow 3 triggered by AutoSys and
  emitting lineage to S3; an optional AutoSys proxy; Superset 6.1.
- **Wave 3 — follow-ons:** nebari-frames and a namespace-scoped provenance collector.
- **Across Waves 1–2 — the desktop profile:** the same core runs on one developer's Linux or macOS computer (Windows through WSL2)
  from pixi alone: process-compose starts every service, SQLite replaces PostgreSQL, local caches replace Redis, a folder replaces S3,
  and a dummy sign-in or the portal acting as a local OpenID provider replaces the corporate IdP. Configuration, not a fork: the core
  reads its database, cache, storage, lineage and sign-in from settings, and the desktop is a third profile beside base `deploy/` and
  `deploy/overlays/estate/` (operator steer 5, 2026-12-28).

User code always runs as a zero-privilege service account in a compute namespace behind default-deny network policy.

## What makes it different

- **Against the upstream Helm distributions** (Nebari, the vendor charts): they assume cluster rights and public pulls; this product
  assumes neither.
- **Against a commercial platform** (Red Hat OpenShift AI, Posit, Domino): those bring their own operator, licence and upgrade
  cadence; this product reuses the estate's managed services and its existing scheduler, forge and identity provider.
- **Against doing nothing:** the estate gets an inventory of every package in every pod, and a test suite that shows each journey
  works after every deploy.

The honest edge is fit and proof, not novelty. Several parts are young: nebi says it is alpha; jhub-apps runs apps with the creator's
permissions; Superset is not packaged on conda-forge at the needed version.

## Who it serves

- **Priya, data scientist:** signs in once with the corporate login, starts a notebook on a pinned environment in under five minutes,
  commits to GitHub Enterprise with outputs stripped, and publishes an app her team can open.
- **Dev, data engineer:** writes an Airflow DAG with `schedule=None`; AutoSys starts it on the business calendar; lineage lands in S3.
- **Omar, platform operator:** deploys and upgrades with `oc apply -k`, reads which package versions run in each pod, and passes the
  security review because nothing runs privileged.
- **Lena, BI analyst:** builds a Superset dashboard on governed data with her corporate groups deciding what she sees.
- **Desi, product developer:** clones the repository, runs `pixi run dev-init` and `pixi run dev-up`, and has the portal, a hub, Airflow
  and Superset on `localhost` in under 30 minutes with no cluster, no managed service and no corporate account; runs the same Gherkin
  and Playwright suites against the `local` target in minutes, and refines a Story before it meets the estate.
- **Secondary — the second estate's architect:** takes the core, writes an overlay against a published schema, and runs the same
  acceptance suite.

## Success criteria

- Every journey in the acceptance suite passes against a deployed namespace on each release, with each product flag tested ON and OFF.
- Zero workloads need `anyuid`, a fixed UID or cluster-scoped RBAC; the admission tier proves it under real `restricted-v2`.
- 100% of running pods expose `/etc/pkg-manifest.json`; the portal inventory matches the locks.
- Zero images pulled from a public registry at deploy time.
- Time from sign-in to running notebook ≤ 5 minutes (P95) on a warm node.
- A second estate brings up the core with its own overlay and no change under `src/`, `packages/`, `recipes/` or base `deploy/`.
- A developer goes from a fresh clone to every service running locally in ≤ 30 minutes, inside 8 GB of memory, and the `local`
  acceptance run of the scenarios that the desktop can prove passes in ≤ 10 minutes.

## Scope

**In v1 (Waves 0–2):** everything above except the follow-ons; the optional components (PostgreSQL git remote, AutoSys proxy,
OpenLineage receiver) are specified and ship OFF.

**Also in v1:** the desktop profile, with what it cannot prove stated: `restricted-v2` admission, the two-namespace split and its
network policy, KubernetesExecutor and KubeSpawner, real multi-user isolation, S3 semantics and SQLite concurrency at load stay
estate-only tests.

**Out of v1:** Wave 3 (nebari-frames, provenance collector) is planned, not committed; Marquez; a lineage graph UI in Django; Helm
charts of any kind; GPU scheduling; multi-cluster federation; any in-cluster database or broker.

**Planning only today:** this package plans. The operator approved all 40 v1 Stories at commit `f70651f5b`. Nothing is built until the operator says yes to the release. Wave 3 Stories 237.1 and 238.1 stay unapproved outlines.

## Vision

A governed-analytics core that any regulated estate can adopt by writing one overlay — and that proves itself on each deploy with
the same user journeys, so the security review becomes a test report rather than a meeting.

## Assumptions

- [ASSUMPTION] The P95 five-minute spawn target holds on a warm node with images pre-pulled; cold nodes are measured separately.
- [ASSUMPTION] The persona names are illustrative; no user was interviewed for this brief.
- [ASSUMPTION] "v1" means Waves 0–2 as the operator's breakdown orders them; Wave 3 is follow-on.
- [ASSUMPTION] A developer computer has 16 GB of memory, so the profile's 8 GB ceiling leaves room for an editor and a browser.

## Amendments

- 2026-12-28, operator steer 5: the desktop/local developer profile for Waves 1–2 is added (Solution, Who it serves, Success criteria,
  Scope). Research: `research-governed-analytics-stack.md` § 9. The PRD carries it as `E14` and GOVANL-CAP-14.
