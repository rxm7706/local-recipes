---
title: "83.5: The ledger and status detectors read a plan's status"
type: feature
ticket: 5
created: '2026-12-12'
status: done
story: 83-5-the-ledger-and-status-detectors-read-a-plan-s-status
spec: spec-pyforge-doctor
difficulty: 'high'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a check that judges; a gated gate is a silent green (the Story's Flag line)
surface: ["src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ledger.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/marshal.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/status_body_consistency.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/bare_merge.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/rekey.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_store.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_plan_status.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_ledger.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_ledger_direction.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_marshal_story_status.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_honest_reads_41_2.py", "src/shared/packages/pyforge-doctor/tests/unit/test_refs_full_refnames.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_status_body_status_comment.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_status_body_open_questions.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_status_body_consistency.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_status_body_promissory.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_one_chain.py", "src/shared/packages/pyforge-doctor/tests/fixtures/plan_ledger/rows.py", "src/shared/packages/pyforge-doctor/tests/meta/retired_planning_path_baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-ledger-and-status-detectors-read-a-plan-s-st-plan.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/archive-v6/epics.md
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py
  - src/shared/packages/pyforge-core/src/pyforge/core/planning_store.py
  - src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py
  - src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/ticket_store.py
warnings:
  - >-
    Built on `v7-w2-doctor-d` from the wave 2 tip `c811f4e934`, where doctor 83.1, 83.6 and 83.9 and marshal 139.6
    and 139.14 are done. The station fold (steward 164.4) and the guild's fold (steward 164.10) have not run: the
    initiative tickets carry no `open_questions` and only warden's initiative has a `.memlog.md` beside its ticket.
deferred:
  - summary: "The core ticket reader lets a tickets.toml it cannot decode escape as a bare UnicodeDecodeError (an OSError too), where every other unreadable breakdown is a TicketTreeError; doctor's adapter now wraps both, but another reader of read_statuses is not covered"
    evidence: "`src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py` _breakdown catches only tomllib.TOMLDecodeError around path.read_text; found by test_sources_marshal_story_status.py::test_an_unreadable_feed_is_named_rather_than_silently_dropped restated over an undecodable breakdown"
    location: "src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py:146"
    severity: low
  - summary: "No detector watches an epic ticket's status leaving done: a plan carries a story's status and never an epic's, so ledger-regression and marshal-durability compare story keys only and a re-key map's epic lines are left out"
    evidence: "`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ledger.py` _check filters is_epic_aggregate_key lines out of the map; the v6 epic roll-up tests of test_sources_ledger.py were removed (Result)"
    location: "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ledger.py:359"
    severity: low
  - summary: "ledger-direction spends about 8 s dating the re-key maps (git log --follow per map), most of its run on the converted tree; the start commit spent the same at main's maps"
    evidence: "`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ledger.py` _map_arrival; cProfile of gather_direction on the converted tree: 7.7 s of 12.4 s in 9 calls"
    location: "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ledger.py:892"
    severity: low
  - summary: "Two pixi task descriptions and a comment in the detector registry still describe ledger-direction and story-status as reading the sprint ledger and its feed, the v6 record; the checks read plans now (a doc-currency Story's to restate)"
    evidence: "`pixi.toml` line 1756 (the ledger-direction task) and line 1438 (the story-status task) read 'the tracked sprint ledger' and 'a sprint feed'; `scripts/detectors.py` line 277 comments `_base_done_ids` as consulting the ledger at the base ref; found by the review of this Story, left alone because pixi.toml and the registry are outside its Surface"
    location: "pixi.toml:1756"
    severity: low
  - summary: "The doctor check's CPU time on the converted tree is 7.02 s against the speed test's 5 s budget (5.21 s at the start commit): the speed test was red at both ends"
    evidence: "`src/shared/packages/pyforge-doctor/tests/unit/test_check_speed_budget.py` test_doctor_check_completes_within_the_five_second_budget fails at c811f4e934 and at the build's last commit; found by the review of this Story (CPU 5.21 s then 7.02 s, under load)"
    location: "src/shared/packages/pyforge-doctor/tests/unit/test_check_speed_budget.py:121"
    severity: low
---

<intent-contract>

## Intent

**Problem:** on the converted tree the sources that judge completion read the v6 sprint ledger, its Tier-3 feed and
each Spec's `SPEC.md`: `ledger-regression` compares two revisions of `sprint-status-ledger.yaml`,
`ledger-direction` reads the tracked ledger against `main`'s merge subjects, `story-status` reads the Tier-3
`sprint-status.yaml` feeds, `marshal-durability` the tracked ledgers, and the status-body signals each `SPEC.md`, the
story spec files and the ledgers. None of those files is the record any more: a status is each plan's frontmatter.

**Approach:** each source reads plans through the store adapter (`sources/store.py`), which gains, in a commit of its
own, what these sources need: the initiatives' repository-relative folders, the plans and re-key maps a `git`
listing holds, a ticket's frontmatter from a blob, an epic's status, an initiative's memlog and its marshal policy.

## Boundaries & Constraints

**Always:** reach the store through the adapter; read a revision's plans with one `git grep` per revision through
`cli_bridge.run_git`; keep every `Source` member, check code, report-schema value and exit code; show each new or
restated test red first.

**Never:** read `archive-v6/`, a `SPEC.md`, a sprint ledger or its feed; edit a `SPEC.md`, a memlog, a ledger, a
`tickets.toml` or a Dream; move how a memlog question closes (Story 83.13).

## Acceptance Criteria

The Story's Given / When / Then / And, as `archive-v6/epics.md` § Story 83.5 holds them.

## Binding

- Capability: spec-pyforge-doctor DOCTOR-CAP-9, DOCTOR-CAP-78, DOCTOR-CAP-79, DOCTOR-CAP-73 and DOCTOR-CAP-75 (each amended 2026-12-06; DOCTOR-CAP-73 again
  2026-12-07); FR-14, FR-15; no AD moves.
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)', as the converted tree's build rules read it.

## Verification

**Commands:** the Story's unit tests; the four checks on the converted tree; doctor's two halves, `tests/scripts` in
`pyforge-ci` and the two cross-station ratchets compared by failing test id with the start commit (`c811f4e934`);
`lint-types`; the planning-store guard; the retired-path guard.

## Result

Built on `v7-w2-doctor-d` from `c811f4e934`. The five detectors read each plan's status through the store adapter
(`sources/store.py`), which three commits of their own extend (the revision's and the working tree's plans by one
`git grep`, an epic's status, the files beside an initiative's ticket; an undecodable breakdown handed as
`StoreUnavailable`; the entries without their files). No source builds a store path.

**Each Then, its test, its red run** (tests in `tests/unit/test_sources_plan_status.py`; every red run is against
the sources as they stood at `c811f4e934`, the logs kept in the lane's scratch as `red/83-5-thens-red.log`, all ten
failing):

| Then | Test |
|---|---|
| `done` to `in-review` FAILs `done-key-regressed` | `test_a_commit_that_moves_a_plan_from_done_to_in_review_fails_done_key_regressed` |
| `built` to `done` passes | `test_a_commit_that_moves_a_plan_from_built_to_done_passes` |
| a merge naming a story whose plan reads `built` is `landed-but-unpromoted` | `test_a_merge_naming_a_story_whose_plan_reads_built_is_landed_but_unpromoted` (its message names MRS-DISP-071 and MRS-DEPLOY-021) |
| a plan at `done` with no landing evidence is the `story-status` finding | `test_a_plan_at_done_with_no_landing_evidence_is_the_story_status_finding` |
| a merge naming a pre-migration key resolves through `v6_key` | `test_a_merge_naming_a_pre_migration_key_resolves_through_v6_key` |
| a status comment naming a `done` epic as `backlog` is the WARN | `test_a_status_comment_that_names_a_done_epic_as_backlog_is_the_warn` |
| `in-review` to `dropped` is no finding of `ledger-regression` or `story-status` | `test_a_plan_moved_from_in_review_to_dropped_is_no_regression`, `test_a_plan_moved_from_in_review_to_dropped_is_no_story_status_finding` |
| `marshal-durability` counts `built` apart, never among completions | `test_marshal_durability_counts_a_built_plan_under_built_and_never_among_completions`, `test_marshal_durability_fails_a_plan_that_left_done_in_the_working_tree` |

Added beside them: `test_a_re_key_map_the_head_holds_and_main_does_not_translates_an_old_merge` (red with the
head's maps left out: `red/83-5-head-rekey-red.log`). The adapter's own tests are in `tests/unit/test_sources_store.py`
(red logs `red/83-5-store-red.log`, `red/83-5-store-worktree-red.log`, `red/83-5-store-utf8-red.log`,
`red/83-5-store-joins-red.log`).

**On the converted tree** (each source gathered from the repository root, no FAIL): `ledger-regression` OK;
`marshal-durability` OK (the head's plans and the working tree's agree); `story-status` OK (every `done` entry audited);
`status-body-consistency` OK; `ledger-direction` 1,144 `done-but-unmerged` WARNs and no FAIL, because `main` still
holds no plan (every key is `absent-at-base`); they clear when the move merges. The start commit's sources on the same
tree gave `ledger-regression` 8 FAIL; `ledger-direction`, `marshal-durability` and `story-status` one cannot-evaluate
WARN each; `status-body-consistency` OK.

**The replays kept, restated, or removed.** The tests that wrote a sprint ledger, a Tier-3 feed, a rekey map or a
policy under `planning-artifacts/` now write plans and initiative files through the testing kit
(`tests/fixtures/plan_ledger/rows.py`, which writes a v6 ledger's rows as plans, the key as each plan's `story` and
entry's `v6_key`, an `epic-<n>` row as the epic ticket's `status`). Restated where the record's shape moved: a
finding's `project` is `pyforge-<station>` (the test fixtures named a folder `doctor`); `base_evidence` is
`plans-at-base` (was `ledger-at-base`); a failed or undecodable read of the plans is the `ledger-unreadable` WARN (the
`ls-tree` inventory before it); the non-ASCII case is a plan's name (the initiative folders are fixed); the feed's
duplicate line is two entries carrying one `v6_key`; the remedy restores the plans that left `done`. Removed, because a
plan carries a story's status and never an epic's: the `epic-N` roll-up cases of `test_sources_ledger.py`
(`test_a_new_story_reopening_its_done_epic_is_not_a_regression`,
`test_a_done_epic_leaving_done_with_no_new_story_is_still_a_regression`,
`test_a_new_story_already_done_does_not_reopen_its_epic`, `test_a_new_story_of_another_epic_does_not_reopen_this_one`,
`test_a_deleted_epic_key_is_still_a_regression`,
`test_a_reopen_to_a_value_the_roll_up_never_writes_is_still_a_regression[backlog|blocked]`,
`test_durability_accepts_a_new_story_reopening_its_done_epic`,
`test_durability_still_reports_a_done_epic_leaving_done_with_no_new_story`,
`test_durability_still_reports_a_deleted_epic_key_beside_a_new_story`); and, because the feed and the ledger are one
store now (a `done` plan is always among its initiative's keys),
`test_sources_marshal_story_status.py::test_bare_form_merge_touching_own_paths_but_key_absent_from_ledger_does_not_attribute`.

**Decisions taken in the build** (the lead's to confirm): a plan's key is its `story` (the v6 key), else
`<epic id>-<ticket>`, else its path; the rekey maps `ledger-direction` reads are the base ref's plus any the head holds
that the base does not (the entries are the working tree's, and `main` predates the store); the status-body documents
are the Dreams, the nine initiative tickets with the memlog beside each, and every plan and story file, so the four
governance Specs under `docs/governance/` go unread until the guild's fold (steward 164.10) carries them into the
guild's ticket; a Dream's `owner: guild` resolves to the guild's initiative.

**The bar** (final commit against `c811f4e934`, failing ids compared): doctor's package half 3,054 passed at the start,
3,062 passed now, none failing either time; its live half 110 failing ids at the start and the same 110 now (none new,
none repaired: the `test_public_contract` errors, the chain deferred-work, cutover and board ids belong to other
Stories); the speed test red at both ends; `tests/scripts` 3 failing at both ends, the same ids; the core ratchet green;
the steward ratchet 8 failing at both ends, the same ids, and its only doctor line is 83.9's `skills-lock.json` read.
The one-resolver guard and the retired-path guard pass; the guard's baseline lost the rows of `ledger.py`,
`marshal.py`, `status_body_consistency.py`, `bare_merge.py` and `rekey.py`; `lint-types` exits 0.

### Fix after review, 2026-12-12

The separate review of the build passed it with five findings the lead decided to fix before landing (the two it
left, a description naming the sprint ledger and the speed budget, are the last two `deferred:` entries above). Each
fix has a test shown red first (the lane's fix scratch, `red/`), then green; commits on `bba37f04c9`:

| Finding | Change | Test, and its red |
|---|---|---|
| 1 (medium) a FAIL that names no plan carried a `remedy` falling back to its `path`, so `rekey-map-dangling` handed out `git checkout <base> -- <the initiative's whole folder>` | `sources/ledger.py`: the remedy exists only when the finding names plans; a bad re-key map's FAIL carries none | `test_refs_full_refnames.py`: the restated remedy check (a FAIL with plans carries the command over exactly those plans, one without carries none) and `test_a_bad_rekey_map_fails_with_no_remedy_that_restores_the_initiative` (planted dangling and malformed maps); red: `fix1-red.log`, three failing |
| 2 (low) `dropped` in `settled_ids` of `gather_direction` was untested | none (the code was right) | `test_a_merge_naming_a_story_whose_plan_reads_dropped_is_not_landed_but_unpromoted`; red with `dropped` removed from `settled_ids`: `fix2-red.log` |
| 3 (low) the `<epic id>-<ticket>` tier of `plan_key` was untested | none | `test_a_plan_with_no_story_key_is_judged_under_its_epic_and_ticket` and `test_a_plan_key_is_its_story_else_its_epic_and_ticket_else_its_path`; red with the tier returning the path: `fix3-red.log` |
| 4 (low) `_scalar` took the quotes off first, so `"done"  # c` kept its quotes (and `"7-2 # b" # c` was cut inside its quotes) | `sources/store.py`: the trailing comment ends first, then the quotes; a quoted value's comment is what follows its closing quote; a value that is only a comment is no value | `test_a_plan_value_is_read_without_its_quotes_and_its_trailing_comment`; red on the old `_scalar`: `fix4-red-final.log` |
| 5 (low) `epic_reopened_by_new_story` was called by `ledger-regression` and `marshal-durability` and no plan key is an `epic-N` row | the helper, its two constants, both calls and the now unused `before_keys` are removed (retired, not kept: nothing calls it, and a v7 epic status needs another rule, which deferral 2 holds); its parametrized test `test_only_an_epic_roll_up_key_can_be_reopened` goes too | `test_a_plan_keyed_epic_n_leaving_done_beside_a_new_story_is_still_a_regression` and `test_marshal_durability_fails_a_plan_keyed_epic_n_that_left_done_beside_a_new_story` (a planted plan keyed `epic-9`); red on the pre-fix source: `fix5-red.log`, two failing |

Mutants run on the fixes: of 1, three (path fallback restored, an empty remedy, no remedy at all), all killed; of 4,
three (the old `_scalar`, the naive comment-first one, the comment pattern without its line-start form), all killed;
of 2 and 3, one each, killed. Text for the lead: the team-memory record
`.claude/memory/feedback/a-fix-forward-story-joins-its-done-epic.md` and the architecture note's AD-11 line name the
retired helper as the v6 rule; both describe the sprint ledger.

### Reviews and `done`, 2026-12-12 (the lead session)

One separate review, in a session apart from the build (reviewer `acf32baacc11bbebb`, lane `v7-w2-doctor-d`,
`c811f4e934..bba37f04c9`), passed the Story with seven findings and no send-back. The lead session decided to fix
findings 1 to 5 before landing; findings 6 and 7 are the last two `deferred:` entries above. A fix session made them (the
section above; on the wave's branch `8e03194f69` to `6c38aee21f`, and the plan's record `23f856ca01`). The lead session
accepted the fix by its own mechanical check and ran no re-review, since the review budget was spent, so
`review_loop_iteration` is 1.

Measures, as the reviewer took them: 20 mutants, 18 killed (the two survivors are findings 2 and 3, which the fix then
covered with tests); planted FAILs on the converted tree behave; hostile trees exit 0 with no traceback; on the converted
tree the four checks exit 0 and `ledger-direction` reports 1,144 WARNs, each `absent-at-base` (one OK where `main` equals
`HEAD`); with `joins=False` the adapter's read went from 7.3 s to 1.7 s of CPU under load; no path of this Story reads a
folded Spec. Suites: the package half 0 failing (3,062 passed); the live half 110 failing ids at both ends; the speed test
red at both ends; `tests/scripts` 3 failing at both ends; the ratchets the same; `lint-types` exit 0. The fix session
measured the package half at 0 failing (3,069 passed) and the same 110 live ids, and the lead session's own run of the
fix on `3d8f414663` read 104 passed.

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):
1. The review agreed the build's six decisions: a plan's key is its `story`, else `<epic id>-<ticket>`, else its path;
   `ledger-direction` reads the re-key maps of the base ref and any the head holds that the base does not; the epic
   roll-up regression is dropped, because a plan carries a story's status and never an epic's (a deferral above); the
   status-body signals no longer read the governance Specs; an unreadable read of the plans reuses the
   `ledger-unreadable` WARN; `PlanningStoreError` is imported directly.
2. Findings 1 to 5 are fix-now, since finding 1 (medium) handed a `git checkout <base> -- <the whole initiative folder>`
   remedy to a FAIL that names no plan; findings 6 and 7 stay deferred.
3. The fix is accepted by the lead session's mechanical check: the red-first logs and the mutant logs read (five fixes
   red first; six mutants of fixes 1 and 4 all red), and its own runs on `3d8f414663` (104 passed; `store.py` reverted to
   `bba37f04c9`: 1 failed; `ledger.py` reverted: 4 failed).
4. The contract's text for this Story is in the wave's `contract.md` (the doctor contract sits at
   `initiative-pyforge-doctor/contract.md`, with no sub-folder): the `pyforge.core.planning_store` import row and the
   Reads rows of the five sources landed in `79f6f88f20`. This close changes no row.
5. The five status tags `(unbuilt; Story 83.5)` of DOCTOR-CAP-9, DOCTOR-CAP-73, DOCTOR-CAP-75, DOCTOR-CAP-78 and
   DOCTOR-CAP-79 read `(built 2026-12-12; Story 83.5)`, since each names only this Story and the Story is `done`. The
   tag of DOCTOR-CAP-73's other clause, `(unbuilt; Story 83.13)`, stays. The success sentences of these capabilities
   still read in the v6 form (tracked sprint ledgers, the `planning-artifacts` re-key maps) and no kept note gives a
   sentence pair for them; they are left for the lead session's spec-text pass.
6. The retired helper `epic_reopened_by_new_story` is still named as the v6 rule in the team-memory record
   `.claude/memory/feedback/a-fix-forward-story-joins-its-done-epic.md` and in AD-11 of the architecture companion
   (`architecture-pyforge-doctor-2026-07-25.md`, near line 662). This close edits neither; both are the lead session's to
   restate.

Landed on the wave's branch by cherry-pick: lane `v7-w2-doctor-d`, 15 picks, `37d7c1bfdf` (the plan, ready for dev) to
`23f856ca01` (the fix's record), with the repair `fd55ee28b8` after them. The contract conflict took the wave's prefixed
rows and added the lane's row; the Story's 12 test files passed on the wave (272).

Stays open: five deferral entries in this plan, all low (core's undecodable breakdown, an epic leaving `done` unwatched,
`_map_arrival`'s 8 s, the three descriptions that name the sprint ledger, the speed test at 7.02 s against 5 s); the
success sentences of decision 5 and the two texts of decision 6; the 1,144 `ledger-direction` WARNs, which clear when the
move merges to `main`. No operator-run proof is owed.

## Spec Change Log

- 2026-12-12: written at ready-for-dev by the build session.
- 2026-12-12: moved to in-progress by the build session.
- 2026-12-12: built and moved to in-review by the build session; the replays not rebuilt as plans, with the reason for
  each, are listed under Result (the `epic-N` roll-up cases and the feed-only bare-merge case).
- 2026-12-12: the review's findings 1 to 5 fixed in a fix session, recorded under Result (Fix after review); the
  status stays in-review, and findings 6 and 7 are `deferred:` entries.
- 2026-12-12: `done`, closed by the lead session after one separate review that passed it; its findings 1 to 5 were
  fixed and the fix was accepted by the lead session's mechanical check with no re-review (`review_loop_iteration`
  is 1). The Result's last part holds the review, the lead session's decisions and what stays open; the start-commit
  sentence of the Result is corrected.

</intent-contract>
