# Sentinel Spec — v2.0 End-to-End Review

> Consolidated review of **Sentinel-Build-Spec.md** (v1.0) +
> **Sentinel-Build-Spec-Addendum-v1.1.md** (Django/lasuite, Docs, kedro-dagster,
> BSL, agent-skills, OpenLineage).
>
> This document does not re-print the spec. It is the **refinement plan**:
> what's strong, what's fragile, what's missing, and — for each — the exact
> edit to apply. Treat it as the v2.0 diff, organized by theme.

---

## 0. TL;DR of the review

**Strengths to preserve.**
1. The five-layer contract + three flows is a genuinely load-bearing mental model — do not dilute it.
2. Column-level OpenLineage as a CI gate is the single most valuable constraint in the spec. Keep it strict.
3. The BMAD plan-in-web / build-in-IDE split maps cleanly onto spec-kit. Don't collapse them.
4. Pixi + one `pixi.toml` as the whole build surface is correct. Resist the urge to add a second manifest.

**Structural weaknesses to fix in v2.0.**
1. **No stable extension interface.** Sources, agents, skills, tools, semantic models — all are opinionated but not versioned. A third team adding a new source in month 9 will monkey-patch.
2. **No threat model.** "No secrets in logs" is a rule, not a model. EU public-sector airgap deploys need a real one.
3. **No capacity plan.** Token budgets, LLM rate limits, Marquez retention, PG growth — all hand-waved.
4. **Prompt & model versioning is implicit.** If a persona prompt changes, you can't replay last week's decision. Unacceptable for an auditable factory.
5. **Eval-as-CI is described, not enforced.** Inspect AI is in the manifest; no gate references it.
6. **Multi-tenancy is called a non-goal, then the PRD leaks multi-team assumptions.** Pick one.
7. **Graph store choice under-tested.** pgvector + edge table is fine for reads; graph-analytical queries will hurt by Phase 3.
8. **Disaster recovery is absent.** No backup/restore, no RTO/RPO, no replay semantics for agent runs.

The rest of this doc is the fix list.

---

## 1. Add a stable extension model (the single biggest leverage point)

Every extensible system in the spec (sources, agents, skills, tools, semantic
models, LLM routes, OpenLineage emitters) needs a **versioned contract** and a
**registration mechanism**. Today they're ad-hoc. Codify it.

### 1.1 Introduce `sentinel.contracts` package

Single module; every extension point is a Pydantic model + a discovery hook.

```python
# src/sentinel/contracts/__init__.py
from .source     import Source, SourceV1     # connectors
from .agent      import Agent,  AgentV1      # personas
from .skill      import Skill,  SkillV1      # agent-skills spec
from .tool       import Tool,   ToolV1       # write-capable tool belt
from .semantic   import SemanticModel, SemanticModelV1
from .llm_route  import LLMRoute, LLMRouteV1
from .emitter    import LineageEmitter, LineageEmitterV1
```

Each `*V1` is a frozen Pydantic model. Extensions declare which version they
conform to; registration fails loudly on mismatch. **Contracts bump version
only via an ADR.**

### 1.2 Entry-point discovery

Use `importlib.metadata` entry points so third-party packages can ship Sentinel
extensions without touching the repo:

```toml
# pyproject.toml (canonical source)
[project.entry-points."sentinel.sources"]
github      = "sentinel.ingest.github:GitHubSource"
jira        = "sentinel.ingest.jira:JiraSource"
docs_impress = "sentinel.ingest.docs_impress:DocsImpressSource"

[project.entry-points."sentinel.agents"]
analyst   = "sentinel.agents.analyst:AnalystAgent"
architect = "sentinel.agents.architect:ArchitectAgent"
# …

[project.entry-points."sentinel.skills"]
"graph.query"    = "sentinel.agents.skills.sentinel.graph_query"
"lineage.trace"  = "sentinel.agents.skills.sentinel.lineage_trace"
"semantic.call"  = "sentinel.agents.skills.sentinel.semantic_call"
```

Now a plug-in package like `sentinel-ingest-gitea` simply publishes its own
entry points. **Write this in v2.0 §11.** It unblocks every "can we add X"
conversation for the next two years.

### 1.3 Registry CLI

```
pixi run sentinel registry list sources
pixi run sentinel registry show agent analyst
pixi run sentinel registry verify      # fails if any extension violates its contract
```

CI runs `verify` on every PR.

---

## 2. Prompt & model versioning (make the factory replayable)

**Problem.** A Langfuse trace today records which model was called but not
which *version of the persona prompt* produced it. Three weeks from now you
cannot replay a decision.

**Fix — three parts.**

1. **Every persona markdown carries a `prompt_version: YYYY-MM-DD-N` field**, and
   every skill in `src/sentinel/agents/skills/sentinel/` carries `skill_version`.
   Changes to either bump the version in the same commit.

2. **`sentinel.llm.gateway` attaches `prompt_version`, `skill_versions[]`,
   `model_snapshot`, and `route_version` to every LiteLLM call**, as tags
   Langfuse can filter on.

3. **A model-pinning ADR file** at `docs/adrs/models/pins.yml` names the
   exact model string per role. Upgrade = a PR that changes this file, with
   an Inspect AI eval suite attached.

```yaml
# docs/adrs/models/pins.yml
analyst:
  current:  anthropic/claude-sonnet-4@2026-03-15
  previous: anthropic/claude-sonnet-4@2025-12-10
  rollback: immediate  # flip `current` ← `previous`
developer:
  current:  anthropic/claude-sonnet-4@2026-03-15
  previous: anthropic/claude-opus-4@2026-01-20
  rollback: 24h
```

Replay = pick a past trace, read its versions, re-run with the pinned
prompt/skill snapshot from git. Makes auditability real instead of aspirational.

---

## 3. Eval-as-CI (close the loop on reliability)

Inspect AI is mentioned but not gating. Do this:

1. **Per-persona eval suites** live at `tests/evals/<role>_eval.py` (already in
   v1.0). Add **per-skill evals** at `tests/evals/skills/<skill>.py`.
2. **Fixtures are committed.** A regression is reproducible.
3. **CI job `agent-evals-gate`** runs on every PR that changes a persona, skill,
   prompt, or pin file. Fails if any eval drops >2 points from main.
4. **Nightly expanded suite** runs the full eval catalog; results land in a
   Grafana panel; a ≥5-point regression pages on-call.
5. **Each eval emits an OpenLineage `RunEvent`** — yes, even evals — so you can
   trace "this production artifact descends from a model that failed eval X."

---

## 4. Threat model & security (this is what lets you ship to EU public sector)

v1.0 says "no secrets in logs" and "RLS on tables." Expand to a real model.

### 4.1 STRIDE pass, one page in `docs/security/threat-model.md`

| Threat                          | Asset                    | Mitigation                                                                                            |
| ------------------------------- | ------------------------ | ----------------------------------------------------------------------------------------------------- |
| Spoofing                        | Agent identity           | Workload identity (SPIFFE/SPIRE) or OIDC to k8s SA; no shared service tokens                          |
| Tampering (prompt injection)    | Ingested content         | Content sanitization layer at L1→L2 boundary; agent-read inputs pass through `sentinel.safety.unwrap` |
| Repudiation                     | Agent decisions          | Langfuse traces + OpenLineage events are the signed audit log; both retained in WORM storage          |
| Information disclosure          | PII in embeddings        | `lineage.pii` classifier; confidential-tagged columns routed to local vLLM only                       |
| Denial of service               | LLM rate limits          | Per-agent-per-day token ceilings; priority queue; backpressure via Dagster run queue                  |
| Elevation of privilege          | Developer agent write    | Agents commit to forks/branches only; merge requires human+QA gate; signed commits (sigstore/cosign) |

### 4.2 Supply chain

- **SBOM (CycloneDX)** generated on every release by `syft` in CI; attached to the release.
- **Images signed** with cosign, keyless via GitHub OIDC in connected mode, offline key in airgap.
- **Pixi lockfile committed and verified** in CI (`pixi install --frozen`).
- **Third-party agent-skills pinned by commit SHA** in the submodule; sync requires PR.

### 4.3 Secrets

- **ExternalSecrets operator** (already in v1.1) — make it mandatory; no Helm values carry secrets.
- **Per-source OAuth tokens rotated on a schedule**, stored in Vault; Dagster reads via ESO.
- **LLM provider keys split by data classification** — different keys for public/internal/confidential routes.

---

## 5. Cost & performance — stop hand-waving

Add `docs/ops/capacity-plan.md` with these numbers (fill in before Phase 1 ends):

| Dimension                       | Target (Phase 4)                              | Alert threshold |
| ------------------------------- | --------------------------------------------- | --------------- |
| LLM cost                        | $X/agent/day (soft), $Y/agent/day (hard cap)  | 80% soft        |
| Tokens per WorkOrder            | p50 < 4k, p95 < 20k                            | p95 > 30k       |
| Ingestion lag (Slack/GitHub)    | <15 min p95                                    | >30 min         |
| `/context/pr` latency           | <2s p95                                        | >3s             |
| Marquez events/sec              | peak 500/s sustained                           | >1000/s         |
| PG size                         | <200 GB by end of Phase 4                      | >150 GB         |

Backpressure: Dagster run queue + LiteLLM retry/fallback + a Redis-backed
token-bucket per agent role (`sentinel.llm.budget`).

Caching: **prompt cache on by default** (Anthropic cache-control / OpenAI
prompt caching); **LiteLLM response cache** on deterministic calls only
(temp=0, seed pinned).

---

## 6. Operability — turn into a real product, not a demo

### 6.1 SLOs committed, not aspirational

`docs/ops/slos.yml` with three SLOs Phase 4 must meet, measured on a 28-day window:

```yaml
- name: context-card-latency
  sli:  "http_request_duration_seconds{route='/context/pr'} p95"
  slo:  2.0
  window: 28d
  budget: 1%
- name: digest-freshness
  sli:  "time_since_last_successful{job='analyst.weekly_digest'} p95"
  slo:  86400        # 24h
  budget: 2%
- name: lineage-completeness
  sli:  "ratio(datasets_with_column_lineage / datasets_total)"
  slo:  0.98
  window: 7d
```

### 6.2 Runbooks at `docs/runbooks/`

Minimum set to ship Phase 4: `litellm-outage.md`, `marquez-down.md`,
`pg-restore.md`, `docs-impress-offline.md`, `agent-runaway-cost.md`,
`poisoned-ingestion.md`.

### 6.3 Disaster recovery

- **Postgres:** daily logical dump to MinIO + WAL-G continuous archiving. RPO 15 min, RTO 2 h.
- **MinIO:** versioned buckets; nightly cross-region replication in non-airgap, offline-media rotation in airgap.
- **Replay semantics:** every WorkOrder is replayable by ID from its run record + graph snapshot pointer + prompt/model pins. Add `pixi run sentinel replay <work_order_id>`.

### 6.4 Chaos drills

One per quarter: pull LiteLLM for 30 min; pull Marquez for 30 min; restore PG
from yesterday's backup. Document results. Failing a drill blocks the next
release.

---

## 7. Graph store — reopen ADR-008 with a calibrated answer

v1.0 picked pgvector + PG edge table for simplicity. Given v1.1's additions
(lineage graph via Marquez, semantic layer via BSL/Ibis, agent graph queries),
**the graph is going to be queried harder than v1.0 anticipated.**

**Recommendation: keep PG as system of record; add KùzuDB (embedded,
MIT-licensed, property graph, columnar, Cypher) for analytical graph queries.**

- Owner: `src/sentinel/graph/analytical.py`.
- Rebuilt from PG nightly by a Kedro node; emits OpenLineage.
- Read-only from agents via a `graph.analytical_query` skill (Cypher).
- No net new service; Kùzu is a library, not a server.

This is cheap (one file, one nightly job) and unblocks "what are the 3-hop
neighbors of this ADR" and PageRank-style queries that will be slow on PG.

**Do not add Neo4j.** One more stateful service is not worth it at this size.

---

## 8. Multi-tenancy — pick one, commit

v1.0 §3 says non-goal. PRD §6 goals leak multi-team language. Resolve:

**Decision: single-tenant per deployment, multi-team per deployment.** One
Sentinel = one org. Within that org, `team_id` is a first-class column on
entities, edges, work_orders, artifacts. RLS enforces team-scoped visibility
with an `org-admin` role that sees everything.

This is not multi-tenancy. It is correctly-done single-tenancy. Ship it
like this and skip the four-quarter rewrite.

---

## 9. Lineage strictness — tighten what's already there

v1.1 §9b is strong. Three additions:

1. **`traceparent` ↔ OpenLineage `RunEvent`** bidirectional linking.
   OpenLineage facet: `traceparent`. OTel span attribute: `openlineage.run_id`.
   One click from any Grafana span lands on its Marquez page.

2. **Agent-emitted `ColumnLineage` is required for writes to entities/edges.**
   When the Architect agent adds an ADR that links to a graph node, the
   write tool emits columnLineage linking the ADR text spans to the node
   fields they reference. Yes, this is pedantic. Yes, it's worth it when
   QA asks "where did that claim come from."

3. **Lineage-replay test.** Every Kedro pipeline PR runs
   `pixi run lineage-verify --diff-against=main`: CI fails if column lineage
   changed but the `column_map` in code didn't.

---

## 10. Agent framework — keep CrewAI default, harden the adapter

Don't flip to LangGraph or Pydantic AI yet. Do add this:

**`src/sentinel/agents/runtime/`** — a thin adapter layer with one interface:

```python
class AgentRuntime(Protocol):
    async def run(self, wo: WorkOrder, crew: CrewSpec) -> Artifact: ...
```

Implementations: `CrewAIRuntime`, `LangGraphRuntime`, `PydanticAIRuntime`.
`sentinel.settings.agent_runtime` picks one per deployment. WorkOrder type
can override (use LangGraph for `story-impl` because it has retries, CrewAI
for `digest` because it's sequential).

This is the escape hatch. You don't commit to a framework for life; you
commit to the *interface*.

---

## 11. Developer experience — the thing that actually determines velocity

Ship this before Phase 2 or it doesn't matter how clever the architecture is:

1. **`pixi run doctor`** — one command that checks: pixi lockfile frozen, docker running, postgres reachable, MinIO bucket created, Langfuse key set, model pin file parseable, registry verifies. Green check or exit 1 with the exact fix.

2. **`pixi run seed` produces a 30-minute-demo-ready graph.** Committed fixtures. A new contributor goes from `git clone` to a working digest in <10 min.

3. **Error messages with a URL to a runbook.** Every raised exception in `sentinel.*` carries a `help_url`.

4. **`pixi run sentinel logs --run <id>`** — joins Langfuse trace + OTel spans + OpenLineage run into a single TUI view. Saves so much time it justifies its existence alone.

5. **`CLAUDE.md` at the root** lists the 20 files a new joiner should read in order. Update this weekly.

---

## 12. Governance & change control

Small but load-bearing:

- **CODEOWNERS** per layer: `L1` owned by ingestion maintainers, `L3` by graph team, etc. Enforced in CI.
- **Conventional Commits → auto-generated `CHANGELOG.md`** per release, grouped by layer.
- **Every ADR is a file, every file is required** — broken link = CI fail.
- **Persona/prompt PRs require a linked eval run.** No eval attached → PR blocked.
- **Weekly "spec-diff" meeting** (20 min): Architect agent auto-generates a diff between last week's spec state and this week's. Humans review and triage.

---

## 13. Observability — two additions, one removal

- **Add: `sentinel.observability.decisions`** — a `Decision` event type for any agent action that writes (create ADR, close story, publish digest). Stored in PG + shipped to Loki. Separate from LLM traces; these are the *product* events.
- **Add: Grafana "Factory Floor" dashboard** — one screen showing all five agents' current work, queue depth, cost burn, last eval score, last lineage gate pass.
- **Remove: OpenTelemetry semantic-conventions-for-GenAI dependency on unstable fields.** Pin to a specific spec version in an ADR; re-pin on a schedule, not ad-hoc.

---

## 14. Growth path — what v2.0 does not ship but must not preclude

Design decisions that protect v3.0+ without adding v2.0 surface area:

1. **Sources are versioned and independent.** A third-party `sentinel-ingest-gitea` package must be addable without touching core.
2. **The semantic layer is the only analytics API for agents.** No direct-SQL path for new agent features; this forces all new questions into BSL models and keeps lineage complete.
3. **Artifacts are immutable and addressable.** `artifact:sha256:…` URIs. Any future UI or IDE extension consumes these.
4. **The MCP surface is the public API.** External integrations land via MCP, not bespoke REST. REST remains for internal Django/UI.
5. **Temporal is pre-designed-out-of-the-way.** If long-running durable workflows arrive in Phase 5, they plug in behind `AgentRuntime` without touching WorkOrder/Artifact schemas.

---

## 15. The v2.0 merge plan (for the engineer applying this review)

One PR per section below; each is small, reviewable, independently shippable.

1. **§1 — Contracts & entry points** (2 days). Touches `pyproject.toml`,
   `src/sentinel/contracts/`, CI `registry-verify` job.
2. **§2 — Prompt & model versioning** (1 day). Touches personas,
   `llm/gateway.py`, `docs/adrs/models/pins.yml`.
3. **§3 — Eval gate** (1 day). Touches CI workflow; evals already exist.
4. **§4 — Threat model + SBOM + cosign** (3 days). One doc + CI wiring.
5. **§5 — Capacity plan + budgets** (1 day). Two files; alert rules.
6. **§6 — SLOs + runbooks + DR** (3 days). Mostly docs + one backup cronjob.
7. **§7 — KùzuDB analytical graph** (2 days). One Kedro node + one skill.
8. **§8 — `team_id` RLS everywhere** (3 days). Schema migration + middleware.
9. **§9 — Lineage tightening** (1 day). Tooling only.
10. **§10 — AgentRuntime adapter** (2 days). Refactor CrewAI use.
11. **§11 — DX** (3 days). `doctor`, `seed`, `logs`, runbook URLs.
12. **§12 — Governance** (1 day). CODEOWNERS + conventional-commits tooling.
13. **§13 — Decisions event type + dashboard** (2 days).
14. **§14 — Growth guards** (1 day). Mostly ADR text.

**Total: ~26 engineer-days.** Fits inside the Phase 1–2 transition.

---

## 16. Open questions for the human owner

Worth one meeting, not one email:

1. **LLM cost ceiling.** What dollar amount is "ok" per agent per day? Without
   a number, the budget logic is decorative.
2. **Airgap provider story.** In the sovereign-cloud path, is it Anthropic-via-
   AWS-Bedrock-EU, Mistral-on-prem, or local vLLM-only? This changes LiteLLM
   routing wholesale.
3. **Human-in-the-loop for writes.** Which WorkOrder types require a human
   approval before the Developer agent pushes? Default: all `repo.write` to
   protected branches; any commit touching `conf/` or `pixi.toml`.
4. **Prompt IP.** Are the persona prompts Apache-2.0 like the code, or a
   separate licence? The BMAD/skills compose pattern makes this muddier than
   it looks.
5. **On-call.** Who gets paged on an eval regression? On a lineage gate break?
   These are new failure modes that existing on-call rotations don't own.
6. **Retention.** Langfuse traces forever? Marquez run events forever? PG
   embeddings on every re-embed? Pick numbers; infinite is not a policy.

---

**End of review.** Applying the 14 PRs above takes Sentinel from "well-spec'd
v1.0 prototype" to "extensible, auditable, EU-public-sector-deployable v2.0
production platform." Nothing here contradicts v1.0 or v1.1; everything
extends or hardens decisions already made.
