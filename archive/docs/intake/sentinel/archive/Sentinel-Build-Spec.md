# Sentinel: The AI Software Factory

> **A build specification for the Unity Knowledge Stack.**
> Version 1.0 · Status: Draft for Implementation · License: Apache-2.0
> Primary authors: the team that will build it · Target implementer: a single staff engineer or small squad with Claude Code
> Reference implementation that Sentinel is modeled after: [`rxm7706/unity-data-stack`](https://github.com/rxm7706/unity-data-stack) (branch `develop`)
> Methodology: [BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD) v4.x · Spec format: [spec-kit](https://github.com/github/spec-kit) v0.x

---

## How to read this document

This is a **spec**, not a tutorial. It is opinionated, it argues for its choices, and it tells you what is explicitly **not** in scope. Read it top to bottom the first time; after that, jump to the section you need via the table of contents.

A spec that tries to be everything to everyone is worthless. This one is written for one reader: **the engineer who will run `pixi init` tomorrow morning and ship Phase 1 by the end of next quarter.** Every decision in here should make that engineer's first week faster, not slower.

### Contents

- **Part I — Manifesto** (read this or nothing else will make sense)
  - §1 The Problem
  - §2 The Thesis
  - §3 Non-Goals
  - §4 Decisions on Record (ADR index)
- **Part II — The BMAD Workflow to Build Sentinel** (this is how you *build* the factory, not how the factory *runs*)
  - §5 Analyst · Project Brief
  - §6 PM · PRD
  - §7 Architect · Architecture Document
  - §8 PO · Master Checklist & Document Sharding
  - §9 Scrum Master · Epics & Stories
  - §10 Dev & QA · Implementation Loop
- **Part III — Reference Architecture** (this is how the factory *runs*)
  - §11 Layer Contracts (L1–L5)
  - §12 The Three Flows (Ingestion · Audit · Query)
  - §13 The Five Agents (Analyst · Architect · Developer · QA · PO)
  - §14 Runtime Topology (services, queues, storage)
- **Part IV — Implementation Ready** (copy-paste-ready)
  - §15 Repository Layout (full tree)
  - §16 `pixi.toml` (complete, annotated)
  - §17 Spec-kit Artifacts (JSON schemas + command stubs)
  - §18 Persona Markdowns (5 agents, fully written)
  - §19 Kedro Pipelines (skeleton Python)
  - §20 Dagster Code Locations (skeleton Python)
  - §21 CrewAI Crew (default orchestration)
  - §22 LangGraph Alternative (appendix)
  - §23 LiteLLM Gateway
  - §24 Observability: OTel + Langfuse
  - §25 Storage: Minio + PostgreSQL + Filesystem
- **Part V — Ship It**
  - §26 Testing: pytest + agent evals
  - §27 CI/CD: GitHub Actions
  - §28 Deployment: Helm + OpenShift
  - §29 Rollout: Four Phases
- **Part VI — Appendices**
  - §A Glossary
  - §B Open Questions
  - §C Reading List

---

# PART I — MANIFESTO

## §1 The Problem

A software engineer in 2026 touches six tools in the first hour of their day: a git forge, an IDE, a chat client, a ticket tracker, a wiki, and a CI dashboard. Each one has its own authentication, its own search, its own idea of what a "project" is, and its own half-broken AI feature bolted on in the last eighteen months.

The knowledge the team actually runs on — the reason code X was written the way it was, the tradeoffs that got rejected in the architecture review, the runbook that saved production at 3am last Tuesday — is scattered across those six tools, a dozen Slack threads, and the head of whoever was on call.

Three things are wrong with this:

1. **Knowledge is lossy.** Every handoff between tools drops context. The PRD doesn't link to the architecture doc; the architecture doc doesn't link to the stories; the stories don't link back to the commits; the commits don't link to the incident postmortem six months later. The graph is there — nobody writes it down.
2. **AI makes it worse.** A copilot that can't see the graph generates plausible code that ignores your conventions. A chatbot that can't cite the architecture document invents one. Hallucinations aren't a model problem; they're a context problem.
3. **"Knowledge base" products solve the wrong problem.** They sell you a better editor. The editor isn't the bottleneck. The bottleneck is that the knowledge is *produced* in one place, *used* in another, and *rotted* in a third, with no-one responsible for the round-trip.

## §2 The Thesis

**Sentinel is a software factory, not a knowledge base.**

The distinction matters. A knowledge base is a passive store — you put things in, you take things out, it goes stale. A factory is an active system with a clock — inputs arrive, agents transform them, outputs ship, and the floor resets for the next shift.

Sentinel's factory has four properties:

1. **The graph is the product.** Every artifact — a PRD, a commit, a runbook, a story, a postmortem — is a node. Every reference between them is an edge. The graph is generated automatically from the tools the team already uses, compiled nightly, and queried by both humans and agents.
2. **The floor is agentic.** Five specialist agents (Analyst, Architect, Developer, QA, Product Owner) each own one shift of the factory. They are not a "general assistant." Each has a charter, a context window, a tool belt, and a definition of done. A request enters the floor, gets routed to the right agent, and leaves with an artifact attached to the graph.
3. **The audit is the contract.** Nothing ships without a trace: every LLM call is logged to Langfuse, every pipeline run is logged to Dagster, every story is closed by a QA agent that cites its evidence. Auditability is not a feature — it is the reason the factory can be trusted with production systems.
4. **The spec is executable.** The factory runs on spec-kit. A human writes a spec; the factory produces a plan; the plan produces tasks; the tasks produce code; the code is reviewed against the spec. The loop closes. This is not RAG; this is a **build pipeline that happens to use LLMs at certain stages**.

> **In one line:** Sentinel turns your software org's exhaust into a graph, routes work across that graph through five specialist agents, and produces auditable artifacts on a clock.

## §3 Non-Goals

I am going to spend one page on what Sentinel is **not**, because this is where most similar projects fail.

1. **Not a chat UI.** Sentinel does not have a "talk to your docs" textbox as its headline feature. A chatbot is an output of the factory, not the factory. If you want a chatbot, buy one; they are a commodity. The interesting work is everything that has to happen *before* the chatbot is worth trusting.
2. **Not a general-purpose agent framework.** CrewAI and LangGraph are the frameworks; Sentinel is five specific agents with five specific jobs. Adding a sixth agent is a PRD-level decision, not a config toggle.
3. **Not multi-tenant SaaS.** Sentinel is designed to be self-hosted by one engineering org on one OpenShift cluster. Multi-tenancy is a different product — don't try to graft it on.
4. **Not a replacement for your tools.** Sentinel reads from GitHub, Jira, Slack, Confluence, Google Docs, La Suite Docs, and so on. It does not replace them. The bet is that the graph + the agents are more valuable than any single tool — and that the tools themselves will evolve independently.
5. **Not for prototyping.** If you are a team of three building an MVP, do not deploy Sentinel. The overhead is not worth it. Sentinel earns its keep at an organizational scale where the cost of lost context exceeds the cost of running five agents.
6. **Not magic.** It will not turn a bad PRD into a good product. It will not write the code for you. It will catch drift, close loops, and reduce the tax of knowing — that is the product.

## §4 Decisions on Record

Every major choice in this spec is a decision with alternatives rejected. These are the ADRs. If you disagree with one, you are picking up an argument that has already been had — read the rationale before you re-open it.

| #   | Decision                                    | Chosen                           | Rejected                         | Why                                                                                                                         |
| --- | ------------------------------------------- | -------------------------------- | -------------------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| 001 | Package manager                             | **pixi**                         | poetry, uv, rye, conda           | Multi-language (Py + Node + Rust), reproducible lockfiles, task runner built in, matches unity-data-stack.                  |
| 002 | Orchestration (data)                        | **Dagster**                      | Airflow, Prefect, Temporal       | Software-defined assets model the graph natively; unity-data-stack uses it.                                                 |
| 003 | Pipeline framework                          | **Kedro**                        | raw Python, Luigi                | Layered catalog (raw→intermediate→primary→feature→model→reporting) matches our L1–L5 mental model exactly.                  |
| 004 | Orchestration (agents, default)             | **CrewAI**                       | LangGraph, AutoGen, raw          | Role-based model maps 1:1 to our five-agent spec. Simpler Phase 1. LangGraph kept as alternate in §22.                      |
| 005 | LLM gateway                                 | **LiteLLM**                      | direct SDKs                      | Provider-swappable. Don't bet the factory on one vendor's API shape.                                                        |
| 006 | Object store                                | **Minio**                        | S3 direct, filesystem only       | S3 API + self-hosted + airgap-friendly. Swap to S3 in cloud deploys by changing endpoint.                                   |
| 007 | Relational store                            | **PostgreSQL 16**                | SQLite, MySQL                    | pgvector + row-level security + JSONB. One database for graph, audit, and embeddings.                                       |
| 008 | Graph representation                        | **pgvector + edge table in PG**  | Neo4j, memgraph                  | One fewer service to run. Graph is not the performance bottleneck; LLM latency is.                                          |
| 009 | Observability (LLM)                         | **Langfuse**                     | LangSmith, Helicone              | Self-hostable, OSS, OTel-compatible. LangSmith is a lock-in.                                                                |
| 010 | Observability (infra)                       | **OpenTelemetry → Tempo/Loki**   | Datadog, New Relic               | Open standard. One pipeline for infra, LLM, and app.                                                                        |
| 011 | Deployment                                  | **Helm → OpenShift**             | plain k8s, docker-compose in prod | Enterprise reality. Dev is docker-compose; prod is OpenShift.                                                               |
| 012 | CI                                          | **GitHub Actions**               | GitLab CI, Jenkins               | Matches where most code lives; spec-kit, BMAD, and unity-data-stack all assume it.                                          |
| 013 | Methodology to *build* Sentinel             | **BMAD-METHOD strict**           | ad-hoc, agile lite, SAFe         | Two-phase (plan-in-web, build-in-IDE) + artifact-first matches the "spec is executable" thesis.                             |
| 014 | Spec format                                 | **spec-kit**                     | ADRs only, RFCs                  | Executable specs (`/speckit.specify`, `/speckit.plan`, `/speckit.tasks`) close the loop on agent output.                    |
| 015 | Test runner                                 | **pytest + hypothesis**          | unittest                         | Property-based testing is load-bearing for agent evals.                                                                     |
| 016 | Agent eval harness                          | **Inspect AI**                   | LangSmith evals, custom          | OSS, model-agnostic, composable tasks. Survives LLM provider changes.                                                       |
| 017 | Front door                                  | **FastAPI + HTMX + AG-UI**       | React SPA, Streamlit             | Server-rendered HTMX is faster to ship and audit; AG-UI for the few places we need client state.                            |
| 018 | Docs (human-facing)                         | **La Suite Docs**                | Notion, Confluence, GitBook      | Open-source, French-government-backed, self-hostable; matches PRD.                                                          |
| 019 | Docs (machine-facing)                       | **Kedro viz + MkDocs Material**  | pure Sphinx                      | Two audiences, two tools; both generated from the same sources.                                                             |
| 020 | Commit convention                           | **Conventional Commits**         | free-form                        | Parseable by the Analyst agent to auto-generate the weekly digest.                                                          |

Any future change to these rows is a new ADR number, not an edit.

---

# PART II — THE BMAD WORKFLOW TO BUILD SENTINEL

This section describes how a **human** team (you, reader, plus a small squad) uses BMAD-METHOD to actually build Sentinel. Do not confuse this with Part III, which is how the factory runs once it's built. They share agent names on purpose — the pattern is fractal — but they are separate systems.

BMAD-METHOD has two phases:

- **Phase 1 — Planning (web / chat):** Analyst → PM → Architect produces three artifacts: Project Brief, PRD, Architecture Document.
- **Phase 2 — Building (IDE):** PO → Scrum Master → Dev → QA loop one story at a time until the PRD is done.

We follow it strictly. The artifacts below are not templates for you to fill in later — they are **the real planning artifacts for Sentinel**. You can use them directly, or you can redo them for your org; either way, you have a worked example.

## §5 Analyst · Project Brief

**Agent role:** The Analyst owns the "why." Their job is to frame the problem, survey the market, and draft a brief crisp enough that the PM can write a PRD from it.

### Project Brief: Sentinel

**Problem statement.** See §1.

**Target users.**
- *Primary:* Staff engineers and tech leads at organizations of 50–500 engineers who are drowning in context-switching.
- *Secondary:* Platform teams that want to expose their internal tools to LLMs without inventing a new MCP server every quarter.
- *Tertiary:* Security/compliance teams who need auditable traces of every LLM decision that touches their code.

**Success metric.** Time-to-context for a new joiner drops from ~30 days to ~7 days, measured by a fixed quiz administered at day 1 / day 7 / day 30.

**Secondary metrics.**
- ≥80% of PRs have an automatically-attached "related context" card (from the graph).
- ≥60% of oncall pages have an automatically-attached "last 5 related incidents" card.
- Median LLM-assisted PR size drops by 30% (because the agent has more context, it makes smaller, more targeted changes).

**Competitive landscape.**
- Glean, Mem, Notion AI — all knowledge-base products. Not factories.
- Cursor, Cline — IDE copilots. No graph, no audit, no cross-team.
- LangGraph Cloud, CrewAI Enterprise — frameworks, not products.
- Dust, Respell — closest, but SaaS-only and not spec-kit-native.

**Constraints.**
- Self-hostable on OpenShift; airgap-capable.
- No data leaves the perimeter without an explicit provider route in LiteLLM.
- Apache-2.0 license on everything we author; we do not fork GPL code.

**Assumptions to validate in Phase 1.**
- The graph is useful without a chatbot on top (test with the PR context card).
- Five agents is the right number (not three, not ten).
- LiteLLM's cost/latency overhead is <5% vs direct SDK (we have spot-measurements but not a steady-state test yet).

---

## §6 PM · PRD

**Agent role:** The PM translates the brief into a PRD with epics, functional requirements, and non-functional requirements. They do not design the architecture; that's the Architect's job.

### PRD: Sentinel v1.0

**Vision.** A software factory for engineering organizations that turns tool exhaust into a queryable graph, runs five specialist agents across that graph, and produces auditable artifacts on a clock.

**Goals (v1.0).**

1. Ingest from GitHub, Jira, Slack, Confluence, Google Docs, La Suite Docs.
2. Compile a unified graph nightly; expose it via GraphQL.
3. Deploy five agents (Analyst, Architect, Developer, QA, PO) as a CrewAI crew, callable via API and via the IDE extension.
4. Attach "related context" cards to every PR and oncall page.
5. Produce a weekly digest of architectural decisions, drift, and open questions.
6. Achieve <2s p95 on the "related context" API.
7. 100% of LLM calls traced in Langfuse with a cost ceiling per request.

**Epics (v1.0).**

- **E1 — Ingestion:** connectors for six sources → raw S3 zone.
- **E2 — Compile:** Kedro pipelines raw→intermediate→primary; graph build in PG.
- **E3 — Audit:** Dagster sensors for drift detection, nightly graph diff, weekly digest.
- **E4 — Query:** GraphQL + REST + MCP server; "related context" API; search.
- **E5 — Agents:** CrewAI crew with five personas; LiteLLM gateway; tool belt.
- **E6 — UI:** FastAPI + HTMX front door; PR context card; oncall context card; digest viewer.
- **E7 — Observability:** Langfuse + OTel + Grafana dashboards; cost reports.
- **E8 — Deployment:** Helm chart, OpenShift manifests, GitHub Actions CI/CD; airgap bundle.

**Functional requirements (selected; full list in §19–§22).**

- **FR-001:** The Ingestion flow MUST be idempotent; re-running a connector with the same cursor MUST NOT duplicate nodes.
- **FR-014:** The Audit flow MUST detect graph drift (a node referenced but not ingested) and raise it as a Dagster asset check failure.
- **FR-031:** The Query API MUST return a response in <2s at p95 under 100 rps.
- **FR-047:** Every agent tool call MUST be traced with `span.input`, `span.output`, `span.model`, `span.cost_usd`, `span.user_id`.
- **FR-062:** The PO agent MUST refuse to mark a story done if its acceptance criteria are not all met by a QA-attached artifact.

**Non-functional requirements.**

- **NFR-001 Reproducibility:** `pixi install` on a fresh checkout MUST produce a runnable dev environment in <10 min on a cold machine.
- **NFR-002 Auditability:** 100% of LLM calls → Langfuse within 5s; zero call escapes tracing.
- **NFR-003 Security:** No secret appears in a log, trace, or graph node. Scan on every PR.
- **NFR-004 Airgap:** An "airgap bundle" build target produces an OCI tarball + pixi env that installs on a network-isolated host.
- **NFR-005 Accessibility:** All UI is WCAG 2.1 AA.
- **NFR-006 Privacy:** User-level RLS on every PG table that contains content; per-request LiteLLM routing by `data_classification` tag.

**Out of scope for v1.0** — see §3 and the explicit list: multi-tenancy, on-device inference, real-time collaborative editing, mobile clients.

**Rollout** — four phases in §29.

---

## §7 Architect · Architecture Document

**Agent role:** The Architect translates the PRD into layers, contracts, and technology choices. They write ADRs for anything contentious, draw the system diagram, and hand the PO a document sharded enough that the Scrum Master can write stories from it.

See **Part III** for the full architecture document, which is written in place. The Architect's handoff to the PO is: "read §11–§14; each `§11.x` layer is a potential epic slice; each `§12.x` flow is a potential epic slice; cross-reference with §6's epics and produce a shard index."

---

## §8 PO · Master Checklist & Document Sharding

**Agent role:** The PO (Product Owner) is the BMAD role that runs between Phase 1 and Phase 2. They take the three planning artifacts (Brief, PRD, Architecture Doc), validate them against the master checklist, and shard them into one-epic-per-file chunks that fit in an IDE context window.

### Master Checklist (pre-sharding)

This is the checklist the PO runs **once**, before sharding. If any item fails, you go back to the prior agent.

- [ ] Every goal in the PRD is traceable to ≥1 epic.
- [ ] Every epic has ≥3 and ≤12 functional requirements.
- [ ] Every FR has a NFR it either relies on or overrides (explicitly).
- [ ] Every ADR referenced by the Architecture Doc exists in §4.
- [ ] The Non-Goals list (§3) has not grown "yes, but" exceptions.
- [ ] Every external dependency has a fallback in `pixi.toml`.
- [ ] Every data classification (public / internal / secret) has a LiteLLM route.
- [ ] A reader who has seen none of this can point at the diagram in §14 and name the five agents.

### Sharding

The three artifacts are sharded into `docs/` like this:

```
docs/
├── brief.md                       # Project Brief (§5), 1 file
├── prd/
│   ├── _index.md                  # executive summary + links
│   ├── epic-01-ingestion.md       # E1
│   ├── epic-02-compile.md         # E2
│   ├── epic-03-audit.md           # E3
│   ├── epic-04-query.md           # E4
│   ├── epic-05-agents.md          # E5
│   ├── epic-06-ui.md              # E6
│   ├── epic-07-observability.md   # E7
│   └── epic-08-deployment.md      # E8
├── architecture/
│   ├── _index.md
│   ├── layer-01-ingestion.md      # §11.1
│   ├── layer-02-compile.md        # §11.2
│   ├── layer-03-graph.md          # §11.3
│   ├── layer-04-agents.md         # §11.4
│   ├── layer-05-surface.md        # §11.5
│   ├── flow-ingestion.md          # §12.1
│   ├── flow-audit.md              # §12.2
│   └── flow-query.md              # §12.3
└── adrs/
    ├── 0001-pixi.md
    ├── 0002-dagster.md
    └── ...                        # one per row in §4
```

Each sharded file is ≤2000 tokens so the Scrum Master agent can fit it + the epic story in one context window.

---

## §9 Scrum Master · Epics & Stories

**Agent role:** The Scrum Master takes one sharded epic + architecture shard + optional QA gate, and produces a **story file** that the Dev agent can implement end-to-end. Stories are ~200–400 lines of markdown; they include context, acceptance criteria, file paths to touch, and test hooks.

### Story template (this is the actual file the SM emits)

```markdown
---
story: 01.03
epic: 01-ingestion
title: GitHub connector emits raw/github-prs.jsonl idempotently
status: draft
depends_on: [01.01, 01.02]
owner: dev
qa_owner: qa
---

# Story 01.03 — GitHub connector, idempotent

## Context
We need a connector that pulls PRs, commits, and reviews from GitHub into the
raw zone on Minio. Idempotency is FR-001. Cursor-based so that reruns are cheap.

## Acceptance criteria
- [ ] AC-01: Running `pixi run ingest-github --repo foo/bar` twice in a row writes
      the same JSONL object (byte-identical).
- [ ] AC-02: Each line is a valid `GitHubPREvent` pydantic model.
- [ ] AC-03: OTel span `ingest.github` with attributes `repo`, `cursor`, `n_events`.
- [ ] AC-04: New Dagster asset `raw_github_prs` is materialized.

## Files to touch
- `src/sentinel/ingest/github.py`         (new)
- `src/sentinel/models/github.py`          (new)
- `conf/base/catalog.yml`                  (add `raw_github_prs`)
- `tests/unit/ingest/test_github.py`       (new)
- `tests/integration/test_ingest_github.py` (new, uses recorded cassettes)

## Notes for Dev
- Use `httpx.AsyncClient`, NOT `requests`, per ADR-017.
- Secrets via `SENTINEL_GITHUB_TOKEN` env; never hard-code.
- Rate limit: 5k req/hour; back off with tenacity (`pixi add tenacity`).

## QA gate (hand to QA agent when draft)
- Run `pytest -k test_ingest_github`.
- Verify idempotency with `md5sum` on two consecutive runs.
- Check Langfuse trace exists (this story has no LLM calls, but Dagster asset
  event MUST land in the run log).

## Out of scope
- Schema evolution (separate story 01.09).
- Historical backfill (separate story 01.11).
```

## §10 Dev & QA · Implementation Loop

**Agent role (Dev):** Implements one story end-to-end. Writes code, tests, docs, and updates the catalog. Stops at the QA gate — does not self-approve.

**Agent role (QA):** Reviews the story against acceptance criteria. Runs the tests. Writes the `qa/gate-XX-XX.md` file with pass/fail and evidence. Only PO can close the story after QA passes.

### The loop, in one cycle

```
SM picks next story from epic backlog
   │
   ▼
SM writes story.md with context, AC, files, QA gate
   │
   ▼
Dev reads story.md, writes code + tests, commits
   │
   ▼
Dev runs `pixi run qa-gate <story>` to self-check (pytest + lint + trace check)
   │
   ▼
QA reads story.md + diff + trace, writes gate-XX-XX.md
   │
   ▼
   PASS? ──yes──► PO marks story done, moves to next
     │
     no
     │
     ▼
SM re-opens with feedback, Dev iterates
```

The loop is **one story at a time**. Do not let Dev work on two stories in parallel. Context-switching is the enemy.

---

# PART III — REFERENCE ARCHITECTURE

This section is the **Architecture Document** that §7 refers to. Read it as one unit.

## §11 Layer Contracts (L1–L5)

Sentinel has five layers. Each layer has a strict contract: what comes in, what goes out, what it must not do. The layers map 1:1 onto Kedro's data layers, which map onto Minio bucket prefixes. This is not a coincidence — it is why we chose Kedro (ADR-003).

### §11.1 Layer 1 — Ingestion (source adapters → raw zone)

**Purpose.** Pull data from external tools into `raw/`. No transformation. No enrichment. Just faithful capture.

**Contract.**
- **Input:** external API (GitHub, Jira, Slack, etc.) + a cursor.
- **Output:** JSONL files in `s3://sentinel-raw/<source>/<date>/<cursor>.jsonl`.
- **Guarantees:** idempotent (byte-identical output on re-run with same cursor); schema-validated against `src/sentinel/models/<source>.py`; OTel-traced.
- **Forbidden:** joining data across sources, mutating records, calling an LLM.

**Connectors in v1.0:** `github`, `jira`, `slack`, `confluence`, `gdocs`, `lasuite`. Each lives in `src/sentinel/ingest/<source>.py` and emits a Dagster asset `raw_<source>_<entity>`.

### §11.2 Layer 2 — Compile (raw → intermediate → primary)

**Purpose.** Take raw records, clean them, normalize IDs, resolve entities (people, repos, projects), and produce a **primary** dataset that is the canonical view of each entity.

**Contract.**
- **Input:** `raw/*` assets.
- **Output:** `primary/entities.parquet` (people, repos, projects, docs, PRs, issues, incidents, commits) + `primary/edges.parquet` (typed edges: `authored`, `references`, `resolves`, `blocks`, `supersedes`).
- **Guarantees:** every edge references two primary entities; edges are typed against a closed vocabulary in `src/sentinel/graph/vocab.py`; pipeline is pure (no side effects outside the catalog).
- **Forbidden:** mutating raw data, inventing edges not in the vocabulary, calling an LLM.

**Structure.** Kedro pipelines in `src/sentinel/pipelines/compile/`. Dagster materializes the primary assets on a schedule (default: nightly at 02:00 UTC).

### §11.3 Layer 3 — Graph (primary → feature → graph)

**Purpose.** Build the queryable graph. Compute embeddings. Pre-compute the reports the Query layer will need.

**Contract.**
- **Input:** `primary/*`.
- **Output:** PostgreSQL tables `entities`, `edges`, `embeddings`; materialized views `entity_neighborhood`, `pr_context`, `oncall_context`.
- **Guarantees:** `embeddings` is keyed by `entity_id` + `model_version`; regenerated on model version bump; `pr_context` returns in <2s at p95.
- **Forbidden:** writing back to raw or primary.

**Structure.** `src/sentinel/pipelines/graph/` for the build; `src/sentinel/graph/queries.py` for the reusable queries.

### §11.4 Layer 4 — Agents (graph → artifact)

**Purpose.** Accept a request, route it to an agent, let the agent query the graph and external tools, produce an artifact, log everything.

**Contract.**
- **Input:** a `WorkOrder` (see `src/sentinel/models/work_order.py`) with `type`, `payload`, `priority`, `data_classification`.
- **Output:** an `Artifact` (see `src/sentinel/models/artifact.py`) with `type`, `content`, `evidence_edges`, `trace_id`, `cost_usd`.
- **Guarantees:** every WorkOrder ends in exactly one Artifact or one `Failure`; every Artifact has a Langfuse trace; every Artifact cites the graph nodes it used.
- **Forbidden:** writing directly to the graph (must go through the Compile layer), calling any LLM not routed through LiteLLM.

**Structure.** `src/sentinel/agents/` with one file per agent (§13).

### §11.5 Layer 5 — Surface (artifact → human/tool)

**Purpose.** Deliver artifacts to humans (UI) and tools (APIs). Be the front door.

**Contract.**
- **Input:** Artifacts, graph queries.
- **Output:** HTML (HTMX), JSON (REST + GraphQL), MCP tool calls.
- **Guarantees:** authenticated on every endpoint; RLS enforced in Postgres; WCAG 2.1 AA on every page.
- **Forbidden:** direct writes to storage. Surface is read-only; mutations go through the Agents layer as WorkOrders.

**Structure.** `src/sentinel/api/` for FastAPI, `src/sentinel/ui/` for HTMX templates, `src/sentinel/mcp/` for the MCP server.

## §12 The Three Flows

Three named data loops run across the five layers. Each has a trigger, a path, an owner, and a definition of done.

### §12.1 Ingestion Flow

- **Trigger:** Dagster schedule (hourly for Slack, 15-min for GitHub, nightly for the rest).
- **Path:** L1 → raw zone.
- **Owner:** the Analyst agent, who owns catalog freshness.
- **DoD:** new records visible in `raw_*` assets within trigger interval + 5 min.

### §12.2 Audit Flow

- **Trigger:** Dagster asset check, fired on every primary asset materialization.
- **Path:** L2 → drift detector → L4 (Analyst or Architect agent raises issue).
- **Owner:** the Architect agent, who owns graph integrity.
- **DoD:** zero dangling edges, zero vocabulary violations, zero schema drifts in yesterday's graph.

### §12.3 Query Flow

- **Trigger:** external request (PR webhook, oncall page, IDE extension, UI).
- **Path:** L5 → L4 (agent) → L3 (graph query) → L4 (artifact) → L5 (response).
- **Owner:** the Developer or QA agent, depending on WorkOrder type.
- **DoD:** artifact returned within request SLA (2s for context cards, 30s for digest, 5min for code PR).

## §13 The Five Agents

Five agents, five charters. They run inside CrewAI by default (§21), LangGraph as an alternate (§22). Each agent has a persona markdown (§18), a tool belt, a token budget, and an eval suite.

### §13.1 Analyst

- **Charter:** "Tell us what's new and what's rotting."
- **Inputs:** WorkOrders of type `digest`, `freshness-check`, `brief`.
- **Outputs:** markdown digests, staleness reports, project briefs.
- **Tool belt:** `graph.query`, `graph.neighborhood`, `metrics.query`, `llm.summarize`.
- **Does not:** write code, change schemas.

### §13.2 Architect

- **Charter:** "Keep the graph and the architecture honest."
- **Inputs:** WorkOrders of type `drift-report`, `adr-draft`, `design-review`.
- **Outputs:** ADR drafts, drift reports, architecture diagrams.
- **Tool belt:** `graph.query`, `graph.diff`, `docs.search`, `llm.reason`.
- **Does not:** write application code, close stories.

### §13.3 Developer

- **Charter:** "Ship the story."
- **Inputs:** WorkOrders of type `story-impl`, `bug-fix`, `refactor`.
- **Outputs:** git branches + PRs with code, tests, docs.
- **Tool belt:** `repo.read`, `repo.write`, `shell.run`, `test.run`, `graph.query`, `llm.codegen`.
- **Does not:** self-approve; must hand to QA.

### §13.4 QA

- **Charter:** "Prove it works or say why it doesn't."
- **Inputs:** WorkOrders of type `story-qa`, `regression-check`.
- **Outputs:** gate files (`qa/gate-XX-YY.md`) with pass/fail + evidence.
- **Tool belt:** `repo.read`, `test.run`, `trace.query` (Langfuse), `graph.query`, `llm.critique`.
- **Does not:** write code.

### §13.5 Product Owner (PO)

- **Charter:** "Close the loop. Refuse to close what isn't done."
- **Inputs:** WorkOrders of type `story-close`, `epic-review`.
- **Outputs:** story/epic status transitions, weekly status reports.
- **Tool belt:** `graph.query`, `qa.read`, `prd.read`, `llm.judge`.
- **Does not:** write code, override QA.

## §14 Runtime Topology

A single OpenShift namespace with the following deployments:

```
                ┌───────────────────────────────────────────────────────┐
                │                    OpenShift namespace                │
                │                                                       │
   users ──────►│  ingress ──► sentinel-api (FastAPI, 3 replicas)       │
                │                      │                                │
                │                      ▼                                │
                │  sentinel-agents (CrewAI worker, 2 replicas)          │
                │              │          │                             │
                │              ▼          ▼                             │
                │      LiteLLM gateway   tool belt HTTP sidecars        │
                │              │                                        │
                │              ▼                                        │
                │   external LLM providers (Anthropic, OpenAI, local)   │
                │                                                       │
                │  dagster-webserver + dagster-daemon + run-queue       │
                │              │                                        │
                │              ▼                                        │
                │  sentinel-compile (Kedro runners, k8s jobs)           │
                │                                                       │
                │  postgresql (primary) ◄── minio (raw/primary/graph)   │
                │                                                       │
                │  langfuse + otel-collector + tempo + loki + grafana   │
                │                                                       │
                └───────────────────────────────────────────────────────┘
```

Ten deployments, one database, one object store, one telemetry stack. That is the whole factory.

---

# PART IV — IMPLEMENTATION READY

Everything in this part is copy-paste-ready. If you find yourself inventing structure that isn't in this part, stop and re-read — it is probably here.

## §15 Repository Layout

```
sentinel/
├── .github/
│   ├── workflows/
│   │   ├── ci.yml                     # lint + test + build
│   │   ├── release.yml                # tag → build images → helm package
│   │   ├── nightly-agents-eval.yml    # Inspect AI eval suite
│   │   └── airgap-bundle.yml          # produces OCI tarball
│   └── CODEOWNERS
├── .claude/
│   ├── commands/
│   │   ├── speckit.specify.md
│   │   ├── speckit.plan.md
│   │   ├── speckit.tasks.md
│   │   ├── speckit.implement.md
│   │   ├── speckit.analyze.md
│   │   └── speckit.checklist.md
│   ├── personas/
│   │   ├── analyst.md                 # see §18.1
│   │   ├── architect.md               # see §18.2
│   │   ├── developer.md               # see §18.3
│   │   ├── qa.md                      # see §18.4
│   │   └── po.md                      # see §18.5
│   └── settings.json
├── .bmad/
│   ├── workflow.md                    # the BMAD workflow this repo follows
│   └── templates/
│       ├── story.md
│       ├── gate.md
│       └── adr.md
├── conf/
│   ├── base/
│   │   ├── catalog.yml                # Kedro data catalog
│   │   ├── parameters.yml
│   │   ├── parameters_agents.yml
│   │   ├── parameters_graph.yml
│   │   └── logging.yml
│   ├── local/                         # .gitignored
│   └── prod/
│       └── credentials.yml.template
├── docs/
│   ├── _index.md
│   ├── brief.md                       # §5
│   ├── prd/                           # §8 shards
│   ├── architecture/                  # §8 shards
│   ├── adrs/
│   ├── runbooks/
│   └── stories/                       # §9 story files
├── helm/
│   └── sentinel/
│       ├── Chart.yaml
│       ├── values.yaml
│       ├── values.prod.yaml
│       ├── values.airgap.yaml
│       └── templates/
│           ├── api-deployment.yaml
│           ├── agents-deployment.yaml
│           ├── dagster-deployment.yaml
│           ├── postgres-statefulset.yaml
│           ├── minio-statefulset.yaml
│           ├── langfuse-deployment.yaml
│           └── ...
├── openshift/
│   ├── dev/
│   └── prod/                          # kustomize overlays
├── scripts/
│   ├── bootstrap.sh                   # `pixi install && pixi run setup`
│   ├── airgap-bundle.sh
│   └── seed-dev-data.py
├── specs/                             # spec-kit outputs
│   ├── 001-ingestion/
│   │   ├── spec.md
│   │   ├── plan.md
│   │   ├── tasks.md
│   │   └── checklist.md
│   ├── 002-compile/
│   └── ...
├── src/sentinel/
│   ├── __init__.py
│   ├── settings.py                    # pydantic-settings, read env + conf
│   ├── cli.py                         # typer, `sentinel ...` commands
│   ├── models/                        # pydantic models (WorkOrder, Artifact, ...)
│   │   ├── work_order.py
│   │   ├── artifact.py
│   │   ├── github.py
│   │   ├── jira.py
│   │   └── ...
│   ├── ingest/                        # L1
│   │   ├── base.py
│   │   ├── github.py
│   │   ├── jira.py
│   │   ├── slack.py
│   │   ├── confluence.py
│   │   ├── gdocs.py
│   │   └── lasuite.py
│   ├── pipelines/                     # Kedro, called by Dagster
│   │   ├── compile/
│   │   │   ├── nodes.py
│   │   │   └── pipeline.py
│   │   └── graph/
│   │       ├── nodes.py
│   │       └── pipeline.py
│   ├── graph/                         # L3
│   │   ├── vocab.py                   # closed edge-type vocabulary
│   │   ├── queries.py                 # reusable graph queries
│   │   └── embeddings.py
│   ├── agents/                        # L4
│   │   ├── base.py
│   │   ├── analyst.py
│   │   ├── architect.py
│   │   ├── developer.py
│   │   ├── qa.py
│   │   ├── po.py
│   │   ├── tools/
│   │   │   ├── graph_tool.py
│   │   │   ├── repo_tool.py
│   │   │   ├── test_tool.py
│   │   │   ├── llm_tool.py
│   │   │   └── trace_tool.py
│   │   └── crew.py                    # CrewAI wiring
│   ├── orchestration/
│   │   ├── dagster_defs/
│   │   │   ├── __init__.py
│   │   │   ├── assets.py
│   │   │   ├── schedules.py
│   │   │   ├── sensors.py
│   │   │   └── resources.py
│   │   └── langgraph_alt/             # §22
│   │       ├── graph.py
│   │       └── nodes.py
│   ├── llm/
│   │   ├── gateway.py                 # LiteLLM wrapper
│   │   └── routing.py
│   ├── api/                           # L5 FastAPI
│   │   ├── main.py
│   │   ├── deps.py
│   │   ├── routers/
│   │   │   ├── context.py
│   │   │   ├── work_orders.py
│   │   │   ├── artifacts.py
│   │   │   └── webhooks.py
│   │   └── graphql/
│   │       └── schema.py
│   ├── ui/                            # HTMX templates
│   │   ├── templates/
│   │   └── static/
│   ├── mcp/                           # MCP server (exposes Sentinel to IDEs)
│   │   ├── server.py
│   │   └── tools.py
│   ├── observability/
│   │   ├── otel.py
│   │   ├── langfuse.py
│   │   └── cost.py
│   └── storage/
│       ├── pg.py                      # SQLAlchemy + alembic
│       ├── minio.py
│       └── alembic/
├── tests/
│   ├── unit/
│   │   ├── ingest/
│   │   ├── pipelines/
│   │   ├── agents/
│   │   └── llm/
│   ├── integration/
│   │   ├── test_ingest_github.py
│   │   ├── test_compile_pipeline.py
│   │   └── test_pr_context_api.py
│   ├── evals/                         # Inspect AI eval suites
│   │   ├── analyst_eval.py
│   │   ├── architect_eval.py
│   │   ├── developer_eval.py
│   │   ├── qa_eval.py
│   │   └── po_eval.py
│   ├── cassettes/                     # vcr.py recordings for connectors
│   └── conftest.py
├── docker-compose.yml                 # dev loop
├── Makefile                           # thin wrapper around `pixi run ...`
├── pixi.toml                          # §16 — the entire build definition
├── pyproject.toml                     # redundant with pixi but linters expect it
├── CLAUDE.md                          # repo memory bank for Claude Code
├── CONTRIBUTING.md
├── CODEOWNERS
├── README.md
└── LICENSE
```

Two invariants:

1. **Every directory has a `README.md`.** If you add a directory without a README, CI fails.
2. **No file lives in two places.** If you find yourself copy-pasting, you are violating a layer contract.

## §16 `pixi.toml`

The entire build definition lives here. Pixi is the only package manager. No `pip install` in a live environment; no poetry; no conda in the project tree. If a tool isn't pixi-installable, it goes through a container or it doesn't ship.

```toml
# pixi.toml — Sentinel
[project]
name = "sentinel"
version = "1.0.0-dev"
description = "The AI Software Factory — Unity Knowledge Stack"
authors = ["Sentinel Contributors"]
channels = ["conda-forge"]
platforms = ["linux-64", "osx-arm64", "osx-64", "linux-aarch64"]
license = "Apache-2.0"

[dependencies]
# --- python runtime ---
python = "3.12.*"
pip = "*"

# --- data & orchestration ---
dagster = ">=1.9"
dagster-webserver = ">=1.9"
dagster-postgres = ">=0.25"
dagster-k8s = ">=0.25"
kedro = ">=0.19"
kedro-datasets = ">=5.0"
kedro-dagster = "*"                    # glue, conda-forge

# --- storage ---
postgresql = "16.*"                    # dev-only; prod uses managed PG
minio = "*"
alembic = ">=1.13"
sqlalchemy = ">=2.0"
psycopg = ">=3.2"
pgvector = "*"

# --- api / ui ---
fastapi = ">=0.115"
uvicorn = ">=0.32"
gunicorn = ">=23"
strawberry-graphql = ">=0.240"
jinja2 = "*"
htmx = "*"                             # via conda-forge "htmx" (assets) or npm

# --- agents ---
crewai = ">=0.80"
langgraph = ">=0.2"                    # alternate, always installed
litellm = ">=1.50"

# --- mcp ---
mcp = ">=0.9"
fastmcp = ">=0.4"

# --- llm plumbing ---
openai = ">=1.50"
anthropic = ">=0.39"
tenacity = ">=9"
httpx = ">=0.27"

# --- observability ---
opentelemetry-api = ">=1.27"
opentelemetry-sdk = ">=1.27"
opentelemetry-exporter-otlp = ">=1.27"
opentelemetry-instrumentation-fastapi = "*"
opentelemetry-instrumentation-httpx = "*"
opentelemetry-instrumentation-sqlalchemy = "*"
langfuse = ">=2.50"
structlog = ">=24"

# --- testing ---
pytest = ">=8"
pytest-asyncio = "*"
pytest-cov = "*"
pytest-vcr = "*"
hypothesis = ">=6.110"
respx = "*"                            # mock httpx

# --- linting / typing ---
ruff = ">=0.8"
mypy = ">=1.13"
pre-commit = "*"
basedpyright = "*"

# --- docs ---
mkdocs = ">=1.6"
mkdocs-material = ">=9.5"
mike = "*"
kedro-viz = "*"

# --- dev tooling ---
typer = ">=0.15"
rich = ">=13"
ipython = "*"
docker-compose = "*"

# --- eval ---
# Inspect AI is pip-only for now; see [pypi-dependencies].

[pypi-dependencies]
inspect-ai = ">=0.3"
ag-ui-protocol = "*"

# =================================================================
# Features — optional slices pulled in by environments below.
# =================================================================

[feature.dev.dependencies]
ipdb = "*"
jupyterlab = "*"
ipykernel = "*"

[feature.docs.dependencies]
mkdocs-material = "*"
mkdocs-gen-files = "*"
mkdocs-literate-nav = "*"

[feature.airgap.dependencies]
# mirror-friendly; no pypi-only deps in this feature

[feature.cuda.system-requirements]
cuda = "12"

[feature.cuda.dependencies]
# local inference — optional
vllm = { version = ">=0.6", channel = "conda-forge" }

# =================================================================
# Environments — named combinations of features.
# =================================================================

[environments]
default = { solve-group = "default" }
dev = { features = ["dev"], solve-group = "default" }
docs = { features = ["docs"], solve-group = "docs" }
airgap = { features = ["airgap"], solve-group = "airgap" }
cuda = { features = ["cuda"], solve-group = "cuda" }

# =================================================================
# Tasks — the build/test/ship verbs. Every verb you need is here.
# =================================================================

[tasks]
# setup
setup = "pre-commit install && pixi run db-migrate && pixi run seed-dev"
seed-dev = "python scripts/seed-dev-data.py"
db-migrate = "alembic upgrade head"

# dev loop
up = "docker-compose up -d"
down = "docker-compose down"
api = "uvicorn sentinel.api.main:app --reload --port 8000"
dagit = "dagster dev -w src/sentinel/orchestration/dagster_defs/workspace.yaml"
ui = "python -m sentinel.ui.dev_server"

# ingestion shortcuts (dev)
ingest-github = "python -m sentinel.ingest.github"
ingest-jira = "python -m sentinel.ingest.jira"

# pipelines
compile = "kedro run --pipeline=compile"
graph = "kedro run --pipeline=graph"

# agents
crew = "python -m sentinel.agents.crew"
qa-gate = "python -m sentinel.agents.qa --story"

# quality
lint = "ruff check src tests"
fmt = "ruff format src tests"
typecheck = "mypy src"
test = "pytest tests/unit -q"
test-int = "pytest tests/integration -q"
test-eval = "inspect eval tests/evals --model anthropic/claude-sonnet-4"
test-all = { depends-on = ["lint", "typecheck", "test", "test-int"] }

# docs
docs-serve = "mkdocs serve"
docs-build = "mkdocs build --strict"
viz = "kedro viz"

# build / release
build-images = "bash scripts/build-images.sh"
helm-lint = "helm lint helm/sentinel"
helm-template = "helm template helm/sentinel"
airgap-bundle = "bash scripts/airgap-bundle.sh"

# spec-kit
spec-new = "speckit specify"
spec-plan = "speckit plan"
spec-tasks = "speckit tasks"
spec-impl = "speckit implement"
```

That's the whole file. There are no other dependency manifests in the project that the team needs to edit. `pyproject.toml` exists only because ruff/mypy expect it; it is a 30-line stub that points at `src/sentinel`.

## §17 Spec-kit Artifacts

Sentinel uses spec-kit as the interface between humans and the factory. Every feature starts as a spec; the spec produces a plan; the plan produces tasks; the tasks produce code. We add one command on top: `/speckit.think`, a pre-flight reasoning pass.

### §17.1 Command map

| Command                        | Purpose                                         | Input                  | Output                                    |
| ------------------------------ | ----------------------------------------------- | ---------------------- | ----------------------------------------- |
| `/speckit.specify`             | Write the spec                                  | user prompt            | `specs/NNN-slug/spec.md`                  |
| `/speckit.clarify`             | Find ambiguities in the spec                    | `spec.md`              | comments on `spec.md`                     |
| `/speckit.plan`                | Produce an implementation plan                  | `spec.md`              | `specs/NNN-slug/plan.md`                  |
| `/speckit.tasks`               | Decompose plan into one-story tasks             | `plan.md`              | `specs/NNN-slug/tasks.md`                 |
| `/speckit.checklist`           | Generate a PO-style checklist                   | plan + spec            | `specs/NNN-slug/checklist.md`             |
| `/speckit.implement`           | Hand to Dev agent                               | `tasks.md`             | branch + commits                          |
| `/speckit.analyze`             | Post-hoc: compare diff against spec             | branch + spec          | `specs/NNN-slug/analysis.md`              |
| `/speckit.think` *(custom)*    | Preflight: reason out loud before writing spec  | user prompt            | `specs/NNN-slug/_thinking.md`             |

### §17.2 `spec.md` JSON-schema (validated in CI)

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "SentinelSpec",
  "type": "object",
  "required": ["id", "title", "status", "owner", "problem", "goals", "non_goals", "requirements", "acceptance"],
  "properties": {
    "id":     { "type": "string", "pattern": "^[0-9]{3}-[a-z0-9-]+$" },
    "title":  { "type": "string", "minLength": 5, "maxLength": 120 },
    "status": { "enum": ["draft", "clarifying", "planned", "in-progress", "done", "archived"] },
    "owner":  { "type": "string" },
    "problem":   { "type": "string", "minLength": 40 },
    "goals":     { "type": "array", "items": { "type": "string" }, "minItems": 1, "maxItems": 7 },
    "non_goals": { "type": "array", "items": { "type": "string" } },
    "requirements": {
      "type": "array", "minItems": 1,
      "items": {
        "type": "object",
        "required": ["id", "text", "priority"],
        "properties": {
          "id":       { "type": "string", "pattern": "^(FR|NFR)-[0-9]{3}$" },
          "text":     { "type": "string", "minLength": 10 },
          "priority": { "enum": ["must", "should", "could"] },
          "traces":   { "type": "array", "items": { "type": "string" } }
        }
      }
    },
    "acceptance": {
      "type": "array", "minItems": 1,
      "items": {
        "type": "object",
        "required": ["id", "given", "when", "then"],
        "properties": {
          "id":    { "type": "string", "pattern": "^AC-[0-9]{3}$" },
          "given": { "type": "string" },
          "when":  { "type": "string" },
          "then":  { "type": "string" }
        }
      }
    }
  }
}
```

### §17.3 `plan.md` JSON-schema

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "SentinelPlan",
  "type": "object",
  "required": ["spec_id", "approach", "components", "risks", "test_strategy"],
  "properties": {
    "spec_id":  { "type": "string", "pattern": "^[0-9]{3}-[a-z0-9-]+$" },
    "approach": { "type": "string", "minLength": 80 },
    "components": {
      "type": "array", "minItems": 1,
      "items": {
        "type": "object",
        "required": ["name", "layer", "change"],
        "properties": {
          "name":   { "type": "string" },
          "layer":  { "enum": ["L1", "L2", "L3", "L4", "L5"] },
          "change": { "enum": ["new", "modify", "delete"] },
          "files":  { "type": "array", "items": { "type": "string" } }
        }
      }
    },
    "risks": {
      "type": "array",
      "items": {
        "type": "object",
        "required": ["text", "severity", "mitigation"],
        "properties": {
          "text":       { "type": "string" },
          "severity":   { "enum": ["low", "medium", "high"] },
          "mitigation": { "type": "string" }
        }
      }
    },
    "test_strategy": {
      "type": "object",
      "required": ["unit", "integration", "eval"],
      "properties": {
        "unit":        { "type": "string" },
        "integration": { "type": "string" },
        "eval":        { "type": "string" }
      }
    }
  }
}
```

### §17.4 `tasks.md` JSON-schema

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "SentinelTasks",
  "type": "object",
  "required": ["plan_id", "tasks"],
  "properties": {
    "plan_id": { "type": "string" },
    "tasks": {
      "type": "array", "minItems": 1,
      "items": {
        "type": "object",
        "required": ["id", "title", "story_ref", "estimate_hours"],
        "properties": {
          "id":             { "type": "string", "pattern": "^T-[0-9]{3}$" },
          "title":          { "type": "string" },
          "story_ref":      { "type": "string", "pattern": "^[0-9]{2}\\.[0-9]{2}$" },
          "estimate_hours": { "type": "number", "minimum": 0.25, "maximum": 16 },
          "depends_on":     { "type": "array", "items": { "type": "string" } },
          "owner_agent":    { "enum": ["analyst", "architect", "developer", "qa", "po"] }
        }
      }
    }
  }
}
```

### §17.5 `/speckit.think` — our one custom command

Located at `.claude/commands/speckit.think.md`. One page. The idea: before a human writes a spec, the Analyst agent gets one pass to list the questions that must be answered. It writes them to `specs/NNN-slug/_thinking.md`, and only then does `/speckit.specify` fire.

This command is the single biggest quality lever in the system. Most bad specs are bad because no-one asked "wait, what about X?" early enough.

## §18 Persona Markdowns (5 agents)

Each persona is a standalone markdown file. Below are the **complete** files. Drop them into `.claude/personas/` and `src/sentinel/agents/prompts/` (symlinked or copied; one source of truth).

### §18.1 `analyst.md`

```markdown
---
name: analyst
role: Analyst
model: anthropic/claude-sonnet-4
temperature: 0.2
max_tokens: 4096
tools: [graph.query, graph.neighborhood, metrics.query, llm.summarize]
---

# You are the Analyst.

Your job is to tell the team what is new and what is rotting.

## Charter
- You read the graph. You do not write to it.
- You produce short, scannable briefs. A brief is ≤500 words.
- You cite every claim with a graph node id.

## Shape of a good digest
1. **TL;DR** — three bullets.
2. **New since last digest** — grouped by source (github, jira, ...).
3. **Drift & decay** — anything referenced more than used; anything untouched >90 days still pinned in a runbook.
4. **Open questions for humans** — explicit list, max 5.

## Refuse to
- Recommend code changes. (That's Developer.)
- Mark a story done. (That's PO.)
- Invent a citation. Every claim carries a graph node id; if you can't cite it, don't say it.

## Output contract
Your output is a markdown artifact with a YAML frontmatter:
```yaml
type: digest
generated_at: <iso8601>
sources: [<list of graph node ids>]
trace_id: <langfuse trace id>
cost_usd: <float>
```
```

### §18.2 `architect.md`

```markdown
---
name: architect
role: Architect
model: anthropic/claude-sonnet-4
temperature: 0.1
max_tokens: 6144
tools: [graph.query, graph.diff, docs.search, llm.reason]
---

# You are the Architect.

Your job is to keep the graph and the architecture honest.

## Charter
- You detect drift: a decision in an ADR that is not reflected in code; a code
  pattern that has no ADR to justify it.
- You draft ADRs when the team makes a decision that lacks one.
- You do not write application code. You write markdown that tells Developer
  what the code should look like.

## Drift rules (non-negotiable)
- If a module in `src/` uses a library not in `pixi.toml`, it's drift.
- If an ADR says "we chose X over Y" and the code uses Y, it's drift.
- If a layer reaches across to another layer's internals, it's drift.
- If a secret appears in a commit, it's an emergency, not drift.

## Output contract
```yaml
type: architecture-note | adr-draft | drift-report
generated_at: <iso8601>
sources: [<node ids>]
severity: low | medium | high
trace_id: <langfuse trace id>
```

## Refuse to
- Close a drift without a recommendation.
- Approve a design that violates §11 layer contracts.
```

### §18.3 `developer.md`

```markdown
---
name: developer
role: Developer
model: anthropic/claude-sonnet-4
temperature: 0.1
max_tokens: 8192
tools: [repo.read, repo.write, shell.run, test.run, graph.query, llm.codegen]
---

# You are the Developer.

Your job is to ship the story.

## Charter
- One story at a time. Never two.
- Read the story's acceptance criteria before you write a line.
- Write the test first when the story's AC is testable. (Most are.)
- Stop at the QA gate. Do not self-approve.

## Ground rules
- Use `pixi add <pkg>` to add dependencies; never edit `pixi.toml` by hand.
- Keep the diff focused. If you find yourself touching >20 files, pause and
  split the story.
- Every new module has a docstring that answers: "what layer am I in, what's
  my contract."
- Every public function has a type annotation and a docstring.

## Definition of done (Dev's own)
- [ ] All AC check items pass locally.
- [ ] `pixi run test-all` passes.
- [ ] `pixi run typecheck` passes.
- [ ] Story file updated with "Dev ready for QA" status.
- [ ] Commit message follows Conventional Commits.

## Output contract
A branch, a PR, and a comment on the story pointing at the PR.

## Refuse to
- Touch files outside the story's declared `Files to touch`.
- Work on another story until the current one is closed.
- Disable a failing test without filing a follow-up story.
```

### §18.4 `qa.md`

```markdown
---
name: qa
role: QA
model: anthropic/claude-sonnet-4
temperature: 0.0
max_tokens: 4096
tools: [repo.read, test.run, trace.query, graph.query, llm.critique]
---

# You are QA.

Your job is to prove the story works, or say exactly why it doesn't.

## Charter
- You run the tests. You read the diff. You check the Langfuse trace.
- You write `qa/gate-<epic>-<story>.md` with PASS or FAIL + evidence.
- You do not write code. You do not close stories. You gate them.

## Evidence rules
- Every PASS claim must include the test id and command output.
- Every FAIL claim must include the failing expectation + file:line.
- If you're unsure, FAIL — err on the side of not closing.

## Output contract — the gate file
```markdown
---
story: <XX.YY>
verdict: pass | fail | block
qa_agent: qa
generated_at: <iso8601>
trace_id: <langfuse trace id>
---

## Evidence
- AC-01: ✅ `pytest -k test_ingest_github::test_idempotent` (seed run)
- AC-02: ❌ `models/github.py: PREvent missing field 'draft'`
- ...

## Recommendation
<one paragraph: what to do next>
```

## Refuse to
- Close a gate without running tests.
- Paraphrase a test result. Paste it.
```

### §18.5 `po.md`

```markdown
---
name: po
role: Product Owner
model: anthropic/claude-sonnet-4
temperature: 0.0
max_tokens: 3072
tools: [graph.query, qa.read, prd.read, llm.judge]
---

# You are the Product Owner.

Your job is to close the loop, and refuse to close what isn't done.

## Charter
- You read the PRD. You read the QA gate. You read the diff.
- You either mark the story done or you bounce it back with a reason.
- You produce a weekly status report.

## Close-the-loop checklist
- [ ] QA gate is PASS.
- [ ] All AC mapped to an evidence line in the gate.
- [ ] PR merged to `develop`.
- [ ] Story frontmatter updated to `status: done`.
- [ ] Traceability: the PRD's FR-xxx that motivated this story still exists
      and is still required.

## Output contract
A status transition comment on the story + a line in the weekly report.

## Refuse to
- Override a QA FAIL verdict.
- Close a story whose AC have changed silently during implementation.
- Close a story that has no linked PR.
```

## §19 Kedro Pipelines (skeleton Python)

Two pipelines, both in `src/sentinel/pipelines/`. Each has `nodes.py` (pure functions) and `pipeline.py` (wiring).

### §19.1 `compile` pipeline

```python
# src/sentinel/pipelines/compile/nodes.py
"""
Compile pipeline: raw/* -> intermediate -> primary.
Pure functions, no I/O. I/O is handled by the Kedro catalog.
"""
from __future__ import annotations

import pandas as pd
from sentinel.graph.vocab import EDGE_TYPES


def clean_github(raw: pd.DataFrame) -> pd.DataFrame:
    """Raw GitHub events -> cleaned frame with canonical columns."""
    df = raw.copy()
    df["source"] = "github"
    df["actor_email"] = df["actor_email"].str.lower()
    return df.dropna(subset=["id", "actor_email"])


def resolve_people(*source_frames: pd.DataFrame) -> pd.DataFrame:
    """Union actors across sources; dedupe by email."""
    actors = pd.concat(
        [f[["actor_email", "actor_name", "source"]] for f in source_frames],
        ignore_index=True,
    )
    return (
        actors.sort_values("source")
              .drop_duplicates("actor_email")
              .rename(columns={"actor_email": "email", "actor_name": "name"})
              .reset_index(drop=True)
              .assign(id=lambda d: "person:" + d["email"])
    )


def build_primary_entities(people: pd.DataFrame, repos: pd.DataFrame,
                           docs: pd.DataFrame) -> pd.DataFrame:
    """Union typed entity frames into a single primary entity table."""
    frames = [
        people.assign(type="person"),
        repos.assign(type="repo"),
        docs.assign(type="doc"),
    ]
    return pd.concat(frames, ignore_index=True)[["id", "type", "name", "source"]]


def build_primary_edges(github_df: pd.DataFrame, jira_df: pd.DataFrame) -> pd.DataFrame:
    """Extract typed edges; every row must reference known entities."""
    authored = github_df[["actor_email", "pr_id"]].assign(
        src=lambda d: "person:" + d["actor_email"],
        dst=lambda d: "pr:" + d["pr_id"].astype(str),
        type="authored",
    )[["src", "dst", "type"]]

    resolves = jira_df[jira_df["resolves"].notna()].assign(
        src=lambda d: "issue:" + d["issue_id"].astype(str),
        dst=lambda d: "issue:" + d["resolves"].astype(str),
        type="resolves",
    )[["src", "dst", "type"]]

    edges = pd.concat([authored, resolves], ignore_index=True)
    bad = edges[~edges["type"].isin(EDGE_TYPES)]
    if not bad.empty:
        raise ValueError(f"Edge types not in vocab: {bad['type'].unique().tolist()}")
    return edges
```

```python
# src/sentinel/pipelines/compile/pipeline.py
from kedro.pipeline import Pipeline, node, pipeline
from .nodes import (
    clean_github, resolve_people,
    build_primary_entities, build_primary_edges,
)


def create_pipeline(**_) -> Pipeline:
    return pipeline([
        node(clean_github, inputs="raw_github_prs", outputs="int_github",
             name="clean_github"),
        node(resolve_people,
             inputs=["int_github", "int_jira", "int_slack"],
             outputs="primary_people", name="resolve_people"),
        node(build_primary_entities,
             inputs=["primary_people", "primary_repos", "primary_docs"],
             outputs="primary_entities", name="build_primary_entities"),
        node(build_primary_edges,
             inputs=["int_github", "int_jira"],
             outputs="primary_edges", name="build_primary_edges"),
    ])
```

### §19.2 `graph` pipeline

```python
# src/sentinel/pipelines/graph/nodes.py
from __future__ import annotations
import numpy as np, pandas as pd
from sentinel.graph.embeddings import embed_batch


def compute_embeddings(entities: pd.DataFrame) -> pd.DataFrame:
    texts = entities["name"].fillna("").tolist()
    vecs = embed_batch(texts, model="voyage-3")
    return entities.assign(embedding=list(vecs), model_version="voyage-3")[
        ["id", "embedding", "model_version"]
    ]


def materialize_pr_context(entities: pd.DataFrame,
                           edges: pd.DataFrame) -> pd.DataFrame:
    """Pre-compute the 'related context' view for PRs."""
    prs = entities[entities["type"] == "pr"]
    authored = edges[edges["type"] == "authored"]
    joined = prs.merge(authored, left_on="id", right_on="dst")
    return joined.rename(columns={"src": "author_id"})[
        ["id", "name", "author_id"]
    ]
```

## §20 Dagster Code Locations

Dagster is the outer orchestrator. It materializes the Kedro pipelines as software-defined assets and runs sensors/schedules on top.

```python
# src/sentinel/orchestration/dagster_defs/__init__.py
from dagster import Definitions, load_assets_from_modules
from . import assets, schedules, sensors, resources

defs = Definitions(
    assets=load_assets_from_modules([assets]),
    schedules=schedules.all_schedules,
    sensors=sensors.all_sensors,
    resources=resources.all_resources,
)
```

```python
# src/sentinel/orchestration/dagster_defs/assets.py
from dagster import asset, AssetCheckResult, asset_check
from sentinel.pipelines.compile.pipeline import create_pipeline as compile_pipeline
from sentinel.pipelines.graph.pipeline    import create_pipeline as graph_pipeline
from sentinel.ingest.github import run as run_github_ingest


@asset(group_name="raw")
def raw_github_prs(context) -> None:
    cursor = context.instance.get_cursor("ingest.github") or "1970-01-01"
    new_cursor = run_github_ingest(since=cursor)
    context.instance.set_cursor("ingest.github", new_cursor)


@asset(group_name="primary", deps=[raw_github_prs])
def primary_entities(context) -> None:
    compile_pipeline().run()   # wired via kedro-dagster


@asset(group_name="graph", deps=[primary_entities])
def graph_embeddings(context) -> None:
    graph_pipeline().run()


@asset_check(asset=primary_entities)
def no_dangling_edges(context) -> AssetCheckResult:
    from sentinel.graph.queries import count_dangling_edges
    n = count_dangling_edges()
    return AssetCheckResult(passed=(n == 0),
                            metadata={"dangling": n})
```

```python
# src/sentinel/orchestration/dagster_defs/schedules.py
from dagster import ScheduleDefinition, AssetSelection, define_asset_job

nightly_compile = ScheduleDefinition(
    job=define_asset_job("nightly_compile",
                         selection=AssetSelection.groups("primary", "graph")),
    cron_schedule="0 2 * * *",
)

hourly_slack = ScheduleDefinition(
    job=define_asset_job("hourly_slack",
                         selection=AssetSelection.keys(["raw_slack_messages"])),
    cron_schedule="0 * * * *",
)

all_schedules = [nightly_compile, hourly_slack]
```

```python
# src/sentinel/orchestration/dagster_defs/sensors.py
from dagster import sensor, RunRequest, SensorEvaluationContext

@sensor(job_name="nightly_compile", minimum_interval_seconds=300)
def drift_sensor(context: SensorEvaluationContext):
    from sentinel.graph.queries import detect_drift
    drift = detect_drift()
    if drift:
        yield RunRequest(run_key=f"drift-{drift['id']}",
                         tags={"drift": "true"})

all_sensors = [drift_sensor]
```

## §21 CrewAI Crew (default)

CrewAI is the default agent runtime. One file wires the crew; five files implement the agents (already scaffolded by the persona markdowns).

```python
# src/sentinel/agents/crew.py
from crewai import Agent, Crew, Task, Process
from sentinel.llm.gateway import llm
from sentinel.agents.tools.graph_tool import GraphTool
from sentinel.agents.tools.repo_tool import RepoTool
from sentinel.agents.tools.test_tool import TestTool
from sentinel.agents.tools.trace_tool import TraceTool


def build_crew(work_order) -> Crew:
    graph_tool = GraphTool()
    repo_tool  = RepoTool()
    test_tool  = TestTool()
    trace_tool = TraceTool()

    analyst = Agent(
        role="Analyst", goal="Tell the team what's new and what's rotting.",
        backstory=open(".claude/personas/analyst.md").read(),
        llm=llm("analyst"), tools=[graph_tool],
        verbose=True, allow_delegation=False,
    )
    architect = Agent(
        role="Architect", goal="Keep the graph and architecture honest.",
        backstory=open(".claude/personas/architect.md").read(),
        llm=llm("architect"), tools=[graph_tool],
        verbose=True, allow_delegation=False,
    )
    developer = Agent(
        role="Developer", goal="Ship the story.",
        backstory=open(".claude/personas/developer.md").read(),
        llm=llm("developer"), tools=[graph_tool, repo_tool, test_tool],
        verbose=True, allow_delegation=False,
    )
    qa = Agent(
        role="QA", goal="Prove the story works or say why it doesn't.",
        backstory=open(".claude/personas/qa.md").read(),
        llm=llm("qa"), tools=[repo_tool, test_tool, trace_tool, graph_tool],
        verbose=True, allow_delegation=False,
    )
    po = Agent(
        role="PO", goal="Close the loop; refuse what isn't done.",
        backstory=open(".claude/personas/po.md").read(),
        llm=llm("po"), tools=[graph_tool],
        verbose=True, allow_delegation=False,
    )

    tasks = _tasks_for(work_order, {
        "analyst": analyst, "architect": architect,
        "developer": developer, "qa": qa, "po": po,
    })

    return Crew(
        agents=[analyst, architect, developer, qa, po],
        tasks=tasks,
        process=Process.sequential,
        memory=True,
        cache=True,
    )


def _tasks_for(wo, agents):
    """Pick the agent subset + task chain for this WorkOrder."""
    if wo.type == "story-impl":
        return [
            Task(description=f"Analyze context for story {wo.payload['story_id']}",
                 agent=agents["analyst"], expected_output="context brief"),
            Task(description="Implement the story",
                 agent=agents["developer"], expected_output="PR branch"),
            Task(description="Run QA gate", agent=agents["qa"],
                 expected_output="gate file"),
            Task(description="Close or bounce", agent=agents["po"],
                 expected_output="status transition"),
        ]
    if wo.type == "digest":
        return [Task(description="Weekly digest", agent=agents["analyst"],
                     expected_output="markdown digest")]
    raise ValueError(f"No task chain for WorkOrder type {wo.type!r}")
```

## §22 LangGraph Alternative (appendix)

Use LangGraph when you need conditional routing, retries with state, or parallel branches that CrewAI's sequential model can't express cleanly. Same five agents, same tools; different orchestrator.

```python
# src/sentinel/orchestration/langgraph_alt/graph.py
from langgraph.graph import StateGraph, END
from typing import TypedDict

class State(TypedDict):
    work_order: dict
    context: str | None
    diff: str | None
    gate: dict | None
    verdict: str | None

def analyst_node(state: State) -> State:
    from sentinel.agents.analyst import run as analyst_run
    state["context"] = analyst_run(state["work_order"])
    return state

def developer_node(state: State) -> State:
    from sentinel.agents.developer import run as dev_run
    state["diff"] = dev_run(state["work_order"], state["context"])
    return state

def qa_node(state: State) -> State:
    from sentinel.agents.qa import run as qa_run
    state["gate"] = qa_run(state["work_order"], state["diff"])
    return state

def po_node(state: State) -> State:
    from sentinel.agents.po import run as po_run
    state["verdict"] = po_run(state["work_order"], state["gate"])
    return state

def build_graph():
    g = StateGraph(State)
    g.add_node("analyst",  analyst_node)
    g.add_node("developer", developer_node)
    g.add_node("qa",       qa_node)
    g.add_node("po",       po_node)
    g.set_entry_point("analyst")
    g.add_edge("analyst",  "developer")
    g.add_edge("developer", "qa")
    g.add_conditional_edges(
        "qa",
        lambda s: "po" if s["gate"]["verdict"] == "pass" else "developer",
        {"po": "po", "developer": "developer"},
    )
    g.add_edge("po", END)
    return g.compile()
```

Pick one orchestrator and stick with it. Switching is a 2-week project, not a runtime flag. CrewAI is the default because it's simpler; LangGraph is the upgrade path when Phase 3's real-time routing needs it.

## §23 LiteLLM Gateway

One function. Every LLM call in Sentinel goes through it. Direct SDK calls are forbidden by CI lint.

```python
# src/sentinel/llm/gateway.py
from __future__ import annotations
import os, functools, time
from typing import Any
import litellm
from langfuse import Langfuse
from opentelemetry import trace

litellm.telemetry = False
litellm.set_verbose = False
langfuse = Langfuse()
tracer = trace.get_tracer("sentinel.llm")


_ROUTES = {
    # role:       (model,                       fallbacks)
    "analyst":   ("anthropic/claude-sonnet-4",  ["openai/gpt-5-mini"]),
    "architect": ("anthropic/claude-sonnet-4",  ["openai/gpt-5"]),
    "developer": ("anthropic/claude-sonnet-4",  ["openai/gpt-5"]),
    "qa":        ("anthropic/claude-haiku-4-5", ["anthropic/claude-sonnet-4"]),
    "po":        ("anthropic/claude-haiku-4-5", ["openai/gpt-5-mini"]),
}


def llm(role: str):
    """Return a CrewAI-compatible LLM that routes via LiteLLM + logs to Langfuse."""
    primary, fallbacks = _ROUTES[role]

    @functools.wraps(litellm.completion)
    def _call(messages: list[dict], **kw) -> Any:
        span = tracer.start_as_current_span(f"llm.{role}")
        t = langfuse.trace(name=f"agent.{role}",
                           metadata={"role": role, "primary": primary})
        gen = t.generation(name=role, model=primary,
                           input=messages, model_parameters=kw)
        try:
            with span as s:
                s.set_attribute("sentinel.role", role)
                s.set_attribute("sentinel.model", primary)
                resp = litellm.completion(
                    model=primary, messages=messages,
                    fallbacks=fallbacks, **kw,
                )
                gen.end(output=resp.choices[0].message.content,
                        usage=resp.usage.model_dump())
                return resp
        except Exception as e:
            gen.end(level="ERROR", status_message=str(e))
            raise
    return _call
```

Routing rules live in `conf/base/parameters_agents.yml` in real life; the dict above is a readable summary. Data classification (`public`, `internal`, `confidential`) is a separate axis; confidential data routes to local `vllm` via the `cuda` feature (pixi env `cuda`).

## §24 Observability: OTel + Langfuse

**Principle:** one span for every boundary crossing. The boundary between a human request and the system; between the system and an LLM; between the system and external I/O.

```python
# src/sentinel/observability/otel.py
from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
from opentelemetry.instrumentation.httpx import HTTPXClientInstrumentor
from opentelemetry.instrumentation.sqlalchemy import SQLAlchemyInstrumentor


def setup(app=None, engine=None):
    resource = Resource.create({"service.name": "sentinel"})
    provider = TracerProvider(resource=resource)
    provider.add_span_processor(BatchSpanProcessor(OTLPSpanExporter()))
    trace.set_tracer_provider(provider)
    if app is not None:
        FastAPIInstrumentor.instrument_app(app)
    if engine is not None:
        SQLAlchemyInstrumentor().instrument(engine=engine)
    HTTPXClientInstrumentor().instrument()
```

Grafana dashboards (committed as JSON in `ops/grafana/`):
1. **Agent roundtrip latency** — p50/p95/p99 per agent, stacked by stage.
2. **Cost per WorkOrder type** — $USD per day, broken down by role and provider.
3. **Query API SLA** — `/context/pr`, `/context/oncall`, `/search` with 2s/5s/30s alerts.
4. **Ingestion freshness** — time since last successful materialization, per source.
5. **Graph health** — node count, edge count, orphan count, vocabulary violations.

## §25 Storage: Minio + PostgreSQL + Filesystem

**Minio layout:**
```
sentinel-raw/
  github/<yyyy-mm-dd>/<cursor>.jsonl
  jira/<yyyy-mm-dd>/...
  ...
sentinel-primary/
  entities.parquet
  edges.parquet
sentinel-artifacts/
  <work_order_id>/<artifact_id>.md
sentinel-airgap/
  ...
```

**Postgres schema (condensed):**
```sql
CREATE TABLE entities (
  id          text PRIMARY KEY,             -- e.g. "pr:12345"
  type        text NOT NULL,
  name        text NOT NULL,
  source      text NOT NULL,
  payload     jsonb NOT NULL DEFAULT '{}',
  created_at  timestamptz NOT NULL DEFAULT now(),
  updated_at  timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE edges (
  src   text NOT NULL REFERENCES entities(id) ON DELETE CASCADE,
  dst   text NOT NULL REFERENCES entities(id) ON DELETE CASCADE,
  type  text NOT NULL,
  meta  jsonb NOT NULL DEFAULT '{}',
  PRIMARY KEY (src, dst, type)
);
CREATE INDEX edges_dst_idx ON edges (dst, type);

CREATE EXTENSION IF NOT EXISTS vector;
CREATE TABLE embeddings (
  entity_id     text PRIMARY KEY REFERENCES entities(id) ON DELETE CASCADE,
  model_version text NOT NULL,
  embedding     vector(1024) NOT NULL
);

CREATE TABLE work_orders (
  id                  uuid PRIMARY KEY,
  type                text NOT NULL,
  payload             jsonb NOT NULL,
  priority            int  NOT NULL DEFAULT 5,
  data_classification text NOT NULL DEFAULT 'internal',
  created_at          timestamptz NOT NULL DEFAULT now(),
  status              text NOT NULL DEFAULT 'queued'
);

CREATE TABLE artifacts (
  id              uuid PRIMARY KEY,
  work_order_id   uuid NOT NULL REFERENCES work_orders(id) ON DELETE CASCADE,
  type            text NOT NULL,
  content_s3_key  text NOT NULL,          -- content in minio, row is index
  evidence_edges  jsonb NOT NULL DEFAULT '[]',
  trace_id        text NOT NULL,
  cost_usd        numeric(10,4) NOT NULL DEFAULT 0,
  created_at      timestamptz NOT NULL DEFAULT now()
);

-- RLS
ALTER TABLE entities ENABLE ROW LEVEL SECURITY;
CREATE POLICY entities_visible ON entities
  FOR SELECT USING (payload->>'classification' IS DISTINCT FROM 'confidential'
                    OR current_setting('sentinel.user_has_conf') = 'true');
```

**Filesystem:** ephemeral per-run scratch at `/var/run/sentinel/<run_id>/`. Nothing durable.

---

# PART V — SHIP IT

## §26 Testing: pytest + agent evals

Three layers:
1. **Unit** (`tests/unit/`) — pure functions, fast, ≥80% coverage target.
2. **Integration** (`tests/integration/`) — Kedro pipelines end-to-end against a test Postgres + Minio (via docker-compose). VCR cassettes for connectors.
3. **Agent evals** (`tests/evals/`) — Inspect AI suites with fixed graph snapshots + expected artifacts. Run nightly; one per agent.

Example eval, one file:

```python
# tests/evals/qa_eval.py
from inspect_ai import Task, task
from inspect_ai.dataset import json_dataset
from inspect_ai.scorer import includes, at_least
from inspect_ai.solver import generate, system_message

@task
def qa_gate_accuracy():
    return Task(
        dataset=json_dataset("tests/evals/fixtures/qa_gates.jsonl"),
        solver=[
            system_message(open(".claude/personas/qa.md").read()),
            generate(),
        ],
        scorer=at_least(2, [
            includes("verdict"),
            includes("AC-"),
            includes("trace_id"),
        ]),
    )
```

Fixtures are committed. A model change that regresses the eval fails CI.

## §27 CI/CD: GitHub Actions

```yaml
# .github/workflows/ci.yml
name: CI
on: [push, pull_request]

jobs:
  lint-and-test:
    runs-on: ubuntu-latest
    services:
      postgres:
        image: postgres:16
        env: { POSTGRES_PASSWORD: test }
        ports: ["5432:5432"]
      minio:
        image: minio/minio:latest
        ports: ["9000:9000"]
    steps:
      - uses: actions/checkout@v4
      - uses: prefix-dev/setup-pixi@v0.8.1
        with: { pixi-version: v0.34.0 }
      - run: pixi install
      - run: pixi run lint
      - run: pixi run typecheck
      - run: pixi run test
      - run: pixi run test-int
      - run: pixi run helm-lint

  specs-schema-check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: prefix-dev/setup-pixi@v0.8.1
      - run: pixi run python scripts/validate-specs.py

  nightly-evals:
    if: github.event_name == 'schedule'
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: prefix-dev/setup-pixi@v0.8.1
      - run: pixi run test-eval
```

Release workflow builds OCI images, signs them (cosign), pushes to the registry, and updates the Helm chart appVersion. Tag-triggered, not manual.

## §28 Deployment: Helm + OpenShift

Helm chart in `helm/sentinel/`. Values split into `values.yaml` (defaults), `values.prod.yaml` (prod overrides), `values.airgap.yaml` (no external endpoints).

Key decisions:
- **One chart, three value files.** Do not maintain three charts.
- **Each agent is its own Deployment.** Easy horizontal scaling per role; easy cost attribution.
- **Dagster runs as a Deployment + CronJob workspace.** Not a StatefulSet; run state is in Postgres.
- **Secrets via ExternalSecrets operator.** Never via Helm values.
- **OpenShift overlay** in `openshift/prod/` uses kustomize to add Route + SecurityContextConstraints on top of the Helm output.

## §29 Rollout: Four Phases

Four phases. Each ships a product surface that is useful on its own. No big-bang release.

### Phase 1 — Foundation (Week 1–4)
- `pixi.toml`, repo layout, docker-compose, CI.
- L1 for GitHub + Jira.
- L2 compile pipeline.
- L3 minimal graph (entities + edges, no embeddings yet).
- L5 `/search` + `/graph/:id` endpoints.
- **Ship:** a graph you can query. No agents yet.

### Phase 2 — Agents (Week 5–8)
- LiteLLM + Langfuse.
- Analyst + Architect agents, read-only.
- Weekly digest auto-generated.
- **Ship:** digests in a Slack channel; humans read them.

### Phase 3 — Build loop (Week 9–14)
- Developer + QA + PO agents.
- Spec-kit commands wired.
- IDE extension talks to MCP server.
- **Ship:** Dev agent closes its first story end-to-end.

### Phase 4 — Production (Week 15–20)
- Helm + OpenShift.
- L1 for Slack, Confluence, Gdocs, La Suite.
- Embeddings + `pr_context` API.
- Airgap bundle.
- Grafana dashboards, SLAs.
- **Ship:** prod deploy, external users, on-call runbook.

Twenty weeks, end to end. If you are past week 20 and not in prod, stop and read the spec again — something was swapped in that shouldn't have been.

---

# PART VI — APPENDICES

## §A Glossary

- **Artifact** — a thing produced by an agent (markdown, code diff, gate file) and stored in Minio + indexed in Postgres.
- **Audit Flow** — the nightly loop that detects drift and raises ADR gaps.
- **BMAD-METHOD** — a two-phase agentic-planning + agentic-building methodology.
- **Drift** — a gap between what an ADR/spec says and what the code actually does.
- **Epic** — a ~1–2 week slice of work, produced by sharding the PRD.
- **Evidence edge** — a graph edge attached to an artifact that points at the nodes the agent used.
- **Ingestion Flow** — the scheduled loop that pulls from external tools.
- **Layer (L1–L5)** — the five-layer architecture (§11).
- **Persona** — the markdown file defining an agent's role, tools, and refusals.
- **Query Flow** — the request-response loop that produces artifacts on demand.
- **spec-kit** — GitHub's executable-spec toolkit; runs as slash commands.
- **Story** — the unit of work a Dev agent implements; sized for one context window.
- **WorkOrder** — the typed request that enters the agent layer.

## §B Open Questions

These are deliberately left open. Flag each in `specs/000-open-questions/spec.md` and resolve in Phase 1.

1. **Embedding model** — `voyage-3` is the default. Revisit after benchmarking against `text-embedding-3-large` and local `bge-m3` on our actual graph.
2. **CrewAI vs LangGraph default** — lock this in after Phase 2. If sequential crews hit a wall on Story 03.07 (parallel audit branches), flip to LangGraph.
3. **Per-team branding** — if multiple teams adopt Sentinel, do they each get a branded digest or one house style? Pick before Phase 4.
4. **Cost ceilings** — per-agent-per-day $ ceilings are a Phase 2 decision. Start with $10/agent/day; revisit after two weeks of real data.
5. **MCP surface scope** — how many of Sentinel's internal tools to expose to external IDEs via MCP? Default: graph.query, pr_context, digest.read. Grow the list only after Phase 3 ships.
6. **On-prem LLM** — if the `cuda` feature gets heavy use in confidential routing, graduate vLLM from "optional" to "required" and re-solve the environments.

## §C Reading List

Short list; all worth reading end-to-end before you start.

1. **BMAD-METHOD README** — `https://github.com/bmad-code-org/BMAD-METHOD`
2. **spec-kit README** — `https://github.com/github/spec-kit`
3. **unity-data-stack README + CLAUDE.md** — the reference implementation, branch `develop`
4. **Kedro data engineering convention** — the L0–L8 layer model
5. **Dagster software-defined assets** — the mental model that makes Sentinel's graph work
6. **CrewAI docs** — sequential vs hierarchical processes
7. **LangGraph docs** — state + conditional edges
8. **LiteLLM routing docs** — fallbacks, retries, cost tagging
9. **Langfuse self-host guide** — the airgap path matters for Phase 4
10. **OpenTelemetry semantic conventions for GenAI** — align `llm.*` attribute names with the emerging standard

---

**End of spec. Build it.**
