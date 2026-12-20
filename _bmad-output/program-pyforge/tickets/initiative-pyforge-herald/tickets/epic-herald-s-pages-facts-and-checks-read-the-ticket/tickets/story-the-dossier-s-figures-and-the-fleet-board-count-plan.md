---
title: "74.2: the dossier's figures and the fleet board count the ticket tree's statuses"
type: chore
ticket: 2
created: '2026-12-16'
status: done
story: 74-2-the-dossier-s-figures-and-the-fleet-board-count-the-ticket-tree-s-statuses
spec: spec-pyforge-herald
difficulty: 'medium'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
surface: ["scripts/v6_planning_path_baseline.toml", "src/shared/packages/pyforge-herald/tests/meta/test_site_shell.py", "docs-site/scripts/verify_claims.py", "docs-site/src/lib/status.ts", "docs-site/src/pages/status/[...index].astro", "docs-site/src/content/dossier/dossier.yml", "src/shared/packages/pyforge-herald/tests/unit/test_verify_claims_emit.py", "src/shared/packages/pyforge-herald/tests/unit/test_dossier_structure.py", "src/shared/packages/pyforge-herald/tests/meta/test_one_generator.py", "src/shared/packages/pyforge-herald/tests/meta/test_dossier_cutover_claims.py", "src/shared/packages/pyforge-herald/tests/meta/pages_astro.py", "src/shared/packages/pyforge-herald/tests/unit/test_status_pages_flag_states.py", "src/shared/packages/pyforge-herald/tests/meta/test_no_store_path_literals.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/archive-v6/epics.md
  - src/shared/packages/pyforge-core/src/pyforge/core/planning_store.py
  - src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py
  - src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/ticket_store.py
  - src/shared/packages/pyforge-steward/src/pyforge/steward/pages.py
warnings: []
deferred:
  - summary: "The deck half of the store-literal check's count pin is taken from the tuple that builds it"
    evidence: "2026-12-12, the narrow re-review of the fixes of Stories 74.2 and 74.5. `test_no_store_path_literals.py` builds `LISTED` from fourteen named files and adds one `facts.yaml` for each name of `DECKS` (lines 44 and 45); its count test asserts `len(LISTED) == 14 + len(DECKS)` (line 80), so the deck half of the count follows `DECKS` and is not fixed by the test. The fourteen named files are pinned: dropping any one of them fails. The re-review marked it low. No owner is named."
    location: "src/shared/packages/pyforge-herald/tests/meta/test_no_store_path_literals.py:80"
    severity: low
  - summary: "The backlog how-to's sources were re-pointed and its verified date was not moved"
    evidence: "2026-12-12, the narrow re-review of the fixes of Stories 74.2 and 74.5, which marked the `verified:` dates of the three re-pointed pages as unmoved. At this close two of them read 2026-12-17 (`docs/explanation/one-chain-lock-and-mop.md` and `docs/how-to/one-chain-station-ops.md`, since doctor's page commit `7ae69f2fba`); `docs/how-to/driving-a-pyforge-station-backlog.md` still reads `verified: 2026-12-02`. The re-review marked it low. No owner is named."
    location: "docs/how-to/driving-a-pyforge-station-backlog.md:7"
    severity: low
---

# 74.2: the dossier's figures and the fleet board count the ticket tree's statuses

## Intent

The dossier's measurer, `docs-site/scripts/verify_claims.py`, counts each station's figures from the plan statuses of
its initiative, read through `pyforge.core.planning_store` and `pyforge.core.ticket_tree` loaded from the checkout the
script sits in (the tree it measures by default). A story at `built` is in a figure of its own, the check key
`stories_built`, which each of the eight station bands shows beside `stories_open`; it is neither done nor open. A
`dropped` story is in no figure, and an entry with no plan is open. A closed epic is one whose own file reads `done`,
the status the ticket tree's script reports for it. The hero's fleet figure is summed over every initiative the
program holds (nine, with the guild's), and the hero's count of stations stays the count of station sections. The
fleet board (`status.ts`, `/status/`) shows each station's `built` count from the key steward Story 165.11 writes, as
built and not yet accepted, never as done; the bar stays done over total, and the attention block lists no `built` or
`dropped` story.

## Boundaries & Constraints

- Standard library, PyYAML and the two store modules only in the measurer; the `site` environment gains nothing.
- No store path literal in the measurer, `status.ts`, the status page or the four test files; herald's own check
  (Story 74.1) lists them.
- The board reads `fleet-status.json` as data; it imports no steward code and asks nothing of the ninth initiative.
- No prose of the dossier moves (Story 74.6's): `dossier.yml` gains only the `stories_built` stat of each station band.
- Fixture ticket trees are built with `pyforge.testing_kit.ticket_store`, never by hand.

## Acceptance Criteria

The Given / When / Then / And of `### Story 74.2` in `archive-v6/epics.md` of this initiative.

## Binding

HERALD-CAP-46 and HERALD-CAP-60 (the clauses tagged for this Story); FR-17.2; herald:AD-23 holds.

## Verification

- `pixi run --frozen -e pyforge-herald pytest src/shared/packages/pyforge-herald/tests/unit/test_verify_claims_emit.py -q`.
- The status page and board tests (`test_status_pages_flag_states.py`), the dossier's structure, the built-site tests
  (`test_one_generator.py`), the cutover claims and herald's store-path check.
- Herald's two halves in `-e pyforge-herald`; steward's `tests/unit/test_pages.py`; the two cross-station ratchets;
  `lint-types`.

## Result

Built; in review. Commits on `v7-w2-herald-c` (start `813c6a9906`): `fb2db4aab2` `61de51d54d` (plan),
`3e580d7555` (measurer: `stories_built`, `built` neither done nor open, an epic closed by its own file, the fleet over
every initiative; tests), `4b771bacb3` (the measurer kept within the docs site's 300-line Python budget, which
`test_ac6_the_bespoke_python_under_docs_site_is_under_300_lines` holds), `b5c276b75c` (the eight bands' `stories_built`
stat; the band test; the built-site fixture's ticket tree), `2055f31892` (the dossier's `story:`/`epic:` asserts
resolved against the ticket tree), `4dcfd766ad` `83f30aa9b4` (the board's built column), `ecafeaa88f` (herald's
store-path check lists the files), `d2ae9f9013` (the v6-path guard's baseline pruned of the two re-pointed tests, by
`v6_planning_path_check.py --prune`), and this plan.

**Each Then, its test and its red** (logs under `/home/rxm7706/.cache/pyforge-wave2-work/lane-herald-c/red/`).
- `tests/unit/test_verify_claims_emit.py` exits 0 (19 passed). Red on the start code, `742-verify-claims-red.log`
  (5 failed): `stories_open` counting a `built` story (restated: `4 / 2` was `5 / 2`); `stories_epics` counting an epic
  of done and dropped tickets whose file reads `in-progress` (`5 / 3` for `5 / 2`; a `built` and a `dropped` story are
  in the same fixture and never done); and the three new cases, `stories_built` (unknown key), the ninth initiative's
  story left out of the hero (`6 / 2` for `7 / 3`), and a missing initiative under `stories_built` (exit 2 named the
  key, not the section).
- Equality with v6 (`/home/rxm7706/.cache/pyforge-wave2-work/lane-herald-c/cmp-742-v6.log`): the v6 measurer at
  `0ecb71b28e` on the v6 ledgers, and this measurer on the converted store at `fa49527c64`, give the same
  `stories_epics` for all eight stations (atlas 176 / 52, doctor 225 / 82, herald 204 / 73, marshal 585 / 132, mason
  149 / 48, scribe 92 / 42, steward 617 / 155, warden 101 / 37; fleet 2,149 / 621). The one difference in any figure:
  steward's `stories_open` reads 23 / 20 for v6's 23 / 21, since steward 87.2 (`superseded` with no successor, ledger
  row `blocked`) converts to `dropped` and leaves the blocked figure. Atlas 10.5 and mason 5.4 (superseded, each with a
  successor at `done`) read `done` in both and move no figure. Every `stories_built` reads 0. On this tree the done
  counts are higher by the Stories landed since the conversion (doctor 232, herald 207, marshal 604, scribe 96,
  steward 625; fleet 2,190 / 621). The epic rule matters: closing an epic when all its tickets are done or dropped
  (the rule before this Story) gives steward 156, not v6's 155.
- The board (`tests/unit/test_status_pages_flag_states.py`, 34 passed): a fixture whose stations carry `built` shows
  it, the bar stays done over total floored (`2 / 7` is 28), an input with no `built` key reads a dash (red,
  `742-board-red.log`: `KeyError: 'built'`); the attention block lists no `built` or `dropped` story (red on a planted
  rule that lists them, `742-attention-planted-red.log`); nine entries, one with no story, show nine rows and a bar of
  0 (red on a planted rule that keeps eight rows, `742-nine-rows-planted-red.log`); the page carries the column (red,
  `742-board-red.log`).
- `pixi run -e site pages-check` with `PYFORGE_STATUS_PAGES=1` and the 2026-10-14 fixture (no `built` key) as
  `fleet-status.json`: the build passes, the board shows a dash in the built column of all eight rows and the dossier
  `0` in each band; pages-check exits 1 on three broken links to the governance Spec page the fold removed, the same
  three as on the start commit (a deferral above; not this Story's).
- The bands: `tests/unit/test_dossier_structure.py` fails when a band lacks `stories_built` (red,
  `742-dossier-band-red.log`); `test_one_generator.py` pins the key (red without it, `742-keyset-red.log`) and the
  built-site fixture's band shows `1` built per station.
- Herald's store-path check lists `verify_claims.py`, `status.ts`, the status page and the four test files
  (`test_verify_claims_emit.py`, `test_dossier_cutover_claims.py`, `pages_astro.py`,
  `test_status_pages_flag_states.py`); exits 1 naming file and line on a literal planted in the measurer and in its
  test (`742-store-literal-planted-red.log`); a new test copies each with a planted line.

**Decisions.** The store modules load from the checkout the measurer sits in (the tree it measures by default), as
`scripts/docs_roadmap.py` does (Story 74.1). The status page's two sentences that said "sprint ledgers" and the
roadmap note that said "each Spec's markers" now name the ticket tree and the capability id map; the dossier's header
comment names the ticket tree; no dossier prose moved.

**Outside the Surface.** `scripts/v6_planning_path_baseline.toml` (two stale rows pruned by the guard's own
`--prune`, as the wave's build rules ask); `src/shared/packages/pyforge-herald/tests/meta/test_site_shell.py`
(`6d9891af5d`: `test_53_2_the_status_tables_reflow_on_a_phone` pinned the board at 7 columns, a fact the built column
makes false; restated to 8, and still red on a planted unlabelled built cell, `742-reflow-planted-red.log`).

**Bar** (start `813c6a9906`, logs `/home/rxm7706/.cache/pyforge-wave2-work/lane-herald-c/start/`; end `643449a62c`
plus `6d9891af5d`, `.../end-742/`). Failing and erroring ids, start to end:
- Herald package half: 0 to 0 (1186 passed, 3 skipped, at both ends; the new tests are live-tree modules).
- Herald live half, call 1: 32 to 22 at the end run (842 to 863 passed), 21 after `6d9891af5d`. Repaired 11: the cutover claims' `test_every_assert_resolves_true_against_the_tree`,
  `test_docs_site_nav::test_ac3_...`, and nine built-site tests of `test_one_generator.py` and `test_site_shell.py` that
  stopped on the measurer's missing initiative. New at the end run: `test_site_shell::test_53_2_the_status_tables_
  reflow_on_a_phone` (the column count), restated in `6d9891af5d` and green alone (`reflow-green.log`). Left: 14 of
  `test_public_contract.py` and `test_release_comms_routing::test_adoption_register_combined_row_still_names_herald`
  (Story 74.5's), and six built-site tests that fail on pages-check's three broken links to the folded governance
  Spec page or on the legacy deck redirects, each red at the start too (the deferral above; not named by a Story).
  Call 2: 0 to 0.
- Ratchets: core's 0 to 0; steward's trigger-map test 7 to 7, the same ids, no new line naming a file of this Story.
- Steward's `tests/unit/test_pages.py` (the board's writer): 0 to 0.
- `lint-types` exit 0; `tests/scripts/test_planning_store_has_one_resolver.py` 15 passed;
  `scripts/v6_planning_path_check.py` exit 0; `scripts/ad_citation_check.py` exit 0.

**Root handoffs for the lead.** No new test hands the repository root to code under test. The live tests this Story
touches read, beyond the package: `docs-site/scripts/verify_claims.py`, `docs-site/src/lib/status.ts`, the status page,
`docs-site/src/content/dossier/dossier.yml`, the program store (`_bmad-output/program-pyforge`, the cutover claims'
resolver) and `scripts/v6_planning_path_baseline.toml` (none new to the herald_live filter but the store).

### Reviews and `done`, 2026-12-12 (the lead session)

Two review rounds, both by one reviewer (`a6e2b678ac84e28b0`, shared with Story 74.5), and no send-back. The first, on lane
`v7-w2-herald-c` (`813c6a9906..343141935d`), passed this Story and Story 74.5 with deferrals. The fix session (`aad673acf8fdc4aa4`,
lane `v7-w2-fix-c`, herald commit `73b9cd02cf`) fixed them, and the narrow re-review passed the fix with two low deferrals (the
entries above). So `review_loop_iteration` is 2.

Measures, as the reviewer took them. First round: this measurer and v6's give the same figures for all eight stations (fleet
2,149 / 621), but for steward's blocked count, 21 to 20, since Story 87.2 is `dropped`; on the lane's tree the measurer reads fleet
2,190 / 621 with `stories_built` 0; the epic rule is pinned (mutant m04 killed); the phone-layout test's column count moves 7 to 8,
which the review found a true restatement. Of 29 mutants (the review's, for both Stories) 27 were killed and m12 survived. Herald's
package half 1,189 passed; the live half's 6 failing ids were the builder's end ids (the broken links and the legacy redirects);
the ratchets the same. The review found the Then "pages-check exits 0" unmet in the lane, from the three broken links to the
folded governance page, red at the start too. The fix session's bar against the lane's end: `pages-check` exit 1 to 0, herald's
live half 6 to 0, `tests/scripts` the same 4 ids, the ratchets the same, `lint-types` exit 0. Re-review: m12 now dies, `pages-check`
exits 0, herald's live half reads 890 passed and 0 failed.

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):
1. Stories 74.2 and 74.5 are built in one lane, 74.2 first, after steward Story 165.11 landed: both edit
   `test_dossier_structure.py`, and 74.5's skill rebuild reads what Stories 74.1 to 74.4 leave.
2. The review's deferrals are fixed now by the fix session, not entered: the unpinned `LISTED` list (the planted-literal test now
   asserts the file is listed, and a count test fails when an entry is dropped), the three links to the folded governance page (the three pages name the one-chain
   standard at the guild initiative's folder, as code spans), the two empty-reason rows of herald's group in the v6-path baseline
   (the `.gitignore` row moves to steward's group; `deck_facts.py` drops its read of the v6 install manifest, with tests), the
   key list in `docs-site/README.md` (it gains `stories_built`) and the dossier loader's comment. The two entries this plan held
   from the build are those links and that comment, so they are removed as closed.
3. The re-review's two low deferrals are entered above. A third, the `deck-facts` description in `pixi.toml` (line 1548), is held
   by the plan of Story 74.3; a fourth, the `SPEC.md` source of `one-chain-lock-and-mop.md`, is cleared by `7ae69f2fba`.
4. HERALD-CAP-46 and HERALD-CAP-60: the four status tags that name this Story read built, by the decision line of this close on
   herald's memlog. No other word of either capability moves.

Landed on the wave's branch by cherry-pick: lane `v7-w2-herald-c`, 14 picks of this Story, `86553eb130` (the plan, ready for dev)
to `ca650810ad` (the pass counts corrected); then the fix lane `v7-w2-fix-c`, 1 pick shared with Story 74.5, `5773a6b275`.

Stays open: two low entries above, with no owner named. Story 74.1's `pages-check` Then, which waited for this Story, is for the
wave's close run. No operator-run proof is owed by this Story.

## Spec Change Log

- 2026-12-16: plan written by the build session of lane `herald-c`; status `ready-for-dev`.
- 2026-12-16: build started; status `in-progress`.
- 2026-12-16: built; status `in-review`.
- 2026-12-12: `done`, closed by the lead session after two review rounds (a pass with deferrals, fixed by lane `v7-w2-fix-c`,
  and the narrow re-review of the fix, which passed with two low deferrals; `review_loop_iteration` is 2). The build's two
  entries are removed as fixed, the re-review's two are entered, and the Result's last part holds the reviews, the lead
  session's decisions and what stays open.

## Covers (v7 ids)

Added 2026-12-19 by herald Story 75.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `HERALD-REQ-62` (FR-17.2). Restored on the evidence of `archive-v6/epics.md` line 3746, the archived Story's `**FR/AD:**` field, which reads: spec-pyforge-herald CAP-46 and CAP-60 (each amended 2026-12-06 and 2026-12-07; the clauses tagged for this Story); FR-17.2; herald:AD-23 holds; no AD moves
