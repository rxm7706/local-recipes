---
marp: true
paginate: true
size: 16:9
title: Governed Analytics — Architecture
style: |
  section { background:#f3f2f2; color:#201e1d; font-family:'Archivo',Arial,Helvetica,sans-serif; font-size:23px; }
  h1 { letter-spacing:-0.02em; color:#201e1d; }
  h2,h3 { letter-spacing:-0.01em; color:#201e1d; }
  strong { color:#c22a10; }
  code { background:#eae9e9; color:#c22a10; padding:0 .3em; }
  section.lead { background:#ec3013; color:#f3f2f2; }
  section.lead h1, section.lead h2, section.lead strong, section.lead code { color:#f3f2f2; }
  section.lead code { background:rgba(255,255,255,.15); }
  section.part { background:#201e1d; color:#f3f2f2; }
  section.part h1, section.part h2, section.part strong { color:#f3f2f2; }
  table { font-size:.58em; border-collapse:collapse; }
  th { background:#201e1d; color:#f3f2f2; text-align:left; }
  th,td { border:1px solid #d3d0cf; padding:4px 8px; }
  ul { font-size:.84em; }
  pre { font-size:.6em; }
---

<!-- _class: lead -->

PYFORGE PRODUCT · ARCHITECTURE · `pyforge-governed-analytics` · planned, not approved

# Governed Analytics — how it is built

Twenty-eight architecture decisions; eleven of them the operator's locked defaults.

---

<!-- _class: part -->

## ACT I — The shape

Two namespaces, eight managed services, one overlay

---

## Two namespaces

```
platform-core                         platform-compute
  oauth2-proxy  ─ routes ─►             notebook pods   (workload-runner)
  Django portal + inventory             Airflow task pods (workload-runner)
  JupyterHub hub, split proxy           jhub-apps pods (run as creator)
  Airflow scheduler, API, DAG processor
  nebi, zot, skillsctl, Superset        default-deny NetworkPolicy,
                                        egress to listed services only
```

- User code runs as `workload-runner` with no API token, in both modes; the single-namespace fallback keeps the same isolation by NetworkPolicy.
- Every workload is admitted under `restricted-v2`: arbitrary UID, group 0, no fixed UID, no cluster-scoped object.

---

## Eight managed services, nothing else

| # | Service | Reached by | Used for |
|---|---|---|---|
| 1 | Managed PostgreSQL | TLS verify-full, one role per database | portal, nebi, JupyterHub, Airflow, Superset; optional git and lineage |
| 2 | StorageGRID S3 | HTTPS with the CA bundle, keys per prefix | channel, bundles, notebooks, DAGs, logs, lineage |
| 3 | Managed Redis | `rediss://` with ACL | portal cache and Celery, Superset caches, nebi queue |
| 4 | OpenShift 4.x | `oc apply -k`, namespace Roles | every workload |
| 5 | JFrog Artifactory | token per tool | Conda, PyPI, npm and Go remotes |
| 6 | GitHub Enterprise | HTTPS or SSH | platform repo, notebooks, DAG archive CI |
| 7 | AutoSys | client-credentials JWT, idempotency key | starts pipeline runs |
| 8 | Corporate OIDC IdP | discovery, PKCE, device grant, flat groups | every sign-in |

---

## Redis, by database index

| Consumer | Index | Use |
|---|---|---|
| Django | `/0` | cache, sessions |
| Django | `/1` | Celery broker and results |
| Superset | `/2` | metadata, filter-state and explore caches, rate limit |
| nebi | `/3` | build queue, only with more than one worker |
| Airflow 3, JupyterHub, skillsctl, zot | none | KubernetesExecutor needs no broker |

---

<!-- _class: part -->

## ACT II — The supply chain

Nothing in a pod is taken on trust

---

## From recipe to image

```
conda-forge feedstocks ─┐
local CEP-13 recipes ───┼─► rattler-build ─► local channel (S3, rattler-index)
JFrog remotes ──────────┘                          │
                                                   ▼
                       pixi lock per image ─► Containerfile.pixi-ubi9 ─► internal registry
                                                   │
                                                   └─► /etc/pkg-manifest.json in every image
```

- Floors in one table: a lock below a security floor fails the build by name.
- Where a feedstock lags a floor, a local recipe at the pinned version; each feedstock bump is the operator's call.
- Vendored upstreams stay pristine; changes live in packages and patches.

---

## Identity

- **Browsers:** the corporate IdP through django-allauth, oauth2-proxy, GenericOAuthenticator, Airflow FAB and Superset's authlib.
- **CLIs:** the device grant; an IdP without a device endpoint is named before deploy.
- **Machines:** AutoSys by client credentials.
- **Groups:** a flat `groups` claim; a non-flat claim mapped by one setting. Keycloak only as an overlay or a test IdP.

---

## Pipelines and lineage

- AutoSys is the clock; Airflow 3 runs DAGs with `schedule=None` from an S3 archive bundle; tasks run in compute.
- The trigger is a run id and a status form AutoSys polls; the optional proxy adds an idempotency key so a retried call starts one run.
- Lineage: Airflow assets plus OpenLineage written to S3, **one object per event**; an optional bounded receiver keeps 90 days.

---

## Runtime switches — application code only

| Switch | Off means |
|---|---|
| `enable_nebari_oidc_sso` | the existing Django login |
| `enable_nebari_portal_nav` | the existing navigation |
| `enable_nebi_pkg_inventory` | no inventory page |
| `enable_pg_git_remote` | no endpoints, no schema |
| `ENABLE_NEBI_DYNAMIC_ENVS` | the static image list |
| `enable_openlineage_receiver` | the S3 sink only |
| `enable_autosys_trigger_bridge` | AutoSys calls Airflow directly |

All default **off** in production, each with a 14-day cleanup rule. Namespaces, IdP and storage are overlay components, never switches.

---

<!-- _class: part -->

## ACT III — Proof

One suite, five targets

---

## How it is tested

| Target | Runs | When |
|---|---|---|
| `ci` | unit, contract, integration; browser journeys against a test IdP | every pull request |
| `microshift` | real `restricted-v2` admission of every render in a client test namespace on a real cluster; CI starts no privileged container | every pull request where the namespace is granted; nightly |
| `deployed-test` | mutating journeys and G5 admission in the estate's test namespace | after a deploy to that namespace |
| `deployed` | read-only journeys after `make deploy` | after every deploy |
| `local` | every scenario the desktop can prove; each estate-only one listed as skipped | a developer's inner loop; Linux and macOS jobs |

- pytest with pytest-bdd and pytest-playwright; one marker per scenario, priority, level and switch state.
- Test users stand in for each persona; one has no group, to be denied.
- No screenshot diffs; accessibility by axe; performance by k6.

---

## The desktop profile

- Every Wave 1–2 service on one computer from pixi alone, started by process-compose: `dev-init`, `dev-up`, `dev-test`, `dev-reset`.
- SQLite for each metadata store, a local cache, a folder for storage, a folder channel by `rattler-index`, lineage to files.
- Sign-in: a seeded admin, or the portal as a local OIDC provider behind a switch the estate refuses.
- Configuration, not a fork: the core reads its backing services from settings. Linux and macOS natively, Windows through WSL2, within 8 GB.
- What it cannot prove stays estate-only: `restricted-v2`, the namespace split, the Kubernetes executor and spawner, S3 semantics, SQLite at load.

---

## Threats it is built against

- A notebook reaching the cluster API: no token, default-deny egress.
- A published app shared publicly: group sharing only.
- A secret in a manifest, image layer or log: none in the tree, scanned.
- A tampered package: locks, floors, manifests and provenance per workload.
- Two decisions accepted with their risk, named in the threat model.

---

<!-- _class: part -->

## What is decided, what is asked

The Stories are approved. The remaining questionnaire is answered. CI starts no privileged container; admission runs in a client test namespace. The release yes stays held until CI is green and the companion recipes pull request then this plan's pull request merge.

<!-- herald-ledger-band -->

---

## Ledger

<span data-fact="tree_commit_date">2026-12-28</span> · <span data-fact="cfe_skill_version">8.110.4</span> · <span data-fact="bmad_core_version">7.3.0</span> · <span data-fact="fleet_epics_done_total">657/773</span> · <span data-fact="fleet_stories_done_total">2395/2958</span>
