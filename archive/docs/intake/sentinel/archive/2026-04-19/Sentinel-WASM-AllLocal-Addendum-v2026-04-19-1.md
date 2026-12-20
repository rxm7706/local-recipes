# Sentinel — WASM All-Local Addendum

> **Date:** 2026-04-19 · **Revision:** `wasm-all-local-2026-04-19-1`
> **Companion to:** `Sentinel-WASM-Analysis-v2026-04-19-1.md`.
> **Purpose:** take the WASM analysis from "hybrid-by-default, API-fallback for heavy agents" to **every worker runs on web-llm**, and the entire app runs **airgapped** (no outbound network after first install).
> **Net effect on the stack:** eliminates the `anthropic`/`openai` browser SDKs and the encrypted-key vault for the default path; swaps model tiering for a single local-first router; reshapes Rollout Phase W; promotes four open questions to closed decisions.

---

## 0. Executive summary

An all-local WASM Sentinel is feasible today with three caveats you must accept:

1. **Model quality tier.** Architect and Developer work that previously defaulted to Sonnet/Opus now runs on a 7B–14B-class model (Phi-3-medium, Qwen2.5-14B-instruct, Llama-3.1-8B). Output is meaningfully weaker on multi-file reasoning, long-horizon planning, and novel-abstraction drafting. Acceptable for many workloads; non-negotiable for others. **Mitigation:** longer plans, more QA turns, smaller-step BMAD stories, and a "draft-then-refine" loop where the same local model makes several passes.
2. **Device floor.** "Usable" means a laptop with WebGPU + **≥16 GB unified RAM and ≥8 GB of VRAM headroom** (Apple Silicon M-series, discrete RTX ≥3060, or equivalent iGPU with generous system RAM). Chromebooks and 8 GB machines run the slim build only (QA + PO + Analyst-small).
3. **Install model.** Airgap = one-time bootstrap on a connected device producing a signed offline bundle (app + weights + docs), then sneakernet/USB to the airgapped host. No ongoing connectivity, no phone-home, no model download on first launch in the secure zone.

With those accepted, the build becomes a genuinely self-contained personal Sentinel: five agents, five roles, one laptop, no network.

---

## 1. Revised agent tiers — all local

| Agent        | Default model                                                   | RAM/VRAM (quant q4) | Notes                                                                                 |
| ------------ | --------------------------------------------------------------- | ------------------- | ------------------------------------------------------------------------------------- |
| **QA**       | `Qwen2.5-1.5B-Instruct` or `Phi-3-mini-4k`                       | ~1–2 GB             | Checklist scoring + rule checks; tiny model ample.                                    |
| **PO**       | `Qwen2.5-1.5B-Instruct`                                          | ~1 GB               | Deterministic accept/reject + template formatting.                                     |
| **Analyst**  | `Phi-3-medium-4k-instruct` (14B) or `Qwen2.5-7B-Instruct`        | ~6–9 GB             | Weekly digests, summaries, trend notes. 7B–14B is comfortable here.                    |
| **Architect**| `Qwen2.5-14B-Instruct` (preferred) or `Llama-3.1-8B-Instruct`    | ~8–10 GB            | Drift detection + ADR drafting. Needs the largest local model the device can hold.     |
| **Developer**| `Qwen2.5-Coder-7B-Instruct` (preferred) or `DeepSeek-Coder-V2-Lite` | ~5–7 GB          | Code-tuned model beats the general-purpose 14B for diff-level edits.                   |

All models ship as web-llm / MLC prebuilt bundles (WebGPU kernels + q4f16 weights). Same bundle format, different sizes; the runtime loads per-agent.

### 1.1 Memory strategy on one device

Running all five agents at once on a consumer laptop is a non-starter (~20 GB of weights). Approaches, in order of preference:

- **Single-slot model serving (default).** One model loaded at a time; agents time-slice on a FIFO queue. Model swaps take 5–30 s depending on disk speed. Pipeline stays responsive because each BMAD step is sequential by design (Analyst → Architect → Developer → QA → PO).
- **Two-slot serving (opt-in).** On 32 GB / 12 GB-VRAM machines, keep the Developer and the Architect model in memory; swap only for small agents.
- **Ensemble "mega-worker" (future).** One mid-size model (e.g. Qwen2.5-14B) plays every role via role-prompting. Lower fidelity, higher throughput. A CLI toggle in settings.

### 1.2 Swap mechanics

`web-llm` supports `CreateMLCEngine(modelId, { initProgressCallback, ...})` and `reload(modelId)` for in-place swaps. Compiled kernels are cached in OPFS; weights are memory-mapped. The dispatcher (§3 below) serializes reloads and keeps a warm-cache ledger so a just-used model isn't evicted if the next work order is about to need it again.

---

## 2. Airgap operating model

### 2.1 Bootstrap bundle

A CI job on a connected build host produces `sentinel-wasm-airgap-YYYY-MM-DD.tar.zst` containing:

```
sentinel-wasm-airgap/
├── app/                         # static site (index.html + JS + WASM + CSS)
│   ├── assets/
│   │   ├── pyodide/…            # full pyodide runtime + wheels we need
│   │   ├── duckdb-wasm/…
│   │   ├── pglite/…
│   │   └── web-llm/…
│   └── sw.js                    # service worker with asset manifest + hashes
├── models/                      # all MLC/web-llm model bundles
│   ├── Qwen2.5-1.5B-Instruct-q4f16/
│   ├── Qwen2.5-7B-Instruct-q4f16/
│   ├── Qwen2.5-14B-Instruct-q4f16/
│   ├── Qwen2.5-Coder-7B-Instruct-q4f16/
│   ├── Phi-3-medium-4k-instruct-q4f16/
│   ├── Phi-3-mini-4k-instruct-q4f16/
│   ├── bge-small-en-v1.5/       # transformers.js
│   └── pii-detection-small/
├── content/                     # vendored personas, skills, specs, ADRs
├── manifest.json                # {sha256 per file, signatures}
├── bundle.sig                   # cosign signature over manifest.json
├── cosign.pub                   # public key for the release tag
├── INSTALL.md
└── CHANGELOG.md
```

Typical sizes:

| Bundle flavor | App | Models | Content | Total |
| ------------- | --- | ------ | ------- | ----- |
| **Slim** (QA, PO, Analyst-small)      | ~50 MB | ~3 GB  | ~10 MB | **~3 GB** |
| **Standard** (all agents, 7B tier)    | ~50 MB | ~14 GB | ~10 MB | **~14 GB** |
| **Heavy** (adds 14B + coder-7B, 32B optional) | ~50 MB | ~25 GB | ~10 MB | **~25 GB** |

### 2.2 Install path on an airgapped host

1. Mount USB → copy to local disk.
2. Verify signature: a one-page verifier HTML (bundled in the USB) runs `cosign verify-blob` compiled to WASM against `bundle.sig` + `cosign.pub`. Refuses to proceed on mismatch.
3. Serve `app/` over `http://localhost:8787/` using any local static server. Browser navigates there.
4. On first load, the service worker (`sw.js`) reads `manifest.json` and precaches every asset and model into a dedicated Cache Storage namespace keyed by bundle SHA. Progress shown. **After this step the browser can be offline forever.**
5. OPFS initialized; pglite file created; user-supplied ingestion material drag-dropped in.

### 2.3 Airgap hard guarantees

- **Content Security Policy (default-airgap build):** `default-src 'self'; connect-src 'self'; script-src 'self' 'wasm-unsafe-eval'; object-src 'none'; base-uri 'self'; frame-ancestors 'none';` No external origins. No inline scripts. No remote WASM.
- **No Service Worker network fetches after install.** `sw.js` checks `self.registration.active` and the cache-keyed manifest; any fetch not satisfied by cache throws (`cache-only` strategy).
- **Feature flags at build time:**
  - `SENTINEL_AIRGAP=1` disables the Anthropic/OpenAI SDK imports (removed from bundle entirely by Vite rollup).
  - `SENTINEL_CSP_STRICT=1` enables the lock-down CSP above.
  - `SENTINEL_AUTO_UPDATE=0` refuses any `sw.register({ updateViaCache: 'none' })` re-check.
- **Update path:** new sneakernet bundle. Service worker unregisters old caches when a new manifest SHA is activated.

### 2.4 What this rules out

- No PKCE OAuth ingestion. Ingestion = drag-and-drop (files, folders, JSON exports, `.zip` archives), and/or a companion native CLI on the airgapped host producing local files in a watched directory.
- No live GitHub/Jira/Slack. Exports and snapshots only.
- No model upgrades without a sneakernet refresh.
- No cost telemetry; budgets are compute-time / token-count only.

---

## 3. Stack update — revised topology

```
┌────────────────────────────────────────────────────────────────┐
│                   Sentinel WASM (all-local)                    │
│                                                                │
│ UI (React / Solid, static site served by local SW)             │
│   Workspace · Factory Floor · Agents · Traces · Lineage        │
│                                                                │
│ Dispatcher (Shared Worker)                                     │
│   - Work-order queue (priority, classification)                │
│   - Model-slot scheduler (single-slot or two-slot)              │
│   - Budget accountant (tokens, wall-time, VRAM)                 │
│   - Warm-cache ledger                                           │
│                                                                │
│ Agent Workers (Dedicated Workers, one per persona)             │
│   QA  · PO · Analyst · Architect · Developer                   │
│     ↓ all talk to a single AgentRuntime                        │
│                                                                │
│ Local Inference Worker (Dedicated Worker, WebGPU)              │
│   web-llm / MLCEngine                                          │
│     - Phi-3-mini / Qwen2.5-1.5B                                │
│     - Phi-3-medium / Qwen2.5-7B                                │
│     - Qwen2.5-14B                                              │
│     - Qwen2.5-Coder-7B                                         │
│   transformers.js embeddings + classifiers (bge-small, pii)     │
│                                                                │
│ Data Workers                                                   │
│   pglite (PG16 WASM) · duckdb-wasm · pyodide (Kedro nodes)     │
│                                                                │
│ Storage                                                        │
│   OPFS: app data, Parquet, lineage events, pglite backing      │
│   IndexedDB: OTel span buffer, settings, cached model manifests │
│   Cache Storage (SW): app assets, model weights, kernels        │
└────────────────────────────────────────────────────────────────┘
```

Changes from the hybrid WASM analysis:

- **Removed:** `anthropic` + `openai` browser SDKs, encrypted-key vault, CSP `connect-src https://api.anthropic.com …`.
- **Removed:** the "API-default" tier for Architect and Developer.
- **Added:** `Local Inference Worker` as a first-class component with explicit slot scheduling.
- **Added:** model-swap protocol (request → evict-if-needed → load → respond).
- **Renamed:** `LLMGateway` is now `LocalLLMRouter` in the airgap build; chooses a model bundle by `(role, classification, context_length)`.

---

## 4. Router logic (all-local)

```ts
type Route = { modelId: string; maxCtx: number; quant: "q4f16" | "q8f16" };

const ROUTES: Record<Role, Route[]> = {
  qa:        [{ modelId: "Qwen2.5-1.5B-Instruct-q4f16",         maxCtx:  4096, quant: "q4f16" }],
  po:        [{ modelId: "Qwen2.5-1.5B-Instruct-q4f16",         maxCtx:  4096, quant: "q4f16" }],
  analyst:   [
               { modelId: "Phi-3-medium-4k-instruct-q4f16",     maxCtx:  4096, quant: "q4f16" },
               { modelId: "Qwen2.5-7B-Instruct-q4f16",          maxCtx:  8192, quant: "q4f16" },
             ],
  architect: [
               { modelId: "Qwen2.5-14B-Instruct-q4f16",         maxCtx:  8192, quant: "q4f16" },
               { modelId: "Llama-3.1-8B-Instruct-q4f16",        maxCtx:  8192, quant: "q4f16" },
             ],
  developer: [
               { modelId: "Qwen2.5-Coder-7B-Instruct-q4f16",    maxCtx: 16384, quant: "q4f16" },
               { modelId: "DeepSeek-Coder-V2-Lite-q4f16",       maxCtx: 16384, quant: "q4f16" },
             ],
};

// Router picks the *first* route whose modelId is resident in OPFS cache.
// If none, it picks the first route the device supports and schedules a swap.
```

- **Context overflow:** if the request exceeds `maxCtx`, the router triggers the **summarize-and-recall** pipeline — stashes older turns into a pgvector memory (pglite + embeddings), includes retrieval results in the next prompt. This is how you get "long-context-feel" on a 4k–16k local model.
- **Deterministic replay (§30 of the main spec):** model pin = `{modelId, bundleSha256}` instead of `vendor@snapshot`. Stamped on every Langfuse-equivalent trace. Replay on a different airgapped host requires the same bundle SHA; CI enforces.
- **No fallback to API.** In airgap builds the router has no API routes. A work order that needs more than the local model can deliver surfaces in the Factory Floor as `needs-review: local-model-limit` and becomes a human-in-the-loop task.

---

## 5. Ingestion — airgap-only paths

| Source                     | Path in all-local build                                                           |
| -------------------------- | --------------------------------------------------------------------------------- |
| **GitHub repo snapshot**   | `git bundle create repo.bundle --all` on connected host → USB → drag-drop. `isomorphic-git` reads bundles offline. |
| **Jira / Confluence export** | Admin CSV/JSON export → drag-drop folder.                                         |
| **Slack export**           | Workspace `.zip` export → drag-drop.                                              |
| **Google Docs / Drive**    | Takeout `.zip` → drag-drop.                                                       |
| **Impress**                | If the org runs an on-prem Impress, export documents as Markdown to a watched folder. |
| **Local code + docs**      | File System Access API, persistent directory handle.                              |
| **Email archives**         | `.mbox` / `.eml` drag-drop.                                                        |

A tiny TypeScript **ingest watcher** (~200 LOC) polls the chosen directories via `FileSystemDirectoryHandle.values()` every 30 s while the app is open; new files enter the raw zone and fire the same OpenLineage events as server-side ingestion.

---

## 6. Observability (unchanged in spirit, tighter in airgap)

- **OTel JS** writes to IndexedDB ring buffer (same as hybrid WASM).
- **Lineage** writes JSONL to OPFS (same).
- **Export** remains the pressure-release valve: a user can copy `lineage/events.jsonl` + `traces.ndjson` + a settings diff to USB; engineering can ingest to a connected Marquez/Jaeger later if the airgap zone permits offline forensic review.
- **No outbound exporters loaded in the airgap build.** The OTLP HTTP exporter is removed by the bundler under `SENTINEL_AIRGAP=1`; only the in-memory + IndexedDB exporters ship.

---

## 7. Licensing delta (all-local, airgap)

In addition to the WASM analysis §12 set:

| Model                               | License                         | Airgap redistribution |
| ----------------------------------- | ------------------------------- | --------------------- |
| Qwen2.5-1.5B / 7B / 14B / Coder-7B  | Apache-2.0                      | ✓                     |
| Phi-3-mini / Phi-3-medium           | MIT                             | ✓                     |
| Llama-3.1-8B                        | Llama 3.1 Community License     | ✓ below 700M MAU; attach license to bundle |
| DeepSeek-Coder-V2-Lite              | DeepSeek license (permissive)   | ✓ with notice          |
| bge-small-en-v1.5                   | MIT                             | ✓                     |

Every bundle ships a `LICENSES/` directory with the full text and a `NOTICE` file. The build pipeline refuses to ship a model without both.

---

## 8. Stack diff — files and dependencies

### 8.1 Added to `web/package.json`

```jsonc
{
  "dependencies": {
    "@mlc-ai/web-llm": "^0.3.0",
    "@huggingface/transformers": "^3.0.0",
    "@electric-sql/pglite": "^0.2.0",
    "@duckdb/duckdb-wasm": "^1.29.0",
    "@langchain/langgraph": "^0.2.0",
    "isomorphic-git": "^1.27.0",
    "yjs": "^13.6.0",
    "@tiptap/core": "^2.5.0",
    "@opentelemetry/api": "^1.9.0",
    "@opentelemetry/sdk-trace-web": "^1.26.0",
    "zod": "^3.23.0",
    "comlink": "^4.4.0"
  },
  "devDependencies": {
    "@playwright/test": "^1.47.0",
    "vite": "^5.4.0",
    "@vitejs/plugin-react": "^4.3.0",
    "workbox-build": "^7.1.0",
    "cyclonedx-npm": "^1.19.0"
  }
}
```

### 8.2 Removed from airgap build

- `@anthropic-ai/sdk` — not imported under `SENTINEL_AIRGAP=1`.
- `openai` — same.
- Any OTLP HTTP exporter.
- Any fetch() of model weights at runtime (web-llm init config points at `/models/...` inside the bundle).

### 8.3 New top-level feature flags (Vite `define`)

```ts
// web/vite.config.ts
define: {
  __SENTINEL_AIRGAP__:      JSON.stringify(process.env.SENTINEL_AIRGAP === "1"),
  __SENTINEL_CSP_STRICT__:  JSON.stringify(process.env.SENTINEL_CSP_STRICT === "1"),
  __SENTINEL_BUNDLE_FLAVOR__: JSON.stringify(process.env.SENTINEL_BUNDLE_FLAVOR ?? "standard"),
}
```

Rollup tree-shakes the cloud SDK imports when `__SENTINEL_AIRGAP__` is true.

### 8.4 New CI jobs

- `wasm-airgap-build.yml` → produces slim/standard/heavy bundles, signs with cosign, publishes `.tar.zst` + detached `.sig` + `cosign.pub`.
- `wasm-airgap-verify.yml` → spins a container with no network, mounts the bundle, runs Playwright against the local server, verifies airgap invariants (no unexpected fetches, CSP enforced, model swap works).
- `wasm-eval-local.yml` → Inspect-AI-style eval suite running fully in-browser (via Playwright) against each local model tier.

---

## 9. Rollout — revised Phase W

Replace Phase W in `Sentinel-Build-Spec-vlatest.md` §35 with:

### Phase W.0 — Local kernel (2 weeks)

- Static site shell; service worker with cache-only strategy; signed manifest.
- `web-llm` worker; one model (Qwen2.5-1.5B) loaded; round-trip prompt works offline.
- `pglite` + OPFS wiring.
- Success: open `index.html` on an airgapped machine; chat with QA agent; persist a note; survive reload.

### Phase W.1 — Five agents, single-slot (6 weeks)

- Dispatcher + agent workers + model-swap scheduler.
- All five personas loaded (same frontmatter as server spec).
- Router picks model per role; swap protocol implemented.
- Drag-and-drop ingestion (GitHub bundle, Slack export).
- OpenLineage JSONL sink + in-page viewer.
- Success: run a full BMAD story end-to-end offline on a 16 GB M-series MacBook.

### Phase W.2 — Airgap-signed bundle (3 weeks)

- cosign-signed `.tar.zst` per flavor; verifier HTML.
- Ingest watcher for directory handles.
- Export-snapshot / import-snapshot round-trips cleanly.
- Lineage completeness gate (Playwright) required for release.
- Success: CISO-auditable install runbook produces a working install on a network-isolated host.

### Phase W.3 — Heavy bundle + two-slot scheduler (4 weeks)

- Qwen2.5-14B + Coder-7B in the default standard bundle.
- Two-slot scheduler on devices that can afford it.
- Ensemble "mega-worker" mode toggle.
- Eval suite against local models; publish per-agent score floor for each model tier.
- Success: the Developer + Architect pair solves a real story (one of ours) on a 32 GB / 12 GB-VRAM laptop with no API.

Post-Phase-W the branch remains opt-in; server build continues as primary.

---

## 10. Closed open questions (previously open in the WASM analysis)

- **Airgap provider?** → **Local web-llm / MLC only.** No Bedrock, no Mistral-on-prem. This document's whole point.
- **Model bundle ceiling?** → **~25 GB** for the Heavy flavor; Standard stays ≤ 14 GB; Slim ≤ 3 GB. Anything larger ships as a separate `xl` flavor.
- **iOS Safari parity?** → **Not supported in airgap build.** WebGPU on iOS is still maturing on large models; memory pressure + 16-bit-only kernels break 7B+ tiers on most devices. Documented as a known limitation.
- **Firefox WebGPU?** → **Supported when the user has enabled `dom.webgpu.enabled`.** Tested in CI via Playwright-Firefox. Chromium recommended.

Opens added by the all-local path:

1. **Storage quota UX** when the user exhausts OPFS on a bundle refresh. Default: refuse install until they acknowledge a wipe.
2. **Model pin rotation cadence.** How often we cut a new bundle with newer Qwen/Phi versions. Proposed: every 3 months for Standard; pinned-until-replaced for airgap deployments that have an approval process.
3. **Trust root for cosign key rotation** on long-lived airgap installs. Proposed: multi-year rotation with an overlap window, documented in the next ADR.
4. **Who signs off on model eligibility** (license, weights provenance, pentest) for an airgap release. Proposed: Security + PM joint sign-off, recorded in the release PR.

---

## 11. Concrete deltas to the main build spec

Mechanical edits to `Sentinel-Build-Spec-vlatest.md`:

1. **§4 ADRs:** add **ADR-038 "All-local airgap WASM build (web-llm everywhere)."** Status: proposed. References this addendum.
2. **§4 ADRs:** amend **ADR-037** (from the prior WASM analysis) to note that the hybrid/API-fallback path is a variant; airgap is the strict superset.
3. **§11 Architecture:** add "Mode A-airgap" under the alternate-topology sidebar.
4. **§14 Runtime topology:** replace the browser diagram with the one in §3 of this document.
5. **§23 LLM gateway:** specify that under `SENTINEL_AIRGAP=1`, the gateway is replaced by `LocalLLMRouter` and all cloud SDK routes are tree-shaken.
6. **§29 Registry CLI:** `registry verify` gains `--airgap` which additionally verifies no route references a cloud vendor.
7. **§30 Prompt & model versioning:** extend `pins.yml` to allow `{modelId, bundleSha256}` entries for local models; replay resolves against OPFS bundle cache.
8. **§32 Threat model:** add "airgap integrity" row — cosign-verified bundle, cache-only SW, CSP lockdown, no outbound SDKs.
9. **§34 CI/CD:** add `wasm-airgap-build.yml`, `wasm-airgap-verify.yml`, `wasm-eval-local.yml`.
10. **§35 Rollout:** replace Phase W with W.0–W.3 from §9 above.
11. **§B Open Questions:** replace the four WASM-specific items with the four new ones from §10.
12. **§C Pins:** add an "all-local" column listing bundled local models and their exact `bundleSha256` entries (populated per release).
13. **§E Changelog:** append "added all-local airgap WASM build (ADR-038); amended ADR-037."

None of the existing server ADRs change; the amendment to ADR-037 is additive.

---

## 12. Honest limits you should budget for

- **Architect/Developer quality gap vs. Sonnet/Opus.** Expect 60–80% of server-build quality on novel design work with Qwen2.5-14B. Near-parity on mechanical refactors and localized edits with Coder-7B. **Mitigation:** more BMAD turns; stricter QA gate; human review mandatory for anything touching the spec-kit constitution.
- **Cold-start UX on first launch.** 14 GB of model precache on first run is a long wait. Install guide should frame it explicitly ("plan for 20 min on a 7.2k RPM USB drive; 2 min on NVMe").
- **Eval drift across model versions.** When you refresh bundles you will see score swings on the eval suite. Pin a floor per role and refuse to ship a bundle that drops below; record the floor in ADR-038.
- **No multi-device state sync in strict airgap.** Export/import snapshots are the only sync. Document it; it's a feature for this audience.
- **No live external ingestion.** Everything is batch via USB/share-folder. If that's unacceptable, this audience wants the server build, not this.

---

## 13. Recommendation

Ship the hybrid WASM build (the prior analysis) for privacy-maximalist individual users; ship this **all-local airgap build** as a separate flavor aimed at regulated / isolated / security-sensitive environments. They share the same codebase with a single Vite flag (`SENTINEL_AIRGAP`); marginal maintenance cost is low; marginal surface area addressed is high.

If you only do one of the two: **this one.** The hybrid build's biggest weakness (per-user API keys, egress to cloud providers) makes it awkward for exactly the audience who'd most value a WASM build. All-local eliminates that awkwardness while preserving most of the server spec's intellectual work.
