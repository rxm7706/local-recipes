---
title: '139.18: fleet-picture, watch and status read the ticket tree'
type: chore
ticket: 18
created: '2026-12-12'
status: done
story: 139-18-fleet-picture-watch-and-status-read-the-ticket-tree
spec: spec-pyforge-marshal
difficulty: 'medium'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
surface: ["scripts/fleet_picture.py", "tests/scripts/test_fleet_picture_baseline_drift_attention.py", "tests/scripts/test_fleet_picture_ci_pauses.py", "scripts/worktree_sweep.py", "tests/scripts/test_worktree_sweep.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/watch.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/status.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/status.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/schemas/status.json", "src/shared/packages/pyforge-marshal/tests/unit/test_watch.py", "src/shared/packages/pyforge-marshal/tests/unit/test_status.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/layer_savings_sources.py", "src/shared/packages/pyforge-doctor/tests/meta/retired_planning_path_baseline.json", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/init.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-runs-on-the-ticket-tree/tickets/story-one-table-maps-every-ticket-status-built-among-t-plan.md
  - src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py
  - src/shared/packages/pyforge-core/src/pyforge/core/planning_store.py
  - docs/dreams/pyforge-marshal.md
warnings: []
deferred:
  - summary: "fleet-picture still reads the drain queue's order_overrides from the v6 planning-artifacts path, which the move removes; its projection then counts no queue"
    evidence: "`scripts/fleet_picture.py` DRAIN_QUEUE_PATH, under `_bmad-output/projects/pyforge-marshal/planning-artifacts/`; doctor's guard baseline keeps the script's planning-artifacts row at 1 for it. The lead session's decision, 2026-12-12: the wave 2 integration change fixes it (fix-now)"
    location: scripts/fleet_picture.py:105
    severity: low
  - summary: "The fleet's missing-spec escalation now reads its backlog from the ticket tree, but the glob it tells the operator to author is still a v6 story spec under planning-artifacts/specs"
    evidence: "`src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py` gather_fleet_missing_spec_escalations calls expected_story_spec_glob in `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch.py`, which builds planning_specs_dir; the dispatch launch's own move (seed and dispatch, Story 139.17) owns what replaces it. The build cited `:4918`; read at the close on the wave's branch, `gather_fleet_missing_spec_escalations` is at `:4835` and its call of `expected_story_spec_glob` at `:4865`. The lead session's decision, 2026-12-12: the wave 2 integration change fixes it (fix-now), since Story 139.17 has landed"
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py:4865
    severity: low
  - summary: "The spec-surface allowlist's reason for fleet_picture.py still says it reads the tracked sprint ledgers; the two scripts move to this Spec's surface in the lead's reconcile, which removes or rewrites both rows"
    evidence: "`scripts/spec_surface_allowlist.txt` rows for scripts/worktree_sweep.py (:35) and scripts/fleet_picture.py (:50). The lead session's decision, 2026-12-12: the rows go with the lead's surface reconcile of this close; this close does not touch them"
    location: scripts/spec_surface_allowlist.txt:50
    severity: low
  - summary: "1,043 done tickets still read \"no merge seen on main\" after the fix: 139 are keys the loop's bare merge subject names but several stations hold, and 904 have no subject the grammar reads"
    evidence: "measured on a scratch clone of main (16,017 subjects), 2026-12-12; the 139 would be attributed by the merge's first-parent diff paths as doctor's `bare_merge.py` does (Story 27.5), which needs a VcsPort read of a merge's paths, `commit_subjects` gives subjects only; the 904 are squash-merge subjects such as `marshal: Epic 1 (1.2/1.3/1.10) ... (#139)` and PR branches naming several keys (PR #1127, 28.28 to 28.30)"
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/promotion.py:255
    severity: medium
  - summary: "`marshal status --project <slug> --format json` still lists every ticket of the station (steward 130 KB, 661 rows; marshal 122 KB), the form `marshal-run-watch` reads; only the fleet summary counts the landed ones"
    evidence: "measured 2026-12-12 on a scratch clone; the Then's tests read a station's view with every row (`landed` with `merged: true`), and no consumer found needs them; a station view that counts the landed rows too would cut it to about 60 KB"
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/status.py:1862
    severity: low
  - summary: "The path filter of the CI job that runs `tests/scripts` does not name the marshal and core modules `scripts/fleet_picture.py` and `scripts/worktree_sweep.py` import by path, so a change to one runs their tests only through the station suites"
    evidence: "the build's root handoffs: `core/{ticket_status,model,findings}.py` of marshal and `{ticket_tree,planning_store,roster}.py` of core; `.github/workflows/pyforge-station-tests.yml` lists tests/scripts files in its `paths:`; the lead's integration change owns the workflow and steward's `ROOT_HANDOFF_INPUTS`. Read at the close: the `paths:` filter of `pull_request` starts at line 46 of the workflow and that of `push` at line 110"
    location: .github/workflows/pyforge-station-tests.yml:46
    severity: low
  - summary: "`_seed_marshal_tree` is written twice, in two fleet-picture meta tests"
    evidence: "`tests/meta/test_fleet_picture_attention_dispatch_refused.py:53` and `tests/meta/test_fleet_picture_landing_findings.py:52`, both under src/shared/packages/pyforge-marshal; each seeds a kit-built store for fleet-picture"
    location: src/shared/packages/pyforge-marshal/tests/meta/test_fleet_picture_landing_findings.py:52
    severity: low
  - summary: "the sole-holder test for a bare `Merge <key> into main` assumes each station's tree lists all of that station's keys: `Merge 23-7` was atlas 23.7, which atlas's tree does not list, and doctor's tree holds 23.7"
    evidence: "2026-12-12, the separate re-review of Story 139.18 (harmless today; it named `core/promotion.py:255`, where `legacy_merged_story_keys` takes the answer of `_keys_held_elsewhere`, the test). The lead session's decision: a low deferral, no owner named."
    location: "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/status.py:1786"
    severity: low
  - summary: "`_keys_held_elsewhere` loops the eight stations of `pyforge.core.roster.STATIONS` and not the guild's initiative, so a key the guild alone holds is not seen as held elsewhere"
    evidence: "2026-12-12, the separate re-review of Story 139.18."
    location: "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/status.py:1790"
    severity: low
  - summary: "no test pins the zero count line of `ticket_board_lines` (the re-review's mutant N10): a board with no `done` ticket without a merge prints no count line, and nothing asserts it"
    evidence: "2026-12-12, the separate re-review of Story 139.18 (16 of 18 mutants killed; N05 is equivalent)."
    location: "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/status.py:1900"
    severity: low
  - summary: "the flag `marshal status --reconcile-ledger` keeps its v6 name though it now reconciles each plan that reads `done` against the merges on main"
    evidence: "2026-12-12, the lead session's decision on the build's hand-back of Story 139.18: the name is kept, the rename belongs to a later contract Story, which no Story names yet. Renaming a flag changes the contract, and `contract.md` lists it."
    location: "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/status.py:533"
    severity: low
---

<intent-contract>

## Intent

**Problem:** `marshal status` and `marshal watch` still read a station's stories from the v6 ledger twin and
`epics.md` (`cli/status.py` `_reconcile_ledger`, `cli/watch.py` `_parse_queue`), as do `fleet-picture` and
`scripts/worktree_sweep.py`; on the converted tree those files are gone, so the views show nothing, and nothing in
production calls the status table's board view (`core/status.ticket_board_view`, Story 139.11), so `built` is shown
nowhere and `MRS-STATUS-019` is reachable from no verb.

**Approach:** each view reads a station's tickets through `pyforge.core.ticket_tree.read_statuses` and shows each
through the status table: `marshal status` and `marshal watch` through the one board view, which gains a `blocked`
ticket's `blocked_reason` and a `done` ticket's merge on `main` (a `done` ticket shows as landed only with its
merge); `--reconcile-ledger` compares the plans' `done` with the merge evidence and writes nothing;
`fleet-picture` counts by the table's totals, `built` its own column in no `done` or progress figure; the sweep
reads the ticket tree and finds dispatch runs through `planning_store.execution_dir`, as the savings readers do; the
text forms of `marshal homes` and `marshal status` show a parked home as parked. Tests first, red.

Ledger key: `139-18-fleet-picture-watch-and-status-read-the-ticket-tree`. Type / Effort / Deps: chore / M / S-139.4,
S-139.11 (both on this lane's start commit, `47990e8e02`). Flag: none (a chore).

## Boundaries & Constraints

**Always:** each test first and red, its log in the lane's scratch; every status read through
`core/ticket_status.py` (no status literal of this Story's own; the meta-test's pins only shrink); fixture stores built
with `pyforge.testing_kit.ticket_store`; the views driven through their functions with fakes, never against a real
loop home.

**Never:** re-derive what the ticket tree's script judges; touch doctor Story 83.11's ATTENTION probe in
`scripts/fleet_picture.py`; change the landing's ledger rewrite (`core/status.py` `render_ledger_*`, Story 139.6);
change `cli/dispatch.py` beyond `gather_fleet_missing_spec_escalations`; commit under `_bmad-output/` except this plan;
edit a `tickets.toml`, `SPEC.md`, memlog, ledger or Dream.

## Acceptance Criteria

As the Story's Given / When / Then / And in the archived `epics.md` (`### Story 139.18:`), read on a kit-built store,
with the lead's amendments of 2026-12-12: the Surface gains `cli/dispatch.py` for
`gather_fleet_missing_spec_escalations`; the board view's row count, title, order and finding subject are pinned.

## Binding

- Capability: spec-pyforge-marshal:MARSHL-CAP-60 (amended 2026-12-06 and 2026-12-07) and spec-pyforge-marshal:MARSHL-CAP-312
  (re-derived 2026-12-07); MARSHL-CAP-5, MARSHL-CAP-154, MARSHL-CAP-155, MARSHL-CAP-254 and MARSHL-CAP-259 realized; no AD moves.
- Dream: `docs/dreams/pyforge-marshal.md` (2026-12-06, 2026-12-07, 2026-12-12); rulings (aw), (cb).
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)', read as the converted-tree rules read it.

## Verification

**Commands:**

- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` -- expected: no failing id the start commit lacked
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-live-test` -- expected: no failing id the start commit lacked
- `pixi run --frozen -e pyforge-guild scripts-lib-test` -- expected: no failing id the start commit lacked; `test_worktree_sweep.py` exits 0
- `pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_planning_store_has_one_resolver.py -q` -- expected: exit 0
- `pixi run --frozen -e pyforge-guild lint-types` -- expected: exit 0

</intent-contract>

## Result

Built on branch `v7-w2-marshal-m` from `47990e8e02`, in four code commits (`9aba1733b8` the marshal views,
`506516d03a` fleet-picture, `fca7b3256e` the worktree sweep, `79e297258b` the skill's line anchors). Red logs are in
the lane's scratch, `logs/`; each red run used the start commit's source (a `git archive` export of the marshal
package's `src`, or the start commit's script swapped in and restored), except where a planted mutation is named.

**Thens and Ands, each with its test:**

| Then / And | Test | Red first |
|---|---|---|
| `marshal status --format json` shows `built` as awaiting landing, `blocked` with its `blocked_reason`, `done` only with its merge | `tests/unit/test_status.py::TestStatusShowsTheTicketTree` (six tests, the fleet and `--project`, text form too) | `red-status-start-src.log` |
| `marshal watch --format json`, the same | `tests/unit/test_watch.py::test_watch_json_shows_built_awaiting_landing_blocked_with_its_reason_and_done_only_with_its_merge`, `test_watch_text_names_each_ticket_the_operator_acts_on`, `test_watch_shows_the_board_when_no_run_is_found`, `test_default_ports_read_the_board_through_marshal_status_s_reader` | `red-watch-start-src.log` |
| watch's queue from the ticket tree (was `epics.md` minus the ledger's `done`) | `test_the_queue_is_the_board_s_unfinished_tickets_in_build_order`, `test_default_ports_discover_projects_and_leave_the_queue_to_the_board` | `red-watch-start-src.log` |
| `fleet-picture` names each station's counts by state, `built` its own count in no `done` or progress figure; exit 0 | `tests/scripts/test_fleet_picture_ci_pauses.py::test_main_names_each_station_s_counts_by_state_from_its_ticket_tree`, `test_main_names_a_station_whose_ticket_tree_cannot_be_read_and_still_exits_0` | `red-fleet-picture.log` |
| the reconcile report names a `done` plan with no merge and a merge with no `done` plan, writes nothing, the existing exit codes | `tests/unit/test_status.py::TestReconcileLedgerCli` (restated on kit stores), `TestReconcilePlansVsGit` | `red-status-start-src.log` |
| `test_worktree_sweep.py` exits 0 | its five new tests (`load_ledgers` on the tree, an unreadable tree, `built`/`in-review` kept, `dropped` not live, dispatch runs through `execution_dir`) | `red-worktree-sweep.log` |
| doctor's guard baseline loses this script's rows | `retired_planning_path_baseline.json`: `sprint-status` row removed, `planning-artifacts` 2 to 1; the guard exits 0 | `doctor-guard-1.log` (red until lowered) |
| `marshal homes` and `marshal status` text show a parked home as parked | `tests/unit/test_loop_homes_parked.py::test_homes_text_shows_each_home_as_parked`, `test_status_text_shows_a_parked_home_as_parked_beside_its_run_state` | `red-parked-start-src.log` |
| `schemas/status.json` versions the change | `$id` `...:status.v2`, `data_version` 3; `TestReconcileLedgerCli::test_json_data_payload_matches_status_schema` | `red-status-start-src.log` |
| the savings and idle-timing readers find dispatch runs through `planning_store.execution_dir`, `no-dispatch-journals` where absent | `tests/unit/test_status.py::TestSavingsReadersFindDispatchRunsThroughTheResolver` | `red-savings-start-src.log`; the absent case `red-savings-absent-planted.log` (planted: the `None` guard removed) |
| lead's amendment: `MRS-STATUS-019` reachable from a verb | `TestStatusShowsTheTicketTree::test_a_status_the_table_lacks_is_unevaluable_through_marshal_status` (the reader planted to give a status the table lacks: it maps a plan's unknown status to `blocked` and refuses a story file's) | `red-status-start-src.log` |
| lead's amendment: `ticket_board_view`'s row count, title, order and finding subject pinned | `tests/unit/test_status.py::TestTicketBoardViewPins` (five) | `red-board-pins-planted.log` (planted: rows sorted, titles lowered, cut to 3, the finding's `where` dropped) |
| lead's amendment: `gather_fleet_missing_spec_escalations` reads the ticket tree | `tests/unit/test_dispatch_hotfix.py::test_gather_fleet_missing_spec_escalations_reads_latest_campaign` (restated), `test_a_missing_spec_escalation_names_only_a_ticket_not_yet_started` | `red-escalation-start-src.log` |
| the status-literal pins only shrink | `tests/meta/test_ticket_status_literals_stay_in_the_table.py`: `cli/status.py` 1 to 0 (pin removed), `cli/watch.py` 2 to 1 | `red-meta-pins-old-pins.log` (the old pins on the new source) |

**Bar** (operator ruling (p)), on `79e297258b` against `47990e8e02`, junit ids compared:

- marshal package half: start 12 failed (segment 2: 0), final 12 failed, the same ids; no new id, none repaired.
- marshal live half: start 39 failed and 31 errors (70 ids), final the same 70 ids; no new id, none repaired.
- `scripts-lib-test`: start 8 failed, final the same 8 ids (none in a fleet-picture or worktree-sweep test); the new and restated tests pass.
- `lint-types`: exit 0 on `79e297258b`.
- store guard (`test_planning_store_has_one_resolver.py`, pyforge-ci): exit 0 (15 passed).
- doctor guard: exit 0 (10 passed).
- ratchets: core exit 0 at start and final; steward exit 1 at start and final with the same 8 failing tests, none naming a file this Story touches

**Files outside the Surface** (each where a Then needs it): `tests/unit/test_dispatch_hotfix.py` (the escalation's
test), `tests/unit/test_loop_homes_parked.py` (the parked text Then), `tests/meta/test_ticket_status_literals_stay_in_the_table.py`
(the pins), `tests/meta/test_fleet_picture_attention_dispatch_refused.py`, `test_fleet_picture_landing_findings.py`
and `test_fleet_picture_missing_spec.py` (they seeded a ledger fleet-picture no longer reads; now a kit-built store),
and `.agents/skills/pyforge-marshal/0.1.4/pyforge-marshal/SKILL.md` with `provenance-map.json` (line anchors moved
by name, as Story 139.4 did).

**Notes:** a ticket's ref keys a story (`139.18` as `139-18`); on the real tree every ref matches its `v6_key` but six
steward tickets moved between epics. fleet-picture imports the one stdlib-only table module by path, as it imports
pyforge-core; `test_dispatch_branch_candidates_do_not_import_marshal` now allows exactly that import and pins that
nothing else of marshal loads. The v6 `awaiting-operator` ledger count and its ATTENTION line are gone (the table has
no such status; the live-run state column keeps it); a built story is a watch line.

## Fix after review, 2026-12-12

The separate review (reviewer `a2653ec8f1ffec130`, `47990e8e02..8ba762dff4`) sent the Story back. The lead's decisions of
2026-12-12 went to one fix session, which built them on `v7-w2-marshal-m` in three commits: `2ba6da5969` (the CFE half,
its own `retro(cfe):` commit with the CFE CHANGELOG), `69bd68f038` (marshal's views) and `34964db6e8` (the skill's anchors
the views moved). Each test was red first; the logs
are in the fix session's scratch, `lane-marshal-m-fix/logs/`. The status stays `in-review`.

| Finding | Fix | Test | Red |
|---|---|---|---|
| SB1: two CFE meta tests red, seeds `"backlog"` where `scripts/fleet_picture.py` counts the table's `not-started` | the seeds read `not-started` (and the idle-projection test's, which passed on any unknown word); CFE CHANGELOG line | the 11 CFE meta files that load `scripts/fleet_picture.py` | `sb1-red.log` (2 failed, 399 passed), `sb1-green.log` (401 passed); the split proved by `unsanctioned_commits` returning `[]` (`sb1-not-replaced.log`) and marshal's, steward's and doctor's `not_replaced` tests |
| (a) the loop's merge subjects | see the note below: the bare `Merge <key> into main` lands a done ticket no other station holds, on the board and in the reconcile report: `core.promotion.legacy_merged_story_keys`, `cli/status.py` `_bare_form_keys` | `tests/unit/test_promotion.py` (three), `TestTheBareLegacyMergeSubject` (three) | `red-all.log`; mutants: sole-holder test removed `red-sole-holder-removed.log`, a sibling tree that cannot be read counted as holding nothing `red-failclosed-removed.log`, the report without the form `red-reconcile-union-removed.log` |
| (b) one count line, not one line per ticket | `ticket_board_lines` prints `  N done tickets with no merge seen on main`; the JSON and the report keep each row | `TestTheFleetBoardIsASummary::test_the_text_counts_...`, `test_status_text_names_each_ticket_the_operator_acts_on` (restated), watch's `test_watch_text_names_each_ticket_the_operator_acts_on` (restated) | `red-all.log` |
| the fleet JSON, the landing history | the fleet's boards count a done ticket whose merge is seen (`done_with_merge`) and list the rest; `landed_listed` and `schemas/status.json` say so; the history is asked for only when a ticket reads `done`; the board no longer counts the conforming subjects | `TestTheFleetBoardIsASummary` (counts, one station lists every ticket, no history while nothing is done, no conforming count), `TestTicketBoardViewPins` (two) | `red-all.log` |
| M05: `--project` scoping untested | a test | `TestTheFleetBoardIsASummary::test_project_scopes_the_boards_to_that_station` | red with the scoping removed at `gather_ticket_boards`: `red-m05-scoping-removed.log` |

**What (a) found.** The review's example, `Merge pyforge-marshal/87-17 into main`, was read already (87.17 reads
`landed` before and after; `test_the_scoped_loop_merge_is_already_read_by_merged_story_keys` pins it): the default
template carries the station. The shape that was missed is the loop's merge before 2026-09-18, which names only the key
(`Merge 28-10 into main`: 83 subjects on `main`, epics 4 to 49, naming 81 keys). It carries no station, so it proves a
landing only for a key one station holds: 19 of the 81 keys have one holder, 60 are held by several stations, 2 by none
(measured on the real tree). `merged_story_keys`' own `known_keys` (Story 35.1) is the means; the sole-holder rule is
this Story's, because the own-station set alone would credit every station that holds `5.1` with the one merge of
`Merge 5-1 into main` (157 done tickets credited, 139 of them on keys several stations hold). The rule was checked against git: of the 18 tickets it
credits, 18 had a merge whose first-parent diff touches the holder's own `pyforge-<station>` paths. A sibling station's
tree that cannot be read credits nothing. 87.18 and 28.29 stay "no merge seen": 87.18's work is in commit subjects
(`marshal 87.18: ...`) and 28.29 landed through PR #1127, whose branch names three keys
(`feat/marshal-28-28-28-29-28-30-...`); no merge subject names either.

**Measures** (function calls on a scratch clone of the lane, `main` at `40c9b37f7b`, 16,017 subjects, read twice as
`origin/main` plus `main`; before = the source at `8ba762dff4`, after = `69bd68f038`; nothing run against a real loop home):

| | before | after |
|---|---|---|
| done tickets labelled "no merge seen on main", fleet | 1,061 | 1,043 (marshal 249 to 237, steward 291 to 287, doctor 108 to 106) |
| ticket lines in `marshal status` text, fleet | 1,116 (106,194 chars) | 63 (4,560 chars) |
| ticket lines in `marshal watch --project pyforge-steward` / `pyforge-marshal` | 312 / 256 | 22 / 8 |
| `data.tickets`, fleet | 447,988 bytes, 2,276 rows | 242,398 bytes, 1,159 rows |
| `data.tickets`, one station (steward / marshal) | 130,199 / 122,543 bytes, 661 / 616 rows | 130,185 / 122,353 bytes, the same rows |
| `gather_ticket_boards`, fleet, CPU best of 5, before and after interleaved | 1.75 s and 1.87 s | 1.24 s and 1.39 s (wall 1.86 / 1.99 to 1.37 / 1.51 s; at load 22 the first pair was 3.66 to 1.33 s) |
| the same, `--project pyforge-steward` | 0.49 s and 0.45 s | 0.67 s and 0.66 s |
| landing-history reads per call | one (cached) | one, and none when no ticket reads `done` |

The machine was shared (load average 7 to 12 on 16 cores for these pairs, 22 for the first), so wall times swing; the CPU of
the interleaved runs, two pairs each, is the comparison. The fleet call drops by the conforming count it no longer makes. A station's own view reads the seven
sibling trees when a bare subject names one of its unmerged done tickets (the sole-holder test), so it costs that
much more CPU; the fleet shares the reads. 1,043 remain: 139 are keys a bare subject names but several stations hold
(the merge's diff paths would say whose, as doctor's `bare_merge.py` does: a deferral), and 904 have no subject the
grammar reads (squash-merge subjects such as `marshal: Epic 1 (1.2/1.3/1.10) ... (#139)`, PR branches naming several
keys).

**Then and consumers.** The Then ("a `done` one only with its merge") is met where the Then's tests read it: one
station's view lists every ticket, a landed one as `landed` with `merged: true`, an unmerged one as `done, no merge seen
on main`. Only the fleet summary counts the landed ones, and no consumer reads `data.tickets`: `scripts/fleet_picture.py`
and `scripts/fleet_scan.py` read `data.homes` of `marshal status --format json`, the herald snapshot
(`marshal-status.json`) reads `data.homes`, doctor and steward read no marshal status JSON, and `fleet-picture` reads the
ticket tree itself. Nothing else needed every row.

**Files outside the Surface** (each where a fix needs it): `core/promotion.py` and `tests/unit/test_promotion.py` (the
bare form), `.agents/skills/conda-forge-expert/tests/meta/test_fleet_picture_dispatch_phase.py` and
`.agents/skills/conda-forge-expert/CHANGELOG.md` (SB1; a CFE-surface commit).

**Texts for the lead's close** (this session edits no Spec or memlog):

- MARSHL-CAP-60 success, as the build proposed it, with the review's wording: "`marshal status --reconcile-ledger` reports, as
  `data_version` 3 (`schemas/status.json` v2), each plan that reads `done` with no merge `merged_story_keys` recognizes
  and each merge with no `done` plan, and writes nothing."
- The memlog event's list of changed files gains the CFE pair: "changed outside _bmad-output: scripts/fleet_picture.py,
  scripts/worktree_sweep.py, tests/scripts/test_fleet_picture_baseline_drift_attention.py,
  tests/scripts/test_fleet_picture_ci_pauses.py, tests/scripts/test_worktree_sweep.py,
  src/shared/packages/pyforge-marshal/**,
  src/shared/packages/pyforge-doctor/tests/meta/retired_planning_path_baseline.json,
  .agents/skills/pyforge-marshal/0.1.4/pyforge-marshal/SKILL.md and provenance-map.json,
  .agents/skills/conda-forge-expert/tests/meta/test_fleet_picture_dispatch_phase.py and
  .agents/skills/conda-forge-expert/CHANGELOG.md; ..." (the rest of the sentence as the build gave it).

**Bar** (operator ruling (p)), on `34964db6e8` against the start commit's and the review's ids (the ids of the ten end-bar items; the reviewer's lists hold the start commit's and `8ba762dff4`'s):

- marshal package half: segment 1 12 failed, the same 12 ids as start and head (segment 2: 32 passed, 4 skipped); no new id.
  The 14 new tests and the 2 restated ones pass.
- marshal live half: 39 failed and 31 errors, the same 70 ids as start and head. A first run on `69bd68f038` held two new
  ids, `test_skf_domain_skill::test_ast_anchors_land_on_a_def_or_class` and `test_compiled_skill_exists_with_provenance`:
  the fleet-board edit moved `run_status` from line 1870 to 1974 in `cli/status.py`. Commit `34964db6e8` moves the three
  anchors (two in the skill's `SKILL.md`, one in `provenance-map.json`) by name, with the build's own tool; the rerun holds
  the 70 ids and no other.
- `scripts-lib-test`: 8 failed, the same 8 ids. `tests/scripts` in `pyforge-ci`: 3 failed, the same 3. In `pyforge-guild`: 10
  failed, the same 10.
- the 11 CFE meta files that load `scripts/fleet_picture.py`: 401 passed (head: 2 failed). The whole CFE `tests/meta`
  in `pyforge-guild`: 8 failed, the same 8 ids as start; the 2 that head added are repaired.
- doctor guard (`test_no_source_reads_a_retired_planning_path.py`): 10 passed. Store guard
  (`test_planning_store_has_one_resolver.py`, `pyforge-ci`): 15 passed.
- `pixi run --frozen -e pyforge-guild lint-types`: exit 0 (50 stages ok).
- ratchets: core's `test_station_exclusions_only_shrink.py` exit 0 (18 passed); steward's `test_station_tests_trigger_map.py`
  8 failed, the same 8 ids as start, none naming a file of this Story. The import-linter test
  (`test_regions_no_manifest_import.py`) passes with the env's `bin` on `PATH`.
- `git status --porcelain` empty.

### Reviews and `done`, 2026-12-12 (the lead session)

Two review rounds, so `review_loop_iteration` is 2. The separate review (reviewer `a2653ec8f1ffec130`, lane
`v7-w2-marshal-m`, `47990e8e02..8ba762dff4`) sent this Story back once: SB1, two tests of conda-forge-expert's meta suite
(`test_story_completeness_includes_all_backlog` and `test_story_projection_active_uses_queue_keys`) seeded the v6 word
`"backlog"` where `scripts/fleet_picture.py` now takes the table's `not-started` (11 files: 401 passed at the start, 2
failed at the head). The lead session added four fix-now items: the v6 loop-merge subjects, one count line in the text
forms, a fleet JSON that counts the landed rows (the landing history read once, and lazily), and the `--project`
scoping test. One fix session built them (`2ba6da5969` under `retro(cfe):`,
`69bd68f038`, `34964db6e8`, and the plan's "Fix after review" part, `11fd4bc286`). The narrow re-review by the same
reviewer passed it (`8ba762dff4..11fd4bc286`).

Measures, as the re-reviewer took them: the merge grammar reproduced on 16,017 subjects, 18 bare-form credits, all
touching the holder's paths; a key two stations hold is not credited and an unreadable sibling tree fails closed;
mutants 16 of 18 killed (N05 is equivalent, N10 became the deferral above); the fleet text 1,116 lines to 63, the fleet
JSON 447,988 bytes and 2,276 rows to 242,398 bytes and 1,159 rows; no consumer reads `data.tickets` of the marshal
status JSON; M05 killed. Suites: no new failing id (the marshal package half 12 to 7 only by `PATH`; the live half 70
the same; conda-forge-expert's meta suite 8, the same as at the start); the ratchets the same; `lint-types` exit 0. The
done tickets without a merge on `main` went from 1,061 to 1,043.

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):
1. The send-back went to one fix session with SB1 in its own `retro(cfe):` commit, and the four fix-now items above
   with their measures; the path filter and the duplicated helper stayed low deferrals.
2. Kept as built: the fleet picture imports exactly `pyforge.marshal.core.ticket_status` by path; `cmpl` counts `done`
   and `not-started`; the parked count and the ATTENTION line are gone and a `built` ticket gets a watch line; the
   sweep keeps unmerged worktrees of `built` and `in-review` tickets and sends `dropped` to INSPECT.
3. The flag `--reconcile-ledger` keeps its name; the rename is a later contract Story (a low deferral above).
4. `scripts/fleet_picture.py:105` and `cli/dispatch.py` (the missing-spec glob; the lane cited `:4918`, read at the
   close at `:4865`) go to the wave 2 integration change as fix-now, since Story 139.17 has landed. The rows of
   `scripts/spec_surface_allowlist.txt` for the two scripts (lines 35 and 50) go with the lead's surface reconcile, which
   this close does not make; the deferral about them stays until it does.
5. The re-review's three low deferrals are recorded above; the fixer's four stand.
6. At this close MARSHL-CAP-60's two status tags are rendered built, since Stories 139.14 and 139.18 are both `done`.
   The success addition for MARSHL-CAP-60 ("`marshal status --reconcile-ledger` reports, as `data_version` 3
   (`schemas/status.json` v2), each plan that reads `done` with no merge `merged_story_keys` recognizes and each merge
   with no `done` plan, and writes nothing.") has no current sentence to replace and is left for the lead session's
   spec-text pass. The success line of MARSHL-CAP-312 that this Story meets needs no change; its ledger note now names
   the Story as done.

Landed on the wave's branch by cherry-pick: lane `v7-w2-marshal-m`, 11 commits, `f80f0db8dd` to `cddc2833d9`, with the
repair `8d1da2b825` after them. The `retro(cfe):` commit is among them (`ed4220644c`).

Stays open: eleven deferral entries in this plan, one medium (the 1,043 done tickets that still read "no merge seen on
main") and ten low; the wave 2 integration change (`scripts/fleet_picture.py:105`, the missing-spec glob, the path filter
and the root handoffs of the two scripts); the lead's surface reconcile (the allowlist rows); a later contract Story
(the flag's name). No operator-run proof is owed.

## Spec Change Log

- 2026-12-12: written on branch `v7-w2-marshal-m` from the Story's text in the archived `epics.md`, released by
  ruling (cb), with the lead's amendments of 2026-12-12. `draft`, then `ready-for-dev`.
- 2026-12-12: build started; `in-progress`.
- 2026-12-12: built in commits `9aba1733b8`, `506516d03a`, `fca7b3256e` and `79e297258b`, measured against `47990e8e02`
  (no new failing id in either marshal half or in `scripts-lib-test`; `lint-types` exit 0); `in-review`.
- 2026-12-12: sent back by the separate review (SB1 and the deferrals the lead made fix-now); fixed in `2ba6da5969`
  (`retro(cfe):`), `69bd68f038` and `34964db6e8`; measures and bar in "Fix after review"; `in-review`.
- 2026-12-12: passed the narrow re-review; closed `done` by the lead session (see "Reviews and `done`" in Result).

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-206` (FR-206). Ruled: `MARSHL-REQ-206` by operator ruling (dz) of 2026-12-19 (group B of `uncovered-proposals.md`, all 63 covered as proposed): the PRD's arrow ties it to `MARSHL-CAP-254`, which Story 139.18 covers.
