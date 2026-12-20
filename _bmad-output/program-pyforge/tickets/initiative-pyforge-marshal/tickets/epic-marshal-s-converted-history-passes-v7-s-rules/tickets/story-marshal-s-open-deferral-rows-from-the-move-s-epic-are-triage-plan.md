---
title: "140.3: marshal's open deferral rows from the move's Epic are triaged"
type: chore
ticket: 3
created: '2026-12-18'
status: done
story: 140-3-marshal-s-open-deferral-rows-from-the-move-s-epic-are-triaged
spec: spec-pyforge-marshal
difficulty: 'medium'
declared_low_risk: false
surface: ["_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/deferred-work-ledger.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-s-converted-history-passes-v7-s-rules/tickets/tickets.toml", "src/shared/packages/pyforge-testing-kit/tests/meta/test_ticket_store_imports.py", "src/shared/packages/pyforge-marshal/tests/unit/test_ticket_dispatch_readers.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/detect/referenced_deps.py", "src/shared/packages/pyforge-marshal/tests/unit/test_seed_detect_referenced_deps.py", "src/shared/packages/pyforge-marshal/tests/unit/test_seed_verbs_update.py", "src/shared/packages/pyforge-marshal/tests/unit/test_spec_deps.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch.py", "src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_project_root.py", "src/shared/packages/pyforge-marshal/tests/unit/test_status.py", "src/shared/packages/pyforge-marshal/tests/meta/test_fleet_picture_attention_dispatch_refused.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/status.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/spec_low_risk.py", "src/shared/packages/pyforge-marshal/tests/integration/test_init_worktree.py", "src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_harness_done.py", "src/shared/packages/pyforge-marshal/tests/unit/test_dispatch.py", "scripts/fleet_scan.py", "tests/scripts/test_fleet_scan_archive.py", "tests/scripts/test_bmad_drift_check_specs_retired.py", "src/shared/packages/pyforge-marshal/tests/unit/test_ticket_feed.py", "src/shared/packages/pyforge-marshal/tests/unit/test_model_list_refresh.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/harness_bmadloop.py", "src/shared/packages/pyforge-marshal/tests/unit/test_harness_bmadloop_preflight.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/retire.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/deploy.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/promotion.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/deferred-work-ledger.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-s-converted-history-passes-v7-s-rules/epic-marshal-s-converted-history-passes-v7-s-rules.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/marshal-policy.toml
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - scripts/deferred_work_check.py
  - docs/dreams/pyforge-steward.md
---

## Intent

**Problem:** the move's Epic 139 left 147 rows of marshal's deferred-work ledger `status: open` (counted on `main` at
`7978755c61`). Operator rulings 2026-12-18 (dh) and (di) give each station one triage Story that ends every such row.

**Approach:** read each row's `location`, `evidence` and the code there now, high rows first, then medium, then low,
and end it one way: fixed (test first, shown red; the row's `status: resolved` and `fixed:` resolution line in the fix
commit; `prove-rows --per-hunk` after it), obsolete or retired (a resolution line citing file:line read in this Story),
or kept open (a dated `verified: ... still-open ...` line citing `path:line` or a command with its exit code, and the
reason: a requirement change, a new capability, another station's code, a shared file, or more than about an hour).
A row whose `location` is under `_bmad-output/program-pyforge/` waits for the rewrite lanes and is left untouched.

**Binding:** spec-pyforge-steward:STEWRD-CAP-200 (amended 2026-12-18 for rulings (dg) to (di)).

## Boundaries & Constraints

**Always:**
- Write each code fix's test first and show it red without the fix; read every verdict from its exit code.
- Commit after each fixed row, or after about ten closed rows; stage only this Story's paths.

**Never:**
- Never edit a shared file (`pixi.toml`, `pixi.lock`, `environment.yaml`, `AGENTS.md`, `CLAUDE.md`, `.github/**`,
  `.claude/**`, `.agents/**`, `docs/governance/**`, `_bmad/**`) or another station's code; such a fix goes to the
  lane's `shared-file-proposals.md` and the row stays open.
- Never edit a file under `_bmad-output/program-pyforge/` but marshal's ledger and this Story's own files.
- Never change a row's id, severity or body above its status lines; never edit a dated Dream entry or an archive copy.

## Acceptance Criteria

1. No `### DW-marshal-139-...` row reads `status: open` without a dated `verified:` line, but the rows that wait.
2. Each fixed row's fix commit carries its `status: resolved` and `fixed:` line; `prove-rows --per-hunk` exits 0.
3. Each code fix's new test is shown red without the fix (recorded under Result).
4. Each obsolete or retired row cites file:line evidence read in this Story.
5. `DW-marshal-140-3-1` (the drain plan's MRS-GATE-010 refusal of a stub plan) is added, `low`, kept open.
6. Marshal's two suites exit 0.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` -- expected: exit 0
- `pixi run --frozen -e pyforge-ci pyforge-deps-test` -- expected: exit 0

**Manual checks:**
- `pixi run --frozen -e pyforge-guild pyforge steward preflight prove-rows --per-hunk` -- expected: exit 0 after each fix commit.
- `pixi run --frozen -e pyforge-guild lint-types` -- expected: exit 0.
- `pixi run --frozen -e pyforge-guild deferred-work-check` -- warns only; its marshal line is reported.
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-live-test` -- expected: exit 0.
- Read the ledger: no Epic 139 row is open without a dated reason line.

## Result

**Start count**, 2026-12-18, on the lane branch `v7c-dw-marshal` cut from `f8cc31fc9f` (the same rows as `main` at
`7978755c61`): 162 `### DW-marshal-139-...` rows, 147 of them `status: open`: 1 high, 28 medium, 118 low. By
location: 100 under `src/`, 23 under `scripts/` or `tests/`, 7 under `docs/`, 5 under `_bmad-output/program-pyforge/`
(these wait), the rest in shared files (`pixi.toml`, `.github/`, `.agents/`, `GEMINI.md`, `_bmad/`).

**Added:** `DW-marshal-140-3-1`, low, open (acceptance criterion 5).

**End count**, 2026-12-18, at the lane's head: of the 147 rows, 53 are `status: resolved` and 94 stay `status: open`
(11 medium, 83 low; the high row is resolved). Each of the 94 carries a dated `verified: 2026-12-18 — still-open`
line with its reason, but the 5 rows that wait (below), which are untouched.

| Outcome | high | medium | low | total |
| --- | --- | --- | --- | --- |
| fixed (code, `fixed:` line, `prove-rows` proved) | 0 | 1 | 4 | 5 |
| tested (a test-only row: a new or tightened test, red first) | 0 | 4 | 9 | 13 |
| refactored, restored or corrected (no behaviour; no test can show it red) | 0 | 0 | 3 | 3 |
| obsolete | 1 | 12 | 14 | 27 |
| retired | 0 | 0 | 1 | 1 |
| duplicate | 0 | 0 | 4 | 4 |
| kept open with a reason | 0 | 10 | 79 | 89 |
| waits for the rewrite (location under `_bmad-output/program-pyforge/`) | 0 | 1 | 4 | 5 |
| **total** | 1 | 28 | 118 | 147 |

The `tested` verdict is this Story's: `prove-rows` reads every `fixed` line and exits 2 ("no resolving commit") on a
row whose commits change only tests, which would red the full preflight's blocking `preflight-prove-rows` lane; a
test-only row's line therefore reads `tested (a test-only row; ...)`, with its node and the mutant that shows it red.

**Rows that wait** (left untouched): `DW-marshal-139-9-4`, `DW-marshal-139-12-3`, `DW-marshal-139-17-14`,
`DW-marshal-139-8-3`, `DW-marshal-139-16-2`.

**Shared-file proposals** (each row kept open; the lead decides): `DW-marshal-139-6`, `-18-3`, `-18-6`, `-19-3`,
`-13-5`, `-15-3`, `-15-2` (its remaining reader), `-17-7`, `-17-8`, `-9-7`, `-20-2`, `-20-5`, in the lane's
`shared-file-proposals.md`.

**Fixed rows, each with its red-first test** (logs in the lane's scratch folder, `dw-marshal/`):

- `DW-marshal-139-23` (medium): the kit's import check reads relative imports. Test
  `test_the_check_names_a_station_reached_by_a_relative_import` in
  `src/shared/packages/pyforge-testing-kit/tests/meta/test_ticket_store_imports.py`; red without the fix:
  `pixi run --frozen -e pyforge-testing-kit python -m pytest -q src/shared/packages/pyforge-testing-kit/tests/meta/test_ticket_store_imports.py -k relative_import`
  exit 1 (`red-139-23.log`); green with it, the whole module, exit 0 (9 passed).
- `DW-marshal-139-2-6` (medium, test-only): `TestTicketDeclaringFile` in
  `src/shared/packages/pyforge-marshal/tests/unit/test_ticket_dispatch_readers.py`; red on three planted mutants of
  `ticket_declaring_file` in `cli/dispatch.py` (the parse error widening to the plan, the plan read first, the last
  candidate returned), each `pixi run --frozen -e pyforge-marshal python -m pytest -q <file> -k TestTicketDeclaringFile`
  exit 1 (`red-139-2-6-m1..m3.log`); source restored, green exit 0 (6 passed).
- `DW-marshal-139-2-7` (medium, test-only): `test_the_supervisor_binds_its_verification_to_the_plan_in_the_dispatch_worktree`
  in the same file; red with `worktree=worktree` dropped from the supervisor's call, exit 1 (`red-139-2-7.log`);
  restored, exit 0.
- `DW-marshal-139-17-5` (medium, code): the seed's referenced-dependency probe reads the v7 module records. Three
  tests `test_on_a_v7_tree_*` in `src/shared/packages/pyforge-marshal/tests/unit/test_seed_detect_referenced_deps.py`;
  red on the start code, `pixi run --frozen -e pyforge-marshal python -m pytest -q <file> -k on_a_v7_tree` exit 1
  (3 failed, `red-139-17-5.log`); green with the fix, the whole module, exit 0 (24 passed).
- `DW-marshal-139-17-10` (medium, test-only): `test_projects_index_region_body_is_repo_computed` in
  `src/shared/packages/pyforge-marshal/tests/unit/test_seed_verbs_update.py` now seeds a program `tickets.toml`; under
  mutant m17 (the derivation fed the v6 projects path at `seed/verbs/update.py:884`) the new test exits 1
  (`red-139-17-10.log`) and the old test exited 0 (`old-test-under-mutant-139-17-10.log`); restored, exit 0.
- `DW-marshal-139-5-3` (low, test-only): `test_a_needs_line_with_spaces_around_it_is_still_a_dependency` in
  `src/shared/packages/pyforge-marshal/tests/unit/test_spec_deps.py`; red with the strip removed from `is_needs_line`,
  exit 1 (`red-139-5-3.log`); restored, exit 0.
- `DW-marshal-139-10-2` and `DW-marshal-139-10-3` (low, code, one commit): `test_the_core_standalone_warning_says_what_its_value_does`
  and `test_a_setting_written_on_its_section_header_line_is_read` in
  `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_project_root.py`; red on the start code,
  `pixi run --frozen -e pyforge-marshal python -m pytest -q <file> -k "section_header_line or says_what_its_value_does"`
  exit 1 (2 failed, the `true` case passing; `red-139-10-2-3.log`); green with the fix, the whole module, exit 0 (15 passed).
- `DW-marshal-139-18-10` (low, test-only): `test_a_board_with_no_done_ticket_missing_its_merge_prints_no_count_line` in
  `src/shared/packages/pyforge-marshal/tests/unit/test_status.py`; red under mutant N10 (`unmerged >= 0` in
  `ticket_board_lines`), exit 1 (`red-139-18-10.log`); restored, exit 0.
- `DW-marshal-139-18-9` (low, code): `test_a_key_the_guild_alone_holds_is_held_elsewhere` in
  `src/shared/packages/pyforge-marshal/tests/unit/test_status.py`; red on the start code, exit 1 (`frozenset()`,
  `red-139-18-9.log`); green with the fix, the whole module, exit 0 (349 passed).
- `DW-marshal-139-18-7` (low, test-only refactor): the fleet-picture seeder is written once; no behaviour to show red;
  both modules exit 0 (24 passed).
- `DW-marshal-139-9-5` (low): the BOM escape restored in `core/spec_low_risk.py`; the AST is the same, so no test can
  show it red.
- `DW-marshal-139-21-2` (low, test-only): the slow `test_preflight_end_to_end_converges_seeds_and_acknowledges` reads past
  the parked homes' finding and feed line; exit 1 before (`slow-139-21-2.log`), exit 0 after.
- `DW-marshal-139-11-4` (low, test-only): `test_a_session_stopped_only_on_an_in_flight_status_the_table_knows` in
  `tests/unit/test_dispatch_harness_done.py`; red under a mutant reading an unknown status as stopped, exit 1
  (`red-139-11-4.log`).
- `DW-marshal-139-11-6` (low, test-only): `draft`, `planned`, `built` added to the shape test in `tests/unit/test_dispatch.py`;
  red under a mutant rewriting every not-started status, exit 1 (2 failed, `red-139-11-6.log`).
- `DW-marshal-139-15-2` (low, partly fixed, kept open): the fleet scan's health strip names the runbook beside
  marshal's initiative (`scripts/fleet_scan.py`, `SYNC_RUNBOOK`); `test_the_health_strip_names_the_sync_runbook_where_it_is`
  in `tests/scripts/test_fleet_scan_archive.py`, run in `pyforge-guild`, exit 1 on the start code (`red-139-15-2.log`),
  exit 0 after with `tests/scripts/test_fleet_scan_consumers.py` (12 passed). The chain standard's line waits.
- `DW-marshal-139-15-4` (low, test-only): the decoy test of `tests/scripts/test_bmad_drift_check_specs_retired.py` plants the
  atlas script in both folders; red under a mutant reading the schema from `.claude/skills/`, exit 1
  (`red-139-15-4.log`), in `pyforge-guild`.
- `DW-marshal-139-4-2` (low, test-only): `test_the_feed_s_total_is_the_reader_s_row_count` in `tests/unit/test_ticket_feed.py`;
  red under `total=len(rows)`, exit 1, the earlier test passing (`red-139-4-2.log`).
- `DW-marshal-139-17-12` (low, test-only): `test_a_project_folder_that_names_no_station_keeps_its_policy_in_the_gather` in
  `tests/unit/test_model_list_refresh.py`; red with the project folders left out, exit 1 (`red-139-17-12.log`).
- `DW-marshal-139-17-13` (low, code): `test_a_loop_home_with_no_marker_takes_its_station_from_bmad_active_project` in
  `tests/unit/test_harness_bmadloop_preflight.py`; red on the start code, exit 1 (`red-139-17-13.log`); green, the module,
  exit 0 (51 passed), and the recall plugin's tests with `BMAD_ACTIVE_PROJECT` set, exit 0 (71 passed).
- `DW-marshal-139-25-5` (low): six comments and docstrings name the retired promotion functions as retired; each module's
  AST without docstrings is unchanged, so no test can show it red.
- `DW-marshal-139-27-4` (low, test-only): `test_ticket_notes_leaves_out_a_ticket_with_no_notes` in
  `tests/unit/test_ticket_dispatch_readers.py`; red with `if row.notes` dropped, exit 1 (`red-139-27-4.log`).

**Checks** (each verdict read from its exit code, at the lane's head):
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` -- exit 0 (14,039 passed, 17 skipped; then 27 passed, 4 skipped).
- `pixi run --frozen -e pyforge-ci pyforge-deps-test` -- exit 0 (140 passed, 4 skipped).
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-live-test` -- exit 0 (716 passed); it was exit 1 once, on two
  skill-anchor tests (`tests/meta/test_skf_domain_skill.py`), because the fix of `DW-marshal-139-18-9` had moved
  `cli/status.py`'s lines under the compiled skill's AST anchors; the fix was rewritten line for line and re-cited.
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-coverage-gate` -- exit 0 (4 touched modules at or above 80%).
- `pixi run --frozen -e pyforge-guild pyforge steward preflight prove-rows --per-hunk` -- exit 0 (5 fixed rows proved,
  1 hunk not judged: a pure add used by a pinned hunk).
- `pixi run --frozen -e pyforge-guild lint-types` -- exit 0.
- `pixi run --frozen -e pyforge-guild deferred-work-check` -- exit 0 (it was exit 2 on three `verified:` lines that
  cited no path:line; each was given one).
- `pixi run --frozen -e pyforge-testing-kit pyforge-testing-kit-test` -- exit 0; the touched `tests/scripts` modules
  in `pyforge-guild` -- exit 0 (143 passed); doctor's readers of `scripts/fleet_scan.py` in `pyforge-doctor` -- exit 0.

**Batch still open:** none. Every row is triaged; the five rows above wait for the rewrite lanes.

**The separate review (CHANGES: one medium, two low), each fixed in a new commit:**
- M1: the resolution lines of `DW-marshal-139-2-3` and `DW-marshal-139-7-3` named commit ids; the ids are dropped and the
  file:line evidence and the Story names kept.
- L1: `DW-marshal-139-4-4`'s line said no "tracked ledger" wording is left in `cli/drain_plan.py`, but `CODE_ALREADY_LANDED`'s
  refusal still has it; the sentence now names the MRS-DRAINPLAN-005 message only.
- L2: the kit's import check took the last `src` of a path, so a kit test file read its package from the repository's top
  `src/`. `_package_of` now trusts only a `src` directly under a `pyforge-*` package folder.
  `test_a_relative_import_in_a_kit_test_is_named_relative_never_by_the_repository_s_top_src` in
  `src/shared/packages/pyforge-testing-kit/tests/meta/test_ticket_store_imports.py` failed on the old logic,
  `pixi run --frozen -e pyforge-testing-kit python -m pytest -q <file>` exit 1 (1 failed, `red-L2.log`), and passes with
  the fix, exit 0 (10 passed); the earlier test's fixture moved under a `pyforge-*` folder. Row `DW-marshal-139-23`'s line
  is re-cited.

**Checks after the review's fixes**, at `a2905800b1` (exit codes): `prove-rows --per-hunk` 0 (5 fixed rows proved, 1 hunk
not judged); `hunk-survival-check` 0 (6 fixes stand, 47 planning-only closures, 0 reopened; all 53 resolution lines'
citations exist); `deferred-work-check` 0; `lint-types` 0; `pyforge-testing-kit-test` 0; `pyforge-deps-test` 0;
`pyforge-marshal-test` 0 (14,039 passed, 17 skipped; 27 passed, 4 skipped); `pyforge-marshal-live-test` 0 (716 passed).
