---
marp: true
paginate: true
size: 16:9
title: Scribe — what the team knows, every agent knows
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
  table { font-size:.78em; border-collapse:collapse; }
  th { background:#201e1d; color:#f3f2f2; text-align:left; }
  th,td { border:1px solid #d3d0cf; padding:6px 10px; }
---

<!-- 01 · Cover -->

SCRIBE · The Chronicler · PyForge Guild · Dream: `docs/dreams/pyforge-scribe.md`

# what the team knows,<br>every agent knows.

Scribe is the **inward voice** of the factory — where Herald tells the world, Scribe tells the team. Every decision **captured** into checked-in team memory, **compiled** nightly into a knowledge graph, and **answerable from memory** with a citation. Behind the persona stands an installable CLI, `pyforge scribe`.

| Role | Motto | Grammar | Ancestor |
| --- | --- | --- | --- |
| The inward voice | "Capture the decision. Keep the graph. Answer from memory." | <span data-fact="scribe_verbs">capture, promotion-lag, recall, graph, index, catalog</span> | Sentinel |

---

<!-- _class: dark -->

## Act I

# The Chronicler

Herald speaks **outward**. Scribe speaks **inward** — to the team, and to every agent that joins it.

---

## Knowledge is lossy

The disease, as the ancestor Sentinel named it: an engineer touches **a handful of tools in the first hour**; the knowledge the team runs on is scattered across them, a dozen threads, and whoever was on call.

Every handoff drops context. **An agent without the record makes it up — hallucination is a context problem, not a model problem.**

---

## The compile loop

The cure is a loop, run for a whole team: **capture → curate → compile → answer.**

Each decision lands in the record as it happens; stale nodes are withheld, and a record a later one supersedes ends without being deleted (built into the compile; the capture flag is next); every named surface is rebuilt into one graph each night — no LLM, no network, no hand edits; and recall answers with a citation, or says plainly there is none.

---

<!-- _class: dark -->

## Act II

# The practice

What Scribe does, and the CLI that does it.

---

## What Scribe owns

**Team memory** — checked-in records under `.agents/memory/`, filed under topic hubs, with an index of hubs every session imports.

**The knowledge graph** — Sentinel's core, built: compiled nightly from the team's real tools, through one storage port.

**The surfaces every session reads** — one `AGENTS.md` for every harness, and a derived picture of the BMAD estate.

```
scribe capture --type feedback --hub pixi-envs --description "…" --text "…"
scribe graph compile --nightly
scribe recall --mode planning "why did we drop Kùzu?"
```

---

<!-- _class: dark -->

## Act III

# In the loop

Read at every start. **Rebuilt every night.**

---

## Where Scribe runs

**Every session** — root `CLAUDE.md` imports the hub index before the first prompt; a hub opens when its trigger fires; `AGENTS.md` points every other harness at it.

**Every night** — the checked-in trigger rebuilds the graph unattended on the machine that holds the surfaces; a freshness check says whether it fired.

**Every caller** — Marshal by grammar, the portal and the MCP face: one recall, one citation, identical in every worktree.

---

## Memory that stays true

The differentiator: **curation**. A memory that only accumulates becomes a landfill that misleads.

Scribe **never deletes**: the compile ends the validity of a record a later one supersedes and keeps it queryable — the capture flag that names the earlier record is next. It withholds a node whose source moved since the compile, and never answers without a citation — a wrong memory is corrected at the source, on the record.

---

<!-- _class: lead -->

## The creed

# What the team knows, every agent knows.

The record is the truth. The graph is derived from it. Scribe keeps both.

Scribe · PyForge Guild · Dream to Code

<!-- herald-ledger-band -->

---

## Ledger

<span data-fact="tree_commit_date">2026-12-26</span> · <span data-fact="cfe_skill_version">8.110.4</span> · <span data-fact="bmad_core_version">7.3.0</span> · <span data-fact="fleet_epics_done_total">633/718</span> · <span data-fact="fleet_stories_done_total">2341/2816</span>
