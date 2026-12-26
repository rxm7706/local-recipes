---
marp: true
paginate: true
size: 16:9
title: Genesis — everything starts with a dream
style: |
  section { background:#f3f2f2; color:#201e1d; font-family:'Archivo',Arial,Helvetica,sans-serif; font-size:26px; }
  h1 { letter-spacing:-0.02em; color:#201e1d; }
  h2,h3 { letter-spacing:-0.01em; color:#201e1d; }
  strong { color:#c22a10; }
  a { color:#c22a10; }
  code { background:#eae9e9; color:#c22a10; padding:0 .3em; }
  section.lead { background:#ec3013; color:#f3f2f2; }
  section.lead h1, section.lead h2, section.lead h3, section.lead strong, section.lead code { color:#f3f2f2; }
  section.lead code { background:rgba(255,255,255,.15); }
  section.dark { background:#201e1d; color:#f3f2f2; }
  section.dark h1, section.dark h2, section.dark h3, section.dark code { color:#f3f2f2; }
  section.dark strong { color:#ec3013; }
  hr { border:none; border-top:3px solid #201e1d; margin:.4em 0; }
  table { font-size:.74em; border-collapse:collapse; }
  th { background:#201e1d; color:#f3f2f2; text-align:left; }
  th,td { border:1px solid #d3d0cf; padding:6px 10px; }
---

<!-- 01 · Cover -->

GENESIS · PyForge · Dream to Code · founding Dream: `docs/dreams/pyforge-charter.md`

# everything starts with a dream.

**Forging the Agentic SDLC**  
Humans Dream, Agents Deliver — Governed. Auditable. Production-ready.

| Tier 0 | The Guild | Method | Pipeline |
| --- | --- | --- | --- |
| `docs/dreams/` | one Smith per station | BMAD · bmad-loop | Dream → Spec → Code |

<!-- The Charter's deck. PyForge is a Dream-to-Code factory — a Guild of Smiths, one per station, carries a raw human aspiration to shipped, validated code. -->

---

<!-- _class: dark -->

## Act I · the problem and the model

# The Dream

Not a ticket. Not a spec. The **raw aspiration** — before syntax, before constraints — and nothing enters the factory any other way.

---

## Tier 0 — where work starts

**A Dream is** — a markdown document in `docs/dreams/`, owned by exactly one station: the starting point of every deliverable. It holds the **why**. Each station keeps one Dream; a new capability is a **dated entry appended** to it, never a new file.

**Its status names the act that completed** — **dreamt** → captured · **pitched** → the case is made · **specified** → the contract binds · **realized** → it runs · **archived** → it ended. There is deliberately no *building* state: the plans say what is in flight.

---

## The cadence — Dream → Deck → Spec → Code

**Deck first** — **Herald** is the first to touch the Dream; the vision deck is cheap alignment before expensive commitment.

**Spec second** — `bmad-agent-po` distills the same Dream into the **Spec**: the initiative ticket's capability lines, re-derived from its append-only memlog, never hand-patched.

**Code third** — a numbered **story** comes before any code, and the factory builds **from the contract** — spec-driven, gated, never vibes.

---

<!-- _class: dark -->

## Act II · the cast

# The Guild

One Smith per station, one craft each — and **the hand that builds is never the gate that judges.**

---

## The Smiths and their mottos

| Smith | Motto |
| --- | --- |
| **Herald** · Proclaimer | "Capture the dream. Illustrate the telemetry. Proclaim the release." |
| **Marshal** · Commander | "Enforce the spec. Guard the boundaries. Run the line." |
| **Atlas** · Navigator | "Chart the dependencies. Map the world. Define the floor." |
| **Warden** · Guardian | "Halt the threat. Clear the axes. Protect the perimeter." |
| **Mason** · Artisan | "We forge the blocks. We bind the environment. We ship the structure." |
| **Doctor** · Physician | "Check the vitals. Diagnose the fault. Keep the ecosystem alive." |
| **Scribe** · Chronicler | "Capture the decision. Keep the graph. Answer from memory." |
| **Steward** · Provisioner | "Provision the line. Hold the keys. Keep the lights on." |

---

## The SDLC, staffed — every phase has an owner

| Phase | Owner | Grammar |
| --- | --- | --- |
| **Dream & Pitch** | the human · Herald | `herald deck sync-all` — decks from the repo |
| **Spec & Plan** | Marshal · the planning cast | `bmad-agent-po` · the planning chain |
| **Build** | Marshal · developer and reviewers | `marshal factory dispatch` — gated story loops |
| **Map** | Atlas | `pyforge atlas run` — the intelligence pipelines |
| **Audit** | Warden | `warden scan` — four live axes, one verdict |
| **Package & Ship** | Mason · the craft skill | `mason recipe build` · `mason package ship` |
| **Operate** | Steward | `steward provision` · `steward deploy` · `steward keys audit` |
| **Monitor** | Doctor | `doctor check` · `doctor monitor` · `doctor diagnose` |
| **Remember** | Scribe — throughout | `scribe capture` · `scribe recall` |

Every station, Mason included, has its own station skill; the packaging craft skill is shared by every Smith who touches a recipe.

---

<!-- _class: dark -->

## Act III · mechanics, in time

# Running the line

Autonomy is a **gradient, never a leap** — and every hand-off is a verdict the next station reads, never re-derives.

---

## The autonomy gradient — how far the leash goes

| Level | Mode · who drives |
| --- | --- |
| **L1** Assistive | AI support; the human drives |
| **L2** Task-based | discrete tasks under approvals (a per-story **attended** run) |
| **L3** Conditional · context gates | **the production ceiling running here** — unattended loops in machine-readable bounds; unsafe calls escalate instead of guessing |
| **L4** High-level | the human flips from driver to governance and policy setter |
| **L5** Self-governance | full autonomy; the human governs intent alone |

**Per story, not per org:** the level is set when the work is planned · escalation is the governance working · the harness holds the line outside the agent.

---

## The Master Pipeline — one loop, end to end

Supervised start to finish by **Marshal**, opened and closed by **Herald**:

| # | Step | Smith | Command |
| --- | --- | --- | --- |
| ✓ | Pre-flight | Doctor | `doctor check --env --engines` |
| 1 | Capture | Herald | `herald deck sync-all --slug <slug>` |
| 2 | Build | Marshal | `marshal factory dispatch <station> <story-key>` |
| 3 | Map | Atlas | `pyforge atlas run --pipelines core` |
| 4 | Audit | Warden | `warden scan --format json` |
| 5 | Ship | Mason | `mason recipe build` · `mason package ship` |
| 6 | Watch | Doctor | `doctor monitor --fleet` |
| 7 | Proclaim | Herald | `herald success create <name>` · `herald notice publish <component>` |

**Throughout:** Scribe records every decision; Steward provisions the line and holds the keys.

---

<!-- _class: dark -->

## Act IV · what it is today

# Not a metaphor — a running factory

---

## One grammar per station

| Station | Reached by | What it refuses |
| --- | --- | --- |
| **Herald** | `herald deck currency` | publishing to claude.ai — that is the operator's act |
| **Marshal** | `marshal factory dispatch` | authoring the verdicts it sequences on |
| **Atlas** | `pyforge atlas run` | exposing its internals — the pipeline names are the contract |
| **Warden** | `warden scan` | a second gate: the command line is the sole verdict |
| **Mason** | `mason recipe build` | replacing the craft skill; shipping without a yes |
| **Doctor** | `doctor diagnose` | a second PR verdict — its findings stay advisory |
| **Scribe** | `scribe recall` | an uncited answer — a grounded miss is stated as a miss |
| **Steward** | `steward keys audit` | exiting the process from a duty; a crash is never a failure |

---

## The deck family — one Dream per station, one deck each

**The parent and its chapters** — `pyforge-genesis` (this deck) tells the Charter; each station deck tells one station's chapter, and `pyforge-unifying-strategy` tells the fleet's strategy — all in the shared **Modernist / Archivo** system.

**Authored in the repo, viewed as Artifacts** — every deck is written in the repository and re-derived from its fact ledger. Published **Claude Artifacts** are where people view, comment and edit; a wanted edit comes back **by hand** at the next refresh run, and a currency check holds every deck to the tree.

---

<!-- _class: dark -->

## Act V · who it serves, where it runs

# Where it runs

Portable across frameworks, rooted in two repositories, **installable anywhere.**

---

## Portable by construction

**Shared layers** — the **Dream** (the why) and the **neutral Spec** (the what, with machine-checkable acceptance criteria) — framework-agnostic by construction.

**Per-framework layers** — decomposition and execution: BMAD epics and stories here; **CrewAI, Agno, LangGraph, Devin** by the same entry points — all verified against the **same oracle**. No vendor lock.

---

## Two roots — A writes, B regenerates

**A · local-recipes** — the control plane, the oracle and the root of record: it writes every Dream, Spec and capability-ledger row. **A is never archived.**

**B · python-foundry** — the lasting root: it reads A at a pinned commit and **regenerates** each station — and these decks — from the foundry seeds here. Every capability crosses by its mode in `docs/foundry/capability-ledger.yaml`; there is no move mode, and the flag `pyforge.cutover_root` stays with the operator.

---

## Installed anywhere

**Greenfield · a new repo** — a repository born **Dream-first**: `docs/dreams/`, the tier layout, the agent conventions, BMAD wiring and the deck family — from day zero.

**Brownfield · adopt in place** — the model layered onto an **existing** repo without disturbing what already runs; **this repository is itself a brownfield adoption.** The installer is Marshal's to run; the record of the model lives with the Charter.

---

<!-- _class: dark -->

## Act VI · what comes next

# The road ahead

---

## Now · next · later

**Now** — every station a real package with its own grammar, skill, portal and MCP face; gated story loops are the production ceiling; the chain is checkable end to end, and every deck is held to the tree.

**Next** — **the Guildhall referent**, the one constitutional claim still unbacked, settled by amendment; **the cutover's switch**, flipped by the operator, by hand, once B's launch slice is proven.

**Later** — named and deliberately not built: a station beyond the roster, rewriting the Charter into a Spec, and Warden's vision axes — provenance and maintenance.

---

<!-- _class: lead -->

## The creed · Build More Architect Dreams

# Everything starts with a Dream. The factory exists to build more of them.

Genesis · PyForge · Dream to Code — `docs/dreams/` · write yours

<!-- herald-ledger-band -->

---

## Ledger

<span data-fact="tree_commit_date">2026-12-26</span> · <span data-fact="cfe_skill_version">8.110.4</span> · <span data-fact="bmad_core_version">7.3.0</span> · <span data-fact="fleet_epics_done_total">656/741</span> · <span data-fact="fleet_stories_done_total">2381/2856</span>
