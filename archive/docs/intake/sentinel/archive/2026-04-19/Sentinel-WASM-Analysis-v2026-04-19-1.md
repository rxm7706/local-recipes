# Sentinel — WASM / In-Browser Analysis

> **Date:** 2026-04-19 · **Revision:** `wasm-2026-04-19-1`
> **Scope per user:** thought-experiment. Priority = zero-infra cost. Server spec remains the real product; WASM is a parallel experimental branch.
> **Baseline document:** `Sentinel-Build-Spec-v2026-04-19-1.md` + `Sentinel-License-Airgap-Audit-v2026-04-19-1.md`.
> **Basis for decisions (Apr 2026):** WebGPU GA in Chromium + Safari 18; WASI Preview 2 stable, Preview 3 (async) in tree but not shipped; `wa-sqlite` and `pglite` (PostgreSQL-in-WASM) production-tested; `transformers.js` 3.x and `web-llm` ~0.3 both ship WebGPU execution; File System Access API (OPFS) GA in Chromium + Safari 18.

---

## 0. Executive summary

The WASM branch is viable as a **local-first personal Sentinel** — zero-infra, privacy-maximal, single-laptop. It ships three of the five agents natively (QA, PO, Analyst), two in hybrid mode (Architect, Developer) with API fallback for heavy reasoning, keeps the spec's contracts intact, and reuses ~60% of the server codebase through careful isolation.

**What moves 1:1 across:** the `sentinel.contracts.*` schema types, persona markdowns + frontmatter, skill directories, spec-kit + BMAD artifacts, the `AgentRuntime` Protocol, OpenTelemetry GenAI semantic conventions, OpenLineage event *schema* (not the Marquez backend), the BSL semantic model format, most pure-Python data code.

**What gets replaced:** Postgres → `pglite` (WASM). SeaweedFS → OPFS. Dagster → in-browser scheduler (tiny). Kedro → same Kedro, compiled pipelines exported, execution via `pyodide`. `pg_duckdb` → `@duckdb/duckdb-wasm`. CrewAI/LangGraph → a trimmed TypeScript `AgentRuntime` that honors the same Protocol. Anthropic SDK direct calls → same SDK (browser-safe with user-supplied key) for hybrid mode. Jaeger / VictoriaLogs / Perses → OTel-JS + IndexedDB buffer + an in-page dashboard. Marquez → in-browser lineage store + export.

**What doesn't cross:** any scheduled, always-on workflow (nightly cron jobs, webhook receivers), private-channel ingestion that requires a long-lived OAuth token server-side (Slack), any multi-tenant RLS model, and anything that depends on a shared backend (team-wide digest delivery, shared graph). These features only exist in the server build.

**Cost of the experiment:** ~6 engineer-weeks for a working v0 on one agent (QA). ~4 months for a v1 with all five agents in hybrid mode. Code footprint in the browser: ~40 MB WASM + ~5–10 GB of local data per user at Phase-3 scale.

---

## 1. The three deployment modes (per user direction)

User's preference ordering: **fully local-first → browser-primary + optional sync → browser-as-UI-shell.** All three share one codebase; mode is a build-time flag that swaps a few adapters.

| Mode                     | Compute              | Storage              | Agents                           | Collaboration                        |
| ------------------------ | -------------------- | -------------------- | -------------------------------- | ------------------------------------ |
| **A. Fully local-first** | Browser only         | OPFS only            | Hybrid (BYO API key)             | Single-user; export-based sharing    |
| **B. Browser-primary**   | Browser + optional backend | OPFS + optional sync | All five, hybrid                 | CRDT sync (yjs) to trusted peers     |
| **C. UI shell**          | Server               | Server               | All five, server-side            | Full server spec; browser is a view  |

Default ship target: **A**, with a documented upgrade path to **B**. **C** is equivalent to the existing server spec with a browser frontend and is not discussed further here.

---

## 2. Component-by-component feasibility

Legend — ✓ ports cleanly · ≈ ports with changes (listed) · ✗ replaced (replacement listed) · ⛔ dropped in WASM build.

### 2.1 Data plane

| Component                 | Browser fate   | Notes |
| ------------------------- | -------------- | ----- |
| Kedro 1.3 pipelines       | ≈              | Pipeline *graph* and node functions port as-is via `pyodide`. `ThreadRunner` only — no `ParallelRunner`. Expect 3–5× slowdown vs native; OK for single-user data volumes (≤1 GB). |
| kedro-datasets (pandas/parquet/s3) | ≈      | `pandas_parquet` works. `s3` dataset swapped for an OPFS dataset (tiny wrapper around `File System Access API`). |
| kedro-dagster             | ⛔              | No Dagster in the browser. Replaced by the in-browser scheduler (§2.4). |
| Dagster 1.10              | ⛔              | Sensors/schedules become `setTimeout` + `BroadcastChannel` events in a Service Worker. |
| dagster-openlineage / openlineage-python | ≈   | Same event *schema*. Emitter posts to an in-browser lineage store, not Marquez. |
| pandas / polars / pyarrow | ✓              | All three ship as WASM (`pyodide` bundles them). polars has a first-class WASM build. |
| ibis-framework            | ✓              | Pure Python; backends are DuckDB-WASM and pglite. |
| boring-semantic-layer     | ✓              | Pure Python; planner runs in `pyodide`; execution via Ibis → DuckDB-WASM. |
| DuckDB (via pg_duckdb)    | ✗ → **`@duckdb/duckdb-wasm`** | First-class WASM build. Reads Parquet from OPFS. |

### 2.2 Storage

| Component     | Browser fate | Notes |
| ------------- | ------------ | ----- |
| PostgreSQL 16 | ✗ → **`pglite`** | `@electric-sql/pglite` = PG 16 compiled to WASM, runs in the page or a Worker, persists to OPFS. pgvector extension supported. Enough for ≤10M rows / ~1 GB comfortably. **Multi-hop queries via recursive CTEs work unchanged.** |
| pgvector      | ✓            | Shipped in the pglite build. |
| pg_duckdb     | ✗ → **duckdb-wasm** | pg_duckdb is a PG extension not available for pglite. Analytical queries routed to duckdb-wasm directly; it reads the same Parquet files in OPFS. |
| SeaweedFS     | ✗ → **OPFS** | OPFS is the object store. Bucket structure from §25 becomes a directory structure in OPFS (`/raw`, `/intermediate`, `/primary`, …). Versioning emulated by timestamped subdirs; quota managed via `navigator.storage.estimate()`. |
| asyncpg       | ✗ → **pglite JS client** | Thin wrapper; same SQL. |
| SQLAlchemy    | ≈            | Works via a pglite dialect (exists as `pglite-sqlalchemy`, community). Pure Python layer is unchanged. |

### 2.3 LLM plane

| Component            | Browser fate                                   | Notes |
| -------------------- | ---------------------------------------------- | ----- |
| In-house gateway     | ✓                                              | Rewrite in TypeScript; wraps the same route resolution, budget, classification, OTel tagging. ~400 LOC. |
| `anthropic` SDK      | ✓                                              | Browser-safe with user-supplied API key stored in IndexedDB (encrypted with a passphrase-derived key, see §5.3). |
| `openai` SDK         | ✓                                              | Same. |
| vLLM                 | ⛔ (in the browser)                             | vLLM is a server. For in-browser inference we use **`web-llm`** (WebGPU, Llama-3-8B / Phi-3-mini / Qwen-2.5-0.5B class models) and **`transformers.js`** (CPU + WebGPU; embeddings and classifiers). |
| Embeddings           | ✓ via **`transformers.js`** with `Xenova/bge-small-en-v1.5` or similar (~100 MB download, cached in OPFS). |
| Safety/PII classifier| ✓ via **`transformers.js`** small classifier models. |

### 2.4 Agent plane

Five agents, three fates:

| Agent     | Browser-tractable? | Default                                                             |
| --------- | ------------------ | ------------------------------------------------------------------- |
| **QA**    | ✓ fully            | Small local model (Phi-3-mini or Qwen-2.5-1.5B); deterministic checklist logic; no API needed. |
| **PO**    | ✓ fully            | Same tier as QA; acceptance checks are template-and-rules heavy. |
| **Analyst** | ≈ hybrid-default | Small local model for routine digests; falls back to API (Haiku or Sonnet) when token count > threshold. |
| **Architect** | ≈ hybrid       | API-default (Sonnet/Opus). Browser runs the lighter drift-detection classifier only. |
| **Developer** | ≈ hybrid       | API-default. Browser plays a driver role: assembling context, invoking tools, applying diffs. |

The `AgentRuntime` Protocol ports as TypeScript (no semantic change). Adapters:

- `CrewAIRuntime` → **dropped** in browser (CrewAI has no browser story).
- `LangGraphRuntime` → **`@langchain/langgraphjs`** (official JS port, MIT, BSD-ish in deps). Production-quality.
- `PydanticAIRuntime` → ≈ ported via a thin TS port (`zod` for schema validation; Pydantic has no WASM build).

Dispatcher now runs in a Shared Worker; each agent = a dedicated Worker so a runaway local model on one agent doesn't freeze the UI. Messaging = `BroadcastChannel`.

### 2.5 Web plane

| Component             | Browser fate | Notes |
| --------------------- | ------------ | ----- |
| Django 5.2            | ⛔            | No Django server in a WASM build. |
| django-lasuite        | ⛔            | OIDC done by the browser via PKCE where the source supports it (GitHub, Google). ProConnect not usable without a server. |
| Procrastinate         | ⛔            | Replaced by in-browser scheduler: `setTimeout` + Service Worker periodic sync. |
| FastAPI               | ⛔            | The browser *is* the app; no HTTP API needed. MCP surface replaced by an in-page MCP server adapter if agents need it. |
| GraphQL (strawberry)  | ≈            | Keep the schema; serve it from an in-browser resolver bound to pglite via `graphql-js`. Cost: small. |
| Impress (La Suite Docs) | ⛔          | Replaced by a pure-browser editor: **TipTap** (MIT) or **ProseMirror** over a yjs document, stored in OPFS. |
| MCP Python server     | ⛔ in-browser; ≈ via MCP TS impl. Used only for external-tool access; mostly irrelevant in local-first. |

### 2.6 Observability

| Component             | Browser fate | Notes |
| --------------------- | ------------ | ----- |
| OpenTelemetry         | ✓ **`@opentelemetry/api-js`** | Browser SDK. Exporter writes to an IndexedDB ring buffer; a UI panel renders spans. No external collector needed in Mode A. |
| OTel GenAI conventions| ✓            | Same attribute names. |
| Jaeger                | ⛔            | Replaced by in-page trace viewer. ~200 LOC for a collapsible span tree. |
| VictoriaLogs          | ⛔            | Replaced by a ring buffer in IndexedDB. |
| Perses                | ⛔            | Replaced by a minimal dashboard page (React + the same metric shape). |
| Marquez / OpenLineage | ≈            | **Event format preserved.** Sink is `/lineage.jsonl` in OPFS + an in-page lineage viewer. Export button produces a Marquez-compatible dump. |

### 2.7 Testing / Quality / Supply chain

| Component    | Browser fate | Notes |
| ------------ | ------------ | ----- |
| pytest / hypothesis | ⛔ at runtime; ✓ at build-time. Dev-loop only. |
| Inspect AI   | ≈ build-time only | Evals run in CI against the WASM build using Playwright. Not a runtime dependency in the browser. |
| ruff / mypy  | ⛔ runtime; ✓ build-time. |
| cyclonedx-py / syft / cosign | ⛔ runtime; ✓ CI. Build-time SBOM of the WASM bundle itself. |

### 2.8 BMAD + spec-kit

Both are CLIs; they never ran *in* the browser. **Ported unchanged** to the build-time flow. The artifacts they produce (personas, specs, stories) are static files served with the app.

---

## 3. What the in-browser stack actually looks like

```
┌───────────────────────────────────────────────────────────────┐
│                       Sentinel WASM — one tab                 │
│                                                               │
│  UI (React/Solid)                                             │
│    ├─ Workspace (editor: TipTap + yjs)                        │
│    ├─ Factory Floor dashboard (traces, lineage, cost)          │
│    └─ Settings (API keys, model pins, budget)                 │
│                                                               │
│  Shared Worker — dispatcher                                   │
│    ├─ Queue (work orders)                                      │
│    ├─ Budget enforcer                                          │
│    └─ Classification router                                    │
│                                                               │
│  Dedicated Workers (one per agent)                             │
│    ├─ QA     ← web-llm (Phi-3-mini / Qwen-2.5-1.5B, WebGPU)    │
│    ├─ PO     ← web-llm                                          │
│    ├─ Analyst← web-llm or Anthropic API (hybrid, thresholded)  │
│    ├─ Architect ← Anthropic API (default)                      │
│    └─ Developer ← Anthropic API (default)                      │
│                                                               │
│  Data workers                                                  │
│    ├─ pglite (PG 16 WASM)         ← authoritative graph        │
│    ├─ duckdb-wasm                  ← analytical queries        │
│    ├─ transformers.js (embeddings) ← bge-small on WebGPU/CPU   │
│    └─ pyodide                      ← Kedro node runner         │
│                                                               │
│  Storage                                                       │
│    ├─ OPFS: /raw /primary /feature /model /lineage /snapshots  │
│    ├─ IndexedDB: traces buffer, spans, encrypted secrets       │
│    └─ Service Worker cache: model weights, static assets       │
└───────────────────────────────────────────────────────────────┘
```

Single tab, single user. No server, no account, no telemetry leaves the device unless the user configures Mode B sync.

---

## 4. Inference strategy in detail

**Tiering.** Every LLM call carries a `(role, classification, token_estimate)` triple. The in-browser gateway picks:

- **Local** if `role ∈ {QA, PO}`, or `(role = Analyst ∧ token_estimate < 8k)`, or user checked "force local."
- **API** otherwise, with the provider/model from `pins.yml` (ported verbatim).
- **Fail closed** if API key unset and local model unavailable: the work order is queued with a "needs attention" flag.

**Models in the default bundle.**

| Model                          | Size on disk | Role                             |
| ------------------------------ | ------------ | -------------------------------- |
| `Xenova/bge-small-en-v1.5`     | ~130 MB      | Embeddings (via transformers.js) |
| `microsoft/Phi-3-mini-4k-instruct-q4` (web-llm) | ~2.4 GB | QA + PO default |
| `Qwen2.5-1.5B-Instruct-q4` (web-llm) | ~1.1 GB | PO default, small-Analyst fallback |
| `Xenova/pii-detection` (or similar) | ~80 MB | Safety classifier |

Models live in OPFS after first download; subsequent launches are instant. A "slim" build drops Phi-3 (~4 GB → ~1.3 GB total) for users who only want embeddings + a tiny reasoning model.

**API keys.**

- Stored in IndexedDB, encrypted at rest via WebCrypto AES-GCM using a key derived from a user passphrase (PBKDF2, 600k rounds).
- Never sent anywhere except the respective API endpoint.
- `Content-Security-Policy: connect-src https://api.anthropic.com https://api.openai.com;` pins exactly the egress paths.

**Cost accounting.** `sentinel.llm.budget` ports to TS; per-agent token buckets stored in IndexedDB. Enforcement is advisory (stops the local worker) + real (refuses API calls at cap).

---

## 5. Storage & data persistence

### 5.1 OPFS layout

```
/sentinel/
  config.json                 # non-secret config
  secrets.enc                 # encrypted API keys + tokens
  personas/                   # markdown, vendored at build time
  skills/                     # skill dirs, vendored at build time
  pglite.data/                # pglite storage
  duckdb/                     # duckdb-wasm database files
  raw/                        # ingested artifacts
    github/…  jira/…  slack/…
  intermediate/
  primary/                    # parquet
  feature/                    # parquet
  model_output/               # agent writes
  lineage/
    events.jsonl
  traces/                     # OTel span ring buffer (rotated)
  snapshots/                  # nightly PG → Parquet export
```

### 5.2 Persistence strategy (this is the "Decide for me" default)

**Default: persistent with explicit ephemeral mode.**

- Persistent data survives reload; lives in OPFS.
- Settings include an **"Ephemeral session"** toggle that disables OPFS writes and uses in-memory pglite only. Closing the tab wipes everything. This is the "temporal" mode the user asked about.
- One-click **"Wipe everything"** clears OPFS, IndexedDB, and service-worker caches.
- One-click **"Export snapshot"** produces a `.sentinel` zip: pglite dump + Parquet files + lineage events + traces + manifest. Users can email it to themselves, commit to git, or drop in Dropbox.
- One-click **"Import snapshot"** restores on a fresh device. This is the Mode A sync primitive — no server needed.

### 5.3 Encryption

- Data at rest: OPFS is origin-isolated by the browser but unencrypted on disk. Users on shared machines should set OS-level FDE. The app encrypts the secrets file with a passphrase; rest of the data stored plain (trade-off: readable by forensics, but performance is critical).
- Optional "vault mode": the whole OPFS tree encrypted with a per-session key derived from passphrase; enabled in settings. Slower reads; higher guarantee.

---

## 6. Ingestion (the hardest part)

Server-side Sentinel has a scheduler pulling from GitHub, Jira, Slack, Confluence, Google Docs, Impress. In the browser, each connector is constrained by CORS, OAuth browser-flow support, and the absence of always-on cron.

### 6.1 Feasibility by source

| Source         | Browser strategy                                                           | Works? |
| -------------- | -------------------------------------------------------------------------- | ------ |
| GitHub public  | PKCE OAuth device flow → user token; REST / GraphQL with CORS              | ✓      |
| GitHub private | Same; scopes include `repo`                                                | ✓      |
| Jira Cloud     | OAuth 2.0 3LO with PKCE; CORS allowed for `api.atlassian.com`              | ✓      |
| Slack          | Slack API is CORS-hostile for private channels from a browser; user can export their workspace (`.zip`) and drag it in | ≈ (drag-and-drop import) |
| Confluence     | REST API supports CORS with OAuth; same as Jira                            | ✓      |
| Google Docs    | Google Identity Services + Drive API; well-documented browser flow         | ✓      |
| Impress (La Suite Docs) | Not deployed in Mode A; if a server exists, its REST API                  | N/A in A |
| Local files    | **File System Access API** — drag-and-drop a folder; incremental scanning  | ✓      |
| Browser-extension | A companion extension injects scraped content into the app via `postMessage` | ✓      |

### 6.2 Scheduling

No server cron, so scheduled ingestion is a **Service Worker periodic background sync** (Chromium only, gated on engagement) + **on-tab-open resync**. This is the single biggest UX gap vs. server: your digests update when you open the app, not on Monday morning while you're asleep. Acceptable in Mode A.

---

## 7. The five agents, in the browser

Each agent is a TS module implementing the same `AgentRuntime` Protocol as the Python server. Personas are the same `.md` files with the same frontmatter (`prompt_version`, `skill_refs`, `llm_route`, `data_classification`, `budget`) read by a JS loader.

- **QA (local-first).** Pure local. Tasks: run Inspect-AI-style rule checks; score a story against its acceptance criteria; produce a checklist. Phi-3-mini is sufficient; no API key required.
- **PO (local-first).** Accept/reject based on the QA report + a set of product rules. Tiny model or pure deterministic code.
- **Analyst (local by default).** Weekly digest generation. Small model by default; falls back to Haiku API for large input windows (>8k tokens of context) if an API key is configured.
- **Architect (API-default).** Drift detection runs locally (a classifier looking at diff patterns); ADR drafting calls Sonnet via the `anthropic` SDK.
- **Developer (API-default).** Story implementation. Local Phi-3 for scaffolding + file-level edits; Sonnet/Opus via API for multi-file reasoning. Diffs applied via a browser-side `git` WASM (e.g. `isomorphic-git`) against a chosen local directory surface (File System Access).

**Dispatcher.** A Shared Worker running a small queue + priority scheduler; agents subscribe via `BroadcastChannel`. Work orders produced by BMAD flows in Mode A = user-authored in the editor UI; in Mode C = pushed from the server.

---

## 8. Observability in the browser

- **OpenTelemetry JS SDK.** Wraps every LLM call, every pipeline node, every agent task. Spans include the full GenAI attribute set (`gen_ai.request.model`, `sentinel.prompt_version`, `sentinel.work_order_id`, etc.).
- **IndexedDB ring buffer.** 10k spans, oldest evicted. Spans are shown in an in-app Tracing tab (waterfall view).
- **Export.** Button: "Export traces" → OTLP JSON that a server Tempo/Jaeger can ingest. This is how Mode A users share a trace with a teammate or a vendor.
- **Metrics.** Small Prom-style counter/histogram shim; rendered in the Factory Floor dashboard page.
- **Cost.** Computed from response usage; live counter per agent per day; same SLO-derived alerts as the server build, except they pop a toast rather than a pager alert.

---

## 9. Lineage in the browser

**Same OpenLineage events**, emitted from the same `sentinel.observability.lineage` module (ported to TS or kept in Python via pyodide). Sink = `lineage/events.jsonl` in OPFS.

- **In-app lineage viewer.** Node = dataset; edge = job. The whole view is a query against `events.jsonl`.
- **Column-level lineage** is preserved (the facets are just JSON). The `lineage-verify` gate (CI-time) runs in the WASM build via Playwright: open the app, run the pipelines, read `events.jsonl`, assert every primary dataset has a `columnLineage` facet.
- **Export.** Button: "Export to Marquez" → produces a Marquez-compatible run-event dump. A user who later deploys the server build can ingest it.

---

## 10. What a WASM build actually *can't* do

Honest list. Server-only features:

1. **Always-on scheduled workflows.** No laptop is always on. Weekly digests happen when the user opens the app.
2. **Webhook receivers.** No ingress. PR/issue triggers are only possible if a companion CLI/daemon forwards them (which re-introduces a server).
3. **Private Slack firehose.** Browser CORS + OAuth limits this to export-drag-drop, not live ingestion.
4. **Multi-tenant RLS.** Browser is single-user per origin.
5. **Team-wide graph.** Each laptop has its own. Mode B sync (yjs over a WebRTC signaling server + p2p) gives partial team graph; full team graph requires a server.
6. **Central budget enforcement.** Budgets are per-device; a team can't enforce a shared cap.
7. **Audit WORM.** OPFS is user-writable. Audit requirements that need an append-only central store fail Mode A.
8. **DR across laptops.** If the user loses the device, they lose the data unless they've exported snapshots. Point (2) of §5.2 is the *only* DR.
9. **Heavy ETL.** Anything over ~1 GB of raw data starts to hurt. Browser-quota + pyodide overhead + single-thread constraints matter.
10. **Regulated deployments.** EU public-sector use cases requiring SOC2-style audit trails and network-level attestation are out of scope; that's the server build.

These aren't weaknesses — they're the price of zero-infra.

---

## 11. Migration architecture: one codebase, two runtimes

The goal is **don't fork.** Three moves make this affordable:

### 11.1 Contract-first, language-neutral

All extension contracts (§29 of the build spec — `SourceV1`, `AgentV1`, `SkillV1`, `ToolV1`, `SemanticModelV1`, `LLMRouteV1`, `LineageEmitterV1`) are defined in **JSON Schema** (canonical), with Python Pydantic models *generated* from it, and TS Zod models also *generated* from it. Single source of truth. `registry verify` runs in both builds.

### 11.2 Personas + skills + specs are static assets

Vendored into both builds at build time. No duplication.

### 11.3 Adapter layer

Each "IO port" has two implementations:

| Port                  | Server impl                  | WASM impl                           |
| --------------------- | ---------------------------- | ----------------------------------- |
| `ObjectStore`         | SeaweedFS (S3)               | OPFS                                |
| `RelationalDB`        | Postgres 16 + pg_duckdb      | pglite + duckdb-wasm                |
| `JobScheduler`        | Dagster                      | Service-Worker scheduler            |
| `AgentRuntime`        | CrewAI/LangGraph/PydanticAI  | LangGraphJS / mini-PydanticAI port  |
| `LLMGateway`          | in-house Py router           | in-house TS router                  |
| `Telemetry`           | OTel → Jaeger/VictoriaLogs   | OTel-JS → IndexedDB + in-page UI    |
| `Lineage`             | OpenLineage → Marquez        | OpenLineage → OPFS jsonl + viewer   |
| `KnowledgeSurface`    | Impress                      | TipTap + yjs + OPFS                 |
| `Auth`                | django-lasuite (OIDC)        | Local-only, or PKCE per-source      |
| `Ingestion`           | Server connectors            | PKCE + drag-drop + extension        |

**No contract changes between server and WASM.** Only adapters differ.

### 11.4 Repo layout extension

```
sentinel/
├── contracts/schema/*.json       # JSON Schema (canonical)
├── src/sentinel/                 # Python server
├── web/                          # TS WASM build
│   ├── package.json              # npm / pnpm lockfile
│   ├── src/
│   │   ├── contracts/            # generated TS types (Zod)
│   │   ├── llm/gateway.ts
│   │   ├── agents/runtime/*
│   │   ├── ports/opfs.ts
│   │   ├── ports/pglite.ts
│   │   ├── ports/duckdb-wasm.ts
│   │   ├── ports/scheduler.ts
│   │   ├── ports/otel-ring.ts
│   │   └── ui/*                  # React/Solid
│   └── vite.config.ts
└── ...
```

The two builds share: contracts, personas, skills, specs, ADRs, reading list, OpenLineage event shapes, GenAI attribute names, model pins.

---

## 12. Licensing & supply chain (WASM-specific delta)

All TS/WASM additions must also pass the Apache-2.0/MIT/BSD bar from the audit.

| Addition                             | License              | Note |
| ------------------------------------ | -------------------- | ---- |
| `@electric-sql/pglite`               | Apache-2.0           | ✓    |
| `@duckdb/duckdb-wasm`                | MIT                  | ✓    |
| `web-llm` (`@mlc-ai/web-llm`)        | Apache-2.0           | ✓    |
| `@huggingface/transformers.js`       | Apache-2.0           | ✓    |
| `@langchain/langgraphjs`             | MIT                  | ✓    |
| `yjs`                                | MIT                  | ✓    |
| `@tiptap/core` + core extensions     | MIT                  | ✓    |
| `isomorphic-git`                     | MIT                  | ✓    |
| `@opentelemetry/api-js`              | Apache-2.0           | ✓    |
| `zod`                                | MIT                  | ✓    |
| `pyodide`                            | MPL-2.0              | ⚠ MPL is file-level copyleft; runtime redistribution is fine; flagged here because it's the only non-Apache/MIT/BSD dep. Acceptable. |

Model weights: bundle only models whose licenses permit redistribution. Llama-family licensed as "Llama community license" — free for ≤700M MAU, acceptable. Phi-3 under MIT. Qwen-2.5 under Apache-2.0. bge under MIT. All bundleable.

---

## 13. What changes in the current build spec

Mechanical deltas to `Sentinel-Build-Spec-vlatest.md`:

1. **§4 ADRs:** add **ADR-037** "WASM/in-browser parallel deployment (experimental)." Status: proposed. References this document.
2. **§11 Architecture:** add a sidebar "Alternate topology: browser-primary (Mode A)" summarizing §3 of this doc.
3. **§14 Runtime topology:** add a second diagram labeled "Mode A — single tab."
4. **§29 Contracts:** promote the schema-source to **JSON Schema**; Python + TS are generated. Recorded in ADR-030 amendment.
5. **§29 Registry CLI:** `registry verify` gains a `--target=wasm|server|both` flag.
6. **§34 CI/CD:** add a `wasm-build.yml` workflow (Vite build + Playwright e2e + SBOM of the npm tree).
7. **§35 Rollout:** new Phase W (parallel, opt-in) — "Mode A experimental." Exit criteria: QA+PO agents running in-browser, `pglite` authoritative, OpenLineage events captured, export/import of snapshot round-trips cleanly.
8. **§B Open Questions:** add four WASM-specific items (model bundle size ceiling; iOS Safari parity; Firefox WebGPU ETA; OPFS quota UX on quota-exceeded).
9. **§C Pins:** add a WASM pins table (`pglite`, `duckdb-wasm`, `web-llm`, `transformers.js`, `langgraphjs`, `yjs`, `tiptap`, `pyodide`).
10. **§E Changelog:** append "added WASM experimental branch (ADR-037)."

No existing ADR is invalidated. Everything in the server spec stands; WASM adds.

---

## 14. Recommended PoC scope

If you ever want to validate this beyond paper:

### v0 — one weekend

- Next.js or Vite app, empty shell.
- `pglite` + OPFS wired up.
- The **QA agent only**, running Phi-3-mini via web-llm, scoring a hand-authored story against a checklist.
- OTel-JS logging to an in-page trace viewer.
- One exported `.sentinel` snapshot that round-trips.

Success = a believable demo that privacy-maximalists could pick up tomorrow.

### v1 — four months

- Five-agent dispatcher + workers.
- pglite as authoritative, duckdb-wasm for analytics, Parquet in OPFS.
- All of: PKCE ingestion for GitHub + Google Docs; drag-drop for Slack export; extension for generic pages.
- OpenLineage events to OPFS with in-page viewer and Marquez export.
- LangGraphJS for the Developer and Architect agents; local-LLM for QA, PO, Analyst.
- Encrypted secrets vault; ephemeral session toggle; export/import.

Success = a self-contained local Sentinel that a single motivated engineer could use for real work for a week without logging into anything.

---

## 15. Recommendation

Ship the server spec as planned; treat WASM as a parallel experimental branch with a ring-fenced adapter model (§11). Do the v0 PoC only if/when there's a concrete audience for a zero-infra build (EU privacy-maximalist pilot; a public-sector desk that can't deploy a server; a personal-use tier). The contracts-and-adapters work needed to *permit* the WASM build is cheap and load-bearing even if the WASM build is never shipped — it makes the server build itself more testable and portable.

**Net gain if shipped:** truly zero-infra deployment, data-never-leaves-device privacy, instant-on UX (no accounts), offline capability, sub-weekend time-to-first-use.
**Net cost:** ~6 engineer-weeks for v0, ~4 months for v1; ongoing divergence budget ~10% of core-team velocity; ten server-only features (§10) will never port.
