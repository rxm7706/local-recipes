---
marp: true
paginate: true
size: 16:9
title: Mason — Executive Summary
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

MASON · The Artisan · `docs/dreams/pyforge-mason.md`
**The installable face of the packaging craft**

# We forge the blocks. We ship the structure.

### One craft. Both ecosystems. An honest state for every target.

Mason binds raw software ingredients into deterministic, reproducible, cross-platform structures — PyPI for pure-Python agility, conda-forge for compiled scientific and ML/AI stacks, treated as one craft. `pyforge mason` wraps the `conda-forge-expert` craft through one port and never forks it, and builds the PyPI half natively.

---

## Why it matters — three outcomes

**Dual-ecosystem, one motion**
One command takes a library to TestPyPI, PyPI, a conda channel and conda-forge; a queued conda-forge review is reported **pending**, never done. One lockfile serves every platform.

**Structural integrity by construction**
The craft's own gates — validate → scan → optimize → build → submit — run through Mason's recipe verbs; a wrapped tool that fails makes Mason exit 1, so a failure is never hidden.

**A forge that learns**
Every build failure becomes a recorded gotcha in the `conda-forge-expert` skill, and reaches every Mason install with no change to Mason — the craft compounds; the next recipe inherits every lesson.

---

## The numbers

| Metric | Value |
| --- | --- |
| Recipes in the local mirror | **<span data-fact="recipes_count">7872</span>** |
| MCP tools on the conda-forge server | **<span data-fact="groundtruth_mcp_tools">46</span>** |
| Highest-numbered gotcha in the craft | **G<span data-fact="groundtruth_gotcha_max">131</span>** |
| Capabilities shipped in the Spec | **<span data-fact="caps_shipped">24</span>** |

---

<!-- _class: lead -->

## The promise

Packaging a library should be a sentence, not an afternoon of YAML archaeology — and a queue should never be reported as a release.

**We forge the blocks. We bind the environment. We ship the structure.**

Mason · the packaging factory · PyForge Guild

<!-- herald-ledger-band -->

---

## Ledger

<span data-fact="tree_commit_date">2026-11-29</span> · <span data-fact="cfe_skill_version">8.106.6</span> · <span data-fact="bmad_core_version">6.12.2</span> · <span data-fact="fleet_epics_done_total">586/604</span> · <span data-fact="fleet_stories_done_total">2022/2052</span>
