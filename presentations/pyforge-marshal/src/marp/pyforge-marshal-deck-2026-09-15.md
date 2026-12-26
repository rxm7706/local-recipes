---
marp: true
paginate: true
size: 16:9
title: Marshal — enforce the spec. run the line.
style: |
  section { background:#f3f2f2; color:#201e1d; font-family:'Archivo',Arial,Helvetica,sans-serif; font-size:24px; }
  h1 { letter-spacing:-0.02em; color:#201e1d; }
  h2,h3 { letter-spacing:-0.01em; color:#201e1d; }
  strong { color:#c22a10; }
  code { background:#eae9e9; color:#c22a10; padding:0 .3em; }
  section.lead { background:#ec3013; color:#f3f2f2; }
  section.lead h1, section.lead h2, section.lead strong, section.lead code { color:#f3f2f2; }
  section.lead code { background:rgba(255,255,255,.15); }
  section.dark { background:#201e1d; color:#f3f2f2; }
  section.dark h1, section.dark h2, section.dark code { color:#f3f2f2; }
  section.dark strong { color:#ec3013; }
  table { font-size:.68em; border-collapse:collapse; }
  th { background:#201e1d; color:#f3f2f2; text-align:left; }
  th,td { border:1px solid #d3d0cf; padding:5px 9px; }
---

<!-- _class: lead -->

# enforce the spec. run the line.
## Marshal · The Commander — the Dream-to-Code factory, the chapter deck

A deterministic harness that dispatches, supervises, gates, lands and drains the Guild's work · **the supervisor is the product** · bmad-loop, wrapped never absorbed.

---

<!-- _class: dark -->

## Act I — The Commander

Every Guild station renders its own verdict — and **one owns execution**. While Atlas charts the map, Warden secures the perimeter, and Mason binds the packages, Marshal runs the heavy automated machinery.

---

## Autonomy fails two ways

**Unattended** → plausible-but-wrong code, discovered in production. **Over-supervised** → the speed evaporates into meetings.

Marshal's answer is **structural**: spec gates before merge · scope checks on frozen surfaces · an outside supervisor · independent verification — gates never weakened to raise the autonomy share.

---

## Mindsets: anti-vibe · context containment

**Anti-vibe pragmatism** — structural inputs only: specs, feeds, journals, exit codes, path sets. A session's self-report is input to verification, never the verdict.
**Ruthless context containment** — each session gets exactly the context its task requires, declared as `[context]` layers and supplied once: **Exact · Clean · Fast**.

---

## Dream to Code, tier by tier

| Tier | Artifact | Owner | Lives at |
| --- | --- | --- | --- |
| **0 · Dream** | the why | You | `docs/dreams/pyforge-<station>.md` |
| **Pitch** | poster · decks · exec summary | Herald | `presentations/<slug>/` |
| **Spec** | the initiative ticket, the machine contract | **Marshal · BMAD** | `…/initiative-pyforge-<station>/` |
| **Stories** | epics · stories · each plan its status | **Marshal · BMAD** | `tickets.toml` |
| **Build** | gated story sessions | **Marshal · bmad-loop** | loop homes · dispatch worktrees |
| **Land** | PR · checks · plan marked done | **Marshal** | `marshal land` |
| **Realized** | shipped + governed | the Guild | `marshal check` |

---

<!-- _class: dark -->

## Act II — The Guild & the armory

Independent verdicts at every station · the BMAD team on the floor · the bmad-suite, one install.

---

## The Guild · stations 01–04

**01 Herald** the Proclaimer — the deck family, re-derived by one refresh run; progress, success, notice · `herald deck sync-all`
**02 Marshal** the Commander — the one owner of execution; owns the PR lifecycle · `marshal factory dispatch`
**03 Atlas** the Navigator — PyPI + conda-forge graphed as Kedro pipelines over DuckDB · `pyforge atlas run`
**04 Warden** the Guardian — one verb, one verdict, hard CI gate, never false-green · `warden scan`

---

## The Guild · stations 05–08

**05 Mason** the Artisan Builder — v1 recipes built, scanned, locked and shipped · `mason recipe build`
**06 Doctor** the Physician — pre-flight, fleet vitals; judges Marshal's own rows · `doctor check`
**07 Scribe** the Chronicler — team memory, the knowledge graph, cited recall · `scribe recall`
**08 Steward** the Provisioner — runners, keys, estate pins, CI surfaces, the cutover plan · `steward provision`

---

## The BMAD team — Marshal's sub-agents

**Mary** Analyst · **John** PM · **Winston** Architect · **Sally** UX · **Amelia** Dev · **Murat** Test Architect.

Who decides: the **Human** governs intent and answers escalations · **Marshal** owns execution · the **BMAD team** is the inner workforce · **Guild stations** hold independent verdicts.

---

## The armory

**The method:** core tools + the method module (planning · build · review · research) · toolsmith (skills and their evaluation) · TEA (test architect) · creative (Clio, the creative director) · SKF (Skill Forge, each station's skill).

**The wider bmad-suite:** **bmad-loop, wrapped** · utility and labs skills · eval-quality · module-template · Herald's studio module · the dashboards. Versions and wielders: `docs/reference/bmad-estate-llms-full.md`, generated. **One install yields the whole stack.**

---

<!-- _class: dark -->

## Act III — Running the line

From one story's journey to the whole relay — every step gated, every failure contained, every run visible.

---

## One story's journey · three flows

**spec** → **dispatch** (fresh worktree, journal first) → **gate** (run PAUSES) → **build** (declared tier, team memory injected) → **review** (adversarial · edge-case · verification-gap) → **verify** (against the merged tree) → **land** (checks, merge, plan marked done).

**Flow A** one story — `marshal factory dispatch` · **Flow B** an epic, loop-gated — `marshal factory loop`, parked · **Flow C** the fleet — `marshal factory drain`. **Autonomy changes who approves, never what is checked.**

---

## Graduated autonomy — L1–L5

L1 Assistive · L2 Task-based · **L3 Conditional / Context Gates — the production ceiling, where the fleet runs** · L4 High-level · L5 Self-governance.

The supervisor watches **from outside** — idle sessions caught early, ceilings with named stops, journal-before-the-act. The Spec's prices of running without it — the gate disappearing when it matters, silent expensive failures, an evaporating paper trail, memorized rules — **each answered by a constraint.**

---

## The SDLC, staffed

Dream & Pitch (Human · Herald) → Plan & Spec (Marshal + Mary·John·Winston·Sally) → Build (Marshal + Amelia·Murat — **the marshal CLI**) → Map (Atlas) → Audit (Warden) → Package & Ship (Mason) → Deploy & Operate (Steward) → Monitor & Heal (Doctor) → Proclaim (Herald) → Remember (Scribe, throughout).

---

## The Master Pipeline relay

✓ Doctor pre-flight → 1 Herald re-derives the deck family → **2 Marshal dispatches the factory** → 3 Atlas maps → 4 Warden audits → 5 Mason ships → 6 Doctor watches → 7 Herald proclaims.

Supervised start to finish by Marshal — **sequencing on verdicts it never authors**; every hand-off a durable, revision-pinned verdict artifact.

---

<!-- _class: dark -->

## Act IV — The product

What it is, the law it obeys, and how to hold it.

---

## The marshal CLI

`marshal init <slug>` · `preflight <slug>` · `homes` · `config` · `gate evaluate` · `factory dispatch` · `factory loop` · `factory drain` · `factory challenge` · `land` · `status` · `watch` · `check` · `adapters conform` · `context advisory` · `seed check`

Coded `MRS-*` envelopes · frozen exit domain `{0,1,2,3,4,130}` · **one harness seam**, import-linter-enforced · teardown refuses unmerged work · every verb path, flag and exit code in `contract.md` · **wrap, never absorb**.

---

## The doctrine + which verb when

**Skills execute · the harness governs (not a skill) · verdicts stay independent** — and Marshal **sequences on verdicts it never authors**.

Station line → `init` · pre-launch → `preflight` · isolation audit → `homes` · one story → `factory dispatch` · a station's stories in order → `factory dispatch --stories` · an epic → `factory loop` *(parked)* · the fleet → `factory drain` · a cold read → `factory challenge` · CI gate → `gate evaluate` · the last mile → `land` · retire → `teardown`.

---

## Every run stays visible

Run journals written before the act · `marshal status` and `marshal watch` read them · run state published over one hop to the platform host · story plans marked done on landing · the detector registry through `marshal check` — a false green is caught by **machinery, not luck**.

---

## The challenger

`marshal factory challenge` hands one artifact, its glossary and the Dream entry it cites to reviewers that load **no instruction file, no memory, no conversation** — stages mint · decompose · readiness · drift · rules. Off by default everywhere; a report, **never a gate**; an accepted finding travels the chain's only write path.

---

## Who it serves, where it runs

**Solo dev** — a second shift · **Team lead** — a review floor that never rubber-stamps · **Eng manager** — a board that cannot lie · **CTO** — autonomy with an audit trail.

Enterprise: layered policy composed once with per-key provenance · internal tooling **mounts, never forks** (adapter profiles + declared tool surface) · **local-first, offline by default**.

---

## The road ahead

**Now** — the harness the fleet runs on: dispatch and the drain, landing, the watch, the token economy with recall in the loop, the challenger, one public contract. In progress: every NFR names the capabilities it bounds · the retrofit kill switches retire on their dates · the fleet view's deck scan follows the retired decks.

**Next** — nothing queued; attribution that cannot be forged before the Track serves a second principal is blocked until the operator moves it. **Later** — the adapter layer on ACP · OpenTelemetry once its conventions are stable · the foundry rebuilds each capability from the seed; this repository stays its oracle.

---

<!-- _class: lead -->

# The Dream deserves better than vibes.
## Write the Dream. The factory does the rest.

<!-- herald-ledger-band -->

---

## Ledger

<span data-fact="tree_commit_date">2026-12-26</span> · <span data-fact="cfe_skill_version">8.110.4</span> · <span data-fact="bmad_core_version">7.3.0</span> · <span data-fact="fleet_epics_done_total">633/718</span> · <span data-fact="fleet_stories_done_total">2341/2816</span>
