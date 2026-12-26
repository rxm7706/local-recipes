---
marp: true
paginate: false
size: 16:9
title: Atlas — Infographic
style: |
  section { background:#f3f2f2; color:#201e1d; font-family:'Archivo',Arial,Helvetica,sans-serif; font-size:22px; padding:48px 56px; }
  h1 { letter-spacing:-0.02em; color:#201e1d; margin:0 0 .2em; }
  h2,h3 { letter-spacing:-0.01em; color:#201e1d; }
  strong { color:#c22a10; }
  code { background:#eae9e9; color:#c22a10; padding:0 .3em; }
  section.lead { background:#ec3013; color:#f3f2f2; }
  section.lead h1, section.lead h2, section.lead strong, section.lead code { color:#f3f2f2; }
  table { font-size:.78em; border-collapse:collapse; width:100%; }
  th { background:#201e1d; color:#f3f2f2; text-align:left; }
  th,td { border:1px solid #d3d0cf; padding:5px 9px; }
---

ATLAS · the intelligence layer · Spec <span data-fact="spec_status">in-progress</span> · as of <span data-fact="tree_commit_date">2026-12-26</span>

# Declare the node. Inherit the rest.

Kedro dataflow over DuckDB and Parquet, scheduled by Dagster — **one plane** behind the CLI, the MCP face and the Vizro boards.

| The problem | The model | The faces | The gates |
| --- | --- | --- | --- |
| A procedural monolith makes every phase hand-wire checkpointing, TTL and backoff | Pure nodes · catalog-declared IO · per-dataset TTLs · one producer per dataset | `pyforge atlas run --pipelines` · `POST /stations/atlas/mcp` · Vizro boards | Fixture gates, never credentials · a frozen exit convention · `contract.md` held to the code |

**<span data-fact="caps_shipped">53</span>** capabilities shipped · **<span data-fact="stories_done_total">190/196</span>** stories done · Atlas measures, Warden judges, Mason builds.

---

<!-- _class: lead -->

# The road ahead

**Now** the plane, the faces and the boards run; the kill switches retire on their cleanup date. **Next** nothing queued: the one recorded run and the estate source producer are blocked until the operator moves them; the attended events wait on an operator. **Later** the `conda_forge_atlas` orchestrator retires on signed parity, and B rebuilds Atlas from its foundry seed, with A as its oracle.

<!-- herald-ledger-band -->

---

## Ledger

<span data-fact="tree_commit_date">2026-12-26</span> · <span data-fact="cfe_skill_version">8.110.4</span> · <span data-fact="bmad_core_version">7.3.0</span> · <span data-fact="fleet_epics_done_total">633/718</span> · <span data-fact="fleet_stories_done_total">2349/2824</span>
