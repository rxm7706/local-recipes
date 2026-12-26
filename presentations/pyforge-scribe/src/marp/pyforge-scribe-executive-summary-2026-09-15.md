---
marp: true
paginate: true
size: 16:9
title: Scribe — Executive Summary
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

SCRIBE · The Chronicler · `docs/dreams/pyforge-scribe.md`
**The inward voice — team knowledge, kept true**

# What the team knows, every agent knows.

### Hallucination is a context problem, not a model problem.

Scribe owns the team's memory: every decision captured as it is made into checked-in records under topic hubs, compiled nightly into a knowledge graph from the tools the team already uses, and recalled with a citation you can open — or an explicit "no grounded answer found". Where Herald tells the world, Scribe tells the team. `pyforge scribe` is air-gapped by construction.

---

## Why it matters — three outcomes

**Decisions at the source**
One command files a rule into team memory, committed with the code; an index of topic hubs loads into every session, and personal memory or raw transcripts are promoted only after a person confirms.

**A graph that is never edited**
Memory, memlogs, retros, Specs, deck facts, git history and transcripts are rebuilt into one graph every night, unattended — derived, disposable, re-computable from the record.

**Memory that stays true**
One cited answer, the same for every operator and worktree. A record a later one supersedes ends and never vanishes (built into the compile; the capture flag is next); a node whose source moved since the compile is withheld rather than served stale.

---

## The numbers

| Metric | Value |
| --- | --- |
| Stories done in the ticket tree | **<span data-fact="stories_done_total">114/181</span>** |
| Epics done in the ticket tree | **<span data-fact="epics_done_total">46/68</span>** |
| Capabilities shipped in the Spec | **<span data-fact="caps_shipped">41</span>** |
| Command groups behind one written contract | **<span data-fact="scribe_verbs">6</span>** |

---

<!-- _class: lead -->

## The promise

"Why did we do it this way?" has an answer in seconds — cited, current, and linked to the record that made it so.

**Capture the decision. Keep the graph. Answer from memory.**

Scribe · PyForge Guild · Dream to Code

<!-- herald-ledger-band -->

---

## Ledger

<span data-fact="tree_commit_date">2026-12-26</span> · <span data-fact="cfe_skill_version">8.110.4</span> · <span data-fact="bmad_core_version">7.3.0</span> · <span data-fact="fleet_epics_done_total">633/718</span> · <span data-fact="fleet_stories_done_total">2341/2816</span>
