---
marp: true
paginate: true
size: 16:9
title: Herald — capture the dream, proclaim the release
style: |
  section { background:#f3f2f2; color:#201e1d; font-family:'Archivo',Arial,Helvetica,sans-serif; font-size:26px; }
  h1 { letter-spacing:-0.02em; color:#201e1d; }
  h2,h3 { letter-spacing:-0.01em; color:#201e1d; }
  strong { color:#c22a10; }
  code { background:#eae9e9; color:#c22a10; padding:0 .3em; }
  pre { font-size:.72em; }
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

HERALD · The Proclaimer · PyForge Guild · Dream: `docs/dreams/pyforge-herald.md`

# capture the dream.<br>proclaim the release.

Herald is the **voice and visual surface** of the Dream-to-Code factory: every Dream argued as a deck, every deck **derived from the repository and checked against it**, every ship proclaimed with its evidence attached.

| Role | Motto | The source | Owns |
| --- | --- | --- | --- |
| Voice + visual surface | "Capture the dream. Illustrate the telemetry. Proclaim the release." | the repository | decks · the Pages site · proclamations |

---

<!-- _class: dark -->

## Act I · the problem & the model

# The Proclaimer

The factory ships constantly. Herald makes sure **anyone can see it** — and that what they see is **true today**.

---

## Invisible engineering is failed engineering

- The work is real; its story lives in commit logs and scrollback.
- A page written from memory is wrong by the next merge — a count that moved, a command the station no longer has.
- Herald **derives, never declares**: every number a ledger row, every command one its station's contract lists.

---

## Four Moments, one continuous voice

| Moment | The claim it answers | Lands as | Verb |
| --- | --- | --- | --- |
| I · Pitch | A Dream must be argued, not merely filed | the deck family | `herald deck sync-all` |
| II · Progress | A build in flight is not self-explaining | progress records, a weekly snapshot | `herald progress` |
| III · Success | Shipping is not being known to have shipped | claims with evidence | `herald success` |
| IV · Operations | The long tail nobody announces | notices, permanent and indexed | `herald notice` |

---

<!-- _class: dark -->

## Act II · the actors

# The cast

Stations own the verdicts. **Herald owns the story.**

---

## One voice for every station

| Station | What it holds |
| --- | --- |
| **Herald** | the decks, the Pages site, the proclamations |
| Marshal | gated story loops from Spec to landing |
| Atlas | the dependency terrain, PyPI and conda together |
| Warden | the one pull-request gate verdict |
| Mason | recipes, environments, packages shipped |
| Doctor | advisory health — and the verdict on herald's check |
| Scribe | the team's memory: the inward voice |
| Steward | the estate: environments, keys, CI, the host |

---

<!-- _class: dark -->

## Act III · mechanics, in time

# Running the line

Authored in the repository. Derived from hashed inputs. **Checked against the tree.**

---

## The repository is the source

1. **Author** — the prototype, the poster, the summary and the Marp sources, tracked under the deck's folder.
2. **Publish** — the operator publishes the deck and the poster as Claude Artifacts and records the url and version id.
3. **Merge by hand** — each wanted edit made on an artifact comes back into the source it was published from.

```
herald deck hand-merge <slug> --fetched <dir>
herald deck record-publish <slug> --artifact <name> --source <path> --url <url> --version <id>
```

---

## The refresh run

One command re-derives the facts, the Infographic Deck and the exports, each step **only where an input hash moved**; a second run on unchanged inputs writes nothing.

```
herald deck sync-all
herald deck sync-all --slug <slug>
herald deck sync-all --dry-run
herald deck qa <slug>
```

Every derived file's stamp names its inputs' hashes and the tool versions; the browser is the pinned headless shell, the fonts are bundled.

---

## The check

- Judges **structural drift**: cited verbs, flags, tasks and paths; rosters and verb lists; retired capabilities shown live; history markers; input hashes.
- Counts that move with every merge are **reported, never judged**.
- Advisory, never a pull-request gate — **doctor holds the verdict**.

```
pixi run -e pyforge-guild deck-currency
herald deck currency --json
```

---

<!-- _class: dark -->

## Act IV · what it is today

# The product

One CLI is the contract. **Every verb it has is a row of that contract.**

---

## The herald CLI

| Verb | What it does |
| --- | --- |
| `herald deck sync-all` | refresh then derive, only where an input hash moved |
| `herald deck hand-merge` | what changed on each published artifact |
| `herald deck record-publish` | the url and version id of an operator publish |
| `herald deck currency` | the structural check, once |
| `herald deck history` | every version git holds of a deck's outputs, and one written out |
| `herald deck qa` | the visual-QA gates, one JSON report |
| `herald deck publish` | current exports into object storage |
| `herald progress` · `herald success` · `herald notice` | Moments II to IV |
| `herald scheduler run` | evidence revalidation and the progress snapshot |

---

## The megaphone

- **Progress** — what shipped, what it cost, what it unblocked.
- **Success** — a claim with retrievable evidence, published after the operator reviews it.
- **Operations** — notices with a migration path and a deadline, permanent and indexed.

```
pixi run -e pyforge-herald herald-ship-local
herald success publish <claim_id>
herald scheduler run
```

---

<!-- _class: dark -->

## Act V · value, by reader

# Who it serves

Everyone who was not in the room — **told the truth, with the proof attached.**

---

## What each reader gets

| Reader | What they get |
| --- | --- |
| The operator | one run, one check, the publish kept |
| The engineering lead | decks that match the code |
| The reviewer | a refresh as one readable change |
| Anywhere | offline by construction: bundled fonts, a pinned browser, self-contained twins |

---

<!-- _class: dark -->

## Act VI · what comes next

# The road ahead

Now, next and later — **as the Spec and the ticket tree have it.**

---

## Now, next, later

| Now | Next | Later |
| --- | --- | --- |
| The refresh run and the check bring every station deck and herald's docs pages to the present | The operator publishes each deck and poster as a Claude Artifact and records it; a weekly routine runs the check | The foundry root rebuilds herald from its foundry seed and regenerates the decks from these tracked sources |

---

<!-- _class: lead -->

## The creed

# Make the factory seen.

Invisible engineering is failed engineering. Herald exists so the Dream is **argued before the work**, the work is **proclaimed after the ship**, and every page about it is **true on the day it was refreshed**.

Herald · PyForge Guild · Dream to Code

<!-- herald-ledger-band -->

---

## Ledger

<span data-fact="tree_commit_date">2026-12-26</span> · <span data-fact="cfe_skill_version">8.110.4</span> · <span data-fact="bmad_core_version">7.3.0</span> · <span data-fact="fleet_epics_done_total">633/718</span> · <span data-fact="fleet_stories_done_total">2341/2816</span>
