---
title: One Dream, one Spec, one PRD, one architecture, one epic chain — per station
type: dream
owner: guild
status: specified
# status: 2026-09-16 — seeded `dreamt` from the operator's fleet-consolidation
# ruling the morning the token-savings fold (PRs #1382/#1383) proved the
# shape on one chain; Spec derived and flipped `ready` the same day once its
# three open questions were ruled (docs/governance/spec-one-chain-per-station/).
fold-exemption: governance   # first live use of the vocabulary this Dream mints — a
                             # Lexicon amendment cannot be a dated section of a station Dream
---

# One Dream, one Spec, one PRD, one architecture, one epic chain — per station

## The Dream

A station's plan is one chain, readable end to end from one starting point:
the station Dream says *why*, the station Spec holds every capability in one
namespace, the PRD decomposes those capabilities into requirements, the
architecture spine holds the decisions, and one `epics.md` with one ledger
holds the work. Eight such chains, plus the Guild's — Charter and unifying
strategy — for what judges all eight. An operator, an agent, or a
whitepaper opens one file per tier and has the whole station.

Today the fleet has **171 Dreams and 172 Specs** for eight stations. Three of
the five tiers are already one-per-station (PRD, architecture spine,
epics/ledger). The two that sprawl — Dream and Spec — sprawl **by rule**:
Dream-first with no exemption for gap-closure, `bmad-spec`'s one-folder-
per-slug, and Spec → Story before code compose into a new Dream + Spec pair
for every effort. Sixty-one Dreams were folded on 2026-08-08; five weeks
later the count was back at 171, with 30 Dreams and 33 Specs minted in
the week of 2026-09-07 alone. **Consolidation without a minting rule is a
treadmill.** This Dream is the rule first, the fold second.

## The two findings that shape it

- **Two requirement namespaces.** Stories cite `spec-X CAP-n` 228 times and
  `FR-n` 185 times; INV-A accepts both. Marshal's PRD carries 196 FRs and
  its 58 Specs ~290 CAPs — and the PRD is already downstream of the Specs
  (its own header records FR-182..187 "backfilled" from Specs after the
  stories shipped). The PRD is a core BMAD artifact and stays; the fix is
  the Charter's own reading — **the PRD is the Spec's decomposition, so FRs
  derive from CAPs**, never independently. Steward's PRD already carries 26
  FR↔CAP cross-references, marshal's 13; this makes the emerging habit the
  rule.
- **Mason is the finished model.** Zero open Specs. Scribe is the disease
  in miniature: twelve open Specs carrying nineteen CAPs, nine of them
  single-CAP folders.

## What it looks like when real

- **Dream-append-first.** New work is a dated section in the station Dream,
  a memlog append and a `CAP-n` on the station Spec, and a Story. A *new*
  `docs/dreams/*.md` or `specs/spec-*/` folder carries a frontmatter
  `fold-exemption:` naming a reason from a closed list — `different-owner`,
  `different-lifecycle`, `cross-station-seam`, `governance` — and a doctor
  detector (`chain-sprawl-check`) fails an unexempted new folder. This is
  compatible with the 2026-09-12 gap-closure ruling: a dated section *is* a
  Dream seed; it is not a new file.
- **Eight station chains plus the Guild's.** Per station:
  `docs/dreams/pyforge-<s>.md` (living) → `spec-pyforge-<s>` (living, one
  CAP namespace) → the existing PRD, `ARCHITECTURE-SPINE.md`, `epics.md`
  and ledger. Guild: Charter + `spec-pyforge-unifying-strategy`. Not one
  fleet chain — the Charter's ownership grammar (a Spec lives in its owner's
  project; the station dispatches its stories) is what made the token-
  savings fold work.
- **Everything folds, nothing is deleted.** Every station ends with exactly
  one Spec folder. Open Specs fold as CAP ranges via `covers-dreams:`;
  shipped Specs' CAPs re-mint into the station namespace with provenance in
  the memlog (`CAP-n ← spec-old CAP-m, shipped <date>`); the old folders
  become `absorbed` pointers that keep their memlogs — the decision record
  (5,298 entries fleet-wide) survives intact. Regenerate-not-fold is
  honored: history stays on A.
- **The station Spec is a living contract.** `shipped` belongs to CAPs and
  stories, not to a station's standing contract; the eight `spec-pyforge-<s>`
  read `ready` — "the contract binds" — and stay there (`in-progress` is a
  state, not an act; it retires from the Spec enum at the rebase). Station Dreams then
  read `specified` by the README's existing rule ("a Spec at `ready` or
  beyond") and never flip again — no fifth status; the roster's act-based
  ladder rejected `building` for the same reason it rejects `living`.
- **FRs derive from CAPs.** Every FR minted after the rule date carries its
  source CAP; the PRD is re-derived as part of each fold, not backfilled
  weeks later; `fr-without-cap` (post-rule-date only) holds it.
- **The memlog is sharded before it eats the token economy.** A station
  memlog per CAP range (or a compiled summary the derive reads first) — at
  marshal scale the single log would pass 1,100 entries and every re-derive
  would re-read it whole, the `epics.md` problem in a new coat.
- **The fold is the foundry on-ramp.** The eight folded station Specs are
  B's starting five-fields (`spec-foundry-regenerate-not-fold` CAP-5's
  "one starting contract across two git roots"); recorded in that Spec's
  memlog.

## Constraints

- No new machinery beyond one detector and one FR check. Every fold
  mechanism already exists with precedent: archive-in-place banners (14),
  `covers-dreams:` (chain.py:348), `absorbed` + `absorbed-into:` (5),
  `superseded` + `superseded_by:` (2), `bmad-spec` ID preservation and
  next-N minting, INV-A range citations, surface-overlap tolerance (Epic 42).
- **Precedence (operator, 2026-09-16): evergreen standard > historical
  accuracy > current implementation** — here, and in pyforge-foundry on
  cutover. CAPs renumber freely into the station namespace; absorbed folders
  shrink to a pointer plus their memlog; the PRD is re-derived *to* the
  standard, not reconciled to old FR numbers; where an artifact encodes the
  old shape, the standard wins and the artifact moves. **A fold is a rebase,
  not an append** (operator, same day): CAPs, epics *and stories* renumber
  sequentially from 1 across all four BMAD phases — analysis, planning,
  solutioning, implementation — with a re-key map in the PR so a `done`
  row moves as `done`. Done work keeps its status, not its number.
- **Eventual consistency.** One station PR at a time; folded and unfolded
  stations both pass every detector throughout; the sprawl check baselines
  from a dated snapshot. No flag day.
- Never hand-edit a `SPEC.md`; every fold is memlog appends + re-derive.
- The decision *record* is never deleted — memlogs and git survive every
  fold. Folders archive and point; their bodies are disposable.
- The PRD stays a BMAD artifact. It is derived, not retired.
- **Shared packages are seams, not stations.** `pyforge-core` and the
  testing kit stay marshal-owned Spec folders under `fold-exemption:
  cross-station-seam` — every station imports them and the foundry
  regenerates them as their own leaves. The Guild is not a home for shared
  code: it serves every Smith and judges none.
- Accept two known costs, named: surface drift degrades from "which Spec's
  memlog must move" to "which station's"; and every fold at marshal scale is
  a multi-day effort of real stories, not a script.
- Pilot is **marshal** (operator, 2026-09-16): 58 Specs → 1 (+2 seams),
  55 Dreams → 1 (eight already folded into `pyforge-marshal.md` on
  2026-08-08). Biggest payoff and it forces the memlog sharding on day one.
  **Then steward** (operator, same day; the eventual-consistency proof),
  **then herald**, then scribe · doctor · atlas · warden **in parallel** —
  four worktrees, one agent each. Mason is already one Spec.

## Kinships

- [[pyforge-charter]] — this amends the Lexicon's reading of Dream-first
  (Dream-append-first) and mints the `fold-exemption` vocabulary.
- [[coverage-gate-independence]] — the shape precedent: Guild-owned Spec,
  mechanism stories in doctor's `epics.md`.
- [[marshal-token-economy]] — the proof on one chain (2026-09-16: five
  Dreams and one Spec folded; `spec-marshal-token-economy` CAP-19..24;
  Epic 46).
- [[foundry-regenerate-not-fold]] · [[foundry-capability-ledger]] — the
  folded station Specs are B's starting contract (never `move`;
  `spec-python-foundry-cutover` is the cutover's own Spec); the ledger
  indexes what each station Spec absorbed.
- [[fleet-chain-completeness]] — the detector family (`chain-completeness`,
  `dream-chain`, `dreams-hygiene`) this Dream's `chain-sprawl-check` and
  `fr-without-cap` sit beside.
- [[vocabulary-one-name-one-job]] — the naming discipline the station
  namespace inherits.
- [[pyforge-unifying-strategy]] — the Guild chain's second member; already
  the de-facto fleet Spec (19 CAPs, 999 governed files, five Specs absorbed).

## Realization log

- **2026-09-16** — Seeded from the operator's ruling after the token-savings
  consolidation (PRs #1382/#1383) proved one Dream → one Spec → one epic
  chain on marshal's token-economy chain. Fleet analysis the same morning:
  171 Dreams / 172 Specs / 8 PRDs / 8 spines / 8 epic chains; 73 open Specs
  with 334 CAPs and 1,764 memlog entries; the 2026-08-08 61-Dream fold
  regrown in five weeks. Six operator rulings recorded: (1) Dream-append-
  first with a detector and a closed exemption list; (2) eight station
  chains plus the Guild's; (3) fold everything, shipped included, nothing
  deleted; (4) the PRD stays and derives from the Spec (operator: "isn't
  the PRD a required and critical artifact of the BMAD-METHOD" — yes; the
  retire option was withdrawn); (5) the fold is the foundry on-ramp; (6)
  marshal is the pilot. Next act: `bmad-spec` derives the Guild Spec under
  `docs/governance/spec-one-chain-per-station/`.
- **2026-09-16 (same day) — Spec `ready`; Dream `specified`.** The three open
  questions were ruled by delegated research (Spec memlog 26–28): **no fifth
  Dream status** — the roster's act-based ladder already rejected `building`,
  and the README's own rule yields `specified` for every station Dream once
  its Spec is `in-progress`; **`pyforge-core` is the first `cross-station-
  seam` exemption**, marshal-owned — the Charter's structural test rules out
  the Guild ("shared does not qualify"), and the foundry's own-leaf rebuild
  rules out burying the kernel contract in a marshal CAP range; **the
  Charter's only ritual is CAP-1** — no vote exists; the `guild` registration
  is the second instance of the 09-14 shape and Dream-append-first is a
  reading, not an amendment; both recorded in the Charter's memlog and
  Realization log in the same PR, enforcement gap named. Then the operator's
  governing constraint: **evergreen standard > historical accuracy >
  implementation**, eventual consistency station by station, portable to
  pyforge-foundry; **marshal first, then steward.** Then, the same hour:
  **a fold is a rebase** — renumber CAPs, epics and stories to one sequential
  current state across all four BMAD phases, re-key map in the PR — and the
  final order: marshal → steward → herald → scribe · doctor · atlas · warden
  in parallel. And the operator's widening — *"this is our chance to bring
  consistency across the fleet, for everything, including vocabulary, naming
  conventions — don't make the operator think"* — became **CAP-9, the chain
  standard**: one companion page (`CHAIN-STANDARD.md`) composing every
  existing ruling on hierarchy, relations, sequence, statuses, names and ids
  with its grandfathering removed; the rebase is when the carve-outs end
  (one mint function for all 1,445 stories, one `DW-<STATION>-<n>` family,
  one rule-id family per station, `in-progress` retired). Next act: doctor
  stories for `chain-sprawl-check` and `fr-without-cap`; the marshal fold as
  its own effort, CHAIN-STANDARD §7 as its checklist.
- **2026-09-17 — Portable lock / mop / exemption.** 1:1 is the minting
  rule (Dream-append-first + `chain-sprawl-check`), not a periodic fleet
  fold. A fold PR is mop-only cleanup when unexempted satellites already
  reached `main`. Day-to-day after the eight station folds is
  `CHAIN-STANDARD.md` §3. Spec CAP-10. Status stays `specified`; nothing
  is reset or un-archived.
- **2026-09-29 — One archive home, and a fold that is complete.** An
  analysis of `docs/dreams/` found 158 archived Dreams still in the live
  tree, two fold methods (marshal and steward pasted satellite bodies in;
  the other six stations only added a banner, so 70-odd Dreams' content
  exists only in the archived file), and four archive locations. Operator
  rulings: one archive home, `archive/<original path>`; folds are verbatim
  and carry no banner; a Dream moves out only once its body is in its
  station Dream; the rule covers Dreams first, then absorbed Spec folders,
  `docs/intake/` and `docs/specs/`. Spec CAP-11; § *2026-09-29 — One
  archive home* below. Status stays `specified`.
- **2026-11-01 (noted 2026-11-05, EGM audit RUL-C-F1).** `CHAIN-STANDARD.md` was amended on the four operator rulings of
  2026-11-01, recorded in `docs/governance/spec-one-chain-per-station/.memlog.md`, each citing marshal Story 113.7. The marshal
  Dream's entry *A stranger reads the chain* tells that story. This line ties the amendment back to this Dream.

## 2026-09-17 — Lock, mop, and exemption — the portable rerun

This is the ritual any agent (Claude, Cursor, or any other harness) runs
so the fleet stays one chain per station. It lives here and in Spec
**CAP-10**. The checklist for a fold PR is
`CHAIN-STANDARD.md` §7 (`_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md`)
— not a vendor-specific workflow and not a store file.

**1:1 is the lock, not a fold campaign.** One living Dream and one living
Spec per station is kept by Dream-append-first plus `chain-sprawl-check`.
Do not schedule another fleet-wide fold. Do not mint a new
`docs/dreams/*.md` for this rule (that would break 1:1); append this
Guild Dream, then memlog + `bmad-spec` on
`docs/governance/spec-one-chain-per-station/`.

**A new satellite on a PR is a rewrite, not a second chain.** If a PR
adds an unexempted `docs/dreams/<slug>.md` or `specs/spec-*/` folder,
rewrite that work as a dated section on the owning station Dream plus a
`CAP-n` on that station's Spec, then drop the extra file. Keep a new
folder only when its frontmatter `fold-exemption:` is a value from the
closed list in `docs/governance/guild-roster.json` (`fold_exemptions`:
`different-owner` · `different-lifecycle` · `cross-station-seam` ·
`governance`).

Three verbs, one job each:

| Verb | When | What the agent does |
|---|---|---|
| **lock** | Every new effort | Dated section on the station Dream → memlog → `bmad-spec` CAP → FR ← CAP → Story (`CHAIN-STANDARD` §3). `chain-sprawl-check` fails an unexempted new folder. |
| **exemption** | The work cannot live on the station chain | `fold-exemption:` from that closed roster list only. Adding a fifth reason is a governance act on the roster, not an ad-hoc string. |
| **mop** | Unexempted satellites already reached `main` | One station, one PR, branch `fold/<s>`, `CHAIN-STANDARD` §7 checklist. Cleanup of what leaked past the lock — not a reset of the chain. |

**After all eight stations are folded, day-to-day is §3.** Analysis
through implementation stays append → memlog → spec → FR ← CAP → story.
A fold PR is not the weekly rhythm.

**Do not reset or un-archive.** Archived Dreams stay archived. Absorbed
Spec folders stay pointers plus memlog plus companions. Station Dreams
stay `specified`; station Specs stay `ready`. Done ledger rows stay
`done`. Never flip an operator `blocked` key.

**Parallel work, shared files serialized.** One worktree per station
(prefer `pyforge steward workspace start <slug>` from `origin/main`;
hand-cut the tree if the default dest is unwritable). Never
`scripts/bmad-switch` from a parallel agent — `BMAD_ACTIVE_PROJECT=<slug>`
and physical `_bmad-output/projects/<slug>/` paths. Serialize writes to
shared memlogs, `docs/governance/fr-baseline.json`, and
`docs/foundry/capability-ledger.yaml`. Land with `gh pr merge --merge`,
one PR at a time.

**Environment.** `pixi run -e pyforge-guild …` for detectors, ledger
sync, surface stamps, and this Spec's derive path. Do not load
`local-recipes` unless the change actually needs Mason's recipe factory.
`PYTHONPATH="$PWD/_bmad/scripts:$PYTHONPATH"` when rendering BMAD
skills. `uv run _bmad/scripts/memlog.py` then `bmad-spec` — never
hand-edit a `SPEC.md`.

## 2026-09-29 — One archive home

**What was found.** On 2026-09-29, `docs/dreams/` held 174 Dream files, and
158 of them were `archived`. The fold had been done two ways. Marshal (the
2026-09-16 pilot) and steward pasted each satellite's body into the station
Dream and kept the satellite as well. The other six stations only added a
`Consolidated into` banner, so the content of about seventy Dreams existed
nowhere but in the archived file. Even marshal's fold left 22 satellites
with nothing pasted in. There were four archive locations: top-level
`archive/` (295 files, structure-preserving), `docs/dreams/archive/` (one
file), atlas's `spec-archive/` (29 files) and the in-place `archived`
status. Archived and live Dreams sat side by side, and every detector,
console and reader had to filter them apart.

**The rulings (operator, 2026-09-29).**

1. **One archive home:** `archive/<original path>`, the rule
   `archive/docs/README.md` already states. `docs/dreams/archive/` and
   atlas's `spec-archive/` fold into it. Nothing is deleted: every move is a
   `git mv`.
2. **A fold is complete, and carries no banner.** A satellite's whole body
   goes, verbatim, into a dated section of its station Dream, with its
   headings demoted one level. Only then does the file move to
   `archive/docs/dreams/`. A Dream is live in `docs/dreams/` or archived
   under `archive/`, never both.
3. **Scope and order.** Dreams first. Then the absorbed and archived Spec
   folders, each moving with its memlog and every companion. Then
   `docs/intake/`, which keeps only its README (the inbox rule stays), and
   `docs/specs/`, whose legacy intake-spec tier retires. `feedstock-refresh`
   is unfinished, so it is carried into Mason's chain before its file
   moves.

These amend two lines of the 2026-09-17 section above. "Absorbed Spec
folders stay pointers plus memlog plus companions" now means they stay
that way under `archive/`. CHAIN-STANDARD §7 item 4 (the banner) and §10
lesson 44 are superseded. "Do not reset or un-archive" stands: a moved
Dream is still archived.

**How it lands.** This Dream entry and Spec CAP-11 state the rule, and
CHAIN-STANDARD §7 and §11 carry it. The mechanism comes next, as Stories:

- a doctor check that proves a fold complete before its file moves;
- the readers that list Dreams (the console's Archived column, the deck
  facts, scribe's compile, the sibling-drift check) learning where the
  archive is;
- then one fold PR per station, which pastes in the missing bodies, moves
  the satellites and repoints their references;
- then the Spec folders, `docs/intake/` and `docs/specs/`.

## 2026-10-26 — Every requirement derives from a capability

**What was found.** The 2026-09-16/17 folds wrote the PRDs' `FR-n ← CAP-m`
arrows by counting instead of tracing: `FR-n ← CAP-n` on atlas, a section
mapped wholesale onto one capability on herald, mason and warden, nothing at
all on steward's FR-1..FR-31 and marshal's seed installer. Marshal Story
105.1 (#2314), atlas 39.1 (#2316) and the five-station PR #2319 re-traced
every arrow. The re-audit of 2026-10-26 found what the arrows alone could
not fix: eight requirements citing something that is not a capability (six
a Spec Constraint, by the 2026-10-25 "cite the constraint" rulings; doctor
FR-14 and FR-15 the Charter's §6); the fold's own damage to the station
Specs the arrows point at (167 placeholder titles `from spec-…`, titles cut
to one letter, intents reading "See absorbed Spec memlog", roughly 560
intent and success bullets cut at their first line); a detector that only
checked that a cited number existed somewhere; none of the 82 NFR lines
citing anything, two stations numbering them with letters the detector
could not read; and atlas's two satellite PRDs reusing the kernel's FR ids.

**The ruling.** Operator, 2026-10-26: *"yes forbid it — single pr for all
stations / all open items for pyforge stations and aligned to unifying
strategy / cutover"*, with the ask that the rule be encoded so agents stay
aligned. It reverses the 2026-10-25 "Cite the constraint (Recommended)"
rulings on atlas FR-15 and marshal FR-120, FR-121, FR-125, FR-126 (and the
"CAP-15 + constraint" ruling on FR-101), by dated amendment — CHAIN-STANDARD
§12 quotes them.

**The rule, and where it lives.** A requirement cites one or more defined
capabilities and nothing else; a Constraint reaches code through an AD; a
Constraint that promises something visible becomes a CAP; a HOW-only line
is not a requirement. Spec CAP-5 is amended to say so, CHAIN-STANDARD §2,
§6 and §12 carry it, and `spec-foundry-regenerate-not-fold` CAP-7 names it
as pyforge-foundry's starting discipline so B inherits the amended form, not
the exception. It is enforced, not asserted: doctor CAP-92 upgrades
`fr-without-cap` to resolve every cite against a definition line, fail a
non-CAP arrow, read dotted and lettered ids, flag an unhyphenated or
duplicate id and a counted run, on new findings only against a baseline
that only shrinks. It is carried into every harness the way the feature-flag
mandate is (marshal Story 74.3): `persistent_facts` for `bmad-prd`,
`bmad-spec` and `bmad-architecture`, an `fr-arrow` review lens in
`bmad-build`, two Pre-PR checklist bullets in `AGENTS.md`, the incident in
`docs/reference/agent-instruction-notes.md`, and two team-memory captures.

**One PR, one story per station.** As #2240 and #2319 did: each station's
work is its own story on its own chain — atlas 41.1 (FR-15 ← the new CAP-72,
minted from the Constraint; the cut bullets restored), marshal 108.1 (the
five constraint arrows re-pointed, A-04/A-05/P-10/L-01 naming their
Constraint, 76 titles and 137 placeholder bodies restored, the `_bmad/custom`
layers), doctor 50.1 (CAP-92, the detector; FR-14 ← CAP-9, FR-15 ← CAP-93,
FR-16's heading), herald 47.1, steward 111.1, warden 20.1 and mason 33.1
(their Spec text restored), scribe 27.1 (the instruction surface); the NFR
backfills (atlas 41.3, marshal 108.2, mason 33.2, warden 20.2) and the
satellite renumber (atlas 41.2) minted `backlog` so the baseline has a named
owner for every row it still carries.


## 2026-10-26 — The archived Dreams leave the live tree

**What was found.** At `97c8211773` (2026-10-26), four weeks after the
2026-09-29 ruling, `docs/dreams/` still held 173 Dream files and 158 of
them read `status: archived` — marshal 54, steward 36, scribe 16, doctor
14, atlas 12, mason 12, herald 10, warden 4: the satellites the
2026-09-16/17 folds absorbed and left in place behind a `Consolidated into`
banner. The readers had landed (doctor 36.1 and 36.2, marshal 75.1, herald
33.1, all `done` by 2026-10-08) and `fold-complete` had named the 158 in
its one WARN on every run since; no fold PR followed, and the 2026-10-26
re-audit of this chain found the countdown where it started. Measured with
the check's own `long_paragraphs`, 113 of the 158 had paragraphs nowhere
but in the archived file (every atlas, doctor, herald, mason, scribe and
warden satellite, 42 of marshal's 54, 3 of steward's 36 — the 2026-09-16
pilot and the 2026-09-17 steward fold had pasted the rest); the other 45
lacked only the banner paragraph itself.

**What landed (one PR, one story per station — the #2240 / #2319 / #2322
shape; stories atlas 44.1, doctor 53.1, herald 48.1, marshal 111.1, mason
35.1, scribe 28.1, steward 115.1, warden 23.1).** For each of the 113, the
whole body — verbatim, headings demoted one level, the one-chain banner
left out, never trimmed — is a dated `## 2026-10-26 — <title> (folded from
<slug>)` section of its station Dream; a body already partly there was
pasted whole, because §11 asks for the body, not the difference. Then every
one of the 158 lost its banner (an older `Superseded` or `Absorbed` note is
body, and stayed) and moved with `git mv` to `archive/docs/dreams/<same
name>`, frontmatter unchanged. `docs/dreams/` holds 15 live Dreams;
`archive/docs/dreams/` holds 165; `fold-complete` reads 159 complete
folds, 6 baselined, none archived in the live tree. The README's 158
interim rows left with their files (its Practices and folded-rows tables,
now empty, with them), and `chain-sprawl`'s baseline shrank from 164 Dream
entries to 6 by its own `--prune`.

**Readers that still had to follow the move.** Doctor's `dreams-hygiene`
resolved a Kinship wikilink against `docs/dreams/` alone, and 605 wikilinks
in the live Dreams name a moved slug (126 distinct); it now reads
`archive/docs/dreams/` as well, for the wikilink check only, so the links
stay as written. `deck_facts` reads a deck's own Dream under the archive
when the live tree lacks it (the per-deck half of herald 33.1). Doctor's
`pixi-currency` reads its ledger sections from the archive copy of
`pixi-candidate-currency`.

**Pointers follow, records do not.** Every live pointer that named a moved
file names `archive/docs/dreams/` now: `AGENTS.md`'s run-state link,
`pixi.toml` and its how-to, `_bmad-output/PROJECTS.md`, the marshal
policy's path lists, two PRD frontmatter fields, the three archived decks'
fact sources, `guild-roster.json`'s comment, `fleet_picture`'s recovery
hint, steward's `outcome` guard, and the docstrings, comments and package
docs in atlas, core, doctor, herald, marshal, mason, steward and the
platform that cited a satellite by path. The station Specs' `surface:` and
`covers-dreams:` entries and the absorbed pointer Specs' `owner-dream:`
(the 93 folders §11's step 2 will move) are re-pointed by the memlog-first
script render this Spec's CAP-3 fold procedure already uses. Memlogs, story
specs, epic bodies, PRD prose, ledgers, research and the Dreams' own logs
keep the path they were written with: a dated record names what was true
when it was written, and `archive/<original path>` is structure-preserving
so the old path still reads.

**What is left of CAP-11.** Step 2 of §11's order, the absorbed and
archived Spec folders (each moving with its memlog and companions);
`docs/dreams/archive/pyforge-unifying-strategy-2026-08-23-topology.md`, a
split-off snapshot rather than a fold (steward Story 43.1), which
`fold-complete` has nothing to prove for and which moves with its own
reader check; and step 3, `docs/intake/`'s routed items and `docs/specs/`.

## 2026-10-27 — The absorbed Spec folders and the last side archives leave the live tree

**What was found.** PR #2328 moved the archived Dreams on 2026-10-26 and
named what was left of CAP-11. Measured on `main` at `9dd0a8f1f9`:

- **Absorbed Spec folders.** 154 `status: absorbed` Spec folders still sit
  under the station `specs/` directories: marshal 56, steward 35, scribe
  16, doctor 14, mason 11, atlas 10, herald 9 and warden 3. No folder reads
  `archived` any more, because steward 113.1 and warden 21.1 moved theirs.
  The 154 folders hold 379 files: each pointer `SPEC.md`, its `.memlog.md`,
  and 71 companions.
- **Live companions.** Twelve of the 71 companions are not records.
  Either a program, a test or a workflow opens the file, or an instruction
  surface names it as the current home of something:
  - herald's deck facts catalog and infographic standard
    (`spec-deck-family-currency/facts-ledger.md`, `infographic-standard.md`);
  - steward's bmad-suite install matrix, adoption register, release
    cadence and install-class playbook;
  - the pap host spine (`spec-python-agent-platform/ARCHITECTURE-SPINE.md`,
    cited as `pap:AD-n`), which `ad-citation` reads through its
    `specs/*/ARCHITECTURE-SPINE.md` glob;
  - the build-league measure catalog that `pyforge.core.league_measure`
    reads;
  - the intelligence-hub vocabulary map, which the Charter names as the
    home of the inventories;
  - atlas's catalog-sources list, which its planning-record meta-test
    reads;
  - mason's CFE-rebuild `campaign-state.yaml`, which
    `cfe_rebuild_guard_check` reads;
  - marshal's token-economy `integration-layers.md`, which the
    structure-graph benchmark measures.
- **`docs/intake/`.** It holds its README and two drops. Both drops are
  routed and their appends have landed: `estate-refresh/` went to steward
  Epic 100 (`spec-pyforge-steward:CAP-167`), and `ci-pause-control-plane/` went to steward Epic 99
  (`spec-pyforge-steward:CAP-166`).
- **`docs/specs/`.** It has been empty since doctor Story 37.1
  (2026-10-10), which also retired `check_spec_indexed`.
- **The side archives.** `docs/dreams/archive/` still holds the 2026-08-23
  topology snapshot (steward Story 43.1). Atlas's `spec-archive/` still
  holds 29 files.
- **CFE docstrings.** Two conda-forge-expert meta-test docstrings still
  name a moved Dream by its old path.

**Ruled (operator, 2026-10-27).**

1. **One PR closes CAP-11.**
2. **Live companions are carried, not archived.** Before its absorbed
   folder moves, a live companion is carried with `git mv` into its
   station Spec folder (`specs/spec-pyforge-<station>/<same name>`), and
   its readers follow it there. The archive holds retired things only.
   This is a recorded deviation from §11 step 2's "every companion": a
   live companion leaves its absorbed folder before the folder moves.
3. **The `SPEC.md` lines are script-rendered.** Lines that name a moved
   folder or a carried companion are rendered by the memlog-first,
   anchor-asserting script this Spec's CAP-3 fold procedure uses, with
   both self-validate passes logged.

**What it looks like when fixed.**

- **Absorbed folders.** No station `specs/` directory holds a
  `status: absorbed` folder. Each of the 154 sits at `archive/<original
  path>` with its pointer `SPEC.md`, its memlog and its record companions.
  Each memlog whose folder gave up a companion says where it went.
- **Intake and side archives.** `docs/intake/` holds only its README, and
  its two drops sit under `archive/docs/intake/`. `docs/dreams/archive/`
  and atlas's `spec-archive/` are gone. Atlas's files sit under `archive/`
  at their original paths. The topology snapshot folds into the Dream
  archive at `archive/docs/dreams/<same name>`, the path doctor's
  `fold-complete` baseline already names.
- **Pointers follow, records do not.** Every live pointer follows its
  file: the code, the tests, the workflows, `AGENTS.md`, the how-tos, the
  deck fact headers, the capability ledger's source paths and the station
  Specs. Dated records keep the path they were written with.
- **Detector baselines.** `chain-sprawl`'s baseline drops the entries of
  the moved folders.
- **CFE docstrings.** The two docstrings name the archive path, landed with
  a conda-forge-expert retro.

**Constraints.**

- Every move is a `git mv`, and nothing is deleted.
- A moved file's text is unchanged, with one exception: the absorbed
  memlog event appended before the move.
- No CAP, no FR and no AD is minted. The CAP is this Spec's CAP-11. Each
  station whose folders move gets one relay story: atlas 45.1, doctor
  54.1, herald 49.1, marshal 112.1, mason 36.1, scribe 30.1, steward 116.1
  and warden 24.1.
- `SPEC.md` is never hand-edited.

**After the independent review (2026-10-27).** An independent review of
the diff found four gaps. They are fixed in the same PR.

- **Lost drift governance.** Two absorbed Specs, `spec-packaging-factory`
  and `spec-conda-forge-expert-rebuild`, were still the only drift
  governors of the 412 conda-forge-expert files, under a CHANGELOG
  sentinel. Moving them left those files with no drift check.

  **Ruled (operator, 2026-10-27): "Mason governs, normal drift".**
  `spec-pyforge-mason` now governs the CFE surface. A CFE edit needs a
  mason memlog line naming each changed path, and a scoped stamp, besides
  the CFE CHANGELOG.

  The review flagged three more files. Re-checked against each absorbed
  Spec's frontmatter, none of them had a drift owner on `main` either:
  - `scripts/bmad_drift_check.py` and `scripts/spec_surface_check.py`
    stay on the allowlist, by design.
  - Marshal's `adapters/harness_bmadloop.py` and `cli/dispatch.py` now
    have `spec-pyforge-marshal` as their drift owner.
- **Two more live companions.** The review found two more companions that
  fit ruling 2. Both are carried into `spec-pyforge-steward/`:
  - `failure-modes.md`: the release cadence appends traps to it, and
    steward's upgrade code cites them.
  - `cluster-bringup-facts.md`: the OCP how-to calls it the ground truth.

  That makes fourteen live companions. Atlas's kedro skills audit report
  and VS Code decision record are dated records that atlas's Spec cites as
  evidence. They stay in the archive.
- **Missed pointers.** The rewrite rule missed some pointers. It did not
  match paths split across two lines, nor relative `../../spec-archive/`
  links. It also mechanically re-pointed three marshal `index.md` rows into
  the wrong station. These now resolve.
- **Wrong claims.** The carried spine is the pap host spine, not the canopy
  spine. A dated note in the spine says its `SPEC.md` is the archived
  python-agent-platform Spec. Three edits break the "moved text is
  unchanged" claim:
  - A carried companion's relative links and paths were re-pointed inside
    the file (`install-class-playbook.md`, `campaign-state.yaml`, the
    spine's frontmatter).
  - Two closed atlas deferred-work entries had `verified:` citations of
    `catalog-sources.md:39`. They now name the carried file, because
    atlas's planning-record test resolves every cited line.
- **2026-11-10** — Pointer: the operator's rulings of 2026-11-10 (`docs/dreams/pyforge-unifying-strategy.md`,
  Realization log, the three 2026-11-10 entries) amend this chain. `CHAIN-STANDARD.md` § 4 gains a third
  capability marker, `(retired <date>[: <reason>])`, with its semicolon qualifiers, and § 0's Frame row
  says the ruled seed (Dream plus memlog). Steward Story 120.3 lands both and re-derives
  `spec-one-chain-per-station` and `spec-coverage-gate-independence`.

## 2026-12-24 — The chain standard still draws the tree BMAD v7 replaced

The closure check of guild Epic 4 on 2026-12-24 found two covered lines that do not describe the tree. CHNSTN-CAP-6 says each of the eight `spec-pyforge-<s>` Specs reads `ready` and stays there; under v7 those Specs exist only as archive copies, and their successors, the station initiatives, read `in-progress`. CHNSTN-CAP-9 asks that `CHAIN-STANDARD.md` hold the fleet's terms; the page still draws the v6 tree, tells its reader to run `bmad-spec`, and names `scripts/bmad-switch` and `_bmad/custom/bmad-prd.toml`, none of which exists, while saying it wins over any artifact that disagrees. CHNSTN-CAP-8 still says "sharding live", whose mechanism was dropped by ruling (dy). The companion of CHNSTN-CAP-9 promises no `DW-` family named by a topic word after the last fold; the ledgers hold 33.

The operator ruled on 2026-12-24 that the epics that could not close are fixed in this effort: "All four now" (the steward Dream's entry of that date).

So CHNSTN-CAP-6 and CHNSTN-CAP-8 are reworded to what v7 holds, the standard is brought to the v7 tree, and the topic-word families are tracked by a deferred-work row.

Owner `initiative-pyforge-guild` (Epic 4; built by doctor Story 89.3, since the guild builds nothing itself; CHNSTN-CAP-6 and CHNSTN-CAP-8 reworded; CHNSTN-CAP-9 stands as written).
