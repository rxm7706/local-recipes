---
marp: true
paginate: true
size: 16:9
title: Herald — Infographic
style: |
  section { background:#f3f2f2; color:#201e1d; font-family:'Archivo',Arial,Helvetica,sans-serif; font-size:25px; }
  h1 { letter-spacing:-0.02em; color:#201e1d; }
  h2,h3 { letter-spacing:-0.01em; color:#201e1d; }
  strong { color:#c22a10; }
  code { background:#eae9e9; color:#c22a10; padding:0 .3em; }
  section.lead { background:#ec3013; color:#f3f2f2; }
  section.lead h1, section.lead h2, section.lead h3, section.lead strong, section.lead code { color:#f3f2f2; }
  section.lead code { background:rgba(255,255,255,.15); }
  table { font-size:.72em; border-collapse:collapse; }
  th { background:#201e1d; color:#f3f2f2; text-align:left; }
  th,td { border:1px solid #d3d0cf; padding:6px 10px; }
---

<!-- 01 · Cover -->

PYFORGE GUILD · THE PROCLAIMER · `initiative-pyforge-herald`

# PyForge Herald

**Invisible engineering is failed engineering.** Herald keeps the deck family — every source tracked in the repository, every derived file re-derived from hashed inputs, every deck checked against the tree — and carries progress, success and operations to the people who were not in the room.

---

## The poster in six acts

| Act | What it shows |
| --- | --- |
| I · The problem & the model | real work nobody can see; the four Moments; the contract by marker |
| II · The cast | the guild's stations and their ticket trees; the topology; the five tiers |
| III · Running the line | one deck's journey; the refresh run; three ways a proclamation arrives; who may publish |
| IV · The product | the herald CLI from its contract; the doctrine; the stack; which surface to edit |
| V · Who it serves | value by reader; offline by construction; the integration seams |
| VI · The road ahead | now, next and later; the creed |

---

## The refresh run at a glance

| Step | Command |
| --- | --- |
| Merge the artifact edits by hand | `herald deck hand-merge <slug> --fetched <dir>` |
| Re-derive the facts, the Infographic Deck and the exports | `herald deck sync-all --slug <slug>` |
| Check the deck against the tree | `pixi run -e pyforge-guild deck-currency -- --deck <slug>` |
| Look at it | `pixi run -e pyforge-herald deck-qa <slug>` |
| Record the operator's publish | `herald deck record-publish <slug> --artifact <name> --source <path> --url <url> --version <id>` |

---

<!-- _class: lead -->

## The creed

# Make the factory seen — and make every claim true today.

Herald · PyForge Guild · Dream to Code

<!-- herald-ledger-band -->

---

## Ledger

<span data-fact="tree_commit_date">2026-12-26</span> · <span data-fact="cfe_skill_version">8.110.4</span> · <span data-fact="bmad_core_version">7.3.0</span> · <span data-fact="fleet_epics_done_total">633/718</span> · <span data-fact="fleet_stories_done_total">2349/2824</span>
