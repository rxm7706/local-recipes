---
marp: true
paginate: true
size: 16:9
title: Scribe — the infographic, slide by slide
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

<!-- _class: lead -->

SCRIBE · The Chronicler · `spec-pyforge-scribe`

# Capture the decision. Keep the graph. Answer from memory.

The inward voice: `scribe capture` files a decision the moment it is made into memory the whole team commits, `scribe graph compile` rebuilds the record nightly into a knowledge graph, and `scribe recall` answers from it — one cited answer, or an explicit "no grounded answer found". As of <span data-fact="tree_commit_date">2026-12-26</span>.

---

<!-- _class: dark -->

## Act I — Knowledge everywhere, memory nowhere

Claude Code's auto-memory is per-machine and per-operator, invisible to teammates and to every other agent session. **Accumulation alone is not the cure** — a memory that only grows becomes a landfill that misleads.

**The model:** event-sourced capture with a derived, rebuildable read-model — named surfaces in, a storage port, one graph out.

---

## The contract at a glance

| Holds | What it means |
| --- | --- |
| **Capture** (CAP-1, CAP-17, CAP-36) | records under `.agents/memory/<type>/`, each line in a topic hub; an index of hubs every session imports; promotion and transcript mining propose, then wait |
| **Compile** (CAP-2, CAP-8, CAP-10–13, CAP-18–20, CAP-26) | every named surface rebuilt nightly; supersession ends a record, never deletes it; every store keeps its compile time |
| **Recall** (CAP-3, CAP-14, CAP-16, CAP-21–25) | a cited answer or the explicit miss; `--mode`, `--scope`, `--kind`; the same for every caller |
| **The contract and its reach** (CAP-4, CAP-27, CAP-31, CAP-32) | one written `contract.md`; one `AGENTS.md` for every harness; the local cluster; the derived BMAD-estate catalog |

<span data-fact="caps_shipped">41</span> shipped · <span data-fact="caps_ready">6</span> ready · Spec <span data-fact="spec_status">in-progress</span>

---

<!-- _class: dark -->

## Act II — The cast

Herald proclaims, Marshal runs the line, Atlas maps, Warden gates, Mason builds, Doctor watches the pulse, Steward provisions — and Scribe keeps the record of every one. **The hand that builds is never the gate that judges;** Scribe holds none of the verdicts and all of the record.

Behind the port: the flat-file default, PostgreSQL with pgvector (owner steward), the query plane (owner atlas) — exactly one per run.

---

## Act III — Running the line

| Step | What happens |
| --- | --- |
| **Capture** | `scribe capture --type --text --hub --description` writes the record and its hub line; never `MEMORY.md` |
| **Load** | root `CLAUDE.md` imports the hub index; a hub opens when its trigger fires |
| **Compile** | nightly, unattended, a full rebuild through the port; a degraded surface warns and is skipped |
| **Recall** | the answer plus `[source: …]`, or `no grounded answer found` — exit zero either way |

Mechanical acts run alone; anything that changes what the team believes waits for a person.

---

<!-- _class: dark -->

## Act IV — The product

`pyforge scribe` <span data-fact="scribe_verbs">capture, promotion-lag, recall, graph, index, catalog</span> — one tree, one written contract: every verb path and flag, the MCP tools, the flag key, every environment variable and exit code.

The doctrine: append-only is the single source of truth; supersede, never delete (built into the compile; the capture flag is next); fix the port, not the engine; air-gapped by construction; the CLI is the sole public contract; recall never fabricates a citation.

---

## Act V — Who it serves, where it runs

- **The new contributor:** a first session that already knows where the team's rules are.
- **The operator running many agents:** parallel worktrees that get the identical cited answer.
- **Marshal:** planning context by grammar, never by import; an ungrounded answer sends it to its own fallback.
- **The air gap:** zero outbound calls on every default path; the nightly compile runs on the machine that holds the surfaces, never a hosted runner.

---

<!-- _class: lead -->

## Act VI — Now · next · later

**Now:** every command group behind one contract, two-tier team memory, the port and its drivers, the nightly trigger, one instruction surface. **Next:** `--supersedes` on the CLI, consecutive scheduled compiles on record, the instruction surface proved on every harness seat. **Later:** the foundry rebuilds Scribe from its Dream, this Spec and its memlog — and ambient capture, ADR numbering and auto-decay stay unbuilt.

# What the team knows, every agent knows.

<!-- herald-ledger-band -->

---

## Ledger

<span data-fact="tree_commit_date">2026-12-26</span> · <span data-fact="cfe_skill_version">8.110.4</span> · <span data-fact="bmad_core_version">7.3.0</span> · <span data-fact="fleet_epics_done_total">633/718</span> · <span data-fact="fleet_stories_done_total">2341/2816</span>
