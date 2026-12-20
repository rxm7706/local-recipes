# Sentinel: The AI Software Factory

> **Consolidated Build Specification — v2.1**
> Date: 2026-04-19 · Revision: `v2026-04-19-2` · Status: Ready for Implementation · License: Apache-2.0
> Supersedes: `Sentinel-Build-Spec.md` (v1.0), `Sentinel-Build-Spec-Addendum-v1.1.md`, `Sentinel-Spec-v2.0-Review.md`, `Sentinel-Build-Spec-v2026-04-19-1.md` (v2.0)
> Folds in: `Sentinel-License-Airgap-Audit-v2026-04-19-1.md`, `Sentinel-WASM-Analysis-v2026-04-19-1.md`, `Sentinel-WASM-AllLocal-Addendum-v2026-04-19-1.md`, `Sentinel-WASM-Airgap-Install-v2026-04-19-1.md`
> Methodology: BMAD-METHOD v6.3.x · Spec format: spec-kit v0.x
> License bar (hard): **Apache-2.0 / MIT / BSD / PostgreSQL-license only**; one documented AGPL exception (Impress, §6 of audit, ADR-023b).

---

## How to read this document

This is a **spec**, not a tutorial. It is opinionated, argues for its choices, and states what is explicitly **not** in scope. Read top-to-bottom the first time; jump via the contents after.

Every decision should make one reader's first week faster, not slower: **the engineer who will run `pixi init` tomorrow morning and ship Phase 1 by the end of next quarter.**

### Contents

- **Part I — Manifesto** (§1 Problem, §2 Thesis, §3 Non-Goals, §4 ADRs 001–039)
- **Part II — BMAD Workflow** (§5–§10)
- **Part III — Reference Architecture** (§11 Layers, §12 Flows, §13 Five Agents, §14 Topology)
- **Part IV — Implementation Ready** (§15 Layout, §16 pixi.toml, §17 spec-kit, §18 Personas, §19 Kedro, §20 Dagster, §21 CrewAI, §22 LangGraph, §23 Gateway, §24 Observability, §25 Storage, §26 Django+Impress, §27 BSL, §28 Skills)
- **Part V — Ship It** (§29 Contracts, §30 Prompt/Model Versioning, §31 Eval-as-CI, §32 Threat Model, §33 Capacity/SLOs/DR, §34 CI/CD, §35 Rollout)
- **Part VI — WASM Branch** (§36 Overview, §37 Modes, §38 Adapters, §39 All-local, §40 Airgap Bundle & Install, §41 WASM Rollout)
- **Part VII — Appendices** (§A Glossary, §B Open Questions, §C Version Pins, §D Reading List, §E Changelog)

---

# PART I — MANIFESTO

## §1 The Problem

A software engineer in 2026 touches six tools in the first hour: git forge, IDE, chat, ticket tracker, wiki, CI dashboard. Each has its own auth, search, "project," and a half-broken AI feature bolted on in the last eighteen months. The knowledge the team actually runs on — the *why* of code X, the rejected tradeoffs, the 3am runbook — is scattered across those six tools, a dozen Slack threads, and whoever was on call.

Three things are wrong:

1. **Knowledge is lossy.** Every handoff drops context. The graph is there; nobody writes it down.
2. **AI makes it worse.** A copilot that can't see the graph hallucinates. Hallucination is a context problem, not a model problem.
3. **"Knowledge base" products solve the wrong problem.** They sell a better editor. The bottleneck is the round-trip, not the editor.

## §2 The Thesis

**Sentinel is a software factory, not a knowledge base.**

Four properties:

1. **The graph is the product.** Every artifact is a node, every reference an edge, compiled nightly from the tools the team already uses.
2. **The floor is agentic.** Five specialist agents (Analyst, Architect, Developer, QA, PO) each own one shift.
3. **The audit is the contract.** Every LLM call → OTel GenAI span; every data move → OpenLineage event; every story closed by a QA agent that cites its evidence.
4. **The spec is executable.** spec-kit drives the loop: spec → plan → tasks → code → review against the spec.

> **One line:** Sentinel turns your org's exhaust into a graph, routes work across it through five specialist agents, and produces auditable artifacts on a clock.

## §3 Non-Goals

1. **Not a chat UI.** The factory is not a chatbot.
2. **Not a general agent framework.** Five specific agents with five specific jobs.
3. **Not multi-tenant SaaS.** Single-tenant per deploy, multi-team per deploy (ADR-028).
4. **Not a replacement for your tools.** Sentinel reads; it does not replace.
5. **Not for prototyping.** Earns its keep when lost-context cost exceeds five-agent overhead.
6. **Not magic.** It catches drift and closes loops; it does not write the code for you.

## §4 Decisions on Record (ADRs)

Any future change is a new ADR number, not an edit. Superseded ADRs are marked `→ NNNb`.

| #    | Decision                                   | Chosen (current)                                                 | Notes                                                                                       |
| ---- | ------------------------------------------ | ---------------------------------------------------------------- | ------------------------------------------------------------------------------------------- |
| 001  | Package manager                            | **pixi**                                                         | Multi-language, reproducible lockfiles, task runner.                                         |
| 002  | Data orchestration                         | **Dagster 1.10.x**                                               | Software-defined assets.                                                                     |
| 003  | Pipeline framework                         | **Kedro 1.3.x**                                                  | Layered catalog matches L1–L3.                                                               |
| 004  | Agent orchestration (default)              | **CrewAI** behind `AgentRuntime`                                 | LangGraph alternate (§22).                                                                   |
| 005  | ~~LLM gateway (LiteLLM)~~                  | **→ 005b: in-house gateway + SDKs + vLLM**                        | Removes vendor-led dependency. See §23.                                                      |
| 005b | LLM gateway                                | **`sentinel.llm.gateway` + `anthropic`/`openai` SDKs + vLLM (airgap)** | Apache-2.0 + MIT only. No LiteLLM.                                                     |
| 006  | ~~Object store (MinIO)~~                   | **→ 006b: SeaweedFS**                                            | MinIO archived Feb 2026; was AGPL-v3 regardless. See §25.                                    |
| 006b | Object store                               | **SeaweedFS (Apache-2.0)**                                       | S3-compatible; single Go binary; airgap-trivial.                                             |
| 007  | Relational store                           | **PostgreSQL 16 + pgvector + `pg_duckdb`**                       | One DB for graph, audit, embeddings, analytics.                                              |
| 008  | Graph (system of record)                   | **pgvector + edge table in PG**                                  | Writes authoritative.                                                                        |
| 008b | ~~Analytical graph (KùzuDB)~~              | **Retired.** Absorbed into PG via `pg_duckdb` (ADR-034).         | Kùzu archived 2025-10-10.                                                                   |
| 009  | ~~LLM observability (Langfuse)~~           | **→ 009b: OTel GenAI semantic conventions**                      | Removes vendor-led duplicate of OTel infra.                                                  |
| 009b | LLM observability                          | **OTel GenAI → traces + logs pipeline (§24)**                    | Correlates with infra and lineage via one traceId.                                           |
| 010  | Infra observability                        | **OpenTelemetry**                                                | Open standard; one pipeline for infra, LLM, and app.                                         |
| 011  | Deployment                                 | **Helm → OpenShift**                                             | Dev: docker-compose. Prod: OpenShift.                                                        |
| 012  | CI                                         | **GitHub Actions**                                               |                                                                                              |
| 013  | Methodology                                | **BMAD-METHOD v6.3.x strict**                                    |                                                                                              |
| 014  | Spec format                                | **spec-kit**                                                     |                                                                                              |
| 015  | Test runner                                | **pytest + hypothesis**                                          | hypothesis MPL-2.0, dev-time only.                                                           |
| 016  | Agent eval harness                         | **Inspect AI**                                                   | MIT; gating in CI per ADR-031.                                                               |
| 017  | Machine front door                         | **FastAPI + GraphQL + MCP**                                      | Async + SSE.                                                                                 |
| 018  | Human docs source                          | **La Suite Docs (Impress)** — see 023b                           | Documented AGPL exception, isolated.                                                         |
| 019  | Machine docs                               | **Kedro viz + MkDocs Material**                                  |                                                                                              |
| 020  | Commit convention                          | **Conventional Commits**                                         |                                                                                              |
| 021  | Web framework (L5a)                        | **Django 5.2 LTS + `django-lasuite`**                            | LTS through Apr 2028.                                                                        |
| 022  | Machine surface (L5b)                      | **FastAPI sidecar mounted behind Django**                        |                                                                                              |
| 023  | Knowledge UI host                          | **Impress (see 023b)**                                           |                                                                                              |
| 023b | Impress — AGPL exception                   | **Unmodified; network-isolated; abstracted behind `KnowledgeSurface`** | Single documented AGPL component in the runtime image.                                 |
| 024  | Kedro ↔ Dagster glue                       | **`kedro-dagster` 0.6.x**                                        |                                                                                              |
| 025  | Semantic layer                             | **Boring Semantic Layer (BSL)**                                  | Ibis-powered; MCP-native.                                                                    |
| 026  | Agent skills packs                         | **`addyosmani/agent-skills` + private**                          | License-scanned on submodule pin.                                                            |
| 027  | Data lineage                               | **OpenLineage + Marquez**                                        | Column-level required on primary; lineage-verify CI gate.                                    |
| 028  | Tenancy                                    | **Single-tenant per deploy, multi-team**                         | `team_id` + RLS everywhere.                                                                  |
| 029  | Agent runtime as interface                 | **`AgentRuntime` Protocol**                                      | CrewAI, LangGraph, PydanticAI all implement.                                                 |
| 030  | Extension discovery                        | **Entry points + JSON-Schema-canonical contracts (§29)**          | Schema single-sources Python (Pydantic) and TS (Zod).                                        |
| 031  | Prompt & model versioning                  | **`prompt_version` / `skill_version` / `pins.yml` stamped on every trace** | Real replay.                                                                         |
| 032  | Background jobs                            | **procrastinate** (PG-backed)                                    | No Redis.                                                                                    |
| 033  | Cost budgeting                             | **Per-agent token-bucket with soft+hard caps**                    |                                                                                              |
| 034  | **NEW** — Analytical graph via `pg_duckdb` | **Recursive CTEs + DuckDB-in-PG; no separate graph engine**      | Replaces retired ADR-008b (Kùzu). SQL-only; agents use typed `graph.*` helpers.              |
| 035  | **NEW** — DB driver                        | **`asyncpg` (Apache-2.0)**                                       | Retires `psycopg[binary]` (LGPL).                                                            |
| 036  | **NEW** — Observability stack              | **Perses + Jaeger + VictoriaLogs + VictoriaMetrics**             | Replaces Grafana/Loki/Tempo (AGPL since Apr 2024).                                           |
| 037  | **NEW** — WASM parallel branch (experimental) | **Hybrid local-first build; shares contracts with server build** | Part VI.                                                                                     |
| 038  | **NEW** — All-local airgap WASM build      | **web-llm + transformers.js; `SENTINEL_AIRGAP=1` tree-shakes cloud SDKs** | Part VI §39.                                                                        |
| 039  | **NEW** — Split airgap bundle + `models.lock.json` | **App bundle (~50 MB) + Models bundle (3–25 GB); cosign-signed; internal mirror** | Part VI §40.                                                                         |

---

# PART II — THE BMAD WORKFLOW

(Unchanged from v2.0 — see prior revision for full text. Essentials:)

BMAD v6 has two phases:

- **Phase 1 (web):** Analyst → PM → Architect produces Project Brief, PRD, Architecture Document.
- **Phase 2 (IDE):** PO → SM → Dev → QA loop one story at a time.

Install: `npx bmad-method install`.

## §5–§10 summary (full text retained from v2.0)

- **§5 Analyst · Project Brief** — problem, primary/secondary/tertiary users, success metric (time-to-context 30d → 7d), secondary metrics, constraints (self-hostable, airgap-capable, Apache-2.0).
- **§6 PM · PRD** — vision, goals, 8 epics (E1 Ingestion, E2 Compile, E2.5 Semantic, E3 Audit, E4 Query, E5 Agents, E6 UI, E7 Observability, E8 Deployment), FRs (FR-001 idempotent, FR-014 drift, FR-031 <2s p95, FR-047 full tracing, FR-062 QA gate, FR-081 OpenLineage mandatory, FR-082 lineage wrapper, FR-090 replay), NFRs (NFR-001 repro, NFR-002 audit, NFR-003 secrets, NFR-004 airgap, NFR-005 WCAG 2.1 AA, NFR-006 RLS + classification routing, NFR-007 tenancy, NFR-008 cost caps, NFR-009 lineage completeness ≥98%, NFR-010 SBOM + cosign).
- **§7 Architect** — handoff to Part III.
- **§8 PO · Master Checklist & Sharding** — all items retained; adds "every extension has a `V1` contract", "every write-tool wraps `lineage.job_run`", "every persona/skill has a version pin".
- **§9 SM · Story template** — unchanged, carries `prompt_version` and `skill_versions` frontmatter.
- **§10 Dev & QA loop** — unchanged: SM → Dev → qa-gate → QA → PO.

---

# PART III — REFERENCE ARCHITECTURE

## §11 Layer Contracts

```
           ┌────────────────────────────────────────────────────────────┐
           │  L5b  Machine surface   (FastAPI, GraphQL, MCP)            │
           │  L5a  Human surface     (Django + django-lasuite + Docs)   │
           ├────────────────────────────────────────────────────────────┤
           │  L4   Agent floor       (CrewAI / LangGraph via AgentRuntime)│
           ├────────────────────────────────────────────────────────────┤
           │  L3   Graph             (PG + pg_duckdb, one engine)       │
           ├────────────────────────────────────────────────────────────┤
           │  L2.5 Semantic layer    (BSL on top of L3, Ibis, MCP)      │
           ├────────────────────────────────────────────────────────────┤
           │  L2   Compile           (Kedro pipelines)                  │
           ├────────────────────────────────────────────────────────────┤
           │  L1   Ingestion         (connectors → raw zone on SeaweedFS)│
           └────────────────────────────────────────────────────────────┘
```

### §11.1 L1 — Ingestion

**Purpose.** Pull from sources, write raw artifacts to SeaweedFS. Nothing else.

**Contract.** `sentinel.contracts.source.SourceV1` (frozen Pydantic; JSON-Schema-canonical per ADR-030).

**Connectors (v2.0).** `github`, `jira`, `slack`, `confluence`, `google_docs`, `docs_impress`.

**Guarantees.** Idempotent for any `(source, cursor)`; writes only to `raw/`; emits OTel span + OpenLineage `RunEvent` with schema facet; never logs a secret.

**Refuses.** Transform, graph write, LLM call.

### §11.2 L2 — Compile

Kedro layered zones: `raw → intermediate → primary → feature → model_output → reporting`. Every node emits OpenLineage with `columnLineage` on primary writes. Asset checks enforce row counts, null rates, PII tags.

### §11.3 L2.5 — Semantic Layer (BSL)

One way for agents to ask analytical questions. `semantic.call(model=..., measures=..., dims=..., range=...)`. Plans via Ibis → DuckDB over Parquet or PG for fresh data. Every call emits OpenLineage tying measure → column. Measures tagged `data_classification` drive gateway routing.

### §11.4 L3 — Graph

**Authoritative graph in PG** with `entities` and `edges` tables, HNSW vector index, RLS by `team_id` (NFR-007, ADR-028).

**Analytical graph is PG too** (ADR-034). `pg_duckdb` extension runs vectorized aggregations in the same PG process. Multi-hop queries use recursive CTEs (`WITH RECURSIVE`). Agents never write raw SQL — they call a typed helper:

```python
sentinel.graph.analytical.neighbors(node_id, hops=3, edge_kinds=[...])
sentinel.graph.analytical.reachability(src, dst, max_hops=5)
sentinel.graph.analytical.shortest_path(src, dst, weights="weight")
sentinel.graph.analytical.pagerank_batch(seeds=[...], damping=0.85, iters=20)
```

No separate graph service. No nightly Kùzu rebuild. One transactional boundary for authoritative + analytical.

### §11.5 L4 — Agent Floor

- `AgentRuntime` adapter (ADR-029): CrewAI default; LangGraph + PydanticAI registered alternates.
- `sentinel.llm.gateway` — in-house router (ADR-005b). Direct `anthropic`/`openai` SDKs in connected mode; vLLM OpenAI-compatible endpoint in airgap. ~500 LOC.
- `sentinel.llm.budget` — PG-backed token-bucket per `(agent, day)`; soft warns, hard pauses (NFR-008, ADR-033).
- `sentinel.safety.unwrap` — prompt-injection sanitizer at L1→L2 for ingested content.
- `sentinel.observability.lineage.job_run` — context manager every write-tool wraps through.
- `sentinel.observability.decisions` — typed `Decision` events for agent writes.

**Contract.** `sentinel.contracts.agent.AgentV1` (frozen Pydantic).

### §11.6 L5a — Human Surface

Django 5.2 LTS + `django-lasuite` + Impress (as `KnowledgeSurface`). OIDC via ProConnect / configured IdP. DRF for CRUD. procrastinate for background jobs (ADR-032). Impress runs in a dedicated k8s namespace with `NetworkPolicy` denying egress except to Sentinel PG and auth (ADR-023b).

### §11.7 L5b — Machine Surface

FastAPI sidecar behind Django: `/graphql`, `/mcp`, `/context/pr/{pr_id}` (<2s p95), SSE streams. W3C `traceparent` → OTel span → OpenLineage `RunEvent` correlated via facets.

---

## §12 The Three Flows

### §12.1 Ingestion Flow

```
sources ─► raw zone ─► Kedro (int → prm → feat → model_output) ─► PG entities/edges
                                                                ├► pg_duckdb refresh (analytical)
                                                                └► BSL models refresh (semantic)
```

Every hop emits OpenLineage. `lineage-verify` CI fails the PR on a missing event.

### §12.2 Audit Flow

Continuously: graph-drift check, PII auto-tagging (→ gateway routing), spec-drift check, eval gate (§31), weekly Analyst digest written to Docs.

### §12.3 Query Flow

Synchronous, <2s p95. No LLM in this path. Context cards are **precomputed** in Audit Flow; Query Flow only reads.

---

## §13 The Five Agents

| Agent     | Charter                                                | LLM route (see `pins.yml`)                           | Key tools                                                  |
| --------- | ------------------------------------------------------ | ---------------------------------------------------- | ---------------------------------------------------------- |
| Analyst   | Briefs, digests, decision summaries                    | `analyst` (Sonnet tier)                              | `graph.query`, `graph.analytical_query`, `semantic.call`, `docs.write`, `search.vector` |
| Architect | Architecture doc, ADR ledger, drift detection          | `architect` (Sonnet/Opus tier)                       | `graph.query`, `lineage.trace`, `adr.draft`, `docs.write`  |
| Developer | Implement SM stories; branch + commit + open PR        | `developer` (Sonnet/Opus tier)                       | `repo.read`, `repo.write` (branch-only, signed), `test.run`, `lint.run`, `graph.query` |
| QA        | Gate stories; attach evidence; refuse on incomplete AC | `qa` (Haiku tier)                                    | `repo.read`, `test.run`, `trace.read`, `lineage.read`, `docs.write` |
| PO        | Run checklist; shard PRD; mark done                    | `po` (Haiku tier)                                    | `docs.read`, `docs.write`, `story.update`                  |

Per-persona evals in `tests/evals/<role>_eval.py`; per-skill evals in `tests/evals/skills/<skill>.py`.

---

## §14 Runtime Topology

One dev host (docker-compose) and one production cluster (OpenShift, Helm). Same image set; different values files.

Ten deployments (post-audit):

1. Django + Impress + FastAPI sidecar
2. in-house LLM gateway + budget + safety
3. Agent worker pool (CrewAI / LangGraph / PydanticAI)
4. Dagster webserver + daemon
5. PostgreSQL 16 + pgvector + pg_duckdb
6. SeaweedFS (S3 gateway)
7. Marquez (OpenLineage backend)
8. OTel Collector + **Jaeger** (traces) + **VictoriaLogs** (logs) + **VictoriaMetrics** (metrics) + **Perses** (dashboards)
9. procrastinate worker pool
10. vLLM (default; airgap and connected)

Airgap = same image set; network-isolation overlay + local-only `pins.yml` routes.

---

# PART IV — IMPLEMENTATION READY

## §15 Repository Layout

```
sentinel/
├── pixi.toml
├── pixi.lock
├── pyproject.toml
├── bmm/                            # BMAD v6.3.x
├── docs/
│   ├── brief.md  prd/  architecture/
│   ├── adrs/                       # 0001 … 0039
│   │   └── models/pins.yml
│   ├── runbooks/                   # seaweed-down, pg-restore, poisoned-ingestion, agent-runaway-cost, ...
│   ├── ops/ capacity-plan.md  slos.yml
│   └── security/ threat-model.md
├── contracts/schema/*.json         # JSON Schema canonical (ADR-030)
├── conf/base/ catalog.yml  parameters.yml  logging.yml
├── src/sentinel/
│   ├── contracts/                  # generated Pydantic from JSON Schema
│   ├── ingest/                     # L1
│   ├── pipelines/                  # L2 — Kedro
│   ├── semantic/                   # L2.5 — BSL + MCP
│   ├── graph/
│   │   ├── pg.py                   # authoritative writes
│   │   ├── analytical.py           # pg_duckdb + recursive CTE helpers
│   │   ├── schema.sql  rls.sql
│   ├── agents/                     # L4 — runtime, personas, crews, skills, tools
│   ├── llm/ gateway.py budget.py routes.py cache.py
│   ├── safety/ unwrap.py classifier.py
│   ├── observability/ otel.py lineage.py decisions.py
│   ├── api/                        # L5b
│   └── web/                        # L5a
├── web/                            # WASM branch (§36–§41)
│   ├── package.json
│   └── src/
├── tests/ unit/ integration/ evals/ e2e/
├── infra/ docker-compose.yml  helm/sentinel/  openshift/
└── .github/workflows/
    ├── ci.yml
    ├── nightly.yml
    ├── release.yml
    ├── registry-verify.yml
    ├── wasm-build.yml              # ADR-037/038
    └── wasm-airgap-verify.yml      # ADR-039
```

## §16 `pixi.toml` (essentials — deltas from v2.0)

Removed: `litellm`, `langfuse`, `kuzu`, `psycopg`.
Promoted to default: `vllm`.
Added: `asyncpg`.
Observability swap: dashboards/traces/logs subcharts now **Perses / Jaeger / VictoriaLogs / VictoriaMetrics**.

Tasks retained: `dev-up`, `seed`, `doctor`, `lint`, `typecheck`, `test`, `qa-gate`, `registry-verify`, `lineage-verify`, `ingest-*`, `compile-graph`, `dagster-dev`, `web-migrate`, `web-run`, `api-run`, `procrastinate-worker`, `agent-run`, `agent-eval`, `agent-eval-gate`, `bmad-install`, `release`, `replay`.

Tasks added (from audit + WASM work):

- `db-extensions` — installs `pg_duckdb` into the PG container.
- `web-install`, `web-build`, `web-models-fetch`, `web-models-verify`, `web-bundle-app`, `web-bundle-models`, `airgap-verify` (§40.5).

Airgap feature now holds only NetworkPolicy overlays + local-only model pins (no separate inference stack — vLLM is default).

## §17 spec-kit Artifacts

Install: `uvx --from specify-cli specify init --here --ai claude`. Flow: `constitution → specify → plan → tasks → implement`; `/clarify` if ambiguous; `/analyze` before `implement`.

**Wiring to BMAD:** each BMAD story carries a `spec_id` pointing to a spec-kit spec.

## §18 Persona Markdowns

One markdown per role, under `src/sentinel/agents/personas/`. Frontmatter (ADR-031):

```yaml
---
role: analyst
prompt_version: 2026-04-19-2
skill_refs:
  - {name: graph.query,            version: 2026-04-19-1}
  - {name: graph.analytical_query, version: 2026-04-19-1}   # pg_duckdb-backed
  - {name: semantic.call,          version: 2026-04-12-1}
  - {name: search.vector,          version: 2026-04-05-1}
  - {name: docs.write,             version: 2026-04-02-1}
llm_route: analyst
data_classification: internal
budget:
  soft_tokens_per_day: 2_000_000
  hard_tokens_per_day: 4_000_000
---
# Analyst
You are Sentinel's Analyst. Charter: see §13.1 of the build spec...
```

The gateway reads frontmatter on every call; Langfuse-equivalent OTel attributes stamp `prompt_version`, `skill_versions[]`, `model_snapshot`, `route_version`. Replay re-loads the exact persona snapshot from git.

## §19 Kedro Pipelines

Under `src/sentinel/pipelines/`: `compile/`, `enrich/`, `embed/`, `graph_build/`, `reporting/`. Every node wraps through `sentinel.observability.lineage.job_run`. **No `kuzu_rebuild` pipeline** (retired with ADR-008b).

## §20 Dagster Code Locations

`kedro-dagster` auto-generates `definitions.py`. Sensors:

- `github_ingest_sensor` — 15 min tick.
- `drift_sensor` — fires Architect when graph asset-checks fail.
- `weekly_digest_schedule` — Mondays 08:00.
- `eval_nightly_schedule` — 03:00 UTC.

Retired: `kuzu_rebuild` schedule.

## §21 CrewAI Crew (default)

`factory_crew(wo)` assembles Analyst/Architect/Developer/QA/PO, sequential. Loaded through `AgentRuntime`.

## §22 LangGraph Alternate

`story-impl` WorkOrder type routes to a LangGraph StateGraph (`plan → implement → test → fix? → review`). Dispatcher chooses runtime via `RUNTIME_BY_WO`.

## §23 Gateway (ADR-005b)

`src/sentinel/llm/gateway.py` is a thin async router. No LiteLLM.

```python
async def complete(*, persona, messages, classification, wo_id, **kw):
    route = resolve_route(persona.llm_route, classification)   # from pins.yml
    await budget.acquire(persona.name, estimated_tokens=count_tokens(messages))
    with otel.genai_span(persona, route, wo_id, classification) as span:
        client = select_client(route)    # anthropic.AsyncClient | openai.AsyncOpenAI (base_url=vLLM in airgap)
        resp = await client.messages.create(model=route.model, messages=messages, **kw)
        span.set_attributes({
            "gen_ai.system":              route.system,
            "gen_ai.request.model":       route.model,
            "gen_ai.response.model":      resp.model,
            "gen_ai.usage.input_tokens":  resp.usage.input_tokens,
            "gen_ai.usage.output_tokens": resp.usage.output_tokens,
            "sentinel.prompt_version":    persona.prompt_version,
            "sentinel.skill_versions":    [s.version for s in persona.skill_refs],
            "sentinel.route_version":     route.version,
            "sentinel.work_order_id":     wo_id,
            "sentinel.data_classification": classification,
        })
        budget.settle(persona.name, actual_tokens=resp.usage.total_tokens, usd=resp.cost)
        return resp
```

Route resolution respects `data_classification`: `confidential` never leaves perimeter in non-airgap prod; airgap env routes everything to local vLLM.

## §24 Observability (ADR-009b, ADR-036)

- **OTel (infra + LLM + app):** FastAPI + Django + worker pool auto-instrumented; every `llm.complete` call spans per **OpenTelemetry GenAI semantic conventions**; Sentinel-namespaced attributes `sentinel.prompt_version`, `sentinel.skill_versions`, `sentinel.route_version`, `sentinel.work_order_id`, `sentinel.data_classification`, `sentinel.agent.role`.
- **Traces → Jaeger.** Apache-2.0.
- **Logs → VictoriaLogs.** Apache-2.0. Prompt/completion bodies correlate with trace via `traceID`.
- **Metrics → VictoriaMetrics.** Apache-2.0. (Already implied; now canonical.)
- **Dashboards → Perses.** Apache-2.0. "Factory Floor" panel = five agents' current work, queue depth, cost burn, last eval score, last lineage gate pass.
- **OpenLineage + Marquez:** every Kedro node and every write-tool emits `RunEvent`; `columnLineage` facet required for primary/feature writes; `traceparent` facet + `openlineage.run_id` span attr cross-link traces ↔ lineage.
- **Decisions channel:** separate from LLM traces; PG + VictoriaLogs.

OTel GenAI conventions version pinned in `docs/adrs/otel-genai-pin.md` (ADR-036).

## §25 Storage

- **SeaweedFS (ADR-006b):** `sentinel-raw`, `sentinel-intermediate`, `sentinel-primary`, `sentinel-feature`, `sentinel-model`, `sentinel-reporting`, `sentinel-graph-snapshots`, `sentinel-backups`. Versioning on.
- **PostgreSQL 16 + pgvector + `pg_duckdb`:** schemas `graph` (entities, edges, analytical via pg_duckdb), `audit` (decisions), `agents` (work_orders, artifacts, budget), `web` (Django), `procrastinate`. RLS on every content table. Driver: `asyncpg` (ADR-035).
- **Filesystem:** `docs/`, `conf/`, `src/` committed; `conf/local/` ignored.

Retired: MinIO bucket list, Kùzu bullet, psycopg driver.

## §26 Django + `django-lasuite` + Impress

- Django 5.2 LTS; `django-lasuite` wired for OIDC/ProConnect; `core` app with RLS-aware managers.
- `docs_integration` embeds Impress as iframe with SSO-passed auth.
- procrastinate worker: nightly digest compile, backups, SBOM on release, eval nightly fan-out.
- Impress is isolated (ADR-023b). Escape hatch: `KnowledgeSurface` protocol; swap to `MkDocs Material + git markdown` is a 1–2 day migration.

## §27 Boring Semantic Layer

Semantic models in `src/sentinel/semantic/models/*.yml`. Agents call `semantic.call(...)`; external tools via BSL MCP sidecar. Every call emits OpenLineage tying measure → columns.

## §28 Agent-Skills Composition

Personas reference skills by name + version. Runtime resolves from `src/sentinel/agents/skills/sentinel/` (private, versioned in-repo) then `src/sentinel/agents/skills/community/` (submodule → `addyosmani/agent-skills`, SHA-pinned, license-scanned on pin). Skill change = PR bumping `skill_version`; CI refuses personas referencing missing/wrong-version skills.

---

# PART V — SHIP IT

## §29 Extension Contracts & Registry (ADR-030 amended)

Every extension point is a **JSON-Schema-canonical** contract (`contracts/schema/*.json`), with Python Pydantic and TypeScript Zod models **generated** from it. Single source of truth. Points:

- `sentinel.sources`, `sentinel.agents`, `sentinel.skills`, `sentinel.tools`, `sentinel.llm_routes`, `sentinel.semantic_models`, `sentinel.lineage_emitters`.

Every `*V1` is `frozen=True`, `version: Literal["v1"]`. V2 requires new ADR, coexists with V1 ≥1 minor release with deprecation warning.

Third-party packages publish their own entry points.

**Registry CLI.** `pixi run sentinel registry list|show|verify`. `registry verify --target=wasm|server|both` (WASM adds airgap checks — no cloud-route references + `models.lock.json` present).

## §30 Prompt & Model Versioning (extended)

1. **Frontmatter pins** — `prompt_version` on every persona; `skill_version` on every skill. Pre-commit enforces bump on body change.
2. **Gateway stamps every call** — see §23.
3. **`docs/adrs/models/pins.yml`** — single source of truth. Now supports **two pin shapes**:

```yaml
# Cloud pin (server, connected mode):
analyst:
  current:  anthropic/claude-sonnet-4@2026-03-15
  previous: anthropic/claude-sonnet-4@2025-12-10
  rollback: immediate

# Local-bundle pin (server airgap; WASM all-local):
architect:
  current:
    local:
      bundle_sha256: "…"
      set_id:        "std-2026-04-19-1"
      model_id:      "Qwen2.5-14B-Instruct-q4f16"
  previous:
    local: {bundle_sha256: "…", set_id: "std-2026-02-01-1", model_id: "Qwen2.5-14B-Instruct-q4f16"}
  rollback: 24h
```

Upgrading a pin = PR flipping `current`/`previous` AND attaching an Inspect AI eval run that beats the incumbent. Rollback = flip the two. `pixi run replay <work_order_id>` re-loads persona/skill from git + resolves model from `pins.yml` (cloud snapshot OR local bundle by sha256).

## §31 Eval-as-CI (unchanged)

Inspect AI suites per role + per skill under `tests/evals/`. PR gate fails if any score drops >2 points vs `main`. Nightly fails on ≥5-point regression. Every eval run emits OpenLineage. Persona/prompt PRs without linked eval run blocked by CODEOWNERS.

## §32 Threat Model & Supply Chain

STRIDE table retained. Additions post-audit:

- **Weight provenance** row (for airgap WASM): cosign-verified `manifest.models.sig`; internal mirror is only network dependency on build host; CycloneDX SBOM per model (SPDX identifier, upstream URL, upstream revision, SHA256).
- **Airgap integrity** row (for Part VI): cosign-verified bundle; cache-only service worker; CSP lockdown; no outbound SDKs under `SENTINEL_AIRGAP=1`.

Supply chain:

- **SBOM (CycloneDX)** on every release via `syft`; attached to GitHub Release.
- **Image signing:** `cosign` keyless (GitHub OIDC) in connected; offline key in airgap.
- **Pixi lock verified:** CI runs `pixi install --frozen`; drift fails.
- **Community agent-skills:** submodule SHA-pinned; license-scan step in CI.

Secrets: ExternalSecrets operator; OAuth tokens rotated in Vault; LLM keys split by classification.

## §33 Capacity, SLOs, Runbooks, DR

- **Capacity plan (`docs/ops/capacity-plan.md`):** LLM cost targets (`$X`/agent/day soft, `$Y` hard; filled at Phase 1 exit); tokens/WO p50 <4k / p95 <20k; ingestion lag <15 min p95; `/context/pr` <2s p95; Marquez 500/s sustained; PG <200 GB at Phase 4 end. Backpressure: Dagster queue + gateway fallback + `sentinel.llm.budget` bucket. Prompt cache on by default; response cache only on deterministic calls.
- **SLOs (`docs/ops/slos.yml`, 28-day):** `context-card-latency` 2.0s p95 (1% budget); `digest-freshness` 86400s p95 (2%); `lineage-completeness` 0.98 (7d).
- **Runbooks (min for Phase 4):** `gateway-outage.md`, `marquez-down.md`, `pg-restore.md`, `docs-impress-offline.md`, `agent-runaway-cost.md`, `poisoned-ingestion.md`, `seaweed-down.md`. Every raised `sentinel.*` exception carries `help_url`.
- **DR:** PG daily logical dump + WAL-G continuous archiving (RPO 15 min, RTO 2 h); SeaweedFS versioned buckets + cross-region replication (non-airgap) or offline-media rotation (airgap); replay via FR-090; **quarterly chaos drills** (pull gateway 30 min; pull Marquez 30 min; restore PG from yesterday). Failing a drill blocks the next release.

## §34 CI/CD & Deployment

Workflows:

- `ci.yml` — ruff + mypy + pytest + `lineage-verify` + `registry-verify` + `agent-eval-gate`.
- `nightly.yml` — full Inspect AI suite; retention sweep; Perses score publish.
- `release.yml` — SBOM + cosign + Helm publish.
- `registry-verify.yml` — dedicated contract gate.
- `wasm-build.yml` — Vite build + Playwright e2e + npm SBOM.
- `wasm-airgap-verify.yml` — `network: none` container; runs `airgap-verify` + Playwright; asserts no outbound fetch + CSP + SW cache-only + `registry verify --airgap` passes.
- `wasm-eval-local.yml` — nightly Inspect-AI evals against each local-model tier.

**Helm chart** (`infra/helm/sentinel`): umbrella with subcharts — `django-web`, `fastapi-sidecar`, `llm-gateway`, `agent-workers`, `procrastinate`, `dagster`, `marquez`, `otel-collector`, `jaeger`, `victorialogs`, `victoriametrics`, `perses`, `impress`, `seaweedfs`, `postgres`, `vllm`. Values per env: `dev`, `prod`, `airgap`.

OpenShift: templates under `infra/openshift/`; Routes + NetworkPolicies + SCCs restricted; `airgap` overlay pins all LLM routes to local vLLM.

## §35 Rollout (Four Phases)

Each phase ~1 quarter; 1 staff engineer + Claude Code, or a 2-person squad.

- **Phase 1 — Foundation (Q1).** `pixi run doctor` green; GH+Jira+Slack ingestion; first Kedro → `primary`; PG (with pg_duckdb) + SeaweedFS + in-house gateway + OTel pipeline (Jaeger/VictoriaLogs/Perses) up; first Inspect AI eval on Analyst green; spec-kit + BMAD installed; Factory Floor shows five agents at rest; `registry verify` passes.
- **Phase 2 — Graph & Agents (Q2).** Confluence + GDocs + Impress ingestion; primary → graph build in PG; first weekly digest shipped to Impress; Analyst + Architect in prod; OpenLineage complete with `columnLineage` on every primary dataset; `lineage-verify` green; per-persona eval gates in CI.
- **Phase 3 — Factory Loop (Q3).** Developer + QA + PO shipping real PRs from real BMAD stories; `/context/pr` <2s p95; analytical queries hot on `pg_duckdb`; BSL exposed via `semantic.call` + MCP; `AgentRuntime` with LangGraph override for `story-impl`; quarterly chaos drill.
- **Phase 4 — Hardening & Airgap (Q4).** SBOM + cosign on every release; SLOs met on 28-day window; DR drill successful; airgap build verified on a network-isolated host with vLLM; threat model signed off by security; EU-public-sector pilot onboarded.

---

# PART VI — WASM BRANCH (Experimental, opt-in)

WASM is a **parallel experimental branch** (ADR-037). Same contracts, same personas, same skills, same specs, same model pins shape — only adapters differ. Do not fork.

## §36 Overview

Viable today with three caveats:

1. **Model quality tier.** Architect/Developer on a 7B–14B local model is 60–80% of Sonnet/Opus on novel design work; near-parity on mechanical refactors with Coder-7B. Mitigation: smaller BMAD steps, more QA turns, draft-then-refine.
2. **Device floor.** ≥16 GB unified RAM and ≥8 GB VRAM headroom (M-series, RTX 3060+, equivalent iGPU). Chromebooks run slim only.
3. **Install model.** One-time bootstrap on connected device → signed offline bundle → sneakernet to airgap host.

## §37 Three Modes

| Mode                     | Compute                    | Storage                    | Agents            | Collaboration                |
| ------------------------ | -------------------------- | -------------------------- | ----------------- | ---------------------------- |
| **A. Fully local-first** | Browser only               | OPFS only                  | Hybrid (BYO key)  | Export snapshots             |
| **B. Browser-primary**   | Browser + optional backend | OPFS + optional yjs sync   | All five, hybrid  | CRDT to trusted peers        |
| **C. UI shell**          | Server                     | Server                     | Server-side       | Full server spec             |

Default ship target: **A** with documented upgrade path to **B**. **C** = existing server spec with browser frontend.

## §38 Adapters (ADR-030 amendment)

All contracts are JSON-Schema-canonical; Pydantic + Zod generated. **No contract changes between server and WASM; only adapters differ.**

| Port                | Server impl                    | WASM impl                                 |
| ------------------- | ------------------------------ | ----------------------------------------- |
| `ObjectStore`       | SeaweedFS                      | OPFS                                      |
| `RelationalDB`      | PG 16 + pg_duckdb              | pglite + duckdb-wasm                      |
| `JobScheduler`      | Dagster                        | Service-Worker scheduler                  |
| `AgentRuntime`      | CrewAI / LangGraph / PydanticAI | LangGraphJS + mini-PydanticAI (zod-based) |
| `LLMGateway`        | in-house Python router         | in-house TS router                        |
| `Telemetry`         | OTel → Jaeger / VictoriaLogs   | OTel-JS → IndexedDB + in-page viewer      |
| `Lineage`           | OpenLineage → Marquez          | OpenLineage → OPFS jsonl + in-page viewer |
| `KnowledgeSurface`  | Impress                        | TipTap + yjs + OPFS                       |
| `Auth`              | django-lasuite (OIDC)          | Local-only; PKCE per-source               |
| `Ingestion`         | Server connectors              | PKCE + drag-drop + optional extension     |

Repo layout extension: `web/` for Vite build. Runtime sharing: contracts, personas, skills, specs, ADRs, OpenLineage event shapes, OTel GenAI attribute names, `pins.yml`.

## §39 All-local flavor (ADR-038)

`SENTINEL_AIRGAP=1` tree-shakes `@anthropic-ai/sdk` and `openai` from the bundle. Router has no API routes; over-capacity WOs surface as `needs-review: local-model-limit`.

**Model tiers (default routes):**

| Agent      | Default local model                           | RAM/VRAM |
| ---------- | --------------------------------------------- | -------- |
| QA         | Qwen2.5-1.5B-Instruct or Phi-3-mini-4k        | 1–2 GB   |
| PO         | Qwen2.5-1.5B-Instruct                         | ~1 GB    |
| Analyst    | Phi-3-medium-4k or Qwen2.5-7B-Instruct        | 6–9 GB   |
| Architect  | Qwen2.5-14B-Instruct (preferred) / Llama-3.1-8B | 8–10 GB |
| Developer  | Qwen2.5-Coder-7B-Instruct / DeepSeek-Coder-V2-Lite | 5–7 GB |

**Memory strategy.** Single-slot default (model swaps on FIFO queue, 5–30s); two-slot opt-in on 32 GB / 12 GB-VRAM machines; ensemble "mega-worker" toggle for throughput.

**Ingestion (airgap).** Drag-drop only: `git bundle` for repos (read via `isomorphic-git`), Jira/Confluence JSON exports, Slack `.zip`, Takeout `.zip`, Impress markdown export, File System Access for local dirs, `.mbox`/`.eml` for mail. Ingest watcher polls directory handles every 30s.

**Hard airgap guarantees.** CSP `default-src 'self'; connect-src 'self'; script-src 'self' 'wasm-unsafe-eval'; object-src 'none'; base-uri 'self'; frame-ancestors 'none';`. SW cache-only strategy. `SENTINEL_AUTO_UPDATE=0`.

**License.** Bundled models: Qwen2.5 (Apache-2.0), Phi-3 (MIT), Llama 3.1 (community license, ≤700M MAU), DeepSeek-Coder-V2-Lite (DeepSeek permissive), bge-small (MIT). Every bundle ships `LICENSES/` + `NOTICE`.

## §40 Airgap Install: Split Bundle + `models.lock.json` (ADR-039)

PyPI and conda-forge do not ship LLM weights. **Engines are installable via pixi/npm; weights are sneakernet-only.** Split the bundle:

### §40.1 Artifacts

- **App bundle** `sentinel-wasm-app-<version>.tar.zst` (~50 MB) — built from pixi + npm lockfiles; refreshed every release.
- **Models bundle** `sentinel-wasm-models-<set>.tar.zst` (3–25 GB by flavor) — fetched via pinned `models.lock.json` from internal mirror; cosign-signed; refreshed only when model pins change.

**Flavors.** `slim` (~3 GB), `standard` (~14 GB), `heavy` (~25 GB), `xl` (~40 GB). CI matrix dim, not a runtime toggle. App bundle is flavor-agnostic.

**Pairing rule.** `compat_range` (semver) in `models.lock.json`; boot refuses incompatible pairs.

### §40.2 `models.lock.json` schema (v1)

Committed to repo; reviewed like `pixi.lock`. Fields: `set_id`, `flavor`, `compat_range`, `mirror`, per-model `{id, role_hints, runtime, family, params_b, quant, context_max, license {spdx, notice_file}, source {upstream, upstream_rev, mirror_path}, files [{path, bytes, sha256}], bundle_sha256}`.

**Enforcement at four points:** build-time verify, publish-time cosign sign, install-time verify (cosign + SHA256), boot-time spot-check one random shard per model (refuses to light up failing model's role).

### §40.3 Internal mirror

One HTTPS origin inside the build perimeter. Four acceptable forms: (A) nginx/Caddy on disk, (B) Artifactory/Nexus generic repo, (C) SeaweedFS bucket (preferred — reuses server-build infra), (D) Git LFS submodule (not recommended). Seeded once via `mirror-seed` from HF/MLC; from then on build host + mirror are the only internet-touching nodes. Airgap hosts never are.

### §40.4 Scripts

Under `scripts/` (pure Python, pixi deps: `httpx`, `tqdm`, `zstd`):

- `fetch_models.py` — fetch + verify SHA256 from internal mirror.
- `verify_models.py` — stand-alone verifier.
- `bundle_wasm.py` — assemble split bundles + manifests + cosign sigs.
- `mirror_seed.py` — connected seeder host only; rotates pins.
- `airgap_verify.py` — runs on the airgap host (cosign sig + SHA256). Also shipped as `verifier.html` (WASM cosign) for "no USB executables" sites.

### §40.5 Pixi tasks (new `wasm-build` feature)

`web-install`, `web-lint`, `web-test`, `web-build`, `mirror-seed`, `web-models-fetch`, `web-models-verify`, `web-bundle-app`, `web-bundle-models`, `web-bundle-all`, `airgap-verify`.

### §40.6 Airgap host flow

1. Plug USB → copy files + `cosign.pub` to local disk.
2. Run `./sentinel-airgap-verify` (or open `verifier.html`).
3. Extract both bundles into `~/sentinel/{app,models}/`.
4. Serve: `python -m http.server 8787 --directory ~/sentinel/app`.
5. Browse `http://localhost:8787/`. App reads `../models/models.lock.json`, lights up roles, done.

Airgap host never runs pixi/npm. Install = static-file copy + one static server.

## §41 WASM Rollout (replaces Phase W)

- **Phase W.0 — Local kernel** (2 weeks): shell + SW cache-only + signed manifest; web-llm worker (Qwen2.5-1.5B); pglite + OPFS; offline chat with QA agent persists.
- **Phase W.1 — Five agents, single-slot** (6 weeks): dispatcher + workers + swap scheduler; all five personas loaded (same frontmatter); role router; drag-drop ingestion (GH bundle, Slack export); OpenLineage JSONL + viewer.
- **Phase W.2 — Airgap-signed bundle** (3 weeks): split-bundle with `models.lock.json`; verifier HTML; ingest watcher for directory handles; export/import snapshot round-trip; lineage completeness gate.
- **Phase W.3 — Heavy bundle + two-slot** (4 weeks): Qwen2.5-14B + Coder-7B in Standard; two-slot scheduler; ensemble mega-worker toggle; per-agent score floor for each model tier in `ADR-038`.

Post-W branch stays opt-in; server build continues as primary.

---

# PART VII — APPENDICES

## §A Glossary

- **L1–L5b** — the layers in §11.
- **WorkOrder** — a unit of agent work (one story, one digest, one ADR). Immutable once accepted; `{id, type, inputs, prompt_pins, model_pins, artifacts}`.
- **Artifact** — committed output of a WorkOrder (markdown, commit, PR, dashboard). Addressable by `artifact:sha256:…`.
- **Factory** — ingestion + compile + graph + agents + human surface running on a clock.
- **BMAD-METHOD** — two-phase plan-in-web / build-in-IDE methodology.
- **spec-kit** — executable-spec format (`constitution → specify → plan → tasks → implement`).
- **BSL** — Boring Semantic Layer (ADR-025).
- **OpenLineage** — open standard for data lineage events (ADR-027). Marquez is reference backend.
- **Decision event** — typed product-telemetry event emitted by `sentinel.observability.decisions` whenever an agent writes.
- **set_id / bundle_sha256** — WASM-airgap model-pin pair stamped on every trace; replay-addressable (ADR-039).

## §B Open Questions

1. **LLM cost ceiling.** Dollar `$X`/`$Y` per agent/day, resolved at Phase-1 exit.
2. **Airgap model picks.** `Llama-3.3-70B-Instruct` + `Qwen2.5-Coder-32B` + `Mistral-Small-3.1`? PRD-level.
3. **Perses maturity.** CNCF Sandbox; mirror to a pinned Apache-2.0 Grafana v7.x or single-tool? Recommend single-tool (Perses).
4. **Human-in-the-loop writes.** Which WO types require human approval? Default: all protected-branch pushes; any commit touching `conf/` or `pixi.toml`.
5. **Prompt IP license.** Apache-2.0 like the code, or separate? BMAD/skills composition muddies.
6. **On-call ownership.** Who gets paged on eval regression / lineage gate break?
7. **Retention.** OTel traces / Marquez run events / embeddings — pick numbers; infinite is not a policy.
8. **`ingest-gdocs` in airgap.** Drop or replace with `ingest-impress` only. Make airgap-aware.
9. **Storage quota UX on WASM bundle refresh.** Default: refuse install until user acknowledges wipe.
10. **Model-pin rotation cadence (WASM).** Proposed 3 months for Standard; pinned-until-replaced for airgap.
11. **Cosign key rotation for long-lived airgap installs.** Multi-year with overlap; next ADR.
12. **Model eligibility sign-off** for airgap releases: Security + PM joint, recorded in release PR.

## §C Version Pins (as of 2026-04-19)

| Thing                | Pin               | Notes                                              |
| -------------------- | ----------------- | -------------------------------------------------- |
| Python               | 3.12.*            | 3.13 in eval                                       |
| Django               | 5.2 LTS           | Through Apr 2028                                   |
| Kedro                | 1.3.*             | Matches `kedro-dagster` 0.6.x                      |
| Dagster              | 1.10.*            |                                                    |
| `kedro-dagster`      | 0.6.*             |                                                    |
| PostgreSQL           | 16                | pgvector + `pg_duckdb` 1.x                         |
| Node.js              | 20 LTS            | For Impress + WASM build                           |
| SeaweedFS            | latest stable     | Apache-2.0                                         |
| Jaeger / VictoriaLogs / VictoriaMetrics / Perses | latest stable | All Apache-2.0                         |
| BMAD-METHOD          | v6.3.x            |                                                    |
| spec-kit             | latest v0.x       |                                                    |
| **WASM — `pglite`**  | 0.2.*             | Apache-2.0                                         |
| **WASM — `duckdb-wasm`** | 1.29.*        | MIT                                                |
| **WASM — `web-llm`** | 0.3.*             | Apache-2.0                                         |
| **WASM — `transformers.js`** | 3.*       | Apache-2.0                                         |
| **WASM — `langgraphjs`** | 0.2.*         | MIT                                                |
| **WASM — `yjs`**     | 13.6.*            | MIT                                                |
| **WASM — `tiptap`**  | 2.5.*             | MIT                                                |
| **WASM — `pyodide`** | latest            | MPL-2.0 (file-level, acceptable)                   |

Model pins: `docs/adrs/models/pins.yml`. WASM local-bundle pins: `models.lock.json` per release.

## §D Reading List

1. BMAD-METHOD v6 README + `/bmm/agents/` personas.
2. spec-kit README + `.specify/` template tree.
3. OpenLineage spec + Marquez docs.
4. Kedro 1.3 catalog + `kedro-dagster` plugin docs.
5. Django 5.2 release notes + `django-lasuite` README.
6. Impress (`suitenumerique/docs`) README.
7. CrewAI v0 docs; LangGraph StateGraph intro; Pydantic AI overview.
8. Inspect AI framework.
9. Boring Semantic Layer + Ibis docs.
10. `pg_duckdb` docs; SeaweedFS README; vLLM OpenAI-compatible server docs.
11. OpenTelemetry GenAI semantic conventions.
12. **WASM:** pglite, duckdb-wasm, web-llm, transformers.js, LangGraphJS, TipTap/yjs, isomorphic-git, `@opentelemetry/api-js`, MLC-AI prebuilt bundles.

Retired: LiteLLM, Langfuse, Kùzu, MinIO.

## §E Changelog

**v2026-04-19-2 (this revision — v2.1):** consolidates audit + WASM work.

- **Audit (8 ADR deltas):** ADR-005→005b (gateway in-house), ADR-006→006b (SeaweedFS), ADR-008b retired, ADR-009→009b (OTel GenAI), ADR-023→023b (Impress isolated), ADR-034 NEW (pg_duckdb), ADR-035 NEW (asyncpg), ADR-036 NEW (Perses/Jaeger/VictoriaLogs/VictoriaMetrics).
- **WASM branch added (3 ADRs):** ADR-037 (parallel branch), ADR-038 (all-local airgap), ADR-039 (split bundle + models.lock.json).
- **Spec body edits:** §11.4 absorbs analytical graph into PG; §14 topology swaps LiteLLM/Langfuse/MinIO/Kùzu/Grafana-stack; §16 pixi deltas; §20 retires `kuzu_rebuild`; §23 rewritten to in-house gateway; §24 rewritten to OTel GenAI → Jaeger/VictoriaLogs/Perses; §25 SeaweedFS + pg_duckdb; §29 JSON-Schema-canonical contracts + `--target` flag; §30 `pins.yml` accepts local-bundle shape; §32 adds weight-provenance and airgap-integrity rows; §34 adds `wasm-build.yml` / `wasm-airgap-verify.yml` / `wasm-eval-local.yml`; §35 rollout unchanged; Part VI added (§36–§41).
- **Non-breaking** for implementors who have not yet started — same agents, same roles, same artifacts, same rollout phase dates.

**v2026-04-19-1 (v2.0):** consolidated v1.0 + v1.1 + review into a single spec (see prior revision at `archive/2026-04-19/Sentinel-Build-Spec-v2026-04-19-1.md`).

**Prior:** v1.0 build spec (Jan 2026) + v1.1 addendum (Mar 2026) + v2.0 review (Apr 2026) — all archived under `archive/2026-04-19/`.

---

**End of Sentinel Build Spec v2026-04-19-2 (v2.1).**

Ship it.
