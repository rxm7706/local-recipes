---
marp: true
paginate: true
size: 16:9
title: Atlas — Executive Summary
style: |
  section { background:#f3f2f2; color:#201e1d; font-family:'Archivo',Arial,Helvetica,sans-serif; font-size:26px; }
  h1 { letter-spacing:-0.02em; color:#201e1d; }
  h2,h3 { letter-spacing:-0.01em; color:#201e1d; }
  strong { color:#c22a10; }
  code { background:#eae9e9; color:#c22a10; padding:0 .3em; }
  section.lead { background:#ec3013; color:#f3f2f2; }
  section.lead h1, section.lead h2, section.lead h3, section.lead strong, section.lead code { color:#f3f2f2; }
  section.lead code { background:rgba(255,255,255,.15); }
  hr { border:none; border-top:3px solid #201e1d; margin:.4em 0; }
  table { font-size:.8em; border-collapse:collapse; }
  th { background:#201e1d; color:#f3f2f2; text-align:left; }
  th,td { border:1px solid #d3d0cf; padding:6px 10px; }
---

<!-- _class: lead -->

ATLAS · The intelligence layer · BMAD project `pyforge-atlas`
**The data the whole factory reads**

# A map maintained by agents.

### Declare the node. Inherit the rest.

Atlas is the intelligence layer of the AI-assisted conda-forge packaging factory: declarative Kedro dataflow over DuckDB and Parquet, scheduled by Dagster. Pure nodes, catalog-declared IO and one execution plane mean an agent adds the next signal by declaring a node — and the same plane answers the CLI, the MCP face and the Vizro boards.

---

## Why it matters — three outcomes

**Agents extend it without hand-wiring**
Declare the dataset, write the pure node, contract it — checkpointing, IO, timeouts, lineage and an MCP trigger are inherited. Every new signal rides in this way.

**The gates hold**
A frozen exit convention, fixture gates as each capability's first deliverable, and a public contract (`contract.md`) the code is held to. Credentialed runs stay attended.

**The read surface is declared once**
One semantic layer feeds every consumer — Vizro boards and their static exports, Vizro-AI, the MCP face, the A2A channel. Atlas proposes packaging candidates to Mason as records, never recipes.

---

## Where it stands

| Measure | Value |
| --- | --- |
| Capabilities shipped | **<span data-fact="caps_shipped">53</span>** of <span data-fact="spec_capabilities">ATLAS-CAP-1..73</span> (<span data-fact="caps_ready">2</span> ready, <span data-fact="caps_retired">18</span> retired) |
| Stories done | **<span data-fact="stories_done_total">177/183</span>** (<span data-fact="epics_done_total">52/57</span> epics) |
| Package | `pyforge-atlas` <span data-fact="package_version">0.1.0</span> |
| Run it | `pyforge atlas run --pipelines core` · `POST /stations/atlas/mcp` |

---

<!-- _class: lead -->

## The promise

The deliverable is not speed — it is a DAG an autonomous agent can extend without hand-wiring a single checkpoint.

**Declare the node. Inherit the machinery.**

Atlas · PyForge family · Dream to Code

<!-- herald-ledger-band -->

---

## Ledger

<span data-fact="tree_commit_date">2026-12-19</span> · <span data-fact="cfe_skill_version">8.110.4</span> · <span data-fact="bmad_core_version">7.2.1</span> · <span data-fact="fleet_epics_done_total">623/655</span> · <span data-fact="fleet_stories_done_total">2233/2298</span>
