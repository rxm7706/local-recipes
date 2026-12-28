---
title: "Architecture spine: pyforge-governed-analytics"
template: architecture-spine
version: 1.1.1
status: draft
created: "2026-12-28"
updated: "2026-12-28"
release: "2026.12.28.0"
produced_by: "bmad-agent-architect (Winston) via bmad-facilitate, headless"
companions:
  - package-inventory.md
  - threat-model.md
sources:
  - docs/dreams/pyforge-governed-analytics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/research/seed-brd-nebari-ocp-path-a-zero-helm.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/research/research-governed-analytics-stack/research-governed-analytics-stack.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ideation/advanced-elicitation-locked-defaults/advanced-elicitation-locked-defaults.md
---

# Architecture spine: pyforge-governed-analytics

The spine fixes what every Story must hold. pyforge-governed-analytics:AD-1 to pyforge-governed-analytics:AD-11 are the BRD's ADR-01 to ADR-11, keeping their ids and accepted as the operator
locked them (Dream, rulings 1–9); pyforge-governed-analytics:AD-12 onward are the architect's additions. Each decision is cited as `pyforge-governed-analytics:AD-n`
(alias `ADR-nn`). Each carries a **Scope** tag: `core` holds in every estate; `overlay-default` is this estate's default that another
overlay may replace (elicitation revision 6).

**Operator rulings → decisions.**

| Operator default | Settles | Decision |
|---|---|---|
| OQ-01 generic OIDC, Keycloak optional overlay | BRD ADR-02 | pyforge-governed-analytics:AD-2 |
| OQ-02 RFC 8628 + flat `groups`, `OIDC_GROUPS_CLAIM` | BRD OQ-02 | pyforge-governed-analytics:AD-2 |
| OQ-03 zero-Helm (`Containerfile.pixi-ubi9` + `oc apply -k`) | BRD ADR-01 | pyforge-governed-analytics:AD-1, pyforge-governed-analytics:AD-7 |
| OQ-04 two namespaces, single-NS fallback, `workload-runner` + NetworkPolicy | BRD ADR-04, OQ-01 | pyforge-governed-analytics:AD-4 |
| OQ-05 AutoSys → Airflow 3, two-tier, optional proxy | BRD ADR-03, ADR-10, OQ-06 | pyforge-governed-analytics:AD-3, pyforge-governed-analytics:AD-10, pyforge-governed-analytics:AD-18 |
| OQ-06 GHE + jupyterlab-git/nbdime/nbstripout; optional pg-git-remote | BRD ADR-11, OQ-07 | pyforge-governed-analytics:AD-11 |
| OQ-07 Assets + S3 OpenLineage; optional bounded receiver; no Marquez in Wave 2 | BRD ADR-06 | pyforge-governed-analytics:AD-6, pyforge-governed-analytics:AD-19 |
| OQ-08 skillsctl first, nebari-frames in Wave 3A | — | pyforge-governed-analytics:AD-12 |
| OQ-09 Superset 6.1 from the local recipe, hybrid lock as fallback | BRD ADR-08, OQ-05 | pyforge-governed-analytics:AD-8 |
| Steer 5: desktop/local developer profile, Waves 1–2 | — | pyforge-governed-analytics:AD-25, pyforge-governed-analytics:AD-26, pyforge-governed-analytics:AD-27, pyforge-governed-analytics:AD-28; pyforge-governed-analytics:AD-14 gains `local` |

## Context and inherited invariants

PRD INV-1 to INV-13 hold everywhere. Repo constraints inherited: the product lives in `src/domains/pyforge-governed-analytics/`
(Dream, Constraints), imports nothing of `pyforge.*`, and its recipes land through the companion recipes PR (operator steer 4).

**Target tree** (BRD § 5.2, kept; the product root is `src/domains/pyforge-governed-analytics/`):

```text
src/domains/pyforge-governed-analytics/
├── UPSTREAM.lock.yaml          # vendored upstreams by commit (pyforge-governed-analytics:AD-23)
├── Makefile                    # one target per wave image; verify; deploy (E01)
├── Containerfile.pixi-ubi9     # the one image recipe (pyforge-governed-analytics:AD-7)
├── images/<image>/pixi.toml    # one lock per image; floors in images/floors.toml (pyforge-governed-analytics:AD-17)
├── src/                        # tier 1: vendored upstream, pristine (nebi, skillsctl, jhub-apps, jupyterlab-jhub-apps,
│                               #   nebari-jupyterhub-theme, nebari-frames, provenance-collector)
├── packages/                   # tier 2: our plugins (platform-portal, platform-inventory, platform-pg-git-remote,
│                               #   platform-autosys-proxy, platform-lineage-receiver)
├── extensions/                 # tier 2b: sidecars and webhooks
├── patches/                    # tier 3: declarative rattler-build patches
├── deploy/
│   ├── base/                   # core manifests, no estate value
│   ├── components/             # optional pieces: keycloak, single-namespace, pg-git-remote, autosys-proxy, lineage-receiver
│   ├── overlays/
│   │   ├── reference/          # a fake second estate, rendered in CI (OKR-7)
│   │   └── estate/             # this estate only (INV-6)
│   └── desktop/                # the third profile (pyforge-governed-analytics:AD-25): process-compose.yaml, Caddyfile, desktop.env, seed/, no manifest
├── pixi.toml                   # product manifest: test env, and one desktop env per service (pyforge-governed-analytics:AD-27); tasks dev-init/up/test/reset
├── packages/platform-settings/ # the one settings reader every service config imports (pyforge-governed-analytics:AD-26)
├── overlay.schema.json         # required overlay keys (pyforge-governed-analytics:AD-16)
└── tests/                      # unit, contract, acceptance (features/, steps/, pages/), admission (pyforge-governed-analytics:AD-13, pyforge-governed-analytics:AD-14)
```

The planning repo's `recipes/` tree is the companion recipes PR's; this product's `recipes/` references point there.

## Coupling radar

| Seam | Coupled to | Strength | Guard |
|---|---|---|---|
| IdP claims | every UI | high | `OIDC_GROUPS_CLAIM`; contract test on a sample token (E02) |
| Managed PostgreSQL | 5–7 workloads | high | one DB and role each; TLS verify-full |
| S3 | channel, zot, hub, Airflow, lineage | high | prefix per consumer; keys per prefix |
| JFrog remotes | every build | high | mirrors only in overlay; offline build test |
| AutoSys | Airflow API | medium | native HTTP job contract; optional proxy |
| Upstream release cadence | 7 vendored repos | medium | `UPSTREAM.lock.yaml`; sync script; floors table |
| Existing Django | portal plugins | medium | plugin packages + flags; no core edit |
| Profile settings | every service config | high | one reader (`platform-settings`, pyforge-governed-analytics:AD-26); refusal outside `desktop` |

## Design paradigm

Composition of upstream services, each in its own image built from a lock, wired by Kustomize. Our code is plugins at the seams
(Django apps, JupyterHub hooks, Airflow config), never forks. Every behaviour a user sees has a scenario written first (pyforge-governed-analytics:AD-13).

## AI boundaries

skillsctl and nebari-frames serve skills and MCP to agents; neither may hold credentials to other services, and frames' MCP tools are
read-only in v1. No model runs inside the platform in v1.

## Invariants and decisions

### pyforge-governed-analytics:AD-1 — Zero-Helm plain manifests (ADR-01) [ADOPTED]

**Scope** core. **Binds** INV-2, E01, E02. **Prevents** chart sprawl and a 2^N test matrix.
**Rule.** Deploy with `oc apply -k deploy/overlays/<estate>`; no Helm chart, no parallel Helm branch. **Why.** BRD mandate 3.
**Test.** Tree scan for `Chart.yaml` and `helm`; E02-L04 (GOVANL-REQ-12) renders every overlay.

### pyforge-governed-analytics:AD-2 — Generic corporate OIDC; Keycloak only as a component (ADR-02) [ADOPTED]

**Scope** core (generic OIDC), overlay-default (claim name, Keycloak). **Binds** INV-10, E04, E05, E06, E08, E09, E11.
**Prevents** a stateful in-cluster IdP by default.
**Rule.** Every app speaks OIDC discovery with PKCE; CLIs use the RFC 8628 device grant; groups come from a flat claim named by
`OIDC_GROUPS_CLAIM`; IF the IdP lacks the device grant or flat groups, THEN the overlay adds `components/keycloak` as a broker; IF
it lacks the device grant only, the pre-apply check names that component (E05-L02 (GOVANL-REQ-29)). Email is never identity without `email_verified`
(research Q3). **Test.** Contract test on discovery and a sample token; UJ-1, UJ-7.

### pyforge-governed-analytics:AD-3 — Airflow 3 with KubernetesExecutor (ADR-03) [ADOPTED]

**Scope** core. **Binds** E09. **Prevents** a Celery broker and a long-lived worker fleet.
**Rule.** API server, scheduler, dag-processor and triggerer in `platform-core`; task pods in `platform-compute` as `workload-runner`;
floors per pyforge-governed-analytics:AD-17. **Test.** E09-L01 (GOVANL-REQ-49).

### pyforge-governed-analytics:AD-4 — Two namespaces, single-namespace fallback (ADR-04) [ADOPTED]

**Scope** core (both modes), overlay-default (two). **Binds** INV-1, INV-5, E02, E08, E09.
**Prevents** user code beside platform secrets.
**Rule.** `platform-core` holds services and their secrets; `platform-compute` holds notebook and task pods only. Hub and scheduler hold
a namespaced Role in `platform-compute` limited to pods, pods/log, configmaps they create and events — no `secrets` list (BRD § 4.3).
`workload-runner` has `automountServiceAccountToken: false` and no RoleBinding. Default-deny NetworkPolicy in both namespaces; compute
egress only to the hub, CHP, S3, PostgreSQL where named, the JFrog remotes and DNS. `components/single-namespace` renders the same
account and policies in one namespace with pod-label selectors. **Test.** Admission tier; a pod that tries the API and an
unlisted egress (E02-L09 (GOVANL-REQ-18), E08-L03 (GOVANL-REQ-43)).

### pyforge-governed-analytics:AD-5 — JFrog for remotes, S3 for the local channel, zot only for bundles (ADR-05) [ADOPTED]

**Scope** core (roles), overlay-default (JFrog, StorageGRID). **Binds** INV-3, E01, E03.
**Rule.** Conda, PyPI, npm and Go come from JFrog remotes (Go through a virtual repo); the local channel is indexed with
`rattler-index s3 --endpoint-url` into an S3 prefix (or a JFrog local conda repo); zot serves only nebi's OCI bundles, ClusterIP only.
zot is pinned at 2.1.24 and held below the next major until its storage migration is planned (research Q6). **Test.** E01-L02/L03 (GOVANL-REQ-2, GOVANL-REQ-3),
E03-L01..L04 (GOVANL-REQ-19, GOVANL-REQ-20, GOVANL-REQ-21, GOVANL-REQ-22).

### pyforge-governed-analytics:AD-6 — Assets and an S3 lineage sink; no lineage UI in Django (ADR-06) [ADOPTED]

**Scope** core. **Binds** E09. **Prevents** a home-grown graph UI and a dormant dependency (Marquez).
**Rule.** Airflow Assets show dataset dependencies; OpenLineage events go to S3 (pyforge-governed-analytics:AD-19); the optional receiver stores JSONB with 90-day
partition drop behind `enable_openlineage_receiver`; `ilum-cloud/marquez` is a Wave 3 option only. **Test.** E09-L04 (GOVANL-REQ-53), E09-L05 (GOVANL-REQ-54).

### pyforge-governed-analytics:AD-7 — rattler-build → local channel → pixi lock; one Containerfile (ADR-07) [ADOPTED]

**Scope** core. **Binds** INV-3, INV-9, E01.
**Rule.** Packages build with `rattler-build` from CEP-13 recipes into the local channel; each image has a `pixi.toml` and `pixi.lock`;
every image builds from `Containerfile.pixi-ubi9`: a builder stage installs the lock with `pixi install --frozen`, writes
`/etc/pkg-manifest.json` from `pixi list --json` plus the lock hash; the runtime stage is UBI9-minimal with the environment copied,
`chgrp -R 0` and `chmod -R g=u` on writable paths, no `USER` number but `1001` as a default that OCP overrides. Not `pixi-build`
(preview). **Test.** E01-L04 (GOVANL-REQ-4), E01-L05 (GOVANL-REQ-5).

### pyforge-governed-analytics:AD-8 — Superset 6.1 from the local recipe, hybrid lock as fallback (ADR-08) [ADOPTED]

**Scope** core. **Binds** E11.
**Rule.** The Superset image installs from the local recipe `superset` 6.1.0 (companion recipes PR #61), with `apache-superset-core` and
`wtforms-json`; compiled dependencies (pyarrow, pillow, cryptography, psycopg2, gevent) stay from conda-forge. IF that recipe is
withdrawn, THEN the hybrid lock is the fallback: compiled dependencies from conda-forge and `apache-superset==6.1.0` under
`[pypi-dependencies]` through the JFrog PyPI remote. Wave 0 does not wait for a conda-forge Superset. Floor ≥ 6.0.0 for the 2026 CVEs;
6.1.0 for OAuth2 PKCE (research Q7). The image keeps its own lock: Superset 6.1 caps `redis-py <6`, `cryptography <47`, `pyarrow <19`
and `pillow <13`, which the other images exceed. **Amended 2026-12-28** (operator: "Superset 236.1 installs from the `superset` 6.1.0
recipe of PR #61, hybrid lock kept as fallback"). **Test.** E11-L01 (GOVANL-REQ-61).

### pyforge-governed-analytics:AD-9 — Split configurable-http-proxy (ADR-09) [ADOPTED]

**Scope** core. **Binds** E08, NFR-2.
**Rule.** CHP runs as its own Deployment from the hub image; hub sets `should_start=False`, `api_url` to the CHP API service, a shared
`CONFIGPROXY_AUTH_TOKEN` from a Secret, and `cleanup_servers=False`. **Test.** E08-L02 (GOVANL-REQ-42) (chaos).

### pyforge-governed-analytics:AD-10 — AutoSys is the clock, Airflow runs DAGs (ADR-10) [ADOPTED]

**Scope** core (two-tier rule), overlay-default (AutoSys). **Binds** E09, E10.
**Rule.** Every DAG declares `schedule=None`; the bundle lint refuses any other schedule. AutoSys starts runs (pyforge-governed-analytics:AD-18); the core exposes
the same trigger for any scheduler. **Test.** E09-L03 (GOVANL-REQ-51, GOVANL-REQ-52).

### pyforge-governed-analytics:AD-11 — Notebook git: GHE first, PostgreSQL remote optional (ADR-11) [ADOPTED]

**Scope** core (tools), overlay-default (GHE). **Binds** E07, E08.
**Rule.** Every user image carries jupyterlab-git, nbdime and nbstripout, with nbstripout installed as a git filter in the image's
system git config. The PostgreSQL remote (`dulwich` smart HTTP on plain tables, no extension) is a component behind
`enable_pg_git_remote`. **Test.** E08-L06 (GOVANL-REQ-46, GOVANL-REQ-47); E07-L01..L03 (GOVANL-REQ-37, GOVANL-REQ-38, GOVANL-REQ-39, GOVANL-REQ-40).

### pyforge-governed-analytics:AD-12 — skillsctl first, nebari-frames in Wave 3A [ADOPTED]

**Scope** core. **Binds** E05, E12. **Rule.** skillsctl ships in Wave 1C (BRD 1D) with SQLite on a 1Gi RWO PVC; frames follows in
Wave 3A reading skillsctl, read-only MCP tools. **Test.** E05-L01 (GOVANL-REQ-28); E12-L01 (GOVANL-REQ-64).

### pyforge-governed-analytics:AD-13 — One Python acceptance stack: pytest, pytest-bdd, pytest-playwright [ADOPTED]

**Scope** core. **Binds** INV-12, E02, every Story.
**Prevents** two toolchains, and acceptance criteria that no test runs.
**Rule.** Gherkin `.feature` files are the acceptance criteria; steps in Python with pytest-bdd; browsers through pytest-playwright
(Chromium in CI; Firefox in the nightly). Retries by `pytest-rerunfailures` with a flake report; parallel by `pytest-xdist`;
accessibility by `axe-playwright-python`; API checks by `httpx`; load by k6 scripts kept beside the features. Tags on every scenario:
`@story_<epic>_<n>`, `@P0..@P3`, one level (`@unit @integration @contract @e2e @perf @security @a11y @chaos @admission`), and
`@flag_on`/`@flag_off` for a flagged path. No screenshot diffing in v1. **Why.** Party-mode takeaway 1; research Q8 (the Python port
lacks the Node runner's retries and sharding, covered by plugins). **Alternative.** TypeScript playwright-bdd, kept for a later ADR if
visual diffs become required. **Test.** E02-L01 (GOVANL-REQ-9), E02-L02 (GOVANL-REQ-10).

### pyforge-governed-analytics:AD-14 — Five test targets, one suite [ADOPTED]

**Scope** core. **Binds** E02, NFR-11.
**Rule.** The suite has five `--target` names: `ci`, `microshift`, `deployed-test`, `deployed` and `local`. `--target ci`: unit,
contract, render and Keycloak-backed integration on a plain runner (kind for API-level checks). `--target microshift`: cluster-level
scenarios and every rendered manifest applied in a client test namespace on a real cluster, which enforces real SCCs; CI starts no
privileged container and does not start MicroShift. `--target deployed-test`: the estate's test namespace, for G5
admission and mutating runs. `--target deployed`: the same features against the estate after `make deploy`, read-only scenarios by
default and `@mutating` only with `--allow-mutation`. CRC is not used in CI. `--target local` (steer 5, pyforge-governed-analytics:AD-25):
the same features against the desktop profile on `localhost`, deselecting `@estate_only`, `@admission`, `@chaos` and `@deployed_only`
and listing what it deselected; it is the developer's inner loop and never a release gate. **Amended 2026-12-28** (GA-04): the title
and GOVANL-REQ-9 name the same five targets. **Amended 2026-12-28** (Ask 5): no privileged container in CI; admission runs in a client
test namespace on a real cluster. **Test.** E02-L01 (GOVANL-REQ-9), E02-L04 (GOVANL-REQ-12), E14-L08 (GOVANL-REQ-77, GOVANL-REQ-78).

### pyforge-governed-analytics:AD-15 — Test identities [ADOPTED]

**Scope** core (CI), overlay-default (deployed). **Binds** E02.
**Rule.** CI runs a Keycloak realm (device grant enabled; users `ga-ds`, `ga-de`, `ga-bi`, `ga-ops`, `ga-none` in groups of the same
names; a client-credentials client `ga-scheduler`); helpers `login_browser(user)`, `device_login(user)`, `client_token(client)`. For the
deployed target, IAM issues test users, one per role group, and one client-credentials client; their secrets are CI secrets only, never
the tree and never committed. Until IAM issues them, `deployed` scenarios stay unrun while `ci`, `microshift` and `local` run. mock-oauth2-server is not used: it lacks the device grant (research Q8). **Amended 2026-12-28** (Ask 6). **Test.** E02-L03 (GOVANL-REQ-11).

### pyforge-governed-analytics:AD-16 — Overlay contract and boundary check [ADOPTED]

**Scope** core. **Binds** INV-6, OKR-7, E02.
**Rule.** `overlay.schema.json` lists every key an overlay must set (domain, IdP issuer, groups claim, group names, DB hosts, S3 endpoint
and buckets, Redis URL, JFrog URLs, CA bundle, quotas, contacts). `make verify` validates the overlay, then scans everything outside
`deploy/overlays/estate/` for this estate's hosts, ids and names (a deny list in the overlay itself), failing with file and line.
`deploy/overlays/reference/` is a fake estate rendered and admitted in CI. **Test.** E02-L06..L08 (GOVANL-REQ-14, GOVANL-REQ-15, GOVANL-REQ-16, GOVANL-REQ-17).

### pyforge-governed-analytics:AD-17 — Version floors in one table [ADOPTED]

**Scope** core. **Binds** NFR-5, OKR-6, E01.
**Rule.** `images/floors.toml` holds every security floor; each image's `pixi.toml` must satisfy it and `make verify` checks the locks
against it. Floors at 2026-12-28 (research Q2, Q3, Q7): `apache-airflow >=3.4.1,<4`; `apache-airflow-providers-cncf-kubernetes
>=11.0.0` (CVE-2026-120353, CVSS 9.8; the BRD's `>=10.17.0` is inside the affected range and is superseded; the BRD's CVE-2026-49298
is airflow-core, fixed in core 3.2.2, and the provider fix behind its floor is CVE-2026-27173);
`apache-airflow-providers-fab >=3.11.2` upgraded with core (kept as a precaution: OSV confirms none of the BRD's December 2026 CVEs);
`apache-airflow-providers-amazon >=9.34.0` (CVE-2026-42526, CVE-2026-68872; 9.43.0 pinned); `process-compose >=1.120.0` on the desktop
(CVE-2026-77339); `apache-airflow-providers-standard >=1.22.0`;
`apache-airflow-providers-common-sql >=3.0.0`; `apache-airflow-providers-openlineage >=2.21.2`; `jupyterhub >=6.3,<7`;
`oauthenticator >=17.4.0` (CVE-2026-33175; 17.6 pinned); `apache-superset >=6.0.0` (6.1.0 pinned); `oauth2-proxy >=7.15`;
`zot ==2.1.24`; `jhsingle-native-proxy >=0.8.2` (jhub-apps 2026.11.1). **Test.** Lock audit in `make verify`.

### pyforge-governed-analytics:AD-18 — Airflow auth and the AutoSys trigger [ADOPTED]

**Scope** core (auth), overlay-default (AutoSys option). **Binds** E09, E10.
**Rule.** Browsers: oauth2-proxy on the route (groups) plus FAB `AUTH_OAUTH` against the IdP inside; SimpleAuthManager never outside
dev. Airflow runs with `--proxy-headers` and `FORWARDED_ALLOW_IPS` set to the router range; CSP keeps `frame-ancestors 'self'`.
Machines: the AutoSys HTTP job (`job_type: HTTP`, `compatibility: 12`) gets a client-credentials JWT and posts
`/api/v2/dags/{id}/dagRuns` through a second route whose oauth2-proxy uses `--skip-jwt-bearer-tokens`; Airflow 3.4.1's Dag-bundle read
permission is granted to the scheduler role. A second AutoSys job polls `GET /api/v2/dags/{id}/dagRuns/{run_id}` and reads the state
with `success_criteria_json`. The optional proxy (E10) adds `Idempotency-Key` handling and one call for trigger-and-status. **Test.**
E09-L06 (GOVANL-REQ-55), E09-L07 (GOVANL-REQ-56); E10.

### pyforge-governed-analytics:AD-19 — One lineage object per event; archive DAG bundles [ADOPTED]

**Scope** core. **Binds** E09. **Refines** pyforge-governed-analytics:AD-3, pyforge-governed-analytics:AD-6.
**Rule.** OpenLineage uses the file transport to `s3://<bucket>/openlineage/` with `append: false`, so each event is its own object
(S3 has no append; research Q5). DAGs load from `S3ArchiveDagBundle` (a versioned archive CI publishes) rather than `S3DagBundle`
(no versioning; per-object staging on every task pod; research Q4); credentials in an Airflow Connection, never in bundle kwargs.
**Test.** E09-L02 (GOVANL-REQ-50), E09-L04 (GOVANL-REQ-53); lineage count equals task instances (NFR-8).

### pyforge-governed-analytics:AD-20 — nebi is a catalogue, not a runtime dependency [ADOPTED]

**Scope** core. **Binds** E04, E08. **Prevents** an alpha component on the spawn path.
**Rule.** Images build from locks without nebi; the spawner's static list works with nebi down; nebi environments appear only with
`ENABLE_NEBI_DYNAMIC_ENVS` ON. nebi 0.16 says alpha (research Q6). **Test.** E04-L05 (GOVANL-REQ-27) (chaos).

### pyforge-governed-analytics:AD-21 — Published apps run as their creator, shared by group only [ADOPTED]

**Scope** core (rule), overlay-default (public off). **Binds** E08.
**Rule.** jhub-apps apps run in `platform-compute` with the creator's identity and `workload-runner`; the estate overlay disables public
sharing; sharing lists groups only. **Test.** E08-L04 (GOVANL-REQ-44); threat model T-7.

### pyforge-governed-analytics:AD-22 — Local recipes at pinned versions where a feedstock lags [ADOPTED]

**Scope** core. **Binds** E01, OKR-6.
**Rule.** Every inventory package resolves from conda-forge when conda-forge carries the floor; otherwise from a local recipe at the
pinned version, delivered by the companion recipes PR; each feedstock bump that would retire a local recipe is an operator call, never
an automatic upstream PR (operator ruling; repo policy). PR #61 measured it: 40 of the 48 consume conda-forge; local higher-pin recipes
for django-waffle 6.0.0, providers-amazon 9.43.0 and superset 6.1.0; new local recipes for zot 2.1.24, skillsctl 0.3.2,
jupyterlab-jhub-apps, nebari-jupyterhub-theme and provenance-collector; supporting recipes sagemaker-studio 1.0.28,
apache-superset-core 0.1.0 and wtforms-json 0.3.5. **Test.** Lock audit names the channel of each floor package.

### pyforge-governed-analytics:AD-23 — Three tiers of source; upstream stays pristine [ADOPTED]

**Scope** core. **Binds** INV-8, E01.
**Rule.** Tier 1 `src/`: vendored upstream at the commit in `UPSTREAM.lock.yaml`, by `git subtree`, never edited. Tier 2 `packages/`
and `extensions/`: our plugins and sidecars, through upstream hooks and entry points. Tier 3 `patches/`: declarative patches that
rattler-build applies, each with an upstream issue link and a removal condition. The 4-gate rubric (BRD § 5.1) decides source vs conda.
**Test.** E01-L06 (GOVANL-REQ-6, GOVANL-REQ-7).

### pyforge-governed-analytics:AD-24 — The package manifest and its reader [ADOPTED]

**Scope** core. **Binds** INV-9, E06, E13.
**Rule.** `/etc/pkg-manifest.json` is `{"schema": 1, "image": …, "lock_sha256": …, "packages": [{"name", "version", "build", "channel"}]}`.
The portal inventory lists pods through a Role limited to `get`/`list` on pods in both namespaces; it never uses `pods/exec`. Each
image serves its manifest on its health port at `/pkg-manifest.json`, and the inventory fetches it there. **Test.** E06-L03..L05 (GOVANL-REQ-34, GOVANL-REQ-35, GOVANL-REQ-36).

### pyforge-governed-analytics:AD-25 — The desktop profile is a supported configuration [ADOPTED]

**Scope** core. **Binds** INV-13, E14, NFR-13, NFR-14.
**Rule.** The product has three profiles over one core: base (`deploy/base`), estate (`deploy/overlays/estate/`) and desktop
(`deploy/desktop/`). The desktop runs every Wave 1–2 service as a local process from pixi environments, with the substitutes of the
PRD's desktop substitution map, on Linux and macOS natively and on Windows inside WSL2 (JupyterHub and Airflow refuse native Windows,
research Q9). It is supported: a desktop break is a bug, and the `local` target runs on every PR that touches E14. It proves
**nothing** about: `restricted-v2` admission; the two-namespace split and NetworkPolicy; KubernetesExecutor and KubeSpawner; real
multi-user isolation (`SimpleLocalProcessSpawner` runs every server as one Unix user); S3 semantics; SQLite or PostgreSQL concurrency at
load. A scenario that checks one of these is tagged `@estate_only`, and a desktop run is never offered as evidence for it.
**Test.** E14-L01 (GOVANL-REQ-67, GOVANL-REQ-68), E14-L08 (GOVANL-REQ-77, GOVANL-REQ-78).

### pyforge-governed-analytics:AD-26 — Settings, not forks [ADOPTED]

**Scope** core. **Binds** INV-6, INV-11, INV-13, E14.
**Rule.** One package, `platform-settings`, reads the profile from the environment (django-environ 0.14, current on conda-forge, not
dj-database-url, which lags there at 1.3.0): `GA_PROFILE` (`base`, `estate`, `desktop`), `DATABASE_URL`, `CACHE_URL`, `STORAGE_URL` (an
fsspec URL, `s3://…` or `file://…`), `LINEAGE_TRANSPORT` (`s3`, `file`, `http`), `AUTH_MODE` (`oidc`, `dummy`, `portal-oidc`). The
Django settings, `jupyterhub_config.py`, Airflow's environment and `superset_config.py` read these keys and nothing else for their
backing services. IF `GA_PROFILE` is not `desktop` and a key selects SQLite, a local cache, a `file://` store, the file lineage transport
or `dummy`/`portal-oidc` sign-in, THEN the process exits non-zero naming the key; the overlay check rejects the same keys in an overlay.
The desktop's secrets are generated by `dev-init` into `.ga-dev/` (git-ignored), never defaulted in code. **Test.** E14-L01 (GOVANL-REQ-67, GOVANL-REQ-68), E14-L02 (GOVANL-REQ-69).

### pyforge-governed-analytics:AD-27 — The desktop process model [ADOPTED]

**Scope** core. **Binds** E14, NFR-13.
**Rule.** The product's `pixi.toml` carries one environment per service (`desktop-portal`, `desktop-hub`, `desktop-airflow`,
`desktop-superset`, `desktop-tools`), because Airflow's and Superset's pins on Flask and SQLAlchemy conflict. process-compose 1.124
starts them from `deploy/desktop/process-compose.yaml`, ordering migrations before servers with `depends_on`
(`process_completed_successfully`) and gating dependants on HTTP readiness probes (research Q9). Every process binds `127.0.0.1`.
JupyterHub uses `SimpleLocalProcessSpawner` and starts its bundled configurable-http-proxy (jhub-apps is tested with it); Airflow uses
LocalExecutor with `parallelism = 2` and a LocalDagBundle on `deploy/desktop/dags/` (Airflow 3 runs LocalExecutor on SQLite in WAL
mode); Superset runs synchronously with `FileSystemCache`; nebi uses SQLite and its in-memory queue and publishes bundles to a folder
(OCI stubbed). An optional Caddy front door serves `localhost:8000` (`/`, `/hub/`, `/airflow/`, `/superset/`); every service is also
reachable on its own port. Tasks: `dev-init` (create `.ga-dev/`, generate secrets, migrate each SQLite file, seed an admin and the test
identities), `dev-up [service…]`, `dev-test` (the `local` target), `dev-reset` (remove `.ga-dev/` after a prompt, or `--yes`).
pg-git-remote and the JSONB receiver stay FALSE; the optional `postgresql` process is pinned to the estate's major, never raised to clear
a solve. **Test.** E14-L03 to E14-L07 (GOVANL-REQ-70, GOVANL-REQ-71, GOVANL-REQ-72, GOVANL-REQ-73, GOVANL-REQ-74, GOVANL-REQ-75, GOVANL-REQ-76).

### pyforge-governed-analytics:AD-28 — Local sign-in [ADOPTED]

**Scope** core. **Binds** INV-10, E14.
**Rule.** Option A (default): JupyterHub's `DummyAuthenticator`, Airflow's `SimpleAuthManager`, Superset `AUTH_DB` and the portal's
existing login, each with the admin that `dev-init` seeds. Option B, behind `enable_portal_local_oidc_provider` (FALSE): the portal is
an OIDC provider through django-oauth-toolkit 3.4 (`OIDC_ENABLED`, a key generated by `dev-init`), and the hub, Airflow and Superset sign
in through the **same** OIDC client code the estate uses, pointed at `http://localhost:8000/o/`; groups come from the seeded test
identities (pyforge-governed-analytics:AD-15). JupyterHub 6.3's own OIDC provider was considered and not chosen: the portal holds the groups and is the front door.
pyforge-governed-analytics:AD-26 refuses both options outside `desktop`. **Test.** E14-L06 (GOVANL-REQ-75).

## Consistency conventions

- Names: images `ga-<service>`; routes `<service>.<domain>`; Secrets `ga-<service>-<purpose>`; labels
  `app.kubernetes.io/part-of: governed-analytics`.
- Every Deployment sets requests and limits, readiness and liveness, `seccompProfile: RuntimeDefault`, `allowPrivilegeEscalation:
  false`, `capabilities.drop: [ALL]`, `runAsNonRoot: true`, no `runAsUser`, no `fsGroup` (research Q1).
- Flags: django-waffle switches in `packages/*/flags.py`, one registry; env flags only for non-Django processes.
- Each AD is tagged `core` or `overlay-default`; an overlay may replace only the latter.

## Stack

| Layer | Choice | Version at 2026-12-28 |
|---|---|---|
| Runtime | OCP 4.x `restricted-v2` | estate |
| Images | UBI9-minimal + pixi | pixi 0.87 |
| Build | rattler-build, rattler-index | 0.82, 0.34.12 |
| Gateway | oauth2-proxy | 7.15.6 |
| Bundles | zot | 2.1.24 |
| Catalogue | nebi | 0.16 (alpha) |
| Skills | skillsctl | 0.3.1 |
| Portal | Django (existing), django-allauth, django-waffle | 65.23.4; 6.0.0 (local recipe) |
| Notebooks | JupyterHub, CHP, KubeSpawner, oauthenticator, JupyterLab | 6.3.0, 5.4.0, 7.2.1, 17.6.0, 4.7.0 |
| Apps | jhub-apps, jupyterlab-jhub-apps, theme | 2026.11.1, 0.3.1, 2024.7.1 |
| Pipelines | Airflow, providers (cncf-kubernetes, fab, openlineage, amazon, postgres) | 3.4.1; 12.1.0, 3.12.1, 2.21.2, 9.43.0, 7.1.2 |
| Dashboards | Superset (PyPI via JFrog) | 6.1.0 |
| Tests | pytest, pytest-bdd, pytest-playwright, axe-playwright-python, k6 | pytest-bdd 9.0 |
| Desktop (pyforge-governed-analytics:AD-27) | process-compose (≥1.120.0), Caddy (over nginx: conda-forge's nginx has no Windows build), rattler-index, django-environ, django-oauth-toolkit, moto with the local `moto-with-server` output and py-partiql-parser (opt), PostgreSQL (opt) | 1.124.0, 2.11.9, 0.34.12, 0.14.0, 3.4.2, 5.2.7 and 0.6.3, estate's major |

## Structural seed

Wave 0 creates the folder, the Makefile, the Containerfile, `images/floors.toml`, `overlay.schema.json`, `deploy/base` with the
security baseline, `deploy/overlays/reference`, and `tests/` with the harness; each later Story adds one image, its manifests, its
features and its steps.

## Contract index

| Contract | Where it stands |
|---|---|
| Overlay keys | `overlay.schema.json` (pyforge-governed-analytics:AD-16) |
| Package manifest, schema 1 | pyforge-governed-analytics:AD-24 |
| Version floors | `images/floors.toml` (pyforge-governed-analytics:AD-17) |
| Scenario tags | pyforge-governed-analytics:AD-13 |
| AutoSys trigger and status | pyforge-governed-analytics:AD-18; E10 proxy API in the test design |
| Selector contract | UX system, Component and state patterns |
| Runtime flags | PRD, Runtime flags |
| Upstream pins | `UPSTREAM.lock.yaml` (pyforge-governed-analytics:AD-23) |
| Profile settings | pyforge-governed-analytics:AD-26 (`platform-settings`) |
| Desktop processes and tasks | pyforge-governed-analytics:AD-27 (`deploy/desktop/process-compose.yaml`) |

## Capability map

| Epic | Images and packages | Decisions |
|---|---|---|
| E01 | Containerfile, floors, Makefile, sync scripts | pyforge-governed-analytics:AD-7, pyforge-governed-analytics:AD-17, pyforge-governed-analytics:AD-22, pyforge-governed-analytics:AD-23 |
| E02 | tests/, deploy/base, overlay schema | pyforge-governed-analytics:AD-1, pyforge-governed-analytics:AD-4, pyforge-governed-analytics:AD-13, pyforge-governed-analytics:AD-14, pyforge-governed-analytics:AD-15, pyforge-governed-analytics:AD-16 |
| E03 | `ga-channel-publisher` (CI job), `ga-zot` | pyforge-governed-analytics:AD-5 |
| E04 | `ga-oauth2-proxy`, `ga-nebi` | pyforge-governed-analytics:AD-2, pyforge-governed-analytics:AD-20 |
| E05 | `ga-skillsctl` | pyforge-governed-analytics:AD-2, pyforge-governed-analytics:AD-12 |
| E06 | `platform-portal`, `platform-inventory` | pyforge-governed-analytics:AD-2, pyforge-governed-analytics:AD-24 |
| E07 | `platform-pg-git-remote` | pyforge-governed-analytics:AD-11 |
| E08 | `ga-jupyterhub`, `ga-singleuser` | pyforge-governed-analytics:AD-2, pyforge-governed-analytics:AD-4, pyforge-governed-analytics:AD-9, pyforge-governed-analytics:AD-11, pyforge-governed-analytics:AD-20, pyforge-governed-analytics:AD-21 |
| E09 | `ga-airflow`, `platform-lineage-receiver` | pyforge-governed-analytics:AD-3, pyforge-governed-analytics:AD-6, pyforge-governed-analytics:AD-10, pyforge-governed-analytics:AD-18, pyforge-governed-analytics:AD-19 |
| E10 | `platform-autosys-proxy` | pyforge-governed-analytics:AD-10, pyforge-governed-analytics:AD-18 |
| E11 | `ga-superset` | pyforge-governed-analytics:AD-2, pyforge-governed-analytics:AD-8 |
| E12 | `ga-frames` | pyforge-governed-analytics:AD-12 |
| E13 | `ga-provenance-collector` | pyforge-governed-analytics:AD-4, pyforge-governed-analytics:AD-24 |
| E14 | `platform-settings`, `deploy/desktop/`, the desktop pixi environments | pyforge-governed-analytics:AD-14, pyforge-governed-analytics:AD-25, pyforge-governed-analytics:AD-26, pyforge-governed-analytics:AD-27, pyforge-governed-analytics:AD-28 |

## Where this and the BRD differ

| BRD | Here | Why |
|---|---|---|
| cncf-kubernetes `>=10.17.0` | `>=11.0.0` | CVE-2026-120353 covers 10.5.0 to <11.0.0 |
| zot 2.1.2 | 2.1.24 | latest of the line; next release migrates storage |
| CVE-2026-49298 behind the cncf-kubernetes floor | CVE-2026-27173 | 49298 is airflow-core (companion recipes PR #61) |
| nebi `local-src`; nebari-frames "None / Local-src"; django-waffle "no feedstock" | conda-forge; feedstock; feedstock bump | PR #61 read each feedstock |
| pyarrow from arrow-cpp-feedstock | pyarrow-feedstock | PR #61 |
| `S3DagBundle` | `S3ArchiveDagBundle` default | versioning; per-task staging cost |
| "S3 JSONL sink" | one object per event | S3 has no append |
| Wave letters 1A–1D | operator's letters | crosswalk in the PRD |
| ADR list | pyforge-governed-analytics:AD-1..11 = ADR-01..11, pyforge-governed-analytics:AD-12..24 added | architect additions |
| no developer profile | the desktop profile, pyforge-governed-analytics:AD-25 to pyforge-governed-analytics:AD-28 | operator steer 5 |

## Deferred

TypeScript visual-diff suite; Marquez (Wave 3 option); GPU profiles; multi-cluster; Dagster as an alternative orchestrator.

## Open questions

- Answered 2026-12-28 (Ask 5): CI runners start no privileged container; restricted-v2 admission runs in a client test namespace on a real cluster (pyforge-governed-analytics:AD-14).
- Does the estate's StorageGRID tenant support the S3 calls `rattler-index s3` makes (multipart, conditional writes)?
- Do skillsctl and nebi run without an OIDC issuer on the desktop, or do they need option B (pyforge-governed-analytics:AD-28)? Story 239.5 records the answer.

## Assumptions

- [ASSUMPTION] The estate's Django app is on a Django version django-waffle 6.0.0 supports.
- [ASSUMPTION] Every upstream named serves a health port where the manifest can be exposed (pyforge-governed-analytics:AD-24); where not, a sidecar serves it.

## Currency reconciliation — 2026-12-28 (Wave 2 ID regeneration)

*Chain-currency cascade (PRD → spine): the PRD registered FR-99 to FR-177 and the Test citations now name the GOVANL-REQ ids beside the PRD line ids. No AD is amended. Locked pyforge-governed-analytics:AD-1 to pyforge-governed-analytics:AD-11 stay ADR-01 to ADR-11. The desktop profile stays pyforge-governed-analytics:AD-25 to pyforge-governed-analytics:AD-28. Companion recipes PR #61 facts stay. `updated:` stays 2026-12-28.*

*2026-12-28 review fixes: pyforge-governed-analytics:AD-8 now installs from the local `superset` 6.1.0 recipe, hybrid lock as fallback; pyforge-governed-analytics:AD-14 is titled Five test targets, one suite and names `ci`, `microshift`, `deployed-test`, `deployed` and `local`. The threat model names the security report address.*
