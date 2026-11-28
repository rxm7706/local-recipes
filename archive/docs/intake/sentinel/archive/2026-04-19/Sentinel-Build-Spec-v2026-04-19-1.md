# Sentinel: The AI Software Factory

> **Consolidated Build Specification — v2.0**
> Date: 2026-04-19 · Revision: `v2026-04-19-1` · Status: Ready for Implementation · License: Apache-2.0
> Supersedes: `Sentinel-Build-Spec.md` (v1.0), `Sentinel-Build-Spec-Addendum-v1.1.md`, `Sentinel-Spec-v2.0-Review.md`
> Primary authors: the team that will build it · Target implementer: a single staff engineer or small squad with Claude Code
> Reference implementation: [`rxm7706/unity-data-stack`](https://github.com/rxm7706/unity-data-stack) (branch `develop`)
> Methodology: [BMAD-METHOD v6.3.x](https://github.com/bmad-code-org/BMAD-METHOD) · Spec format: [spec-kit](https://github.com/github/spec-kit) v0.x

---

## How to read this document

This is a **spec**, not a tutorial. It is opinionated, it argues for its choices, and it tells you what is explicitly **not** in scope. Read top-to-bottom the first time; after that, jump to the section you need via the table of contents.

Every decision in here should make one reader's first week faster, not slower: **the engineer who will run `pixi init` tomorrow morning and ship Phase 1 by the end of next quarter.**

### Contents

- **Part I — Manifesto**
  - §1 The Problem
  - §2 The Thesis
  - §3 Non-Goals
  - §4 Decisions on Record (ADRs 001–027)
- **Part II — The BMAD Workflow to Build Sentinel**
  - §5 Analyst · Project Brief
  - §6 PM · PRD
  - §7 Architect · Architecture Document pointer
  - §8 PO · Master Checklist & Document Sharding
  - §9 Scrum Master · Epics & Stories
  - §10 Dev & QA · Implementation Loop
- **Part III — Reference Architecture**
  - §11 Layer Contracts (L1 · L2 · L2.5 · L3 · L4 · L5a · L5b)
  - §12 The Three Flows (Ingestion · Audit · Query)
  - §13 The Five Agents
  - §14 Runtime Topology
- **Part IV — Implementation Ready**
  - §15 Repository Layout
  - §16 `pixi.toml` (complete)
  - §17 Spec-kit Artifacts
  - §18 Persona Markdowns
  - §19 Kedro Pipelines
  - §20 Dagster Code Locations (via `kedro-dagster`)
  - §21 CrewAI Crew (default) & §22 LangGraph Alternate
  - §23 LiteLLM Gateway
  - §24 Observability: OTel + Langfuse + OpenLineage/Marquez
  - §25 Storage: MinIO + PostgreSQL + Filesystem + KùzuDB
  - §26 Django + `django-lasuite` + Docs (Impress)
  - §27 Boring Semantic Layer (L2.5)
  - §28 Agent-Skills Composition
- **Part V — Ship It**
  - §29 Extension Contracts & Registry
  - §30 Prompt & Model Versioning
  - §31 Eval-as-CI (Inspect AI)
  - §32 Threat Model & Supply Chain
  - §33 Capacity, SLOs, Runbooks, Disaster Recovery
  - §34 CI/CD & Deployment
  - §35 Rollout (Four Phases)
- **Part VI — Appendices**
  - §A Glossary
  - §B Open Questions
  - §C Version Pins (resolved as of 2026-04-19)
  - §D Reading List
  - §E Changelog from v1.0 + v1.1 + Review

---

# PART I — MANIFESTO

## §1 The Problem

A software engineer in 2026 touches six tools in the first hour of their day: a git forge, an IDE, a chat client, a ticket tracker, a wiki, and a CI dashboard. Each has its own authentication, its own search, its own idea of what a "project" is, and its own half-broken AI feature bolted on in the last eighteen months.

The knowledge the team actually runs on — the reason code X was written the way it was, the tradeoffs that got rejected in the architecture review, the runbook that saved production at 3am last Tuesday — is scattered across those six tools, a dozen Slack threads, and the head of whoever was on call.

Three things are wrong with this:

1. **Knowledge is lossy.** Every handoff between tools drops context. The PRD doesn't link to the architecture doc; the architecture doc doesn't link to the stories; the stories don't link back to the commits; the commits don't link to the incident postmortem six months later. The graph is there — nobody writes it down.
2. **AI makes it worse.** A copilot that can't see the graph generates plausible code that ignores your conventions. A chatbot that can't cite the architecture document invents one. Hallucinations aren't a model problem; they're a context problem.
3. **"Knowledge base" products solve the wrong problem.** They sell you a better editor. The editor isn't the bottleneck. The bottleneck is that the knowledge is *produced* in one place, *used* in another, and *rotted* in a third, with no-one responsible for the round-trip.

## §2 The Thesis

**Sentinel is a software factory, not a knowledge base.**

A knowledge base is a passive store — you put things in, you take things out, it goes stale. A factory is an active system with a clock — inputs arrive, agents transform them, outputs ship, and the floor resets for the next shift.

Sentinel's factory has four properties:

1. **The graph is the product.** Every artifact — a PRD, a commit, a runbook, a story, a postmortem — is a node. Every reference between them is an edge. The graph is generated automatically from the tools the team already uses, compiled nightly, and queried by both humans and agents.
2. **The floor is agentic.** Five specialist agents (Analyst, Architect, Developer, QA, Product Owner) each own one shift of the factory. They are not a "general assistant." Each has a charter, a context window, a tool belt, and a definition of done.
3. **The audit is the contract.** Nothing ships without a trace: every LLM call is logged to Langfuse, every pipeline run is logged to Dagster, every data move emits an OpenLineage event to Marquez, every story is closed by a QA agent that cites its evidence. Auditability is not a feature — it is the reason the factory can be trusted with production systems.
4. **The spec is executable.** The factory runs on spec-kit. A human writes a spec; the factory produces a plan; the plan produces tasks; the tasks produce code; the code is reviewed against the spec. The loop closes. **This is a build pipeline that happens to use LLMs at certain stages.**

> **In one line:** Sentinel turns your software org's exhaust into a graph, routes work across that graph through five specialist agents, and produces auditable artifacts on a clock.

## §3 Non-Goals

This is where most similar projects fail. One page of what Sentinel is **not**:

1. **Not a chat UI.** The headline feature is not "talk to your docs." A chatbot is an *output* of the factory, not the factory. The interesting work happens *before* a chatbot is worth trusting.
2. **Not a general-purpose agent framework.** CrewAI and LangGraph are frameworks; Sentinel is five specific agents with five specific jobs. Adding a sixth agent is a PRD-level decision, not a config toggle.
3. **Not multi-tenant SaaS.** Sentinel is **single-tenant per deployment, multi-team per deployment** (see ADR-028). One Sentinel = one org.
4. **Not a replacement for your tools.** Sentinel reads from GitHub, Jira, Slack, Confluence, Google Docs, La Suite Docs. It does not replace them.
5. **Not for prototyping.** A team of three building an MVP should not deploy Sentinel. The overhead is not worth it. Sentinel earns its keep when the cost of lost context exceeds the cost of running five agents.
6. **Not magic.** It will not turn a bad PRD into a good product. It will not write the code for you. It will catch drift, close loops, and reduce the tax of knowing.

## §4 Decisions on Record

Every major choice in this spec is a decision with alternatives rejected. These are the ADRs. If you disagree with one, read the rationale before re-opening it.

| #   | Decision                                    | Chosen                                  | Rejected                          | Why                                                                                                                         |
| --- | ------------------------------------------- | --------------------------------------- | --------------------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| 001 | Package manager                             | **pixi**                                | poetry, uv, rye, conda            | Multi-language (Py + Node + Rust), reproducible lockfiles, task runner built in, matches unity-data-stack.                  |
| 002 | Orchestration (data)                        | **Dagster**                             | Airflow, Prefect, Temporal        | Software-defined assets model the graph natively.                                                                           |
| 003 | Pipeline framework                          | **Kedro 1.3.x**                         | raw Python, Luigi                 | Layered catalog (raw→int→primary→feature→model→reporting) matches L1–L3 exactly.                                            |
| 004 | Orchestration (agents, default)             | **CrewAI**                              | LangGraph, AutoGen, raw           | Role-based maps 1:1 to five-agent spec. LangGraph kept as alternate (§22) behind `AgentRuntime` (ADR-029).                  |
| 005 | LLM gateway                                 | **LiteLLM**                             | direct SDKs                       | Provider-swappable. Do not bet the factory on one vendor's API shape.                                                       |
| 006 | Object store                                | **MinIO**                               | S3 direct, filesystem only        | S3 API + self-hosted + airgap-friendly.                                                                                     |
| 007 | Relational store                            | **PostgreSQL 16**                       | SQLite, MySQL                     | pgvector + RLS + JSONB. One DB for graph, audit, embeddings.                                                                |
| 008 | Graph representation (system of record)     | **pgvector + edge table in PG**         | Neo4j, memgraph                   | One fewer service. Writes authoritative. Analytical queries handled by Kùzu (ADR-008b).                                     |
| 008b| Graph representation (analytical)           | **KùzuDB (embedded, MIT, Cypher)**      | Neo4j, Memgraph                   | Embedded, no service, rebuilt nightly from PG. Handles PageRank / multi-hop queries PG struggles with.                      |
| 009 | Observability (LLM)                         | **Langfuse**                            | LangSmith, Helicone               | Self-hostable, OSS, OTel-compatible. LangSmith is a lock-in.                                                                |
| 010 | Observability (infra)                       | **OpenTelemetry → Tempo/Loki**          | Datadog, New Relic                | Open standard. One pipeline for infra, LLM, and app.                                                                        |
| 011 | Deployment                                  | **Helm → OpenShift**                    | plain k8s, compose-in-prod        | Enterprise reality. Dev is docker-compose; prod is OpenShift.                                                               |
| 012 | CI                                          | **GitHub Actions**                      | GitLab CI, Jenkins                | Matches where code lives; spec-kit, BMAD, unity-data-stack all assume it.                                                   |
| 013 | Methodology to *build* Sentinel             | **BMAD-METHOD v6.3.x strict**           | ad-hoc, agile lite, SAFe          | Two-phase (plan-in-web, build-in-IDE) + artifact-first matches "spec is executable."                                        |
| 014 | Spec format                                 | **spec-kit**                            | ADRs only, RFCs                   | Executable specs close the loop on agent output.                                                                            |
| 015 | Test runner                                 | **pytest + hypothesis**                 | unittest                          | Property-based testing is load-bearing for agent evals.                                                                     |
| 016 | Agent eval harness                          | **Inspect AI**                          | LangSmith evals, custom           | OSS, model-agnostic, composable. Gating in CI per ADR-031.                                                                  |
| 017 | Front door (machine surface)                | **FastAPI + GraphQL + MCP**             | Django REST Framework only        | Async + SSE for LLM endpoints; DRF stays for CRUD (ADR-022).                                                                |
| 018 | Docs (human-facing, source)                 | **La Suite Docs (Impress)**             | Notion, Confluence, GitBook       | OSS, French-government-backed, self-hostable.                                                                               |
| 019 | Docs (machine-facing)                       | **Kedro viz + MkDocs Material**         | pure Sphinx                       | Two audiences, two tools.                                                                                                   |
| 020 | Commit convention                           | **Conventional Commits**                | free-form                         | Parseable by the Analyst agent for weekly digest.                                                                           |
| 021 | Web framework for L5 (human surface)        | **Django 5.2 LTS + django-lasuite**     | FastAPI-only, NestJS, Flask       | La Suite ecosystem is Django. `django-lasuite` ships auth (OIDC/ProConnect) and service scaffold. 5.2 LTS runs to Apr 2028. |
| 022 | Machine surface (mounted behind Django)     | **FastAPI sidecar**                     | DRF-only                          | Keep DRF for CRUD; FastAPI for SSE/WebSockets and MCP.                                                                      |
| 023 | Knowledge UI host                           | **`suitenumerique/docs` (Impress)**     | Notion, custom Markdown viewer    | The wiki *is* the read surface for digests, ADRs, drift reports.                                                            |
| 024 | Kedro ↔ Dagster glue                        | **`kedro-dagster` 0.6.x plugin**        | Hand-written wrappers             | Auto-generates `definitions.py`, preserves Kedro hooks, unifies loggers. Supports Kedro 0.19.x and 1.x with Dagster 1.10–1.12.|
| 025 | Semantic layer                              | **`boring-semantic-layer` (BSL)**       | Cube.js, hand-SQL, Metricflow     | Python-native, Ibis-powered, MCP-native. Agents hit semantic queries through one tool.                                      |
| 026 | Agent skills packs                          | **`addyosmani/agent-skills` + private** | Roll our own                      | Personas *compose* skills; community skills (code-review, spec-write, test-gen) reused.                                     |
| 027 | Data lineage (column + row level)           | **OpenLineage, enforced by default**    | Dagster-only, hand diagrams, Monte Carlo | Linux-Foundation open standard; first-class Dagster/Kedro integrations; Marquez reference backend; column-level is table-stakes for audit/drift/PII tracing. |
| 028 | Tenancy                                     | **Single-tenant per deploy, multi-team**| Full multi-tenant SaaS, single-team | `team_id` column + RLS on every content table; `org-admin` sees all. Ships without a four-quarter rewrite.                |
| 029 | Agent runtime as a swappable interface      | **`AgentRuntime` Protocol**             | CrewAI-hardcoded                  | Thin adapter; CrewAI, LangGraph, PydanticAI implementations. Picked per-deployment or per-WorkOrder-type.                   |
| 030 | Extension discovery                         | **Entry points via `importlib.metadata`**| Plugin imports in code            | Third-party packages ship Sentinel extensions without patching the repo. Contracts in `sentinel.contracts.*V1`.             |
| 031 | Prompt & model versioning                   | **Per-persona `prompt_version`, per-skill `skill_version`, `docs/adrs/models/pins.yml`** | Implicit | Makes replay real. Every Langfuse trace carries prompt/skill/model/route version.                                           |
| 032 | Background jobs                             | **procrastinate** (PG-backed)           | Celery + Redis, dramatiq          | No Redis in the stack. Django-first, French-authored, fits La Suite ideologically.                                          |
| 033 | Cost budgeting                              | **`sentinel.llm.budget` per-agent token-bucket** | Unenforced caps                  | Prevents runaway costs; soft ($X) + hard ($Y) per-agent per-day; priority queue + backpressure via Dagster.                 |

Any future change is a new ADR number, not an edit.

---

# PART II — THE BMAD WORKFLOW TO BUILD SENTINEL

Part II describes how a **human** team uses BMAD-METHOD v6.3.x to actually build Sentinel. Do not confuse this with Part III, which is how the factory *runs* once it's built. They share agent names on purpose — the pattern is fractal — but they are separate systems.

BMAD v6 has two phases:

- **Phase 1 — Planning (web / chat):** Analyst → PM → Architect produces three artifacts: Project Brief, PRD, Architecture Document.
- **Phase 2 — Building (IDE):** PO → Scrum Master → Dev → QA loop one story at a time until the PRD is done.

We follow it strictly. Install with `npx bmad-method install` (use `@alpha` or `@next` for prereleases).

## §5 Analyst · Project Brief

**Agent role:** Owns the "why." Frames the problem, surveys the market, drafts a brief crisp enough that the PM can write a PRD from it.

### Project Brief: Sentinel

**Problem statement.** See §1.

**Target users.**
- *Primary:* Staff engineers and tech leads at organizations of 50–500 engineers drowning in context-switching.
- *Secondary:* Platform teams exposing internal tools to LLMs without inventing a new MCP server every quarter.
- *Tertiary:* Security/compliance teams who need auditable traces of every LLM decision that touches their code.

**Success metric.** Time-to-context for a new joiner drops from ~30 days to ~7 days, measured by a fixed quiz at day 1 / 7 / 30.

**Secondary metrics.**
- ≥80% of PRs have an auto-attached "related context" card (from the graph).
- ≥60% of on-call pages have an auto-attached "last 5 related incidents" card.
- Median LLM-assisted PR size drops by 30% (more context → smaller, more targeted changes).

**Competitive landscape.**
- Glean, Mem, Notion AI — knowledge-base products, not factories.
- Cursor, Cline — IDE copilots, no graph, no audit, no cross-team.
- LangGraph Cloud, CrewAI Enterprise — frameworks, not products.
- Dust, Respell — closest, but SaaS-only and not spec-kit-native.

**Constraints.**
- Self-hostable on OpenShift; airgap-capable.
- No data leaves the perimeter without an explicit provider route in LiteLLM.
- Apache-2.0 on everything we author; we do not fork GPL code.

**Assumptions to validate.**
- The graph is useful without a chatbot on top (test with the PR context card).
- Five agents is the right number.
- LiteLLM's cost/latency overhead is <5% vs direct SDK.

## §6 PM · PRD

### PRD: Sentinel v2.0

**Vision.** A software factory for engineering organizations that turns tool exhaust into a queryable graph, runs five specialist agents across that graph, and produces auditable artifacts on a clock.

**Goals (v2.0).**

1. Ingest from GitHub, Jira, Slack, Confluence, Google Docs, La Suite Docs (Impress).
2. Compile a unified graph nightly; expose it via GraphQL, BSL semantic layer, and Kùzu analytical copy.
3. Deploy five agents (Analyst, Architect, Developer, QA, PO) behind the `AgentRuntime` interface (CrewAI default; LangGraph available per-WorkOrder-type).
4. Attach "related context" cards to every PR and on-call page.
5. Produce a weekly digest of architectural decisions, drift, and open questions — written to La Suite Docs.
6. Achieve <2s p95 on the "related context" API.
7. 100% of LLM calls traced in Langfuse; 100% of data moves emit OpenLineage to Marquez; zero call or asset escapes tracing.

**Epics.**

- **E1 — Ingestion:** connectors for six sources → raw zone.
- **E2 — Compile:** Kedro pipelines raw→intermediate→primary; graph build in PG.
- **E2.5 — Semantic:** BSL models on top of primary; MCP sidecar.
- **E3 — Audit:** Dagster sensors for drift detection, nightly graph diff, weekly digest.
- **E4 — Query:** GraphQL + REST + MCP server; "related context" API; search.
- **E5 — Agents:** Five personas behind `AgentRuntime`; LiteLLM gateway; agent-skills composition.
- **E6 — UI:** Django 5.2 + `django-lasuite` + Docs (Impress) as human surface; FastAPI sidecar for machine surface.
- **E7 — Observability:** Langfuse + OTel + OpenLineage/Marquez; cost, eval, and lineage dashboards.
- **E8 — Deployment:** Helm chart, OpenShift manifests, GitHub Actions CI/CD; airgap bundle; SBOM + cosign.

**Functional requirements (selected).**

- **FR-001:** Ingestion is idempotent; re-running a connector with the same cursor MUST NOT duplicate nodes.
- **FR-014:** Audit detects graph drift (a node referenced but not ingested) and raises it as a Dagster asset-check failure.
- **FR-031:** Query API returns in <2s at p95 under 100 rps.
- **FR-047:** Every agent tool call is traced with `span.input`, `span.output`, `span.model`, `span.cost_usd`, `span.user_id`, `span.prompt_version`, `span.skill_versions`, `span.route_version`.
- **FR-062:** The PO agent refuses to mark a story done if its acceptance criteria are not all met by a QA-attached artifact.
- **FR-081 (new):** Every data-producing job emits OpenLineage `START`, `COMPLETE`/`FAIL` events with `inputs`, `outputs`, and `columnLineage` where applicable. Missing events fail CI.
- **FR-082 (new):** Every agent write tool wraps through `sentinel.observability.lineage.job_run(...)` context manager.
- **FR-090 (new):** Every WorkOrder is replayable by `work_order_id` from `{run_record, graph_snapshot_pointer, prompt_pins, model_pins}`.

**Non-functional requirements.**

- **NFR-001 Reproducibility:** `pixi install` on fresh checkout → runnable dev env in <10 min.
- **NFR-002 Auditability:** 100% of LLM calls → Langfuse within 5s.
- **NFR-003 Security:** No secret in a log, trace, or graph node. Scan on every PR.
- **NFR-004 Airgap:** Build target produces OCI tarball + pixi env that installs on network-isolated hosts.
- **NFR-005 Accessibility:** All UI WCAG 2.1 AA.
- **NFR-006 Privacy:** User-level RLS on every PG content table; per-request LiteLLM routing by `data_classification` tag.
- **NFR-007 (new) Tenancy:** `team_id` column + RLS on every content/workflow table; `org-admin` role bypasses.
- **NFR-008 (new) Cost:** Per-agent per-day soft and hard token/dollar caps; exceeding hard cap pauses the agent.
- **NFR-009 (new) Lineage completeness:** ≥98% of datasets carry column-level lineage, measured on a 7-day window.
- **NFR-010 (new) Supply chain:** Every release artifact has a CycloneDX SBOM + cosign signature.

**Out of scope for v2.0** — multi-tenant SaaS, on-device inference, real-time collaborative editing, mobile clients.

## §7 Architect · Architecture Document

See Part III. The Architect's handoff to the PO is: "read §11–§14; each `§11.x` layer is a potential epic slice; each `§12.x` flow is a potential epic slice; cross-reference with §6's epics and produce a shard index."

## §8 PO · Master Checklist & Document Sharding

### Master Checklist (pre-sharding)

- [ ] Every goal in the PRD is traceable to ≥1 epic.
- [ ] Every epic has ≥3 and ≤12 functional requirements.
- [ ] Every FR has an NFR it relies on or overrides (explicitly).
- [ ] Every ADR referenced exists in §4.
- [ ] Non-Goals list (§3) has not grown "yes, but" exceptions.
- [ ] Every external dependency has a fallback in `pixi.toml`.
- [ ] Every data classification has a LiteLLM route (public / internal / confidential).
- [ ] A reader unfamiliar with the spec can point at §14's diagram and name the five agents and ten-plus deployments.
- [ ] **Every persona prompt and every skill has a version pin.**
- [ ] **Every extensible component has a contract in `sentinel.contracts.*V1`.**
- [ ] **Every write-capable tool wraps through `observability.lineage.job_run`.**

### Sharding

```
docs/
├── brief.md                         # Project Brief (§5)
├── prd/
│   ├── _index.md
│   ├── epic-01-ingestion.md         # E1
│   ├── epic-02-compile.md           # E2
│   ├── epic-025-semantic.md         # E2.5
│   ├── epic-03-audit.md
│   ├── epic-04-query.md
│   ├── epic-05-agents.md
│   ├── epic-06-ui.md
│   ├── epic-07-observability.md
│   └── epic-08-deployment.md
├── architecture/
│   ├── _index.md
│   ├── layer-01-ingestion.md
│   ├── layer-02-compile.md
│   ├── layer-025-semantic.md
│   ├── layer-03-graph.md
│   ├── layer-04-agents.md
│   ├── layer-05a-human-surface.md
│   ├── layer-05b-machine-surface.md
│   ├── flow-ingestion.md
│   ├── flow-audit.md
│   └── flow-query.md
└── adrs/
    ├── 0001-pixi.md  …  0027-openlineage.md  0028-tenancy.md  0029-agent-runtime.md
    ├── 0030-extension-contracts.md  0031-prompt-model-versioning.md
    ├── 0032-procrastinate.md  0033-cost-budget.md
    └── models/pins.yml
```

Each sharded file ≤2000 tokens.

## §9 Scrum Master · Epics & Stories

### Story template (the actual file the SM emits)

```markdown
---
story: 01.03
epic: 01-ingestion
title: GitHub connector emits raw/github-prs.jsonl idempotently
status: draft
depends_on: [01.01, 01.02]
owner: dev
qa_owner: qa
prompt_version: 2026-04-19-1
skill_versions: {graph.query: 2026-04-10-1, lineage.trace: 2026-04-12-1}
---

# Story 01.03 — GitHub connector, idempotent

## Context
Pull PRs, commits, reviews from GitHub into the raw zone on MinIO.
Idempotency is FR-001. Cursor-based for cheap reruns.

## Acceptance criteria
- [ ] AC-01: `pixi run ingest-github --repo foo/bar` twice in a row writes byte-identical JSONL.
- [ ] AC-02: Each line is a valid `GitHubPREvent` pydantic model.
- [ ] AC-03: OTel span `ingest.github` with attrs `repo`, `cursor`, `n_events`.
- [ ] AC-04: OpenLineage `RunEvent` emitted on start/complete with `outputs=[raw_github_prs]` and schema facet.
- [ ] AC-05: New Dagster asset `raw_github_prs` is materialized.

## Files to touch
- `src/sentinel/ingest/github.py`                 (new)
- `src/sentinel/models/github.py`                 (new)
- `conf/base/catalog.yml`                         (add `raw_github_prs`)
- `tests/unit/ingest/test_github.py`              (new)
- `tests/integration/test_ingest_github.py`       (new, vcr cassettes)

## Notes for Dev
- `httpx.AsyncClient`, NOT `requests` (ADR-017).
- Secrets via `SENTINEL_GITHUB_TOKEN`.
- Rate limit 5k req/hr; back off with tenacity.
- Write path wraps through `sentinel.observability.lineage.job_run`.

## QA gate
- `pytest -k test_ingest_github`.
- Verify idempotency with `md5sum` on two consecutive runs.
- Check Langfuse trace exists (none here — Dagster asset event + OpenLineage event MUST land).
- Check Marquez UI shows two events (START, COMPLETE) with matching run_id.

## Out of scope
- Schema evolution (01.09), Historical backfill (01.11).
```

## §10 Dev & QA · Implementation Loop

```
SM picks next story from epic backlog
   │
   ▼
SM writes story.md (context, AC, files, QA gate, version pins)
   │
   ▼
Dev reads story.md, writes code + tests, commits (Conventional Commits)
   │
   ▼
Dev runs `pixi run qa-gate <story>`  (pytest + lint + trace check + lineage verify)
   │
   ▼
QA reads story.md + diff + trace + lineage, writes gate-XX-XX.md
   │
   ▼
   PASS? ──yes──► PO marks story done, moves to next
     │
     no
     │
     ▼
SM re-opens with feedback, Dev iterates
```

One story at a time. Context-switching is the enemy.


---

# PART III — REFERENCE ARCHITECTURE

Part III is the architecture of Sentinel itself — the thing you are building. Five layers, three flows, five agents, one runtime topology. Internalize this before touching code.

## §11 Layer Contracts

Sentinel's architecture is a strict layered pipeline. Each layer has a **contract**: what it consumes, what it produces, what it guarantees, what it refuses. Layers communicate only through their contracts. Crossing a layer out-of-band is a spec violation and CI will fail the PR.

```
           ┌────────────────────────────────────────────────────────────┐
           │  L5b  Machine surface   (FastAPI, GraphQL, MCP)            │
           │  L5a  Human surface     (Django + django-lasuite + Docs)   │
           ├────────────────────────────────────────────────────────────┤
           │  L4   Agent floor       (CrewAI / LangGraph via AgentRuntime)│
           ├────────────────────────────────────────────────────────────┤
           │  L3   Graph             (PG authoritative + Kùzu analytical)│
           ├────────────────────────────────────────────────────────────┤
           │  L2.5 Semantic layer    (BSL on top of L3, Ibis, MCP)      │
           ├────────────────────────────────────────────────────────────┤
           │  L2   Compile           (Kedro pipelines)                  │
           ├────────────────────────────────────────────────────────────┤
           │  L1   Ingestion         (connectors → raw zone on MinIO)   │
           └────────────────────────────────────────────────────────────┘
```

### §11.1 L1 — Ingestion

**Purpose.** Pull from source-of-truth tools, write raw artifacts to MinIO. Nothing else.

**Contract (`sentinel.contracts.source.SourceV1`).**
```python
class SourceV1(BaseModel, frozen=True):
    name: str                         # e.g. "github"
    version: Literal["v1"] = "v1"
    cursor_kind: Literal["time", "id", "etag"]
    output_layout: str                # "raw/{source}/{entity}.jsonl"
    rate_limit: RateLimit
    secrets: list[str]                # env vars required
```

**Guarantees.**
- Idempotent for any `(source, cursor)` pair (FR-001).
- Writes only to `raw/` zone on MinIO; one JSONL file per entity per run.
- Emits OTel span `ingest.<source>` + OpenLineage `RunEvent` with output schema facet.
- Fails fast on secret misconfiguration — never logs a secret.

**Refuses.**
- Transforming data. Joins, filters, enrichment all happen in L2.
- Writing to the graph.
- Calling an LLM.

**Connectors (v2.0).** `github`, `jira`, `slack`, `confluence`, `google_docs`, `docs_impress`.

**Extension point.** Third parties ship connectors via entry point `sentinel.sources` (§29). A new source is a package, not a core change.

### §11.2 L2 — Compile

**Purpose.** Raw → clean → joined → graph-ready, using Kedro's layered catalog.

**Zones (follow Kedro conventions).**
- `raw/`     — exactly what L1 wrote.
- `intermediate/` — typed, deduped, normalized.
- `primary/` — joined, canonical entities and edges.
- `feature/` — derived features for embeddings and search.
- `model_output/` — embeddings, summaries, classifications.
- `reporting/` — digests and dashboards.

**Catalog skeleton (`conf/base/catalog.yml`).**
```yaml
raw_github_prs:
  type: pandas.JSONDataset
  filepath: s3://sentinel-raw/github/prs.jsonl
  credentials: minio
  load_args: {lines: true}
  save_args: {lines: true, orient: records}

int_commits:
  type: pandas.ParquetDataset
  filepath: s3://sentinel-intermediate/commits.parquet
  credentials: minio

prm_entities:
  type: pandas.ParquetDataset
  filepath: s3://sentinel-primary/entities.parquet
  credentials: minio

prm_edges:
  type: pandas.ParquetDataset
  filepath: s3://sentinel-primary/edges.parquet
  credentials: minio
```

**Guarantees.** Every Kedro node emits an OpenLineage event with `columnLineage` facet. Asset checks enforce row counts, null rates, PII tags.

### §11.3 L2.5 — Semantic Layer (BSL)

**Purpose.** Give agents **one** way to ask analytical questions. No ad-hoc SQL from agent code. All aggregate/metric queries go through Boring Semantic Layer models.

**Shape.** `src/sentinel/semantic/models/*.yml` (BSL format) defines dimensions, measures, and joins on top of `prm_*` datasets via Ibis. Exposed to agents via `semantic.call` skill; exposed to external tools via the BSL MCP server sidecar.

**Guarantees.**
- Any query an agent runs is nameable ("pr_cycle_time_p95_last_30d") and reproducible.
- Lineage: the BSL query planner emits OpenLineage events that tie the metric to its underlying columns.
- Governance: measures tagged with `data_classification` feed into LiteLLM routing (confidential measures cannot be sent to external providers).

### §11.4 L3 — Graph

**Purpose.** The graph is the product (§2). Compiled from `prm_entities` and `prm_edges` into PG (authoritative) and mirrored nightly to Kùzu (analytical).

**Schema (simplified).**
```sql
CREATE TABLE entities (
  id           uuid PRIMARY KEY,
  team_id      uuid NOT NULL,
  kind         text NOT NULL,            -- pr, commit, adr, story, user, channel, doc, ...
  source       text NOT NULL,
  source_id    text NOT NULL,
  title        text,
  body         text,
  embedding    vector(1536),
  metadata     jsonb,
  classification text NOT NULL DEFAULT 'internal',  -- public|internal|confidential
  created_at   timestamptz NOT NULL,
  updated_at   timestamptz NOT NULL,
  UNIQUE (source, source_id)
);
CREATE INDEX ON entities USING hnsw (embedding vector_cosine_ops);
CREATE INDEX ON entities (team_id, kind);
ALTER TABLE entities ENABLE ROW LEVEL SECURITY;

CREATE TABLE edges (
  src_id     uuid NOT NULL REFERENCES entities(id),
  dst_id     uuid NOT NULL REFERENCES entities(id),
  team_id    uuid NOT NULL,
  kind       text NOT NULL,
  weight     float NOT NULL DEFAULT 1.0,
  metadata   jsonb,
  PRIMARY KEY (src_id, dst_id, kind)
);
ALTER TABLE edges ENABLE ROW LEVEL SECURITY;
```

**RLS policies.** Every row carries `team_id`; policies restrict `SELECT`/`UPDATE` to sessions whose JWT contains that `team_id`, with an `org-admin` bypass role (NFR-007, ADR-028).

**Kùzu copy.** A nightly Kedro node exports entities + edges to a Kùzu database file, stored on MinIO. Agents read via the `graph.analytical_query` skill (Cypher). Read-only. Rebuilt from PG — never the other way around.

### §11.5 L4 — Agent Floor

**Purpose.** Run the five agents (§13). Route WorkOrders to crews. Mediate every tool call through policy, cost budgets, and tracing.

**Components.**
- `AgentRuntime` adapter (ADR-029): `CrewAIRuntime` default, `LangGraphRuntime` and `PydanticAIRuntime` alternates.
- `sentinel.llm.gateway` — every LLM call goes through LiteLLM with versioned tags (§30).
- `sentinel.llm.budget` — Redis-free, PG-backed token-bucket per `(agent, day)`. Soft cap warns; hard cap pauses the agent (NFR-008, ADR-033).
- `sentinel.safety.unwrap` — prompt-injection sanitizer at the L1→L2 boundary for any ingested content that later becomes part of an agent prompt.
- `sentinel.observability.lineage.job_run` — context manager every write-capable tool passes through.
- `sentinel.observability.decisions` — emits typed `Decision` events for any agent write action (product telemetry, distinct from LLM traces).

**Contract (`sentinel.contracts.agent.AgentV1`).**
```python
class AgentV1(BaseModel, frozen=True):
    name: str
    version: Literal["v1"] = "v1"
    role: Literal["analyst", "architect", "developer", "qa", "po"]
    prompt_version: str               # YYYY-MM-DD-N, git-tracked
    skill_refs: list[SkillRef]        # each carries skill_version
    llm_route: str                    # "analyst", "developer", ... -> see pins.yml
    data_classification: Literal["public", "internal", "confidential"]
    budget: BudgetPolicy              # soft/hard token caps per day
```

### §11.6 L5a — Human Surface

Django 5.2 LTS + `django-lasuite` + La Suite Docs (Impress) as the wiki/read surface. Digests, ADRs, drift reports, story lists — everything a human reads or edits — lives here. OIDC via ProConnect (or configured IdP). DRF for CRUD. Procrastinate for background jobs (ADR-032).

### §11.7 L5b — Machine Surface

FastAPI sidecar mounted behind Django. Hosts:
- `/graphql` — federated graph over entities + edges + metrics.
- `/mcp` — Sentinel's MCP server (graph, lineage, semantic, decisions tools).
- `/context/pr/{pr_id}` — the "related context" endpoint (FR-031, <2s p95).
- Server-Sent Events streams for agent output.

Front-door tracing: W3C `traceparent` → OTel span → (in gateway) Langfuse trace + OpenLineage `RunEvent` cross-linked via facets (§9 in review, now baked in).

---

## §12 The Three Flows

### §12.1 Ingestion Flow (`L1 → L2 → L3 → L2.5`)

Nightly (or on-demand via Dagster sensor):

```
sources ─► raw zone ─► Kedro (int → prm → feat → model_output) ─► PG entities/edges (authoritative)
                                                                ├► Kùzu nightly rebuild (analytical)
                                                                └► BSL models refresh (semantic)
```

Every hop emits OpenLineage. If a hop doesn't, the lineage-verify CI job fails the PR.

### §12.2 Audit Flow (`Dagster sensors → L3 checks → L5a digest`)

Continuously:

- **Graph-drift check:** an edge points at a node that doesn't exist → asset check fails → on-call paged.
- **PII classifier:** any column that matches PII patterns gets auto-tagged `confidential`; LiteLLM routing picks it up immediately.
- **Spec-drift check:** ADRs referenced from personas/skills but missing on disk → CI fail.
- **Eval gate (§31):** per-persona and per-skill evals; drop >2 points on a changed persona/skill fails the PR; ≥5-point nightly regression pages on-call.
- **Weekly digest:** Analyst agent produces a digest of decisions, drift, and open questions; written to Docs (Impress).

### §12.3 Query Flow (`L5b → L3/L2.5 → response`)

Synchronous, <2s p95:

```
client ──► /context/pr/42 ──► GraphQL resolver ──► PG (entities, edges, embeddings)
                                              └──► BSL (aggregated context, metric scorecards)
                              ◄────────────────────── JSON card
```

No LLM in this path. Context cards are **precomputed** during Audit Flow; the Query Flow only reads.

---

## §13 The Five Agents

Each agent has a charter, inputs, outputs, tools, and a definition of done. Adding a sixth is a PRD decision, not a config toggle (§3.2).

### §13.1 Analyst

- **Charter.** Understand the shape of the org's software work. Produce briefs, weekly digests, decision summaries.
- **Inputs.** Graph, semantic-layer metrics, Slack/commit timeline.
- **Outputs.** Markdown briefs written to Docs; `Decision` events with `kind=digest`.
- **Tools.** `graph.query`, `graph.analytical_query` (Kùzu), `semantic.call`, `docs.write`, `search.vector`.
- **LLM route.** `analyst` (see `docs/adrs/models/pins.yml`).
- **Evals.** `tests/evals/analyst_eval.py` — brief quality, digest coverage, hallucination rate.

### §13.2 Architect

- **Charter.** Own the architecture document and the ADR ledger. Detect drift.
- **Inputs.** ADR folder, architecture markdown, graph deltas.
- **Outputs.** Drafted ADRs, drift reports, architecture document updates.
- **Tools.** `graph.query`, `lineage.trace`, `adr.draft`, `docs.write`.
- **Evals.** drift-detection recall, ADR-completeness.

### §13.3 Developer

- **Charter.** Implement Scrum Master stories. Branch, commit, open PR. Never merges.
- **Inputs.** `story.md`, repo at HEAD, relevant context card.
- **Outputs.** Commits on a branch, PR body citing the story and relevant graph nodes.
- **Tools.** `repo.read`, `repo.write` (branch-only, signed), `test.run`, `lint.run`, `graph.query`.
- **Constraints.** Signed commits (sigstore/cosign); merges require human + QA gate; any commit touching `conf/` or `pixi.toml` needs human approval.
- **Evals.** story acceptance-criteria pass rate, PR size, lint-clean rate.

### §13.4 QA

- **Charter.** Gate stories. Attach evidence. Refuse on incomplete ACs.
- **Inputs.** `story.md`, PR diff, test output, Langfuse trace, OpenLineage run record.
- **Outputs.** `docs/prd/epic-NN/gate-NN-NN.md` with PASS/FAIL and citations.
- **Tools.** `repo.read`, `test.run`, `trace.read`, `lineage.read`, `docs.write`.
- **Evals.** false-pass rate (calibrated on committed regression fixtures).

### §13.5 Product Owner (PO)

- **Charter.** Run the checklist. Shard the PRD. Mark stories done only when QA evidence supports it.
- **Inputs.** PRD, architecture doc, story files, QA gate files.
- **Outputs.** Updated story statuses; Master Checklist deltas; epic-completion reports.
- **Tools.** `docs.read`, `docs.write`, `story.update`.
- **Evals.** checklist-coverage, premature-done rate.

---

## §14 Runtime Topology

One dev host (docker-compose) and one production cluster (OpenShift, Helm). Same image set, different values files.

```
                   ┌──────────────────────────────────────────────────────┐
                   │  Ingress (nginx on dev, OpenShift Route in prod)     │
                   └──────────────────┬───────────────────────────────────┘
                                      │
            ┌─────────────────────────┴──────────────────────────┐
            │                                                    │
  ┌─────────▼─────────┐                               ┌──────────▼──────────┐
  │ Django 5.2 LTS    │  ←── sidecar ──►              │ FastAPI (L5b)       │
  │ + django-lasuite  │                                │ GraphQL · MCP · SSE │
  │ + Impress (Docs)  │                                └──────────┬──────────┘
  │ (L5a)             │                                           │
  └─────────┬─────────┘                                           │
            │                                                     │
            │               ┌─────────────────────────┐           │
            └──────────────►│ LiteLLM gateway (L4)    │◄──────────┘
                            │ + sentinel.llm.budget   │
                            │ + sentinel.safety.*     │
                            │ + AgentRuntime adapter  │
                            └───────────┬─────────────┘
                                        │
                 ┌──────────────────────┼──────────────────────┐
                 │                      │                      │
         ┌───────▼────────┐   ┌─────────▼────────┐   ┌─────────▼────────┐
         │ CrewAI crews   │   │ LangGraph crews  │   │ PydanticAI       │
         │ (default)      │   │ (per-WO override)│   │ (reserved)       │
         └───────┬────────┘   └─────────┬────────┘   └─────────┬────────┘
                 │                      │                      │
                 └──────────────────────┼──────────────────────┘
                                        │
                          ┌─────────────▼─────────────┐
                          │ Tools (graph, lineage,    │
                          │ semantic, repo, docs,     │
                          │ test, search)             │
                          └─────┬──────────────┬──────┘
                                │              │
            ┌───────────────────┘              └──────────────────┐
            │                                                     │
    ┌───────▼────────┐     ┌──────────────────┐        ┌──────────▼──────────┐
    │ PostgreSQL 16  │     │ KùzuDB (embed)   │        │ Dagster + Kedro     │
    │ (entities,     │     │ analytical graph │        │ pipelines (L1→L2)   │
    │ edges, vectors,│     │ (read-only copy) │        └──────────┬──────────┘
    │ budget, WO,    │     └──────────────────┘                   │
    │ procrastinate) │                                            │
    └───────┬────────┘                                            │
            │                                                     │
            │                ┌──────────────────┐                 │
            └────────────────► MinIO (S3 API)   ◄─────────────────┘
                             │ raw/int/prm/...  │
                             └────────┬─────────┘
                                      │
                          ┌───────────▼────────────┐
                          │ Observability stack    │
                          │ OTel · Tempo · Loki    │
                          │ Langfuse · Marquez     │
                          │ Grafana (Factory Floor)│
                          └────────────────────────┘
```

Ten-ish deployments you can count on a hand and a half:
1. Django + Impress + FastAPI sidecar
2. LiteLLM gateway
3. Agent worker pool (CrewAI / LangGraph / PydanticAI)
4. Dagster webserver + daemon
5. PostgreSQL 16 (pgvector)
6. MinIO
7. Langfuse
8. Marquez (OpenLineage backend)
9. OTel collector + Tempo + Loki + Grafana
10. procrastinate worker pool
```

Airgap deploys collapse external providers (OpenAI/Anthropic) into a local vLLM behind LiteLLM; no other topology changes.


---

# PART IV — IMPLEMENTATION READY

This part is meant to be read with an editor open. Paths, file contents, and commands are production-ready unless marked `TODO`. The reference implementation lives at [`rxm7706/unity-data-stack`](https://github.com/rxm7706/unity-data-stack); where a path matches that repo, the intent is copy-compatible.

## §15 Repository Layout

```
sentinel/
├── pixi.toml
├── pixi.lock
├── pyproject.toml
├── README.md
├── CLAUDE.md                       # 20 files a new joiner reads in order
├── CODEOWNERS                      # per-layer ownership
├── Makefile                        # shims → pixi tasks
├── bmm/                            # BMAD-METHOD v6.3.x install dir
│   ├── agents/                     # analyst.md, pm.md, architect.md, ...
│   └── workflows/
├── docs/
│   ├── brief.md
│   ├── prd/
│   ├── architecture/
│   ├── adrs/
│   │   ├── 0001-pixi.md  …  0033-cost-budget.md
│   │   └── models/pins.yml         # model pin file (§30)
│   ├── runbooks/                   # litellm-outage, marquez-down, pg-restore, ...
│   ├── ops/
│   │   ├── capacity-plan.md
│   │   └── slos.yml
│   └── security/
│       └── threat-model.md
├── conf/
│   ├── base/
│   │   ├── catalog.yml
│   │   ├── parameters.yml
│   │   └── logging.yml
│   ├── local/                      # git-ignored
│   └── prod/
├── src/sentinel/
│   ├── __init__.py
│   ├── contracts/                  # §29 — versioned extension contracts
│   │   ├── __init__.py
│   │   ├── source.py               # SourceV1
│   │   ├── agent.py                # AgentV1
│   │   ├── skill.py                # SkillV1
│   │   ├── tool.py                 # ToolV1
│   │   ├── semantic.py             # SemanticModelV1
│   │   ├── llm_route.py            # LLMRouteV1
│   │   └── emitter.py              # LineageEmitterV1
│   ├── ingest/                     # L1 — one file per source
│   │   ├── github.py
│   │   ├── jira.py
│   │   ├── slack.py
│   │   ├── confluence.py
│   │   ├── google_docs.py
│   │   └── docs_impress.py
│   ├── pipelines/                  # L2 — Kedro pipelines
│   │   ├── __init__.py
│   │   ├── compile/
│   │   ├── enrich/
│   │   ├── embed/
│   │   ├── graph_build/
│   │   └── reporting/
│   ├── semantic/                   # L2.5 — BSL models + MCP sidecar
│   │   ├── models/                 # *.yml BSL definitions
│   │   ├── mcp_server.py
│   │   └── registry.py
│   ├── graph/                      # L3
│   │   ├── pg.py                   # authoritative writes
│   │   ├── analytical.py           # Kùzu rebuild job + reader
│   │   ├── schema.sql
│   │   └── rls.sql
│   ├── agents/                     # L4
│   │   ├── runtime/                # AgentRuntime adapter (ADR-029)
│   │   │   ├── __init__.py
│   │   │   ├── protocol.py
│   │   │   ├── crewai_runtime.py
│   │   │   ├── langgraph_runtime.py
│   │   │   └── pydantic_ai_runtime.py
│   │   ├── personas/               # role markdowns (Analyst, Architect, ...)
│   │   ├── crews/                  # CrewAI crew definitions
│   │   ├── graphs/                 # LangGraph state graphs
│   │   ├── skills/
│   │   │   ├── sentinel/           # our private skills
│   │   │   │   ├── graph_query/
│   │   │   │   ├── graph_analytical_query/
│   │   │   │   ├── lineage_trace/
│   │   │   │   └── semantic_call/
│   │   │   └── community/          # git submodule: addyosmani/agent-skills
│   │   └── tools/                  # tool belt implementations
│   ├── llm/                        # LiteLLM gateway (§23) + budget + safety
│   │   ├── gateway.py
│   │   ├── budget.py
│   │   ├── routes.py
│   │   └── cache.py
│   ├── safety/
│   │   ├── unwrap.py               # prompt-injection sanitizer at L1→L2
│   │   └── classifier.py
│   ├── observability/              # §24
│   │   ├── otel.py
│   │   ├── langfuse.py
│   │   ├── lineage.py              # openlineage + job_run context manager
│   │   └── decisions.py            # Decision event type
│   ├── api/                        # L5b
│   │   ├── main.py                 # FastAPI app
│   │   ├── graphql/
│   │   ├── mcp/
│   │   └── context.py              # /context/pr/{id}
│   └── web/                        # L5a (Django + django-lasuite)
│       ├── manage.py
│       ├── sentinel_web/
│       │   ├── settings/{base,dev,prod}.py
│       │   ├── urls.py
│       │   └── asgi.py
│       └── apps/
│           ├── core/
│           ├── docs_integration/   # embeds Impress
│           └── digests/
├── tests/
│   ├── unit/
│   ├── integration/
│   ├── evals/                      # Inspect AI suites (§31)
│   │   ├── analyst_eval.py
│   │   ├── architect_eval.py
│   │   ├── developer_eval.py
│   │   ├── qa_eval.py
│   │   ├── po_eval.py
│   │   └── skills/
│   └── e2e/
├── infra/
│   ├── docker-compose.yml          # dev stack
│   ├── helm/sentinel/              # chart
│   └── openshift/                  # templates + overlays
└── .github/workflows/
    ├── ci.yml                      # lint + unit + eval-gate + lineage-verify
    ├── nightly.yml                 # full eval suite + Kùzu rebuild
    ├── release.yml                 # cosign + SBOM + Helm publish
    └── registry-verify.yml         # §29
```

## §16 `pixi.toml` (complete)

```toml
[project]
name          = "sentinel"
version       = "0.2.0"
description   = "AI software factory — Sentinel v2.0"
authors       = ["Sentinel team"]
channels      = ["conda-forge"]
platforms     = ["linux-64", "osx-arm64"]

[dependencies]
python        = "3.12.*"
postgresql    = "16.*"
nodejs        = "20.*"
pre-commit    = "*"
git           = "*"
uv            = "*"

[pypi-dependencies]
# --- Data plane ---
kedro                    = "1.3.*"
kedro-datasets           = {version = "*", extras = ["pandas", "pandas-parquet", "s3"]}
kedro-dagster            = "0.6.*"
dagster                  = "1.10.*"
dagster-webserver        = "*"
dagster-postgres         = "*"
dagster-aws              = "*"
dagster-openlineage      = "*"
openlineage-python       = "*"
openlineage-integration-common = "*"
pandas                   = ">=2.2"
polars                   = "*"
pyarrow                  = "*"
ibis-framework           = {version = "*", extras = ["duckdb", "postgres"]}
boring-semantic-layer    = "*"

# --- Graph & storage ---
psycopg                  = {version = "*", extras = ["binary", "pool"]}
sqlalchemy               = ">=2.0"
pgvector                 = "*"
kuzu                     = "*"
minio                    = "*"
s3fs                     = "*"

# --- LLM plane ---
litellm                  = "*"
langfuse                 = "*"
anthropic                = "*"
openai                   = "*"

# --- Agent plane ---
crewai                   = "*"
crewai-tools             = "*"
langgraph                = "*"
langchain                = "*"
pydantic-ai              = "*"

# --- Web plane ---
django                   = "5.2.*"         # LTS until Apr 2028
django-lasuite           = "*"
djangorestframework      = "*"
django-filter            = "*"
procrastinate            = "*"
fastapi                  = "*"
uvicorn                  = {version = "*", extras = ["standard"]}
strawberry-graphql       = {version = "*", extras = ["fastapi"]}
sse-starlette            = "*"
httpx                    = "*"

# --- MCP ---
mcp                      = "*"

# --- Observability ---
opentelemetry-sdk        = "*"
opentelemetry-exporter-otlp = "*"
opentelemetry-instrumentation-fastapi = "*"
opentelemetry-instrumentation-django  = "*"
prometheus-client        = "*"

# --- Testing / Eval / Quality ---
pytest                   = "*"
pytest-asyncio           = "*"
hypothesis               = "*"
vcrpy                    = "*"
inspect-ai               = "*"
ruff                     = "*"
mypy                     = "*"

# --- Security / Supply chain ---
cyclonedx-py             = "*"
syft                     = "*"            # SBOM generator (via conda-forge if available; else CI-only)

[tasks]
# --- Dev loop ---
dev-up       = "docker compose -f infra/docker-compose.yml up -d"
dev-down     = "docker compose -f infra/docker-compose.yml down"
seed         = "python -m sentinel.cli seed"
doctor       = "python -m sentinel.cli doctor"
logs         = "python -m sentinel.cli logs"      # unified Langfuse+OTel+OL view

# --- Quality gates ---
lint         = "ruff check src tests"
typecheck    = "mypy src"
test         = "pytest -q"
qa-gate      = "python -m sentinel.cli qa-gate"   # story-scoped gate
registry-verify = "python -m sentinel.cli registry verify"
lineage-verify  = "python -m sentinel.cli lineage verify --diff-against=main"

# --- Data plane ---
ingest-github     = "python -m sentinel.ingest.github"
ingest-jira       = "python -m sentinel.ingest.jira"
ingest-slack      = "python -m sentinel.ingest.slack"
ingest-confluence = "python -m sentinel.ingest.confluence"
ingest-gdocs      = "python -m sentinel.ingest.google_docs"
ingest-docs       = "python -m sentinel.ingest.docs_impress"
compile-graph     = "kedro run --pipeline=graph_build"
rebuild-kuzu      = "kedro run --pipeline=kuzu_rebuild"
dagster-dev       = "dagster dev -h 0.0.0.0 -p 3001"

# --- Web plane ---
web-migrate   = "python -m sentinel.web.manage migrate"
web-run       = "python -m sentinel.web.manage runserver 0.0.0.0:8000"
api-run       = "uvicorn sentinel.api.main:app --reload --host 0.0.0.0 --port 8001"
procrastinate-worker = "procrastinate --app=sentinel.web.procrastinate_app worker"

# --- Agent plane ---
agent-run    = "python -m sentinel.agents.cli run"
agent-eval   = "inspect eval tests/evals"
agent-eval-gate = "python -m sentinel.cli eval-gate"

# --- BMAD ---
bmad-install = "npx bmad-method install"

# --- Release ---
release      = "python -m sentinel.cli release"   # sbom + cosign + helm publish
replay       = "python -m sentinel.cli replay"    # pixi run replay <work_order_id>

[feature.airgap.dependencies]
vllm         = "*"
[environments]
default = []
airgap  = ["airgap"]
```

## §17 Spec-kit Artifacts

Install: `uvx --from specify-cli specify init --here --ai claude`.

Produces the `.specify/` tree; we use it in the straight `constitution → specify → plan → tasks → implement` flow (`/clarify` if the user-story is ambiguous; `/analyze` before `implement` for cross-artifact validation).

**Wiring to BMAD:** each BMAD story emitted by the SM (§9) carries a `spec_id:` frontmatter key that points to a spec-kit spec file. The Dev agent's first action is `specify plan <spec_id>` which materializes tasks. This is how "the spec is executable" actually lands.

## §18 Persona Markdowns

One markdown per role, under `src/sentinel/agents/personas/`. Every file starts with versioned frontmatter (ADR-031):

```yaml
---
role: analyst
prompt_version: 2026-04-19-1
skill_refs:
  - {name: graph.query,            version: 2026-04-10-1}
  - {name: graph.analytical_query, version: 2026-04-15-1}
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

The `sentinel.llm.gateway` reads the frontmatter on every call and stamps `prompt_version`, `skill_versions[]`, `model_snapshot`, and `route_version` on the Langfuse trace. Replay (`pixi run replay <work_order_id>`) re-loads that exact persona snapshot from git.

## §19 Kedro Pipelines

Catalog in `conf/base/catalog.yml` (skeleton in §11.2). Pipelines under `src/sentinel/pipelines/`:

- `compile/` — raw → intermediate → primary.
- `enrich/` — tags, classifications (including PII), cross-source joins.
- `embed/` — generate vectors for entities (batched via LiteLLM).
- `graph_build/` — write `entities` / `edges` to PG; emit OpenLineage with `columnLineage`.
- `kuzu_rebuild/` — nightly dump PG → Kùzu file on MinIO.
- `reporting/` — weekly digest inputs.

Every node wraps through `sentinel.observability.lineage.job_run(...)`; missing events fail `pixi run lineage-verify`.

## §20 Dagster Code Locations (`kedro-dagster`)

`definitions.py` is generated:

```python
# src/sentinel/dagster_defs.py
from kedro_dagster import KedroProjectTranslator

translator = KedroProjectTranslator(
    project_path=".",
    env="base",
)
defs = translator.to_definitions()
```

Dagster sensors:

- `github_ingest_sensor` — tick every 15 min; materialize `raw_github_prs` when new cursor.
- `drift_sensor` — fires the Architect agent when graph asset-checks fail.
- `weekly_digest_schedule` — Mondays 08:00 local; fires the Analyst agent.
- `eval_nightly_schedule` — 03:00 UTC; runs full Inspect AI suite; exports to Grafana.

## §21 CrewAI Crew (default)

`src/sentinel/agents/crews/factory_crew.py`:

```python
from crewai import Agent, Crew, Task
from sentinel.agents.runtime.crewai_runtime import load_persona

analyst   = load_persona("analyst")      # reads personas/analyst.md + frontmatter
architect = load_persona("architect")
developer = load_persona("developer")
qa        = load_persona("qa")
po        = load_persona("po")

def factory_crew(wo):
    return Crew(
        agents=[analyst, architect, developer, qa, po],
        tasks=[
            Task(description=wo.brief,    agent=analyst),
            Task(description=wo.architect, agent=architect),
            Task(description=wo.story,    agent=developer),
            Task(description=wo.gate,     agent=qa),
            Task(description=wo.accept,   agent=po),
        ],
        process="sequential",
        verbose=False,
    )
```

CrewAI is loaded through `AgentRuntime` (ADR-029); WorkOrders may override with `runtime: langgraph`.

## §22 LangGraph Alternate

For WorkOrder types that benefit from explicit state + retries (e.g. `story-impl`), `src/sentinel/agents/graphs/story_impl.py` defines a LangGraph StateGraph with nodes `plan → implement → test → fix? → review`. Dispatcher chooses runtime:

```python
RUNTIME_BY_WO = {
    "digest":     "crewai",
    "story-impl": "langgraph",
    "adr-draft":  "crewai",
}
```

## §23 LiteLLM Gateway

`src/sentinel/llm/gateway.py` wraps every call:

```python
async def complete(*, persona, messages, classification, wo_id, **kw):
    route = resolve_route(persona.llm_route, classification)   # from pins.yml
    await budget.acquire(persona.name, estimated_tokens=count_tokens(messages))
    with langfuse.trace(name=persona.name) as t, otel.span("llm.call"):
        t.update(
            prompt_version   = persona.prompt_version,
            skill_versions   = [s.version for s in persona.skill_refs],
            model_snapshot   = route.model_snapshot,
            route_version    = route.version,
            work_order_id    = wo_id,
            data_classification = classification,
        )
        resp = await litellm.acompletion(model=route.model, messages=messages, **kw)
        budget.settle(persona.name, actual_tokens=resp.usage.total_tokens, usd=resp.cost)
        return resp
```

Route resolution respects `data_classification`: `confidential` never leaves the perimeter in non-airgap prod; `airgap` environment routes everything to local vLLM.

## §24 Observability

- **OTel:** FastAPI + Django + worker pool auto-instrumented; custom spans for ingestion, pipelines, agents.
- **Langfuse:** every `llm.complete` call traced; dashboards for cost by agent/day, eval scores.
- **OpenLineage + Marquez:** every Kedro node and every agent write tool emits `RunEvent`; `columnLineage` facet required for primary/feature writes; `traceparent` facet + `openlineage.run_id` span attr cross-link traces ↔ lineage (ADR-027, FR-081).
- **Decisions:** `sentinel.observability.decisions.emit(kind=..., wo_id=..., payload=...)` writes to PG and ships to Loki; separate channel from LLM traces.
- **Grafana "Factory Floor" dashboard:** one screen — five agents' current work, queue depth, cost burn, last eval score, last lineage gate pass.

## §25 Storage

- **MinIO:** `sentinel-raw`, `sentinel-intermediate`, `sentinel-primary`, `sentinel-feature`, `sentinel-model`, `sentinel-reporting`, `sentinel-graph-snapshots` (Kùzu dumps), `sentinel-backups`. Versioning on all.
- **PostgreSQL 16:** schemas — `graph` (entities, edges), `audit` (decisions), `agents` (work_orders, artifacts, budget), `web` (Django), `procrastinate`. pgvector extension. RLS on every content table.
- **KùzuDB:** embedded library; file rebuilt nightly; agents open read-only.
- **Filesystem:** `docs/`, `conf/`, `src/` committed; `conf/local/` ignored.

## §26 Django + `django-lasuite` + Docs (Impress)

- Django 5.2 LTS base, `django-lasuite` wired for OIDC/ProConnect, `core` app for org/team/user models with RLS-aware managers.
- `docs_integration` app embeds La Suite Docs (Impress) as an iframe with SSO-passed auth; Impress runs as its own deployment (Node 20 + PG schema `impress`).
- Procrastinate worker executes: nightly digest compile, backup cron, SBOM on release, eval nightly fan-out.

## §27 Boring Semantic Layer (L2.5)

`src/sentinel/semantic/models/pr_metrics.yml`:

```yaml
name: pr_metrics
source: prm_prs                       # Ibis-visible primary table
dimensions:
  - {name: team,       expr: team_id}
  - {name: repo,       expr: repo}
  - {name: opened_day, expr: date_trunc('day', opened_at)}
measures:
  - {name: cycle_time_p95,  agg: p95,  expr: closed_at - opened_at}
  - {name: review_count,    agg: count, expr: review_id}
tags:
  data_classification: internal
```

Agents call `semantic.call(model="pr_metrics", measures=["cycle_time_p95"], dims=["team"], range=[-30d,now])`. BSL plans via Ibis → DuckDB over Parquet (or PG, for fresh data). Every call emits OpenLineage tying the measure back to columns.

## §28 Agent-Skills Composition

Personas reference skills by name + version; the runtime resolves them from:
1. `src/sentinel/agents/skills/sentinel/` (our private skills, versioned in-repo).
2. `src/sentinel/agents/skills/community/` (git submodule → `addyosmani/agent-skills`, SHA-pinned).

A skill is a directory with `SKILL.md` + optional helpers; `SKILL.md` frontmatter carries `skill_version`. Skill resolution is lazy (loaded on first tool call, cached). Skill changes require a PR touching `skill_version`; CI refuses a persona that references a missing or wrong-versioned skill.


---

# PART V — SHIP IT

Part V is what takes Sentinel from "clever architecture" to "deployable in a regulated EU public-sector environment." Each section is load-bearing; none is optional.

## §29 Extension Contracts & Registry

Every extension point in Sentinel — sources, agents, skills, tools, semantic models, LLM routes, OpenLineage emitters — is a **frozen Pydantic contract** plus a **discovery hook via Python entry points**. Adding a new source, agent, or tool is a package, not a patch.

### §29.1 The contracts module

`src/sentinel/contracts/__init__.py`:

```python
from .source     import Source, SourceV1
from .agent      import Agent,  AgentV1
from .skill      import Skill,  SkillV1
from .tool       import Tool,   ToolV1
from .semantic   import SemanticModel, SemanticModelV1
from .llm_route  import LLMRoute, LLMRouteV1
from .emitter    import LineageEmitter, LineageEmitterV1

__all__ = [
    "Source", "SourceV1",
    "Agent", "AgentV1",
    "Skill", "SkillV1",
    "Tool", "ToolV1",
    "SemanticModel", "SemanticModelV1",
    "LLMRoute", "LLMRouteV1",
    "LineageEmitter", "LineageEmitterV1",
]
```

Every `*V1` model is `frozen=True` and declares `version: Literal["v1"]`. Bumping a contract to V2 requires a new ADR, coexists with V1 for ≥1 minor release, and offers a deprecation warning.

### §29.2 Entry-point discovery

`pyproject.toml` is the single canonical source for extensions shipped in-repo:

```toml
[project.entry-points."sentinel.sources"]
github        = "sentinel.ingest.github:GitHubSource"
jira          = "sentinel.ingest.jira:JiraSource"
slack         = "sentinel.ingest.slack:SlackSource"
confluence    = "sentinel.ingest.confluence:ConfluenceSource"
google_docs   = "sentinel.ingest.google_docs:GoogleDocsSource"
docs_impress  = "sentinel.ingest.docs_impress:DocsImpressSource"

[project.entry-points."sentinel.agents"]
analyst   = "sentinel.agents.personas.analyst:AnalystAgent"
architect = "sentinel.agents.personas.architect:ArchitectAgent"
developer = "sentinel.agents.personas.developer:DeveloperAgent"
qa        = "sentinel.agents.personas.qa:QAAgent"
po        = "sentinel.agents.personas.po:POAgent"

[project.entry-points."sentinel.skills"]
"graph.query"              = "sentinel.agents.skills.sentinel.graph_query"
"graph.analytical_query"   = "sentinel.agents.skills.sentinel.graph_analytical_query"
"lineage.trace"            = "sentinel.agents.skills.sentinel.lineage_trace"
"semantic.call"            = "sentinel.agents.skills.sentinel.semantic_call"

[project.entry-points."sentinel.tools"]
"repo.read"   = "sentinel.agents.tools.repo:RepoReadTool"
"repo.write"  = "sentinel.agents.tools.repo:RepoWriteTool"
"docs.write"  = "sentinel.agents.tools.docs:DocsWriteTool"
"test.run"    = "sentinel.agents.tools.test:TestRunTool"

[project.entry-points."sentinel.llm_routes"]
analyst     = "sentinel.llm.routes:AnalystRoute"
architect   = "sentinel.llm.routes:ArchitectRoute"
developer   = "sentinel.llm.routes:DeveloperRoute"
qa          = "sentinel.llm.routes:QARoute"
po          = "sentinel.llm.routes:PORoute"
```

Third-party packages (e.g. `sentinel-ingest-gitea`) publish their own entry points and drop into a deployment with `pixi add sentinel-ingest-gitea`.

### §29.3 Registry CLI

```
pixi run sentinel registry list sources
pixi run sentinel registry show agent analyst
pixi run sentinel registry verify
```

`registry verify` walks every entry point, imports it, validates it against its `*V1` contract, and exits non-zero on any mismatch. CI runs it on every PR (`registry-verify.yml`).

## §30 Prompt & Model Versioning

**Problem it solves.** Without this, a trace from last Tuesday cannot be replayed. "Why did the agent say X?" becomes unanswerable. Unacceptable for an audit surface.

**Three parts.**

1. **Version pins in frontmatter.**
   - Every persona markdown carries `prompt_version: YYYY-MM-DD-N`.
   - Every skill directory's `SKILL.md` carries `skill_version: YYYY-MM-DD-N`.
   - A PR that changes the body of a persona or skill MUST bump its version in the same commit (pre-commit hook enforces).

2. **Gateway stamps every call.** `sentinel.llm.gateway.complete(...)` attaches to every Langfuse trace:
   - `prompt_version`
   - `skill_versions[]` (resolved from the persona's `skill_refs`)
   - `model_snapshot` (e.g. `anthropic/claude-sonnet-4@2026-03-15`)
   - `route_version` (from `pins.yml`)
   - `work_order_id` and `data_classification`

3. **Model-pin file.** `docs/adrs/models/pins.yml` is the single source of truth:

```yaml
analyst:
  current:  anthropic/claude-sonnet-4@2026-03-15
  previous: anthropic/claude-sonnet-4@2025-12-10
  rollback: immediate
architect:
  current:  anthropic/claude-sonnet-4@2026-03-15
  previous: anthropic/claude-opus-4@2026-01-20
  rollback: 24h
developer:
  current:  anthropic/claude-sonnet-4@2026-03-15
  previous: anthropic/claude-opus-4@2026-01-20
  rollback: 24h
qa:
  current:  anthropic/claude-haiku-4-5@2026-02-01
  previous: anthropic/claude-haiku-4-5@2025-10-01
  rollback: immediate
po:
  current:  anthropic/claude-haiku-4-5@2026-02-01
  previous: anthropic/claude-haiku-4-5@2025-10-01
  rollback: immediate
```

Upgrading a pin = a PR that flips `current`/`previous` AND attaches an Inspect AI eval run that beats the incumbent. Rolling back = flipping the two. `pixi run replay <work_order_id>` reads a past trace, re-loads the git-snapshotted persona/skill/pins, and re-runs deterministically.

## §31 Eval-as-CI

Inspect AI suites live at:

- `tests/evals/<role>_eval.py` — per-persona (Analyst, Architect, Developer, QA, PO).
- `tests/evals/skills/<skill>.py` — per-skill (graph.query, semantic.call, ...).
- `tests/evals/fixtures/` — committed regression fixtures; a failure MUST be reproducible.

**Gates.**

- **PR gate (`agent-evals-gate`).** Runs on any PR that touches a persona, skill, prompt, or pin file. Fails if any eval score drops >2 points vs `main`.
- **Nightly (`nightly.yml`).** Full suite. Results → Grafana. ≥5-point regression pages on-call.
- **Lineage tie-in.** Every eval run emits an OpenLineage `RunEvent`, so an artifact's lineage can include "descended from model that failed eval X."

Persona/prompt PRs without a linked eval run are blocked by CODEOWNERS + branch protection.

## §32 Threat Model & Supply Chain

### §32.1 STRIDE (`docs/security/threat-model.md`)

| Threat                       | Asset                     | Mitigation                                                                                           |
| ---------------------------- | ------------------------- | ---------------------------------------------------------------------------------------------------- |
| Spoofing                     | Agent identity            | Workload identity (SPIFFE/SPIRE) or OIDC to k8s SA; no shared service tokens                         |
| Tampering (prompt injection) | Ingested content          | `sentinel.safety.unwrap` at the L1→L2 boundary; agent-visible content passes through a sanitizer   |
| Repudiation                  | Agent decisions           | Langfuse traces + OpenLineage events + `decisions` table, all WORM-retained                        |
| Information disclosure       | PII in embeddings         | `lineage.pii` classifier; `confidential` rows routed to local vLLM only                           |
| Denial of service            | LLM rate limits           | Per-agent per-day token ceilings (ADR-033); priority queue; Dagster run-queue backpressure           |
| Elevation of privilege       | Developer write           | Branch-only, signed commits (sigstore/cosign); merges require human + QA gate                        |

### §32.2 Supply chain

- **SBOM (CycloneDX)** generated by `syft` on every release; attached to GitHub Release.
- **Image signing:** `cosign` — keyless (GitHub OIDC) in connected mode; offline key in airgap.
- **Pixi lock verified:** CI runs `pixi install --frozen`; a drifted lock fails.
- **Community agent-skills** pinned by submodule SHA; sync is a PR, not a cronjob.

### §32.3 Secrets

- **ExternalSecrets operator** is mandatory; no Helm values carry secrets.
- **OAuth tokens** per-source rotated on schedule, stored in Vault.
- **LLM keys split by classification** — different keys for `public`/`internal`/`confidential` so a leak is scoped.

## §33 Capacity, SLOs, Runbooks, Disaster Recovery

### §33.1 Capacity plan (`docs/ops/capacity-plan.md`, targets for Phase 4)

| Dimension                    | Target                                        | Alert at  |
| ---------------------------- | --------------------------------------------- | --------- |
| LLM cost                     | $X/agent/day soft, $Y/agent/day hard          | 80% soft  |
| Tokens per WorkOrder         | p50 < 4k, p95 < 20k                            | p95 > 30k |
| Ingestion lag (Slack/GH)     | < 15 min p95                                   | > 30 min  |
| `/context/pr` latency      | < 2s p95                                       | > 3s      |
| Marquez events/sec           | peak 500/s sustained                          | > 1000/s  |
| PG size (Phase 4 end)        | < 200 GB                                       | > 150 GB  |

`$X`/`$Y` filled in at Phase 1 exit with real usage data. Backpressure: Dagster queue + LiteLLM fallback + `sentinel.llm.budget` token-bucket. Prompt cache on by default; LiteLLM response cache on deterministic calls only (`temperature=0`, seed pinned).

### §33.2 SLOs (`docs/ops/slos.yml`, 28-day windows)

```yaml
- name: context-card-latency
  sli:  "http_request_duration_seconds{route='/context/pr'} p95"
  slo:  2.0
  window: 28d
  budget: 1%
- name: digest-freshness
  sli:  "time_since_last_successful{job='analyst.weekly_digest'} p95"
  slo:  86400       # 24h
  budget: 2%
- name: lineage-completeness
  sli:  "ratio(datasets_with_column_lineage / datasets_total)"
  slo:  0.98
  window: 7d
```

### §33.3 Runbooks (`docs/runbooks/`, minimum for Phase 4)

`litellm-outage.md`, `marquez-down.md`, `pg-restore.md`, `docs-impress-offline.md`, `agent-runaway-cost.md`, `poisoned-ingestion.md`. Every raised `sentinel.*` exception carries a `help_url` that points here.

### §33.4 Disaster recovery

- **Postgres:** daily logical dump to MinIO + WAL-G continuous archiving. RPO 15 min, RTO 2 h.
- **MinIO:** versioned buckets; nightly cross-region replication (non-airgap) or offline-media rotation (airgap).
- **Replay (FR-090):** `pixi run sentinel replay <work_order_id>` rehydrates the full run from `{run_record, graph_snapshot_pointer, prompt_pins, model_pins}`.
- **Chaos drills, quarterly:** pull LiteLLM 30 min; pull Marquez 30 min; restore PG from yesterday. Failing a drill blocks the next release.

## §34 CI/CD & Deployment

### §34.1 GitHub Actions workflows

- `ci.yml` — ruff · mypy · pytest unit · pytest integration · `pixi run lint` · `pixi run lineage-verify` · `pixi run registry-verify` · `pixi run agent-eval-gate`.
- `nightly.yml` — full Inspect AI suite; Kùzu rebuild; retention sweep; publish scores to Grafana.
- `release.yml` — `cyclonedx-py` SBOM, `syft` scan, `cosign` sign images, Helm chart publish to OCI registry.
- `registry-verify.yml` — dedicated fast gate for extension contracts.

### §34.2 Helm chart (`infra/helm/sentinel`)

One umbrella chart with subcharts: `django-web`, `fastapi-sidecar`, `litellm`, `agent-workers`, `procrastinate`, `dagster`, `langfuse`, `marquez`, `otel-collector`, `impress`, `minio`, `postgres`. Values per environment: `dev`, `prod`, `airgap`.

### §34.3 OpenShift

Templates under `infra/openshift/`. Routes + NetworkPolicies + SecurityContextConstraints restricted. `airgap` overlay replaces external LLM routes with a vLLM deployment.

## §35 Rollout (Four Phases)

Each phase is ~1 quarter with one staff engineer + Claude Code, or a 2-person squad.

### Phase 1 — Foundation (Q1)

- **Exit criteria.** `pixi run doctor` green; GitHub + Jira + Slack ingestion writing raw zone; first Kedro pipeline to `primary`; PG + MinIO + LiteLLM + Langfuse up; first Inspect AI eval on Analyst green; spec-kit + BMAD installed; Factory Floor dashboard shows five agents at rest; `registry verify` passes.
- **Not yet.** Kùzu, Impress, LangGraph runtime, airgap.

### Phase 2 — Graph & Agents (Q2)

- **Exit.** Confluence + Google Docs + Docs (Impress) ingestion; primary → graph build; first weekly digest shipped to Impress; Analyst + Architect agents in production; OpenLineage complete with `columnLineage` on every primary dataset; `lineage-verify` green; per-persona eval gates in CI.

### Phase 3 — Factory Loop (Q3)

- **Exit.** Developer + QA + PO agents shipping real PRs from real BMAD stories; `/context/pr` live and under 2s p95; Kùzu analytical graph rebuilt nightly; BSL semantic layer exposed to agents via `semantic.call` and to external tools via MCP; `AgentRuntime` adapter in use with LangGraph override for `story-impl`; quarterly chaos drill executed.

### Phase 4 — Hardening & Airgap (Q4)

- **Exit.** SBOM + cosign on every release; SLOs measured on 28-day window and met; DR drill successful (PG restore + MinIO failover); airgap build verified on a network-isolated host with vLLM; threat model signed off by security; EU-public-sector pilot onboarded.

---

# PART VI — APPENDICES

## §A Glossary

- **L1–L5b** — the six layers in §11.
- **WorkOrder** — a unit of agent work (one story, one digest, one ADR). Immutable once accepted; has `id`, `type`, `inputs`, `prompt_pins`, `model_pins`, `artifacts`.
- **Artifact** — the committed output of a WorkOrder (markdown, commit, PR, dashboard). Addressable by `artifact:sha256:…` URI.
- **Factory** — the ensemble of ingestion, compile, graph, agents, and human surface running on a clock.
- **BMAD-METHOD** — the methodology for how humans + LLMs build Sentinel. Two-phase: plan-in-web, build-in-IDE.
- **spec-kit** — the executable-spec format (`constitution → specify → plan → tasks → implement`).
- **BSL** — Boring Semantic Layer (ADR-025). The one place agents run analytical queries.
- **OpenLineage** — open standard for data lineage events (ADR-027). Marquez is its reference backend.
- **Decision event** — a typed product-telemetry event emitted by `sentinel.observability.decisions` whenever an agent writes.

## §B Open Questions

One meeting's worth of decisions before Phase 1 can fully commit:

1. **LLM cost ceiling.** What dollar amount is "ok" per agent per day? Required to resolve `$X`/`$Y` in §33.1.
2. **Airgap provider.** Anthropic-via-Bedrock-EU, Mistral-on-prem, or local vLLM-only? Changes LiteLLM routing.
3. **Human-in-the-loop for writes.** Which WorkOrder types require human approval before `repo.write` pushes? Default: all protected-branch pushes; any commit touching `conf/` or `pixi.toml`.
4. **Prompt IP.** Apache-2.0 like the code, or a separate license? BMAD/skills composition muddies this.
5. **On-call ownership.** Who gets paged on an eval regression? On a lineage gate break? New failure modes; existing rotations don't own them.
6. **Retention.** Langfuse traces forever? Marquez run events forever? Embeddings on every re-embed? Pick numbers; infinite is not a policy.

## §C Version Pins (as of 2026-04-19)

| Thing                | Pin               | Notes                                              |
| -------------------- | ----------------- | -------------------------------------------------- |
| Python               | 3.12.*            | Stable; 3.13 in eval                               |
| Django               | 5.2 LTS           | Support until Apr 2028                             |
| Kedro                | 1.3.*             | Matches `kedro-dagster` 0.6.x                    |
| Dagster              | 1.10.*            | `kedro-dagster` supports 1.10–1.12               |
| `kedro-dagster`    | 0.6.*             |                                                    |
| PostgreSQL           | 16                | pgvector bundled                                   |
| Node.js              | 20 LTS            | For Impress                                        |
| BMAD-METHOD          | v6.3.x            | Install `npx bmad-method install`                |
| spec-kit             | latest v0.x       | `uvx --from specify-cli specify init --here`     |
| KùzuDB               | latest stable     | Embedded; MIT                                      |

Models are pinned separately in `docs/adrs/models/pins.yml` (§30).

## §D Reading List

1. BMAD-METHOD v6 README and `/bmm/agents/` personas.
2. spec-kit README and the `.specify/` template tree.
3. OpenLineage spec + Marquez docs.
4. Kedro 1.3 data catalog + `kedro-dagster` plugin docs.
5. Django 5.2 release notes + `django-lasuite` README.
6. Impress (`suitenumerique/docs`) README.
7. CrewAI v0 docs; LangGraph StateGraph intro; Pydantic AI overview.
8. LiteLLM router docs.
9. Inspect AI framework.
10. Boring Semantic Layer README + Ibis docs.

## §E Changelog from v1.0 + v1.1 + Review

Consolidating the v1.0 build spec, v1.1 addendum, and the v2.0 review into this single document. Material changes vs v1.0:

- Adopted Django + `django-lasuite` as L5a (ADR-021); FastAPI becomes a sidecar (ADR-022).
- Adopted La Suite Docs (Impress) as the knowledge UI (ADR-023).
- Adopted `kedro-dagster` to glue L1/L2 to orchestration (ADR-024).
- Adopted Boring Semantic Layer as L2.5 (ADR-025).
- Adopted `addyosmani/agent-skills` + private skills for persona composition (ADR-026).
- Adopted OpenLineage as strict default for data lineage (ADR-027).
- Committed to single-tenant-per-deploy, multi-team-per-deploy (ADR-028, NFR-007).
- Introduced `AgentRuntime` adapter so CrewAI/LangGraph/PydanticAI are swappable per-deployment or per-WorkOrder-type (ADR-029).
- Introduced contracts + entry-point registry for every extension point (ADR-030, §29).
- Introduced prompt & model versioning with `pins.yml` and per-trace tags (ADR-031, §30).
- Introduced procrastinate as the background-job system, avoiding Redis (ADR-032).
- Introduced per-agent token-bucket budgets with soft + hard caps (ADR-033, NFR-008).
- Introduced KùzuDB as the analytical-graph sibling to PG (ADR-008b).
- Promoted eval-as-CI to a gating mechanism (§31).
- Added threat model, SBOM, cosign signing, capacity plan, SLOs, runbooks, DR, chaos drills (§32–§33).
- Added `Decision` event type, Factory Floor dashboard, replay command (`pixi run replay`).
- Codified the fractal relationship: BMAD-the-methodology builds Sentinel-the-factory, which at runtime instantiates five agents with the same role names as BMAD's planning personas. They are separate systems; the naming is deliberate, not accidental.

---

**End of Sentinel Build Spec v2026-04-19-1 (v2.0).**

Ship it.
