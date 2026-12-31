---
title: The chain standard — one page, every station, both roots
type: companion
spec: one-chain-per-station
status: ready
created: "2026-09-16"
updated: "2026-12-24"   # AMENDED 2026-12-24 (steward Story 179.1, on the operator's choice of that date, "Tool plus check"): § 3 step 7 and § 4 name what moves a capability's marker to `shipped`, `scripts/bmad_v7_fold.py --ship`, and what finds one left behind, `steward cutover plan --check`. Prior the same day: AMENDED 2026-12-24 (doctor Story 89.3, under the operator's ruling of 2026-12-24 'All four now'): the page points at the BMAD v7 tree. § 1 draws the program tree; §§ 0 to 7, 9, 11 and 12 name the v7 ticket, memlog, epic, Story, plan and result file, and skills and scripts that resolve, beside the v6 names they replaced; a capability is cited by its prefixed id; § 4 states the station status that CHNSTN-CAP-6 states since that day; § 6 records that 33 deferred-work families were not re-keyed. After that Story's review, the same day: § 4 says a capability's marker is written in the capability id map; §§ 0, 1, 2, 3 and 5 say an entry need not have a Story file; §§ 1 to 4, 6, 7, 11 and 12 state further facts as the tree held them; `DW-doctor-89-3-5` to `DW-doctor-89-3-10` record rules it did not meet. Prior 2026-11-11: AMENDED 2026-11-11 (steward Story 120.3, on the operator rulings of 2026-11-10): § 0's A, B row says B is the root A's capabilities are rebuilt on and A writes until the flip; its Frame row says B rebuilds from Dream plus memlog and the re-derived Spec, a Frame being a pointer; § 4 gains the third CAP marker (retired <date>[: <reason>]) and three semicolon qualifiers. Prior "2026-11-05": AMENDED 2026-11-05 (EGM audit 2026-11-05 RUL-C-F3, RUL-C-F4, RUL-C-F7, marshal Story 113.18): § 4 names the feed words, § 11 step 2 says where a live companion goes, § 12 scopes the no-stable-id reason. Prior 2026-11-01: AMENDED 2026-11-01 (EGM audit, marshal Story 113.7; operator rulings 2026-11-01): § 0 terms and provenance; CAP date markers (ready <date>)/(shipped <date>), qualified spec-<x>:CAP-n cites and success clauses that name their command and exit code (§§ 1-4); the story-spec ladder (§ 4); station long and short forms (§ 5); B named rxm7706/python-foundry; § 11 item 3 dated done; counts read at their amendment; fr-baseline.json's one writer (§ 12). Prior "2026-10-26": AMENDED 2026-10-26 (CAP-5): a requirement cites defined CAPs only — §2, §6 (NFR families), §12 (the ruling and the arrows it reverses). Prior "2026-09-17"
---

# The chain standard

**Read this, not the history.** One station has one chain. Every name, status,
id and folder below is *the* form; a fold PR conforms its station to this page
in full, and a new artifact anywhere in the fleet conforms on the day it is
minted. Where this page and an older artifact disagree, this page wins and the
artifact moves (Spec Constraint *Precedence*). Each rule names the ruling it
comes from — nothing here is new vocabulary; it is the existing rulings with
their grandfathering removed (operator, 2026-09-16: *"don't make the operator
think"*).

Applies to `local-recipes` (A) now and to B, `rxm7706/python-foundry`, on cutover (Spec CHNSTN-CAP-7).

---

## 0. Terms and provenance

Each term this page uses, defined once (operator ruling 2026-11-01). A count on
this page is the figure read at the amendment that wrote it — the 2026-09-16
rebase unless its section is dated otherwise — never a live figure; measure
again before relying on one.

| Term | Meaning |
|---|---|
| Station, Smith | The eight stations: atlas, doctor, herald, marshal, mason, scribe, steward, warden. *Smith* is the brand word for a station's agent (Charter § *The Lexicon*). A station has a long and a short form; § 5 says which a place takes. |
| Charter | The constitutive Dream `docs/dreams/pyforge-charter.md` and its Spec `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/`; *Charter §n* is a numbered section of that Dream. |
| Spec | The contract a Dream is built against. Since the move to BMAD v7 it is an initiative ticket, a station's `initiative-pyforge-<s>.md` or the guild's (operator ruling 2026-12-06 (a)); it replaced the v6 Spec folder and its Spec file, which are archived under the initiative's `archive-v6/`. Its requirement and invariant lines change only through `bmad-agent-po`, which records the decision in the ticket's `.memlog.md` first (ruling 2026-12-06 (n)). |
| Program, initiative, epic, Story | The ticket tree under `_bmad-output/program-pyforge/`: one program, an initiative for each station and one for the guild, each with its epics, each epic with its Stories (operator rulings 2026-12-06 (e) and 2026-12-07 (ai)). `_bmad/method/scripts/tickets.py` reads it. |
| Plan, result file | Where a Story's status and build record sit, in its epic's `tickets/` folder beside `tickets.toml`: `story-<slug>-plan.md` from an earlier build, `story-<slug>-result.md` from a v7.3.0 build. The Story is its `[[entry]]` in `tickets.toml`; its Story file is written when the entry is pulled (`tickets.py pull`). |
| `CAP-n` | A capability in a Spec: an intent and a success clause. Everything below the Spec cites one (§ 2). Since the move to BMAD v7 a capability is a requirement line `<PREFIX>-CAP-n` of an initiative ticket, with its intent and success under the same heading in the initiative's capabilities companion. The prefix names the Spec (`docs/foundry/capability-id-map.yaml`) and a citation is written with it (operator rulings 2026-12-07 (aj) and (be)); `CAP-n` on this page means that id. |
| `FR-n`, `NFR-n` | A functional or non-functional requirement in a station PRD; each cites the CAPs it realizes or bounds (§ 2, § 6, § 12). |
| `AD-n`; `canopy:`, `pap:`, `fnd:` | An architecture decision in a spine, cited with its spine prefix: `canopy` for steward's spine (the Canopy, the platform's modular monolith), `pap` for the platform host's (python-agent-platform), `fnd` for the foundry cutover's (folded into the steward spine on 2026-09-08). |
| A, B | A is `rxm7706/local-recipes`, this repository; B is `rxm7706/python-foundry`, the root A's capabilities are rebuilt on, each by its capability-ledger mode. A writes every Dream, Frame, Spec and the capability ledger until the operator flips `pyforge.cutover_root`; the flip moves the writer lock, and A is never archived (operator ruling 1 of 2026-11-10, `docs/dreams/pyforge-unifying-strategy.md` § Realization log). |
| Frame | The Intelligence Hub's word for a scoped, versioned text artifact that carries context and policy (`docs/dreams/pyforge-steward.md`, *The whitepaper, distilled* § 4.3). B rebuilds from Dream plus memlog and the re-derived Spec; a Frame is a pointer to that seed, not a seed (operator ruling 1 of 2026-11-10). |
| CFE | The `conda-forge-expert` skill (`.claude/skills/conda-forge-expert/`), which owns recipe semantics. |
| Twin | Retired at the move to BMAD v7. It was the tracked sprint ledger that `sprint-ledger-sync` (`scripts/promote_sprint_status.py`) generated from the gitignored Tier-3 sprint feed. A Story's status is now in its plan or result file (§ 4). Each station's last ledger is kept as `archive-v6/sprint-status-ledger.yaml` under its initiative. |
| Tier 0, 2, 3 | Dream; Spec and planning; execution output (AGENTS.md § *The tiers*). Tier 1, the legacy intake specs under `docs/specs/`, was retired on 2026-10-10 (§ 11 item 3). |
| The rebase | The one-time fold that brought each station to one chain: the marshal pilot on 2026-09-16, the other seven stations on 2026-09-17. "Retired at the rebase" means retired then. |
| Path B | A station persona that acts only through the `pyforge <station> …` grammar and its `POST /stations/<station>/mcp` face (`UNIFY-CAP-16`). |
| Lane 1 | The Wagtail CMS at `/`, the platform's front door. Lane 2 is the station portals at `/stations/<name>/` (`docs/explanation/pyforge-estate-overview.md`). |

**Where a citation resolves.**

- *Lesson N*: the numbered fold lessons in this folder's
  `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/.memlog.md` (its 2026-09-16 and
  2026-09-17 `note` entries).
- *Vocabulary CAP-n*, and *Q14* (that Spec's open question 14): the absorbed
  `spec-vocabulary-one-name-one-job`, whose pointer and memlog are under
  `archive/_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-vocabulary-one-name-one-job/`.
  Its capabilities live on as `STEWRD-CAP-132` to `STEWRD-CAP-138` of steward's initiative ticket. Each one's
  `← spec-vocabulary-one-name-one-job CAP-n` provenance is the `provenance` of its row in
  `docs/foundry/capability-id-map.yaml`, and the arrows themselves are in the archived copy of steward's Spec,
  `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/specs/spec-pyforge-steward/SPEC.md`.
- *Spec CAP-n*: the `CHNSTN-CAP-n` lines of this folder's Spec,
  `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md`.
- *README*: `docs/dreams/README.md`, the Dream status vocabulary.
- *Roster*: `docs/governance/guild-roster.json` (`fold_exemptions`, `session_denials`).

## 1. The hierarchy — one of each, per station

```
docs/dreams/pyforge-<s>.md                        Dream        status: specified   (forever)
_bmad-output/program-pyforge/                     the planning store (Tier 2)
  program-pyforge.md                              program      the eight station initiatives and the guild's
  tickets/
    tickets.toml                                  one [[initiative]] for each
    initiative-pyforge-<s>/                       one per station; the guild's is initiative-pyforge-guild
      initiative-pyforge-<s>.md                   Spec         status: in-progress (forever); lines <PREFIX>-CAP-n
      .memlog.md                                  memlog       the append-only decision record
      capabilities-pyforge-<s>/
        capabilities-pyforge-<s>.md               companion    each capability's intent and success
      prd-pyforge-<s>-<created>/
        prd-pyforge-<s>-<created>.md              PRD          FR-n  ← <PREFIX>-CAP-m  (traced, never numbered)
      architecture-pyforge-<s>-<created>/
        architecture-pyforge-<s>-<created>.md     spine        AD-n  (prefixed: canopy:AD-n, pap:AD-n, fnd:AD-n)
      deferred-work-ledger.md                     ledger       DW-<STATION>-<n>
      archive-v6/                                 the v6 epic list, sprint ledger and Specs, as archived
      tickets/
        tickets.toml                              one [[epic]] each, in build order
        epic-<slug>/
          epic-<slug>.md                          epic         Epic E
          epic-<slug>-retrospective.md            retrospective  where one was written
          tickets/
            tickets.toml                          one [[entry]] for each Story, cited E.S
            story-<slug>.md                       Story file   its requirements, once the entry is pulled
            story-<slug>-plan.md                  plan         an earlier build's status and record
            story-<slug>-result.md                result file  a v7.3.0 build's status and record
_bmad-output/projects/pyforge-<s>/implementation-artifacts/    Tier 3: gitignored, never tracked
```

A station's research, briefs, test design and other planning documents sit in its initiative folder beside these;
brainstorm sessions sit in `_bmad-output/brainstorming/`.
The guild's initiative has no PRD, no spine and no deferred-work ledger. The tree replaced the v6 layout of one planning folder per project,
with a Spec folder, an epic list and a sprint ledger (operator rulings 2026-12-06 (a) and (e)).

Plus **declared seams** (Spec CHNSTN-CAP-3): a Spec that survives the fold
is named by its slug in the frontmatter of the initiative ticket that holds it,
with `fold-exemption: cross-station-seam`. Today: marshal's
`pyforge-core` and `pyforge-testing-charter`. Plus the **Guild chain**,
the guild's initiative, `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/`, for the constitutive Dream
and gates that judge every Smith (Charter §5 as amended 2026-09-14; operator ruling 2026-12-07 (ai): it holds the
four governance Specs). Plus **marshal's factory-doc set** (operator ruling 2026-10-26, the one-chain re-audit):
`_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/PRD.md`, its
`architecture-pyforge-marshal.md` (the v6 architecture file) and four `architecture-<part>.md`, each in a folder of
its name, `integration-architecture.md` and `validation-report-PRD.md` — the whole-factory rebuild
contract the PRD's own § 0 decomposes across five stations, not a chain PRD: no
`FR-n`, never read by `fr-without-cap`, governed by `bmad-drift` and
`_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/SYNC-RUNBOOK.md`, and never moved into
a `prd-*` folder (marshal's planning README § *Deliberate asymmetries*).

**Everything else is a section, a CAP, or a Story** — never a new Dream file or Spec.
Record files are not new chain artifacts and stay permitted: the fold's re-key map
(`rekey-<date>.md` in the initiative folder, §7 item 1), a PRD's `addendum.md` (§2), and a
Spec's companions (§7 item 3).
A new `docs/dreams/*.md` file, or a new Spec slug under an initiative ticket's `owner-dream`,
needs `fold-exemption:` from
`{different-owner, different-lifecycle, cross-station-seam, governance}`
(Spec CHNSTN-CAP-1); `chain-sprawl-check` refuses the rest (CHNSTN-CAP-2).

## 2. The relations — every arrow points up

```
Dream § dated section → <PREFIX>-CAP-n → FR-n → AD-n → Story E.S → [Story file] → plan or result file → code
       (why)                (what)       (PRD)  (how)    (work)      (contract)            (state)
```

The Story file and its plan or result file replaced the v6 ledger key and story spec. The brackets mark the file an
entry need not have.

- A **CAP** cites the Dream section it realizes, in a `capability`
  entry of the initiative's `.memlog.md` (the capabilities minted since 2026-12-19 were recorded as
  `decision` entries instead, `DW-doctor-89-3-8`). It reads `(ready <date>)` until it is met and
  `(shipped <date>)` once it is (operator ruling 2026-11-01), in the `marker` field of its row in
  `docs/foundry/capability-id-map.yaml` (§ 4).
- A CAP's **success** clause names the command or test that proves it and the
  exit code that proves it, and that command fails when the capability is
  absent (operator ruling 2026-11-01; rule text only — no detector checks it
  yet).
- A citation of another Spec's capability is always qualified
  (operator ruling 2026-11-01). Since the move to BMAD v7 the qualifier is
  the Spec's prefix, `<PREFIX>-CAP-n`, which replaced `spec-<x>:CAP-n`
  (rulings 2026-12-07 (aj) and (be)).
- A **requirement** (`FR-n`, `NFR-n`) cites one or more *defined* CAPs —
  `← <PREFIX>-CAP-m`, a requirement line of any initiative ticket — and
  nothing else: never a Spec Constraint, a Charter clause, an AD or a
  decision id (Spec CHNSTN-CAP-5 as amended 2026-10-26; `fr-without-cap`; §12).
  The arrow is traced from the cited CAP's intent and success, never
  numbered in sequence.
- A Spec **Constraint** reaches code through an **AD** that names the
  Constraint by its bolded lead and the CAPs it bounds. A Constraint that
  promises something a user or operator can see is minted as a CAP through
  `bmad-agent-po`, with the Constraint as provenance, and requirements cite that
  CAP. A PRD line that only restates HOW is not a requirement: it lives in
  the PRD's *Constraints and Guardrails* section (or `addendum.md`) as prose
  naming its AD.
- An **AD** cites the FR/CAP it decides for.
- A **Story** is a `tickets.toml` entry whose `covers` names the capability
  and requirement ids it serves; that replaced the v6 story heading's `FR:`
  line and its CAP range. The `AD:` line has no key of its own: the ticket
  template names an AD in an entry's `references`. INV-A now holds that every
  capability line is covered by an epic or an entry (`chain-completeness`).
- A **Story file**, `story-<slug>.md`, holds the Story's requirements and
  joins its entry by `id`. The entry is the Story: `tickets.py pull` writes
  its file, and an entry need not have one (75 of 2,387 had one on
  2026-12-24). A plan or result file holds the status. They replaced the
  story spec and the ledger key.
- **Downward references are provenance only** — a memlog line or the fold
  PR's re-key map — never a live pointer a detector must keep green.

## 3. The sequence — the four BMAD phases, in order, per change

| # | Phase | Act | Artifact that moves |
|---|---|---|---|
| 1 | analysis | append a dated section to the station Dream | `pyforge-<s>.md` |
| 2 | analysis | append the initiative's memlog; write the requirement line through `bmad-agent-po` | `.memlog.md` → the initiative ticket's `<PREFIX>-CAP-n`, its companion and its id-map row (`scripts/bmad_v7_fold.py --append-row`) |
| 3 | planning | re-derive the PRD; new FR cites its CAP | `prd-pyforge-<s>-<created>.md` FR-n |
| 4 | solutioning | append an AD only if the *how* changed | spine AD-n |
| 5 | implementation | mint the Story through `bmad-agent-po` (its `tickets.toml` entry; the Story file is written when the entry is pulled) | `tickets.toml`, then `story-<slug>.md` |
| 6 | implementation | build in a worktree; land by PR | code |
| 7 | implementation | story `done`; once the CAP's covering Stories are done and its success is met, its `(ready <date>)` becomes `(shipped <date>)` (`scripts/bmad_v7_fold.py --ship`, § 4); Dream log entry | plan or result file → capability id map → Dream |

No step is skipped for a "small fix" (AGENTS.md Dream-first §5). Steps 3–4
may be no-ops (recorded as such in the memlog), never absent.

## 4. Statuses — acts that completed, one enum per tier

| Tier | Enum (closed) | The living value | Retired at the rebase, or at the move to BMAD v7 |
|---|---|---|---|
| Dream | `dreamt · pitched · specified · realized · archived` | station Dream = **`specified`** | — (`living` rejected: an ongoing state in an act-based ladder; README + roster) |
| Spec (initiative ticket) | `in-progress · done · dropped`, the ticket tree's container statuses | station initiative = **`in-progress`** — it stays so, `done` belonging to its epics, its Stories and its capabilities (Spec CHNSTN-CAP-6); each CAP reads `(ready <date>)` until met and `(shipped <date>)` once met, or `(retired <date>[: <reason>])` (below) | At the rebase: `in-progress` — 17 uses then → 0 (vocabulary CAP-1/2 said "grandfathered only, never write new"; the rebase ended the grandfathering). At the move: the v6 Spec words `draft · ready · shipped · archived · absorbed · superseded · extension-point`, which a Spec file's frontmatter held and `docs/governance/guild-roster.json` `spec_statuses` still declares; `in-progress` is the station ticket's word now |
| Story (plan or result file) | `draft · ready-for-dev · in-progress · in-review · built · done · blocked · dropped`; a Story with no plan or result file reads `backlog` on the board where it has a Story file, and `planned` where it has none | — (a build ends at `built` and marshal marks `done`, operator ruling 2026-12-06 (b); never flip a `blocked` one without the operator, AGENTS.md § Policy) | At the move: the sprint ledger's `backlog · in-progress · done · blocked · optional` (`optional` was BMAD's retrospective lattice, vocabulary CAP-3) and the story spec's own ladder, `draft · ready-for-dev · in-progress · in-review · done · blocked · superseded`; marshal reads the v6 word `superseded` as `dropped` (ruling 2026-12-07 (af)); at the conversion, a superseded spec that named a done successor took the successor's status (ruling 2026-12-10 (bm)) |

**CAP markers — three, closed** (operator ruling 2 of the 2026-11-10 second addendum,
`docs/dreams/pyforge-unifying-strategy.md` § Realization log). A capability carries exactly one
(AGENTS.md § Dream-first workflow item 2): `(ready <date>)` until its success is met, `(shipped <date>)` once it is, and
`(retired <date>[: <reason>])` for a capability whose artifact was deleted, whose one-time
campaign closed, or which was never built and is carried by no live `blocked` or `backlog`
Story (ruling 4 of the same addendum). A retired id is never reused. A marker may take
qualifiers, each after a semicolon inside the parentheses:

- `; not met: <clause>, DW-<id>` — a clause of the success still unmet, and the deferred-work
  row that holds it;
- `; operator act open, DW-<id>` — the capability waits on an act only the operator can take;
- `; superseded by CAP-n` — another capability of the same Spec now carries it.

No other marker exists: such a never-built capability reads `(retired <date>: never built)`.

**Where the marker is written, and what moves it.** It is the `marker` field of the capability's row in
`docs/foundry/capability-id-map.yaml`. An initiative ticket's capability line carries no marker, except that
some retired ones still hold a `(retired …)` note. `scripts/bmad_v7_fold.py --append-row` writes a new
capability's row, with the marker its ticket line holds or else `(ready <today>)`.

`scripts/bmad_v7_fold.py --ship <id>` moves a marker from `(ready <date>` to `(shipped <today>` and keeps the
text after the date. It reads the capability's covering Stories: the entries of the live ticket tree, of any
initiative, whose `covers` names it, or names a requirement whose line in an initiative ticket names it after its
arrow (`← <PREFIX>-CAP-<n>`). It refuses, and writes nothing, for a capability with no covering Story, for
one with a covering Story that is not `done`, and for a marker that is not `ready` or that says `not met` or
`operator act open`. `steward cutover plan --check` reports, as `stale-ready-marker`, a marker `--ship` would move.
A done Story does not prove that the success clause is met, so read the clause before the marker moves; where a part
of it is unmet, the `not met` or `operator act open` qualifier is written into the row's `marker` by hand
(`docs/how-to/one-chain-station-ops.md` § 2, step 6). The tool's `--repair` and a fold leave a marker that already
opens with a dated status.

On 2026-12-24 some capabilities carried no marker while others carried remarks the qualifiers above do not allow
(`DW-doctor-89-3-6`).

**One ladder, in the plan or result file** (operator rulings 2026-12-06 (a) and (b)). The v6 story-spec ladder
and the sprint ledger it was not mapped onto are both retired. Each station's last ledger is kept as
`archive-v6/sprint-status-ledger.yaml` under its initiative, and `scripts/promote_sprint_status.py`
(`sprint-ledger-sync`), which stays in the tree, has no v6 planning folder left to write to. The statuses are the
`STATUSES` of `_bmad/method/scripts/tickets.py`. Marshal reads what each one means, and reads the v6 words, from
its one table, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/ticket_status.py`. At a landing
marshal marks the Story `done` through the ticket script
(`src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_land.py`, `mark_plan_done_on_origin_main`).

Coupling: Dream `specified` ⇔ its Spec at `ready` or beyond (README), which a station ticket at `in-progress`
counts as (`guild-roster.json` `spec_statuses_ready_or_beyond`). Spec `shipped` ≠ story `done` ≠ Dream `realized`
(vocabulary CAP-3). A station Dream never reads `realized` and a station ticket never reads `done`: those are CAP-,
Story- and epic-level facts (Spec CHNSTN-CAP-6).

## 5. Names — one form per concept

| Concept | Form | Source |
|---|---|---|
| Station, long | `pyforge-<s>` — paths (`_bmad-output/program-pyforge/tickets/initiative-pyforge-<s>/`, `_bmad-output/projects/pyforge-<s>/`), packages, pixi envs (`-e pyforge-<s>`), the BMAD project slug (`BMAD_ACTIVE_PROJECT`, which replaced the v6 switch script, operator ruling 2026-12-07 (ao)) and `marshal … --project` | vocabulary CAP-7; amended 2026-11-01 |
| Station, short | `<s>` — `owner:`, `Source`, prose, ids, the `--project` of `scripts/deferred_work_intake.py`, and `sprint-ledger-sync --project` (a dashboard key that refuses the long form; no v6 ledger is left for it, § 0 *Twin*) | vocabulary CAP-7; amended 2026-11-01 |
| Station token | `<s>` — the short name, **the same token** in CLI, URL, distribution, skill, persona and ids; uppercased inside an id (`DW-MARSHAL-n`) | steward spine § Station token; vocabulary CAP-6 |
| Epic | `epic-<slug>/epic-<slug>.md`, listed as `[[epic]]` `id = E` in the initiative's `tickets/tickets.toml` (it replaced the v6 heading `## Epic E: <Title>`) | operator ruling 2026-12-06 (a) |
| Story | an `[[entry]]` of the epic's `tickets/tickets.toml`, cited `E.S` — human-canonical (it replaced the v6 heading `### Story E.S: <Title>`) | vocabulary CAP-6; operator ruling 2026-12-06 (a) |
| Ledger key | retired at the move: `<E>-<S>-<slug>` was machine-canonical. The reference `E.S` replaced it, and a converted entry keeps the old key as `v6_key` | vocabulary CAP-6; operator ruling 2026-12-06 (a) |
| Story file | `story-<slug>.md`, where the entry was pulled; `story-<slug>-plan.md` or `story-<slug>-result.md` holds the status, with or without it (they replaced the story spec file `spec-<E>-<S>-<slug>.md`) | operator ruling 2026-12-06 (a) |
| Station Spec | `initiative-pyforge-<s>/` with `initiative-pyforge-<s>.md` + `.memlog.md` (it replaced the v6 `spec-pyforge-<s>` folder) | Spec CHNSTN-CAP-3; operator ruling 2026-12-06 (a) |
| PRD / spine folder | `prd-pyforge-<s>-<created>/`, `architecture-pyforge-<s>-<created>/` in the station's initiative folder — one per station; `updated:` moves, the folder does not | AGENTS.md § Dates |
| Detector task | `<noun>-check` (pixi task), finding `check=` is a kebab code, never a package name | vocabulary CAP-8 |
| Memlog entry type | `event · decision · note · capability · constraint · change · question · assumption · direction · non-goal · correction · provenance · success` | live enum, 13 (the 19 malformed `(non` entries are repaired at the rebase) |
| Commit subject | Capitalized sentence, no trailing period; `type(scope):` only under `recipes/` and the CFE changelog | vocabulary CAP-7 |
| Dates vs versions | `YYYY-MM-DD` in names/frontmatter; `YYYY.M.D` CalVer where a version is by date (today the estate's own date-versioned recipes; packages declare `0.1.x`, skills are semver) | AGENTS.md § Dates |

**The 53 story-spelling divergences vocabulary CAP-6 left in place are gone at
the rebase** — every renumbered story is minted through the one function, so
heading, key and filename agree for all 1,445 stories at this amendment, not
only new ones.

## 6. Identifiers — one family per job

| Job | Family | Scope | Source |
|---|---|---|---|
| Spec capability | `<PREFIX>-CAP-n` (`CAP-n` before the move) | per Spec, sequential from 1, its prefix from `docs/foundry/capability-id-map.yaml` | Spec CHNSTN-CAP-3(b); operator rulings 2026-12-07 (aj) and (be) |
| Product requirement | `FR-n`, `NFR-n` — or a lettered NFR family `NFR-<L>n` where a PRD groups its NFRs (marshal `NFR-C2`, warden `NFR-S8`); the one grammar is `N?FR-[A-Z]?\d+(\.\d+)*`, always hyphenated; the letters are sections of the one lettered family (marshal's R, A, P, C, S, M, O), and what is forbidden is mixing `NFR-n` with `NFR-<L>n` in one PRD or spelling an id outside the grammar (`NFR-R3a`, `NFR-P-warm`) | per PRD; each `← <PREFIX>-CAP-m` naming the defined CAP(s) it realizes (FR) or bounds (NFR), and nothing else — never a Constraint, Charter clause, AD or decision id (§2, §12) | Spec CHNSTN-CAP-5 (amended 2026-10-26) |
| Architecture decision | `<spine>:AD-n`; a bare `AD-n` stands only where it means the citing project's own spine, in its planning prose and in its package's source (the two kernel packages take marshal's) | per spine | steward spine; `ad-citation-check` holds prose and, since 2026-11-26, station source. It reports a bare number the home spine lacks and a qualified tag that does not resolve; a bare number two spines both define is caught only by reading |
| Story | `E.S` | per station, sequential | vocabulary CAP-6 |
| Deferred work | `DW-<STATION>-<n>` — **one** family, station token, sequential | per station | vocabulary CAP-6 Q14 said "new ids carry the token; no retro-rename of 1,338" — the rebase ends that carve-out: topic-word families (`DW-VOCAB-`, `DW-LEDGER-`, `DW-CANOPY-`, `DW-FU-`…) re-key through the fold map. They were not re-keyed: on 2026-12-24 the ledgers hold 33 families whose ids open with letters that name no station, which `DW-doctor-89-3` tracks (doctor Story 89.3). The ids the tree mints are not of this form (`DW-doctor-89-3-7`) |
| Open question | `OQ-n` | per Spec, closed in frontmatter with the ruling | live; five of the nine initiative tickets hold `Open question:` lines in their bodies, and none holds an `OQ-n` (2026-12-24, `DW-doctor-89-3-7`) |
| Detector invariant | `INV-<letter>` | per detector | live |
| CFE gotcha | `G-nn` | recipe domain only | CFE skill |
| Station rule / finding id | `<STATION>-<n>` — **one** family per station (`MARSHAL-033`); scope is prose, not id | per station | **new at the rebase** — replaces (not yet in code, `DW-doctor-89-3-7`) the 14-prefix long tail (`MRS-DISP-`, `HER-`, `GATE-`, `SM-`, `LB-`, `BS-`, `SC-`, `FU-`, `RB-`, `PORT-`, `DC-`, `DRAIN-`, `ATLAS-`, `MEM-`) |

**Eventual consistency for code-cited ids** (Spec Constraint): at this
amendment, `MRS-*` (100 files), `GATE-*` (27), `FU-*` (22), `SC-*` (15), `ATLAS-*` (9), `DRAIN-*` (6)
are cited in `src/`. The planning artifacts re-key in the fold PR; the code
citations migrate when their module is next touched, each with a memlog line.
A planning artifact never waits on code to conform.

## 7. What a fold PR must show (the checklist the operator does not write)

1. Re-key map committed: `rekey-<date>.md` in the station's initiative folder,
   one line per old → new key (stories, CAPs, DW ids, rule ids).
2. The station's initiative ticket (it replaced the station Spec file at
   `ready`, §4) carries a line for every capability; its `covers-dreams:`
   lists every folded Dream; CAPs are sequential from 1, each with its
   `← spec-old CAP-m` provenance in its row of
   `docs/foundry/capability-id-map.yaml`.
3. Every absorbed v6 Spec folder: pointer header + its memlog + **every
   companion document it had** (a live companion goes to the station's
   initiative folder, §11 step 2). Companions (inventories, whitepapers,
   audit methods, verification records, playbooks) are *record*, not
   derived bodies; one moves only with a memlog line naming its new path
   and is never deleted. (Marshal pilot, lesson 15: this line read
   "nothing else" and 24 companions were lost to it before review.)
4. Every folded Dream's whole body is in a dated section of the station
   Dream, verbatim, with its headings demoted one level. Only then does the
   file move to `archive/docs/dreams/<slug>.md` (`git mv`, never a delete),
   and every reference to its old path is repointed. No `Consolidated into`
   banner (§11; CHNSTN-CAP-11, 2026-09-29, superseding the banner rule).
5. The ticket tree: epic ids sequential from 1, Story ids sequential within
   each epic, renumbered through the map — zero `done → not-done`
   transitions. (This replaced the v6 epic list and the regenerated ledger.)
6. Story, plan and result files renamed to their new slug; zero spelling
   divergences.
   `deferred-work-ledger.md` rows citing a renamed file are **re-pointed
   through the map** (`source_spec:`, `location:`) — never re-ingested with
   `deferred_work_intake.py --fix`, which appends a duplicate row per
   fingerprint (pilot lesson 16).
7. PRD re-derived; every FR cites a CAP (`fr-without-cap` green).
8. `dream-chain`, `dreams-hygiene`, `chain-completeness`, `spec-surface`,
   `story-status`, `ledger-regression`, `status-body-consistency`,
   `chain-sprawl`, `deferred-work`, `bmad-drift` — all green on the PR head,
   **proved by a local `detectors-ci` run**. CI's Detectors sweep is the merge
   enforcement (steward Story 241.3): a finding or a detector that could not
   run fails the Detectors job. Dedicated blocking steps still re-run the
   sources earlier rulings named. A green full `pr-preflight` and its
   receipt, the GitHub commit status `preflight-full`, are optional local evidence (pilot lesson 17).
9. An entry in the steward initiative's `.memlog.md`, which holds
   `spec-foundry-regenerate-not-fold`'s memlog since the move, naming the
   folded Spec (CHNSTN-CAP-7), before the *next* station begins.

## 8. Order of stations

marshal (pilot) → steward → herald → scribe · doctor · atlas · warden ·
mason in parallel. Mason was **not** already one Spec (lesson 30, 2026-09-17):
it took the full §7 checklist (twelve folders → `spec-pyforge-mason`
MASON-CAP-1..27). Do not steal CAPs from a folder already `absorbed-into` the
Guild chain.

## 9. Lock, mop, exemption — when a fold PR runs (CHNSTN-CAP-10)

**Read this before opening another fold PR.** After the eight station
chains exist, 1:1 is the **lock**, not a periodic fleet fold.

| Verb | Meaning |
|---|---|
| **lock** | Dream-append-first + `chain-sprawl-check`. Day-to-day is §3. |
| **exemption** | New Dream file or Spec only with `fold-exemption:` from `guild-roster.json` `fold_exemptions`. |
| **mop** | §7 fold PR only when unexempted satellites already reached `main`. One station, one PR, `fold/<s>`. |

An unexempted satellite on a PR is rewritten to a dated station-Dream
section plus a station Spec CAP; drop the extra file. Do not reset or
un-archive. Parallel agents: one worktree per station; serialize shared
memlogs, `fr-baseline.json`, and `capability-ledger.yaml`; merge `--merge`
one at a time. Environment: `pixi run -e pyforge-guild`. Never switch the
active project of a checkout; set `BMAD_ACTIVE_PROJECT=pyforge-<s>`
(AGENTS.md § Dream-first workflow item 6; operator ruling 2026-12-07 (ao)).
This page is the checklist — not a harness-specific workflow.

## 10. Parallel-fold lessons (2026-09-17, leftover shared memlog)

Station folds do **not** write this Spec's memlog, `spec-foundry-regenerate-not-fold`,
or `chain_sprawl_baseline.py --prune` (lesson 31). CHNSTN-CAP-7 for the six
parallel stations is one leftover PR. Extra checklist teeth from that wave:

- STEP 0: seed a missing Tier-3 feed from the twin; `--rekey` only while
  old keys still exist in the feed (lesson 29).
- Surface YAML: `_parse_surface` wants two-space `- ` lists, never
  column-0 dumps; do not quote `src/**` (lessons 24, 32).
- DW `source_spec` matches on-disk `specs/spec-*.md` slugs, longest-old-key
  first; never `--fix` (lessons 16, 27, 33).
- `mint_slug` strips apostrophes as well as italic `*(…)*` (lesson 34).
- Copy inline `Intent:`/`Success:` from `HEAD` before pointer rewrite
  (lessons 19, 35). Reminted CAPs live under `## Capabilities` as
  `### CAP-N —` headings (lesson 37).
- Do not stamp a `[recipes/**]` pointer that has empty `files: {}`; keep
  `surface-drift` / `exempt` (lesson 38). No `recipes/` and no
  `.claude/skills/pyforge-mason/` on a fold PR.
- Capability-ledger rows for every reminted CAP in the same pass as
  `ready` (lesson 39). Cascade spine `updated:`; never two `updated:`
  keys (lesson 40). Archive specified satellites; keep already-archived
  banners (lesson 44). *(Superseded 2026-09-29 by §11 and CHNSTN-CAP-11: a folded
  Dream carries no banner and moves to `archive/docs/dreams/` once its body
  is in the station Dream.)*
- Shared `pixi.lock` / `pixi.toml` stay on their owning Specs, not the
  station Spec (lessons 25, 28, 43–44).

## 11. One archive home (CHNSTN-CAP-11, 2026-09-29)

Everything the fleet retires goes to one place: `archive/<original path>`,
structure-preserving, so `archive/docs/dreams/foo.md` was
`docs/dreams/foo.md`. That is the rule `archive/docs/README.md` already
states. Nothing is deleted; every move is a `git mv`. No other archive
location is used: `docs/dreams/archive/` and atlas's `spec-archive/` fold
into this one. (On 2026-12-24 each initiative's `archive-v6/` also held retired v6 records, `DW-doctor-89-3-9`.)

**A Dream is live or archived, never both.** A live Dream sits in
`docs/dreams/`. An archived one sits under `archive/docs/dreams/`, and
nothing in `docs/dreams/` reads `status: archived`.

**A fold is complete before the file moves.** The satellite's whole body
goes, verbatim, into a dated section of its station Dream, with its headings
demoted one level. A doctor check confirms that the satellite's paragraphs
are there. Then the file moves and its references are repointed. Where the
body is already in the station Dream (steward's 2026-09-17 fold), the move
is all that is left to do.

**The order.**

1. Archived Dreams, one station per PR (§9's mop shape). Steward goes
   first, because its bodies are already in its station Dream.
2. Absorbed and archived Spec folders, each with its memlog and every
   companion (§7 item 3 still holds; it now holds under `archive/`). A live
   companion is carried into the station's initiative folder, and only a retired one
   goes to `archive/` (the Dream's 2026-10-27 ruling 2).
   `owner-dream:` and `covers-dreams:` are repointed in the same PR.
3. `docs/intake/`, which keeps only its README, because the inbox rule
   stays. `docs/specs/`, whose legacy tier retires once its last files are
   carried into a station chain or archived. `CLAUDE.md`'s legacy index,
   `AGENTS.md`'s Tier 1 row and doctor's `check_spec_indexed` go in the same
   PR that empties the directory. *(Done 2026-10-10, doctor Story 37.1:
   `docs/specs/` is empty and gone, its files under `archive/docs/specs/`, and
   the index, the Tier 1 row and `check_spec_indexed` went with it;
   `docs/intake/` keeps only its README.)*

**Readers follow the move.** Anything that lists Dreams (the console's
Archived column, the deck facts, scribe's compile, the sibling-drift check)
reads `archive/docs/dreams/` wherever it needs archived Dreams. Those
changes land as Stories before the first fold PR moves a file.


## 12. Requirements derive from capabilities (CHNSTN-CAP-5 amended, 2026-10-26)

**The rule.** A requirement (`FR-n`, `NFR-n`, or a lettered NFR family)
cites one or more *defined* CAPs and nothing else. `← <PREFIX>-CAP-m`
resolves against a capability's *definition* line, the requirement line of
any initiative ticket. The v6 forms `← CAP-m` and `← spec-<x>:CAP-m` (or the
space-separated `spec-<x> CAP-m`) no longer resolve: a cite with no prefix is
`fr-cap-unresolved`, reason `unprefixed` (doctor Story 83.3). A Spec Constraint is realized by an AD
that names the Constraint by its bolded lead; a Constraint that promises a
user- or operator-visible guarantee is minted as a CAP through `bmad-agent-po`
(the Constraint is its provenance) and requirements cite that CAP; a line
that only says how something is built is not a requirement and goes in the
PRD's *Constraints and Guardrails* section naming its AD. Arrows are traced
from the cited CAP's intent and success, never numbered in sequence.

**Why.** §2 and §6 already required `← CAP-m` and this page's preamble says
the artifact moves; Spec CHNSTN-CAP-7 names FR ← CAP as B's (`rxm7706/python-foundry`)
starting discipline; the capability ledger (`docs/foundry/capability-ledger.yaml`)
routes only capabilities, so a requirement sourced from a Constraint has no
rebuild/retire decision anywhere; Constraints have no stable id, so a
quoted-text arrow that a detector must resolve breaks on the first rewording
(an AD naming a Constraint by its bolded lead is prose provenance, checked at
review, and rewording that lead updates the AD in the same change); and every Constraint-cited requirement already lived as an AD in its
spine (atlas AD-16; marshal A-04, A-05, P-10, L-01).

**The ruling it records, and the rulings it reverses.** Operator,
2026-10-26: *"yes forbid it — single pr for all stations / all open items for
pyforge stations and aligned to unifying strategy / cutover"*. This
supersedes the 2026-10-25 rulings on `spec-pyforge-atlas` (memlog, Story
40.1: *"FR-15, 'Cite the constraint (Recommended)' — an FR that derives from
a Spec Constraints bullet, not a capability, names the constraint in its
arrow"*) and on `spec-pyforge-marshal` (memlog, Story 106.1: *"Cite the
constraint (Recommended)": the arrow names the constraint, e.g.
`<- Constraint "Copier is a dependency, not a framework"`*; and the round-1
review ruling for FR-101, *"CAP-15 + constraint (Recommended)"*). Those
rulings were made on a brief that did not show that each Constraint already
lived as an AD, nor the ledger and CHNSTN-CAP-7 consequences. The arrows they
produced (atlas FR-15; marshal FR-101, FR-120, FR-121, FR-125, FR-126) are
re-pointed by atlas Story 41.1 and marshal Story 108.1 (FR-125 to marshal
MARSHL-CAP-297, minted from the Constraint "Two clocks" on the Story 108.1 review —
this section's own rule applied); doctor FR-14 and FR-15, which cited
Charter §6, by doctor Story 50.1.

**NFRs.** §6 says every NFR cites a CAP; at this amendment none of the 82 NFR
lines fleet-wide did (atlas 10, marshal 33, mason 16, warden 23, as the detector
reads them), and marshal's and warden's ids are lettered (five of warden's
outside the grammar: `NFR-R3a`, `NFR-R3b`, `NFR-P-warm`, `NFR-P-cold`,
`NFR-P-concurrency`). The lettered family is sanctioned (§6); an NFR
cites the CAP(s) it bounds; the 82 enter `docs/governance/fr-baseline.json`
as the pre-rule population and leave it as each station's backfill story
lands (atlas 41.3, marshal 108.2, mason 33.2, warden 20.2).

**One writer.** `docs/governance/fr-baseline.json` changes only through
`scripts/fr_baseline.py`, never by hand: `--prune` is the routine verb and only
removes entries; the file grows only through that script's one-time acts
(`--snapshot-findings`, and `--project pyforge-<s>` at a station's fold PR).
Once `findings` exists, `--snapshot-findings` prints the keys it would add
and remove and refuses without `--force`; `--project` prints the same delta
and refuses an addition without `--force`; only a review that names each
added key in the PR justifies `--force`. The script records each key it adds,
with the HEAD it ran at, in the file's `forced` list. The guard is doctor Story 50.2's: `fr-without-cap`
reads the file at the merge-base of `HEAD` and `refs/remotes/origin/main`, and
a `projects` id or `findings` key added since that no `forced` record names is
`fr-baseline-grown` (FAIL) — an `owners` row, written by hand, never admits
one. A base it cannot read (no `refs/remotes/origin/main`, a shallow clone,
the file absent there) is `fr-baseline-base-unread` (WARN), never a FAIL.

**Enforced, not asserted.** `fr-without-cap` (doctor DOCTOR-CAP-92, Story 50.1)
fails, on new findings against a baseline that only shrinks: a post-date
requirement with no CAP; a non-CAP arrow (`fr-cites-non-capability`); a cite
that resolves to no definition line (`fr-cap-unresolved`); an unhyphenated
id (`fr-id-unhyphenated`); an id spelled outside the grammar
(`fr-id-malformed`); a second definition of an id in one PRD
(`fr-duplicate-id`); and a counted run — four or more consecutive
requirements whose CAP number steps with the requirement number while their
titles share no word with the CAPs' (`fr-counted-run`). It fails, too, a
baseline key added by hand since the merge-base (`fr-baseline-grown`, Story
50.2), and warns when that base cannot be read (`fr-baseline-base-unread`).
A title-overlap score is advisory only. The same rule travels as `persistent_facts` in
`_bmad/custom/bmad-agent-pm.toml`, `bmad-agent-po.toml` and `bmad-agent-architect.toml`
(they replaced the v6 PRD, Spec and architecture overrides), as the `fr-arrow` review
lens, now one of the `extra_review_lenses` of `bmad-agent-dev.toml`, and as
CHNSTN-CAP-7's on-ramp line for B in the steward initiative's `.memlog.md` (§7 item 9). On 2026-12-24 the pm, po and
dev overrides still wrote the v6 arrow form (`DW-doctor-89-3-2`), and the architect's still sent a Constraint to
a skill that is not installed (`DW-doctor-89-3-10`).
