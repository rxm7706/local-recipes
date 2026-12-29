---
title: "Governed analytics inside a regulated OpenShift estate, as a product another estate can take"
template: prd
label: "Initiative PRD"
version: 1.1.1
status: draft
created: "2026-12-28"
updated: "2026-12-28"
release: "2026.12.28.0"
produced_by: "bmad-agent-pm (John) via bmad-facilitate, headless"
sources:
  - docs/dreams/pyforge-governed-analytics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/research/seed-brd-nebari-ocp-path-a-zero-helm.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/research/research-governed-analytics-stack/research-governed-analytics-stack.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/brief-pyforge-governed-analytics-2026-12-28/brief-pyforge-governed-analytics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prfaq-pyforge-governed-analytics-2026-12-28/prfaq-pyforge-governed-analytics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ideation/brainstorm-governed-analytics/ideas.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ideation/party-mode-roundtable-governed-analytics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ideation/advanced-elicitation-locked-defaults/advanced-elicitation-locked-defaults.md
---

# Governed analytics inside a regulated OpenShift estate, as a product another estate can take

`pyforge-governed-analytics` is the working name of the product, its folder (`src/domains/pyforge-governed-analytics/`) and its
capability prefix (`GOVANL`). This document says "the product". The release this plan describes is `2026.12.28.0` as the operator
wrote it; the repo's tag rule is unpadded `YYYY.M.D`, so the git tag would be `pyforge-governed-analytics-2026.12.28` — an operator
call named in the PR.

**What to read, and what to skip.**

| Who reads | Read | Skip |
|---|---|---|
| Operator | Problem and users, OKRs, Scope, Deferred decisions | Epic map detail |
| PO (Sofia) | Capabilities Matrix, Epic map | Seams detail |
| Architect (Winston) | Invariants, Shared nouns and seams, NFRs | Journeys prose |
| TEA (Murat) | Journeys, NFRs, Epic map checks | Problem |
| Dev (Amelia) | the Epic map of the Story at hand, Invariants | everything else |

## Table of Contents

1. Problem and users · 2. OKRs · 3. Scope and non-goals · 4. Invariants · 5. Shared nouns and seams (Integration Points Registry,
Redis usage map, Logical tenancy, wave crosswalk, runtime flags) · 6. Non-functional requirements · 7. Journeys · 8. Capabilities
Matrix · 9. Epic map · 10. Alternatives considered · 11. Deferred decisions and risks · 12. Assumptions

## Problem and users

The estate's data teams need notebooks, published apps, pipelines and dashboards next to governed data. The open-source parts exist
but arrive as Helm charts that ask for privileges, public images and in-cluster databases, all of which the estate refuses. Scheduling
is in AutoSys, identity in the corporate IdP, code in GitHub Enterprise and artifacts in JFrog; a platform that ignores them makes a
second clock, login, forge and mirror. The platform team cannot approve what it cannot inventory.

The product has a **dual mandate** (Dream, ruling 1):

1. **Estate deployment.** Run in this estate: OCP 4.x under `restricted-v2`; managed PostgreSQL; NetApp StorageGRID S3; managed
   Redis; JFrog Artifactory (Conda, PyPI, npm, Go); GitHub Enterprise; AutoSys; the corporate OIDC provider.
2. **Reusable product.** Ship a core another estate takes unchanged — `src/`, `packages/`, `recipes/`, `images/` and base
   `deploy/` — with every estate-specific value in `deploy/overlays/estate/`.

**Personas.**

| Persona | Role | Wants | Great looks like |
|---|---|---|---|
| Priya | Data scientist | A pinned environment and a notebook, now | Sign-in to running kernel ≤ 5 min; commits to GHE with outputs stripped |
| Dev | Data engineer | DAGs the enterprise scheduler starts | AutoSys starts the DAG; logs and lineage in S3 |
| Lena | BI analyst | Dashboards on governed data | Groups decide what she sees; no separate login |
| Omar | Platform operator | Deploys he can defend | `oc apply -k`; a package list per pod; nothing privileged |
| Ade | Security reviewer | Evidence, not assurances | An admission report and a journey report per release |
| Kai | ML engineer using agents | Skills his agents can fetch | `skillsctl login` by device flow; skills versioned |
| Rin | Second estate's architect | A core plus an overlay schema | Overlay written; same acceptance suite green |
| Desi | Product developer | Every service on her own computer, from pixi alone | Fresh clone to all services on `localhost` ≤ 30 min; `local` suite ≤ 10 min |

## OKRs

Every figure under *Today* is "not measured": nothing is deployed. The bands are the PM's estimates.

**Objective 1. Data teams start work the day they ask.**

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-1** Time to notebook | P95 seconds from sign-in to a running kernel, warm node | Not measured | 600 | 300 | 180 | Playwright journey UJ-2 timing, each deploy | E08 |
| **OKR-2** Environment lead time | Working days from request to a locked team environment | Not measured | 5 | 1 | same day | nebi workspace timestamps, monthly | E04 |

**Objective 2. Nothing is taken on trust.**

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-3** Listed pods | Share of running pods that serve `/etc/pkg-manifest.json` | Not measured | 100% | 100% | 100% and matched to locks | Portal inventory, each deploy | E01, E06 |
| **OKR-4** Journeys green | Share of P0 scenarios passing post-deploy, each flag ON and OFF | Not measured | 100% P0 | 100% P0, ≥ 95% all | 100% all | Post-deploy acceptance run, each deploy | E02 |
| **OKR-5** Privilege | Workloads needing an SCC other than `restricted-v2`, a fixed UID or cluster-scoped RBAC | Not measured | 0 | 0 | 0 | Admission tier, each PR | E02 |
| **OKR-6** CVE to image | Days from an upstream fix to a rebuilt, redeployed image | Not measured | 14 | 7 | 2 | Supply-chain log, per advisory | E01 |

**Objective 3. A second estate adopts the core.**

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-7** Core untouched | Lines changed outside `deploy/overlays/<estate>/` to bring up a second overlay | Not measured | 0 | 0 | 0, and in under a day | CI job rendering the reference overlay, each PR | E02 |

**Objective 4. Developers build and refine on their own computer** (operator steer 5).

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-8** Time to local launch | Minutes from a fresh clone to every desktop service ready, with only pixi installed | Not measured | 60 | 30 | 15 | `dev-test` timing in the desktop CI job (Linux, macOS), each PR touching E14 | E14 |
| **OKR-9** Inner loop | Minutes for the `local` acceptance run of every scenario the desktop can prove | Not measured | 20 | 10 | 5 | suite report, `--target local`, each PR | E14 |

Counter-metric: **flake rate** of the acceptance suite — above 2% of runs, the suite is fixed before new scenarios land.

## Scope and non-goals

**In v1 (Waves 0–2).** E01–E11 and E14 (the desktop profile, across Waves 1–2) as the Epic map states. E07 (PostgreSQL git remote), E10 (AutoSys proxy) and the OpenLineage receiver
in E09 are built and ship OFF.

**Follow-on (Wave 3).** E12, E13: planned, not committed.

### Never

- A Helm chart, or a parallel Helm branch (ADR-01).
- A privileged pod, `anyuid`, a fixed UID, or a cluster-scoped object.
- An image pulled from a public registry at deploy time.
- An in-cluster database, broker or NFS server.
- A lineage graph UI in Django (ADR-06); Marquez in Wave 2.
- A topology choice as a runtime flag (BRD mandate 6).
- A desktop-only branch in the core, or a desktop run offered as evidence for an estate-only check (INV-13, pyforge-governed-analytics:AD-25).

### Beside what already exists

- The estate's existing Django backend stays the core app; this product adds plugin packages and flags to it, never edits to its core.
- AutoSys keeps the calendar, dependencies, SLAs and alerting; Airflow runs DAGs only.

### Planning only

The operator approved the wording of all 40 v1 Stories at commit `f70651f5b`; those Stories now read `refined: true`. Wave 3 Stories 237.1 and 238.1 stay unapproved outlines. Nothing is built until the operator says yes to the release.

## Invariants

Each rule passes or fails. The bracket names the source.

- **INV-1 — Zero privilege** (BRD mandate 4, ADR-04): Every workload shall be admitted under `restricted-v2` with no fixed UID, no
  added capability and no cluster-scoped object. *Check: the admission tier (E02) admits every rendered manifest in a client test namespace.*
- **INV-2 — Zero Helm** (ADR-01): The product shall deploy with `oc apply -k` only. *Check: no `Chart.yaml`, no `helm` call in the tree.*
- **INV-3 — No public pulls** (BRD mandate 1, 3): Every image shall come from the internal registry and every package from the JFrog
  remotes or the local channel. *Check: render scan for registry hosts; build with network limited to the mirrors.*
- **INV-4 — Externalized state** (BRD mandate 5): The product shall run no in-cluster database, broker or NFS. *Check: no
  StatefulSet but the ones the overlay names as caches; manifest scan.*
- **INV-5 — User code isolated** (BRD § 4): Notebook and task pods shall run as `workload-runner` with
  `automountServiceAccountToken: false` behind default-deny NetworkPolicy. *Check: admission tier plus a pod that tries the API and egress.*
- **INV-6 — Core/overlay boundary** (Dream ruling 1): No estate-specific value shall appear outside `deploy/overlays/estate/`.
  *Check: the boundary check (E02) scans for estate hosts, names and ids.*
- **INV-7 — Flags are runtime only** (BRD mandate 6): Every runtime flag shall default FALSE in production and keep a working OFF
  path; no flag shall select topology. *Check: flag registry lint; dual-state scenarios.*
- **INV-8 — Pristine upstream** (BRD mandate 2): Vendored `src/` shall carry no direct edit; changes live in `packages/`,
  `extensions/` or `patches/`. *Check: `sync-upstream.sh --verify` diffs `src/` against `UPSTREAM.lock.yaml`.*
- **INV-9 — Listed images** (BRD mandate 1): Every image shall write `/etc/pkg-manifest.json` from its lock. *Check: container test.*
- **INV-10 — One identity** (ADR-02): Every human sign-in shall go through the corporate OIDC IdP (or the Keycloak overlay, or the
  desktop profile's dummy / portal-oidc modes); no local password in production. *Check: config lint; journey UJ-1; `@story_239_5`.*
- **INV-11 — No secret in the tree** (repo policy): No secret shall appear in a manifest, image layer or log. *Check: warden scan,
  image scan, log assertion in the suite.*
- **INV-12 — Acceptance first** (operator steer 3): Every Story's acceptance criteria shall cite scenario tags, and each scenario shall
  be shown red before the change that greens it. *Check: tag report (E02); review.*
- **INV-13 — Configuration, not a fork** (operator steer 5): The base, estate and desktop profiles shall run the same core code; a
  profile differs only in its settings and in which processes it starts, and every setting that only the desktop may use is refused
  outside it. *Check: boundary check for profile branches outside settings modules; `@story_239_1 @negative`.*

## Shared nouns and seams

**Nouns.** *Core* — everything but the estate overlay. *Overlay* — `deploy/overlays/<estate>/`, values and components only. *Profile* — base, estate or desktop: one set of settings over the same core (INV-13). *Wave* — a
delivery slice (0, 1A–1E, 2A–2D, 3A–3B). *Journey* — a user-visible flow with a `.feature` file. *Scenario* — one Gherkin scenario,
tagged with Story, flag state, level and priority. *Flag* — a runtime switch in application or plugin code (django-waffle or an
environment variable). *Local channel* — the conda channel this product builds. *Lock* — a `pixi.lock`. *Manifest* —
`/etc/pkg-manifest.json`.

### Integration Points Registry

Eight managed services; nothing else is reached (BRD § 3.1, kept whole; research Q2–Q6 refinements in the last column).

| # | Service | Role | Protocol and auth | Consumers | Refinement |
|---|---|---|---|---|---|
| 1 | Managed PostgreSQL | Metadata, one DB per workload | TLS `verify-full` + CA bundle; least-privilege role per DB | Django `django`, nebi `nebi`, JupyterHub `jupyterhub`, Airflow `airflow`, Superset `superset`, optional `gitstore`, optional `lineage` (receiver) | `lineage` DB added for the optional receiver (E09) |
| 2 | NetApp StorageGRID S3 | Artifacts, logs, DAGs, bundles, channel | HTTPS S3 with `AWS_CA_BUNDLE`; keys scoped per prefix | channel `conda-channel/`, zot `zot-oci/`, JupyterHub `notebooks/`, Airflow `airflow-dags/` `airflow-logs/`, OpenLineage `openlineage/`, Django `django/` | `rattler-index s3 --endpoint-url`; OL one object per event |
| 3 | Managed Redis | Cache and Celery broker | `rediss://` + ACL | see Redis usage map | unchanged |
| 4 | Red Hat OCP 4.x | Runtime | `oc apply -k`; namespace Roles; NetworkPolicy | every workload | client test namespace on a real cluster for admission proofs |
| 5 | JFrog Artifactory | Conda, PyPI, npm, Go remotes; local channel option | HTTPS + token (`.netrc`, `GOPROXY`, `.npmrc`, pixi mirrors) | rattler-build, pixi lock, image builds | Go needs a virtual repo; remotes cache on demand |
| 6 | GitHub Enterprise | Forge for the platform repo and user notebooks | HTTPS (OIDC/PAT) or SSH | repo, `jupyterlab-git`, DAG bundle CI | CI publishes a DAG archive for `S3ArchiveDagBundle` |
| 7 | AutoSys | Enterprise clock | HTTPS M2M: client-credentials JWT (or mTLS) + `Idempotency-Key` | Airflow 2B directly (native HTTP job), or the optional 2C proxy | AutoSys `job_type: HTTP` (r12 compatibility) |
| 8 | Corporate OIDC IdP | SSO | OIDC discovery, PKCE, RFC 8628 device grant, flat `groups` | Django, oauth2-proxy, skillsctl, JupyterHub, Airflow FAB, Superset, frames | `OIDC_GROUPS_CLAIM` maps a non-flat claim; Keycloak overlay as fallback |

### Desktop substitution map (operator steer 5; pyforge-governed-analytics:AD-25)

The desktop profile reaches none of the eight services. Each is replaced by something pixi installs from conda-forge; the last column is
what the substitute cannot prove, which stays an estate-only test (`@estate_only`).

| # | Estate service | Desktop substitute | Not proven on the desktop |
|---|---|---|---|
| 1 | Managed PostgreSQL | SQLite, one file per service (Django, JupyterHub, Airflow 3, Superset), in WAL mode; optional `postgresql` from conda-forge as a plain user process, pinned to the estate's major, for parity | concurrency at load; PostgreSQL-only features (pg-git-remote, the JSONB receiver: flags stay FALSE) |
| 2 | StorageGRID S3 | a local folder through fsspec (`file://`); optional `moto_server` for S3-API parity | S3 semantics: consistency, conditional writes, multipart, IAM per prefix |
| 3 | Managed Redis | Django LocMem or file cache, sessions in the database; Superset `FileSystemCache`, async queries off; Airflow LocalExecutor needs none | cross-process cache sharing; Celery |
| 4 | OCP 4.x + Kustomize | process-compose orchestrating every service; pixi tasks `dev-init`, `dev-up`, `dev-test`, `dev-reset` | `restricted-v2` admission, the two-namespace split, NetworkPolicy, KubernetesExecutor, KubeSpawner, real multi-user isolation |
| 5 | JFrog remotes; S3 rattler-index channel; zot | conda-forge directly, and the local channel as a folder indexed by `rattler-index fs`; OCI bundles stubbed (a folder of environment specs) | the air-gapped build; OCI push and pull |
| 6 | GitHub Enterprise | any git remote the developer has; jupyterlab-git, nbdime, nbstripout unchanged | GHE SSO |
| 7 | AutoSys | `airflow dags trigger`, or `platform-autosys-proxy` pointed at local Airflow | AutoSys's HTTP job itself |
| 8 | Corporate OIDC IdP + oauth2-proxy | option A: dummy sign-in, one user; option B: the portal as an OIDC provider (django-oauth-toolkit) behind `enable_portal_local_oidc_provider`, signing the developer in to the hub, Airflow and Superset | the corporate IdP's claims, device grant and group sync |

### Redis usage map

| Consumer | DB index | Use | Needed |
|---|---|---|---|
| Django | `/0` | cache, sessions | yes |
| Django | `/1` | Celery broker and results | yes |
| Superset | `/2` | metadata, filter-state and explore caches, rate limit, optional SQL Lab Celery | yes (E11) |
| nebi | `/3` | build queue across replicas | only with >1 worker replica |
| Airflow 3 | none | KubernetesExecutor needs no broker | no |
| JupyterHub, skillsctl, zot, frames, provenance-collector | none | — | no |
| Desktop profile (every consumer) | none | local caches (desktop substitution map, row 3) | no |

### Logical tenancy (operator's wave letters)

| Wave | Workload | Namespace (2-NS) | PostgreSQL | Redis | S3 prefix | Auth | Route | BRD wave |
|---|---|---|---|---|---|---|---|---|
| 0 | Supply chain, harness, base deploy | CI; `platform-core` for base objects | — | — | `conda-channel/` (seed) | JFrog token | — | W0 |
| 1A | S3 rattler-index channel + zot OCI | `platform-core` | — | — | `conda-channel/`, `zot-oci/` | S3 IAM; ClusterIP | internal | 1A + 1B |
| 1B | oauth2-proxy gateway + nebi | `platform-core` | `nebi` | `/3` optional | OCI push to zot | oauth2-proxy `/`; Bearer JWT `/api/` | `nebi.<domain>` | 1C |
| 1C | skillsctl | `platform-core` | — (SQLite 1Gi PVC) | — | — | native OIDC + device grant | `skills.<domain>` | 1D |
| 1D | Django portal + package inventory | `platform-core` | `django` | `/0`, `/1` | `django/` | django-allauth OIDC | `app.<domain>` | 1D (W1D-02) |
| 1E (opt) | PostgreSQL git remote | `platform-core` | `gitstore` | — | — | OIDC bearer | `git.<domain>` | 1E |
| 2A | JupyterHub + split CHP + jhub-apps + theme | hub `core`, pods `compute` | `jupyterhub` | — | `notebooks/` | GenericOAuthenticator | `jupyter.<domain>` | 2A |
| 2B | Airflow 3 + OpenLineage S3 | control `core`, tasks `compute` | `airflow` (+ `lineage` opt) | — | `airflow-dags/`, `airflow-logs/`, `openlineage/` | FAB OAuth + oauth2-proxy; JWT API | `airflow.<domain>` | 2B |
| 2C (opt) | AutoSys trigger proxy | `platform-core` | — | — | — | client-credentials JWT / mTLS | `autosys-api.<domain>` | 2C |
| 2D | Superset 6.1 | `platform-core` | `superset` | `/2` | exports opt | FAB + authlib OIDC | `superset.<domain>` | 2D |
| 3A | nebari-frames | `platform-core` | — (SQLite) | — | — | OIDC + MCP | `frames.<domain>` | 3A |
| 3B | provenance-collector (namespace-scoped) | `platform-core` | — | — | — | oauth2-proxy | `provenance.<domain>` | 3B |
| 1A–2D (desktop) | every Wave 1–2 workload as a local process (E14) | one computer, no namespace | a SQLite file per service | none | `.ga-dev/data/<service>/` | dummy, or the portal's local OIDC | `localhost:8000` (front door), a port each | — |

The operator's breakdown merges the BRD's 1A and 1B and shifts nebi, skillsctl and the portal one letter earlier; the BRD's letters are
kept in the last column so its text still resolves. The Dream's ruling 8 says "skillsctl in Wave 1D" in the BRD's letters, which is 1C
here.

### Runtime flags (application and plugin code only)

| Flag | Wave | Provider | Prod default | Legacy OFF path | Cleanup | Story |
|---|---|---|---|---|---|---|
| `enable_nebari_oidc_sso` | 1D | django-waffle | FALSE | existing Django login | delete legacy auth 14 days after cutover | 231.1 |
| `enable_nebari_portal_nav` | 1D | django-waffle | FALSE | existing nav | remove 14 days after Wave 2B GA | 231.2 |
| `enable_nebi_pkg_inventory` | 1D | django-waffle | FALSE | no inventory page (404) | retained as ops switch | 231.3 |
| `enable_pg_git_remote` | 1E | django-waffle | FALSE | endpoints 404, no schema | keep or remove if Path 1 only | 232.1 |
| `ENABLE_NEBI_DYNAMIC_ENVS` | 2A | env var | FALSE | static image list | remove static fallback 14 days after 2A | 233.4 |
| `enable_openlineage_receiver` | 2B | django-waffle | FALSE | S3 sink only | keep as toggle | 234.3 |
| `enable_autosys_trigger_bridge` | 2C | django-waffle | FALSE | AutoSys calls Airflow directly (234.4) | remove 14 days after 2B GA | 235.1 |
| `enable_portal_local_oidc_provider` | 1D (desktop) | django-waffle | FALSE | option A, dummy sign-in | reviewed 14 days after 2D GA: removed if no developer used option B in that window, else kept as a desktop switch; estate settings refuse it ON | 239.5 |

Topology (namespace mode, IdP, Keycloak, storage, AutoSys option) is chosen by overlay components, and the desktop profile by its
settings (pyforge-governed-analytics:AD-25, pyforge-governed-analytics:AD-26), never by these flags.

## Non-functional requirements

- **NFR-1 Security:** INV-1, INV-5, INV-11 hold; all routes TLS edge with HSTS; oauth2-proxy or native OIDC on every route; no route
  without a group check; a state-changing portal request without a CSRF token is refused; a CSRF test fails when the token is omitted;
  a signed-in portal session expires after 12 hours. *Check: admission tier; ZAP baseline scan per route (security level);
  `@story_231_1 @security` PRT-09 to PRT-12.*
- **NFR-2 Availability:** a hub restart drops no running notebook (split CHP); target 99.5% in business hours for portal, hub and
  Airflow API. *Check: chaos scenario kills the hub pod mid-session.*
- **NFR-3 Performance:** spawn P95 ≤ 300 s warm (OKR-1); portal page P95 ≤ 1.5 s; DAG trigger API P95 ≤ 2 s; inventory page ≤ 3 s at
  500 pods. *Check: k6 and Playwright timings.*
- **NFR-4 Capacity:** pilot 50 concurrent notebook users, 200 DAG runs/day; quotas set by the overlay. *Check: k6 load profile.*
- **NFR-5 Supply chain:** every package from a lock; CVE floors from one table (`docs` of the architecture); rebuild within OKR-6.
  *Check: lock audit; `pixi.lock` diff gate.*
- **NFR-6 Observability:** logs to stdout and S3 (Airflow); `/healthz` and `/metrics` on every service; OIDC sign-in audit kept 1 year.
  *Check: integration probes.*
- **NFR-7 Accessibility:** portal and theme pages meet WCAG 2.2 AA. *Check: axe scan in every portal scenario.*
- **NFR-8 Auditability:** lineage event per task run; package manifest per pod; flag changes logged. *Check: lineage count equals task
  instances.*
- **NFR-9 Recoverability:** redeploy from manifests in ≤ 4 h; data RPO is the managed services' backup. *Check: Story 227.6 DR rehearsal per release, or a dated record of why it waits.*
- **NFR-10 Portability:** OKR-7. *Check: reference overlay CI job.*
- **NFR-11 Test quality:** acceptance suite ≤ 30 min per target, flake rate ≤ 2%, every scenario tagged. *Check: suite report.*
- **NFR-12 Data protection:** notebook outputs stripped on commit; email never used as identity without `email_verified`. *Check:
  UJ-2 commit scenario; oauthenticator config lint.*

- **NFR-13 Desktop footprint:** with every desktop service up and one notebook server, the profile uses ≤ 8 GB of memory (target 4–6
  GB); `dev-up` with the portal and the hub alone stays ≤ 4 GB. *Check: `@story_239_7 @perf`, resident memory summed over
  process-compose's processes.*
- **NFR-14 Desktop platforms:** Linux (x86-64, arm64) and macOS (arm64) run the profile natively; Windows runs it inside WSL2, because
  JupyterHub and Airflow do not support native Windows (research Q9). *Check: the desktop CI job on Linux and macOS; WSL2 by the
  developer guide's checklist.*

## Journeys

Each journey has a feature file in the test design and is the source of its scenarios.

- **UJ-1 Portal sign-in.** Priya opens the portal, is sent to the corporate IdP, returns signed in, and sees only the tiles her groups
  allow. With `enable_nebari_oidc_sso` OFF the legacy login still works. (`portal_oidc_login.feature`)
- **UJ-2 Notebook spawn.** Priya picks a team environment and gets a running kernel in `platform-compute`; her pod cannot reach the
  Kubernetes API. She commits to GHE; outputs are stripped. (`jupyterhub_spawn.feature`, `notebook_git.feature`)
- **UJ-3 App launch.** Priya publishes a Panel app with jhub-apps, shares it with her group; Dev opens it; the public toggle is absent.
  (`jhub_apps_launch.feature`)
- **UJ-4 AutoSys starts a DAG.** An AutoSys HTTP job posts to the trigger with a client-credentials token; the DAG run starts once even
  if AutoSys retries; AutoSys polls the end state; lineage objects land in S3. (`airflow_autosys_trigger.feature`, `lineage.feature`)
- **UJ-5 Dashboard.** Lena signs in to Superset through the IdP; her role comes from her groups; a dashboard loads from cache.
  (`superset_dashboard.feature`)
- **UJ-6 Package inventory.** Omar opens the inventory and sees, per pod, the packages from its manifest, with any pod whose manifest
  differs from its lock marked. (`package_inventory.feature`)
- **UJ-7 Skills by device flow.** Kai runs `skillsctl login`, approves the code in a browser, then fetches a skill. (`skillsctl_device_login.feature`)
- **UJ-8 Provenance report.** Ade opens the provenance page and reads, per workload, image digest, manifest and lineage pointer, all
  from the namespace alone. (`provenance_report.feature`)
- **UJ-9 Operator deploy.** Omar runs `make deploy OVERLAY=estate`; the pre-apply check passes; every pod is admitted; the post-deploy
  suite runs. (`platform_admission.feature`, `overlay_contract.feature`)
- **UJ-10 Second estate.** Rin writes an overlay from the schema; the boundary check and the suite pass with no core change.
  (`overlay_contract.feature`)
- **UJ-11 Environment catalogue.** Priya requests a team environment in nebi; it is locked, published to zot and selectable in the
  spawner when `ENABLE_NEBI_DYNAMIC_ENVS` is ON. (`nebi_catalogue.feature`)

- **UJ-12 Local launch.** Desi clones the repository, runs `pixi run dev-init` and `pixi run dev-up`, opens `localhost:8000`, sees the
  desktop banner, signs in, starts a notebook, triggers a DAG and opens a dashboard, then runs `pixi run dev-test`. (`desktop_profile.feature`)

## Capabilities Matrix

| Capability | Wave | Epic | OKRs | Journeys |
|---|---|---|---|---|
| GOVANL-CAP-1 Locked supply chain | 0 | E01 | OKR-3, OKR-6 | UJ-9 |
| GOVANL-CAP-2 Acceptance harness and deploy contract | 0 | E02 | OKR-4, OKR-5, OKR-7 | UJ-9, UJ-10 |
| GOVANL-CAP-3 Package channel and bundle registry | 1A | E03 | OKR-6 | UJ-11 |
| GOVANL-CAP-4 Gateway and environment catalogue | 1B | E04 | OKR-2 | UJ-11 |
| GOVANL-CAP-5 Agent skills registry | 1C | E05 | — | UJ-7 |
| GOVANL-CAP-6 Portal and package inventory | 1D | E06 | OKR-3 | UJ-1, UJ-6 |
| GOVANL-CAP-7 PostgreSQL git remote (optional) | 1E | E07 | — | UJ-2 (Path 2) |
| GOVANL-CAP-8 Notebooks and published apps | 2A | E08 | OKR-1 | UJ-2, UJ-3, UJ-11 |
| GOVANL-CAP-9 Pipelines and lineage | 2B | E09 | — | UJ-4 |
| GOVANL-CAP-10 AutoSys trigger proxy (optional) | 2C | E10 | — | UJ-4 |
| GOVANL-CAP-11 Dashboards | 2D | E11 | — | UJ-5 |
| GOVANL-CAP-12 Agent frames | 3A | E12 | — | UJ-7 |
| GOVANL-CAP-13 Namespace provenance | 3B | E13 | OKR-3 | UJ-8 |
| GOVANL-CAP-14 Desktop developer profile | 1A–2D | E14 | OKR-8, OKR-9 | UJ-12 |

## Epic map

The numbered lines bind. A line is cited as `E05-L02` and as the `GOVANL-REQ-n` (`FR-99` and after) ids named on it. Each check names its scenario tag; the scenario text is in the test design. The FR register below keeps each line's full detail; the initiative ticket holds the one-clause EARS form (operator ruling dl).

### E01: Lock the supply chain

**Capabilities:** GOVANL-CAP-1. **Moves:** OKR-3, OKR-6. **Needs:** nothing. **Wave:** 0.

**Delivers:** the staged CEP-13 recipes (by the companion recipes PR), the JFrog channel configuration, `Containerfile.pixi-ubi9`,
`UPSTREAM.lock.yaml` with `scripts/bootstrap-vendor.sh` and `scripts/sync-upstream.sh`, and the root Makefile.

**Done when:** every image of Waves 1–2 builds offline from a lock against the mirrors and lists its packages.

1. `GOVANL-REQ-1` (`FR-99`). WHEN Wave 0 starts, every inventory package that conda-forge lacks or carries below its pinned floor shall have a CEP-13 recipe
   that builds for `linux-64`. *Check: the companion recipes PR builds each; `@story_226_1`.*
2. `GOVANL-REQ-2` (`FR-100`). The build configuration shall resolve Conda, PyPI, npm and Go only through the remotes the overlay names. *Check: `@story_226_2 @integration`.*
3. `GOVANL-REQ-3` (`FR-101`). IF a solve or fetch reaches a host outside the configured remotes, THEN the build shall fail and name the host. *Check: `@story_226_2 @negative`.*
4. `GOVANL-REQ-4` (`FR-102`). Every image shall build from one `Containerfile.pixi-ubi9` and a `pixi.lock`, and write `/etc/pkg-manifest.json`. *Check: `@story_226_3`.*
5. `GOVANL-REQ-5` (`FR-103`). Every image shall run as an arbitrary UID in group 0 with writable paths group-owned by 0. *Check: `@story_226_3 @admission`.*
6. `GOVANL-REQ-6` (`FR-104`) / `GOVANL-REQ-7` (`FR-105`). WHEN `bootstrap-vendor.sh` runs, each upstream in `UPSTREAM.lock.yaml` shall be vendored at its pinned commit, and
   `sync-upstream.sh --verify` shall fail on any direct edit under `src/`. *Check: `@story_226_4`.*
7. `GOVANL-REQ-8` (`FR-106`). The Makefile shall offer one target per wave image and `make verify` for boundary, lint and render checks. *Check: `@story_226_5`.*
8. `GOVANL-REQ-83` (`FR-181`). `make verify` shall run a dependency licence rule, a vulnerability scan and a static scan. *Check: `@story_226_6`, `@story_226_5` SUP-19.*
9. `GOVANL-REQ-88` (`FR-186`). The product shall name GitHub private vulnerability reporting on `rxm7706/local-recipes` as its security report address. *Check: `@story_226_6` SUP-20.*

### E02: Prove every journey and every manifest

**Capabilities:** GOVANL-CAP-2. **Moves:** OKR-4, OKR-5, OKR-7. **Needs:** nothing. **Wave:** 0.

**Delivers:** the acceptance harness (pytest + pytest-bdd + pytest-playwright), the test identity provider and auth helpers, the
admission tier, the base Kustomize tree with the overlay contract and boundary check, and the security baseline.

**Done when:** an empty feature runs red against a target, every base manifest is admitted under `restricted-v2`, and a missing overlay
key is refused by name.

1. `GOVANL-REQ-9` (`FR-107`). The harness shall run every `.feature` file against a `--target` of `ci`, `microshift`, `deployed-test`, `deployed` or `local`. *Check: `@story_227_1`.*
2. `GOVANL-REQ-10` (`FR-108`). The harness shall report every scenario that lacks a Story, level, priority or flag-state tag, and fail the run. *Check: `@story_227_1 @negative`.*
3. `GOVANL-REQ-11` (`FR-109`). In CI, a Keycloak realm shall stand in for the IdP with a device grant, a client-credentials client and test users in named groups. *Check: `@story_227_2`.*
4. `GOVANL-REQ-12` (`FR-110`). Every rendered manifest of the base and each overlay shall be admitted under `restricted-v2` in a client test namespace on a real cluster. *Check: `@story_227_3 @admission`.*
5. `GOVANL-REQ-13` (`FR-111`). IF a manifest sets a fixed UID, privilege, a capability or a cluster-scoped kind, THEN the admission tier shall fail and name it. *Check: `@story_227_3 @negative`.*
6. `GOVANL-REQ-14` (`FR-112`) / `GOVANL-REQ-15` (`FR-113`). A schema shall list every overlay key; the pre-apply check shall refuse a missing or malformed key by name. *Check: `@story_227_4`.*
7. `GOVANL-REQ-16` (`FR-114`). IF an estate-specific value appears outside `deploy/overlays/estate/`, THEN the boundary check shall fail with file and line. *Check: `@story_227_4 @negative`.*
8. `GOVANL-REQ-17` (`FR-115`). The single-namespace overlay shall render the same `workload-runner` account and NetworkPolicies as the two-namespace base. *Check: `@story_227_4`.*
9. `GOVANL-REQ-18` (`FR-116`). The base shall create `workload-runner` without a token mount, default-deny NetworkPolicies and the CA bundle. *Check: `@story_227_5`.*
10. `GOVANL-REQ-84` (`FR-182`). WHEN release v1 is gated, the operator shall run the acceptance suite on the deployed estate and walk each journey by hand once. *Check: `@story_227_6`.*
11. `GOVANL-REQ-85` (`FR-183`). The rehearsal shall include an NFR-9 disaster-recovery rehearsal. *Check: `@story_227_6` HAR-13.*
12. `GOVANL-REQ-86` (`FR-184`). WHEN the NFR-9 rehearsal cannot run, the rehearsal record shall say why it waits. *Check: `@story_227_6` HAR-13.*

### E03: Serve the local channel and environment bundles

**Capabilities:** GOVANL-CAP-3. **Moves:** OKR-6. **Needs:** E01, E02. **Wave:** 1A.

**Delivers:** the S3-indexed local channel and the zot registry.

**Done when:** pixi solves from the S3 channel and nebi can push a bundle to zot.

1. `GOVANL-REQ-19` (`FR-117`). WHEN CI publishes, `rattler-index s3` shall write repodata, its zst form and sharded index to the channel prefix. *Check: `@story_228_1`.*
2. `GOVANL-REQ-20` (`FR-118`). pixi shall resolve the local channel from the URL the overlay names. *Check: `@story_228_1`.*
3. `GOVANL-REQ-21` (`FR-119`). zot shall accept OCI pushes from nebi's account, backed by S3. *Check: `@story_228_2`.*
4. `GOVANL-REQ-22` (`FR-120`). IF a client outside `platform-core` connects to zot, THEN NetworkPolicy shall refuse it. *Check: `@story_228_2 @negative`.*

### E04: Gate the routes and catalogue environments

**Capabilities:** GOVANL-CAP-4. **Moves:** OKR-2. **Needs:** E03. **Wave:** 1B.

**Delivers:** the oauth2-proxy gateway and nebi behind it.

**Done when:** a browser and an API client each pass the gateway by group, and a team environment is locked and published.

1. `GOVANL-REQ-23` (`FR-121`). WHEN an unauthenticated browser opens a gated route, the gateway shall redirect it to the IdP and admit it only in an allowed group. *Check: `@story_229_1`.*
2. `GOVANL-REQ-24` (`FR-122`). The gateway shall admit an API call with a valid bearer JWT from the IdP. *Check: `@story_229_1`.*
3. `GOVANL-REQ-25` (`FR-123`). IF the groups claim is missing or maps to no allowed group, THEN the gateway shall deny with 403. *Check: `@story_229_1 @negative`.*
4. `GOVANL-REQ-26` (`FR-124`). nebi shall serve behind the gateway and publish a locked workspace to zot. *Check: `@story_229_2`.*
5. `GOVANL-REQ-27` (`FR-125`). IF nebi is down, THEN image builds and notebook spawns from static images shall still succeed. *Check: `@story_229_2 @chaos`.*

### E05: Register agent skills

**Capabilities:** GOVANL-CAP-5. **Needs:** E02. **Wave:** 1C.

**Delivers:** skillsctl with OIDC, device grant and a PVC.

**Done when:** a CLI signs in by device flow and fetches a skill.

1. `GOVANL-REQ-28` (`FR-126`). skillsctl shall sign a CLI in by the device grant against the IdP. *Check: `@story_230_1`.*
2. `GOVANL-REQ-29` (`FR-127`). IF the IdP's discovery document lacks a device endpoint, THEN the pre-apply check shall fail and name the Keycloak overlay. *Check: `@story_230_1 @negative`.*
3. `GOVANL-REQ-30` (`FR-128`). Skills shall survive a pod restart on the PVC. *Check: `@story_230_1 @chaos`.*

### E06: Open the portal and show what runs

**Capabilities:** GOVANL-CAP-6. **Moves:** OKR-3. **Needs:** E04. **Wave:** 1D.

**Delivers:** OIDC sign-in alignment, portal navigation and the live package inventory, each behind its flag.

**Done when:** UJ-1 and UJ-6 pass with each flag ON and OFF.

1. `GOVANL-REQ-31` (`FR-129`) / `GOVANL-REQ-32` (`FR-130`). WHEN `enable_nebari_oidc_sso` is ON, Django shall sign users in through the IdP; WHEN OFF, the legacy login shall work unchanged. *Check: `@story_231_1 @flag_on @flag_off`.*
2. `GOVANL-REQ-33` (`FR-131`). WHEN `enable_nebari_portal_nav` is ON, the portal shall show only tiles the user's groups allow; WHEN OFF, the existing navigation. *Check: `@story_231_2`.*
3. `GOVANL-REQ-34` (`FR-132`). WHEN `enable_nebi_pkg_inventory` is ON, the inventory shall list per pod the packages of its manifest, read through a read-only API role. *Check: `@story_231_3`.*
4. `GOVANL-REQ-35` (`FR-133`). The inventory shall mark a pod whose manifest differs from its lock. *Check: `@story_231_3`.*
5. `GOVANL-REQ-36` (`FR-134`). IF the API read is denied or times out, THEN the inventory shall say so and return 200, not an error page. *Check: `@story_231_3 @negative`.*
6. `GOVANL-REQ-80` (`FR-178`). IF a state-changing portal request lacks a CSRF token, THEN the portal shall refuse it. *Check: `@story_231_1 @security @negative`.*
7. `GOVANL-REQ-81` (`FR-179`). The portal CSRF test shall fail when a state-changing request omits the token. *Check: `@story_231_1 @security @negative`.*
8. `GOVANL-REQ-82` (`FR-180`). A signed-in portal session shall expire after 12 hours. *Check: `@story_231_1 @security`.*

### E07: Offer a git remote in PostgreSQL (optional)

**Capabilities:** GOVANL-CAP-7. **Needs:** E06. **Wave:** 1E.

**Delivers:** `packages/platform-pg-git-remote/` behind `enable_pg_git_remote`.

**Done when:** clone and push work with the flag ON; nothing exists with it OFF.

1. `GOVANL-REQ-37` (`FR-135`). WHEN `enable_pg_git_remote` is ON, clone and push over smart HTTP shall work against the `gitstore` schema. *Check: `@story_232_1 @flag_on`.*
2. `GOVANL-REQ-38` (`FR-136`) / `GOVANL-REQ-39` (`FR-137`). WHEN it is OFF, the git endpoints shall return 404 and no `gitstore` object shall be created. *Check: `@story_232_1 @flag_off`.*
3. `GOVANL-REQ-40` (`FR-138`). Each repository shall admit push only to its owning group via OIDC bearer. *Check: `@story_232_1 @negative`.*

### E08: Give data scientists notebooks and published apps

**Capabilities:** GOVANL-CAP-8. **Moves:** OKR-1. **Needs:** E04, E06. **Wave:** 2A.

**Delivers:** JupyterHub with split CHP and kubespawner; jhub-apps, jupyterlab-jhub-apps and the theme; the git tools; dynamic nebi
environments.

**Done when:** UJ-2 and UJ-3 pass, and a hub restart drops no session.

1. `GOVANL-REQ-41` (`FR-139`). JupyterHub shall sign users in with GenericOAuthenticator, admit by group, and never take email as identity without `email_verified`. *Check: `@story_233_1`.*
2. `GOVANL-REQ-42` (`FR-140`). A hub restart shall leave running notebooks reachable through the split CHP. *Check: `@story_233_1 @chaos`.*
3. `GOVANL-REQ-43` (`FR-141`). Spawned pods shall run in `platform-compute` as `workload-runner` and fail to reach the Kubernetes API. *Check: `@story_233_1 @security`.*
4. `GOVANL-REQ-44` (`FR-142`). jhub-apps shall publish an app shared by group, with the public toggle disabled by the estate overlay. *Check: `@story_233_2`.*
5. `GOVANL-REQ-45` (`FR-143`). The hub pages shall carry the theme and meet WCAG 2.2 AA. *Check: `@story_233_2 @a11y`.*
6. `GOVANL-REQ-46` (`FR-144`) / `GOVANL-REQ-47` (`FR-145`). Every user image shall include jupyterlab-git, nbdime and nbstripout, and a commit shall carry no cell output. *Check: `@story_233_3`.*
7. `GOVANL-REQ-48` (`FR-146`). WHEN `ENABLE_NEBI_DYNAMIC_ENVS` is ON, the spawner shall list nebi environments; WHEN OFF, the static image list. *Check: `@story_233_4`.*

### E09: Run pipelines the enterprise scheduler starts

**Capabilities:** GOVANL-CAP-9. **Needs:** E02, E03. **Wave:** 2B.

**Delivers:** Airflow 3 (KubernetesExecutor, `S3ArchiveDagBundle`, FAB OAuth + oauth2-proxy), OpenLineage to S3 with Assets, the
optional receiver, and the native AutoSys HTTP trigger.

**Done when:** UJ-4 passes without the optional proxy.

1. `GOVANL-REQ-49` (`FR-147`). The Airflow control plane shall run in `platform-core` and every task pod in `platform-compute` as `workload-runner`. *Check: `@story_234_1`.*
2. `GOVANL-REQ-50` (`FR-148`). DAGs shall load from `S3ArchiveDagBundle` with credentials only in a Connection. *Check: `@story_234_1`.*
3. `GOVANL-REQ-51` (`FR-149`) / `GOVANL-REQ-52` (`FR-150`). Every DAG shall declare `schedule=None`; a DAG that does not shall fail the bundle lint. *Check: `@story_234_1 @negative`.*
4. `GOVANL-REQ-53` (`FR-151`). Each task run shall write one OpenLineage event object to the `openlineage/` prefix. *Check: `@story_234_2`.*
5. `GOVANL-REQ-54` (`FR-152`). WHEN `enable_openlineage_receiver` is ON, events shall also land in a partitioned JSONB table whose partitions older than 90 days are dropped. *Check: `@story_234_3`.*
6. `GOVANL-REQ-55` (`FR-153`). WHEN an AutoSys HTTP job posts a DAG run with a client-credentials JWT, Airflow shall start one run and return its id. *Check: `@story_234_4`.*
7. `GOVANL-REQ-56` (`FR-154`). IF the token is missing, expired or lacks the scheduler group, THEN the trigger shall return 401 or 403 and start nothing. *Check: `@story_234_4 @negative`.*

### E10: Bridge AutoSys idempotently (optional)

**Capabilities:** GOVANL-CAP-10. **Needs:** E09. **Wave:** 2C.

**Delivers:** `packages/platform-autosys-proxy/` behind `enable_autosys_trigger_bridge`.

**Done when:** a retried AutoSys call starts one run.

1. `GOVANL-REQ-57` (`FR-155`). WHEN ON, a POST with an `Idempotency-Key` shall start one DAG run and return its id. *Check: `@story_235_1 @flag_on`.*
2. `GOVANL-REQ-58` (`FR-156`). A repeat with the same key shall return the same run id and start nothing. *Check: `@story_235_1`.*
3. `GOVANL-REQ-59` (`FR-157`). A status call shall return the run's end state in the form AutoSys's `success_criteria_json` reads. *Check: `@story_235_1`.*
4. `GOVANL-REQ-60` (`FR-158`). WHEN OFF, the proxy routes shall return 404. *Check: `@story_235_1 @flag_off`.*

### E11: Give analysts dashboards

**Capabilities:** GOVANL-CAP-11. **Needs:** E01, E04. **Wave:** 2D.

**Delivers:** Superset 6.1 from the local recipe `superset` 6.1.0 (hybrid lock if that recipe is withdrawn), OIDC by authlib, Redis `/2`; publication of the Wave 2 tag and runbook.

**Done when:** UJ-5 passes.

1. `GOVANL-REQ-61` (`FR-159`). Superset 6.1 shall install from the local recipe `superset` 6.1.0, or from the hybrid lock if that recipe is withdrawn. *Check: `@story_236_1`.*
2. `GOVANL-REQ-62` (`FR-160`). Superset shall sign users in through the IdP and map roles from groups. *Check: `@story_236_1`.*
3. `GOVANL-REQ-63` (`FR-161`). IF `SUPERSET_SECRET_KEY` is unset or the default, THEN Superset shall refuse to start. *Check: `@story_236_1 @negative`.*
4. `GOVANL-REQ-87` (`FR-185`). The publication Story shall prepare tag `pyforge-governed-analytics-2026.12.28`, image promotion and the `oc apply -k` runbook. *Check: `@story_236_2`.*

### E12: Serve agent frames (follow-on)

**Capabilities:** GOVANL-CAP-12. **Needs:** E05. **Wave:** 3A.

1. `GOVANL-REQ-64` (`FR-162`). nebari-frames shall serve over OIDC and MCP and read skills from skillsctl. *Check: `@story_237_1`.*

### E13: Report provenance inside the namespace (follow-on)

**Capabilities:** GOVANL-CAP-13. **Moves:** OKR-3. **Needs:** E06, E09. **Wave:** 3B.

1. `GOVANL-REQ-65` (`FR-163`). The collector shall report image digest, package manifest and lineage pointer per workload using a namespaced Role only. *Check: `@story_238_1`.*
2. `GOVANL-REQ-66` (`FR-164`). IF it is given a cluster-scoped permission, THEN the admission tier shall fail. *Check: `@story_238_1 @negative`.*

### E14: Run the product on a developer's computer

**Capabilities:** GOVANL-CAP-14. **Moves:** OKR-8, OKR-9. **Needs:** E02 (harness); lines 5–7 need the service each validates (E06,
E08, E09, E11). **Wave:** 1A–1D (lines 1–4), 2A–2D (lines 5–9). Operator steer 5, 2026-12-28.

**Delivers:** the settings layer, the desktop pixi environments and `process-compose.yaml`, the local channel and stores, SQLite for
each service, the two local sign-in options, local pipelines and lineage, the `local` test target and the developer guide.

**Done when:** a developer with only pixi brings every Wave 1–2 service up on Linux, macOS or WSL2, runs the `local` suite green, and
the core holds no desktop branch.

1. `GOVANL-REQ-67` (`FR-165`) / `GOVANL-REQ-68` (`FR-166`). Every service shall read its database, cache, storage, lineage transport and sign-in mode from settings, and the core shall hold no
   profile-specific branch outside its settings modules. *Check: `@story_239_1`.*
2. `GOVANL-REQ-69` (`FR-167`). IF the profile is not `desktop` and a setting selects dummy sign-in, SQLite, a local cache or a file store, THEN the service shall
   refuse to start and name the setting. *Check: `@story_239_1 @negative`.*
3. `GOVANL-REQ-70` (`FR-168`). WHEN a developer with only pixi runs `pixi run dev-init` and `pixi run dev-up` on Linux, macOS or WSL2, every desktop service
   shall be ready on `localhost`, from conda-forge and the local channel only, within OKR-8. *Check: `@story_239_2`.*
4. `GOVANL-REQ-71` (`FR-169`) / `GOVANL-REQ-72` (`FR-170`). The desktop profile shall serve the local channel from a folder indexed by `rattler-index` and every store from a local folder
   through fsspec; OCI bundles shall be stubbed. *Check: `@story_239_3`.*
5. `GOVANL-REQ-73` (`FR-171`) / `GOVANL-REQ-74` (`FR-172`). Django, JupyterHub, Airflow 3 and Superset shall each migrate an empty SQLite file and pass a smoke scenario, and each limit that
   research Q9 records shall be stated in the developer guide. *Check: `@story_239_4`.*
6. `GOVANL-REQ-75` (`FR-173`). A developer shall sign in by dummy sign-in (option A), or, WHEN `enable_portal_local_oidc_provider` is on, through the portal as an
   OIDC provider to the hub, Airflow and Superset (option B). *Check: `@story_239_5 @flag_on @flag_off`.*
7. `GOVANL-REQ-76` (`FR-174`). WHEN a DAG is triggered by the airflow CLI or by the AutoSys proxy pointed at local Airflow, it shall run on LocalExecutor from a
   LocalDagBundle and write one lineage event per task to a local folder. *Check: `@story_239_6`.*
8. `GOVANL-REQ-77` (`FR-175`) / `GOVANL-REQ-78` (`FR-176`). The acceptance suites shall run against a `local` target that deselects every `@estate_only` scenario and lists what it deselected,
   and the profile shall hold NFR-13. *Check: `@story_239_7 @perf`.*
9. `GOVANL-REQ-79` (`FR-177`). A developer guide shall take a new developer from a fresh clone to a passing `pixi run dev-test` and say why Windows runs through
   WSL2. *Check: `@story_239_8`.*

## Requirements (FR register)

Each FR keeps the PRD line's detail. The initiative requirement line is the one-clause form.

### FR-99: GOVANL-REQ-1 ← GOVANL-CAP-1

PRD line `E01-L01`. WHEN Wave 0 starts, every inventory package that conda-forge lacks or carries below its pinned floor shall have a CEP-13 recipe that builds for `linux-64`.

**Clause:** WHEN Wave 0 starts, every inventory package conda-forge lacks or holds below its floor shall have a CEP-13 recipe for linux-64.

### FR-100: GOVANL-REQ-2 ← GOVANL-CAP-1

PRD line `E01-L02`. The build configuration shall resolve Conda, PyPI, npm and Go only through the remotes the overlay names.

**Clause:** The build configuration shall resolve Conda, PyPI, npm and Go only through the remotes the overlay names.

### FR-101: GOVANL-REQ-3 ← GOVANL-CAP-1

PRD line `E01-L03`. IF a solve or fetch reaches a host outside the configured remotes, THEN the build shall fail and name the host.

**Clause:** IF a solve or fetch reaches a host outside the configured remotes, THEN the build shall fail and name the host.

### FR-102: GOVANL-REQ-4 ← GOVANL-CAP-1

PRD line `E01-L04`. Every image shall build from one `Containerfile.pixi-ubi9` and a `pixi.lock`, and write `/etc/pkg-manifest.json`.

**Clause:** Every image shall build from Containerfile.pixi-ubi9 and a pixi.lock, and write the package-manifest JSON.

### FR-103: GOVANL-REQ-5 ← GOVANL-CAP-1

PRD line `E01-L05`. Every image shall run as an arbitrary UID in group 0 with writable paths group-owned by 0.

**Clause:** Every image shall run as an arbitrary UID in group 0 with writable paths group-owned by 0.

### FR-104: GOVANL-REQ-6 ← GOVANL-CAP-1

PRD line `E01-L06`. WHEN `bootstrap-vendor.sh` runs, each upstream in `UPSTREAM.lock.yaml` shall be vendored at its pinned commit, and `sync-upstream.sh --verify` shall fail on any direct edit under `src/`.

**Clause:** WHEN bootstrap-vendor.sh runs, each upstream in UPSTREAM.lock.yaml shall vendor at its pinned commit.

### FR-105: GOVANL-REQ-7 ← GOVANL-CAP-1

PRD line `E01-L06`. WHEN `bootstrap-vendor.sh` runs, each upstream in `UPSTREAM.lock.yaml` shall be vendored at its pinned commit, and `sync-upstream.sh --verify` shall fail on any direct edit under `src/`.

**Clause:** sync-upstream.sh --verify shall fail on any direct edit under src/.

### FR-106: GOVANL-REQ-8 ← GOVANL-CAP-1

PRD line `E01-L07`. The Makefile shall offer one target per wave image and `make verify` for boundary, lint and render checks.

**Clause:** The Makefile shall offer one target per wave image and make verify for boundary, lint and render checks.

### FR-107: GOVANL-REQ-9 ← GOVANL-CAP-2

PRD line `E02-L01`. The harness shall run every `.feature` file against a `--target` of `ci`, `microshift`, `deployed-test`, `deployed` or `local`.

**Clause:** The harness shall run every .feature file against a --target of ci, microshift, deployed-test, deployed or local.

### FR-108: GOVANL-REQ-10 ← GOVANL-CAP-2

PRD line `E02-L02`. The harness shall report every scenario that lacks a Story, level, priority or flag-state tag, and fail the run.

**Clause:** The harness shall report every scenario that lacks a Story, level, priority or flag-state tag, and fail the run.

### FR-109: GOVANL-REQ-11 ← GOVANL-CAP-2

PRD line `E02-L03`. In CI, a Keycloak realm shall stand in for the IdP with a device grant, a client-credentials client and test users in named groups.

**Clause:** In CI, a Keycloak realm shall stand in for the IdP with a device grant, a client-credentials client and test users in named groups.

### FR-110: GOVANL-REQ-12 ← GOVANL-CAP-2

PRD line `E02-L04`. Every rendered manifest of the base and each overlay shall be admitted under `restricted-v2` in a client test namespace on a real cluster.

**Clause:** Every rendered manifest of the base and each overlay shall be admitted under restricted-v2 in a client test namespace on a real cluster.

### FR-111: GOVANL-REQ-13 ← GOVANL-CAP-2

PRD line `E02-L05`. IF a manifest sets a fixed UID, privilege, a capability or a cluster-scoped kind, THEN the admission tier shall fail and name it.

**Clause:** IF a manifest sets a fixed UID, privilege, a capability or a cluster-scoped kind, THEN the admission tier shall fail and name it.

### FR-112: GOVANL-REQ-14 ← GOVANL-CAP-2

PRD line `E02-L06`. A schema shall list every overlay key; the pre-apply check shall refuse a missing or malformed key by name.

**Clause:** A schema shall list every overlay key.

### FR-113: GOVANL-REQ-15 ← GOVANL-CAP-2

PRD line `E02-L06`. A schema shall list every overlay key; the pre-apply check shall refuse a missing or malformed key by name.

**Clause:** The pre-apply check shall refuse a missing or malformed overlay key by name.

### FR-114: GOVANL-REQ-16 ← GOVANL-CAP-2

PRD line `E02-L07`. IF an estate-specific value appears outside `deploy/overlays/estate/`, THEN the boundary check shall fail with file and line.

**Clause:** IF an estate-specific value appears outside deploy/overlays/estate/, THEN the boundary check shall fail with file and line.

### FR-115: GOVANL-REQ-17 ← GOVANL-CAP-2

PRD line `E02-L08`. The single-namespace overlay shall render the same `workload-runner` account and NetworkPolicies as the two-namespace base.

**Clause:** The single-namespace overlay shall render the same workload-runner account and NetworkPolicies as the two-namespace base.

### FR-116: GOVANL-REQ-18 ← GOVANL-CAP-2

PRD line `E02-L09`. The base shall create `workload-runner` without a token mount, default-deny NetworkPolicies and the CA bundle.

**Clause:** The base shall create workload-runner without a token mount, default-deny NetworkPolicies and the CA bundle.

### FR-117: GOVANL-REQ-19 ← GOVANL-CAP-3

PRD line `E03-L01`. WHEN CI publishes, `rattler-index s3` shall write repodata, its zst form and sharded index to the channel prefix.

**Clause:** WHEN CI publishes, rattler-index s3 shall write repodata, its zst form and sharded index to the channel prefix.

### FR-118: GOVANL-REQ-20 ← GOVANL-CAP-3

PRD line `E03-L02`. pixi shall resolve the local channel from the URL the overlay names.

**Clause:** pixi shall resolve the local channel from the URL the overlay names.

### FR-119: GOVANL-REQ-21 ← GOVANL-CAP-3

PRD line `E03-L03`. zot shall accept OCI pushes from nebi's account, backed by S3.

**Clause:** zot shall accept OCI pushes from nebi's account, backed by S3.

### FR-120: GOVANL-REQ-22 ← GOVANL-CAP-3

PRD line `E03-L04`. IF a client outside `platform-core` connects to zot, THEN NetworkPolicy shall refuse it.

**Clause:** IF a client outside platform-core connects to zot, THEN NetworkPolicy shall refuse it.

### FR-121: GOVANL-REQ-23 ← GOVANL-CAP-4

PRD line `E04-L01`. WHEN an unauthenticated browser opens a gated route, the gateway shall redirect it to the IdP and admit it only in an allowed group.

**Clause:** WHEN an unauthenticated browser opens a gated route, the gateway shall redirect it to the IdP and admit it only in an allowed group.

### FR-122: GOVANL-REQ-24 ← GOVANL-CAP-4

PRD line `E04-L02`. The gateway shall admit an API call with a valid bearer JWT from the IdP.

**Clause:** The gateway shall admit an API call with a valid bearer JWT from the IdP.

### FR-123: GOVANL-REQ-25 ← GOVANL-CAP-4

PRD line `E04-L03`. IF the groups claim is missing or maps to no allowed group, THEN the gateway shall deny with 403.

**Clause:** IF the groups claim is missing or maps to no allowed group, THEN the gateway shall deny with 403.

### FR-124: GOVANL-REQ-26 ← GOVANL-CAP-4

PRD line `E04-L04`. nebi shall serve behind the gateway and publish a locked workspace to zot.

**Clause:** nebi shall serve behind the gateway and publish a locked workspace to zot.

### FR-125: GOVANL-REQ-27 ← GOVANL-CAP-4

PRD line `E04-L05`. IF nebi is down, THEN image builds and notebook spawns from static images shall still succeed.

**Clause:** IF nebi is down, THEN image builds and notebook spawns from static images shall still succeed.

### FR-126: GOVANL-REQ-28 ← GOVANL-CAP-5

PRD line `E05-L01`. skillsctl shall sign a CLI in by the device grant against the IdP.

**Clause:** skillsctl shall sign a CLI in by the device grant against the IdP.

### FR-127: GOVANL-REQ-29 ← GOVANL-CAP-5

PRD line `E05-L02`. IF the IdP's discovery document lacks a device endpoint, THEN the pre-apply check shall fail and name the Keycloak overlay.

**Clause:** IF the IdP's discovery document lacks a device endpoint, THEN the pre-apply check shall fail and name the Keycloak overlay.

### FR-128: GOVANL-REQ-30 ← GOVANL-CAP-5

PRD line `E05-L03`. Skills shall survive a pod restart on the PVC.

**Clause:** Skills shall survive a pod restart on the PVC.

### FR-129: GOVANL-REQ-31 ← GOVANL-CAP-6

PRD line `E06-L01`. WHEN `enable_nebari_oidc_sso` is ON, Django shall sign users in through the IdP; WHEN OFF, the legacy login shall work unchanged.

**Clause:** WHEN enable_nebari_oidc_sso is ON, Django shall sign users in through the IdP.

### FR-130: GOVANL-REQ-32 ← GOVANL-CAP-6

PRD line `E06-L01`. WHEN `enable_nebari_oidc_sso` is ON, Django shall sign users in through the IdP; WHEN OFF, the legacy login shall work unchanged.

**Clause:** WHEN enable_nebari_oidc_sso is OFF, the legacy login shall work unchanged.

### FR-131: GOVANL-REQ-33 ← GOVANL-CAP-6

PRD line `E06-L02`. WHEN `enable_nebari_portal_nav` is ON, the portal shall show only tiles the user's groups allow; WHEN OFF, the existing navigation.

**Clause:** WHEN enable_nebari_portal_nav is ON, the portal shall show only tiles the user's groups allow; WHEN OFF, the existing navigation.

### FR-132: GOVANL-REQ-34 ← GOVANL-CAP-6

PRD line `E06-L03`. WHEN `enable_nebi_pkg_inventory` is ON, the inventory shall list per pod the packages of its manifest, read through a read-only API role.

**Clause:** WHEN enable_nebi_pkg_inventory is ON, the inventory shall list per pod the packages of its manifest, read through a read-only API role.

### FR-133: GOVANL-REQ-35 ← GOVANL-CAP-6

PRD line `E06-L04`. The inventory shall mark a pod whose manifest differs from its lock.

**Clause:** The inventory shall mark a pod whose manifest differs from its lock.

### FR-134: GOVANL-REQ-36 ← GOVANL-CAP-6

PRD line `E06-L05`. IF the API read is denied or times out, THEN the inventory shall say so and return 200, not an error page.

**Clause:** IF the API read is denied or times out, THEN the inventory shall say so and return 200, not an error page.

### FR-135: GOVANL-REQ-37 ← GOVANL-CAP-7

PRD line `E07-L01`. WHEN `enable_pg_git_remote` is ON, clone and push over smart HTTP shall work against the `gitstore` schema.

**Clause:** WHEN enable_pg_git_remote is ON, clone and push over smart HTTP shall work against the gitstore schema.

### FR-136: GOVANL-REQ-38 ← GOVANL-CAP-7

PRD line `E07-L02`. WHEN it is OFF, the git endpoints shall return 404 and no `gitstore` object shall be created.

**Clause:** WHEN enable_pg_git_remote is OFF, the git endpoints shall return 404.

### FR-137: GOVANL-REQ-39 ← GOVANL-CAP-7

PRD line `E07-L02`. WHEN it is OFF, the git endpoints shall return 404 and no `gitstore` object shall be created.

**Clause:** WHEN enable_pg_git_remote is OFF, the product shall leave no gitstore object.

### FR-138: GOVANL-REQ-40 ← GOVANL-CAP-7

PRD line `E07-L03`. Each repository shall admit push only to its owning group via OIDC bearer.

**Clause:** Each repository shall admit push only to its owning group via OIDC bearer.

### FR-139: GOVANL-REQ-41 ← GOVANL-CAP-8

PRD line `E08-L01`. JupyterHub shall sign users in with GenericOAuthenticator, admit by group, and never take email as identity without `email_verified`.

**Clause:** JupyterHub shall sign users in with GenericOAuthenticator, admit by group, and never take email as identity without email_verified.

### FR-140: GOVANL-REQ-42 ← GOVANL-CAP-8

PRD line `E08-L02`. A hub restart shall leave running notebooks reachable through the split CHP.

**Clause:** A hub restart shall leave running notebooks reachable through the split CHP.

### FR-141: GOVANL-REQ-43 ← GOVANL-CAP-8

PRD line `E08-L03`. Spawned pods shall run in `platform-compute` as `workload-runner` and fail to reach the Kubernetes API.

**Clause:** Spawned pods shall run in platform-compute as workload-runner and fail to reach the Kubernetes API.

### FR-142: GOVANL-REQ-44 ← GOVANL-CAP-8

PRD line `E08-L04`. jhub-apps shall publish an app shared by group, with the public toggle disabled by the estate overlay.

**Clause:** jhub-apps shall publish an app shared by group, with the public toggle disabled by the estate overlay.

### FR-143: GOVANL-REQ-45 ← GOVANL-CAP-8

PRD line `E08-L05`. The hub pages shall carry the theme and meet WCAG 2.2 AA.

**Clause:** The hub pages shall carry the theme and meet WCAG 2.2 AA.

### FR-144: GOVANL-REQ-46 ← GOVANL-CAP-8

PRD line `E08-L06`. Every user image shall include jupyterlab-git, nbdime and nbstripout, and a commit shall carry no cell output.

**Clause:** Every user image shall include jupyterlab-git, nbdime and nbstripout.

### FR-145: GOVANL-REQ-47 ← GOVANL-CAP-8

PRD line `E08-L06`. Every user image shall include jupyterlab-git, nbdime and nbstripout, and a commit shall carry no cell output.

**Clause:** A commit from a notebook shall carry no cell output.

### FR-146: GOVANL-REQ-48 ← GOVANL-CAP-8

PRD line `E08-L07`. WHEN `ENABLE_NEBI_DYNAMIC_ENVS` is ON, the spawner shall list nebi environments; WHEN OFF, the static image list.

**Clause:** WHEN ENABLE_NEBI_DYNAMIC_ENVS is ON, the spawner shall list nebi environments; WHEN OFF, the static image list.

### FR-147: GOVANL-REQ-49 ← GOVANL-CAP-9

PRD line `E09-L01`. The Airflow control plane shall run in `platform-core` and every task pod in `platform-compute` as `workload-runner`.

**Clause:** The Airflow control plane shall run in platform-core and every task pod in platform-compute as workload-runner.

### FR-148: GOVANL-REQ-50 ← GOVANL-CAP-9

PRD line `E09-L02`. DAGs shall load from `S3ArchiveDagBundle` with credentials only in a Connection.

**Clause:** DAGs shall load from S3ArchiveDagBundle with credentials only in a Connection.

### FR-149: GOVANL-REQ-51 ← GOVANL-CAP-9

PRD line `E09-L03`. Every DAG shall declare `schedule=None`; a DAG that does not shall fail the bundle lint.

**Clause:** Every DAG shall declare schedule=None.

### FR-150: GOVANL-REQ-52 ← GOVANL-CAP-9

PRD line `E09-L03`. Every DAG shall declare `schedule=None`; a DAG that does not shall fail the bundle lint.

**Clause:** A DAG that does not declare schedule=None shall fail the bundle lint.

### FR-151: GOVANL-REQ-53 ← GOVANL-CAP-9

PRD line `E09-L04`. Each task run shall write one OpenLineage event object to the `openlineage/` prefix.

**Clause:** Each task run shall write one OpenLineage event object to the openlineage/ prefix.

### FR-152: GOVANL-REQ-54 ← GOVANL-CAP-9

PRD line `E09-L05`. WHEN `enable_openlineage_receiver` is ON, events shall also land in a partitioned JSONB table whose partitions older than 90 days are dropped.

**Clause:** WHEN enable_openlineage_receiver is ON, events shall also land in a partitioned JSONB table whose partitions older than 90 days drop.

### FR-153: GOVANL-REQ-55 ← GOVANL-CAP-9

PRD line `E09-L06`. WHEN an AutoSys HTTP job posts a DAG run with a client-credentials JWT, Airflow shall start one run and return its id.

**Clause:** WHEN an AutoSys HTTP job posts a DAG run with a client-credentials JWT, Airflow shall start one run and return its id.

### FR-154: GOVANL-REQ-56 ← GOVANL-CAP-9

PRD line `E09-L07`. IF the token is missing, expired or lacks the scheduler group, THEN the trigger shall return 401 or 403 and start nothing.

**Clause:** IF the token is missing, expired or lacks the scheduler group, THEN the trigger shall return 401 or 403 and start nothing.

### FR-155: GOVANL-REQ-57 ← GOVANL-CAP-10

PRD line `E10-L01`. WHEN ON, a POST with an `Idempotency-Key` shall start one DAG run and return its id.

**Clause:** WHEN the AutoSys proxy is ON, a POST with an Idempotency-Key shall start one DAG run and return its id.

### FR-156: GOVANL-REQ-58 ← GOVANL-CAP-10

PRD line `E10-L02`. A repeat with the same key shall return the same run id and start nothing.

**Clause:** A repeat with the same key shall return the same run id and start nothing.

### FR-157: GOVANL-REQ-59 ← GOVANL-CAP-10

PRD line `E10-L03`. A status call shall return the run's end state in the form AutoSys's `success_criteria_json` reads.

**Clause:** A status call shall return the run's end state in the form AutoSys's success_criteria_json reads.

### FR-158: GOVANL-REQ-60 ← GOVANL-CAP-10

PRD line `E10-L04`. WHEN OFF, the proxy routes shall return 404.

**Clause:** WHEN the AutoSys proxy is OFF, the proxy routes shall return 404.

### FR-159: GOVANL-REQ-61 ← GOVANL-CAP-11

PRD line `E11-L01`. Superset 6.1 shall install from the local recipe `superset` 6.1.0, or from the hybrid lock if that recipe is withdrawn.

**Clause:** Superset 6.1 shall install from the local recipe superset 6.1.0, or from the hybrid lock if that recipe is withdrawn.

### FR-160: GOVANL-REQ-62 ← GOVANL-CAP-11

PRD line `E11-L02`. Superset shall sign users in through the IdP and map roles from groups.

**Clause:** Superset shall sign users in through the IdP and map roles from groups.

### FR-161: GOVANL-REQ-63 ← GOVANL-CAP-11

PRD line `E11-L03`. IF `SUPERSET_SECRET_KEY` is unset or the default, THEN Superset shall refuse to start.

**Clause:** IF SUPERSET_SECRET_KEY is unset or the default, THEN Superset shall refuse to start.

### FR-162: GOVANL-REQ-64 ← GOVANL-CAP-12

PRD line `E12-L01`. nebari-frames shall serve over OIDC and MCP and read skills from skillsctl.

**Clause:** nebari-frames shall serve over OIDC and MCP and read skills from skillsctl.

### FR-163: GOVANL-REQ-65 ← GOVANL-CAP-13

PRD line `E13-L01`. The collector shall report image digest, package manifest and lineage pointer per workload using a namespaced Role only.

**Clause:** The collector shall report image digest, package manifest and lineage pointer per workload using a namespaced Role only.

### FR-164: GOVANL-REQ-66 ← GOVANL-CAP-13

PRD line `E13-L02`. IF it is given a cluster-scoped permission, THEN the admission tier shall fail.

**Clause:** IF the collector is given a cluster-scoped permission, THEN the admission tier shall fail.

### FR-165: GOVANL-REQ-67 ← GOVANL-CAP-14

PRD line `E14-L01`. Every service shall read its database, cache, storage, lineage transport and sign-in mode from settings, and the core shall hold no profile-specific branch outside its settings modules.

**Clause:** Every service shall read its database, cache, storage, lineage transport and sign-in mode from settings.

### FR-166: GOVANL-REQ-68 ← GOVANL-CAP-14

PRD line `E14-L01`. Every service shall read its database, cache, storage, lineage transport and sign-in mode from settings, and the core shall hold no profile-specific branch outside its settings modules.

**Clause:** The core shall hold no profile-specific branch outside its settings modules.

### FR-167: GOVANL-REQ-69 ← GOVANL-CAP-14

PRD line `E14-L02`. IF the profile is not `desktop` and a setting selects dummy sign-in, SQLite, a local cache or a file store, THEN the service shall refuse to start and name the setting.

**Clause:** IF a non-desktop profile selects dummy sign-in, SQLite, local cache or a file store, THEN the service shall refuse to start and name it.

### FR-168: GOVANL-REQ-70 ← GOVANL-CAP-14

PRD line `E14-L03`. WHEN a developer with only pixi runs `pixi run dev-init` and `pixi run dev-up` on Linux, macOS or WSL2, every desktop service shall be ready on `localhost`, from conda-forge and the local channel only, within OKR-8.

**Clause:** WHEN a developer with only pixi runs dev-init and dev-up, every desktop service shall start on localhost within OKR-8.

### FR-169: GOVANL-REQ-71 ← GOVANL-CAP-14

PRD line `E14-L04`. The desktop profile shall serve the local channel from a folder indexed by `rattler-index` and every store from a local folder through fsspec; OCI bundles shall be stubbed.

**Clause:** The desktop profile shall serve the local channel from a folder indexed by rattler-index and every store from a local folder through fsspec.

### FR-170: GOVANL-REQ-72 ← GOVANL-CAP-14

PRD line `E14-L04`. The desktop profile shall serve the local channel from a folder indexed by `rattler-index` and every store from a local folder through fsspec; OCI bundles shall be stubbed.

**Clause:** The desktop profile shall stub OCI bundles.

### FR-171: GOVANL-REQ-73 ← GOVANL-CAP-14

PRD line `E14-L05`. Django, JupyterHub, Airflow 3 and Superset shall each migrate an empty SQLite file and pass a smoke scenario, and each limit that research Q9 records shall be stated in the developer guide.

**Clause:** Django, JupyterHub, Airflow 3 and Superset shall each migrate an empty SQLite file and pass a smoke scenario.

### FR-172: GOVANL-REQ-74 ← GOVANL-CAP-14

PRD line `E14-L05`. Django, JupyterHub, Airflow 3 and Superset shall each migrate an empty SQLite file and pass a smoke scenario, and each limit that research Q9 records shall be stated in the developer guide.

**Clause:** The developer guide shall state each SQLite limit that research Q9 records.

### FR-173: GOVANL-REQ-75 ← GOVANL-CAP-14

PRD line `E14-L06`. A developer shall sign in by dummy sign-in (option A), or, WHEN `enable_portal_local_oidc_provider` is on, through the portal as an OIDC provider to the hub, Airflow and Superset (option B).

**Clause:** A developer shall sign in by dummy sign-in, or through the portal as a local OIDC provider when enable_portal_local_oidc_provider is on.

### FR-174: GOVANL-REQ-76 ← GOVANL-CAP-14

PRD line `E14-L07`. WHEN a DAG is triggered by the airflow CLI or by the AutoSys proxy pointed at local Airflow, it shall run on LocalExecutor from a LocalDagBundle and write one lineage event per task to a local folder.

**Clause:** WHEN a DAG is triggered by the airflow CLI or the AutoSys proxy on local Airflow, it shall run on LocalExecutor from a LocalDagBundle.

### FR-175: GOVANL-REQ-77 ← GOVANL-CAP-14

PRD line `E14-L08`. The acceptance suites shall run against a `local` target that deselects every `@estate_only` scenario and lists what it deselected, and the profile shall hold NFR-13.

**Clause:** The acceptance suites shall run against a local target that deselects every estate_only scenario and lists what it deselected.

### FR-176: GOVANL-REQ-78 ← GOVANL-CAP-14

PRD line `E14-L08`. The acceptance suites shall run against a `local` target that deselects every `@estate_only` scenario and lists what it deselected, and the profile shall hold NFR-13.

**Clause:** The desktop profile shall hold NFR-13.

### FR-177: GOVANL-REQ-79 ← GOVANL-CAP-14

PRD line `E14-L09`. A developer guide shall take a new developer from a fresh clone to a passing `pixi run dev-test` and say why Windows runs through WSL2.

**Clause:** A developer guide shall take a new developer from a fresh clone to passing pixi run dev-test and say why Windows uses WSL2.

### FR-178: GOVANL-REQ-80 ← GOVANL-CAP-6

PRD line `E06-L06`. IF a state-changing portal request lacks a CSRF token, THEN the portal shall refuse it.

**Clause:** IF a state-changing portal request lacks a CSRF token, THEN the portal shall refuse it.

### FR-179: GOVANL-REQ-81 ← GOVANL-CAP-6

PRD line `E06-L07`. The portal CSRF test shall fail when a state-changing request omits the token.

**Clause:** The portal CSRF test shall fail when a state-changing request omits the token.

### FR-180: GOVANL-REQ-82 ← GOVANL-CAP-6

PRD line `E06-L08`. A signed-in portal session shall expire after 12 hours.

**Clause:** A signed-in portal session shall expire after 12 hours.

### FR-181: GOVANL-REQ-83 ← GOVANL-CAP-1

PRD line `E01-L08`. `make verify` shall run a dependency licence rule, a vulnerability scan and a static scan.

**Clause:** make verify shall run a dependency licence rule, a vulnerability scan and a static scan.

### FR-182: GOVANL-REQ-84 ← GOVANL-CAP-2

PRD line `E02-L10`. WHEN release v1 is gated, the operator shall run the acceptance suite on the deployed estate and walk each journey by hand once.

**Clause:** WHEN release v1 is gated, the operator shall run the acceptance suite on the deployed estate and walk each journey by hand once.

### FR-183: GOVANL-REQ-85 ← GOVANL-CAP-2

PRD line `E02-L11`. The rehearsal shall include an NFR-9 disaster-recovery rehearsal.

**Clause:** The rehearsal shall include an NFR-9 disaster-recovery rehearsal.

### FR-184: GOVANL-REQ-86 ← GOVANL-CAP-2

PRD line `E02-L12`. WHEN the NFR-9 rehearsal cannot run, the rehearsal record shall say why it waits.

**Clause:** WHEN the NFR-9 rehearsal cannot run, the rehearsal record shall say why it waits.

### FR-185: GOVANL-REQ-87 ← GOVANL-CAP-2

PRD line `E11-L04`. The publication Story shall prepare tag `pyforge-governed-analytics-2026.12.28`, image promotion and the `oc apply -k` runbook. Publishing stays the operator's act.

**Clause:** The publication Story shall prepare tag pyforge-governed-analytics-2026.12.28, image promotion and the oc apply -k runbook.

### FR-186: GOVANL-REQ-88 ← GOVANL-CAP-1

PRD line `E01-L09`. The product shall name GitHub private vulnerability reporting on `rxm7706/local-recipes` as its security report address.

**Clause:** The product shall name GitHub private vulnerability reporting on rxm7706/local-recipes as its security report address.

**FR space:** FR-99 to FR-186 registered. FR-187 is the next free id. These ids start after STEWRD FR-98 so the steward initiative ticket holds each FR once.

## Alternatives considered

| Alternative | Why not now |
|---|---|
| Upstream Helm charts (Nebari, vendor packs) | Privileges, public images, chart sprawl (ADR-01) |
| Red Hat OpenShift AI | Operator and cluster-scoped install; separate cadence |
| Dagster | Valid; Airflow chosen for `kedro-airflow` and the providers on conda-forge (BRD § 2.2) |
| OCP CronJobs only | No DAG semantics or lineage (BRD § 2.2) |
| Marquez | Dormant upstream (last release 2024) |
| Keycloak by default | A stateful IdP the estate does not need (ADR-02) |
| TypeScript playwright-bdd | Better runner features; a second toolchain (party-mode takeaway 1) |
| Docker Compose, kind or MicroShift for the desktop | A container runtime is not pixi-installable; the operator asked for pixi/conda tooling only (steer 5) |
| honcho (Procfile) instead of process-compose | No readiness probes or ordered start; process-compose has both (research Q9) |
| JupyterHub 6.3 as the local OIDC provider | Valid (research Q2); the portal is the product's front door and holds the groups, so it is the provider in option B (pyforge-governed-analytics:AD-28) |

## Deferred decisions and risks

### Decisions someone must take

- **Operator:** two namespaces or one (answered 2026-12-28: two namespaces, single-namespace overlay as fallback); test identities from IAM (answered 2026-12-28: one user per role group and one client-credentials client, CI secrets only); privileged containers on CI runners (answered 2026-12-28: no; admission in a client test namespace on a real cluster);
  the CalVer tag form (answered 2026-12-28: unpadded `YYYY.M.D`, tag `pyforge-governed-analytics-2026.12.28`); Superset in Phase 1 (BRD OQ-05); feedstock bumps where conda-forge lags (held 2026-12-28; v1 builds from the local recipes of PR #61).
- **Operator (steer 5 follow-ups):** option B stays available behind `enable_portal_local_oidc_provider`, default FALSE; option A dummy sign-in is the default; WSL2 is the only Windows path (answered 2026-12-28); whether a
  macOS CI runner is available for the desktop job.
- **IAM:** device grant and flat `groups` (BRD OQ-02).
- **Storage:** RWX storage class (BRD OQ-03); if absent, nebi bundles go by zot pull.
- **Packaging:** nebi `linux-64` on conda-forge (BRD OQ-04): answered yes by the companion recipes PR [#61](https://github.com/rxm7706/local-recipes/pull/61); no local-src recipe.
  Superset's source is the local recipe `superset` 6.1.0 that PR #61 builds (pyforge-governed-analytics:AD-8); the hybrid lock stays the fallback if that recipe is withdrawn.

### Risks to the whole

| Risk | Likelihood | Impact | Response |
|---|---|---|---|
| Critical CVE with no fixed feedstock | high | high | local recipe at pinned version (operator ruling); OKR-6 |
| nebi alpha regressions | medium | medium | catalogue only; static images work without it |
| jhub-apps creator-permission apps | medium | high | public toggle off; share by group; review in threat model |
| IdP lacks device grant or flat groups | medium | medium | claim mapping; Keycloak overlay |
| CI cannot start a privileged container | answered 2026-12-28 | high | admission tier in a client test namespace on a real cluster; CI starts no privileged container |
| Superset regressions in 6.1 | medium | medium | pin 6.1.0; journey UJ-5 in both auth paths |
| The desktop goes green where the estate goes red | medium | high | `@estate_only` scenarios never run locally; the same features run on `deployed` (G5); INV-13 |
| SQLite locks under parallel tests | medium | low | `local` target runs without xdist; Airflow `parallelism` 2 |
| A desktop setting reaches the estate | low | high | E14-L02 (GOVANL-REQ-69) refusal; the overlay check rejects desktop keys (pyforge-governed-analytics:AD-26) |

## Assumptions

- [ASSUMPTION] Pilot capacity is 50 concurrent notebook users and 200 DAG runs a day.
- [ASSUMPTION] The existing Django backend accepts plugin packages and django-waffle.
- [ASSUMPTION] OKR bands are the PM's estimates until the first deploy measures a baseline.
- [ASSUMPTION] A developer computer has 16 GB of memory; the desktop profile's ceiling is 8 GB (NFR-13).

## Amendments

- 2026-12-28, operator steer 5 (desktop/local developer profile for Waves 1–2): persona Desi; Objective 4 with OKR-8 and OKR-9; INV-13;
  the desktop substitution map; a tenancy row; the flag `enable_portal_local_oidc_provider`; NFR-13 and NFR-14; UJ-12; GOVANL-CAP-14
  and `E14`; three alternatives, a decision and three risks. Research: § 9 of the recon.
- 2026-12-28, companion recipes PR [#61](https://github.com/rxm7706/local-recipes/pull/61): 40 of the 48 packages consume conda-forge, three take local higher-pin recipes and five
  new local recipes; BRD corrections (nebi publishes `linux-64`; django-waffle and nebari-frames have feedstocks; the PyPI `skillsctl` is
  another project; CVE-2026-49298 is airflow-core; pyarrow comes from pyarrow-feedstock; Superset needs its own image lock). The
  packaging decision above is answered; requirements, OKRs and epics are unchanged.
- 2026-12-28, independent review of PR #62 and the operator's decisions of that day: INV-10 names the desktop dummy / portal-oidc modes;
  NFR-1 names CSRF, its test and the 12-hour session; NFR-9 names Story 227.6; GOVANL-REQ-9 names five targets; GOVANL-REQ-61 names the
  local recipe; GOVANL-REQ-80 to GOVANL-REQ-88 and FR-178 to FR-186 register CSRF, session lifetime, scans, rehearsal, publication and
  the security report address.

## Currency reconciliation — 2026-12-28 (Wave 2 ID regeneration)

*Chain-currency cascade (spec → PRD): the steward initiative minted GOVANL-REQ-1 to GOVANL-REQ-79 on 2026-12-28 from the 69 epic-map lines, Wave 2 hand-off: "refresh from main, regenerate ticket IDs, clear conflicts, and revisit the PRD, architecture, and stories." Ten PRD lines that held two `shall` clauses each minted two REQ ids. FR-99 to FR-177 are registered above; each FR keeps the PRD line's detail and names its GOVANL-REQ id. Epic and Story covers now cite those REQ ids. GOVANL-CAP-1 to GOVANL-CAP-14 and Epics 226 to 239 are unchanged. Locked ADRs, the desktop profile, the companion recipes PR #61 inventory facts and the Feature Flag Pre-Build Gates stay. `updated:` stays 2026-12-28.*

*Chain-currency cascade (spec → PRD), 2026-12-28 review fixes: GOVANL-REQ-9 and GOVANL-REQ-61 restated; GOVANL-REQ-80 to GOVANL-REQ-88 minted; FR-178 to FR-186 registered. Epics 226, 227, 231 and 236 gain Stories 226.6, 227.6 and 236.2, each `refined: false` until the operator approves its wording.*

*Approval, 2026-12-28: the operator approved all 40 v1 Stories at commit `f70651f5b`. Those Stories now read `refined: true`. Wave 3 Stories 237.1 and 238.1 stay unapproved outlines. No requirement line moves.*

*Chain-currency cascade (spec → PRD), 2026-12-28 remaining asks: GOVANL-REQ-12 restated so every rendered manifest is admitted under restricted-v2 in a client test namespace on a real cluster. CI starts no privileged container. Scenario count stays 155. `updated:` stays 2026-12-28.*

**Content changed:** FR register; epic-map citations; GOVANL-REQ-12; this section.
