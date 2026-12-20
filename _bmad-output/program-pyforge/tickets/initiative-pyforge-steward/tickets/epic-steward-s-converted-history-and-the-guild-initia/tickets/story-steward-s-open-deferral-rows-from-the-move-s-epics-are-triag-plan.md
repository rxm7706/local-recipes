---
title: "166.5: steward's open deferral rows from the move's Epics are triaged"
type: chore
ticket: 5
created: '2026-12-18'
status: done
story: 166-5-steward-s-open-deferral-rows-from-the-move-s-epics-are-triaged
spec: spec-pyforge-steward
difficulty: 'heavy'
surface: ["_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/deferred-work-ledger.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-steward-s-converted-history-and-the-guild-initia/tickets/story-steward-s-open-deferral-rows-from-the-move-s-epics-are-triag.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-steward-s-converted-history-and-the-guild-initia/tickets/story-steward-s-open-deferral-rows-from-the-move-s-epics-are-triag-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-steward-s-converted-history-and-the-guild-initia/tickets/tickets.toml", "scripts/pin_policy_lib.py", "scripts/lint_types.py", "scripts/skill_lock_check.py", "scripts/memlog_fidelity_check.py", "scripts/v6_planning_path_check.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/skill_tree.py", "src/shared/packages/pyforge-steward/tests/meta/test_skill_path_filters.py", "src/shared/packages/pyforge-steward/tests/meta/test_lint_types_bmad_scripts.py", "src/shared/packages/pyforge-steward/tests/unit/test_deferral_flatten.py", "src/shared/packages/pyforge-steward/tests/unit/test_provision_module.py", "src/shared/packages/pyforge-steward/tests/unit/test_provision_module_installers.py", "src/shared/packages/pyforge-steward/tests/unit/test_skill_forge_beside_v7.py", "src/shared/packages/pyforge-steward/tests/unit/test_skill_writers_keep_one_tree.py", "src/shared/packages/pyforge-steward/tests/unit/test_suite_pipeline_truth.py", "tests/scripts/scripts-lib-test.txt", "tests/scripts/test_bmad_override_check.py", "tests/scripts/test_guild_image_planning_store_scan_clean.py", "tests/scripts/test_lint_types_gate.py", "tests/scripts/test_pin_policy_check.py", "tests/scripts/test_planning_store_untracked_parts_are_ignored.py", "tests/scripts/test_skill_lock_check.py", "docs/foundry/frames/browse.yaml", "docs/governance/realization-register.yaml", "src/shared/packages/pyforge-steward/catalog/.claude-plugin/marketplace.json", "src/shared/packages/pyforge-steward/src/pyforge/steward/catalog.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/cli.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/estate_realize.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/provision.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/skill_forge.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/upgrade.py", "src/shared/packages/pyforge-steward/tests/unit/test_catalog.py", "src/shared/packages/pyforge-steward/tests/unit/test_cutover.py", "src/shared/packages/pyforge-steward/tests/unit/test_cutover_ledger_check.py", "src/shared/packages/pyforge-steward/tests/unit/test_estate.py", "src/shared/packages/pyforge-steward/tests/unit/test_estate_realize.py", "src/shared/packages/pyforge-steward/tests/unit/test_session.py", "src/shared/packages/pyforge-steward/tests/unit/test_sprint_ledger_query.py", "src/shared/packages/pyforge-steward/tests/unit/test_upgrade_apply.py", "src/shared/packages/pyforge-steward/tests/unit/test_upgrade_preflight.py", "src/shared/packages/pyforge-steward/tests/unit/test_upgrade_prove_landed.py", "src/shared/packages/pyforge-steward/tests/unit/test_workspace_delete_tier3.py", "docs/explanation/airgap-distribution-contract.md", "docs/explanation/enterprise-deployment.md", "docs/how-to/bootstrap-a-machine-with-steward.md", "docs/how-to/manticore-studio.md", "docs/how-to/move-vendor-extracts-through-the-corridor.md", "docs/how-to/read-steward-registers.md", "docs/how-to/refresh-the-estate.md", "docs/how-to/station-cli-operations.md", "docs/how-to/upgrade-bmad-core.md", "docs/how-to/air-gapped-mirror-setup.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/deferred-work-ledger.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-steward-s-converted-history-and-the-guild-initia/epic-steward-s-converted-history-and-the-guild-initia.md
  - src/shared/packages/pyforge-steward/src/pyforge/steward/prove_row.py
  - scripts/deferred_work_check.py
  - docs/dreams/pyforge-steward.md
warnings: []
---

<intent-contract>

## Intent

**Problem:** the BMAD v7 move's steward Epics 164 and 165 left 196 rows of steward's deferred-work ledger
`status: open` (counted 2026-12-18 at `f8cc31fc9f`). Many name the execution branch, its how-to page, the planning
freeze or the wave mechanics, which the move's merge into `main` on 2026-12-18 (`abee5b826d`) ended; others name live
code or docs. Operator rulings 2026-12-18 (dh) and (di) give each station one triage Story that ends every such row.

**Approach:** read each row's `location`, `evidence` and the code there now; end it one of three ways. **Fixed**: the
fix, its test written first and run red without the fix, and the row's `status: resolved` with a
`resolution: <date> — fixed: ...` line naming its test node, all in one commit; `prove-rows --per-hunk` read after it.
**Obsolete / retired**: `status: resolved` with a resolution line citing file:line evidence read in this Story, or a
commit and the path's absence. **Kept open**: a `verified: <date> — still-open — <reason>` line citing a path:line or
a command with its exit code, for a fix that needs a requirement change, a new capability, another station's code, a
shared file (also listed in the lane's proposals file) or more than about an hour. High rows first, then medium, then
low. A row whose `location` sits under `_bmad-output/program-pyforge/` waits for the rewrite Stories, untouched.

Ledger key: `166-5-steward-s-open-deferral-rows-from-the-move-s-epics-are-triaged`. Type / Effort / Deps: chore /
heavy / none. Flag: none (a chore).

### Living CAP citations

spec-pyforge-steward STEWRD-CAP-200 (converted history passes v7's rules; the triage Story of rulings (dh) and (di)).

## Boundaries & Constraints

**Always:**
- Write each code fix's test first and run it red without the fix; record the command and its exit code here.
- Read every verdict from its exit code, never through a pipe.
- Commit after every fixed row, or every ~10 closed rows; never more than ~30 minutes uncommitted.

**Never:**
- Never edit a shared file (`pixi.toml`, `pixi.lock`, `environment.yaml`, `AGENTS.md`, `CLAUDE.md`, `.github/**`,
  `.claude/**`, `.agents/**`, `docs/governance/**`, `_bmad/**`, any file under `_bmad-output/program-pyforge/` other
  than steward's ledger and this Story's files) or another station's code: such a row stays open and its change goes
  to the lane's proposals file.
- Never edit a Dream, an archive copy, another plan's status, or a row under the planning store.
- Never run a full `pr-preflight`, `spec_surface_check.py --write-baseline`, or `tickets.py mark ... done|built`.

## Acceptance Criteria

1. No row of steward's ledger from Epics 164 and 165 reads `status: open` without a dated written reason, but for
   the rows under `_bmad-output/program-pyforge/`, which wait and are listed under Result.
2. Each fixed row's fix commit carries its `fixed:` line, and `prove-rows --per-hunk` exits 0.
3. Each row closed as obsolete or retired cites file:line evidence read in this Story.
4. A code fix carries a test shown red without the fix.
5. Steward's two suites exit 0 in `pyforge-steward`.

</intent-contract>

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-steward pyforge-steward-test` -- expected: exit 0

**Manual checks:**
- `DO_NOT_TRACK=1 pixi run --frozen -e pyforge-guild pyforge steward preflight prove-rows --per-hunk` exits 0.
- `DO_NOT_TRACK=1 pixi run --frozen -e pyforge-guild lint-types` exits 0.
- `DO_NOT_TRACK=1 pixi run --frozen -e pyforge-guild deferred-work-check` (warns only): its steward line is recorded.
- `DO_NOT_TRACK=1 pixi run --frozen -e pyforge-steward pyforge-steward-live-test` exits 0.
- Read the ledger: no Epic 164 or 165 row is `status: open` without a dated `verified:` reason.

## Result

**Starting count** (2026-12-18, at `f8cc31fc9f`, the integration base; equal to the count on `main` `7978755c61`):
196 open rows of 229 Epic 164 and 165 rows.

| Epic | high | medium | low | total |
| --- | --- | --- | --- | --- |
| 164 | 1 | 27 | 80 | 108 |
| 165 | 0 | 19 | 69 | 88 |
| all | 1 | 46 | 149 | 196 |

**Where the triage stands (2026-12-19, end of the second build session; the first ended 2026-12-18):** all 196 rows
are triaged: 98 closed, 85 kept open with a dated `verified:` reason, 13 waiting for the rewrite Stories (the counts of the review's
round 1, 2026-12-19: two retired rows were reopened, see *Review round 1* below).

| Outcome | high | medium | low | total |
| --- | --- | --- | --- | --- |
| fixed (`fixed:`, proved by `prove-rows --per-hunk`) | 0 | 3 | 16 | 19 |
| pinned (a test-only row, its test red against the row's mutant) | 0 | 3 | 12 | 15 |
| corrected (a docstring only) | 0 | 0 | 2 | 2 |
| obsolete | 1 | 24 | 18 | 43 |
| retired | 0 | 0 | 13 | 13 |
| not a defect | 0 | 0 | 5 | 5 |
| duplicate of DW-steward-164-7 | 0 | 0 | 1 | 1 |
| kept open, with a dated `verified:` reason | 0 | 13 | 72 | 85 |
| waits (location under the planning store) | 0 | 3 | 10 | 13 |
| total | 1 | 46 | 149 | 196 |

**The 19 fixed rows**, each red first without its fix (the run is in its resolution line, and the test name is there too).
First session, five: DW-steward-164-5 (`scripts/pin_policy_lib.py`), DW-steward-164-2-8 (`scripts/lint_types.py`),
DW-steward-164-13-8 (`skill_tree.py`), DW-steward-164-9-6 and DW-steward-165-1-6 (`scripts/skill_lock_check.py`).
Second session, fourteen, one commit each:

| Row | Commit | Change | Red-first test |
| --- | --- | --- | --- |
| 165-3-8 | `850b83eb31` | `_custom_config_text` names a TEA config that is a folder or not UTF-8 and the pre-check refuses | `test_v7_a_tea_config_that_cannot_be_read_is_named_and_refuses_before_the_cli_runs` (2 failed) |
| 165-3-6 | `95b128bb13` | the Skills CLI runs in its own session; a timeout kills the whole group | `test_v7_a_skills_cli_stopped_at_its_timeout_takes_the_processes_it_started_with_it` and `test_v7_skills_cli_leads_its_own_process_group` (2 failed) |
| 165-3-7 | `edbd66ae73` | stdin is `/dev/null`; the "may have written" note only for a CLI that started | `test_v7_skills_cli_runs_with_no_stdin`, `test_v7_a_cli_that_could_not_be_run_is_a_refusal_that_does_not_say_it_may_have_written` (3 failed) |
| 165-3-9 | `6926b3803d` | a harness or source that starts with a dash is refused before the CLI runs | `test_v7_a_harness_or_repository_that_starts_with_a_dash_refuses_before_the_cli_runs` (2 failed) |
| 165-3-11 | `ba0ef0cb7d` | `source = 5` or `harnesses = 5` in the module set is named, not a `TypeError` | `test_v7_a_module_set_key_that_is_not_an_array_is_named_not_a_type_error` (2 failed) |
| 164-6 | `4573637de0` | the catalog lists only `ACTIVE_SUITE_PACKAGES` (operator ruling (dn)); catalog re-rendered | `test_the_catalog_lists_only_the_members_the_suite_still_wields` (8 failed with the pins updated), `test_a_member_that_left_the_active_set_is_an_ordinary_estate_listing` |
| 165-2 | `98463f8fb8` | the bmad-method register row's tests are `skill-lock-check` and `bmad-override-check` (operator ruling (do); the one shared-file edit the lead allowed) | `test_the_register_row_of_bmad_method_runs_the_v7_checks_and_each_is_a_task_estate_verify_can_place` (1 failed) |
| 165-2-2 | `2f9ae8a043` | realize reports the bmad-method row `unchanged` and runs no apply when the lock holds the module set's ref (operator ruling (dp)) | `test_realize_reports_the_bmad_row_unchanged_and_runs_no_apply_when_the_ref_is_already_locked` (1 failed) |
| 165-3-16 | `791dbb5899` | a provisioned row's summary names `bmad-setup` as the next step | `test_v7_a_provisioned_row_names_the_next_step_and_one_that_ran_nothing_does_not` (1 failed) |
| 165-2-4 | `35ba212cdb` | `upgrade prove-landed` and `verify` help name the four rows the gate runs | `test_the_help_of_the_prove_landed_verbs_names_the_gates_it_runs_now`, `test_the_upgrade_help_names_the_gates_prove_landed_runs_now` (3 failed) |
| 165-2-5 | `b11ec62010` | a version file that does not parse is a `missing` probe | `test_a_record_that_does_not_parse_is_a_missing_probe_not_a_crash` (3 failed) |
| 165-1-8 | `3a820421ae` | a `--target-tree` that is a checkout at another commit than `--target` is refused | `test_a_target_tree_that_is_a_checkout_at_another_ref_is_refused` (1 failed) |
| 165-1-9 | `72d84475b5` | `--source` and `--target-tree` are refused on the restore and update forms | `test_the_restore_and_update_forms_refuse_the_flags_only_the_add_form_reads` (4 failed) |
| 164-7-9 | `bb5f11396a` | the Skill Forge tree check reads a file's mode and cannot judge two commits that hold none of the tree | `test_the_module_tree_check_reads_a_files_mode_not_only_its_content`, `test_the_module_tree_check_cannot_judge_two_commits_that_hold_none_of_the_tree` (2 failed) |

Wording readers changed with them: `test_v7_skills_cli_runs_with_telemetry_off_and_fails_loud` (it ran a stub of
`subprocess.run`; it now runs a real process), `_tree_bytes` of `test_provision_module.py` (it reads bytes, so a file that
is not UTF-8 compares), the `test_catalog.py` pins of Story 165.3's review (they name the one active member),
`test_operator_gate_runs_with_yes` and `test_bmad_core_step_targets_the_module_sets_ref_never_the_conda_version`
(they run on a tree whose lock is behind the module set, because the real tree's lock holds the module set's ref and
realize now runs nothing there), and, from the first session, the `_bmad_tree` fixture of `test_lint_types_bmad_scripts.py` (`47116daf91`).
Two follow-up commits changed a `fixed:` value, as the proof requires: `4ee6453796` (164-6 gains a second test for
`_wielded_module_names`, 165-2-2 patches the locked-version read in the gate test) and `42d68e23f1` (line citations of the
rows whose module later edits moved).

**The 15 pinned rows** (test-only; each test red against the mutant the row names, in its resolution line). First
session: 164-2-5, 165-8-5, 164-13-7, 164-5-4, 164-9-5, 164-7-11, 164-7-6, 164-11-2, 165-8-6. Second: 165-3-13 (seven
guards: five new tests, each red against its mutant, and three that already existed), 165-3-10, 165-5-7 (seven mutants of
the estate-total lines), 165-7-4, 165-8-4, 165-12-6. Corrected (docstring only): 165-7-5, 165-9-16. Retired with its test
removed: 164-6-10. Obsolete this session: 165-3-12 (the catalog lists no `bmb` or `cis` row after ruling (dn)), 165-1-11
and 165-1-12 (tests that already hold them, each red against its mutant today). Not a defect: 165-3-14, 165-3-17,
165-9-21.

**Kept open, new in the second session**, each with a `verified:` line citing the code it read: DW-steward-165-1-7
(fail closed on an unreadable override folder: a requirement decision), -165-2-6 (a deadline around the plan's GitHub
asks), -165-3-2 (retiring the 6.x provisioning path, the lead's decision of 2026-12-12 keeps it), -165-5-5 (the passport
id's source: the row leaves it to a later Story), -165-5-6 (`dropped` and herald's key list), -165-7-3 (a `covers` field in
core's `TicketRow`), -165-13 (string-constant citations across five stations), -164-16-2 (a derived environment list), and
DW-steward-164-7-4 (the lay step's porcelain reading, now with its reason).

**The rows that wait** for the rewrite Stories (location under the planning store, untouched): DW-steward-164-4-2, -164-4-5,
-164-4-6, -164-4-11, -164-4-12, -164-4-13, -164-4-14, -164-10-7, -164-10-20, -164-10-21, -165-2-7, -165-7, -165-1.

**Operator rulings of 2026-12-18 used**: (dn) the catalog lists active members only (164-6), (do) the register row's tests
(165-2), (dp) an unmoved ref runs no apply (165-2-2).

**Checks, read from each exit code** (2026-12-19, on the commit that marks the Story `in-review`): `prove-rows
--per-hunk` 0 (19 rows proved, 8 hunks not judged: name-error or not Python); `lint-types` 0; `deferred-work-check` 0,
no steward line; `hunk-survival-check` 0 (21 rows judged, 100 resolution lines cited, 0 reopened); `pyforge-steward-test`
0 (2974 passed, 3 skipped; 33 passed); `pyforge-steward-live-test` 0 (2409 passed, 4 skipped; 75 passed);
`catalog check` 0 (10 listings); `spec_lint --fail-on-findings` on the Story file 0. Two reds on the way, each fixed: the
live suite's two package-half trigger-map tests named two tracked paths this session's new tests spelled whole (`8e63fe37cf`),
and `hunk-survival-check` named four `fixed:` lines a ledger-only re-point had rewritten without a fix SHA (`14363d9f23`).
`tea-playwright-check` still names the five triage Stories minted at `f8cc31fc9f`; a `tea-playwright-all` by the lead
closes it.

**Verdict word for a test-only row.** A row whose remedy is a missing test has no code hunk, and `prove-row` reads a
`fixed` row with only test changes as unjudged (exit 2, `prove_row.py:1827`), so such a row is resolved `pinned:`
(`docs/how-to/run-a-deferral-burn-down.md:122`, any other verdict with one cited fact), its test shown red against
the mutant the row names, and committed alone (tests and the ledger only).

## Review round 1 (2026-12-19)

The separate review (CHANGES: 2 medium, 6 low) was answered in seven commits, none rewriting history:

- **M2** (`46894a6ed6`): DW-steward-164-7-9's `verify` half. `upgrade.py::_fingerprint_skill_dir` marks an executable file's digest `:x`, so a laid skill folder that lost a script's executable bit is mismatched and laid again (`_fingerprint_tree`, shared with `fingerprint_custom_tree`, still reads content only). New test `test_upgrade_apply.py::test_a_folder_that_lost_an_executable_bit_is_mismatched_and_is_laid_again`, red first (1 failed, exit 1: `((), True) == (('shared',), False)`), green after (80 passed in `test_upgrade_apply.py` and `test_skill_writers_keep_one_tree.py`). The real tree's 18 Skill Forge folders still verify equal. The row's `fixed:` line now names both halves by path::symbol.
- **L4**: `test_v7_a_skills_cli_stopped_at_its_timeout_takes_the_processes_it_started_with_it` keeps the real timeout and doubles it (3, 6, 12, 24 s) when the CLI was stopped before it named its child, and waits up to 10 s for the child to die. It also asserts the stopped call returns within 30 s of the timeout: with the group kill replaced by `process.kill()` the call returned after 120 s (the child holds the output pipes) and the test passed before this round, and fails now (1 failed, 120 s).
- **L1**: the commit ids of 35 non-fix resolution and verified lines became "pull request #2560" or a date (34 lines the review named, plus the `tree: <hash>-dirty` mark quoted in DW-steward-165-1-10's reason). The four `fixed:` lines that name their fix commit stay as written.
- **M1**: the nine pages that list a source this lane changed were re-read against the diffs and `verified:` moved to 2026-12-19. Three sentences changed: `refresh-the-estate.md` (realize reports the bmad-method row `unchanged` when the lock already holds the module set's ref; an unreadable version file reads `missing`), `upgrade-bmad-core.md` (a `--target-tree` that is a checkout at another commit is refused; the restore and update forms refuse `--source` and `--target-tree`; an equal Skill Forge folder is left as it is). The other seven pages need no text change (`provision.py` and `cli.py` edits touch nothing they say). DW-steward-164-6-4 and DW-steward-165-1-2 resolutions are corrected. The re-verified `enterprise-deployment.md` is a source of `docs/how-to/air-gapped-mirror-setup.md`, whose date moved too (the second hop; its text needed no change). `docs-currency` now names only the generated `docs/reference/roadmap.md`. The Surface reconcile memlog line for the owner of these pages is the lead's (a file outside this Story's surface).
- **L3**: eight rows' stale citations re-pointed to `path::symbol`; six `fixed:` rows (164-9-6, 164-13-8, 164-2-8, 165-2-2, 165-1-8, 165-1-9) keep their `fixed:` line and gain a dated `verified: ... resolved` line.
- **L5**: DW-steward-164-3-8 and DW-steward-164-10-16 are reopened as kept open, each with a cited `verified:` reason (the scripts are still tracked, and retiring them reaches `.github/**`, `docs/governance/**`, `scripts/v6_planning_path_baseline.toml` and doctor's code).
- **L2**: twelve rows added to `shared-file-proposals.md` (scratch).
- The Story's and the plan's `surface` gain the ten docs pages.
