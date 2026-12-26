---
title: The chain standard — one page, every station, both roots
type: companion
spec: one-chain-per-station
status: ready
created: "2026-09-16"
updated: "2026-12-26"
---

# The chain standard

One station has one chain. Every name, status, id and folder below is *the* form; a fold PR conforms its station to
this page in full, and a new artifact anywhere in the fleet conforms on the day it is minted. Where this page and an
artifact disagree, this page wins and the artifact changes (Spec Constraint *Precedence*). Each rule names the ruling
it comes from.

Applies to `local-recipes` (A) now and to B, `rxm7706/python-foundry`, on cutover (CHNSTN-CAP-7).

---

## 0. Terms and provenance

Each term this page uses, defined once (operator ruling 2026-11-01).

| Term | Meaning |
|---|---|
| Station, Smith | The eight stations: atlas, doctor, herald, marshal, mason, scribe, steward, warden. *Smith* is the brand word for a station's agent (Charter § *The Lexicon*). A station has a long and a short form; § 5 says which a place takes. |
| Charter | The constitutive Dream `docs/dreams/pyforge-charter.md` and its Spec, the `GLDCHR` lines of the guild's initiative; *Charter §n* is a numbered section of that Dream. |
| Program, initiative, epic, Story | The ticket tree under `_bmad-output/program-pyforge/`: one program, an initiative for each station and one for the guild, each with its epics, each epic with its Stories (operator rulings 2026-12-06 (e) and 2026-12-07 (ai)). `_bmad/method/scripts/tickets.py` reads it. |
| Spec | The contract a Dream is built against: an initiative ticket, a station's `initiative-pyforge-<s>.md` or the guild's (operator ruling 2026-12-06 (a)). Its requirement and invariant lines change only through `bmad-agent-po`, which records the decision in the ticket's `.memlog.md` first (ruling 2026-12-06 (n)). |
| Plan, result file | Where a Story's status and build record sit, in its epic's `tickets/` folder beside `tickets.toml`: `story-<slug>-plan.md` or `story-<slug>-result.md`. A build writes the result file. The Story is its `[[entry]]` in `tickets.toml`; its Story file is written when the entry is pulled (`tickets.py pull`). |
| `CAP-n` | A capability: a requirement line `<PREFIX>-CAP-n` of an initiative ticket, with its intent and success under the same heading in the initiative's capabilities companion. The prefix names the Spec unit (`docs/foundry/capability-id-map.yaml`), and a citation is written with it (operator rulings 2026-12-07 (aj) and (be)); `CAP-n` on this page means that id. |
| `FR-n`, `NFR-n` | A functional or non-functional requirement in a station PRD; each cites the CAPs it realizes or bounds (§ 2, § 6, § 12). |
| `AD-n`; `canopy:`, `pap:`, `fnd:` | An architecture decision in a spine, cited with its spine prefix: `canopy` for steward's spine (the Canopy, the platform's modular monolith), `pap` for the platform host's (python-agent-platform), `fnd` for the foundry cutover's. |
| A, B | A is `rxm7706/local-recipes`, this repository; B is `rxm7706/python-foundry`, the root A's capabilities are rebuilt on, each by its capability-ledger mode. A writes every Dream, Frame, Spec and the capability ledger until the operator flips `pyforge.cutover_root`; the flip moves the writer lock (operator ruling 1 of 2026-11-10, `docs/dreams/pyforge-unifying-strategy.md` § Realization log). |
| Frame | The Intelligence Hub's word for a scoped, versioned text artifact that carries context and policy (`docs/dreams/pyforge-steward.md`, *The whitepaper, distilled* § 4.3). B rebuilds from Dream plus memlog and the re-derived Spec; a Frame is a pointer to that seed, not a seed (operator ruling 1 of 2026-11-10). |
| CFE | The `conda-forge-expert` skill (`.agents/skills/conda-forge-expert/`), which owns recipe semantics. |
| Tier 0, 2, 3 | Dream; Spec and planning; execution output (AGENTS.md § *The tiers*). |
| The rebase | The fold that brought each station to one chain, 2026-09-16 and 2026-09-17. |
| Path B | A station persona that acts only through the `pyforge <station> …` grammar and its `POST /stations/<station>/mcp` face (`UNIFY-CAP-16`). |
| Lane 1 | The Wagtail CMS at `/`, the platform's front door. Lane 2 is the station portals at `/stations/<name>/` (`docs/explanation/pyforge-estate-overview.md`). |

**Where a citation resolves.**

- *Lesson N*: the numbered fold lessons in `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/.memlog.md`
  (its 2026-09-16 and 2026-09-17 `note` entries).
- *Vocabulary*: `STEWRD-CAP-132` to `STEWRD-CAP-138` of steward's initiative ticket.
- *CHNSTN-CAP-n*: the lines of `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md`.
- *README*: `docs/dreams/README.md`, the Dream status vocabulary.
- *Roster*: `docs/governance/guild-roster.json` (`fold_exemptions`, `session_denials`).
- *Names*: `docs/governance/canonical-names.toml`, the one source of the estate's names and of the terms no tracked
  file holds; `canonical-names-check` reads it.

## 1. The hierarchy — one of each, per station

```
docs/dreams/pyforge-<s>.md                        Dream        status: specified   (forever)
_bmad-output/program-pyforge/                     the planning store (Tier 2)
  program-pyforge.md                              program      the eight station initiatives and the guild's
  tickets/
    tickets.toml                                  one [[initiative]] for each
    initiative-pyforge-<s>/                       one per station; the guild's is initiative-pyforge-guild
      initiative-pyforge-<s>.md                   Spec         status: in-progress (forever); lines <PREFIX>-CAP-n
      .memlog.md                                  memlog       the decision record
      capabilities-pyforge-<s>/
        capabilities-pyforge-<s>.md               companion    each capability's intent and success
      prd-pyforge-<s>-<created>/
        prd-pyforge-<s>-<created>.md              PRD          FR-n  ← <PREFIX>-CAP-m  (traced, never numbered)
      architecture-pyforge-<s>-<created>/
        architecture-pyforge-<s>-<created>.md     spine        AD-n  (prefixed: canopy:AD-n, pap:AD-n, fnd:AD-n)
      deferred-work-ledger.md                     ledger       DW-<STATION>-<n>
      tickets/
        tickets.toml                              one [[epic]] each, in build order
        epic-<slug>/
          epic-<slug>.md                          epic         Epic E
          epic-<slug>-retrospective.md            retrospective  where one was written
          tickets/
            tickets.toml                          one [[entry]] for each Story, cited E.S
            story-<slug>.md                       Story file   its requirements, once the entry is pulled
            story-<slug>-plan.md                  plan         a status and a record
            story-<slug>-result.md                result file  a build's status and record
_bmad-output/projects/pyforge-<s>/implementation-artifacts/    Tier 3: gitignored, never tracked
```

A station's research, briefs, test design and other planning documents sit in its initiative folder beside these;
brainstorm sessions sit in `_bmad-output/brainstorming/`. The guild's initiative has no PRD, no spine and no
deferred-work ledger.

Plus **declared seams** (CHNSTN-CAP-3): a Spec that survives the fold is named by its slug in the frontmatter of the
initiative ticket that holds it, with `fold-exemption: cross-station-seam`. Today: marshal's `pyforge-core` and
`pyforge-testing-charter`. Plus the **Guild chain**, the guild's initiative,
`_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/`, for the constitutive Dream and the gates that judge
every Smith (Charter §5; operator ruling 2026-12-07 (ai): it holds the four governance Specs). Plus **marshal's
factory-doc set** (operator ruling 2026-10-26):
`_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/PRD.md` and the `architecture-<part>.md` files beside
it, the whole-factory rebuild contract. It is no chain PRD: it has no `FR-n`, `fr-without-cap` never reads it,
`bmad-drift` and marshal's `SYNC-RUNBOOK.md` govern it, and it is never moved into a `prd-*` folder.

**Everything else is a section, a CAP, or a Story** — never a new Dream file or Spec. Record files are not new chain
artifacts and stay permitted: a fold's re-key map (`rekey-<date>.md` in the initiative folder, §7 item 1), a retirement map (`retired-<date>.md` in the initiative folder), a PRD's
`addendum.md` (§2), and a Spec's companions (§7 item 3). A new `docs/dreams/*.md` file, or a new Spec slug under an
initiative ticket's `owner-dream`, needs `fold-exemption:` from
`{different-owner, different-lifecycle, cross-station-seam, governance}` (CHNSTN-CAP-1); `chain-sprawl-check` refuses
the rest (CHNSTN-CAP-2).

## 2. The relations — every arrow points up

```
Dream § dated section → <PREFIX>-CAP-n → FR-n → AD-n → Story E.S → [Story file] → plan or result file → code
       (why)                (what)       (PRD)  (how)    (work)      (contract)            (state)
```

The brackets mark the file an entry need not have.

- A **CAP** cites the Dream section it realizes, in the memlog entry that mints it. It reads `(ready <date>)` until it
  is met and `(shipped <date>)` once it is (operator ruling 2026-11-01), in the `marker` field of its row in
  `docs/foundry/capability-id-map.yaml` (§ 4).
- A CAP's **success** clause names the command or test that proves it and the exit code that proves it, and that
  command fails when the capability is absent (operator ruling 2026-11-01; no detector checks it).
- A citation of a capability is always prefixed, `<PREFIX>-CAP-n` (rulings 2026-12-07 (aj) and (be)).
- A **requirement** (`FR-n`, `NFR-n`) cites one or more *defined* CAPs — `← <PREFIX>-CAP-m`, a requirement line of any
  initiative ticket — and nothing else: never a Spec Constraint, a Charter clause, an AD or a decision id
  (CHNSTN-CAP-5; `fr-without-cap`; §12). The arrow is traced from the cited CAP's intent and success, never numbered
  in sequence.
- A Spec **Constraint** reaches code through an **AD** that names the Constraint by its bolded lead and the CAPs it
  bounds. A Constraint that promises something a user or operator can see is minted as a CAP through `bmad-agent-po`,
  with the Constraint as provenance, and requirements cite that CAP. A PRD line that only restates HOW is not a
  requirement: it lives in the PRD's *Constraints and Guardrails* section (or `addendum.md`) as prose naming its AD.
- An **AD** cites the FR/CAP it decides for.
- A **Story** is a `tickets.toml` entry whose `covers` names the capability and requirement ids it serves. The ticket
  template names an AD in an entry's `references`. INV-A holds that every capability line is covered by an epic or an
  entry, or named on a `Parked:` or `Dropped:` line of its initiative's Notes (`chain-completeness`).
- A **Story file**, `story-<slug>.md`, holds the Story's requirements and joins its entry by `id`. The entry is the
  Story: `tickets.py pull` writes its file, and an entry need not have one. A plan or result file holds the status.
- **Downward references are provenance only** — a memlog line or a fold's re-key map — never a live pointer a detector
  must keep green.

## 3. The sequence — the four BMAD phases, in order, per change

| # | Phase | Act | Artifact that moves |
|---|---|---|---|
| 1 | analysis | append a dated section to the station Dream | `pyforge-<s>.md` |
| 2 | analysis | append the initiative's memlog; write the requirement line through `bmad-agent-po` | `.memlog.md` → the initiative ticket's `<PREFIX>-CAP-n`, its companion and its id-map row (`scripts/capability_id_map.py --append-row`) |
| 3 | planning | re-derive the PRD; new FR cites its CAP | `prd-pyforge-<s>-<created>.md` FR-n |
| 4 | solutioning | append an AD only if the *how* changed | spine AD-n |
| 5 | implementation | mint the Story through `bmad-agent-po` (its `tickets.toml` entry; the Story file is written when the entry is pulled) | `tickets.toml`, then `story-<slug>.md` |
| 6 | implementation | build in a worktree; land by PR | code |
| 7 | implementation | Story `done`; once the CAP's covering Stories are done and its success is met, its `(ready <date>)` becomes `(shipped <date>)` (`scripts/capability_id_map.py --ship`, § 4); Dream log entry | plan or result file → capability id map → Dream |

No step is skipped for a "small fix" (AGENTS.md § *Dream-first workflow*). Steps 3 and 4 may be no-ops (recorded as
such in the memlog), never absent.

## 4. Statuses — acts that completed, one enum per tier

| Tier | Enum (closed) | The living value |
|---|---|---|
| Dream | `dreamt · pitched · specified · realized · archived` | station Dream = **`specified`** |
| Spec (initiative ticket) | `in-progress · done · dropped`, the ticket tree's container statuses | station initiative = **`in-progress`**: it stays so, `done` belonging to its epics, its Stories and its capabilities (CHNSTN-CAP-6) |
| Story (plan or result file) | `draft · ready-for-dev · in-progress · in-review · built · done · blocked · dropped`; a Story with no plan or result file reads `backlog` on the board where it has a Story file, and `planned` where it has none | a build ends at `built` and marshal marks `done` (operator ruling 2026-12-06 (b)); never flip a `blocked` one without the operator (AGENTS.md § *Policy*) |

**CAP markers — three, closed** (operator ruling 2 of the 2026-11-10 second addendum,
`docs/dreams/pyforge-unifying-strategy.md` § Realization log). A capability carries exactly one: `(ready <date>)` until
its success is met, `(shipped <date>)` once it is, and `(retired <date>[: <reason>])` for a capability whose artifact
is deleted, whose one-time campaign is closed, or which was never built and is carried by no live `blocked` or `backlog`
Story (ruling 4 of the same addendum). A retired id is never reused, and its line stays in the ticket, so that every
citation of it resolves. A marker may take qualifiers, each after a semicolon inside the parentheses:

- `; not met: <clause>, DW-<id>` — a clause of the success still unmet, and the deferred-work row that holds it;
- `; operator act open, DW-<id>` — the capability waits on an act only the operator can take;
- `; superseded by CAP-n` — another capability of the same Spec carries it.

No other marker exists: a never-built capability reads `(retired <date>: never built)`.

**Where the marker is written, and what moves it.** It is the `marker` field of the capability's row in
`docs/foundry/capability-id-map.yaml`. `scripts/capability_id_map.py --append-row` writes a new capability's row, with
the marker its ticket line holds or else `(ready <today>)`. `scripts/capability_id_map.py --ship` moves a marker from
`(ready <date>` to `(shipped <today>` and keeps the text after the date.

It reads the capability's covering Stories: the entries of the live ticket tree, of any initiative, whose `covers`
names it, or names a requirement whose line in an initiative ticket names it after its arrow (`← <PREFIX>-CAP-<n>`).
It refuses, and writes nothing, for a capability with no covering Story, for one with a covering Story that is not
`done`, and for a marker that is not `ready` or that says `not met` or `operator act open`. `steward cutover plan
--check` reports, as `stale-ready-marker`, a marker `--ship` would move. A done Story does not prove that the success
clause is met, so read the clause before the marker moves; where a part of it is unmet, the `not met` or `operator act
open` qualifier is written into the row's `marker` by hand (`docs/how-to/one-chain-station-ops.md` § 2, step 6).

**One ladder, in the plan or result file** (operator rulings 2026-12-06 (a) and (b)). The statuses are the `STATUSES`
of `_bmad/method/scripts/tickets.py`. Marshal reads what each one means from its one table,
`src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/ticket_status.py`. At a landing marshal marks the Story
`done` through the ticket script
(`src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_land.py`, `mark_plan_done_on_origin_main`).

Coupling: Dream `specified` ⇔ its Spec at `ready` or beyond (README), which a station ticket at `in-progress` counts as
(`guild-roster.json` `spec_statuses_ready_or_beyond`). A shipped capability ≠ a Story `done` ≠ a Dream `realized`. A
station Dream never reads `realized` and a station ticket never reads `done`: those are CAP-, Story- and epic-level
facts (CHNSTN-CAP-6).

## 5. Names — one form per concept

| Concept | Form | Source |
|---|---|---|
| Station, long | `pyforge-<s>` — paths (`_bmad-output/program-pyforge/tickets/initiative-pyforge-<s>/`, `_bmad-output/projects/pyforge-<s>/`), packages, pixi envs (`-e pyforge-<s>`), the BMAD project slug (`BMAD_ACTIVE_PROJECT`, operator ruling 2026-12-07 (ao)) and `marshal … --project` | vocabulary |
| Station, short | `<s>` — `owner:`, prose, ids and the `--project` of `scripts/deferred_work_intake.py` | vocabulary |
| Station token | `<s>` — the short name, **the same token** in CLI, URL, distribution, skill, persona and ids; uppercased inside an id (`DW-MARSHAL-n`) | steward spine § Station token |
| Product | its unit, package, command and folder take one name, the one `docs/governance/canonical-names.toml` gives it | Names |
| Epic | `epic-<slug>/epic-<slug>.md`, listed as `[[epic]]` `id = E` in the initiative's `tickets/tickets.toml` | operator ruling 2026-12-06 (a) |
| Story | an `[[entry]]` of the epic's `tickets/tickets.toml`, cited `E.S` | operator ruling 2026-12-06 (a) |
| Ledger key | `ledger_key`, `<E>-<S>-<slug>`, the key merge subjects and run records name a Story by | operator ruling 2026-12-06 (a) |
| Station Spec | `initiative-pyforge-<s>/` with `initiative-pyforge-<s>.md` and `.memlog.md` | CHNSTN-CAP-3 |
| Story file | `story-<slug>.md`, where the entry was pulled; `story-<slug>-plan.md` or `story-<slug>-result.md` holds the status, with or without it | operator ruling 2026-12-06 (a) |
| PRD / spine folder | `prd-pyforge-<s>-<created>/`, `architecture-pyforge-<s>-<created>/` in the station's initiative folder — one per station; `updated:` moves, the folder does not | AGENTS.md § *Dates, tags and versions* |
| Detector task | `<noun>-check` (pixi task), finding `check=` is a kebab code, never a package name | vocabulary |
| Memlog entry type | `event · decision · note · capability · constraint · change · question · assumption · direction · non-goal · correction · provenance · success` | the live enum |
| Commit subject | Capitalized sentence, no trailing period; `type(scope):` only under `recipes/` and the CFE changelog | vocabulary |
| Dates vs versions | `YYYY-MM-DD` in names and frontmatter; `YYYY.M.D` CalVer where a version is by date | AGENTS.md § *Dates, tags and versions* |

## 6. Identifiers — one family per job

| Job | Family | Scope | Source |
|---|---|---|---|
| Spec capability | `<PREFIX>-CAP-n` | per Spec unit, its prefix from `docs/foundry/capability-id-map.yaml` | CHNSTN-CAP-3; operator rulings 2026-12-07 (aj) and (be) |
| Product requirement | `FR-n`, `NFR-n` — or a lettered NFR family `NFR-<L>n` where a PRD groups its NFRs (marshal `NFR-C2`, warden `NFR-S8`); the one grammar is `N?FR-[A-Z]?\d+(\.\d+)*`, always hyphenated; what is forbidden is mixing `NFR-n` with `NFR-<L>n` in one PRD or spelling an id outside the grammar (`NFR-R3a`, `NFR-P-warm`) | per PRD; each `← <PREFIX>-CAP-m` naming the defined CAP(s) it realizes (FR) or bounds (NFR), and nothing else (§2, §12) | CHNSTN-CAP-5 |
| Requirement line | `<PREFIX>-REQ-n (FR-m)` in the initiative ticket, the requirement as one EARS clause | per Spec unit | operator ruling 2026-12-18 (dl) |
| Architecture decision | `<spine>:AD-n`; a bare `AD-n` stands only where it means the citing project's own spine, in its planning prose and in its package's source (the two kernel packages take marshal's) | per spine | steward spine; `ad-citation-check` holds prose and station source. It reports a bare number the home spine lacks and a qualified tag that does not resolve; a bare number two spines both define is caught only by reading |
| Story | `E.S` | per station | vocabulary |
| Deferred work | `DW-<STATION>-<n>` — **one** family, station token | per station | vocabulary. The ledgers hold further families (`DW-doctor-89-3`) |
| Open question | `OQ-n` | per Spec, closed in frontmatter with the ruling; an initiative ticket also holds `Open question:` lines in its Notes (`DW-doctor-89-3-7`) | live |
| Detector invariant | `INV-<letter>` | per detector | live |
| CFE gotcha | `G-nn` | recipe domain only | CFE skill |
| Station rule / finding id | `<STATION>-<n>` — **one** family per station; the code holds longer families (`MRS-DISP-`, `HER-`, `GATE-`), and a module takes the one family when it is next touched (`DW-doctor-89-3-7`) | per station | Spec Constraint *Eventual consistency* |

**Ids the code cites** (Spec Constraint *Eventual consistency*). The planning artifacts re-key in the fold PR; a code
citation re-keys when its module is next touched, with a memlog line. A planning artifact never waits on code to
conform.

## 7. What a fold PR must show (the checklist the operator does not write)

1. Re-key map committed: `rekey-<date>.md` in the station's initiative folder, one line per old → new key (Stories,
   CAPs, DW ids, rule ids).
2. The station's initiative ticket carries a line for every capability; its `covers-dreams:` lists the Dreams it
   covers; each capability has its row in `docs/foundry/capability-id-map.yaml`.
3. Companions (inventories, whitepapers, audit methods, verification records, playbooks) are *record*, not derived
   bodies; one moves only with a memlog line naming its new path (lesson 15).
4. Every folded Dream's whole body is in a dated section of the station Dream, verbatim, with its headings demoted one
   level. No `Consolidated into` banner (§11).
5. The ticket tree: epic and Story ids sequential, renumbered through the map — zero `done → not-done` transitions.
6. Story, plan and result files named by their slug, with zero spelling divergences. `deferred-work-ledger.md` rows
   citing a renamed file are **re-pointed through the map** (`source_spec:`, `location:`) — never re-ingested with
   `deferred_work_intake.py --fix`, which appends a duplicate row per fingerprint (lesson 16).
7. PRD re-derived; every FR cites a CAP (`fr-without-cap` green).
8. `dream-chain`, `dreams-hygiene`, `chain-completeness`, `spec-surface`, `story-status`, `ledger-regression`,
   `status-body-consistency`, `chain-sprawl`, `deferred-work`, `bmad-drift` — all green on the PR head, **proved by a
   local `detectors-ci` run** (AGENTS.md § *Running and verifying*).
9. An entry in the steward initiative's `.memlog.md` naming the folded Spec (CHNSTN-CAP-7).

## 8. Order of stations

One station at a time, or several in parallel with one worktree each. Shared files are written by one lane (§ 9). A
capability of the Guild chain is never folded into a station.

## 9. Lock, mop, exemption — when a fold PR runs (CHNSTN-CAP-10)

**Read this before opening a fold PR.** 1:1 is the **lock**, not a periodic fleet fold.

| Verb | Meaning |
|---|---|
| **lock** | Dream-append-first + `chain-sprawl-check`. Day-to-day is §3. |
| **exemption** | New Dream file or Spec only with `fold-exemption:` from `guild-roster.json` `fold_exemptions`. |
| **mop** | §7 fold PR only when unexempted satellites already reached `main`. One station, one PR, `fold/<s>`. |

An unexempted satellite on a PR is rewritten to a dated station-Dream section plus a station CAP; drop the extra file.
Parallel agents: one worktree per station; serialize shared memlogs, `fr-baseline.json`, and `capability-ledger.yaml`;
merge `--merge` one at a time. Environment: `pixi run -e pyforge-guild`. Name the project per call,
`BMAD_ACTIVE_PROJECT=pyforge-<s>` (AGENTS.md § *Dream-first workflow* item 6; operator ruling 2026-12-07 (ao)). This
page is the checklist — not a harness-specific workflow.

## 10. Rules for folds in parallel

- A station's fold does not write the guild's memlog, the steward initiative's, or `chain_sprawl_baseline.py --prune`
  (lesson 31): one leftover PR does, after the stations.
- A `surface:` list is one flow list on one line; do not quote `src/**` (lessons 24, 32).
- `deferred_work_intake.py --fix` never runs in a fold (lessons 16, 27, 33).
- A capability's text moves verbatim into the companion before its line is written (lessons 19, 35).
- The capability-ledger rows of every new CAP land in the same pass (lesson 39), and a spine keeps one `updated:` key
  (lesson 40).
- `pixi.lock` and `pixi.toml` stay on their owning Specs (lessons 25, 28, 43, 44). No `recipes/` path is in a fold PR.

## 11. The tree holds the present (operator ruling 2026-12-26)

No folder keeps what is out of use: git holds the past. A Dream, Spec text, Story file or page whose subject is gone
leaves the tree in the pull request that removes the subject.

- **A fold is complete before the file goes.** The satellite's whole body is in a dated section of its station Dream
  first (§ 7 item 4); then the file is deleted and every path that named it is repointed or removed.
- **A capability whose subject is gone is retired, never deleted** (§ 4): its line, its companion section and its row
  stay, each saying what is gone.
- **A name has one spelling.** `docs/governance/canonical-names.toml` gives each name and the terms no tracked file
  holds; `canonical-names-check` fails on a match.
- `docs/intake/` keeps only its README, because the inbox rule stays.

## 12. Requirements derive from capabilities (CHNSTN-CAP-5)

**The rule.** A requirement (`FR-n`, `NFR-n`, or a lettered NFR family) cites one or more *defined* CAPs and nothing
else. `← <PREFIX>-CAP-m` resolves against a capability's *definition* line, the requirement line of any initiative
ticket; a cite with no prefix is `fr-cap-unresolved`, reason `unprefixed` (doctor Story 83.3). A Spec Constraint is
realized by an AD that names the Constraint by its bolded lead; a Constraint that promises a user- or operator-visible
guarantee is minted as a CAP through `bmad-agent-po` (the Constraint is its provenance) and requirements cite that CAP;
a line that only says how something is built is not a requirement and goes in the PRD's *Constraints and Guardrails*
section naming its AD. Arrows are traced from the cited CAP's intent and success, never numbered in sequence.

**Why.** The capability ledger (`docs/foundry/capability-ledger.yaml`) routes only capabilities, so a requirement
sourced from a Constraint has no rebuild or retire decision anywhere. Constraints have no stable id, so a quoted-text
arrow breaks on the first rewording; an AD naming a Constraint by its bolded lead is prose provenance, checked at
review, and rewording that lead updates the AD in the same change. CHNSTN-CAP-7 names FR ← CAP as B's starting
discipline.

**The ruling it records.** Operator, 2026-10-26: *"yes forbid it — single pr for all stations / all open items for
pyforge stations and aligned to unifying strategy / cutover"*.

**NFRs.** An NFR cites the CAP(s) it bounds. The lettered family is sanctioned (§6). The NFR lines that cite none yet
are rows of `docs/governance/fr-baseline.json` and leave it as each station's Story lands.

**One writer.** `docs/governance/fr-baseline.json` changes only through `scripts/fr_baseline.py`, never by hand:
`--prune` is the routine verb and only removes entries; the file grows only through that script's one-time acts
(`--snapshot-findings`, and `--project pyforge-<s>` at a station's fold PR). Once `findings` exists,
`--snapshot-findings` prints the keys it would add and remove and refuses without `--force`; `--project` prints the
same delta and refuses an addition without `--force`; only a review that names each added key in the PR justifies
`--force`. The script records each key it adds, with the HEAD it ran at, in the file's `forced` list. The guard is
doctor Story 50.2's: `fr-without-cap` reads the file at the merge-base of `HEAD` and `refs/remotes/origin/main`, and a
`projects` id or `findings` key added since that no `forced` record names is `fr-baseline-grown` (FAIL) — an `owners`
row, written by hand, never admits one. A base it cannot read (no `refs/remotes/origin/main`, a shallow clone, the file
absent there) is `fr-baseline-base-unread` (WARN), never a FAIL.

**Enforced, not asserted.** `fr-without-cap` (doctor DOCTOR-CAP-92, Story 50.1) fails, on new findings against a
baseline that only shrinks: a post-date requirement with no CAP; a non-CAP arrow (`fr-cites-non-capability`); a cite
that resolves to no definition line (`fr-cap-unresolved`); an unhyphenated id (`fr-id-unhyphenated`); an id spelled
outside the grammar (`fr-id-malformed`); a second definition of an id in one PRD (`fr-duplicate-id`); and a counted
run — four or more consecutive requirements whose CAP number steps with the requirement number while their titles
share no word with the CAPs' (`fr-counted-run`). It fails, too, a baseline key added by hand since the merge-base
(`fr-baseline-grown`), and warns when that base cannot be read (`fr-baseline-base-unread`). A title-overlap score is
advisory only. The same rule travels as `persistent_facts` in `_bmad/custom/bmad-agent-pm.toml`,
`_bmad/custom/bmad-agent-po.toml` and `_bmad/custom/bmad-agent-architect.toml`, and as the `fr-arrow` review lens of
`_bmad/custom/bmad-agent-dev.toml`.
