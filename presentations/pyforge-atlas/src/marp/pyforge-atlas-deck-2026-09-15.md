---
marp: true
paginate: true
size: 16:9
title: Atlas — the map that maintains itself
style: |
  section { background:#f3f2f2; color:#201e1d; font-family:'Archivo',Arial,Helvetica,sans-serif; font-size:26px; }
  h1 { letter-spacing:-0.02em; color:#201e1d; }
  h2,h3 { letter-spacing:-0.01em; color:#201e1d; }
  strong { color:#c22a10; }
  code { background:#eae9e9; color:#c22a10; padding:0 .3em; }
  section.lead { background:#ec3013; color:#f3f2f2; }
  section.lead h1, section.lead h2, section.lead h3, section.lead strong, section.lead code { color:#f3f2f2; }
  section.lead code { background:rgba(255,255,255,.15); }
  section.dark { background:#201e1d; color:#f3f2f2; }
  section.dark h1, section.dark h2, section.dark h3, section.dark code { color:#f3f2f2; }
  section.dark strong { color:#ec3013; }
  hr { border:none; border-top:3px solid #201e1d; margin:.4em 0; }
  table { font-size:.72em; border-collapse:collapse; }
  th { background:#201e1d; color:#f3f2f2; text-align:left; }
  th,td { border:1px solid #d3d0cf; padding:6px 10px; }
---

<!-- 01 · Cover -->

ATLAS · The intelligence layer · PyForge family · `initiative-pyforge-atlas`

# the map that<br>maintains itself.

Atlas is the intelligence layer of the conda-forge packaging factory: **declarative Kedro dataflow over DuckDB and Parquet, scheduled by Dagster** — a DAG small enough, pure enough and contract-guarded enough that an **agent workforce** adds the next signal by declaring a node.

| Module | Faces | Contract |
| --- | --- | --- |
| `pyforge.atlas` · `pyforge-atlas` <span data-fact="package_version">0.1.0</span> | CLI · MCP · Vizro boards | Spec <span data-fact="spec_status">in-progress</span> · `contract.md` |

---

<!-- _class: dark -->

## Act I

# The map nobody could redraw

What a procedural orchestrator costs, and the declared dataflow Atlas is.

---

## The problem

The `conda_forge_atlas` orchestrator — still in the conda-forge-expert skill until recorded parity retires it — **ships real signal, but the cost is chronic.** Every phase hand-wires its own checkpointing, TTL and backoff; lineage is implicit; a coarse timeout can drop a phase and still score the run green.

Agents cannot safely extend a procedural monolith. **Agent-maintainability, not speed,** is why Atlas is a DAG.

---

## A declared dataflow

**Pure nodes** · **catalog-owned IO** · **host-scoped credentials** · **per-node timeouts** · **per-dataset TTLs** · DuckDB over partitioned Parquet as the one engine.

The Kedro DAG is the single source of truth; Dagster, the Boring Semantic Layer, Vizro and the MCP face are replaceable glue around it.

---

## The pipelines

| Triggered by an agent (one `run_*` MCP tool each) | Run by the CLI alone |
| --- | --- |
| `core` · `vcs_health` · `pypi_intelligence` · `vulnerability` | `artifactory_downloads` · `semantic_packages` (plain run) |
| `seed_gaps` · `universal_sbom` · `derived_artifacts` · `upstream_discovery` | `query_plane_cache` (by name) · `catalog_index` (after a build) |

**The producer owns the dataset** — no two pipelines write one artifact.

---

<!-- _class: dark -->

## Act II

# The cast

The Guild around Atlas, and who reaches Atlas through which door.

---

## The Guild

**Atlas measures; Warden judges; Mason builds; Doctor screens; Marshal runs the line.** Herald tells, Scribe remembers, Steward hosts.

Personas reach Atlas through `pyforge atlas …` and `POST /stations/atlas/mcp` only — never `pyforge.atlas` internals, never a second MCP server, never the credentialed opt-in.

---

<!-- _class: dark -->

## Act III

# Running the line

One signal's journey, one execution plane, an autonomy gradient climbed by proof, and the relay to Mason.

---

## Add the next signal without hand-wiring

**Declare** the datasets → **write** the pure node → **contract** it → **pin** its failure mode.

Inherited, zero code: TTL gating · resume · backoff · per-node budgets · run admission · lineage and tracing · an MCP trigger. Basilisk, velocity, readiness and the discovery engine all ride in this way.

---

## One execution plane

A scheduled tick, a sensor event, an MCP trigger and `pyforge atlas run --pipelines core` execute **the identical named pipeline with identical machinery**. Admission comes first: one lock per output dataset.

Offline, an unreachable endpoint **skips, keeps the last-good dataset and marks it stale** — never an empty write.

---

## The autonomy gradient

Gates are **fixtures, never credentials — and never weakened**. The loop's share rises by making the harness hold, never by demoting an attended event.

Attended: credentialed parity and sign-off, the benchmark, the daemon, CMS and Artifactory bring-ups.

---

## The relay

**Sense** trending repos → **classify** tier 1, tier 2 or skip → **ask** the `trending-candidates` task → **re-verify** current state → **screen** with Doctor's verdict → **hand off** one record to Mason.

Atlas proposes, **never authors, never auto-submits**.

---

<!-- _class: dark -->

## Act IV

# The product

One grammar, one MCP face, one plane behind both.

---

## The surface

| CLI | MCP face |
| --- | --- |
| `pyforge atlas run --pipelines <name>` | `run_<pipeline>_pipeline` for each agent-triggerable pipeline |
| `pyforge atlas ipython` · `pyforge atlas package` | `read_atlas_dataset` · `list_atlas_pipelines` · `list_atlas_datasets` |
| `pyforge atlas --version` | `query_vizro_ai` · `query_trending_candidates` · `start_run_pipeline` · `get_run` |

A meta-test keeps the faces in parity; another holds `contract.md` to the code.

---

## Which surface, when

**The BSL is the single semantic interface** — every read surface consumes it, never raw SQL.

A standing metric → a Vizro board · the rows with their age → `read_atlas_dataset` · a question in English → `query_vizro_ai` · a verdict → not Atlas: `warden scan`.

---

## The gates and the exit convention

`0` pass · `1` policy fail or indeterminate · `2` error · `130` interrupt.

`kedro-catalog-check` · `parity-diff` · `dagster-dryrun` · `bsl-metric-check` · `duckdb-singularity` · `wasm-smoke` — non-credentialed, run frozen. **The verify set grows and never shrinks.**

---

<!-- _class: dark -->

## Act V

# Who it serves, where it runs

One operator and one agent workforce, by design — air-gap ready.

---

## Enterprise and air-gap

Override points substitute a mirror without a code change; credentials attach to their own host only; extensions load from a provisioned cache. **A live fetch is a flag**, read per environment — production keeps every live source off.

Atlas provides the data; Warden uses it. Atlas imports Warden through its optional `[gate]` extra; Scribe imports Atlas's writer.

---

<!-- _class: dark -->

## Act VI

# The road ahead

Now, next and later — then the creed.

---

## Now · next · later

**Now** — every registered pipeline on one plane; the MCP face; the boards and their static exports; public sources live in dev and staging; the kill switches on the older runtime capabilities retire on their cleanup date. <span data-fact="caps_shipped">53</span> capabilities shipped, <span data-fact="stories_done_total">190/196</span> stories done.

**Next** — nothing queued. Blocked until the operator moves it: the one recorded run; a producer for the estate source; NFR citations. The attended events wait on an operator.

**Later** — the `conda_forge_atlas` orchestrator retires on signed parity; B rebuilds Atlas from its foundry seed with A as oracle; a new ecosystem arrives as a pipeline plus a module.

---

<!-- _class: lead -->

## The creed

Declare the node. Inherit the rest. Measure everything; judge nothing.

**The deliverable is a DAG an agent can extend without hand-wiring a single checkpoint.**

<!-- herald-ledger-band -->

---

## Ledger

<span data-fact="tree_commit_date">2026-12-26</span> · <span data-fact="cfe_skill_version">8.110.4</span> · <span data-fact="bmad_core_version">7.3.0</span> · <span data-fact="fleet_epics_done_total">633/718</span> · <span data-fact="fleet_stories_done_total">2341/2816</span>
