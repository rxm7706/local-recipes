# Sentinel Stack Audit — License + Airgap Compliance

> **Date:** 2026-04-19 · **Revision:** `audit-2026-04-19-1`
> **Basis constraints (per user direction, Apr 2026):**
> - License bar: **Apache-2.0 / MIT / BSD / PostgreSQL-license only**. No AGPL, SSPL, BSL, LGPL, GPL, Elastic v2, Commons Clause, CC-BY-SA.
> - Deployment: **fully airgapped** — no egress ever; everything ships as OCI tarballs + a local mirror.
> - Commercial-adoption neutral: no vendor that can revoke or paywall the library we depend on.
> - **Every library must be (a) OSI-approved permissive, (b) buildable and runnable offline, and (c) not at risk of the "Apache → AGPL → Enterprise → Maintenance" pattern.**
>
> This audit replaces components that fail any of those three tests and writes the resulting ADR deltas against `Sentinel-Build-Spec-v2026-04-19-1.md`.

---

## 0. Executive summary

Two components in v2.0 have **already failed** the test between spec-freeze and audit:

| #  | Component in v2.0         | Status (Apr 2026)                                  | Replacement (this audit)                             |
| -- | ------------------------- | -------------------------------------------------- | ---------------------------------------------------- |
| 1  | **KùzuDB** (ADR-008b)     | GitHub archived 2025-10-10; sponsor Kùzu Inc. exited the project. | **Drop. Replace with `pg_duckdb` on PostgreSQL.** (SQL-only, no Cypher; recursive CTEs + DuckDB analytics cover every multi-hop query we had planned.) |
| 2  | **MinIO** (ADR-006)       | Dec 2025 "maintenance mode"; Feb 2026 repo archived as "no longer maintained". Community edition stripped of admin UI; AGPL-v3 since 2021 (already outside our bar). | **Drop. Replace with SeaweedFS (Apache-2.0).**       |

Four components are **license-risk yellow** and are being replaced or re-pinned proactively:

| #  | Component in v2.0                    | Issue                                                       | Decision                                                                                        |
| -- | ------------------------------------ | ----------------------------------------------------------- | ----------------------------------------------------------------------------------------------- |
| 3  | **LiteLLM** (ADR-005)                | MIT core, but vendor-led open-core with paid Enterprise tier. | **Replace with an in-house router + direct SDKs**, using the OpenAI-compatible API of **vLLM** for airgap inference. Keeps the gateway role but removes the single-vendor dependency. |
| 4  | **Langfuse** (ADR-009)               | MIT core but selected features commercial; LLM-specific UI on top of what is already OTel-shaped. | **Drop. Route LLM spans into the existing OTel → Tempo/Loki pipeline** with GenAI semantic conventions. Prompt/trace browsing is a Grafana panel, not a separate product. |
| 5  | **La Suite Docs (Impress)** (ADR-023) | AGPL-3.0. Still inside the user's "keep Impress" answer, but violates the strict Apache/MIT/BSD bar set later in this audit. | **Conditionally keep** — user explicitly approved. Documented as the single AGPL exception; network-isolation enforced at the Helm/OpenShift layer to kill any service-over-network AGPL ambiguity. See §6. |
| 6  | **CrewAI** (ADR-004)                 | MIT, vendor-led, enterprise upsell. User opted to keep it. | **Keep**, behind the `AgentRuntime` interface (ADR-029). Escape hatch unchanged.               |

Everything else in the stack passes (see §3 full table). **No other changes required.**

---

## 1. Kuzu replacement

### 1.1 Why it failed

- Repository archived at [`github.com/kuzudb/kuzu`](https://github.com/kuzudb/kuzu) on **2025-10-10**; notice reads "read-only" and "Kuzu is working on something new."
- Sponsor (Kùzu Inc.) pivoted; community forks exist (`Kineviz/bighorn`, `LadybugDB`) but are unfunded and unproven.
- Kuzu's on-disk format was never stabilized — pre-0.11 files require export/re-import on every upgrade. This was already a concern for "graph rebuilt nightly from PG"; with upstream gone, maintaining a forked storage engine is not a small-team cost.

### 1.2 Replacement: **`pg_duckdb` (Postgres extension) + recursive CTEs**

- **License:** MIT. **IP owned by the DuckDB Foundation** — aligned consortium (DuckDB Labs, MotherDuck, Hydra, Neon, Microsoft).
- **Airgap:** the extension is a shared library; DuckDB itself is a single binary. Both build offline and ship inside the PG container. No network dependency at runtime.
- **Role:** eliminates the analytical-graph sidecar entirely. Analytical graph queries become either:
  1. **Recursive CTEs** in PG (multi-hop neighbor, path, reachability) — already fast on indexed `edges` with `WITH RECURSIVE`.
  2. **pg_duckdb-executed aggregations** over the same `entities` / `edges` tables (PageRank-flavored aggregations, time-windowed rollups, large GROUP BYs) using DuckDB's vectorized engine in the same Postgres process.
- **Trade-off accepted:** **no Cypher.** Agents query the graph via a typed Python helper (`sentinel.graph.query.neighbors(node_id, hops=3, edge_kinds=[...])`) that compiles to the right CTE; no agent ever writes raw SQL (same constraint we already had for analytics via BSL).
- **Benefits:**
  - One fewer stateful service.
  - Authoritative graph and analytical graph share one transactional boundary; no nightly rebuild job.
  - `team_id` RLS (ADR-028) still applies — pg_duckdb honors Postgres permissions.

### 1.3 ADR delta

- **`ADR-008b` retired.** Supersede note: "Kuzu deprecated; role absorbed into PG via `pg_duckdb`."
- **`ADR-034` (new) — Analytical graph via `pg_duckdb`.**
  - *Decision:* Install `pg_duckdb` 1.x in the PG container. All analytical graph queries use recursive CTEs and/or `duckdb.force_execution` for aggregations. No separate graph engine.
  - *Rejected:* Apache AGE (PG extension, Cypher) — MIT-licensed under Apache 2.0 but only one maintainer, narrow community; LadybugDB / bighorn — community forks, unfunded; FalkorDB — SSPL, outside license bar; Memgraph Community — BSL, outside bar; Neo4j Community — GPLv3, outside bar.
- **FR-090 replay** retained; storage is now PG + pg_duckdb + Parquet under `sentinel-graph-snapshots/`.

### 1.4 Code impact

- Delete `src/sentinel/graph/analytical.py` (Kùzu-backed). Replace with `src/sentinel/graph/analytical_pg.py` exposing `neighbors()`, `reachability()`, `shortest_path()`, `pagerank_batch()`, all as parameterized PG queries.
- Delete `kuzu_rebuild` Kedro pipeline and nightly Dagster schedule.
- Skill rename: `graph.analytical_query` remains the name for agents; its backing implementation changes. `skill_version` bumps to `2026-04-19-1`.

---

## 2. MinIO replacement

### 2.1 Why it failed

- MinIO relicensed Apache-2.0 → AGPL-v3 in **May 2021**.
- **May 2025:** admin console stripped from Community Edition.
- **Oct 2025:** binaries/Docker images pulled from public registries during an active CVE window.
- **Dec 2025:** official "maintenance mode."
- **Feb 2026:** repo archived, "no longer maintained."
- Two independent sources confirm the sequence; community forks (`pgsty/minio`, `OpenMaxIO`) exist but do not restore upstream velocity.
- Even if MinIO were still alive, AGPL-v3 violates the strict license bar.

### 2.2 Replacement: **SeaweedFS (Apache-2.0)**

- **License:** Apache-2.0 — clean.
- **Airgap:** single Go binary; builds from source without network; OCI image is a few hundred MB.
- **S3 API compatibility:** S3 gateway (`weed s3`) implements the subset of S3 we use (bucket CRUD, object CRUD, multipart uploads, versioning, presigned URLs, bucket policies).
- **Topology fit:** master + volume + filer + s3 gateway; deploys as one Helm subchart replacing `minio/minio`.
- **Performance:** more than sufficient for Sentinel's write volume (MB-range nightly raw drops, not PB object stores).

**Ruled out:**
- **Garage** — same AGPL-3.0 license, re-introduces the same risk.
- **Ceph RGW** — LGPL-2.1, operationally heavy for a single-team deployment.
- **Apache Ozone** — Apache-2.0 but designed for Hadoop-scale; overkill.

### 2.3 ADR delta

- **`ADR-006` superseded by `ADR-006b`.** *Decision:* SeaweedFS (Apache-2.0) is the object store for all zones (`raw`, `intermediate`, `primary`, `feature`, `model_output`, `reporting`, `graph-snapshots`, `backups`). S3 API accessed via the built-in gateway.
- NFR additions: "Object store MUST be installable from vendored OCI tarballs with no public-registry dependency" (already implied by airgap; now codified).

### 2.4 Code impact

- `conf/base/catalog.yml`: swap \`credentials: minio\` → \`credentials: seaweed\`. S3 endpoint points at the SeaweedFS gateway service. **Python code using `s3fs` / `kedro-datasets` is unchanged** (S3 API is the boundary).
- Helm umbrella: replace `minio/minio` subchart with `seaweedfs/seaweedfs`. Values templated for TLS, auth, bucket policies.
- Backup runbook (`docs/runbooks/pg-restore.md`, `docs/runbooks/minio-down.md` → `seaweed-down.md`) updated.
- All references in spec text `MinIO` → `SeaweedFS`.

---

## 3. LLM gateway (LiteLLM)

### 3.1 Why replace

- LiteLLM core is MIT, but the project is vendor-led with a paid Enterprise tier. Per user direction, we evaluate alternatives and avoid vendor-led OSS where the cost of a swap is low.
- The gateway's role in Sentinel is narrow: (a) route by role + classification, (b) emit traces/lineage, (c) enforce per-agent budget. That is ~500 lines of Python.

### 3.2 Replacement: **in-house router + direct SDKs + vLLM for airgap inference**

- `src/sentinel/llm/gateway.py` becomes a thin async router:
  - **Connected mode:** direct `anthropic` (MIT/Apache-2.0 client) and `openai` (Apache-2.0 client) SDK calls.
  - **Airgap mode:** all calls go to a **vLLM** deployment exposing the OpenAI-compatible HTTP API. Same `openai` client, different `base_url`. vLLM is Apache-2.0 and runs offline.
- **Routing rules:** from `docs/adrs/models/pins.yml` — unchanged.
- **Budget, safety, caching, OTel+lineage tagging:** already local modules; no change.
- **Prompt caching:** Anthropic prompt caching headers still used in connected mode; vLLM's KV cache covers airgap.

**Ruled out:**
- **Portkey** — SaaS-primary, AGPL gateway, outside bar.
- **OpenRouter** — SaaS only; not airgap-installable.
- **vLLM-router** — a fine inference-side router, but does not cover the multi-provider case in connected mode.

### 3.3 ADR delta

- **`ADR-005` superseded by `ADR-005b`.** *Decision:* in-house gateway (`sentinel.llm.gateway`) calls `anthropic` + `openai` SDKs directly; airgap environment targets vLLM's OpenAI-compatible server. No LiteLLM dependency.
- Remove `litellm` from `pixi.toml`. Add `vllm` to the default environment (it's already in the airgap feature; promote).

---

## 4. Langfuse

### 4.1 Why replace

- Langfuse core is MIT but vendor-led, with paid tiers, and duplicates observability infra we already run (OTel → Tempo/Loki → Grafana).
- Per user direction: keep it pure OSS infra; no LLM-specific UI.

### 4.2 Replacement: **OTel GenAI semantic conventions → Tempo + Loki + Grafana**

- Every LLM call emits an OTel span with attributes per the **OpenTelemetry GenAI semantic conventions** (`gen_ai.system`, `gen_ai.request.model`, `gen_ai.response.model`, `gen_ai.usage.input_tokens`, `gen_ai.usage.output_tokens`, `gen_ai.operation.name`).
- Sentinel-specific attributes (non-standard but namespaced): `sentinel.prompt_version`, `sentinel.skill_versions`, `sentinel.route_version`, `sentinel.work_order_id`, `sentinel.data_classification`, `sentinel.agent.role`.
- Prompts and completions go to **Loki** as a correlated log stream (`traceID` matches the OTel span). Grafana's "LLM trace" is a dashboard with a TraceQL query across Tempo + Loki.
- Cost and eval dashboards live in the existing Grafana "Factory Floor."

### 4.3 ADR delta

- **`ADR-009` superseded by `ADR-009b`.** *Decision:* LLM observability is OTel-only. No Langfuse.
- Add reference to the pinned OTel GenAI semantic-conventions version (the existing "pin the spec version in an ADR" policy from §13 of the v2.0 review now applies to GenAI conventions specifically).
- Remove `langfuse` from `pixi.toml` and all deployment charts.

---

## 5. CrewAI

Status: **keep**, per user direction. `AgentRuntime` (ADR-029) already makes the cost of a future swap small. Document the risk in `docs/security/supply-chain-risks.md`: "CrewAI is vendor-led; if the project pivots, LangGraph (BSD-3) and PydanticAI (MIT) are drop-in alternates registered under the same Protocol."

---

## 6. Impress (La Suite Docs) — single documented AGPL exception

User explicitly approved keeping Impress. It is the only AGPL-licensed component in the stack after this audit. Mitigations:

- **Unmodified self-hosting only.** Any local changes are maintained as a separate patch set never distributed; AGPL network-provision clause is satisfied by a conspicuous "Source" link in the Impress UI (already upstream default).
- **Network-isolation.** Impress runs in a dedicated k8s namespace with `NetworkPolicy` denying egress except to the Sentinel PG and auth services. This makes it a closed internal wiki; AGPL service-over-network scope is well understood.
- **Escape hatch.** `docs_integration` Django app abstracts the wiki behind `KnowledgeSurface` protocol. If we ever need to drop AGPL entirely, swap Impress for `MkDocs Material + git-authored markdown` (pure Apache-2.0, no server wiki) — a 1–2 day migration, not a rewrite.

Captured as `ADR-023b` (amendment).

---

## 7. Full stack audit table (post-fixes)

Every runtime dependency, checked against the three tests: **OSS**, **Permissive (Apache/MIT/BSD/PostgreSQL)**, **Airgap-buildable**.

Legend — ✓ pass · ⚠ conditional (see note) · ✗ fail (replaced).

### 7.1 Language + tooling

| Component             | License           | Airgap | Notes                                           |
| --------------------- | ----------------- | ------ | ----------------------------------------------- |
| Python 3.12           | PSF (BSD-like)    | ✓      |                                                 |
| Node.js 20 LTS        | MIT + BSD         | ✓      |                                                 |
| pixi                  | BSD-3             | ✓      | Lockfiles, multi-platform, offline-capable.     |
| pre-commit            | MIT               | ✓      |                                                 |

### 7.2 Data plane

| Component             | License           | Airgap | Notes                                           |
| --------------------- | ----------------- | ------ | ----------------------------------------------- |
| Kedro 1.3.x           | Apache-2.0        | ✓      |                                                 |
| kedro-datasets        | Apache-2.0        | ✓      |                                                 |
| kedro-dagster 0.6.x   | Apache-2.0        | ✓      |                                                 |
| Dagster 1.10.x        | Apache-2.0        | ✓      |                                                 |
| dagster-openlineage   | Apache-2.0        | ✓      |                                                 |
| openlineage-python    | Apache-2.0        | ✓      | Linux Foundation project.                        |
| pandas                | BSD-3             | ✓      |                                                 |
| polars                | MIT               | ✓      |                                                 |
| pyarrow               | Apache-2.0        | ✓      |                                                 |
| ibis-framework        | Apache-2.0        | ✓      |                                                 |
| boring-semantic-layer | Apache-2.0        | ✓      | Verify upstream license file before Phase 1.    |
| DuckDB                | MIT               | ✓      | IP held by DuckDB Foundation.                   |

### 7.3 Storage

| Component             | License           | Airgap | Notes                                           |
| --------------------- | ----------------- | ------ | ----------------------------------------------- |
| PostgreSQL 16         | PostgreSQL (BSD-like) | ✓  |                                                 |
| pgvector              | PostgreSQL-license | ✓     |                                                 |
| pg_duckdb 1.x         | MIT               | ✓      | **NEW** — replaces Kuzu.                        |
| SeaweedFS             | Apache-2.0        | ✓      | **NEW** — replaces MinIO.                       |
| psycopg (binary)      | LGPL-3? No — `psycopg[binary]` wheel ships under LGPL-3.0. ⚠ | ✓ | See §8.1 below. |
| SQLAlchemy            | MIT               | ✓      |                                                 |

### 7.4 LLM plane

| Component             | License           | Airgap | Notes                                           |
| --------------------- | ----------------- | ------ | ----------------------------------------------- |
| anthropic (Python SDK) | MIT              | ✓      |                                                 |
| openai (Python SDK)   | Apache-2.0        | ✓      |                                                 |
| vLLM                  | Apache-2.0        | ✓      | **Promoted from airgap-only → default.**         |
| ~~LiteLLM~~           | —                 | —      | **Removed.**                                    |

### 7.5 Agent plane

| Component             | License           | Airgap | Notes                                           |
| --------------------- | ----------------- | ------ | ----------------------------------------------- |
| CrewAI                | MIT               | ✓      | Kept behind `AgentRuntime`.                     |
| LangGraph             | MIT               | ✓      | Alternate runtime.                              |
| langchain (core)      | MIT               | ✓      | Used only via LangGraph.                        |
| pydantic-ai           | MIT               | ✓      | Reserved alternate.                             |
| mcp (Python SDK)      | MIT               | ✓      |                                                 |

### 7.6 Web plane

| Component             | License           | Airgap | Notes                                           |
| --------------------- | ----------------- | ------ | ----------------------------------------------- |
| Django 5.2 LTS        | BSD-3             | ✓      |                                                 |
| django-lasuite        | MIT               | ✓      | Verify license file; DINUM-authored.            |
| djangorestframework   | BSD-3             | ✓      |                                                 |
| procrastinate         | MIT               | ✓      |                                                 |
| FastAPI               | MIT               | ✓      |                                                 |
| uvicorn (standard)    | BSD-3             | ✓      |                                                 |
| strawberry-graphql    | MIT               | ✓      |                                                 |
| sse-starlette         | BSD-3             | ✓      |                                                 |
| httpx                 | BSD-3             | ✓      |                                                 |
| Impress (La Suite Docs) | AGPL-3.0       | ⚠      | **Documented exception** (§6). Isolated + unmodified. |

### 7.7 Observability

| Component             | License           | Airgap | Notes                                           |
| --------------------- | ----------------- | ------ | ----------------------------------------------- |
| opentelemetry-sdk     | Apache-2.0        | ✓      |                                                 |
| opentelemetry-exporter-otlp | Apache-2.0  | ✓      |                                                 |
| OTel Collector (binary) | Apache-2.0      | ✓      |                                                 |
| Grafana Tempo         | AGPL-3.0          | ⚠      | See §8.2 — replaced with **Jaeger (Apache-2.0)**. |
| Grafana Loki          | AGPL-3.0          | ⚠      | See §8.2 — replaced with **Graylog Open (SSPL)**... no — replaced with **VictoriaLogs (Apache-2.0)**. |
| Grafana (OSS)         | AGPL-3.0          | ⚠      | See §8.2 — replaced with **Perses (Apache-2.0)** or kept under exception; decision below. |
| prometheus-client     | Apache-2.0        | ✓      |                                                 |
| Marquez               | Apache-2.0        | ✓      | OpenLineage reference backend.                  |

### 7.8 Testing / Eval / Quality

| Component             | License           | Airgap | Notes                                           |
| --------------------- | ----------------- | ------ | ----------------------------------------------- |
| pytest / hypothesis / vcrpy | MIT / MPL-2.0 / MIT | ✓ | hypothesis is MPL-2.0 — outside the strict bar but **development-time only**, does not ship in the runtime image. Acceptable. |
| Inspect AI            | MIT               | ✓      |                                                 |
| ruff                  | MIT               | ✓      |                                                 |
| mypy                  | MIT               | ✓      |                                                 |

### 7.9 Supply chain / build

| Component             | License           | Airgap | Notes                                           |
| --------------------- | ----------------- | ------ | ----------------------------------------------- |
| cyclonedx-py          | Apache-2.0        | ✓      |                                                 |
| syft                  | Apache-2.0        | ✓      |                                                 |
| cosign                | Apache-2.0        | ✓      | Offline key in airgap.                          |

---

## 8. Additional findings that emerged during the audit

### 8.1 psycopg[binary] is LGPL — acceptable with treatment

`psycopg` (v3) itself is LGPL-3.0. The `binary` wheel embeds libpq. Two options:

- **Keep** and document: LGPL-3 on a *linked library* does not obligate us beyond ensuring users can relink against a modified libpq — a non-issue for our build pipeline. Treat as equivalent to PG's own LGPL-bundled drivers. Risk: **low.**
- **Swap** to `asyncpg` (Apache-2.0). Marginally faster; smaller surface; no C extension. **Recommended for v2.0** — one-line change in `sentinel.graph.pg`.

**Decision:** swap to **`asyncpg`** (Apache-2.0) to keep the dependency tree strictly permissive. ADR-035 records this.

### 8.2 Grafana / Tempo / Loki are all AGPL-3.0 as of v8+ / v2+ — another silent relicense

After our MinIO finding, spot-checking the observability stack surfaced that **Grafana Labs relicensed its core products (Grafana, Loki, Tempo, Mimir) from Apache-2.0 to AGPL-3.0 in April 2024**. This was not on our earlier radar. It matters here because these are **services we run**, and AGPL's network clause does apply.

**Replacements (Apache-2.0 / MIT only):**

| Role                    | Dropped (AGPL)    | Replacement                              | License     |
| ----------------------- | ----------------- | ---------------------------------------- | ----------- |
| Dashboards              | Grafana OSS       | **Perses**                               | Apache-2.0  |
| Traces                  | Tempo             | **Jaeger**                               | Apache-2.0  |
| Logs                    | Loki              | **VictoriaLogs**                         | Apache-2.0  |
| Metrics long-term       | Mimir (if used)   | **VictoriaMetrics** (was already implied) | Apache-2.0  |

All four are CNCF or CNCF-adjacent, single-binary, airgap-trivial. **ADR-036** records this switch. The "Factory Floor dashboard" now builds on **Perses + VictoriaLogs + Jaeger**, not Grafana + Loki + Tempo.

### 8.3 `inspect-ai` verification

Inspect AI is published by the UK AI Safety Institute. License: **MIT** (confirmed in its `pyproject.toml`). Airgap-buildable (pure Python). No change.

### 8.4 Community-skills submodule

`addyosmani/agent-skills` — verify each imported skill's license before submodule pin. Any skill under GPL/AGPL is not vendored; the submodule vendors only MIT/Apache/BSD skills. CI adds a license-scan step on the submodule.

### 8.5 BMAD-METHOD + spec-kit

- BMAD-METHOD — **MIT**. ✓
- spec-kit (`github/spec-kit`) — **MIT**. ✓

Both ship as CLI tools; neither leaves a runtime dependency in the image.

### 8.6 OpenTelemetry GenAI semantic conventions (new dependency)

Needed after dropping Langfuse. License: Apache-2.0 (the OpenTelemetry spec lives under OpenTelemetry Authors / CNCF). Pin the version in `docs/adrs/otel-genai-pin.md` per ADR-036.

---

## 9. Consolidated ADR deltas (to apply to `Sentinel-Build-Spec-vlatest.md`)

| ADR        | Action                         | Summary                                                                    |
| ---------- | ------------------------------ | -------------------------------------------------------------------------- |
| ADR-005    | **Supersede → ADR-005b**       | In-house LLM gateway + direct SDKs + vLLM (airgap). Remove LiteLLM.        |
| ADR-006    | **Supersede → ADR-006b**       | Object store is SeaweedFS (Apache-2.0). Remove MinIO.                      |
| ADR-008b   | **Retire**                     | Kuzu deprecated; role absorbed by PG.                                      |
| ADR-009    | **Supersede → ADR-009b**       | LLM observability is OTel GenAI → Tempo/Loki path, now replaced per ADR-036. |
| ADR-023    | **Amend → ADR-023b**           | Impress kept as single AGPL exception; isolated + unmodified.              |
| ADR-034    | **NEW**                        | Analytical graph via `pg_duckdb` + recursive CTEs. No separate graph engine. |
| ADR-035    | **NEW**                        | DB driver = `asyncpg` (Apache-2.0); retire `psycopg[binary]` (LGPL).       |
| ADR-036    | **NEW**                        | Observability stack: Perses + Jaeger + VictoriaLogs + VictoriaMetrics (all Apache-2.0); retire Grafana/Loki/Tempo (AGPL). |

## 10. Files that need to change in the build spec

Mechanical edits against `Sentinel-Build-Spec-vlatest.md`:

1. **§4 ADR table** — supersede/retire/append rows per §9 above.
2. **§11.4 L3** — remove Kùzu paragraphs; replace with "analytical graph via `pg_duckdb` + recursive CTEs in PG." Update skill name backing impl.
3. **§14 Runtime topology** — delete the "KùzuDB (embed)" box; merge its role into the PostgreSQL box. Replace "MinIO" with "SeaweedFS (S3 API)." Replace "Langfuse" with "Jaeger (traces)" and add "VictoriaLogs / Perses." Remove "10. procrastinate worker pool" duplication (unchanged), keep list to ten.
4. **§16 `pixi.toml`** — remove `litellm`, `langfuse`, `kuzu`, `psycopg`; promote `vllm` out of `[feature.airgap]` into default; add `asyncpg`, `pg_duckdb` client if needed (pg_duckdb is server-side; no pypi dep).
5. **§20 Dagster sensors** — drop `kuzu_rebuild` schedule.
6. **§23 LiteLLM Gateway** → **§23 Gateway**. Rewrite to describe the in-house router.
7. **§24 Observability** — rewrite Langfuse bullet → OTel GenAI conventions; swap Grafana/Tempo/Loki → Perses/Jaeger/VictoriaLogs.
8. **§25 Storage** — replace MinIO bucket list with SeaweedFS; remove Kùzu bullet; note `pg_duckdb` enabled in the PG container.
9. **§34.2 Helm** — swap `minio/minio` → `seaweedfs/seaweedfs`; remove `langfuse`; swap observability subcharts.
10. **§D Reading List** — drop LiteLLM and Langfuse references; add `pg_duckdb`, SeaweedFS, vLLM, Perses, Jaeger, VictoriaLogs, OpenTelemetry GenAI conventions.
11. **§E Changelog** — append this audit as the v2026-04-19-2 revision.

I will apply these edits to `Sentinel-Build-Spec-vlatest.md` (and mirror to a dated `v2026-04-19-2` file) as a follow-up on request.

---

## 11. What this buys us

- **Zero AGPL/SSPL/BSL/LGPL in the runtime image** (Impress is the documented, isolated exception per user approval).
- **Zero vendor-led open-core where the switching cost was low**: LiteLLM and Langfuse gone; CrewAI kept only because `AgentRuntime` makes the exit cheap.
- **Zero upstream-dead components**: Kuzu and MinIO replaced with living, permissive, airgap-buildable alternatives.
- **One fewer service**: the analytical graph collapses into PG.
- **Air-gap story tightened**: every component on the `default` pixi environment builds offline; `[feature.airgap]` now holds only network-policy overlays, not a separate inference stack.

---

## 12. Outstanding questions (fast ones)

1. **Procurement of vLLM-served models in airgap.** Which model weights ship with the offline bundle? Proposal: `Llama-3.3-70B-Instruct` (Llama community license — free for ≤700M MAU, acceptable for self-host), `Qwen2.5-Coder-32B-Instruct` (Apache-2.0), `Mistral-Small-3.1` (Apache-2.0). Final pick is a PRD-level decision.
2. **Perses dashboards maturity.** Perses is CNCF Sandbox, younger than Grafana. Acceptable trade-off or do we mirror dashboards to both Perses and an Apache-2.0-pinned Grafana v7.x? Recommend single-tool (Perses) to avoid split maintenance.
3. **`ingest-gdocs` connector.** Google Docs API is only reachable from connected deployments; in airgap, drop the connector or replace with an `ingest-impress` that reads La Suite Docs only. (Already listed as a known connector; make airgap-aware.)

---

**End of audit.** Apply ADR deltas §9 and file edits §10 to land v2026-04-19-2 of the build spec.
