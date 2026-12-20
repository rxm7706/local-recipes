---
title: "74.3: deck facts are derived from the ticket tree"
type: chore
ticket: 3
created: '2026-12-12'
status: done
story: 74-3-deck-facts-are-derived-from-the-ticket-tree
spec: spec-pyforge-herald
difficulty: 'large'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
surface: ["scripts/deck_facts.py", "tests/scripts/test_deck_facts.py", "presentations/pyforge-*/project/*.html", "presentations/pyforge-*/src/marp/*.md", "presentations/pyforge-atlas/facts.yaml", "presentations/pyforge-doctor/facts.yaml", "presentations/pyforge-genesis/facts.yaml", "presentations/pyforge-herald/facts.yaml", "presentations/pyforge-marshal/facts.yaml", "presentations/pyforge-mason/facts.yaml", "presentations/pyforge-scribe/facts.yaml", "presentations/pyforge-steward/facts.yaml", "presentations/pyforge-unifying-strategy/facts.yaml", "presentations/pyforge-warden/facts.yaml", "src/shared/packages/pyforge-herald/tests/meta/test_no_store_path_literals.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/archive-v6/epics.md
  - docs/foundry/capability-id-map.yaml
  - src/shared/packages/pyforge-core/src/pyforge/core/planning_store.py
  - src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py
  - src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/ticket_store.py
warnings: []
deferred:
  - summary: "The deck-facts task's description in pixi.toml still names the v6 sources the deriver no longer reads"
    evidence: "`pixi.toml` line 1548 (1544 when this was written, before the file moved), the `deck-facts` description, names `sprint-status-ledger.yaml` via
      `fleet_scan.parse_sprint_status`, `spec-<slug>/SPEC.md` and `_bmad/_config/manifest.yaml`; `scripts/deck_facts.py`
      reads the ticket tree, the capability id map and `pixi.lock`"
    location: "pixi.toml:1548"
    severity: low
  - summary: "The refresh rewrote marked literals in each deck's Marp sources and poster, so each deck's four derived exports no longer match their stamps (40 input-hash findings of the currency check); the refresh run's export step re-derives them"
    evidence: "`scripts/deck_currency.py --root . --json` on this branch reports 4 `input-hash` findings per deck, for example
      `presentations/pyforge-herald/src/pptx/pyforge-herald-deck-2026-11-28.pptx.stamp.json` (its input
      `presentations/pyforge-herald/src/marp/pyforge-herald-deck-2026-11-28.md` hashes differently). At the close, 2026-12-12 (the lead session, decision (3) of its rulings on this lane): the 40
      findings go to Story 74.6's refresh run, whose export step re-derives the four exports of each deck"
    location: "presentations/pyforge-herald/src/pptx/pyforge-herald-deck-2026-11-28.pptx.stamp.json:1"
    severity: medium
  - summary: "Nine of the ten decks' fact ledgers carry a `-dirty` tree stamp"
    evidence: |-
      2026-12-12, the separate review of Story 74.3. Line 7 of nine ledgers reads `tree: "<sha>-dirty"`; the atlas
      ledger alone does not. Read at the close: `presentations/pyforge-herald/facts.yaml` line 7 reads
      `tree: "419e8b3cc4602cf07e23e476956fb82fc0042e4c-dirty"`. The review named no owner.
    location: "presentations/pyforge-herald/facts.yaml:7"
    severity: low
  - summary: "The pins of herald's own check let a ledger hold two store-path literals on any line, not only in a row's source"
    evidence: |-
      2026-12-12, the separate review of Story 74.3. `test_no_store_path_literals.py` line 43 starts `PINS`, which
      lets each `presentations/pyforge-<deck>/facts.yaml` hold the first two literals anywhere in the file; its stated
      reason is that a row's `source` names the store path it read. The review named no owner.
    location: "src/shared/packages/pyforge-herald/tests/meta/test_no_store_path_literals.py:43"
    severity: low
---

# 74.3: deck facts are derived from the ticket tree

## Intent

`scripts/deck_facts.py` derives each station's story and epic counts from the v7 ticket tree: the stories are the
tickets `pyforge.core.ticket_tree.read_statuses` reads, at their plans' statuses (a `built` story in the total and
never done, a `dropped` story in neither), and the epics are the initiative's `[[epic]]` tables, done where the epic's
own file reads `done`. The fleet totals sum every initiative the program holds, the ninth (`guild`) among them. A
deck's Spec is found through the capability id map's `prefixes` (read as data): its status is the frontmatter status of
the initiative ticket it is folded into, its capabilities are that ticket's `- <PREFIX>-CAP-<n>:` lines (a range in the
prefixed form), and its counts by marker read each capability's dated marker from the map. The skill version is read
from `.agents/skills/conda-forge-expert/SKILL.md`, and the header names the companion `facts-ledger.md` where the
conversion carried it. `fleet_scan` is no longer imported. Every path comes from `pyforge.core.planning_store`.

## Boundaries & Constraints

- Standard library, PyYAML and the two store modules only, loaded from the checkout the script sits in; no store path
  literal in the script (marshal 139.1's guard).
- No deck's prose is rewritten; a poster line that shows a capability range in today's form is listed for Story 74.6.
- No edit to the ticket tree, the id map, a `SPEC.md`, a memlog, `scripts/fleet_scan.py` or `docs/map.yaml`.
- The fixture store is built with `pyforge.testing_kit.ticket_store`, never by hand; its stations are roster stations
  the resolver addresses.

## Acceptance Criteria

The Given / When / Then / And of `### Story 74.3` in `archive-v6/epics.md` of this initiative.

## Binding

HERALD-CAP-15 (the clause tagged for this Story); HERALD-CAP-18, HERALD-CAP-19 and HERALD-CAP-21 hold; FR-17.3.

## Verification

- `pixi run --frozen -e pyforge-guild pytest tests/scripts/test_deck_facts.py -q`.
- `deck-facts <slug> --refresh` once per deck, then `--check` on each; a second `--refresh` writes nothing.
- Herald's two halves in `-e pyforge-herald`; `tests/scripts/test_planning_store_has_one_resolver.py` (`-e pyforge-ci`);
  the two cross-station ratchets.

## Result

Built; in review. Commits on `v7-w2-herald-a`, in order: `f196ce64a2` (herald's check lists the deriver, its test
and the ten ledgers), `51390aba89` (the deriver on the ticket tree and its tests), then, after the lead's rulings D1 to
D6 of 2026-12-12, `0f65e60f53` and `42d4c66384` (the fold's marker fix and the id map's 22 markers, files outside this
Surface, below), `16f4b3f8e7` (the two tooling-version rows sourced again), `419e8b3cc4` (the ten ledgers re-derived
and their marked surfaces refreshed) and `c42276683f` (the ledgers restamped on their clean tree). Logs are under the
lane's scratch folder `b2/`; the logs this Result named before 2026-12-13 (`red/`, `final-74-3/`) were lost when `/tmp`
was cleared, and the review proves red again.

**Built.**
- `scripts/deck_facts.py` no longer imports `fleet_scan`. It loads the two store modules from its own checkout.
- Stories come from `pyforge.core.ticket_tree.read_statuses`. A `built` story is in the total and never done; a
  `dropped` story is in neither figure.
- Epics are the initiative's `[[epic]]` tables, done where the epic's own file reads `done`. The fleet totals sum the
  nine initiatives.
- A deck's Spec is found through the map's `prefixes`. Its `spec_status` is the initiative ticket's status (D6), and
  its capabilities are that ticket's `- <PREFIX>-CAP-<n>:` lines, with the range in the prefixed form. `caps_*` read
  each capability's marker from the map.
- The skill version is read from `.agents/skills/conda-forge-expert/SKILL.md`. The header names the companion
  `facts-ledger.md` only where it exists.
- `bmad_core_version` is the version of the bmad-method package `pixi.lock` locks where the install keeps no
  `_bmad/_config/manifest.yaml` (the v7 install keeps none): 7.2.1. `bmad_loop_version` is the version the lock holds
  for the `pyforge-guild` environment where environments differ (the `local-recipes` environment alone locks
  0.13.2): 0.12.0. Both rows were unsourced on every deck, and `--check` read 92 `mismatch` lines on them.

**Then.** `pixi run -e pyforge-guild pytest tests/scripts/test_deck_facts.py -q` passes 104 of 104, with
`test_no_deck_ledger_sources_a_v6_file` green on the re-derived ledgers.
- On the old deriver, 28 fail. One planted fault per new case of `51390aba89` fails by name (a `REQ` line or an `R<n>`
  line counted, a second Spec's lines counted, `built` counted as done, `dropped` counted, the ninth initiative left
  out, an epic count off the fixture, a third `pyforge` import); those logs were lost and are not re-run here.
- The two version rows' tests were red first, before `16f4b3f8e7`'s deriver change (`b2/red/74-3-versions-red.log`:
  a `KeyError` on each row).

**The re-derive.** The station environments were installed from the lock only (D3: `pixi install --frozen -e
pyforge-<station>` for atlas, doctor, marshal, mason, scribe and warden; `pixi.lock` unchanged, no solve). Each deck
took one `deck-facts <slug> --refresh` (D2: the 48 marked range literals now read the prefixed form; D6: the 55
`spec_status` marks now read `in-progress`). Then each deck's `--check` reads `0 unmarked, 0 mismatch, 0 drifted,
0 unsourced` (`b2/refresh/check3-*.log`). A second refresh before the commit rewrote no file (`b2/refresh/r2-*.log`);
after the commit, one more moved only each ledger's `poster_last_commit_date` and stamp (the posters' last commit is
the refresh's own), committed as `c42276683f`; the refresh after that leaves `git status --porcelain` empty
(`b2/refresh/r5-porcelain`).

**Counts against v6.** The comparison derives by deck, on the v6 store at `0ecb71b28e` (the conversion's parent) and
on this tree (`b2/cmp-deckfacts-final.log`).
- Every epic count, every `spec_capabilities` and every `caps_*` row equals v6 on all ten decks (the fold's marker
  fix restored the three `caps_*` that differed).
- Every story total equals v6 but steward's, 661 on v6 and 660 here: steward 87.2 is `dropped`. Atlas 10.5 and mason
  5.4 move nothing.
- Done counts are higher by the stories landed since the conversion: doctor +3, marshal +11, scribe +3, steward +4
  (fleet +21).
- `spec_status` reads `in-progress` (the initiative ticket's status) where v6 read `ready` (D6).
- The three unmarked range mentions in `data-label` attributes (the herald Infographic Deck at line 218, the atlas
  Infographic Deck at lines 273 and 280) are Story 74.6's, as D2 rules.

**Files outside this Surface** (the lead's ruling D1, a fix-now into steward Story 164.4's closed fold):
`scripts/bmad_v7_fold.py` (the marker rule and the repair's marker step), its tests
`src/shared/packages/pyforge-steward/tests/unit/test_bmad_v7_fold.py`, `docs/governance/bmad-v7-conversion-judgments.toml`
(the fold judgments' line numbers, which the fold's own test pins) and `docs/foundry/capability-id-map.yaml` (the 22
markers, as the repair writes them). Without them a capability's marker cannot be read after the fold, and this
Story's `caps_*` stop.

**Bar** (start `9c5037b8dd`, `b2/start/`; final `c42276683f`, `b2/final-74-3/`).
- Herald package half: 1186 passed, 3 skipped, at the start and at the end.
- Herald live half, call 1: the same 68 failing or erroring ids at the start and at the end (11 failed, 57 errors;
  the site-build tests stop on `verify_claims`' "no sprint ledger", Story 74.2's reader). Call 2: 5 passed.
- Deck scripts (`tests/scripts/test_deck_facts.py`, `tests/scripts/test_deck_currency.py`): 4 failing at the start,
  3 at the end, none new. Repaired: `test_no_deck_ledger_sources_a_v6_file`. Left: the three cases of
  `test_herald_s_own_contract_judges_a_flag_cited_for_herald`, which read herald's contract at its v6 path (Story
  74.4's).
- Ratchets: core's 18 passed at both ends. Steward's trigger-map test: the same 8 failing ids at both ends; its lines
  that name this Story's files are `herald_live` reads of `scripts/deck_facts.py` and `tests/scripts/test_deck_facts.py`
  (root handoffs for the lead: the workflow's `herald_live` filter and `on.pull_request.paths`). Marshal 139.1's guard:
  the same failing id at both ends, naming `scripts/bmad_v7_fold.py`'s own store constants, no file of this Story.
- `lint-types` exits 0; `git status --porcelain` is empty.

### Reviews and `done`, 2026-12-12 (the lead session)

One review round, so `review_loop_iteration` is 1. The separate review (reviewer `a01e554ff6728c6d5`, lane
`v7-w2-herald-a`, `789b56a144..f652fcb48f`, which covers this Story, Story 74.1, Story 74.4 and the fold's marker
fix) sent this Story back on one line. No re-review followed: the review allowed the lead session to apply the one
mechanical fix at the landing.

The finding was one new failing id, `tests/scripts/test_fleet_scan_consumers.py::test_every_name_doctor_and_promote_sprint_status_reach_still_exists`.
Its line 128 asserted that `deck_facts.py` uses `parse_sprint_status`, and it raised `KeyError` once this Story had
removed the script's `fleet_scan` import, as the Story's Given requires; the smallest fix is to delete that line. The
lead session applied it at the landing (`e849aae05a`: the file read 1 failed and 4 passed before, and passes after),
and in the same commit corrected the docstring and the `GIT` comment of `scripts/deck_currency.py`, which said the
judged tree supplies data and never code (since Story 74.4 it supplies the two store modules).

Measures, as the reviewer took them: otherwise the same failing ids as the start; three ids of the deck scripts
repaired; the ratchets add only the three `herald_live` handoffs the lane listed; `lint-types` exits 0. On the wave's
branch after the landing: the deck scripts' tests 183 passed.

The fold's marker fix, which this Story's `caps_*` counts wait on ("Files outside this Surface" above), is recorded
in Story 74.1's close and on the steward initiative's memlog as a Surface reconcile line.

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):
1. D2: the refresh rewrites the 48 marked range literals; the three unmarked mentions in `data-label` attributes go
   to Story 74.6.
2. D3: the station environments are installed from the lock only (`pixi install --frozen -e pyforge-<station>`,
   never a solve); `pixi.lock` is unchanged.
3. D6: `spec_status` reads the initiative ticket's status, the one status the fold keeps for a Spec it folded; the
   refresh rewrites the 55 poster marks; a label that says "Spec" is Story 74.6's. Both version sources are
   accepted: the locked bmad-method package for the BMAD core, the lock's `pyforge-guild` entry for bmad-loop.
4. The 40 `input-hash` findings of the currency check go to Story 74.6's refresh run (the second deferral); the 9
   moved-path and 12 missing-path findings it reports go to Stories 74.5 (docs pages) and 74.6 (deck prose).
5. D5: Story 74.4 follows this Story, as it did.
6. The three status tags of HERALD-CAP-15 read 'built 2026-12-12; Story 74.3' where they read 'unbuilt; Story
   74.3' (each names only this Story); a decision line on herald's memlog records it. No other word of the
   capability moves.
7. For the wave 2 integration change: the workflow's `herald_live` filter and `on.pull_request.paths` gain
   `scripts/deck_facts.py` and `tests/scripts/test_deck_facts.py`.

Landed on the wave's branch by cherry-pick with Stories 74.1 and 74.4, as 29 picks of lane `v7-w2-herald-a`: this
Story's `3793ab2057` to `09226a13e0`.

Stays open: four deferral entries in this plan (the `deck-facts` task's description, low; the 40 `input-hash`
findings, medium, Story 74.6; the `-dirty` ledger stamps, low; the pins of herald's own check, low), and the three
unmarked `data-label` mentions and the labels that say "Spec", which are Story 74.6's. No operator-run proof is
owed.

## Spec Change Log

- 2026-12-12: sent back once on one line by the separate review, applied by the lead session at the landing; closed
  `done` by the lead session (see "Reviews and `done`" in Result). `review_loop_iteration` is 1. The first
  deferral's line is 1548 (it was 1544), the second names its owner, and two low deferrals are added.

## Covers (v7 ids)

Added 2026-12-19 by herald Story 75.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `HERALD-REQ-63` (FR-17.3). Restored on the evidence of `archive-v6/epics.md` line 3761, the archived Story's `**FR/AD:**` field, which reads: spec-pyforge-herald CAP-15 (amended 2026-12-06 and 2026-12-07; the clause tagged for this Story); CAP-18, CAP-19 and CAP-21 hold with no text change; FR-17.3; no AD moves
