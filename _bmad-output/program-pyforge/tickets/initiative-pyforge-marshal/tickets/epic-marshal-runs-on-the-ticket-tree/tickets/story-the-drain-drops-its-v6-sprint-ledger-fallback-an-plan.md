---
title: "139.26: the drain drops its v6 sprint-ledger fallback and the orphan stage_index_paths goes with its tests"
type: chore
ticket: 26
created: '2026-12-17'
status: done
spec: spec-pyforge-marshal
difficulty: 'medium'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/vcs_git.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/drain_plan.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/land.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_fleet.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_prelaunch.py", "src/shared/packages/pyforge-marshal/tests/meta/test_landing_path_names_no_feed_or_ledger.py", "src/shared/packages/pyforge-marshal/tests/meta/test_ticket_status_literals_stay_in_the_table.py", "src/shared/packages/pyforge-marshal/tests/unit/test_deps_parsers_agree.py", "src/shared/packages/pyforge-marshal/tests/unit/test_dispatch.py", "src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_fleet.py", "src/shared/packages/pyforge-marshal/tests/unit/test_drain_plan.py", "src/shared/packages/pyforge-marshal/tests/unit/test_vcs_git.py", "tests/durations/pyforge-marshal.json"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-runs-on-the-ticket-tree/tickets/tickets.toml
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/drain_plan.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_fleet.py
warnings: []
deferred:
  - summary: >-
      On the ticket tree a follow-up review never joins a parallel wave and is not dispatchable: the feed declares
      ready tickets only, so a done ticket's surface is unknown to the wave, and the launch refuses a ticket that is
      not startable. A follow-up Story should let the feed declare the surface of a closed ticket the campaign
      selected for a follow-up review, and let the launch take a follow-up review of a done ticket.
    evidence: |-
      2026-12-17, the build of Story 139.26. `read_station_ticket_feed` builds `declarations` from the
      `ready_to_start` rows alone (`cli/dispatch.py:5809`), and the wave loop of `plan_station_cycle` reads a
      member's surface from `feed.declarations`, so a follow-up (a `done` ticket) has none and the wave admits it
      nowhere; `resolve_dispatch_ticket` refuses a ticket not in `feed.startable` with `MRS-DISP-070`
      (`cli/dispatch.py:5771`), which a `done` ticket never is. The follow-up tests of `test_dispatch_fleet.py` pass
      through the test double `ticket_feed_from`, which declares a closed row's surface, and through
      `dispatch_once`'s route for a checkout with no initiative (`cli/dispatch.py:3173`).
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py:5809
    severity: medium
  - summary: >-
      With the drain's v6 fallback and `drain --plan`'s v6 branches gone, `dispatch_fleet.parse_epics_dependencies`,
      its `ParsedStoryDeps` alias, `dispatch_prelaunch.story_epics_blocks` and `dispatch_prelaunch.find_prose_park`
      have no caller in `src`: only tests and the test double `ticket_feed_from` call them.
    evidence: |-
      2026-12-17, the build of Story 139.26. `grep -rlE` over `src/shared/packages` and `scripts` for the four names
      finds them outside their own modules (`core/dispatch_fleet.py:480`, `:493`; `core/dispatch_prelaunch.py:117`,
      `:148`) only in `tests/unit/test_dispatch_fleet.py`, `tests/unit/test_deps_parsers_agree.py`,
      `tests/unit/test_dispatch_prelaunch.py`, `tests/meta/test_deps_parsers_agree_on_the_fleets_epics.py`, a doctor
      fixture and a docstring of `core/spec_deps.py:8`. `find_ticket_prose_park` reads through `_first_park`, not
      `find_prose_park`.
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_fleet.py:493
    severity: low
---

# 139.26: the drain drops its v6 sprint-ledger fallback and the orphan stage_index_paths goes with its tests

## Intent

The drain reads one feed, the ticket tree: a station whose initiative holds no breakdown is reported and no v6
`sprint-status-ledger.yaml` is opened; `_station_ledger_statuses`, its two else-branches, `station_ledger_path`,
the import of `_parse_sprint_ledger_statuses` and the parser go, with every function left without a caller. The git
adapter's orphan `stage_index_paths` goes with its two tests and their two durations ids. By the lead's widening
(Spec Change Log), `drain --plan`'s `ticket_feed is None` branches retire with the fallback.

## Boundaries & Constraints

- `HarnessPort.ledger_story_statuses` stays (`cli/init.py` reads it). No exit code and no finding code is added:
  the drain's missing breakdown is its feed finding, `MRS-DRAIN-015` (`--stories`), and `MRS-DRAIN-003` (a cycle).
- `cli/drain_plan.py` joins the Surface (the lead's decision). A test that only exercised a retired branch retires
  and is listed below with that branch; a test whose behaviour still exists on the ticket-feed path is ported with
  no surviving assertion weakened.
- `cli/deploy.py`, `core/findings.py` and `cli/land.py` around `landing_resync` are another lane's (139.25): only
  `cli/land.py`'s parser `_parse_sprint_ledger_statuses` is removed there.
- `drain --plan`'s environment check still reads the first story's tracked spec (`cli/drain_plan.py:749-751`):
  Story 139.28 takes it ("the plan's first-story spec text for the environment check is the ticket's declared
  text").

## Acceptance Criteria

As the entry's `verify` (tickets.toml, entry 26), with the lead's change: the Then's module list becomes
`test_drain_plan.py` and `test_dispatch_fleet.py` exit 0 on the ticket-feed path.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-marshal pytest src/shared/packages/pyforge-marshal/tests/unit/test_drain_plan.py src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_fleet.py -q` -- expected: exit 0.
- `pixi run --frozen -e pyforge-marshal pytest src/shared/packages/pyforge-marshal/tests/unit/test_vcs_git.py src/shared/packages/pyforge-marshal/tests/meta/test_landing_path_names_no_feed_or_ledger.py -q` -- expected: exit 0.
- `git grep -n -e _station_ledger_statuses -e _parse_sprint_ledger_statuses -e station_ledger_path -e stage_index_paths -- src/shared/packages/pyforge-marshal` -- expected: no match.
- `pixi run -e pyforge-guild v6-planning-path-check` -- expected: exit 0.
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` -- expected: no failing id beyond the start's.

**Manual checks:**
- none

## Spec Change Log

- 2026-12-17: the lead session widened the Story's scope under ruling (cd) (the lead's decision, not the operator's
  words): `cli/drain_plan.py` joins the Surface; `drain --plan`'s `ticket_feed is None` (v6) branches retire with
  the fallback; tests that only exercise those branches retire, each listed with the branch it covered; tests whose
  behaviour still exists on the ticket-feed path are ported with no surviving assertion weakened; the Then's module
  list becomes `test_drain_plan.py` and `test_dispatch_fleet.py` exit 0 on the ticket-feed path. The lead also
  decided that the test double takes each row's `after` from the epics doc's `Deps:`, as the conversion carried
  them.
- 2026-12-17, review round 1 (PASS; the lead session's fix-now under ruling (cd)): the third deferral, `drain --plan`
  reading a held `--stories` ticket as one that would dispatch, is fixed in Story 139.28's review round
  (`evaluate_story` refuses it with `MRS-DISP-070`, and `MRS-DRAINPLAN-004` no longer says serial mode dispatches it
  anyway); the row leaves this plan. The ported `test_a_held_head_outside_the_wave_stays_a_warning` now also holds
  the held 44.4's `MRS-DISP-070` warning.

## Result

Status `in-review`. Commits: `b4db12b6c5` (`stage_index_paths`), then the fallback and its tests, then this plan.

### The fallback

- `cli/dispatch.py`: `station_feed_path(repo_root, slug)` names the initiative, or the breakdown file looked for and
  the reason; `plan_station_cycle` returns a plan whose `ledger_error` says `holds no ticket breakdown` and reads
  nothing else; the drain's `--stories` loop refuses with `MRS-DRAIN-015` naming it; `_station_ledger_statuses`,
  `_primary_checkout_is_clean_main`, `_load_station_story_deps`, the `_parse_sprint_ledger_statuses` import and the
  `HarnessError` import go; the wave loop's v6 story-spec branch goes; `MRS-DRAIN-003`, `MRS-DRAIN-015`, the
  `StationCyclePlan` docstring and the drain's help text name the ticket feed, not the tracked ledger.
- `cli/drain_plan.py`: every `ticket_feed is None` branch goes (the v6 spec read and `MRS-DISP-005` for a missing
  spec, the worktree spec read, `followup_review_recommended`, the binding text, the prose-park scan of the epics
  block and spec, `epics_block`, the serial Deps graph and the parallel `_load_station_deps_graph` fallback), and
  `_plan_station`'s `order_override` parameter, which the feed's own override replaced; the station row skeleton
  carries `feed` and `tickets` (`None` on a row whose feed was never read), so an `MRS-DRAINPLAN-005` row carries
  every key a computed row does; `MRS-DRAINPLAN-003` no longer says a non-empty list switches a Deps sort off;
  `MRS-DRAINPLAN-005`'s cause names the ticket feed.
- `core/dispatch_fleet.py`: `station_ledger_path`, `station_epics_paths`, `station_backlog`,
  `apply_order_override`, `dependency_ordered_backlog`, `_sort_key` and `NON_IMPLEMENT_STATUSES` go (no caller left
  in `src`). `core/dispatch_prelaunch.py`: `inert_override_keys`' docstring no longer names the deleted
  `station_backlog`. `cli/land.py`: `_parse_sprint_ledger_statuses` goes.

### Tests

- New, red first on the unchanged drain (`w3-marshal-a/red-26-a.log`: each double recorded the ledger read):
  `test_a_station_with_no_ticket_breakdown_is_reported_and_its_v6_ledger_is_never_opened` and
  `test_the_drain_names_the_missing_breakdown_for_stories_on_a_station_and_opens_no_v6_ledger`
  (`test_dispatch_fleet.py:4470`, `:4507`).
- `test_an_unevaluable_row_carries_every_key_a_computed_row_carries` was red on the tree before the skeleton fix
  (`w3-marshal-a/n26-1.log`: the computed row's `feed` and `tickets` were missing from the failure row);
  `_STATION_ROW_KEYS` gains the two, so `test_the_station_row_skeleton_is_the_one_source_of_both_rows` now requires
  them.
- The drain's tests hand the cycle the ticket feed through `ticket_feed_from` and `ledger_ticket_feed`
  (`test_dispatch_fleet.py`), which replace only the drain's two feed reads and `tickets.py find`; `dispatch_once`
  reads what it always read.
- Retired, each with the branch or function it covered:
  - `test_dispatch_fleet.py`: `test_sibling_promoted_ledger_is_read_when_primary_sits_behind`,
    `test_clean_but_diverged_primary_still_reads_the_remote_ledger`,
    `test_remote_read_failure_falls_back_to_the_local_ledger` (`_station_ledger_statuses`' `origin/main` read and
    its local fallback); `test_station_backlog_drops_done_and_malformed_keys`,
    `test_station_backlog_orders_by_story_key_not_lexicographically`,
    `test_station_backlog_uses_dependency_order_when_epics_loaded`,
    `test_a_done_key_is_still_never_an_implementable_backlog_entry` (`station_backlog`, the fallback's backlog);
    `test_order_override_wins_then_remaining_keys_follow`, `test_order_override_deduplicates_a_repeated_key`
    (`apply_order_override`; the tree's override is `ticket_backlog`, held at `test_ticket_feed.py:234`);
    `test_cross_epic_dependency_orders_prerequisite_first`, `test_independent_stories_keep_ledger_order_tie_break`,
    `test_dependency_ordering_never_crashes_on_small_backlogs` (two cases),
    `test_explicit_stories_override_is_unchanged_by_dependency_ordering` (`dependency_ordered_backlog` and
    `station_backlog`'s Deps sort; `explicit_story_backlog` stays held at `test_dispatch_fleet.py:300`).
  - `test_deps_parsers_agree.py`: `test_the_queues_loader_passes_the_station_so_another_stations_id_is_skipped`
    (`_load_station_story_deps`).
  - `test_drain_plan.py`: `test_serial_mode_warns_the_unmet_deps_do_not_gate` (a serial drain takes a story whose
    Deps are not done: on the tree the feed holds it, and the launch refuses it with `MRS-DISP-070`, which `drain --plan` reports since Story 139.28's review round).
  - Their 15 ids leave `tests/durations/pyforge-marshal.json` (the deps-parsers test held none).
- Ported (no assertion weakened):
  - The steward replay fixture `_STEWARD_EPICS`: 44.5 and 44.6 declared Deps on the open 44.4 and 44.5, which the
    tree holds out of the backlog, so their `Deps:` name the done 44.3 and 44.12; the replay, the payload
    projection, the declared skips, the skip beyond the walk and the all-stories 002 tests pass unchanged.
  - `test_parallel_mode_holds_the_story_and_names_the_mode` and `test_a_held_head_outside_the_wave_stays_a_warning`:
    `--stories 44-4-...,44-3-...` puts the held 44.4 at the head (on the tree an `order_overrides` entry reorders
    startable tickets only).
  - `test_a_cycle_whose_wave_holds_every_story_reports_held_instead_of_crashing` (the cycle's `explicit_stories`
    and the plan's `--stories`) and `test_a_wave_that_refuses_its_only_story_reports_held_and_names_it_once` (the
    cycle's `explicit_stories`): on the tree only an explicit sequence brings a held or surface-less ticket to the
    wave.
  - `test_a_prose_park_in_the_tracked_spec_is_found`: the park's location reads `story file`, the label
    `find_ticket_prose_park` gives (the test's tracked spec stands for the ticket's story file).
  - `test_dispatch.py`: `test_dispatch_stories_dispatches_the_first_key_in_the_given_order` and
    `test_dispatch_stories_refuses_an_unknown_key_before_any_worktree` run under `ticket_feed_from`;
    `_FakeLedgerHarness` goes.
- Ratchets moved down only: `test_landing_path_names_no_feed_or_ledger.py` pins `cli/dispatch.py` 4 -> 1 (the
  steward session check's line, Story 139.17's) and removes `core/dispatch_fleet.py` at 0;
  `test_ticket_status_literals_stay_in_the_table.py` pins `core/dispatch_fleet.py` 10 -> 8.

### Evidence

- `test_drain_plan.py` and `test_dispatch_fleet.py`: 312 passed (`w3-marshal-a/n26-2.log`).
- `git grep -n -e _station_ledger_statuses -e _parse_sprint_ledger_statuses -e station_ledger_path -e
  stage_index_paths -- src/shared/packages/pyforge-marshal`: no match. Outside the package the names stand only in
  dated records (the marshal memlog, Dreams, `archive-v6/`, the deferred-work ledger, other Stories' plans).
- `scripts/v6_planning_path_check.py`: exit 0 (`v6-planning-path-check: ok`); no baselined file of this Story lost its last
  reference, so no entry is pruned (`w3-marshal-a/v6check-1.log`).
- mypy over `pyforge.marshal`: no issues in 217 files (`w3-marshal-a/mypy-26.log`); ruff check and format clean on
  the changed files.
- Suites, with the marshal env's `bin` on `PATH` (`w3-marshal-a/end3-*.log`): package half 14139 passed and 17
  skipped, plus 27 passed and 4 skipped outside `unit`/`meta`, no failure (the start's five failing ids were
  `lint-imports` and `bmad-loop` missing from `PATH`); live half 637 passed, 2 failed, both the compiled skill's
  anchors in `cli/dispatch.py` (`test_skf_domain_skill.py`: the file's lines moved), which the lead re-anchors at
  integration.
- The cross-station ratchets (`test_station_exclusions_only_shrink.py`, `test_station_tests_trigger_map.py`):
  exit 0 (`w3-marshal-a/end3-ratchet-*.log`).
- Closes DW-marshal-139-5 and DW-marshal-139-22-3.

### Reviews and `done`, 2026-12-17 (the lead session)

- Two rounds by one separate session (operator ruling (bx)), with Stories 139.28 and 139.29 of the same lane. The full
  review: PASS, no send-back. The narrow re-review of the round's fix-now: PASS (this plan lost its third deferral and
  nothing else of it changed). As the reviewers measured: marshal's package half 14145 passed, 17 skipped, then 14152;
  the live half 638 passed, then 640, with the two expected `test_skf_domain_skill.py` reds that marshal Story 139.20's
  rebuild clears; this Story's module set 823 passed; the two cross-station ratchets 18 and 69 passed; each of the 15
  retired tests read against the code it held; the ported tests' assertions unchanged but a label and a stronger
  key set; `git grep` of the seven removed names finds none outside dated records; 15 mutants, all killed.
- Decisions of the lead session (under the operator's standing word 'Pre-approve, keep final gate (Recommended)'; not
  the operator's words): the scope widened during the build (the Spec Change Log above), and the entry's Surface and
  Then are amended to it at this close (`4a5e8e03f5`); four of the five retirements the builder suggested are ported
  instead; the third deferral, `drain --plan` reading a held `--stories` ticket as one that would dispatch, is fixed
  in Story 139.28's review round; the dead helpers and the edited replay fixture stay as the plan records them.
- Landed on the wave-3 integration branch `bmad-v7-wave-3-2026-12-17` by the merge `601717840b` (lane commits
  `b4db12b6c5`, `77cb5d2b57`, `5adc490368`, `0d12c0615e` and `1f43ba19be`, with Stories 139.28's and 139.29's).
  MARSHL-CAP-307's capability-ledger note now says this Story retired the fallback.
- Open: two deferrals (above), the follow-up review that never joins a parallel wave on the ticket tree (medium) and
  the helpers left without a caller in `src` (low). DW-marshal-139-5 and DW-marshal-139-22-3 are resolved in the
  wave's closeout.

## Covers (v7 ids)

Named 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200), so that the plan carries every id its entry covers: `MARSHL-CAP-229`.
