---
title: 'Recon: governed-analytics stack and supply chain'
topic: 'governed-analytics stack and supply chain'
sources: [corpus, codebase, web]
corpus_paths: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/research/seed-brd-nebari-ocp-path-a-zero-helm.md, recipes/]
ask: 'Broad stack and supply-chain research for the governed-analytics plan (operator steers #2 and #3, 2026-12-28)'
status: final
validation: normal
claims:
  verified: 31
created: '2026-12-28'
updated: '2026-12-28'
---

# Recon: governed-analytics stack and supply chain

Produced by `bmad-deep-recon` (🔭), headless (`references/headless.md`), for `bmad-agent-analyst` (Mary). Tracks: local corpus (the
seed BRD, copied verbatim beside this folder), codebase (this repository's `recipes/`), and web (operator steer #3 of 2026-12-28 gave
explicit permission for broad public research; every query was a generic public-technology query). All web sources were accessed on
2026-12-28.

## Questions

1. Which of the BRD's 48 packages are on conda-forge today, at what version, and how do this repository's local recipes compare?
2. Which security advisories published in 2026 bind the version floors of Airflow, JupyterHub, oauthenticator and Superset?
3. What does OpenShift's `restricted-v2` SCC require of an image and a pod, and how can CI prove a manifest is admitted?
4. How do Airflow 3 DAG bundles, auth managers and the public API constrain the AutoSys → Airflow path (ADR-05)?
5. Can OpenLineage events land in S3 as JSON lines without a lineage server, and what is Marquez's state (ADR-07)?
6. What do jhub-apps, nebi, zot, oauth2-proxy and configurable-http-proxy need when run without Helm (ADR-02, ADR-03)?
7. How do rattler-build, CEP-13, rattler-index and JFrog Artifactory remotes form an air-gapped supply chain (ADR-04, ADR-06)?
8. What do the alternatives offer, and which test tools fit the Playwright/BDD acceptance suite the operator asked for?
9. Can every service run on one developer computer from conda-forge alone, with SQLite, no Redis, no S3 and no corporate IdP, and what does each project support and refuse there? (Operator steer 5, 2026-12-28.)

**Isolation.** The brief forbids starting subagents, so no researcher ran in a fresh context; the lead read every source inline and
sequentially. Findings are therefore not independent of the lead's framing; the verifier pass re-read each cited passage once.

## 1. The 48 packages on conda-forge, PyPI and in local recipes

Six packages are not served by conda-forge today and need a staged recipe or a local build: `zot`, `skillsctl`, `jupyterlab-jhub-apps`,
`nebari-jupyterhub-theme`, `apache-superset`, and `provenance-collector`, which is first-party [1]. The
`pyarrow` lookup timed out and stays unverified [1]. Several conda-forge feedstocks lag PyPI: `django-waffle` is 4.1.0 on conda-forge
and 6.0.0 on PyPI; `apache-airflow-providers-amazon` is 9.23.0 against 9.43.0 [1][2]. The BRD's `django-waffle 6.0.0` therefore
needs the staged recipe the BRD itself specifies.

This repository holds local recipes for 40 of the 48 [3]. Several are older than the BRD's floors or than conda-forge: `apache-airflow`
3.3.0 (floor 3.4.1), `apache-airflow-providers-cncf-kubernetes` 12.0.0, `jupyterhub` 6.2.0 (6.3.0 out), `apache-superset` 4.1.2 (below
the 6.0.0 security floor, Q2), `nebari-frames` 0.1.8 (conda-forge 0.1.12) [3][1]. The local `recipes/psycopg2` holds version 3.3.10,
which is a psycopg 3 version number, not psycopg2's 2.9.x; the directory name and contents disagree [3]. `skillsctl` has a local recipe
(0.2.4) although PyPI is at 0.3.1 and conda-forge has none [3][1].

**Operator ruling of 2026-12-28.** The companion recipes PR (`recipes(governed-analytics): conda-forge supply-chain recipes for the
48-package inventory`) carries local recipes at pinned versions where a feedstock lags a CVE or version floor; each feedstock bump is an
operator call, never opened by an agent.

| # | Package | conda-forge latest | PyPI latest | Local recipe (this repo) | Note |
|---|---|---|---|---|---|
| 1 | `pixi` | 0.87.0 | n/a | 0.87.0 |  |
| 2 | `rattler-build` | 0.82.0 | n/a | 0.81.0 | local recipe differs from conda-forge |
| 3 | `rattler-index` | 0.34.12 | n/a | - |  |
| 4 | `git` | 2.56.1 | n/a | - |  |
| 5 | `oauth2-proxy` | 7.15.6 | n/a | - |  |
| 6 | `zot` | - | n/a | - | not on conda-forge: needs a staged recipe; BRD: 2.1.2 (BRD) |
| 7 | `nebi` | 0.16 | n/a | - |  |
| 8 | `skillsctl` | - | 0.3.1 | 0.2.4 | not on conda-forge: needs a staged recipe |
| 9 | `django-waffle` | 4.1.0 | 6.0.0 | - | BRD: 6.0.0 (BRD) |
| 10 | `django-allauth` | 65.23.4 | 65.23.4 | 65.23.1 | local recipe differs from conda-forge |
| 11 | `django-storages` | 1.14.6 | 1.14.6 | 1.14.6 |  |
| 12 | `redis-py` | 8.2.1 | 8.2.1 | 8.1.0 | local recipe differs from conda-forge |
| 13 | `python-kubernetes` | 37.0.3 | 37.0.3 | 1.37.4 | local recipe differs from conda-forge |
| 14 | `dulwich` | 1.2.22 | 1.2.22 | 1.2.22 |  |
| 15 | `pygit2` | 1.21.1 | 1.21.1 | 1.21.0 | local recipe differs from conda-forge |
| 16 | `jupyterhub` | 6.3.0 | 6.3.0 | 6.2.0 | local recipe differs from conda-forge; BRD: >=6.3 (BRD) |
| 17 | `jupyterhub-singleuser` | 6.3.0 | 6.3.0 | 6.2.0 | local recipe differs from conda-forge |
| 18 | `configurable-http-proxy` | 5.4.0 | n/a | 5.3.0 | local recipe differs from conda-forge |
| 19 | `oauthenticator` | 17.6.0 | 17.6.0 | 17.6.0 |  |
| 20 | `jupyterhub-kubespawner` | 7.2.1 | 7.2.1 | 7.2.1 |  |
| 21 | `jhub-apps` | 2026.11.1 | 2026.11.1 | 2026.11.1 |  |
| 22 | `jupyterlab-jhub-apps` | - | 0.3.1 | 0.3.1 | not on conda-forge: needs a staged recipe |
| 23 | `nebari-jupyterhub-theme` | - | 2024.7.1 | 2024.7.1 | not on conda-forge: needs a staged recipe |
| 24 | `jupyterlab` | 4.7.0 | 4.7.0 | 4.7.0 |  |
| 25 | `ipykernel` | 7.4.0 | 7.4.0 | 7.4.0 |  |
| 26 | `jupyterlab-git` | 0.55.0 | 0.55.0 | 0.55.0 |  |
| 27 | `nbdime` | 4.0.4 | 4.0.4 | 4.0.4 |  |
| 28 | `nbstripout` | 0.9.2 | 0.9.2 | 0.9.1 | local recipe differs from conda-forge |
| 29 | `boto3` | 1.45.8 | 1.45.8 | 1.45.0 | local recipe differs from conda-forge |
| 30 | `s3fs` | 2026.9.0 | 2026.9.0 | 2026.9.0 |  |
| 31 | `httpx` | 0.29.0 | 0.29.0 | 0.29.0 |  |
| 32 | `psycopg2` | 2.9.13 | 2.9.13 | 3.3.10 | local recipe differs from conda-forge |
| 33 | `cryptography` | 51.0.1 | 51.0.1 | 51.0.1 |  |
| 34 | `apache-airflow` | 3.4.1 | 3.4.1 | 3.3.0 | local recipe differs from conda-forge; BRD: >=3.4.1 (BRD) |
| 35 | `apache-airflow-providers-cncf-kubernetes` | 12.1.0 | 12.1.0 | 12.0.0 | local recipe differs from conda-forge; BRD: >=10.17.0 (BRD) |
| 36 | `apache-airflow-providers-fab` | 3.12.1 | 3.12.1 | 3.12.0 | local recipe differs from conda-forge; BRD: >=3.11.2 (BRD) |
| 37 | `apache-airflow-providers-openlineage` | 2.21.2 | 2.21.2 | 2.20.0 | local recipe differs from conda-forge |
| 38 | `apache-airflow-providers-amazon` | 9.23.0 | 9.43.0 | - |  |
| 39 | `apache-airflow-providers-postgres` | 7.1.2 | 7.1.2 | 7.1.2 |  |
| 40 | `apache-superset` | - | 6.1.0 | 4.1.2 | not on conda-forge: needs a staged recipe; BRD: 6.1.0 (BRD) |
| 41 | `authlib` | 1.10.0 | 1.10.0 | 1.9.11 | local recipe differs from conda-forge |
| 42 | `gunicorn` | 27.0.1 | 27.0.1 | 27.0.1 |  |
| 43 | `gevent` | 26.9.0 | 26.9.0 | 26.9.0 |  |
| 44 | `celery` | 5.7.0 | 5.7.0 | 5.7.0 |  |
| 45 | `pyarrow` | lookup timed out (unverified; feedstock believed present) | 27.0.0 | 25.0.0 | API timeout on 2026-12-28; recheck |
| 46 | `pillow` | 13.0.0 | 13.0.0 | 13.0.0 |  |
| 47 | `nebari-frames` | 0.1.12 | - | 0.1.8 | local recipe differs from conda-forge |
| 48 | `provenance-collector` | - | n/a | - | not on conda-forge: needs a staged recipe |

## 2. Security floors set by 2026 advisories

- **Airflow core ≥ 3.4.1.** Airflow 3.4.1 (2026-12-11) fixes nine CVEs published 2026-12-14, including CVE-2026-101030 (Important:
  provider-declared connection extras such as `kube_config` readable through the connections API) and CVE-2026-146862 (trigger kwargs
  stored unencrypted) [4][5][6]. 3.4.1 also adds a separate Dag-bundle read permission and asks that `apache-airflow-providers-fab` be
  upgraded with it [4].
- **cncf-kubernetes provider ≥ 11.0.0, not ≥ 10.17.0.** CVE-2026-120353 (CVSS 9.8, 2026-11-26) is remote code execution through
  second-pass Jinja rendering in `@task.kubernetes_cmd` and other decorators; it affects 10.5.0 to before 11.0.0 [7][8]. The BRD's
  floor `>=10.17.0` (for CVE-2026-49298) is inside the affected range. **This contradicts the BRD; the plan raises the floor.** The
  same CVE sets `apache-airflow-providers-standard ≥ 1.22.0` and `common-sql ≥ 3.0.0` [7].
- **JupyterHub ≥ 6.3.0** (2026-12-15) fixes two minor advisories; 6.1.0 fixed a denial of service through invalid spawner options that
  "affects most deployments" [9]. 6.3.0 also makes JupyterHub an OIDC provider [9].
- **oauthenticator ≥ 17.4.0** fixes CVE-2026-33175 (8.8), an authentication bypass through unverified email claims in the Auth0
  authenticator; the generic authenticator must never map `email` to the username without `email_verified` [10].
- **Superset ≥ 6.0.0** fixes four CVEs including CVE-2026-23982 (dataset access-control bypass, 7.1) and CVE-2026-23984 (SQL Lab
  read-only bypass on PostgreSQL, 7.1) [11][12]. 6.1.0 (2026-05-01) adds OAuth2 PKCE for database connections and rate-limited login
  [13]; issue #40811 records a 6.1.0 regression in OAuth2 token refresh [14].

## 3. `restricted-v2` and how CI proves admission

`restricted-v2` assigns a UID from the namespace range (`MustRunAsRange`), drops ALL capabilities (only `NET_BIND_SERVICE` may be
added), defaults seccomp to `RuntimeDefault` and forbids privilege escalation [15][16]. The primary group is 0, so images must make
writable paths group-0 owned and group-writable; manifests must not set `runAsUser` or `fsGroup` [16][17].

For CI: kind has no SCC; `kind-ocp` only emulates UID injection and never denies a pod [18]. MicroShift run as a container serves the
real SCC API with `restricted-v2` by default, and GitLab's operator CI uses it to prove that admission rejects a fixed UID [19][20].
OpenShift Local (CRC) is real OpenShift but needs about 12 CPUs and 32 GiB and starts in minutes [21].

## 4. AutoSys → Airflow 3

- AutoSys has a native HTTP job type (`job_type: HTTP`, `compatibility: 12`) with `invocation_type: POST`, custom `headers`, a JSON
  payload, `success_criteria_json` and `output_var` [22][23]. AutoSys can therefore call one HTTPS endpoint and read a JSON reply; a
  bespoke agent plug-in is not needed.
- Airflow 3's public API takes a JWT from `POST /auth/token`, whose request form belongs to the auth manager; runs are created with
  `POST /api/v2/dags/{dag_id}/dagRuns` [24][25]. The Simple auth manager is for development only; production OIDC uses the FAB auth
  manager with `AUTH_TYPE = AUTH_OAUTH` or the Keycloak auth manager [26][27].
- Behind a reverse proxy the API server needs `--proxy-headers` and `FORWARDED_ALLOW_IPS`, a CSP that allows `frame-ancestors 'self'`,
  and no forced `HttpOnly` on its cookies [28].
- `S3DagBundle` has no versioning and stages every object one request at a time on each KubernetesExecutor task start;
  `S3ArchiveDagBundle` stages one `.tar.gz` with one HEAD and one GET [29][30]. Credentials go in a Connection, never in bundle kwargs,
  because those are visible through the config API [30].

## 5. Lineage without a server

The OpenLineage Python client's `file` transport writes to `s3://` through fsspec; the docs call it "designed mainly for integration
testing" and warn that S3 append is unreliable: use `append: false`, which writes one object per event [31]. The Airflow provider reads
the transport from `[openlineage] transport` or `config_path` [32]. A "JSONL sink" in S3 therefore means one object per event or a small
compaction job; it is not one appended file.

Marquez's latest release is 0.50.0 (2024-10-24); tags 0.51.x (2025) have no notes; LFX rates its health 44/100 with two active maintainers
and one open high vulnerability [33][34]. This supports ADR-07's choice to drop Marquez from Wave 2.

## 6. Running the services without Helm

- **configurable-http-proxy split:** set `ConfigurableHTTPProxy.should_start = False`, `api_url`, a shared `CONFIGPROXY_AUTH_TOKEN` in
  both pods, and `JupyterHub.cleanup_servers = False`; the proxy has no config file, only flags [35][36].
- **jhub-apps 2026.11.1** runs as a JupyterHub-managed FastAPI service on port 10202; every framework needs `jhsingle-native-proxy ≥ 0.8.2`
  in its environment; an app runs with its creator's permissions, and a toggle can make an app public without login [37][38]. The
  estate overlay must disable public access.
- **nebi 0.16** is "alpha … not recommended for production use"; its server has OIDC or proxy auth, Casbin RBAC, SQLite or PostgreSQL, and
  an in-memory or Valkey queue; it publishes pixi workspaces to any OCI registry [39][40].
- **zot v2.1.24** (2026-12-06) is the latest; the BRD names 2.1.2. The 2.1.x line enters maintenance and the next release migrates
  storage in place [41][42]. zot has an S3 driver and OIDC, API-key and bearer authentication [43].
- **oauth2-proxy v7.15.x** supports `--oidc-groups-claim` (default `groups`), `--allowed-group`, and `--skip-jwt-bearer-tokens` with
  `--extra-jwt-issuers` for machine callers [44][45].

## 7. The air-gapped supply chain

CEP-13 defines the pure-YAML `recipe.yaml` (context, `${{ }}` interpolation, `if/then/else` selectors), implemented by rattler-build
[46][47]. `rattler-index s3 s3://bucket/channel` writes `repodata.json`, `.zst` and CEP-16 shards, with `--endpoint-url` for
S3-compatible stores such as StorageGRID [48][49]. Artifactory supports conda, PyPI, npm and Go remotes; a remote is a cache-on-demand
proxy, not a mirror, and Go remotes must sit under a virtual repository [50][51][52].

## 8. Alternatives and test tooling

- **Red Hat OpenShift AI 3.5/3.6** is the native, operator-installed, commercially supported choice on OpenShift [53]. Kubeflow runs on
  any Kubernetes but needs a platform team [54]. Nebari's own installer targets clouds and existing Kubernetes [55]. The product's
  claim is the gap between them: open source, Helm-free, `restricted-v2`, and estate-owned managed services.
- **Playwright:** the browser API is identical in Python and TypeScript. The Node runner alone has retries, sharding, UI mode and
  screenshot comparison; pytest-playwright has none of these [56]. pytest-bdd 9.0 runs Gherkin inside pytest with Playwright fixtures;
  playwright-bdd does the same for TypeScript [57][58].
- **OIDC test doubles:** Keycloak and Dex implement the device grant (RFC 8628); navikt's mock-oauth2-server does not yet [59][60][61].

## 9. The desktop profile (operator steer 5)

Every finding below was read on 2026-12-28. Versions are conda-forge's latest on that day [1].

| Substitute | Finding | Limit recorded |
|---|---|---|
| process-compose 1.124.0 | A single Go binary that orchestrates non-containerized processes from one YAML file [62]; `depends_on` with `process_completed_successfully` runs steps in order [63], and `readiness_probe` (HTTP, exec) gates dependants [64]. On conda-forge for linux-64, osx-arm64, osx-64 and win-64; not on PyPI [1][2]. | none for this use |
| Django on SQLite | Fully supported backend; "database is locked" errors show that concurrency exceeds what SQLite handles by default [65]. LocMem cache is per process [66]. | per-process cache: sessions must use the database or signed cookies, never LocMem, across workers |
| JupyterHub 6.3 on SQLite | SQLite is JupyterHub's default database, "ideal for testing, small deployments"; never on NFS; no replication [67]. | single hub only |
| JupyterHub on Windows | "JupyterHub officially does not support Windows"; the default spawner and authenticator do not work there [68]. | Windows only through WSL2 |
| jhub-apps with a local spawner | Tested with `SimpleLocalProcessSpawner` and with TLJH's `SystemdSpawner`; its repository's own `jupyterhub_config.py` uses `install_jhub_apps(c, spawner_to_subclass=SimpleLocalProcessSpawner)` with `DummyAuthenticator` [69][70]. | `SimpleLocalProcessSpawner` runs every server as the hub's own Unix user: no user isolation |
| Airflow 3 on SQLite | SQLite (3.15.0+) is "intended for development purposes only" [71]. Airflow 3.0 removed `SequentialExecutor` because "LocalExecutor supports SQLite with WAL mode" [72]. LocalExecutor spawns up to `parallelism` worker processes; fork on Linux, spawn on macOS [73]. | one scheduler; `parallelism` low (2–4) to stay inside SQLite's single writer |
| Airflow LocalDagBundle | References a local directory; "ideal for development and testing environments, but do not support versioning" [74]. | no bundle versioning locally; versioning is tested on the estate's archive bundle |
| Airflow on Windows | Runs on POSIX systems; "On Windows you can run it via WSL2" [75]. | Windows only through WSL2 |
| Superset on SQLite | Default for a quick start; "for production environments, using SQLite is highly discouraged due to security, scalability, and data integrity reasons" [76][77]. | development only |
| Superset caches without Redis | `FileSystemCache` and `SimpleCache` are valid backends; with `GLOBAL_ASYNC_QUERIES` the cache must be shared by web and workers, and `NullCache` makes chart requests run synchronously [78]. | async queries off locally |
| OpenLineage file transport | Meant mainly for integration tests [31]. | local only; the estate keeps the S3 transport |
| django-oauth-toolkit 3.4.2 | Turns a Django project into an OpenID Connect provider with `OAUTH2_PROVIDER = {"OIDC_ENABLED": True, "OIDC_RSA_PRIVATE_KEY": …}` [79]; noarch on conda-forge [1]. | a development identity provider, not a corporate IdP |
| moto 5.2.7 | `moto_server` runs a local S3-compatible endpoint for any AWS SDK [80]. | parity tests only; not StorageGRID's semantics |
| configurable-http-proxy 5.4.0, caddy 2.11.9, nginx 1.31.11, rattler-index 0.34.12, postgresql 19.0, sqlite 3.55.0 | All on conda-forge for linux-64 and macOS [1]. | the optional PostgreSQL is pinned to the estate's major, never to the newest (repo policy, CUTOVR-CAP-12) |
| dj-database-url | 1.3.0 on conda-forge, 3.2.0 on PyPI; django-environ 0.14.0 on both [1][2]. | use django-environ, current on conda-forge, rather than a local recipe |
| WSL2 | A real Linux kernel in a managed VM with full system-call compatibility [81]. | the reason Windows runs the Linux profile, not a native one |
| JupyterHub 6.3 as OIDC provider | JupyterHub 6.3 can act as an OIDC provider [9]. | an alternative to option B, considered in the spine |

Footprint (the lead's estimate from each service's process count, to be measured by Story 239.7): portal 0.3 GB, hub and proxy 0.3 GB,
one JupyterLab server 0.8 GB, Airflow API server, scheduler, DAG processor and triggerer 1.8 GB, Superset 0.8 GB, nebi and front door
0.2 GB: about 4.2 GB with every service up and one notebook, inside the operator's 4–8 GB.

## Cross-question findings

- The BRD's Airflow provider floor (Q2) and its zot version (Q6) are stale; both move in the architecture.
- ADR-07's "S3 JSONL sink" (Q5) and ADR-05's "S3DagBundle" (Q4) each need a refinement: one object per event, and the archive bundle.
- The JupyterHub 6.3 OIDC provider (Q2) is a new option for jhub-apps and services; it does not replace the corporate IdP (ADR-01).
- The desktop profile (Q9) is supported by every project for development and refused by each for production; that is the line the
  spine draws between what the `local` target proves and what stays estate-only. JupyterHub and Airflow refuse native Windows (Q9).

## Open questions

- Does the client's StorageGRID honour S3 conditional requests (ETag preconditions) that `rattler-index` relies on?
- Does the client's corporate OIDC provider implement the device authorization grant?
- Is a pyarrow conda-forge build current at 27.0.0?
- Will the client allow a privileged MicroShift container on its CI runners, or must SCC proofs run on a real OCP test namespace?

## Source appendix

| Ref | Supports | Publisher | Pub date | Accessed | Confidence |
|---|---|---|---|---|---|
| [1] | conda-forge versions | api.anaconda.org (`/package/conda-forge/<name>`) | live | 2026-12-28 | high |
| [2] | PyPI versions | pypi.org JSON API (`/pypi/<name>/json`) | live | 2026-12-28 | high |
| [3] | local recipes | this repository, `recipes/<name>/recipe.yaml` | live | 2026-12-28 | high |
| [4] | Airflow 3.4.1 notes | https://airflow.apache.org/docs/apache-airflow/stable/release_notes.html | 2026-12-11 | 2026-12-28 | high |
| [5] | nine CVEs table | https://www.wenksec.com/intelligence/daily/2026-12-15/apache-airflow-3-4-1-security-batch-nine-cves/ | 2026-12-15 | 2026-12-28 | medium |
| [6] | CVE-2026-101030 | https://airflow.apache.org/security/cve-2026-101030/ | 2026-12-14 | 2026-12-28 | high |
| [7] | CVE-2026-120353 | https://airflow.staged.apache.org/security/cve-2026-120353/ | 2026-11-26 | 2026-12-28 | high |
| [8] | CVE-2026-120353 CVSS | https://nvd.nist.gov/vuln/detail/cve-2026-120353 | 2026-11-26 | 2026-12-28 | high |
| [9] | JupyterHub changelog | https://jupyterhub.readthedocs.io/en/latest/reference/changelog.html | 2026-12-15 | 2026-12-28 | high |
| [10] | oauthenticator advisory | https://github.com/jupyterhub/oauthenticator/security/advisories/GHSA-rrvg-cxh4-qhrv | 2026-04-02 | 2026-12-28 | high |
| [11] | Superset CVEs by release | https://superset.apache.org/admin-docs/security/cves/ | 2026-12-26 | 2026-12-28 | high |
| [12] | CVE-2026-23982 | https://github.com/advisories/GHSA-3m2g-v7jf-7fxc | 2026-02-24 | 2026-12-28 | high |
| [13] | Superset 6.1.0 changelog | https://github.com/apache/superset/blob/6.1.0/CHANGELOG/6.1.0.md | 2026-05-01 | 2026-12-28 | high |
| [14] | OAuth2 refresh regression | https://github.com/apache/superset/pull/37398 (references issue #40811) | 2026-01-31 | 2026-12-28 | medium |
| [15] | SCC reference | https://docs.redhat.com/en/documentation/openshift_container_platform/4.22/secure-security_context_constraints_about | 4.22 | 2026-12-28 | high |
| [16] | restricted-v2 walkthrough | https://oncallready.dev/learn/openshift/securitycontextconstraints-i-what-restricted-v2-does-to-your-pod/ | n.d. | 2026-12-28 | medium |
| [17] | fixed UID rule | https://kube-noob.com/reference/rules/KN-S004/ | n.d. | 2026-12-28 | medium |
| [18] | kind-ocp emulation | https://github.com/guzalv/kind-ocp | n.d. | 2026-12-28 | medium |
| [19] | MicroShift pod security | https://github.com/openshift/microshift/blob/main/docs/user/howto_pod_security.md | n.d. | 2026-12-28 | high |
| [20] | MicroShift in CI | https://docs.gitlab.com/operator/developer/ci/ | n.d. | 2026-12-28 | high |
| [21] | CRC footprint | https://patterncatalyst.github.io/openshift-local-on-fedora/docs/13-alternatives/ | 2026-11-04 | 2026-12-28 | medium |
| [22] | AutoSys HTTP job | https://techdocs.broadcom.com/us/en/ca-enterprise-software/intelligent-automation/autosys-workload-automation/24-0-00/scheduling/ae-scheduling/application-services-jobs-overview/http-jobs-overview/define-an-http-job.html | 24.0 | 2026-12-28 | high |
| [23] | AutoSys HTTP examples | https://techdocs.broadcom.com/us/en/ca-enterprise-software/intelligent-automation/autosys-workload-automation/24-1-01/scheduling/ae-scheduling/application-services-jobs-overview/http-jobs-overview/define-an-http-job/examples-define-an-http-job.html | 24.1 | 2026-12-28 | high |
| [24] | Airflow public API auth | https://airflow.apache.org/docs/apache-airflow/stable/security/api.html | 3.4.1 | 2026-12-28 | high |
| [25] | dagRuns trigger body | https://zocate.li/en/posts/2026/apache-airflow-dotnet-10-api-dags/ | 2026-07-24 | 2026-12-28 | medium |
| [26] | Simple auth manager | https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/auth-manager/simple/index.html | 3.4.1 | 2026-12-28 | high |
| [27] | FAB SSO | https://airflow.apache.org/docs/apache-airflow-providers-fab/stable/auth-manager/sso.html | live | 2026-12-28 | high |
| [28] | Airflow behind proxy | https://airflow.apache.org/docs/apache-airflow/stable/howto/run-behind-proxy.html | 3.4.1 | 2026-12-28 | high |
| [29] | S3 bundles | https://airflow.apache.org/docs/apache-airflow-providers-amazon/stable/bundles/index.html | live | 2026-12-28 | high |
| [30] | Dag bundles | https://airflow.apache.org/docs/apache-airflow/stable/administration-and-deployment/dag-bundles.html | 3.4.1 | 2026-12-28 | high |
| [31] | OpenLineage file transport | http://openlineage.io/docs/next/client/python/configuration/ | live | 2026-12-28 | high |
| [32] | OL provider config | https://airflow.apache.org/docs/apache-airflow-providers-openlineage/stable/configurations-ref.html | live | 2026-12-28 | high |
| [33] | Marquez status | https://wiki.openlakehouse.io/wiki/Marquez | 2026-12-10 | 2026-12-28 | medium |
| [34] | Marquez health | https://insights.linuxfoundation.org/project/Marquez | live | 2026-12-28 | medium |
| [35] | separate proxy | https://jupyterhub.readthedocs.io/en/stable/howto/separate-proxy.html | live | 2026-12-28 | high |
| [36] | z2jh proxy template | https://github.com/jupyterhub/zero-to-jupyterhub-k8s/blob/main/jupyterhub/templates/proxy/deployment.yaml | live | 2026-12-28 | high |
| [37] | jhub-apps architecture | https://jhub-apps.nebari.dev/concepts/infrastructure-architecture/ | 2026-09-10 | 2026-12-28 | high |
| [38] | jhub-apps sharing | https://jhub-apps.nebari.dev/create-apps/general-app/ | 2026-09-10 | 2026-12-28 | high |
| [39] | nebi components | https://nebi.nebari.dev/nebi-components/ | live | 2026-12-28 | high |
| [40] | nebi alpha notice | https://github.com/nebari-dev/nebi | live | 2026-12-28 | high |
| [41] | zot v2.1.24 | https://github.com/project-zot/zot/releases/tag/v2.1.24 | 2026-12-06 | 2026-12-28 | high |
| [42] | zot maintenance note | https://zotregistry.dev/v2.1.24/general/whats-new/ | 2026-12-06 | 2026-12-28 | high |
| [43] | zot auth | https://zotregistry.dev/v2.1.24/articles/authn-authz/ | 2026-12-06 | 2026-12-28 | high |
| [44] | oauth2-proxy flags | https://oauth2-proxy.github.io/oauth2-proxy/configuration/overview/ | live | 2026-12-28 | high |
| [45] | oauth2-proxy v7.15.0 | https://github.com/oauth2-proxy/oauth2-proxy/releases/tag/v7.15.0 | 2026-03-18 | 2026-12-28 | high |
| [46] | CEP-13 | https://github.com/conda/ceps/blob/main/cep-0013.md | 2023-10-20 | 2026-12-28 | high |
| [47] | recipe file reference | https://rattler-build.prefix.dev/latest/reference/recipe_file/ | live | 2026-12-28 | high |
| [48] | rattler-index | https://rattler-build.prefix.dev/latest/rattler_index/ | live | 2026-12-28 | high |
| [49] | rattler_index config | https://github.com/conda/rattler/blob/main/crates/rattler_index/README.md | live | 2026-12-28 | high |
| [50] | Artifactory remotes | https://docs.jfrog.com/artifactory/docs/remote-repositories | live | 2026-12-28 | high |
| [51] | Artifactory Go | https://docs.jfrog.com/artifactory/docs/go-modules | live | 2026-12-28 | high |
| [52] | Artifactory npm | https://docs.jfrog.com/artifactory/docs/npm-repositories | live | 2026-12-28 | high |
| [53] | RHOAI supported configs | https://access.redhat.com/kb/rhoai-supported-configs | 2026-12-23 | 2026-12-28 | high |
| [54] | Kubeflow vs RHOAI | https://faun.dev/toolbox/kubeflow-vs-red-hat-openshift-ai/ | n.d. | 2026-12-28 | low |
| [55] | Nebari | https://www.nebari.dev/ | live | 2026-12-28 | high |
| [56] | Playwright TS vs Python | https://firm86.com/blog/playwright-typescript-vs-python.html | 2026-09-01 | 2026-12-28 | medium |
| [57] | pytest-bdd with Playwright | https://sqatools.in/pytest-bdd-playwright/ | 2026-11-24 | 2026-12-28 | medium |
| [58] | BDD tools 2026 | https://keploy.io/blog/community/bdd-testing-tools | 2026-10-12 | 2026-12-28 | medium |
| [59] | mock-oauth2 device flow | https://github.com/navikt/mock-oauth2-server/issues/766 | 2026-10-19 | 2026-12-28 | high |
| [60] | Keycloak device quickstart | https://github.com/keycloak/keycloak-quickstarts/tree/03002a69bbca820d47bf3f548b36d64dcc96973a/device | n.d. | 2026-12-28 | high |
| [61] | Dex testcontainers | https://golang.testcontainers.org/modules/dex/ | live | 2026-12-28 | medium |
| [62] | process-compose overview | https://f1bonacc1.github.io/process-compose/ | live | 2026-12-28 | high |
| [63] | process-compose launch order | https://f1bonacc1.github.io/process-compose/launcher/ | live | 2026-12-28 | high |
| [64] | process-compose health probes | https://f1bonacc1.github.io/process-compose/health/ | live | 2026-12-28 | high |
| [65] | Django SQLite notes | https://docs.djangoproject.com/en/stable/ref/databases/ | live | 2026-12-28 | high |
| [66] | Django cache backends | https://docs.djangoproject.com/en/stable/topics/cache/ | live | 2026-12-28 | high |
| [67] | JupyterHub database | https://jupyterhub.readthedocs.io/en/stable/explanation/database.html | live | 2026-12-28 | high |
| [68] | JupyterHub platform support | https://github.com/jupyterhub/jupyterhub/blob/main/README.md | live | 2026-12-28 | high |
| [69] | jhub-apps README | https://github.com/nebari-dev/jhub-apps/blob/main/README.md | live | 2026-12-28 | high |
| [70] | jhub-apps local config | https://github.com/nebari-dev/jhub-apps/blob/main/jupyterhub_config.py | live | 2026-12-28 | high |
| [71] | Airflow database backends | https://airflow.apache.org/docs/apache-airflow/stable/howto/set-up-database.html | live | 2026-12-28 | high |
| [72] | Airflow 3.0 release notes | https://airflow.apache.org/docs/apache-airflow/stable/release_notes.html | live | 2026-12-28 | high |
| [73] | Airflow LocalExecutor | https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/executor/local.html | live | 2026-12-28 | high |
| [74] | Airflow DAG bundles | https://airflow.apache.org/docs/apache-airflow/stable/administration-and-deployment/dag-bundles.html | live | 2026-12-28 | high |
| [75] | Airflow prerequisites | https://airflow.apache.org/docs/apache-airflow/stable/installation/prerequisites.html | live | 2026-12-28 | high |
| [76] | Superset metadata database | https://github.com/apache/superset/blob/master/docs/admin_docs/configuration/configuring-superset.mdx | live | 2026-12-28 | high |
| [77] | Superset architecture | https://github.com/apache/superset/blob/master/docs/admin_docs/installation/architecture.mdx | live | 2026-12-28 | high |
| [78] | Superset caching | https://github.com/apache/superset/blob/master/docs/admin_docs/configuration/cache.mdx | live | 2026-12-28 | high |
| [79] | django-oauth-toolkit OIDC | https://django-oauth-toolkit.readthedocs.io/en/latest/oidc.html | live | 2026-12-28 | high |
| [80] | moto server mode | https://docs.getmoto.org/en/latest/docs/server_mode.html | live | 2026-12-28 | high |
| [81] | WSL 1 and WSL 2 | https://learn.microsoft.com/en-us/windows/wsl/compare-versions | live | 2026-12-28 | high |

## Addendum: what the companion recipes PR found (2026-12-28)

The companion recipes PR [#61](https://github.com/rxm7706/local-recipes/pull/61) rechecked every row against conda-forge, the feedstock repositories, PyPI, GitHub releases and
OSV, and built each local recipe for `linux-64`. It corrects this report where they differ; the table above is kept as it was read.

- 40 of the 48 consume conda-forge; local higher-pin recipes for django-waffle 6.0.0, providers-amazon 9.43.0 and superset 6.1.0;
  new local recipes for zot 2.1.24, skillsctl 0.3.2, jupyterlab-jhub-apps 0.3.1, nebari-jupyterhub-theme 2024.7.1 and
  provenance-collector 0.1.5; supporting recipes sagemaker-studio 1.0.28, apache-superset-core 0.1.0 and wtforms-json 0.3.5.
- django-waffle and nebari-frames have feedstocks; nebi's feedstock publishes `linux-64` (BRD OQ-04); zot's latest is 2.1.24.
- The PyPI distribution named `skillsctl` is an unrelated project: a naming risk, never a source.
- CVE-2026-49298 is airflow-core (fixed in core 3.2.2); the cncf-kubernetes fix behind the BRD's `>=10.17.0` is CVE-2026-27173. The
  BRD's December 2026 FAB CVEs are not confirmed in OSV.
- pyarrow builds from pyarrow-feedstock. Superset 6.1 needs its own environment (`redis-py <6`, `cryptography <47`, `pyarrow <19`,
  `pillow <13`).
- Desktop: `moto` plus a local `moto-with-server` output and `py-partiql-parser` 0.6.3; `process-compose >=1.120.0`
  (CVE-2026-77339); Caddy over nginx, because conda-forge's nginx has no Windows build.
