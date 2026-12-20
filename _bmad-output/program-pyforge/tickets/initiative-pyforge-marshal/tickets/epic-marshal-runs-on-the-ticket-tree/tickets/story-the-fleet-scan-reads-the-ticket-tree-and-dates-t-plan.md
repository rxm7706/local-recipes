---
title: "139.14: the fleet scan reads the ticket tree and dates the chain's stages from it"
type: chore
ticket: 14
created: '2026-12-12'
status: done
story: 139-14-the-fleet-scan-reads-the-ticket-tree-and-dates-the-chain-s-stages-from-it
spec: spec-pyforge-marshal
difficulty: 'large'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
surface: ["scripts/fleet_scan.py", "tests/scripts/test_fleet_scan_archive.py", "tests/scripts/test_fleet_scan_consumers.py", "tests/scripts/test_fleet_scan_ticket_tree.py", "src/shared/packages/pyforge-doctor/tests/unit/test_fleet_scan_currency_feeds.py", "src/shared/packages/pyforge-doctor/tests/unit/test_fleet_scan_pitch_roster.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/architecture-pyforge-marshal-2026-07-25/architecture-pyforge-marshal-2026-07-25.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - src/shared/packages/pyforge-core/src/pyforge/core/planning_store.py
  - src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/ticket_status.py
  - src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/ticket_store.py
  - scripts/bmad_v7_convert.py
warnings: []
deferred:
  - summary: >-
      Three tests of doctor's live layers-audit half write their fixture in the v6 layout (`_bmad-output/projects/<p>/planning-artifacts`, a `specs/spec-<p>/` folder and a `product-brief-<p>.md`) and assert the scan finds the Spec and the brief there; the scan reads only the store since this Story, so they fail: `test_reports_present_and_missing_layers`, `test_full_applicable_layers_reports_ok`, `test_the_judged_trees_fleet_scan_is_data_never_executed`. Their fixtures, and the guard at `board.py:1358` that still demands the v6 tree, move with doctor Story 83.10, which needs this Story; its Surface names the layers-audit unit tests, not this file's path, and the lead session adds the path to it.
    evidence: |-
      2026-12-12, the end bar of this lane: the three ids are new in doctor's live half (`pyforge-doctor`), each `assert 'spec' in ['dream', ...]`; the other three tests of the module, red at first with a ModuleNotFoundError, pass after `a8289490e8`.
      2026-12-12, the separate review of Story 139.14: the reds are fixture and code. `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py:1358` (`pa = root / "_bmad-output" / "projects" / project / "planning-artifacts"`) makes the layers audit unevaluable (`chain-layers-audit-unevaluable`, "planning-artifacts missing"), and the batch discovery at `board.py:1484` reads the same v6 folder; the asserts are at `:98`, `:151` and `:272`. The lead session's decision: doctor Story 83.10's brief carries it.
    location: src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_board_chain_layers_audit.py:98
    severity: medium
  - summary: >-
      Three comments and a docstring outside this Surface still name readers this Story retired: steward's `sprint_ledger_query.py` (`fleet_scan.dashboard_id_to_status`), doctor's `sources/factory.py` and `scripts/bmad_drift_check.py` (`apply_tracked_ledger`).
    evidence: |-
      2026-12-12, `grep -rn` over src, scripts and tests after `fc0d73b804`.
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/sprint_ledger_query.py:986
    severity: low
  - summary: >-
      The script still holds v6 readers outside the chain-currency path: `resolve_project` and `PROJECT_SOURCES`, `scan_projects`, `check_project_coverage`, `apply_loop_inflight`, `done_ids_from_git`, `apply_git`, `scan_campaign`, `scan_deferred`, `_story_spec_path`, `scan_timing`, `apply_owner` and `build_status` read `_bmad-output/projects/`. `scan_fleet` reaches none of them; doctor's `sources/board.py` reaches `scan_projects` (doctor Story 83.10) and `scripts/docs_roadmap.py` reaches `scan_deferred`; outside the script `resolve_project` and `PROJECT_SOURCES` are read by conda-forge-expert's `tests/meta/test_dashboard_resolve_project.py`, `scan_timing` by `test_dashboard_scan_timing_wall_clock.py` in the same folder, `done_ids_from_git` by `tests/scripts/test_local_branch_full_ref_scripts.py`, and `PROJECT_SOURCES` also by `scripts/promote_sprint_status.py` and a marshal test. They retire with the Stories that move their callers (marshal 139.6, doctor 83.10, herald 74.3).
    evidence: |-
      2026-12-12, the call closure of `scan_fleet` computed over the script's AST, and `grep -rln` of each name over src, scripts, tests and .claude/skills.
    location: scripts/fleet_scan.py:211
    severity: low
  - summary: >-
      `_spec_open_questions` reads a station's `spec-<chain>/SPEC.md`; after steward Story 164.4's fold the Spec's text is the initiative ticket and the count reads 0. The fold points it at the ticket.
    evidence: |-
      2026-12-12, this Story's reading 4: the Spec stage moves to the ticket after the fold, the open-question count does not.
      2026-12-12, the lead session's decision on the separate review of Story 139.14: the re-pointing is part of the post-fold integration change.
    location: scripts/fleet_scan.py:1706
    severity: low
  - summary: "three mutations of `scan_fleet` survive its tests: the spec stage taking the initiative ticket in place of the spec file (`:1201`), the required-stage list not leaving out a merged stage (`:1927`) and the empty-rows early return of the status count (`:1280`)"
    evidence: "2026-12-12, the separate review of Story 139.14 (15 mutants, 12 killed; none of the three is on a Then). At `:1201` the fixture plants dates that make both choices give the same stage dates (`tests/scripts/test_fleet_scan_ticket_tree.py:36`, `_PLANTED`); at `:1927` only the `of` and `complete` fields change, and no test asserts them; at `:1280` the branch is unreached, since a tree with no store raises `TicketTreeError` first and a zero-ticket initiative scans fine. The lead session's decision: the wave 2 integration change adds the three tests."
    location: "scripts/fleet_scan.py:1201"
    severity: low
  - summary: "two tests of conda-forge-expert's meta suite are red on the converted tree: `test_project_sources_is_derived_and_non_empty` and `test_backward_compat_attributes_present_for_doctor_pin`, since `PROJECT_SOURCES` is empty"
    evidence: "2026-12-12, the separate review of Story 139.14: both are red at the lane's start and at its head (not caused here), and `cfe-regression-net.yml` fires on `scripts/fleet_scan.py`. The lead session's decision: the wave 2 integration change repairs them, in a commit whose subject starts `retro(cfe):`."
    location: ".agents/skills/conda-forge-expert/tests/meta/test_dashboard_resolve_project.py:196"
    severity: medium
  - summary: "`scripts/fleet_scan.py` reaches pyforge-marshal's status table by a path on `sys.path`, so a copy of the script alone, as doctor's live tests make, breaks with `ModuleNotFoundError: pyforge.marshal` over a kit store that holds a ticket"
    evidence: "2026-12-12, the separate review of Story 139.14: on the real tree the output is identical in six environments; the copy-alone case fails. The build kept the runtime import of `ticket_status` (a decision of the lead session) and made a store with no ticket skip it. The lead session's decision: doctor Story 83.10's brief carries the way out, ticketless initiatives or a way to reach `pyforge.marshal` when the script is copied alone, with the three tests of the first entry."
    location: "scripts/fleet_scan.py:107"
    severity: medium
---

# 139.14: the fleet scan reads the ticket tree and dates the chain's stages from it

## Intent

`scripts/fleet_scan.py` finds each stage of a station's chain, and each story's status, in the station's initiative
of the BMAD v7 ticket store, so chain currency, the fleet view and the pages built on the scan read the store that
exists (spec-pyforge-marshal:MARSHL-CAP-60, amended 2026-12-06 and 2026-12-07).

### Readings this Story makes

1. "Story statuses come from `pyforge.core.ticket_tree.status`": read as the ticket tree's no-process reader,
   `ticket_tree.read_statuses`, the same join `tickets.py status` makes, so the scan starts no `uv` process per
   initiative (doctor's chain-layers audit runs it in-process). The statuses are counted through marshal's one
   table, `pyforge.marshal.core.ticket_status.tally` (Story 139.11), which the script reaches from the checkout's
   `src/shared/packages/pyforge-marshal/src` as it reaches pyforge-core's.
2. "`parse_sprint_status` and its readers retire": the scan's own readers retire (seventeen names, held gone by
   `tests/scripts/test_fleet_scan_consumers.py`). The parser itself stays: `scripts/promote_sprint_status.py` and
   `scripts/deck_facts.py` import it, and marshal's land reaches it, outside this Surface (marshal Story 139.6,
   herald Story 74.3). The consumers test holds that it stays only while an importer reaches it.
3. The sprint stage: the sprint ledger retired into the ticket tree, whose breakdowns (`tickets.toml`) hold both the
   epics and what `tickets.py status` reads, so a station's sprint stage is those breakdowns and is reported as
   merged into the epics, with the epics' dates.
4. "The Spec and the PRD are one stage where one ticket holds both": a station's Spec stage is its `spec-<chain>/`
   folder while one exists (before steward Story 164.4's fold) and its initiative ticket with the initiative's
   `.memlog.md` after; its PRD stage is its PRD documents, and, where it has none and the initiative ticket carries
   requirement lines derived from a PRD (`- R1 (FR-1): …`, after the fold `- <PREFIX>-REQ-<n> (FR-<n>): …`), the
   ticket. A stage all of whose files an earlier stage holds is merged into it (`_merged_stages`), carries its
   dates, and is never a gap.
5. The guild initiative's row: every initiative `planning_store.initiatives()` names is a chain of its own, keyed by
   `_initiative_project` (`pyforge-<station>`, and `guild` for the guild, the name `planning_store` takes), so the
   guild gets a row with the stages it holds; the four governance Specs keep their own rows under
   `docs/governance/` until the fold moves them.
6. Which dates make a stage current stays doctor's rule (`_currency`, `_FEEDS` and the grace window are unchanged);
   this Story changes which files date each stage.

## Boundaries & Constraints

- The scan reaches the store only through `pyforge.core.planning_store` and `pyforge.core.ticket_tree`; no store-path
  literal enters `scripts/fleet_scan.py` (`tests/scripts/test_planning_store_has_one_resolver.py`).
- `tests/scripts/test_fleet_scan_consumers.py` is also on doctor Story 83.10's Surface: changed only to hold the
  retirement (one tuple, one test). The architecture spine is also on marshal Story 139.21's Surface: AD-72's text is
  handed to the lead, not edited here (the converted store's files are re-applied by the lead's own conversion run).
- Doctor's `sources/board.py`, `scripts/chain_currency_sweep_check.py` and the runbook are doctor Story 83.10's; the
  scan keeps every name they reach (`scan_fleet`, `_stage_globs`, `_resolve`, `FLEET_STAGES`, `FLEET_NA`, `FLEET_UX`,
  `_pixi_tasks`, `REPO_ROOT`).

## Acceptance Criteria

- Given the scan read the v6 planning folders, when it reads the store, then on a kit-built store with planted dates
  it returns each stage's date and names a stage that has no file
  (`test_each_stage_of_the_store_is_dated_and_a_stage_with_no_file_is_named`).
- Then on the converted tree `scan_fleet` returns a row for each of the eight stations and the guild, every stage
  that has files dated (`test_the_converted_tree_dates_every_stage_with_files_for_each_initiative`); the guild row
  carries the stages it holds (`test_every_initiative_the_store_names_is_a_row_the_guild_with_what_it_holds`).
- Then a `built` story is counted as `built` and in no `done` count
  (`test_a_built_story_is_counted_as_built_and_in_no_done_count`).
- Then one ticket holding the Spec and the PRD is one stage, reported merged
  (`test_one_ticket_holding_the_spec_and_the_prd_is_one_stage_reported_merged`,
  `test_a_ticket_with_no_requirement_lines_leaves_the_prd_a_gap`).
- Then the two `tests/scripts` modules and doctor's two fleet-scan modules exit 0, each moved to the store or
  deleted with its reader, the count named (see Result).

## Binding

- Capability: spec-pyforge-marshal:MARSHL-CAP-60 (amended 2026-12-06 and 2026-12-07); MARSHL-CAP-80, MARSHL-CAP-81, MARSHL-CAP-83, MARSHL-CAP-84 and
  spec-pyforge-testing-charter:TEST-CAP-1 (realized); AD-72 amended (text handed to the lead).
- Dream: `docs/dreams/pyforge-marshal.md`, the entry "Marshal runs on the ticket tree" (2026-12-06); operator rulings
  2026-12-07 (ai), (al) and (aw).
- Epic: 139 of `spec-pyforge-marshal`, wave 2; lane branch `v7-w2-marshal-n`, cut from `47990e8e02`.
- Spec surface, `SPEC.md` text, the memlog, the ledger key and `done`: the lead session's.

## Verification

- `pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_fleet_scan_ticket_tree.py tests/scripts/test_fleet_scan_archive.py tests/scripts/test_fleet_scan_consumers.py tests/scripts/test_planning_store_has_one_resolver.py -q` exits 0.
- `pixi run --frozen -e pyforge-doctor python -m pytest src/shared/packages/pyforge-doctor/tests/unit/test_fleet_scan_currency_feeds.py src/shared/packages/pyforge-doctor/tests/unit/test_fleet_scan_pitch_roster.py src/shared/packages/pyforge-doctor/tests/unit/test_sources_board_chain_layers_audit.py -q` exits 0.
- `pixi run --frozen -e pyforge-guild lint-types` exits 0.

## Result

Built on `v7-w2-marshal-n` from `47990e8e02`. Commits: `fc0d73b804` (the scan's own sprint-status readers
retire), `536869568d` (the scan reads the store), `a8289490e8` (the scan loads without pyforge-marshal where the
store holds no tickets), `fe074eee4d` (the `_stage_globs` docstring names the initiative's artifacts), and the plan
commits.

**Each Then, its test, red first** (logs in the lane's scratch folder, `lane-marshal-n/`):

- Each stage dated and a stage with no file named: `test_each_stage_of_the_store_is_dated_and_a_stage_with_no_file_is_named`;
  red on the pre-store scan (`red-store-kit-and-archive.log`: every store stage `('', '')`).
- A row per initiative on the converted tree, every stage with files dated:
  `test_the_converted_tree_dates_every_stage_with_files_for_each_initiative` (red: `red-store-live.log`, no
  initiative row) and `test_every_initiative_the_store_names_is_a_row_the_guild_with_what_it_holds` (red: no
  initiative row).
- `built` counted as `built`, never `done`: `test_a_built_story_is_counted_as_built_and_in_no_done_count` (red:
  progress `''`, no `stories`).
- Spec and PRD one stage, merged: `test_one_ticket_holding_the_spec_and_the_prd_is_one_stage_reported_merged` and
  `test_a_ticket_with_no_requirement_lines_leaves_the_prd_a_gap` (red: no `merged`; `prd` not a gap).
- The scan's sprint-status readers gone: `test_the_scans_own_sprint_status_readers_are_gone` (red on the start
  tree, `red-consumers.log`: 17 names present).
- The scan loads where the store holds no tickets: doctor's `test_live_sources_board_chain_layers_audit.py`
  `test_cap3_checkpoint_findings_use_pass_fail`, `test_isolation_does_not_credit_sibling_project_artifacts` and
  `test_batch_audit_equals_each_project_alone_and_scans_the_fleet_once` red against `536869568d` (the end bar's
  doctor live half: `ModuleNotFoundError: No module named 'pyforge.marshal'`), green after `a8289490e8`.
- The modules on the Surface: `tests/scripts/test_fleet_scan_archive.py` moved to the store (one test,
  `test_an_absorbed_spec_keeps_its_station_when_owner_dream_points_at_the_archive`, builds its Spec folders in a
  kit store; red on the pre-store scan: no `satellite-follow-up` chain); `tests/scripts/test_fleet_scan_consumers.py`
  gained one test. Doctor's `test_fleet_scan_currency_feeds.py` and `test_fleet_scan_pitch_roster.py` read no
  planning path: 0 tests moved, 0 deleted; both exit 0 on the new scan.

**The stages the scan derives from the converted tree** (`derive_stages.py` on the lane, 2026-12-12): each of the
eight stations has files of its own for dream, deck, spec, research, brief, prd, arch, context, epics, tea, gates,
code, verify and retro; sprint is merged into epics; ux has no file and is not required. The guild holds spec
(its initiative ticket, its one file) and context; every other stage has no file. Story counts read through the status table:
herald 204/212, marshal 592/616, atlas 176/182, warden 101/103, mason 149/155, doctor 226/243, scribe 94/104,
steward 618/661 (done/total); `built` 0 in every station today.

**The bar** (failing or erroring ids, start `47990e8e02` / end): marshal package 7/7 and 0/0, marshal live 70/70,
doctor package 0/0, doctor live 107/110, `tests/scripts` in pyforge-ci 3/3, in pyforge-guild 8/8; every start id
fails at the end too. The marshal halves ran at `536869568d`; the two later commits change only `_story_counts`'s
empty case and a docstring, and the doctor and `tests/scripts` halves, the guard and lint-types ran at `fe074eee4d`. The three new ids are doctor's layers-audit fixtures in the v6 layout, the first deferral,
for doctor Story 83.10.

**Ratchets:** `test_station_exclusions_only_shrink.py` 18 passed at start and end;
`test_station_tests_trigger_map.py` the same 8 failures with identical messages at start and end. No line of
either names a file of this Story.

**Store guard:** exit 0. **lint-types:** exit 0.

**`tickets.py status`** joins this plan: the reader gives `139.14` with this file as its plan, and the status
the plan carries.

### For the lead

1. spec-pyforge-marshal MARSHL-CAP-60, *intent*, the two markers (through the memlog and `bmad-spec`). Current:
   "*(amended 2026-12-06, the move to BMAD v7, operator ruling (a); unbuilt; Stories 139.14 and 139.18, blocked)*" and
   "*(amended 2026-12-07, operator rulings (al): …, (aw): … and (ai): …; unbuilt; Stories 139.14 and 139.18, blocked)*".
   Proposed: replace "unbuilt; Stories 139.14 and 139.18, blocked" in each with "the scan built 2026-12-12 by Story
   139.14; the views unbuilt, Story 139.18".
2. spec-pyforge-marshal MARSHL-CAP-81, *success*. Current clause: "a freshly-added project with the standard layout is
   picked up by `apply_sprint_status()` with zero `scripts/fleet_scan.py` edits". Proposed, appended to the bullet:
   "*(amended 2026-12-12, marshal Story 139.14:)* `apply_sprint_status()` retired with the scan's other readers of the
   sprint status; a new initiative is a chain of the fleet scan the moment `pyforge.core.planning_store.initiatives()`
   names it, with zero `scripts/fleet_scan.py` edits, and `PROJECT_SOURCES` stays only for the importers outside the
   scan until they move."
3. AD-72 (marshal architecture spine, `#### AD-72`, end of its *Rule* paragraph), proposed: "*(Amended 2026-12-12,
   marshal Story 139.14:)* after the move a station's one story source is its initiative's ticket tree, the
   `tickets.toml` breakdowns and the plans beside them, read through `pyforge.core.ticket_tree`; its `epics.md` is the
   read-only `archive-v6/epics.md`, and `epics_role` decides nothing on the tree. The fleet scan's chain-currency path
   (`scan_fleet`) reads no `epics.md`, sprint feed or ledger twin."
4. Memlog event (spec-pyforge-marshal `.memlog.md`): "2026-12-12 — marshal Story 139.14 built, in review:
   `scripts/fleet_scan.py` dates each stage of a station's chain from its initiative through
   `pyforge.core.planning_store`, counts its stories through `pyforge.core.ticket_tree.read_statuses` and marshal's
   `ticket_status.tally` (`built` its own count, never `done`), reads every initiative, the guild's included, and
   reports a stage that shares every file with an earlier one as merged (sprint into epics; the PRD into the Spec
   where the ticket holds the requirement lines). The scan's seventeen readers of the sprint status retired;
   `parse_sprint_status` stays for its importers outside the scan. MARSHL-CAP-60 (the scan), MARSHL-CAP-81 amended, AD-72 amended."
5. Surface reconcile: add `tests/scripts/test_fleet_scan_ticket_tree.py` to spec-pyforge-marshal's surface, beside
   `scripts/fleet_scan.py`; a scoped stamp for `scripts/fleet_scan.py` under spec-pyforge-marshal and
   spec-pyforge-testing-charter (both list it in the baseline).
6. Contract rows: none; no station command, exit code, flag or output changes.

### Reviews and `done`, 2026-12-12 (the lead session)

One review round, `PASS` (reviewer `a81c1244aa7ae5b0d`, lane `v7-w2-marshal-n`, `47990e8e02..8c2b1a808c`), so
`review_loop_iteration` is 1. It sent nothing back.

Measures, as the reviewer took them: 15 mutants on `scripts/fleet_scan.py`, 12 killed; the three survivors are low and
none is on a Then (a deferral above). The 17 retired readers are removed and have no caller (an AST diff and
`git grep -w`). `scan_fleet` reads no v6 artifact (a static closure and a runtime audit of 4,104 opens). On the real
tree the output is identical in six environments. Suites: 195 failing ids at the start and 198 at the head, the three
new ones in doctor's live half (`test_live_sources_board_chain_layers_audit.py`); `lint-types` exit 0; the ratchets the
same. The review found the three doctor reds are both fixture and code: the guard at
`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py:1358` still demands the v6 tree, and the
asserts are at `:98`, `:151` and `:272` of the test file.

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):
1. Doctor Story 83.10's brief carries the three red doctor tests: it moves `board.py:1358` and the batch discovery at
   `board.py:1484`, writes v7 fixtures, finds a way for ticketless initiatives or a way to reach `pyforge.marshal`
   when the script is copied alone, and adds the test file's path to its Surface. Story 83.10 starts after this Story
   lands and turns them green in the same wave.
2. The three surviving mutants' tests and the two red `PROJECT_SOURCES` tests of conda-forge-expert's suite go to the
   wave 2 integration change (the second under a commit whose subject starts `retro(cfe):`).
3. The runtime import of `ticket_status` is kept; `read_statuses` (it starts no process) is kept; `parse_sprint_status`
   is kept until its last importers move.
4. The re-pointing of `_spec_open_questions` at the initiative ticket is part of the post-fold integration change.
5. At this close the memlog line names MARSHL-CAP-60 as "the chain-currency scan (`scan_fleet`)", as the review
   corrected. The status tags of MARSHL-CAP-60 name Stories 139.14 and 139.18 both, so they are rendered when Story
   139.18 is done. MARSHL-CAP-81's success sentence, AD-72's text and the retired-reader names are left for the lead
   session's spec-text pass; the review's corrections to them are below.

Corrections the review made to the build's texts under "For the lead" (the lead session applies them): (a) the MARSHL-CAP-60
markers read "the chain-currency scan (`scan_fleet`) built 2026-12-12 by Story 139.14; the script's other v6 readers
retire with 139.6, doctor 83.10 and herald 74.3; the views unbuilt, Story 139.18"; (b) for MARSHL-CAP-81, a new initiative
becomes a chain once its folder exists (`_fleet_chains` requires `folder.is_dir()`), and `PROJECT_SOURCES` is also used
by the script's own `scan_projects` and `apply_*`; (c) AD-72 is true, with the caveat that doctor's `board.py:652`
`epics_role` still decides on v6 paths until doctor moves; (d) deferral 1 cites `:98` and names `board.py:1358`; (e)
deferral 3's "no caller outside the script" is false, and its entry is corrected.

Landed on the wave's branch by cherry-pick: lane `v7-w2-marshal-n`, 6 commits, `92ac8d0727` (the plan, in progress)
to `b3a6d2aea9` (the plan, moved to in-review); the lane's files equal the wave tip's. The fleet-scan tests in the
`pyforge-ci` environment pass (17).

Stays open: seven deferral entries in this plan, three medium (the doctor reds, the two red tests of conda-forge-expert's
suite, the copy-alone import) and four low; doctor Story 83.10 (the doctor reds and the guard); the scan's other v6
readers (entry 3), which retire with doctor Story 83.10 and herald Story 74.3 (Story 139.6 is done and its landed files
include no change to `scripts/fleet_scan.py`); the wave 2 integration change; the lead session's spec-text pass
(MARSHL-CAP-60's markers after Story 139.18, MARSHL-CAP-81, AD-72). No operator-run proof is owed.

## Spec Change Log

(none in this lane; the lead's texts are under *For the lead*)

- 2026-12-12: passed the separate review; closed `done` by the lead session (see "Reviews and `done`" in Result).

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `TEST-CAP-1`. Restored: `TEST-CAP-1` from `archive-v6/epics.md` line 13006 (Story 139.14's `**FR/AD:**` line: `spec-pyforge-testing-charter:CAP-1`).
