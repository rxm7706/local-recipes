---
title: "bookkeeping memlog entries go to per-Story files"
ticket: "1"
status: built
interactive: false
review: none
baseline_revision: "3b215e49888ecb7612d44718a1552ac8d56aa0c4"
---

# bookkeeping memlog entries go to per-Story files — result

DOCTOR-CAP-123. WHILE `pyforge.doctor.parallel_planning` is on, a bookkeeping write goes to `story-<slug>-bookkeeping.md` beside the Story file. A reader of an initiative memlog merges those files with `.memlog.md`. WHILE the flag is off, or cannot be read, bookkeeping still appends to the shared memlog, once.

## Rulings

Ruling: the per-Story file is `story-<slug>-bookkeeping.md` beside the Story ticket — the name is stable, the factory shape sits before the story leaf, and two Stories never share a file — cost if wrong: a later Story would rename the shape and every reader.

Ruling: bookkeeping is an `(event)` line whose text starts with `Surface reconcile` or matches `Story N.M landed` — that is the estate classifier in `scripts/fleet_scan.py` — cost if wrong: a differently worded bookkeeping line would still rewrite the shared memlog.

Ruling: a reader merges whenever per-Story files exist, independent of the write flag — a line already on disk must not vanish when the flag is off — cost if wrong: a flag-off reader would drop a line another branch already wrote.

Ruling: writes stay in `scripts/memlog.py` and the doctor package only classifies and merges — NFR-1 keeps `pyforge.doctor` read-only and AD-5 confines subprocess to `cli_bridge.py` — cost if wrong: a later Story would move the writer back into the package and fail those meta guards.

Ruling: a CLI bookkeeping append that resolved a Story stops after `write_bookkeeping`, including the flag-off shared write — otherwise `--story` writes the line twice — cost if wrong: the how-to command would duplicate every flag-off bookkeeping line.

Ruling: CLI resolution names a Story from a unique changed ticket, plan, result or bookkeeping file — sessions and station tools often leave the ticket still — cost if wrong: two branches without `--story` would still rewrite one memlog.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| DOCTOR-CAP-123 files | `scripts/memlog.py:81-93` puts checkout Doctor sources on `sys.path`; `write_bookkeeping` `:277-308` writes bookkeeping to `bookkeeping_write_path`; CLI `_maybe_per_story_bookkeeping` `:322-338` and `cmd_append` at `:344-345` stop after that write | `src/shared/packages/pyforge-doctor/tests/unit/test_live_memlog_bookkeeping.py:214`; `:230` | Flag-off CLI with `--story` was red: exit 1, the line appeared twice. Green: exit 0, count 1. Flag-on CLI green: exit 0 |
| DOCTOR-CAP-123 merge | `memlog_bookkeeping.py:105-122`; `chain.py:1928-1936`, `chain.py:1970`; `status_body_consistency.py:1329-1331`; stamp reader `scripts/spec_surface_check.py:283-298` | `test_sources_chain_spec_surface.py:1788`; `test_sources_status_body_open_questions.py:120`; `test_live_sources_chain_spec_surface.py:429` | Stamp `_spec_lines` was red: exit 1, named lines `()`. Green: exit 0. Chain and status-body readers green; mutation of each merge site red, exit 1 |
| DOCTOR-CAP-123 branches | `scripts/memlog.py:248-274` resolves a unique changed plan or result; marshal `dispatch_land.py:804-819`; steward `estate_reconcile.py:224-261` and `:267-282` | `test_live_memlog_bookkeeping.py:246`; station-python merge `:364` | Red: exit 1, CLI without `--story` wrote the shared memlog. Green: exit 0, two branches merged. Steward and marshal Python two-branch co-governor merge: exit 0 |
| DOCTOR-CAP-123 flag | `scripts/memlog.py:303-308`; CLI stop at `:322-338` | `src/shared/packages/pyforge-doctor/tests/unit/test_live_memlog_bookkeeping.py:214`; `src/shared/packages/pyforge-doctor/tests/unit/test_parallel_planning_flag.py` | Flag-off CLI writes the shared memlog once. Steward Python flag-off `--story` also wrote the shared memlog once. Two-state test names the key with `flag_states` |
| Stamp write | `scripts/spec_surface_check.py:346-397` | `test_live_sources_chain_spec_surface.py:453` | Red: exit 1, stamp bookkeeping never reached the per-Story file. Green: exit 0 |
| Must not change `_bmad/method/scripts/tickets.py` | no edit | `git diff --name-only -- _bmad/method/scripts/tickets.py` | empty; blob `e9a7f0325a97c1d3b21ebd71df13723ce07db685` matches `origin/main` |
| Cover check | `scripts/story_covers_check.py:92` skips `story-<slug>-bookkeeping.md` | `tests/scripts/test_story_covers_check.py:114` `test_a_per_story_bookkeeping_file_is_not_a_story_ticket` | Red: exit 1, cannot judge, no frontmatter. Green: exit 0 |
| Ticket files | `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py:608-621` leaves `story-<slug>-bookkeeping.md` out of `ticket_files` | `src/shared/packages/pyforge-doctor/tests/unit/test_sources_store.py:306`; `tests/scripts/test_flag_gate_check.py:2812` | Red: exit 1, the bookkeeping file was listed and judged. Green: exit 0 |

### Red runs (send-back)

- `test_cli_append_with_story_writes_the_flag_off_shared_memlog_once`: `pixi run --frozen -e pyforge-doctor python -m pytest src/shared/packages/pyforge-doctor/tests/unit/test_live_memlog_bookkeeping.py::test_cli_append_with_story_writes_the_flag_off_shared_memlog_once -q --tb=short`. Exit 1. The shared memlog held the reconcile line twice.
- `test_cli_two_branches_without_story_merge_when_only_the_result_files_changed`: same runner on that node. Exit 1. The CLI wrote the shared memlog.
- `test_stamp_reader_keeps_a_surface_reconcile_that_lives_only_in_a_per_story_file`: exit 1. `_spec_lines` returned `()`.
- `test_a_scoped_stamp_writes_its_reconcile_line_to_the_per_story_file_while_parallel_planning_is_on`: exit 1. The per-Story file was absent.
- `test_chain_reader_merges_a_per_story_surface_reconcile` and `test_status_body_reader_merges_a_question_from_a_per_story_file` were already green on the current readers. Mutating each merge site made them exit 1; the sources were restored.

### Green runs

- Each send-back test above: exit 0.
- `pixi run --frozen -e pyforge-doctor pyforge-doctor-test`: exit 0, 3750 passed.
- `pixi run --frozen -e pyforge-doctor pyforge-doctor-live-test`: exit 0, 1824 passed then 4 passed.
- Steward `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py`: exit 0, 72 passed.
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test`: exit 0, 14599 passed, 17 skipped, then 27 passed, 4 skipped.
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-live-test`: exit 0, 1053 passed.
- `pixi run --frozen -e pyforge-steward pyforge-steward-test`: exit 0, 3318 passed, 4 skipped, then 33 passed.
- `pixi run --frozen -e pyforge-steward pyforge-steward-live-test`: exit 0, 2718 passed, 4 skipped, then 75 passed.
- `pixi run --frozen -e pyforge-guild lint-types`: exit 0.
- `pixi run --frozen -e pyforge-guild python scripts/flag_gate_check.py --spec _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-parallel-planning-keeps-records-and-ids-apart/tickets/story-bookkeeping-memlog-entries-go-to-per-story-files.md`: exit 0 after the two-state test path was restored.
- `pixi run --frozen -e pyforge-guild detectors-ci`: exit 0.
- This session does not stamp spec-surface: `pyforge.doctor.narrowed_docs_checks` is on.

## Send-back 2

Co-governor bookkeeping names the writing Story across initiatives and writes under the target initiative, so that initiative's reader merges the line. Marshal `initiative-pyforge-marshal/.memlog.md` and steward `initiative-pyforge-steward/.memlog.md` match `origin/main`. This Story's co-governor lines live on:

- `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-parallel-planning-keeps-records-and-ids-apart/tickets/story-bookkeeping-memlog-entries-go-to-per-story-files-bookkeeping.md`
- `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-parallel-planning-keeps-records-and-ids-apart/tickets/story-bookkeeping-memlog-entries-go-to-per-story-files-bookkeeping.md`
- `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-parallel-planning-keeps-records-and-ids-apart/tickets/story-bookkeeping-memlog-entries-go-to-per-story-files-bookkeeping.md`

The branch-only shared-memlog appends from the first send-back were restored to `origin/main` and re-appended through `scripts/memlog.py` with `--story` onto those per-Story files. Further co-governor lines go only to those files.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| Co-governor CLI merge | `scripts/memlog.py:248-274`; `memlog_bookkeeping.py:27-42`, `:65-94` | `test_live_memlog_bookkeeping.py:307` | Red: exit 1, marshal shared memlog held the reconcile line. Green: exit 0, two branches merged |
| Co-governor stamp write | `scripts/spec_surface_check.py:346-362` | `test_live_sources_chain_spec_surface.py:494` | Red: exit 1, stamp wrote the shared marshal memlog. Green: exit 0 |
| Marshal landing `--story` | `dispatch_land.py:438-467`; launch `:804-819` | `test_dispatch_landing.py:508` | Red: exit 1, `arg is None`. Green: exit 0 |
| Steward estate `--story` | `estate_reconcile.py:224-261`; launch `:267-282` | `test_estate_reconcile.py:368` | Red: exit 1, `found is None`. Green: exit 0 |

### Red runs (send-back 2)

- `test_cli_two_branches_appending_co_governor_bookkeeping_merge`: `pixi run --frozen -e pyforge-doctor python -m pytest src/shared/packages/pyforge-doctor/tests/unit/test_live_memlog_bookkeeping.py::test_cli_two_branches_appending_co_governor_bookkeeping_merge -q --tb=short`. Exit 1. Marshal's shared memlog held the reconcile line.
- `test_a_co_governor_stamp_writes_the_per_story_file_while_parallel_planning_is_on`: same runner on that node. Exit 1. The co-governor bookkeeping file was absent.
- `test_resolve_story_file_finds_the_writing_story_on_another_initiative` and `test_a_co_governor_write_path_sits_under_the_target_initiative`: exit 4, `bookkeeping_write_path` was not imported.
- `test_landing_story_arg_names_the_doctor_story_when_reconciling_marshal`: `pixi run --frozen -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_landing.py::test_landing_story_arg_names_the_doctor_story_when_reconciling_marshal -q --tb=short`. Exit 1. `--story` was omitted.
- `test_unique_changed_story_names_the_doctor_story_when_reconciling_steward`: `pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/unit/test_estate_reconcile.py::test_unique_changed_story_names_the_doctor_story_when_reconciling_steward -q --tb=short`. Exit 1. The unique Story was `None`.

### Green runs (send-back 2)

- Each send-back 2 test above: exit 0.
- `pixi run --frozen -e pyforge-doctor pyforge-doctor-test`: exit 0, 3753 passed.
- `pixi run --frozen -e pyforge-doctor pyforge-doctor-live-test`: exit 0, 1826 passed then 4 passed.
- Steward trigger-map: exit 0, 72 passed.
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test`: exit 0, 14600 passed, 17 skipped, then 27 passed, 4 skipped.
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-live-test`: exit 0, 1053 passed after the skill citation re-anchor.
- `pixi run --frozen -e pyforge-steward pyforge-steward-test`: exit 0, 3318 passed, 4 skipped, then 33 passed.
- `pixi run --frozen -e pyforge-steward pyforge-steward-live-test`: exit 0, 2719 passed, 4 skipped, then 75 passed.
- This session does not stamp spec-surface: `pyforge.doctor.narrowed_docs_checks` is on.

## Send-back 3

Estate reconcile launches git through `pyforge.core.process` (`PosixProcess().run`), so the subprocess pin does not grow. `_unique_changed_story` still scrubs `GIT_` from the child env, still catches a launch failure, and still names the unique changed Story on the same initiative, else on a sibling initiative, else `None`. `_SUBPROCESS_FILES` is unchanged. `_bmad/method/scripts/tickets.py` is unchanged.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| Subprocess pin | `estate_reconcile.py:17`, `:240-242` | `test_subprocess_files_equal_the_pins` | Red: exit 1, `estate_reconcile.py` named as a new entry. Green: exit 0 |
| Steward estate `--story` | `estate_reconcile.py:224-261` | `test_estate_reconcile.py:368` | Green: exit 0, unique doctor Story named when reconciling steward |

### Red run (send-back 3)

- `test_subprocess_files_equal_the_pins`: `pixi run --frozen -e pyforge-core python -m pytest src/shared/packages/pyforge-core/tests/meta/test_station_exclusions_only_shrink.py::test_subprocess_files_equal_the_pins -q`. Exit 1. Assertion named `pyforge-steward/src/pyforge/steward/estate_reconcile.py` as a new entry outside the guard.

### Green runs (send-back 3)

- Same pin test: exit 0.
- `test_unique_changed_story_names_the_doctor_story_when_reconciling_steward`: exit 0.
- `pixi run --frozen -e pyforge-doctor pyforge-doctor-test`: exit 0, 3753 passed.
- `pixi run --frozen -e pyforge-doctor pyforge-doctor-live-test`: exit 0, 1826 passed then 4 passed.
- `pixi run --frozen -e pyforge-steward pyforge-steward-test`: exit 0, 3318 passed, 4 skipped, then 33 passed.
- `pixi run --frozen -e pyforge-steward pyforge-steward-live-test`: exit 0, 2719 passed, 4 skipped, then 75 passed.
- `pixi run --frozen -e pyforge-core pyforge-core-live-test`: exit 0, 2348 passed, 679 deselected.
- Steward trigger-map: exit 0, 72 passed.
- This session does not stamp spec-surface: `pyforge.doctor.narrowed_docs_checks` is on.

## Send-back 4

`scripts/memlog.py` puts this checkout's `pyforge-core` and `pyforge-doctor` sources on `sys.path` before it imports Doctor, matching `scripts/spec_surface_check.py`. Steward estate reconcile and marshal landing launch that script with their own Python, which cannot import `pyforge.doctor` from the env. WHILE `pyforge.doctor.parallel_planning` is on, those launches still write per-Story bookkeeping. WHILE the flag is off, the shared memlog still receives the entry once. Writes stay in `scripts/memlog.py`. `_SUBPROCESS_FILES` is unchanged. `_bmad/method/scripts/tickets.py` is unchanged. Pages that list `scripts/memlog.py` under `sources:` were re-read: `docs/how-to/reconcile-spec-surface.md` and `docs/how-to/one-chain-station-ops.md` still describe `--story` bookkeeping.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| Station Python bookkeeping | `scripts/memlog.py:81-93`; steward launch `estate_reconcile.py:267-282`; marshal launch `dispatch_land.py:804-819` | `test_live_memlog_bookkeeping.py:364` | Red on `d4c27c9dc`: exit 1, steward and marshal Python wrote the shared marshal memlog. Green: exit 0, two such branches merged |
| Two-branch co-governor merge | same writer | steward Python replay and marshal Python replay of the co-governor merge | both merge exits 0; shared marshal memlog unchanged |

### Red runs (send-back 4)

- `test_cli_two_branches_merge_when_station_python_launches_memlog`: `pixi run --frozen -e pyforge-doctor python -m pytest src/shared/packages/pyforge-doctor/tests/unit/test_live_memlog_bookkeeping.py::test_cli_two_branches_merge_when_station_python_launches_memlog -q --tb=short`. Exit 1 on `d4c27c9dc`. Steward and marshal Python each wrote the reconcile line onto marshal's shared memlog.
- Same node after the writer was restored to `d4c27c9dc`: exit 1. Both params failed on the shared memlog line.

### Green runs (send-back 4)

- Same node: exit 0.
- Steward Python two-branch co-governor merge: exit 0. Marshal Python two-branch co-governor merge: exit 0.
- Steward Python flag-off `--story` append: exit 0, shared memlog held the line once.
- `pixi run --frozen -e pyforge-doctor pyforge-doctor-test`: exit 0, 3753 passed.
- `pixi run --frozen -e pyforge-doctor pyforge-doctor-live-test`: exit 0, 1828 passed then 4 passed.
- `pixi run --frozen -e pyforge-steward pyforge-steward-test`: exit 0, 3318 passed, 4 skipped, then 33 passed.
- `pixi run --frozen -e pyforge-steward pyforge-steward-live-test`: exit 0, 2719 passed, 4 skipped, then 75 passed.
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test`: exit 0, 14600 passed, 17 skipped, then 27 passed, 4 skipped.
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-live-test`: exit 0, 1053 passed.
- `pixi run --frozen -e pyforge-core pyforge-core-live-test`: exit 0, 2348 passed, 679 deselected.
- Steward trigger-map: exit 0, 72 passed.
- `test_subprocess_files_equal_the_pins`: exit 0.
- This session does not stamp spec-surface: `pyforge.doctor.narrowed_docs_checks` is on.

## Send-back 5

`scripts/bmad_drift_check.py` now lists the Story 95.1 bookkeeping row in `TICKET_TREE_SHAPES`, same rows in the same order as `factory.TICKET_TREE_SHAPES`. Live team-memory descriptions, hub lines and How to apply no longer name the retired token. `test_cli_two_branches_merge_when_station_python_launches_memlog` launches the checkout memlog script with this suite's interpreter, site packages skipped, so CI's doctor-live job needs no sibling pixi env. Two such branches still merge. Writes stay in the checkout memlog script. `_SUBPROCESS_FILES` is unchanged. `_bmad/method/scripts/tickets.py` is unchanged. No docs page lists the files this send-back changed under `sources:`. Status stays `built`.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| Reference ticket-tree rows | `scripts/bmad_drift_check.py:269-275` matches `factory.py:1397-1403` | `test_reference_ticket_tree_rows_equal_factorys` | Red on `9f7d544b1`: exit 1, index 7 was the story leaf. Green: exit 0 |
| Retired-name judged surfaces | hub `chain-planning.md:64`; descriptions and How to apply reworded | `test_live_team_memory_teaches_no_retired_name` | Red on `9f7d544b1`: exit 1, three findings. Green: exit 0 |
| Station-interpreter merge without sibling envs | `test_live_memlog_bookkeeping.py:361-423`; `-S` launch at `:184-186` and `:373` | `test_cli_two_branches_merge_when_station_python_launches_memlog` | Red on `9f7d544b1`: exit 1, sibling interpreter missing. Green: exit 0, two branches merged |

### Red runs (send-back 5)

- `test_reference_ticket_tree_rows_equal_factorys`: exit 1 on `9f7d544b1`.
- `test_live_team_memory_teaches_no_retired_name`: exit 1 on `9f7d544b1`.
- `test_cli_two_branches_merge_when_station_python_launches_memlog`: exit 1 on `9f7d544b1`. Both params failed because `.pixi/envs/pyforge-steward/bin/python` and `.pixi/envs/pyforge-marshal/bin/python` were absent.

### Green runs (send-back 5)

- Same three nodes: each exit 0.
- `pixi run --frozen -e pyforge-guild scripts-lib-test`: exit 0, 2026 passed, 3 skipped.
- `pixi run --frozen -e pyforge-scribe pyforge-scribe-live-test`: exit 0, 744 passed, 1 skipped.
- `pixi run --frozen -e pyforge-doctor pyforge-doctor-test`: exit 0, 3753 passed.
- `pixi run --frozen -e pyforge-doctor pyforge-doctor-live-test`: exit 0, 1827 passed then 4 passed.
- Steward trigger-map: exit 0, 72 passed.
- This session does not stamp spec-surface: `pyforge.doctor.narrowed_docs_checks` is on.

## Review

Build session; `review: none`. Independent review is a later session.
