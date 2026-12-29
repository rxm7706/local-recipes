# Business Requirements Document (BRD) & BMAD 7.3 Execution Plan

**Project:** Zero-Helm, Conda-Forge–Native Nebari Analytics Platform on OpenShift (Path A — Hardened Dream-Ready Specification)  
**Document Version:** `2026.12.28.3` (Calendar Versioning: `YYYY.0M.0D.MICRO`)  
**Date:** December 28, 2026  
**Target Environment:** Red Hat OpenShift Container Platform (OCP 4.x, `restricted-v2` SCC, No Cluster-Admin)  
**Audience:** Platform Engineering, Data Engineering, Conda Packaging, Security/IAM, Enterprise Scheduling (AutoSys), QA/TEA, and Django Backend Teams  

---

## 1. Executive Summary & Strategic Mandates

This BRD and BMAD 7.3 delivery plan defines the hardened architecture, enterprise integration points, 3-tier source-code and plugin isolation model, upstream sync automation, trimmed Wave 0 packaging prerequisites, complete zero-Helm OpenShift deployment manifests (Wave 1 and Wave 2), security/network isolation controls, enterprise AutoSys scheduling integration, dual-path user notebook Git persistence (GitHub Enterprise vs. Zero-DBA PostgreSQL Git Remote), and BMAD feature-flag/TEA release gates required to deploy a composable Nebari analytics platform alongside an existing Django backend on OpenShift—without cluster-admin privileges and without Helm charts.

### Core Strategic Mandates

1. **100% Conda-Forge / Pixi Supply-Chain Determinism (via JFrog Artifactory):** Every runtime Python library, CLI, custom extension, and proxy binary is installed from JFrog Artifactory's `conda-forge` proxy and internal CEP-13 `rattler-build` channel (`local-channel`) and pinned via `pixi.lock`. Every container image emits `/etc/pkg-manifest.json` at build time so teams can audit *exactly what package versions are installed in every running pod*.
2. **Zero-Conflict Upstream Sync via Plugins, Hooks & Feature Flags:** Upstream source code vendored into `src/` MUST remain **pristine (zero direct edits)** whenever possible. Customizations live in isolated **Python plugin packages** (`packages/`), **sidecar/webhook adapters** (`extensions/`), or **declarative `rattler-build` patches** (`patches/`).
3. **Zero Helm Charts & Minimal Container Sprawl (Wave 1 & Wave 2):** Eliminate all upstream Helm charts (`nebari-charts`, `nebi-pack`, `oci-mirror-pack`, `data-science-pack`, `data-engineering-pack`, `superset-pack`) and third-party `quay.io`/`docker.io` application images. Build slim UBI9-minimal Podman images from `pixi.lock` and deploy strictly with plain OCP YAML (`oc apply -k`).
4. **Hardened Least-Privilege Security (Zero-Privilege Compute Pods + `NetworkPolicy`):** Interactive notebook pods (`JupyterHub`) and arbitrary task pods (`Airflow 3`) MUST NEVER inherit scheduler/hub ServiceAccounts or read namespace Secrets. All compute pods run under a zero-privilege `workload-runner` ServiceAccount (`automountServiceAccountToken: false`) behind default-deny `NetworkPolicy` rules—and ideally in a dedicated `platform-compute` namespace.
5. **Externalized Enterprise Backing Services & No-Keycloak Default:** Zero in-cluster databases, message brokers, or privileged NFS pods. All workloads integrate with managed **PostgreSQL**, **NetApp S3**, **Redis**, **OCP 4.x**, **JFrog Artifactory**, **GitHub Enterprise**, **AutoSys**, and **Generic Corporate OIDC** (no Keycloak required).
6. **Clean Boundary Between ADRs and Feature Flags:** Infrastructure topology choices (Namespace split, OIDC provider, Orchestrator, Storage mode, AutoSys pattern) are locked as **ADRs + Kustomize overlays**, NOT runtime feature flags. BMAD feature flags (`django-waffle` / env flags) are reserved strictly for **runtime application, UI, and plugin code paths** tested via dual-state (`ON`/`OFF`) TEA suites.

---

## 2. Architecture Decision Records (ADRs) & Open Questions

### 2.1 Locked Architecture Decisions (ADRs)

| ADR ID | Decision | Locked Choice | Rationale & Guardrail |
| :--- | :--- | :--- | :--- |
| **ADR-01** | **Deployment Engine** | **Zero-Helm Plain OCP YAML (`oc apply -k`)** | Eliminates `restricted-v2` subchart friction and 10+ `quay.io` images. Do not maintain a parallel Helm deployment branch (avoids $2^N$ test-matrix rot). |
| **ADR-02** | **Identity Provider** | **Generic Corporate OIDC (No Keycloak)** | Eliminates stateful Keycloak + DB + `apache-airflow-providers-keycloak` recipe. Keycloak remains an optional Kustomize overlay only if corporate IAM blocks RFC 8628 Device Flow or flat `groups` claims. |
| **ADR-03** | **Orchestrator Selection** | **Apache Airflow 3.4.1+ (`KubernetesExecutor` + `S3DagBundle`)** *(See Section 2.2)* | Chosen for enterprise Python/K8s DAG orchestration, `kedro-airflow` compatibility, and native OpenLineage/Asset Graph. Must pin post-Dec-14-2026 CVE patches and front Route with `oauth2-proxy`. |
| **ADR-04** | **Namespace Topology** | **2-Namespace Split (`platform-core` + `platform-compute`) Preferred**; Single-Namespace Hardened Fallback | Separating untrusted user code (notebooks + Airflow tasks) from Django/Superset/Nebi eliminates 90% of blast radius without cluster-admin. Both modes enforce `workload-runner` SA + `NetworkPolicy`. |
| **ADR-05** | **Wave 1 Artifact & Mirror Split** | **JFrog Artifactory (Conda/PyPI/npm/Go) + NetApp S3 (`rattler-index` local-channel); `zot` strictly for OCI Bundles** | A bare `zot` OCI registry does not proxy standard HTTP `conda-forge` `repodata.json`. Use JFrog Artifactory for upstream Conda/PyPI/npm/Go proxies, NetApp S3 (or JFrog local Conda repo) for `local-channel`, and `zot` strictly for Nebi OCI workspace bundles. |
| **ADR-06** | **OpenLineage Strategy** | **Airflow 3 Asset Graph + NetApp S3 JSONL Sink** *(OR Bounded 90-Day Django Audit Sink)* | Upstream `MarquezProject/marquez` is dormant (last release Oct 2024). Never build a custom lineage graph UI in Django. `ilum-cloud/marquez` is strictly optional in Wave 3. |
| **ADR-07** | **Conda Build Pipeline** | **Explicit `rattler-build` -> `local-channel` -> `pixi lock`** | Safer and more deterministic for airgapped enterprise CI than Pixi's preview `pixi-build` backend. |
| **ADR-08** | **Superset 6.1.0 Packaging** | **Hybrid `conda-forge` Native Deps + Pixi `[pypi-dependencies]` (via JFrog PyPI)** | Avoids a 2–3 week Wave 0 sinkhole reconciling 100+ Superset transitive pins in `superset-feedstock`. Still produces a locked `pixi.lock` and `/etc/pkg-manifest.json`. |
| **ADR-09** | **JupyterHub Proxy Topology** | **Split `configurable-http-proxy` Deployment (Same Image)** | Running CHP in its own 25-line Deployment using the exact same `wave2a-jupyterhub` image ensures Hub restarts never sever active user notebook WebSockets. |
| **ADR-10** | **Enterprise Scheduling (AutoSys)** | **Two-Tier Pattern: AutoSys = Enterprise Clock & Dependencies; Airflow 3 = K8s DAG Runner** *(See Section 2.3)* | Enterprise AutoSys owns business calendars, mainframe/ERP/file-watcher dependencies, SLAs, and incident alerting. Airflow DAGs use `schedule=None` and are triggered via an optional idempotent M2M proxy (or Broadcom's Airflow plugin). |
| **ADR-11** | **Notebook Git Persistence (Dual-Path)** | **Path 1: GitHub Enterprise + `jupyterlab-git`; Path 2 (Optional): Zero-DBA PostgreSQL Git Remote** *(See Section 2.4 & 6.3)* | Rejects `andrew/omni_git` + `gitgres` C extensions (blocked on DBA-managed external PG). Supports **GitHub Enterprise** as primary and keeps the **Zero-DBA Pure-SQL PostgreSQL Git Remote** (`dulwich` + `pygit2`, behind `enable_pg_git_remote`) as a decoupled optional Wave 1E capability. |

### 2.2 ADR-03 Deep Comparison: Apache Airflow 3 vs. Dagster vs. OCP `CronJob`s

| Evaluation Criterion | **Apache Airflow 3.4.1+** (`KubernetesExecutor` + `S3DagBundle`) | **Dagster** (Webserver + Daemon + `K8sRunLauncher`) | **Lightweight OCP `CronJob`s / Jobs** (Triggered via AutoSys -> M2M Proxy) |
| :--- | :--- | :--- | :--- |
| **Always-On Control-Plane Footprint** | **Heavy (~2.5–4.5 GiB RAM, 4 containers):** `api-server`, `scheduler`, `dag-processor`, `triggerer`. | **Medium (~1.5–2.5 GiB RAM, 3 containers):** `webserver`, `daemon`, `code-location` gRPC server. | **Near Zero (~0 MiB idle):** Uses OpenShift's native kube-controller-manager. |
| **Conda-Forge Packaging Health** | **Strong:** `apache-airflow` 3.4+, K8s, OpenLineage, Amazon, Postgres, FAB all live on `conda-forge`. | **Strong:** `dagster`, `dagster-webserver`, `dagster-k8s`, `dagster-postgres` all live on `conda-forge`. | **Trivial:** Uses existing `nebi` / `django` Pixi images directly. |
| **Cross-Pack Lineage & Asset Awareness** | **Good:** Native Airflow 3 Asset Graph UI + `openlineage` provider (emits to S3 or Django). | **Best-in-Class:** Software-Defined Assets (SDA) natively model DE tables -> DS models -> Superset dashboards. | **None:** Requires manual OpenLineage instrumentation in every script. |
| **AutoSys Integration Fit** | **Strong:** Official Broadcom Airflow plugin or M2M proxy -> `/api/v2/dags/{id}/dagRuns` (`schedule=None`). | **Good:** GraphQL API trigger via M2M proxy. | **Simplest:** AutoSys calls M2M endpoint -> spawns OCP `Job` in `platform-compute` directly (no Airflow needed if no complex Python DAGs). |
| **Authentication (No Keycloak / Generic OIDC)** | **Medium Friction:** Requires patched `FabAuthManager` (post-Dec-2026 CVE fixes) + `oauth2-proxy` defense-in-depth. | **Clean:** Dagster OSS has no built-in auth, so `oauth2-proxy` on the OCP `Route` handles 100% of OIDC cleanly. | **Clean:** Managed inside Django UI (already OIDC-authenticated). |
| **Verdict** | **Selected for Wave 2B** when DE/DS teams need multi-step Python DAGs, retries, and `kedro-airflow`. | **Top Alternative** if team prefers Software-Defined Assets and lower OIDC CVE surface. | **Viable Zero-Airflow Alternative** if AutoSys already handles 100% of job dependency graphs. |

### 2.3 ADR-10 Deep Analysis: Enterprise AutoSys Scheduling Integration

Because enterprise scheduling will run on **Broadcom AutoSys**, the platform must avoid **split-brain scheduling** (where both AutoSys and Airflow cron schedules fire the same pipeline) and solve **machine-to-machine (M2M) authentication** cleanly past `oauth2-proxy`.

1. **Clear Division of Responsibilities (Two-Tier Model):**
   * **Enterprise AutoSys owns:** Corporate business calendars (holidays, month-end, fiscal closes), cross-enterprise upstream/downstream dependencies (ERP, mainframe, SAP, file watchers), enterprise SLA monitoring, and NOC/ServiceNow incident alerting.
   * **Apache Airflow 3 owns:** Intra-platform Python/notebook DAG execution, dynamic task mapping, `KubernetesExecutor` pod spawning in `platform-compute` with pinned Wave 1 `nebi` environments, NetApp S3 remote task logs, and OpenLineage emission.
   * **Strict Rule:** Every Airflow DAG managed by AutoSys MUST declare `schedule=None` so it is strictly event-driven.
2. **M2M Trigger Architecture (Kept Decoupled as Optional Wave 2C):**
   * **Option A — AutoSys M2M Trigger Proxy (`/api/v1/autosys/dags/<dag_id>/trigger`):** Hosted as a feature-flagged extension (`enable_autosys_trigger_bridge`) so core Django remains untouched if Option B is chosen. AutoSys calls over HTTPS using **mTLS** or **OIDC Client Credentials JWT** with an **`Idempotency-Key`** (`JOB_NAME + RUN_NUM`), and the proxy forwards to `http://airflow-api.platform-core.svc:8080/api/v2/dags/{dag_id}/dagRuns`.
   * **Option B — Broadcom AutoSys Apache Airflow Plugin:** Expose a dedicated M2M OCP `Route` for `/api/v2/` secured with OIDC client-credentials JWT validation.
   * **Option C — Zero-Airflow Direct OCP `Job`:** If AutoSys already models all job-to-job dependencies, the M2M endpoint spawns a short-lived OpenShift `Job` directly in `platform-compute`.

### 2.4 ADR-11 Deep Analysis: Dual-Path User Notebook Git Persistence (GitHub Enterprise vs. Zero-DBA PostgreSQL Git Remote)

Users on JupyterHub create notebooks and Python scripts that must be version-controlled cleanly. In both paths below, the JupyterLab user experience is identical—users use **`jupyterlab-git`**, **`nbdime`** (visual notebook diffs), and **`nbstripout`** (auto-stripping cell outputs and secrets before commit), all installed from `conda-forge`. Only the **Git remote URL** changes.

#### Why `andrew/omni_git` and `andrew/gitgres` C Extensions Are Rejected
* **`gitgres` (`ext/`)** requires compiling a custom C PostgreSQL extension (`git_oid` + `libgit2` + OpenSSL) onto the PostgreSQL server filesystem and running `CREATE EXTENSION gitgres CASCADE` as superuser.
* **`omni_git`** additionally requires **Omnigres (`omni_httpd`)**—an embedded HTTP server running *inside* the PostgreSQL database process—which is not on `conda-forge` and is universally rejected by enterprise DBAs on shared external PostgreSQL servers.

#### Path 1 vs. Path 2 Decision Matrix

| Criterion | **Path 1: GitHub Enterprise (Corporate Git Forge)** | **Path 2 (Optional Wave 1E): Zero-DBA PostgreSQL Git Remote** |
| :--- | :--- | :--- |
| **What It Is** | Standard `git push` from JupyterLab to your existing GitHub Enterprise instance. | Standalone/feature-flagged Git Smart HTTP endpoint (`/git/<repo>.git/...`), backed by standard PostgreSQL tables (`bytea` objects, refs, commits) with **zero C extensions** and **zero DBA tickets**. |
| **PostgreSQL Admin (DBA) Requirement** | **None.** | **None.** Uses standard SQL tables (`bytea`, `text`, `timestamptz`) in a dedicated `gitstore` schema/DB. |
| **Conda-Forge Packaging** | 100% on `conda-forge` (`jupyterlab-git`, `nbdime`, `nbstripout`). | 100% on `conda-forge` (`dulwich`, `pygit2`, `psycopg2`, `jupyterlab-git`, `nbdime`, `nbstripout`). |
| **Authentication & Security** | GitHub Enterprise OIDC / PAT / SSH keys; requires outbound HTTPS/SSH from `platform-compute`. | **Native Corporate OIDC / Bearer Token**; traffic stays 100% inside the cluster with zero external egress required. |
| **SQL Queryability & Provenance** | Requires GitHub API polling or webhooks. | **Instant SQL queries** (`commits_view`, `refs_view`) directly joinable with Nebi environment versions and OpenLineage tables. |
| **PRs, Code Review & CI/CD** | **Full native support** (PRs, CODEOWNERS, branch protection, secret scanning, CI -> `S3DagBundle`). | **No native PR UI** (best paired with an optional mirror push to GitHub Enterprise). |

### 2.5 Remaining Open Questions (Resolve Before Wave 1 Execution)

| ID | Question | Owner | Impact |
| :--- | :--- | :--- | :--- |
| **OQ-01** | Can OCP admins provision **two namespaces** (`platform-core` + `platform-compute`) instead of one? | OCP Platform Team | Strongly recommended for security isolation (ADR-04). |
| **OQ-02** | Does corporate IdP support **RFC 8628 Device Flow** (for `skillsctl` CLI) and flat `groups` claims? | IAM Team | If No, enable optional Keycloak broker overlay. |
| **OQ-03** | Is an **RWX StorageClass** (e.g., NetApp Trident NFS) available in the target namespace(s)? | OCP Storage Team | If No, Nebi workspaces distribute via `zot` OCI pull (`nebi pull`) on pod startup. |
| **OQ-04** | Does `conda-forge/nebi-feedstock` publish `linux-64` binaries for `nebi-cli`? | Packaging Team | Until verified, `src/nebi` + `recipes/local-src/nebi` remains mandatory. |
| **OQ-05** | Should **Wave 2D (Superset 6.1.0)** stay in Phase 1 or defer to Phase 2 (using `jhub-apps` dashboards first)? | Product / BI Lead | Deferring Wave 2D accelerates Wave 1–2B delivery. |
| **OQ-06** | Will AutoSys trigger Airflow via the **M2M proxy (Wave 2C Optional)** or **Broadcom's Airflow plugin** (and do we need Airflow if AutoSys owns all dependencies)? | Enterprise Scheduling & DE Lead | Determines Wave 2B/2C scope. |
| **OQ-07** | Will user notebooks target **Path 1 (GitHub Enterprise)**, **Path 2 (Zero-DBA PG Git Remote — Wave 1E Optional)**, or **both**? | Platform / DevEx Lead | Controls whether Wave 1E (`enable_pg_git_remote`) is deployed. |

---

## 3. Enterprise Integration Points & Logical Tenancy

### 3.1 Enterprise Integration Points Registry (Master External Dependencies)

All platform workloads integrate exclusively with these **8 managed enterprise services** (zero in-cluster databases, brokers, or public internet pulls):

| # | Enterprise Service | Role in Platform | Integration Protocol & Auth | Consuming Platform Components |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **Managed PostgreSQL DB** | External relational metadata store (logically isolated by DB/schema) | TLS (`PGSSLMODE=verify-full` + `enterprise-ca-bundle`), per-DB least-privilege roles | Django (`django`), Nebi (`nebi`), JupyterHub (`jupyterhub`), Airflow 3 (`airflow`), Superset (`superset`), Optional Zero-DBA Git Remote (`gitstore`) |
| **2** | **NetApp StorageGRID S3** | External object storage for artifacts, logs, DAGs, OCI bundles, and local conda channel | HTTPS S3 API (`AWS_CA_BUNDLE`), scoped IAM keys per bucket/prefix | S3 Conda Mirror (`conda-channel/`), `zot` (`zot-oci/`), JupyterHub notebooks (`notebooks/`), Airflow (`airflow-dags/`, `airflow-logs/`), OpenLineage (`openlineage/`), Django (`django/`) |
| **3** | **Managed Redis Server** | External in-memory cache and Celery broker/result backend (isolated by DB index or ACL prefix) | TLS (`rediss://`) + password/ACL | **See Redis Usage Matrix below:** Django (`/0` cache, `/1` Celery), Superset (`/2` cache & SQL Lab Celery), Optional Nebi distributed worker queue (`/3`). *(Not used by Airflow 3 `KubernetesExecutor` or `skillsctl`.)* |
| **4** | **Red Hat OCP 4.x** | Container orchestration runtime (`restricted-v2` SCC, HAProxy edge Routes, internal image registry) | `oc apply -k`, Podman push to internal OCP registry, namespace `Role`s + `NetworkPolicy` | All Wave 1, Wave 2, and Wave 3 workloads across `platform-core` and `platform-compute` |
| **5** | **JFrog Artifactory** | Enterprise artifact proxy & local repositories for **Conda**, **PyPI**, **npm**, and **Go** | HTTPS + Artifactory token (`.netrc` / `GOPROXY` / `.npmrc` / `pixi` mirror config) | Wave 0 `rattler-build` (`conda-forge` proxy, `GOPROXY` for Go binaries, `npm` registry for React UIs), `pixi lock` (Conda + PyPI for Superset 6.1.0), and local-channel hosting |
| **6** | **GitHub Enterprise** | Corporate Git forge for platform monorepo, user notebooks (Path 1), PR reviews, and CI/CD | HTTPS (OIDC/PAT) or SSH (`:22`); CI publishes DAGs to NetApp S3 (`S3DagBundle`) | Platform `nebari-ocp-platform` repo, JupyterLab `jupyterlab-git` (Path 1), Airflow `S3DagBundle` CI |
| **7** | **Enterprise AutoSys** | Enterprise batch scheduling clock, business calendars, upstream dependencies, and SLA/NOC alerting | HTTPS M2M (mTLS or OIDC Client Credentials JWT) with `Idempotency-Key` | Triggers Wave 2B Airflow 3 (`schedule=None` DAGs) via Wave 2C M2M Proxy or Broadcom Airflow plugin |
| **8** | **Corporate OIDC IdP** | Enterprise SSO (Entra ID / Okta / PingFederate) — no Keycloak required by default | Standard OIDC (`/.well-known/openid-configuration`, PKCE, RFC 8628 Device Flow) | Django (`django-allauth`), `oauth2-proxy` (Nebi + Airflow), `skillsctl`, JupyterHub (`GenericOAuthenticator`), Airflow (`FabAuthManager`), Superset (`authlib`) |

#### Explicit Managed Redis Usage Audit (Where Nebari Needs Redis vs. Where It Does Not)
* **Needs Managed Redis:**
  * **Django Backend:** DB `/0` (application/session cache via Django built-in `RedisCache` + `redis-py`) and DB `/1` (Celery broker/results).
  * **Apache Superset 6.1.0 (Wave 2D):** DB `/2` (metadata cache, filter-state cache, explore-form cache, rate limiting, and optional async SQL Lab Celery worker).
  * **Nebi (Wave 1C — Optional):** DB `/3` **only** if scaling Nebi's environment build queue across multiple worker replicas (not required for single-replica `nebi serve`).
* **Does NOT Need Managed Redis:**
  * **Apache Airflow 3 (Wave 2B):** Uses `KubernetesExecutor` instead of `CeleryExecutor`—zero Redis broker required.
  * **`nebari-landing`:** Excluded in Path A (upstream Launchpad uses Redis for WebSocket tickets, which is eliminated here).
  * **`skillsctl`, `zot`, JupyterHub:** Do not use Redis.

### 3.2 Logical Tenancy Across Shared External Services (Sequential Wave Ordering)

*(Core Django is kept strictly isolated from undecided optional capabilities: **Zero-DBA PG Git Remote** is placed at the end of Wave 1 as **Wave 1E (Optional)**, and **AutoSys M2M Trigger Proxy** is placed as **Wave 2C (Optional)**.)*

| Wave | Workload | Nebari Software Pack Equivalent | Namespace (2-NS Mode) | Managed PostgreSQL DB | Managed Redis DB | NetApp S3 Prefix | Auth Pattern (Generic OIDC) | OCP `Route` Host |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Existing** | **Django Backend** *(Core App)* | Custom App (`software-pack-template`) | `platform-core` | `django` | `/0` (cache), `/1` (Celery) | `s3://bucket/django/` | Native OIDC (`django-allauth`) | `app.<ocp-domain>` |
| **Wave 1A** | **Conda Channel Mirror** (`rattler-index` / JFrog) | Replaces HTTP conda mirror | `platform-core` | None | None | `s3://bucket/conda-channel/` | JFrog Token / S3 IAM | Internal only |
| **Wave 1B** | **`zot` OCI Registry** | `oci-mirror-pack` (OCI bundles only) | `platform-core` | None | None | `s3://bucket/zot-oci/` | Internal `ClusterIP` | Internal only |
| **Wave 1C** | **`nebi`** (`nebi serve`) | `nebi-pack` | `platform-core` | `nebi` | Optional (`/3`) | OCI push to `zot` | `oauth2-proxy` on `/` + Bearer JWT on `/api/` | `nebi.<ocp-domain>` |
| **Wave 1D** | **`skillsctl`** *(Primary)* | `skillsctl` | `platform-core` | None (SQLite 1Gi PVC) | None | None | Native OIDC + Device Flow | `skills.<ocp-domain>` |
| **Wave 1E** *(Optional)* | **Zero-DBA PG Git Remote** *(Path 2 — Undecided)* | Custom (Replaces `omni_git`/`gitgres`) | `platform-core` | `gitstore` schema/DB | None | None | Corporate OIDC / Bearer Token | `git.<ocp-domain>` (or `/git/`) |
| **Wave 2A** | **JupyterHub + Split CHP + `jhub-apps`** | `data-science-pack` | Hub: `core` / Pods: `compute` | `jupyterhub` | None | `s3://bucket/notebooks/` | Native OIDC (`GenericOAuthenticator`) | `jupyter.<ocp-domain>` |
| **Wave 2B** | **Apache Airflow 3.4.1+ & OpenLineage S3 Sink** | `data-engineering-pack` (Airflow; drops Marquez) | Core: `core` / Tasks: `compute` | `airflow` | None (`KubernetesExecutor`) | `s3://bucket/airflow-logs/`, `dags/`, `openlineage/` | Patched `FabAuthManager` + **`oauth2-proxy`** | `airflow.<ocp-domain>` |
| **Wave 2C** *(Optional)* | **AutoSys M2M Trigger Proxy** *(Undecided)* | Custom (Enterprise AutoSys Bridge) | `platform-core` | None (stateless) | None | None | mTLS / OIDC Client Credentials JWT | `autosys-api.<ocp-domain>` |
| **Wave 2D** | **Apache Superset 6.1.0** *(Phase 2 Candidate)* | `superset-pack` | `platform-core` | `superset` | `/2` (cache + Celery) | Optional exports | Native OIDC (FAB + `authlib` + `ProxyFix`) | `superset.<ocp-domain>` |
| **Wave 3A** | **`nebari-frames`** *(Follow-On)* | `nebari-frames` | `platform-core` | None (SQLite 1Gi PVC) | None | None | Native OIDC + MCP | `frames.<ocp-domain>` |
| **Wave 3B** | **`provenance-collector`** *(Follow-On)* | `provenance-collector-pack` | `platform-core` | None (HTTP/PVC) | None | None | `oauth2-proxy` or `oidc-client-ts` | `provenance.<ocp-domain>` |

---

## 4. Security Hardening: 2-Namespace Split, Zero-Privilege RBAC & `NetworkPolicy`

### 4.1 2-Namespace Isolation Architecture (ADR-04)
* **`platform-core`:** Hosts trusted control-plane services (`django-backend`, `nebi`, `skillsctl`, `zot`, `jupyterhub` Hub + `chp`, `airflow-api` + `airflow-core`, `superset-web`) and all database/OIDC Secrets.
* **`platform-compute`:** Hosts **only** untrusted/user-code pods (JupyterHub singleuser notebooks, `jhub-apps` user apps, Airflow `KubernetesExecutor` / `KubernetesPodOperator` task pods). Contains **zero** platform database or OIDC Secrets—only scoped S3 credentials and `enterprise-ca-bundle`.
* **Cross-Namespace Spawning Without Cluster-Admin:** The `jupyterhub` and `airflow-scheduler` ServiceAccounts in `platform-core` are granted a namespace-scoped `RoleBinding` inside `platform-compute` allowing them to create/delete pods there.

### 4.2 Zero-Privilege `workload-runner` ServiceAccount (`deploy/common/workload-runner-sa.yaml`)
```yaml
apiVersion: v1
kind: ServiceAccount
metadata:
  name: workload-runner
  namespace: platform-compute # or <your-single-namespace>
automountServiceAccountToken: false
```

### 4.3 Scoped Scheduler/Hub RBAC (No Blanket `secrets` List)
```yaml
# deploy/airflow/rbac.yaml (applied in platform-compute)
apiVersion: rbac.authorization.k8s.io/v1
kind: Role
metadata:
  name: airflow-compute-spawner
  namespace: platform-compute
rules:
  - apiGroups: [""]
    resources: ["pods", "events"]
    verbs: ["get", "list", "watch", "create", "patch", "delete"]
  - apiGroups: [""]
    resources: ["pods/log"]
    verbs: ["get", "list"]
---
apiVersion: rbac.authorization.k8s.io/v1
kind: RoleBinding
metadata:
  name: airflow-compute-spawner
  namespace: platform-compute
subjects:
  - kind: ServiceAccount
    name: airflow-scheduler
    namespace: platform-core
roleRef:
  apiGroup: rbac.authorization.k8s.io
  kind: Role
  name: airflow-compute-spawner
```

### 4.4 Default-Deny `NetworkPolicy` for Compute Pods (`deploy/common/network-policies.yaml`)
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: default-deny-compute-egress
  namespace: platform-compute
spec:
  podSelector:
    matchLabels:
      tier: compute
  policyTypes:
    - Ingress
    - Egress
  ingress:
    - from:
        - namespaceSelector:
            matchLabels:
              kubernetes.io/metadata.name: platform-core
          podSelector:
            matchLabels:
              app: jupyterhub-proxy
      ports:
        - protocol: TCP
          port: 8888
  egress:
    # 1. Cluster DNS
    - ports:
        - protocol: UDP
          port: 5353
        - protocol: TCP
          port: 5353
    # 2. Compute -> Django API, Optional PG Git Remote, Nebi API, and zot OCI pull
    - to:
        - namespaceSelector:
            matchLabels:
              kubernetes.io/metadata.name: platform-core
          podSelector:
            matchLabels:
              allow-compute-access: "true"
      ports:
        - protocol: TCP
          port: 8000 # Django API / Optional Zero-DBA PG Git Remote
        - protocol: TCP
          port: 8460 # Nebi API (Bearer JWT required)
        - protocol: TCP
          port: 5000 # zot OCI pull
    # 3. Airflow task pods -> airflow-api /execution/
    - to:
        - namespaceSelector:
            matchLabels:
              kubernetes.io/metadata.name: platform-core
          podSelector:
            matchLabels:
              app: airflow-api
      ports:
        - protocol: TCP
          port: 8080
    # 4. External HTTPS (NetApp S3, JFrog Artifactory, GitHub Enterprise, OIDC) & External PG
    - to:
        - ipBlock:
            cidr: 0.0.0.0/0
            except:
              - 10.128.0.0/14 # Block OCP Pod SDN
              - 172.30.0.0/16 # Block OCP Service CIDR
      ports:
        - protocol: TCP
          port: 443
        - protocol: TCP
          port: 22   # Optional: GitHub Enterprise SSH (Path 1)
        - protocol: TCP
          port: 5432
```

---

## 5. 3-Tier Source Code Architecture, Sync Automation & `Makefile`

### 5.1 4-Gate Source-vs-Conda Decision Rubric
1. **First-Party Code:** Lives in `src/django-backend/`, `packages/platform-*-ext/`, `extensions/`, `deploy/`.
2. **Current on `conda-forge` (`linux-64`, via JFrog Artifactory) + Plugin-Extendable:** Consumed directly in `images/*/pixi.toml`.
3. **Missing/Stale on `conda-forge`, No Direct Edits Needed:** Built from upstream tarball in `recipes/upstream-staged/` (`django-waffle`, `zot`)—or Pixi `[pypi-dependencies]` via JFrog PyPI for `apache-superset 6.1.0`.
4. **Small Nebari App Missing from `conda-forge` OR Requiring Direct Edits:** Vendored via `git subtree` into `src/` and tracked in `UPSTREAM.lock.yaml` (`nebi`, `skillsctl`, `jhub-apps`, `jupyterlab-jhub-apps`, `nebari-jupyterhub-theme`, Wave 3 `nebari-frames`, `provenance-collector`).

### 5.2 Component-Based Monorepo Layout
```text
nebari-ocp-platform/
├── UPSTREAM.lock.yaml
├── Makefile
├── Containerfile.pixi-ubi9
├── scripts/
│   ├── bootstrap-vendor.sh
│   └── sync-upstream.sh
├── src/
│   ├── django-backend/                 # Core brownfield Django app + TEA tests
│   ├── nebi/                           # Mandatory for linux-64 until conda-forge/nebi-feedstock verified
│   ├── skillsctl/                      # Wave 1D primary skill registry
│   ├── jhub-apps/                      # Wave 2A app launcher
│   ├── jupyterlab-jhub-apps/           # Wave 2A JupyterLab toolbar extension
│   ├── nebari-jupyterhub-theme/        # Wave 2A branded JupyterHub theme
│   ├── nebari-frames/                  # Wave 3A follow-on
│   └── provenance-collector/           # Wave 3B follow-on
├── packages/
│   ├── platform-jhub-ext/              # Custom KubeSpawner + Nebi env hooks
│   ├── platform-airflow-ext/           # Custom NebiPodOperator + Superset/Django hooks
│   ├── platform-superset-ext/          # Custom OIDC SecurityManager
│   ├── platform-pg-git-remote/         # Optional Wave 1E: Zero-DBA PG Git Remote (decoupled from core Django)
│   └── platform-autosys-proxy/         # Optional Wave 2C: AutoSys M2M Trigger Proxy (decoupled from core Django)
├── recipes/
│   ├── local-src/                      # source: path: ../../../src/... and ../../../packages/...
│   └── upstream-staged/                # django-waffle, zot
├── local-channel/                      # rattler-build output (published to NetApp S3 / JFrog local Conda repo)
├── images/                             # nebi/, skillsctl/, jupyterhub/, jupyterlab-singleuser/, airflow/, superset/
└── deploy/
    ├── common/                         # workload-runner-sa.yaml, network-policies.yaml, enterprise-ca-bundle
    ├── zot/
    ├── nebi/
    ├── skillsctl/
    ├── pg-git-remote/                  # Optional Wave 1E
    ├── jupyterhub/                     # Split Hub + CHP deployments
    ├── airflow/                        # Patched Airflow 3.4.1+ + oauth2-proxy + S3DagBundle
    ├── autosys-proxy/                  # Optional Wave 2C
    └── superset/
```

### 5.3 `UPSTREAM.lock.yaml`, Sync Scripts & Root `Makefile`
```yaml
# UPSTREAM.lock.yaml
schema_version: 1
repos:
  nebi:
    url: https://github.com/nebari-dev/nebi.git
    prefix: src/nebi
    ref: v0.16.0
  skillsctl:
    url: https://github.com/nebari-dev/skillsctl.git
    prefix: src/skillsctl
    ref: main
  jhub-apps:
    url: https://github.com/nebari-dev/jhub-apps.git
    prefix: src/jhub-apps
    ref: v2026.11.1
  jupyterlab-jhub-apps:
    url: https://github.com/nebari-dev/jupyterlab-jhub-apps.git
    prefix: src/jupyterlab-jhub-apps
    ref: v0.3.1
  nebari-jupyterhub-theme:
    url: https://github.com/nebari-dev/nebari-jupyterhub-theme.git
    prefix: src/nebari-jupyterhub-theme
    ref: main
  nebari-frames:
    url: https://github.com/nebari-dev/nebari-frames.git
    prefix: src/nebari-frames
    ref: main
  provenance-collector:
    url: https://github.com/nebari-dev/provenance-collector-pack.git
    prefix: src/provenance-collector
    ref: main
```

```bash
#!/usr/bin/env bash
# scripts/bootstrap-vendor.sh
set -euo pipefail
python3 - <<'PY'
import os, subprocess, yaml
with open("UPSTREAM.lock.yaml") as f:
    repos = yaml.safe_load(f)["repos"]
for name, cfg in repos.items():
    if os.path.exists(cfg["prefix"]):
        print(f"[skip] {cfg['prefix']} exists")
        continue
    subprocess.run(["git", "subtree", "add", f"--prefix={cfg['prefix']}", cfg["url"], cfg["ref"], "--squash"], check=True)
PY
```

```bash
#!/usr/bin/env bash
# scripts/sync-upstream.sh <repo-key> <new-ref>
set -euo pipefail
REPO_KEY="${1:?Usage: $0 <repo-key> <new-ref>}"
NEW_REF="${2:?Usage: $0 <repo-key> <new-ref>}"
PREFIX=$(python3 -c "import yaml; print(yaml.safe_load(open('UPSTREAM.lock.yaml'))['repos']['$REPO_KEY']['prefix'])")
URL=$(python3 -c "import yaml; print(yaml.safe_load(open('UPSTREAM.lock.yaml'))['repos']['$REPO_KEY']['url'])")
git checkout -b "chore/sync-${REPO_KEY}-${NEW_REF//\//-}"
git subtree pull --prefix="$PREFIX" "$URL" "$NEW_REF" --squash
python3 -c "
import yaml
with open('UPSTREAM.lock.yaml') as f: data = yaml.safe_load(f)
data['repos']['$REPO_KEY']['ref'] = '$NEW_REF'
with open('UPSTREAM.lock.yaml', 'w') as f: yaml.safe_dump(data, f, sort_keys=False)
"
git add UPSTREAM.lock.yaml && git commit -m "chore: bump $REPO_KEY to $NEW_REF"
```

```makefile
# Makefile (uses JFrog Artifactory Conda/PyPI/npm/Go channels via env vars)
REGISTRY ?= <internal-ocp-registry>/platform-core
JFROG_CONDA_CHANNEL ?= https://<jfrog-host>/artifactory/api/conda/conda-forge-remote
GIT_SHA := $(shell git rev-parse --short HEAD)
LOCAL_CHANNEL := $(CURDIR)/local-channel

LOCAL_RECIPES := nebi skillsctl jhub-apps jupyterlab-jhub-apps nebari-jupyterhub-theme \
                 platform-jhub-ext platform-airflow-ext platform-superset-ext \
                 platform-pg-git-remote platform-autosys-proxy
STAGED_RECIPES := django-waffle zot
IMAGES := nebi skillsctl jupyterhub jupyterlab-singleuser airflow superset

.PHONY: build-pkgs build-images test-flags verify-ocp

build-pkgs:
	@mkdir -p $(LOCAL_CHANNEL)
	@for r in $(LOCAL_RECIPES); do \
	  rattler-build build --recipe recipes/local-src/$$r/recipe.yaml --channel $(LOCAL_CHANNEL) --channel $(JFROG_CONDA_CHANNEL) --output-dir $(LOCAL_CHANNEL); \
	done
	@for r in $(STAGED_RECIPES); do \
	  rattler-build build --recipe recipes/upstream-staged/$$r/recipe.yaml --channel $(LOCAL_CHANNEL) --channel $(JFROG_CONDA_CHANNEL) --output-dir $(LOCAL_CHANNEL); \
	done

build-images:
	@for img in $(IMAGES); do \
	  (cd images/$$img && pixi lock); \
	  podman build --platform linux/amd64 --build-arg APP_DIR=images/$$img -t $(REGISTRY)/$$img:$(GIT_SHA) -f Containerfile.pixi-ubi9 .; \
	  podman run --rm --user 1000690001:0 $(REGISTRY)/$$img:$(GIT_SHA) sh -c "test -s /etc/pkg-manifest.json && echo '$$img OK'"; \
	done

test-flags:
	pytest src/django-backend/tests packages/ -v

verify-ocp:
	@for d in deploy/common deploy/zot deploy/nebi deploy/skillsctl deploy/jupyterhub deploy/airflow deploy/superset; do \
	  OUT=$$(oc kustomize $$d); \
	  echo "$$OUT" | grep -E "^kind: (ClusterRole|ClusterRoleBinding|NebariApp|DaemonSet|CustomResourceDefinition)" && exit 1 || true; \
	  echo "$$OUT" | grep -E "runAsUser: [0-9]+" && exit 1 || true; \
	  echo "[PASS] $$d"; \
	done
```

---

## 6. Decoupled Extension Scaffolds (AutoSys M2M Proxy & Zero-DBA PG Git Remote)

### 6.1 Optional Wave 2C: AutoSys M2M Trigger Proxy (`packages/platform-autosys-proxy/`)
```python
# packages/platform-autosys-proxy/platform_autosys/views.py
import os, json, httpx
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from src.core.flags import is_enabled

AIRFLOW_INTERNAL_URL = os.environ.get("AIRFLOW_INTERNAL_URL", "http://airflow-api.platform-core.svc:8080")

@csrf_exempt
@require_POST
def trigger_dag_from_autosys(request, dag_id: str):
    if not is_enabled("enable_autosys_trigger_bridge"):
        return JsonResponse({"detail": "Not found"}, status=404)
    idempotency_key = request.headers.get("Idempotency-Key")
    if not idempotency_key:
        return JsonResponse({"error": "Missing Idempotency-Key header"}, status=400)
    payload = json.loads(request.body or "{}")
    dag_run_id = f"autosys__{idempotency_key}"
    resp = httpx.post(
        f"{AIRFLOW_INTERNAL_URL}/api/v2/dags/{dag_id}/dagRuns",
        json={"dag_run_id": dag_run_id, "conf": payload.get("conf", {})},
        headers={"Authorization": f"Bearer {os.environ['AIRFLOW_M2M_TOKEN']}"},
        timeout=10.0,
    )
    return JsonResponse(resp.json(), status=resp.status_code)
```

### 6.2 Optional Wave 1E: Zero-DBA PostgreSQL Git Remote (`packages/platform-pg-git-remote/`)

Delivers `gitgres` / `omni_git` capabilities (`git clone`, `git push`, `git pull` over HTTPS into managed PostgreSQL + SQL-queryable commit/ref views) with **zero custom C extensions**, **zero Omnigres**, and **zero DBA tickets**. Kept in its own package (`packages/platform-pg-git-remote/`) so core Django remains clean if Path 1 (GitHub Enterprise) is chosen exclusively.

#### A. Pure-SQL PostgreSQL 17 Schema (`packages/platform-pg-git-remote/schema.sql`)
```sql
CREATE SCHEMA IF NOT EXISTS gitstore;

CREATE TABLE IF NOT EXISTS gitstore.repositories (
    id              BIGSERIAL PRIMARY KEY,
    slug            TEXT NOT NULL UNIQUE,          -- e.g. 'ds-team/risk-notebooks'
    owner_sub       TEXT NOT NULL,                 -- Corporate OIDC subject
    default_branch  TEXT NOT NULL DEFAULT 'main',
    created_at      TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS gitstore.objects (
    repo_id         BIGINT NOT NULL REFERENCES gitstore.repositories(id) ON DELETE CASCADE,
    oid             BYTEA NOT NULL CHECK (octet_length(oid) = 20),
    obj_type        SMALLINT NOT NULL,             -- 1=commit, 2=tree, 3=blob, 4=tag
    size_bytes      INTEGER NOT NULL,
    data            BYTEA NOT NULL,
    created_at      TIMESTAMPTZ NOT NULL DEFAULT now(),
    PRIMARY KEY (repo_id, oid)
);

CREATE TABLE IF NOT EXISTS gitstore.refs (
    repo_id         BIGINT NOT NULL REFERENCES gitstore.repositories(id) ON DELETE CASCADE,
    ref_name        TEXT NOT NULL,
    target_oid      BYTEA CHECK (target_oid IS NULL OR octet_length(target_oid) = 20),
    symbolic_target TEXT,
    updated_at      TIMESTAMPTZ NOT NULL DEFAULT now(),
    PRIMARY KEY (repo_id, ref_name)
);

CREATE TABLE IF NOT EXISTS gitstore.commits_index (
    repo_id         BIGINT NOT NULL REFERENCES gitstore.repositories(id) ON DELETE CASCADE,
    commit_oid      BYTEA NOT NULL,
    tree_oid        BYTEA NOT NULL,
    author_name     TEXT NOT NULL,
    author_email    TEXT NOT NULL,
    authored_at     TIMESTAMPTZ NOT NULL,
    message         TEXT NOT NULL,
    PRIMARY KEY (repo_id, commit_oid)
);

CREATE INDEX IF NOT EXISTS idx_git_commits_authored ON gitstore.commits_index (repo_id, authored_at DESC);

CREATE OR REPLACE VIEW gitstore.commits_view AS
SELECT
    r.slug AS repo,
    encode(c.commit_oid, 'hex') AS sha,
    encode(c.tree_oid, 'hex') AS tree_sha,
    c.author_name,
    c.author_email,
    c.authored_at,
    c.message
FROM gitstore.commits_index c
JOIN gitstore.repositories r ON r.id = c.repo_id;
```

#### B. Dulwich PostgreSQL Object Store & Smart HTTP View (`packages/platform-pg-git-remote/pg_backend.py`)
```python
import datetime
from django.db import connection, transaction
from dulwich.object_store import BaseObjectStore
from dulwich.objects import ShaFile, Commit
from dulwich.refs import RefsContainer, SYMREF

TYPE_TO_INT = {b"commit": 1, b"tree": 2, b"blob": 3, b"tag": 4}

class PostgresObjectStore(BaseObjectStore):
    def __init__(self, repo_id: int):
        super().__init__()
        self.repo_id = repo_id

    def contains_loose(self, sha: bytes) -> bool:
        oid = bytes.fromhex(sha.decode("ascii")) if len(sha) == 40 else sha
        with connection.cursor() as cur:
            cur.execute("SELECT 1 FROM gitstore.objects WHERE repo_id = %s AND oid = %s", [self.repo_id, oid])
            return cur.fetchone() is not None

    def get_raw(self, sha: bytes):
        oid = bytes.fromhex(sha.decode("ascii")) if len(sha) == 40 else sha
        with connection.cursor() as cur:
            cur.execute("SELECT obj_type, data FROM gitstore.objects WHERE repo_id = %s AND oid = %s", [self.repo_id, oid])
            row = cur.fetchone()
        if row is None:
            raise KeyError(sha)
        return row[0], bytes(row[1])

    def add_object(self, obj: ShaFile) -> None:
        oid = obj.id if len(obj.id) == 20 else bytes.fromhex(obj.id.decode("ascii"))
        raw = obj.as_raw_string()
        obj_type = TYPE_TO_INT[obj.type_name]
        with transaction.atomic(), connection.cursor() as cur:
            cur.execute(
                "INSERT INTO gitstore.objects (repo_id, oid, obj_type, size_bytes, data) VALUES (%s, %s, %s, %s, %s) ON CONFLICT (repo_id, oid) DO NOTHING",
                [self.repo_id, oid, obj_type, len(raw), raw],
            )
            if isinstance(obj, Commit):
                authored_dt = datetime.datetime.fromtimestamp(obj.author_time, tz=datetime.timezone.utc)
                name, _, email = obj.author.decode("utf-8", errors="replace").partition("<")
                cur.execute(
                    "INSERT INTO gitstore.commits_index (repo_id, commit_oid, tree_oid, author_name, author_email, authored_at, message) VALUES (%s, %s, %s, %s, %s, %s, %s) ON CONFLICT (repo_id, commit_oid) DO NOTHING",
                    [self.repo_id, oid, bytes.fromhex(obj.tree.decode("ascii")), name.strip(), email.rstrip(">").strip(), authored_dt, obj.message.decode("utf-8", errors="replace")],
                )

    def __iter__(self):
        with connection.cursor() as cur:
            cur.execute("SELECT encode(oid, 'hex') FROM gitstore.objects WHERE repo_id = %s", [self.repo_id])
            for (hex_sha,) in cur.fetchall():
                yield hex_sha.encode("ascii")

class PostgresRefsContainer(RefsContainer):
    def __init__(self, repo_id: int):
        super().__init__()
        self.repo_id = repo_id

    def allkeys(self):
        with connection.cursor() as cur:
            cur.execute("SELECT ref_name FROM gitstore.refs WHERE repo_id = %s", [self.repo_id])
            return {r[0].encode("utf-8") for r in cur.fetchall()}

    def read_loose_ref(self, name: bytes):
        with connection.cursor() as cur:
            cur.execute("SELECT target_oid, symbolic_target FROM gitstore.refs WHERE repo_id = %s AND ref_name = %s", [self.repo_id, name.decode("utf-8")])
            row = cur.fetchone()
        if row is None:
            return None
        return (SYMREF + row[1].encode("utf-8")) if row[1] else bytes(row[0]).hex().encode("ascii")

    def set_if_equals(self, name: bytes, old_ref, new_ref, **kwargs) -> bool:
        oid_bytes = bytes.fromhex(new_ref.decode("ascii"))
        with transaction.atomic(), connection.cursor() as cur:
            cur.execute(
                "INSERT INTO gitstore.refs (repo_id, ref_name, target_oid, updated_at) VALUES (%s, %s, %s, now()) ON CONFLICT (repo_id, ref_name) DO UPDATE SET target_oid = EXCLUDED.target_oid, symbolic_target = NULL, updated_at = now()",
                [self.repo_id, name.decode("utf-8"), oid_bytes],
            )
        return True
```

---

## 7. Zero-Helm OCP `restricted-v2` Deployment Blueprints (Wave 1 & Wave 2)

### 7.1 Shared `Containerfile.pixi-ubi9`
```dockerfile
FROM registry.access.redhat.com/ubi9/ubi-minimal:latest AS builder
ARG APP_DIR
COPY pixi /usr/local/bin/pixi
COPY local-channel /local-channel
WORKDIR /build
COPY ${APP_DIR}/pixi.toml ${APP_DIR}/pixi.lock ./
RUN pixi install --locked --environment prod && \
    pixi list --environment prod --json > /build/pkg-manifest.json

FROM registry.access.redhat.com/ubi9/ubi-minimal:latest
COPY --from=builder /build/.pixi/envs/prod /opt/env
COPY --from=builder /build/pkg-manifest.json /etc/pkg-manifest.json

RUN mkdir -p /app /tmp/runtime /tmp/airflow /home/jovyan /var/lib/nebi /var/lib/skillsctl /var/lib/zot && \
    chgrp -R 0 /opt/env /app /tmp/runtime /tmp/airflow /home/jovyan /var/lib/nebi /var/lib/skillsctl /var/lib/zot /etc/pkg-manifest.json && \
    chmod -R g=u /app /tmp/runtime /tmp/airflow /home/jovyan /var/lib/nebi /var/lib/skillsctl /var/lib/zot && \
    chmod g+r /etc/pkg-manifest.json

ENV PATH="/opt/env/bin:${PATH}" \
    HOME="/tmp/runtime" \
    SSL_CERT_FILE="/etc/pki/ca-trust/custom/ca.crt" \
    REQUESTS_CA_BUNDLE="/etc/pki/ca-trust/custom/ca.crt"
USER 1001
```

### 7.2 Wave 1A–1E Summary
* **Wave 1A (Conda Mirror):** CI runs `rattler-index fs ./local-channel` and publishes to NetApp S3 (`s3://bucket/conda-channel/`) or JFrog Artifactory's local Conda repo.
* **Wave 1B (`zot`):** Internal `ClusterIP` (`:5000`) backed by `s3://bucket/zot-oci/` exclusively for **Nebi OCI workspace bundles**.
* **Wave 1C (`nebi`):** Built from `src/nebi` (`linux-64`), wired to Managed PostgreSQL (`nebi` DB) and optional Managed Redis (`/3`), with `oauth2-proxy` (`conda-forge`) sidecar protecting `/` via `--provider=oidc`.
* **Wave 1D (`skillsctl`):** Built from `src/skillsctl`, embedded SQLite on 1Gi RWO PVC, native OIDC + Device Flow behind an OCP `edge` `Route`.
* **Wave 1E (Optional — Zero-DBA PG Git Remote):** Deployed only if OQ-07 selects Path 2 (`enable_pg_git_remote`).

### 7.3 Wave 2A: JupyterHub + Split `configurable-http-proxy` + Dual-Path Git
* `images/jupyterlab-singleuser/pixi.toml` bundles `jupyterhub-singleuser`, `jupyterlab`, `ipykernel`, `git`, `jupyterlab-git`, `nbdime`, `nbstripout`, `jupyterlab-jhub-apps`, `boto3`, `s3fs`, `httpx`.
* `deploy/jupyterhub/proxy-deployment.yaml` runs `configurable-http-proxy` in its own Deployment using the same `wave2a-jupyterhub` image so Hub restarts never sever active notebook WebSockets.
* `KubeSpawner` spawns singleuser pods in `platform-compute` using `service_account = "workload-runner"`, `extra_labels = {"tier": "compute"}`, `uid = None`, `fs_gid = None`.

### 7.4 Wave 2B–2D: Patched Airflow 3.4.1+, Optional AutoSys Proxy & Superset 6.1.0
* **Wave 2B (Airflow 3.4.1+):** Pins `apache-airflow >=3.4.1`, `apache-airflow-providers-cncf-kubernetes >=10.17.0` (`CVE-2026-49298`), and `apache-airflow-providers-fab >=3.11.2` (Dec 2026 OIDC/token CVEs). Uses **`S3DagBundle`** (NetApp S3), **`oauth2-proxy`** on the Route, `workload-runner` worker pods in `platform-compute`, and `schedule=None` on AutoSys-managed DAGs.
* **Wave 2C (Optional — AutoSys M2M Trigger Proxy):** Deployed if OQ-06 selects the M2M proxy over Broadcom's Airflow plugin.
* **Wave 2D (Superset 6.1.0):** Hybrid `conda-forge` native deps + `apache-superset==6.1.0` via JFrog PyPI, wired to Managed PostgreSQL (`superset` DB) and Managed Redis (`/2`), with `RECAPTCHA_PUBLIC_KEY = None`, `ENABLE_PROXY_FIX = True`, and a pinned static `SUPERSET_SECRET_KEY`.

---

## 8. BMAD 7.3 Backlog (`tickets.toml`) & Feature Flag Governance

```toml
# bmad/tickets.toml
[meta]
schema = "bmad-7.3"
version = "2026.12.28.3"
project = "nebari-ocp-path-a-zero-helm"
helm_allowed = false

[[epics]]
id = "EPIC-W0"
title = "Wave 0: Trimmed Conda-Forge Packaging (via JFrog) & Security Baseline"
priority = "P0"
stories = [
  "W0-01: Vendor src/ via bootstrap-vendor.sh and build local-src recipes (nebi, skillsctl, jhub-apps, jupyterlab-jhub-apps, nebari-jupyterhub-theme, platform-*-ext)",
  "W0-02: Author upstream-staged recipes for django-waffle and zot; initialize NetApp S3 / JFrog local Conda channel via rattler-index",
  "W0-03: Deploy deploy/common (workload-runner SA, default-deny NetworkPolicies, enterprise-ca-bundle)"
]

[[epics]]
id = "EPIC-W1"
title = "Wave 1 (1A–1E): Supply Chain, Auth & Versioned Package Governance"
priority = "P0"
depends_on = ["EPIC-W0"]
stories = [
  "W1A-01: Publish local-channel & conda-forge mirror via JFrog Artifactory / NetApp S3",
  "W1B-01: Deploy zot OCI registry (ClusterIP + NetApp S3) for Nebi workspace bundles",
  "W1C-01: Deploy nebi (linux-64 local-src) + Managed PG + oauth2-proxy sidecar",
  "W1D-01: Deploy skillsctl (Generic OIDC + Device Flow + 1Gi PVC)",
  "W1D-02: Wire brownfield Django portal nav & live package-inventory view (behind django-waffle flags)",
  "W1E-01: [Optional] Deploy Zero-DBA PostgreSQL Git Remote (packages/platform-pg-git-remote behind enable_pg_git_remote)"
]

[[epics]]
id = "EPIC-W2"
title = "Wave 2 (2A–2D): Data Science, Airflow 3, AutoSys & Superset 6.1"
priority = "P1"
depends_on = ["EPIC-W1"]
stories = [
  "W2A-01: Deploy split JupyterHub + CHP + jhub-apps + jupyterlab-git/nbdime/nbstripout in platform-compute",
  "W2B-01: Deploy patched Airflow 3.4.1+ (S3DagBundle, oauth2-proxy, workload-runner, OpenLineage S3 sink)",
  "W2C-01: [Optional] Deploy AutoSys M2M Trigger Proxy (packages/platform-autosys-proxy behind enable_autosys_trigger_bridge)",
  "W2D-01: Deploy Superset 6.1.0 (hybrid JFrog PyPI + conda-forge, Managed PG + Managed Redis /2, static SUPERSET_SECRET_KEY)"
]
```

### Runtime Feature Flag Registry (App & Plugin Code Only)

| Feature / Integration | Wave | Change Type | Flag Key | Provider | Prod Default | Cleanup Criteria |
| :--- | :---: | :--- | :--- | :--- | :---: | :--- |
| **Django OIDC SSO Alignment** | Existing | Brownfield Refactor | `enable_nebari_oidc_sso` | `django-waffle` | **FALSE** | Delete legacy auth 14d post-cutover |
| **Django Platform Portal Nav** | 1D | Greenfield | `enable_nebari_portal_nav` | `django-waffle` | **FALSE** | Remove 14d post-Wave 2B GA |
| **Django Live Package Inventory** | 1D | Greenfield | `enable_nebi_pkg_inventory` | `django-waffle` | **FALSE** | Retain as ops switch |
| **Zero-DBA PostgreSQL Git Remote** | 1E (Opt) | Greenfield | `enable_pg_git_remote` | `django-waffle` | **FALSE** | Retain as toggle or remove if Path 1 only |
| **JupyterHub Dynamic Nebi Envs** | 2A | Plugin Hook | `ENABLE_NEBI_DYNAMIC_ENVS` | Env Var | **FALSE** | Remove static fallback 14d post-2A |
| **AutoSys M2M Trigger Proxy** | 2C (Opt) | Greenfield | `enable_autosys_trigger_bridge` | `django-waffle` | **FALSE** | Remove 14d post-Wave 2B GA |

---

## 9. Trimmed Wave 0 CEP-13 `rattler-build` Recipes

```yaml
# recipes/upstream-staged/django-waffle/recipe.yaml
schema_version: 1
package: { name: django-waffle, version: "6.0.0" }
source:
  url: https://pypi.org/packages/source/d/django-waffle/django_waffle-6.0.0.tar.gz
  sha256: <FILL_SHA256>
build:
  number: 0
  noarch: python
  script: python -m pip install . -vv --no-deps --no-build-isolation
requirements:
  host: [python >=3.10, pip, setuptools]
  run: [python >=3.10, django >=4.2]
```

```yaml
# recipes/upstream-staged/zot/recipe.yaml
schema_version: 1
package: { name: zot, version: "2.1.2" }
source:
  url: https://github.com/project-zot/zot/archive/refs/tags/v2.1.2.tar.gz
  sha256: <FILL_SHA256>
build:
  number: 0
  script: make OS=linux ARCH=amd64 binary-minimal && mkdir -p $PREFIX/bin && cp bin/zot-linux-amd64-minimal $PREFIX/bin/zot
requirements:
  build: [go-nocgo >=1.23, make]
```

---

## 10. Complete Conda-Forge Supply-Chain & Packaging Inventory (One Row Per Package)

| # | Package Name | Wave | Conda-Forge Status | Existing Feedstock (If Exists) | Staged-Recipe / Local Source (If Not on CF or Vendored) | Packaging & Security Notes |
| :---: | :--- | :---: | :--- | :--- | :--- | :--- |
| **1** | `pixi` | W0 | **On conda-forge** | `conda-forge/pixi-feedstock` | N/A | Environment & `pixi.lock` solver (via JFrog Conda proxy). |
| **2** | `rattler-build` | W0 | **On conda-forge** | `conda-forge/rattler-build-feedstock` | N/A | CEP-13 v1 `recipe.yaml` package builder. |
| **3** | `rattler-index` | W0 | **On conda-forge** | `conda-forge/rattler-index-feedstock` | N/A | Indexes `./local-channel` for NetApp S3 / JFrog hosting. |
| **4** | `git` | W0 | **On conda-forge** | `conda-forge/git-feedstock` | N/A | Used for `git subtree` sync and JupyterLab Git. |
| **5** | `oauth2-proxy` | W1C / 2B | **On conda-forge** | `conda-forge/oauth2-proxy-feedstock` | N/A | Protects Nebi UI (`/`) and Airflow 3 OCP Route. |
| **6** | `zot` | W1B | **Needs Staged Recipe** | None | Source: `https://github.com/project-zot/zot` | Go binary; OCI workspace bundles only (not HTTP conda mirror). |
| **7** | `nebi` | W1C | **Local-src (`src/nebi`)** | `conda-forge/nebi-feedstock` *(verify `linux-64`)* | Source: `https://github.com/nebari-dev/nebi` | Build `linux-64` from `src/nebi` until feedstock Linux build confirmed. |
| **8** | `skillsctl` | W1D | **Local-src (`src/skillsctl`)** | None | Source: `https://github.com/nebari-dev/skillsctl` | Go + gRPC; primary Wave 1D skill registry. |
| **9** | `django-waffle` | W1D | **Needs Staged Recipe** | None | PyPI: `django-waffle` `6.0.0` / `django-waffle/django-waffle` | BMAD runtime feature-flag engine for Django. |
| **10** | `django-allauth` | W1D | **On conda-forge** | `conda-forge/django-allauth-feedstock` | N/A | Generic Corporate OIDC provider for Django. |
| **11** | `django-storages` | W1D | **On conda-forge** | `conda-forge/django-storages-feedstock` | N/A | NetApp S3 storage backend for Django. |
| **12** | `redis-py` | W1D / 2D | **On conda-forge** | `conda-forge/redis-py-feedstock` | N/A | Managed Redis client for Django `RedisCache` and Superset. |
| **13** | `python-kubernetes` | W1D | **On conda-forge** | `conda-forge/python-kubernetes-feedstock` | N/A | Read-only K8s API client for Django live package inventory. |
| **14** | `dulwich` | W1E (Opt) | **On conda-forge** | `conda-forge/dulwich-feedstock` | N/A | Pure-Python Git Smart HTTP engine for Zero-DBA PG Git Remote. |
| **15** | `pygit2` | W1E (Opt) | **On conda-forge** | `conda-forge/pygit2-feedstock` | N/A | Optional `libgit2` Python bindings for Zero-DBA PG Git Remote. |
| **16** | `jupyterhub` | W2A | **On conda-forge** | `conda-forge/jupyterhub-feedstock` | N/A | Multi-user Hub (`>=6.3,<7`). |
| **17** | `jupyterhub-singleuser` | W2A | **On conda-forge** | `conda-forge/jupyterhub-feedstock` | N/A | Thin singleuser notebook server (`>=6.3,<7`). |
| **18** | `configurable-http-proxy` | W2A | **On conda-forge** | `conda-forge/configurable-http-proxy-feedstock` | N/A | Split CHP Deployment using same `wave2a-jupyterhub` image. |
| **19** | `oauthenticator` | W2A | **On conda-forge** | `conda-forge/oauthenticator-feedstock` | N/A | Generic Corporate OIDC (`GenericOAuthenticator`, `>=17.6`). |
| **20** | `jupyterhub-kubespawner` | W2A | **On conda-forge** | `conda-forge/jupyterhub-kubespawner-feedstock` | N/A | Spawns `workload-runner` pods in `platform-compute`. |
| **21** | `jhub-apps` | W2A | **Local-src (`src/jhub-apps`)** | `conda-forge/jhub-apps-feedstock` | Source: `https://github.com/nebari-dev/jhub-apps` | Vendored for UI/branding control; also on `conda-forge`. |
| **22** | `jupyterlab-jhub-apps` | W2A | **Local-src (`src/jupyterlab-jhub-apps`)** | None | PyPI: `jupyterlab-jhub-apps` / `nebari-dev/jupyterlab-jhub-apps` | JupyterLab toolbar extension for `jhub-apps`. |
| **23** | `nebari-jupyterhub-theme` | W2A | **Local-src (`src/nebari-jupyterhub-theme`)** | None | Source: `https://github.com/nebari-dev/nebari-jupyterhub-theme` | Branded JupyterHub Jinja/CSS theme. |
| **24** | `jupyterlab` | W2A | **On conda-forge** | `conda-forge/jupyterlab-feedstock` | N/A | Interactive notebook UI (`>=4.3`). |
| **25** | `ipykernel` | W2A | **On conda-forge** | `conda-forge/ipykernel-feedstock` | N/A | Base Python kernel in slim singleuser image. |
| **26** | `jupyterlab-git` | W2A | **On conda-forge** | `conda-forge/jupyterlab-git-feedstock` | N/A | Sidebar Git UI for GitHub Enterprise & Zero-DBA PG Git Remote. |
| **27** | `nbdime` | W2A | **On conda-forge** | `conda-forge/nbdime-feedstock` | N/A | Visual Jupyter notebook diff and merge tool. |
| **28** | `nbstripout` | W2A | **On conda-forge** | `conda-forge/nbstripout-feedstock` | N/A | Auto-strips notebook outputs and secrets before Git commit. |
| **29** | `boto3` | W2A | **On conda-forge** | `conda-forge/boto3-feedstock` | N/A | NetApp S3 SDK for notebooks and pipelines. |
| **30** | `s3fs` | W2A | **On conda-forge** | `conda-forge/s3fs-feedstock` | N/A | Fsspec NetApp S3 filesystem interface for pandas/polars. |
| **31** | `httpx` | W2A / 2B | **On conda-forge** | `conda-forge/httpx-feedstock` | N/A | Internal HTTP client for Nebi, Airflow, and AutoSys proxy. |
| **32** | `psycopg2` | W1–W2 | **On conda-forge** | `conda-forge/psycopg2-feedstock` | N/A | Managed PostgreSQL TLS driver across all Python workloads. |
| **33** | `cryptography` | W2B / 2D | **On conda-forge** | `conda-forge/cryptography-feedstock` | N/A | Fernet key encryption and TLS primitives. |
| **34** | `apache-airflow` | W2B | **On conda-forge** | `conda-forge/airflow-feedstock` | N/A | **CVE-patched minimum `>=3.4.1,<4`.** |
| **35** | `apache-airflow-providers-cncf-kubernetes` | W2B | **On conda-forge** | `conda-forge/apache-airflow-providers-cncf-kubernetes-feedstock` | N/A | **Fixes `CVE-2026-49298` (CVSS 8.8); pin `>=10.17.0`.** |
| **36** | `apache-airflow-providers-fab` | W2B | **On conda-forge** | `conda-forge/apache-airflow-providers-fab-feedstock` | N/A | **Fixes Dec 2026 OIDC/token CVEs; pin `>=3.11.2`.** |
| **37** | `apache-airflow-providers-openlineage` | W2B | **On conda-forge** | `conda-forge/apache-airflow-providers-openlineage-feedstock` | N/A | Emits OpenLineage JSONL events to NetApp S3 (`>=2.21.2`). |
| **38** | `apache-airflow-providers-amazon` | W2B | **On conda-forge** | `conda-forge/apache-airflow-providers-amazon-feedstock` | N/A | `S3DagBundle` and remote S3 task logs on NetApp S3. |
| **39** | `apache-airflow-providers-postgres` | W2B | **On conda-forge** | `conda-forge/apache-airflow-providers-postgres-feedstock` | N/A | Managed PostgreSQL hooks/operators for DE & Superset views. |
| **40** | `apache-superset` | W2D | **Hybrid PyPI (JFrog)** | `conda-forge/superset-feedstock` *(stale)* | PyPI: `apache-superset==6.1.0` via JFrog PyPI | Pulled via Pixi `[pypi-dependencies]` (ADR-08). |
| **41** | `authlib` | W2D | **On conda-forge** | `conda-forge/authlib-feedstock` | N/A | Generic Corporate OIDC client inside Superset 6.1.0. |
| **42** | `gunicorn` | W2D | **On conda-forge** | `conda-forge/gunicorn-feedstock` | N/A | WSGI server for Superset 6.1.0. |
| **43** | `gevent` | W2D | **On conda-forge** | `conda-forge/gevent-feedstock` | N/A | Async worker class for Gunicorn. |
| **44** | `celery` | W1 / 2D | **On conda-forge** | `conda-forge/celery-feedstock` | N/A | Async task worker for Django (`/1`) and Superset (`/2`). |
| **45** | `pyarrow` | W2D | **On conda-forge** | `conda-forge/arrow-cpp-feedstock` | N/A | Native Arrow serialization for Superset. |
| **46** | `pillow` | W2D | **On conda-forge** | `conda-forge/pillow-feedstock` | N/A | Native image dependency for Superset. |
| **47** | `nebari-frames` | W3A | **Local-src (`src/nebari-frames`)** | None | Source: `https://github.com/nebari-dev/nebari-frames` | Wave 3A follow-on successor to `skillsctl` with MCP. |
| **48** | `provenance-collector` | W3B | **Local-src (`src/provenance-collector`)** | None | Source: `https://github.com/nebari-dev/provenance-collector-pack` | Wave 3B follow-on namespace SBOM scanner. |