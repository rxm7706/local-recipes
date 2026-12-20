---
title: "139.28: the overlap guard and the cross-station advisory read an in-flight ticket's plan, not the v6 story-spec glob"
type: chore
ticket: 28
created: '2026-12-17'
status: done
spec: spec-pyforge-marshal
difficulty: 'medium'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/drain_plan.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_re_preflight.py", "src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_station_guard.py", "src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_re_preflight.py", "src/shared/packages/pyforge-marshal/tests/unit/test_ticket_dispatch_readers.py", "src/shared/packages/pyforge-marshal/tests/unit/test_drain_plan.py", "src/shared/packages/pyforge-marshal/tests/unit/test_drain_reads_the_ticket_tree.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-runs-on-the-ticket-tree/tickets/tickets.toml
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch.py
  - src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py
warnings: []
deferred: []
---

# 139.28: the overlap guard and the cross-station advisory read an in-flight ticket's plan, not the v6 story-spec glob

## Intent

Five readers took a ticket's declaration or status through `dispatch_core.resolve_story_spec_path`, the v6
`planning-artifacts/specs` glob, which answers `None` for every ticket: the parallel-dispatch overlap guard
(`MRS-DISP-034`) and the cross-station advisory (`MRS-DISP-022`) never fired for two tickets, the drain's block facts
never read a ticket's `status: blocked`, `--stories <ticket>` refused with `MRS-DISP-004` though `factory dispatch`
dispatches it (DW-steward-165-12), `drain --plan`'s environment check read no difficulty, and the re-preflight
fingerprinted every ticket as `spec:missing`. Each now reads the ticket where the tree keeps it.

## Boundaries & Constraints

- No `MRS-DISP` code and no exit code is added; the registered codes keep their classes.
- One resolver, no process: `dispatch_core.ticket_row` (`core/dispatch.py:250`) gives the `read_statuses` row of a
  story (a `v6_key` resolves through the initiative, any other form is read as its reference, as the launch resolves
  it). The declaration is read through the launch's own `ticket_declaring_file` (story file first, the plan where the
  story file declares no surface, operator ruling 2026-12-07 (ag)); a run's status through the plan in the dispatch
  worktree (`dispatch_core.ticket_plan_path`, as the supervisor and `dispatch_verify.py` read it).
- The v6 glob stays only for a checkout whose initiative holds no breakdown (`ticket_initiative` is `None`).
- The readers already on the tree are not changed (`dispatch_land.py`, `dispatch_verify.py`, the supervisor,
  `cli/dispatch.py:1331`, `drain_plan.py`'s ticket reads, the wave's `feed` branch, `cli/dispatch.py:4807`).
- `test_wave_scheduler.py`, in the Surface, needed no change: it exits 0. The `--stories` test runs the installed
  `tickets.py`, which hands the repo root to the code under test, so it lives in the live module
  `test_drain_reads_the_ticket_tree.py` (outside the entry's Surface list): steward's trigger map refuses a package
  half module that does (`test_the_package_half_reads_nothing_outside_its_package`).

## Acceptance Criteria

As the entry's `verify` (tickets.toml, entry 28).

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-marshal pytest src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_station_guard.py src/shared/packages/pyforge-marshal/tests/unit/test_wave_scheduler.py src/shared/packages/pyforge-marshal/tests/unit/test_drain_plan.py src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_re_preflight.py src/shared/packages/pyforge-marshal/tests/unit/test_ticket_dispatch_readers.py -q` -- expected: exit 0.
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` -- expected: no failing id beyond the start's.

**Manual checks:**
- none

## Spec Change Log

- 2026-12-17: built on lane `v7-w3-marshal-a` after Story 139.26, on whose `cli/drain_plan.py` (the drain reads the
  ticket tree only) the environment-check fix stands.
- 2026-12-17, review round 1 (PASS; fixed now by the lead session's decision under ruling (cd)):
  - D1: `drain --plan --stories <ticket>` read a ticket the launch refuses as one that would dispatch.
    `evaluate_story` (`cli/drain_plan.py`) now refuses a ticket the feed does not list as startable with the launch's
    own code and reason (`TICKET_NOT_STARTABLE_CODE`, `_not_startable_reason`), a follow-up review excepted (Story
    139.26's first deferral); `MRS-DRAINPLAN-004`'s serial consequence reads "the launch refuses it with
    MRS-DISP-070 until they are done". Red first, both variants (a prerequisite not done; no declared surface):
    `w3-marshal-a/red-r1.log`, `test_drain_plan_stories_refuses_a_ticket_the_launch_would_not_start_as_the_launch_does`
    (`test_drain_reads_the_ticket_tree.py`). `test_a_held_head_outside_the_wave_stays_a_warning` now also holds the
    held 44.4's `MRS-DISP-070` warning. The comment of `core/findings.py:2213` (another lane's file) still says serial
    mode dispatches it anyway: the corrected text is in the hand-back for the lead.
  - D4, D5: `test_ticket_row_resolves_a_carried_v6_key_to_its_reference` and
    `test_ticket_row_reads_a_malformed_story_key_as_no_ticket` (`test_ticket_dispatch_readers.py`), each red on its
    mutant on a scratch copy (`red-r1-d4.log`: the `v6_key` map ignored; `red-r1-d5.log`: `ValueError` not caught).
- 2026-12-17, review round 2 (PASS; fixed now by the lead session's decision under ruling (cd), no further round):
  E1: `drain --plan` handed `tickets.py find` a `--stories` key as typed, so a key written before the move answered
  `MRS-DISP-005`. `_StationReads.ticket` (`cli/drain_plan.py`) now resolves it through `dispatch_core.ticket_row`
  and asks `find` for the reference, as the launch does.
  `test_drain_plan_stories_reads_a_ticket_named_by_its_v6_key_as_it_reads_its_reference`
  (`test_drain_reads_the_ticket_tree.py`): `7-1-open-one`, `7-2-after` and `7-3-no-surface` plan exactly as `7.1`,
  `7.2` and `7.3` (dispatch; `MRS-DISP-070`; `MRS-DISP-070`); red first, each v6 form `MRS-DISP-005`
  (`w3-marshal-a/red-r2.log`).

## Result

Status `in-review`.

### Built

- `core/dispatch.py`: `ticket_row(repo_root, slug, story)`.
- `cli/dispatch.py`: `story_declared_text` (`:5649`) and `_story_spec_in_worktree` (`:5662`);
  `station_in_flight_conflict` reads the in-flight story's declaration through the first (`:2534`), and so does
  `cross_station_surface_overlap_advisories` (`:2675`); `station_story_block_facts` reads the run's status through
  the second (`:2748`); `_preflight_explicit_story_specs` (`:4734`) refuses only a story with nothing to declare it.
- `cli/drain_plan.py`: `_ticket_declared_text` (`:803`) gives the environment check its first story's declared text
  (`:750`), in place of the tracked spec's.
- `core/dispatch_re_preflight.py`: `spec_fingerprint` of a ticket is `ticket:<ref>:story:<stamp>:plan:<stamp>`, each
  stamp the file's name, mtime and size (`none` for a missing file); a story no ticket answers stays `spec:missing`.

### Tests, red first on the unchanged code (`w3-marshal-a/red-28.log`, `red-28b.log`)

- `test_dispatch_station_guard.py`: `test_a_ticket_whose_surface_overlaps_an_in_flight_ticket_is_refused_mrs_disp_034`
  (two kit-built tickets of one station, 7.1 in flight under a live run journal, 7.2 the candidate, overlapping
  story-file surfaces; red: `None`), `test_a_ticket_whose_surface_is_disjoint_from_an_in_flight_ticket_is_not_refused`
  (green before and after: the disjoint case), `test_two_stations_tickets_with_overlapping_surfaces_give_one_mrs_disp_022`
  (red: no advisory).
- `test_drain_reads_the_ticket_tree.py` (live half):
  `test_drain_plan_stories_plans_a_ticket_with_no_v6_key_and_refuses_a_reference_that_names_none` (the installed
  `tickets.py` answers the feed; red: `MRS-DISP-004` for 7.1, in `red-28.log` from its first home and in
  `red-28c.log` against a scratch copy of the package with the old preflight).
- `test_drain_plan.py`: `test_check_env_reads_the_difficulty_the_ticket_declares` (red: the preference followed the
  tracked spec's missing difficulty).
- `test_dispatch_re_preflight.py`: `test_a_ticket_s_fingerprint_reads_its_story_file_and_its_plan` (red:
  `spec:missing`).
- `test_ticket_dispatch_readers.py`: `test_a_ticket_whose_worktree_plan_reads_blocked_blocks_its_station_naming_the_condition`
  (red: the run read as an environment failure, with no blocking condition).
- The guard's mutant is the overlap the first test plants; with the in-flight read reverted (the unchanged code) it
  is red.

### Evidence

- The five modules of the Then and `test_dispatch.py`, `test_dispatch_fleet.py`: 542 passed (`green-28.log`).
- mypy over `pyforge.marshal`: no issues in 217 files (`mypy-28.log`); ruff check and format clean.
- Suites, with the marshal env's `bin` on `PATH` (`w3-marshal-a/end28-*.log`): package half 14145 passed and 17
  skipped, plus 27 passed and 4 skipped outside `unit`/`meta`, no failure; live half 638 passed, 2 failed, both the
  compiled skill's anchors in `cli/dispatch.py` (`test_skf_domain_skill.py`, red since Story 139.26 moved the
  file's lines; the lead re-anchors at integration). After the `--stories` test moved to its live module,
  `test_drain_reads_the_ticket_tree.py` and `test_drain_plan.py`: 99 passed (`green-28c.log`).
- The cross-station ratchets: exit 0 (`w3-marshal-a/end28b-ratchet-*.log`).
- Closes DW-marshal-139-2-2 and DW-steward-165-12.

### Reviews and `done`, 2026-12-17 (the lead session)

- Two rounds by one separate session (operator ruling (bx)), with Stories 139.26 and 139.29 of the same lane. The full
  review: PASS, no send-back, with D1 (medium: `drain --plan --stories` called a ticket the launch refuses with
  `MRS-DISP-070` one that would dispatch, in two variants) and two test gaps (D4, D5). The narrow re-review of the
  fix-now: PASS; the plan's refusal equals the launch's, message for message, for a ticket waiting on an unfinished one
  and one with no declared surface, and the follow-up exception is load-bearing and safe; it found E1 (medium,
  older than the round: a `--stories` key written before the move answered `MRS-DISP-005`). As the reviewers measured:
  `ticket_row` starts no process; planted overlaps (a surface only in the plan, a journal keyed in v6 form) give
  `MRS-DISP-034`; this Story's module set 174 passed; 14 mutants in round 1, 12 killed (D4 and D5 survived), and each
  round-2 test kills its mutant.
- Decisions of the lead session (under the operator's standing word 'Pre-approve, keep final gate (Recommended)'; not
  the operator's words): D1, D4 and D5 fixed now; E1 fixed now, test-proven, with no further review round, the
  review budget being spent (`068c7540b0`: `drain --plan` resolves a v6-form key through `ticket_row`); at
  integration, the drain-plan findings comment of `core/findings.py` names the codes and behaviour the fix left
  (`df8215b687`).
- Landed on the wave-3 integration branch `bmad-v7-wave-3-2026-12-17` by the merge `601717840b` (lane commits
  `21fda0432d`, `8372356e90`, `3c4a588549`, `068c7540b0` and `8bbe03312e`, with Stories 139.26's and 139.29's), then
  `df8215b687`.
- Open: nothing of this Story's. DW-marshal-139-2-2 and DW-steward-165-12 are resolved in the wave's closeout.

## Covers (v7 ids)

Named 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200), so that the plan carries every id its entry covers: `MARSHL-CAP-163`, `MARSHL-CAP-274`, `MARSHL-CAP-307`.
