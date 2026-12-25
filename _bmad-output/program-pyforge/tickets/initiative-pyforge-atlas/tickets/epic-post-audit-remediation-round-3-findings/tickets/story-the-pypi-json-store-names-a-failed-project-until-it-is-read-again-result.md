---
title: "the PyPI JSON store names a failed project until it is read again"
ticket: 11
status: done
interactive: true
review: none
deferred: []
---

# 10.11 result

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| with the flag off, a project that failed is named while the rotation asks the others, and no longer once it is read | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1567`, `:301` | `src/shared/packages/pyforge-atlas/tests/unit/datasets/test_partly_failed_refreshes.py::test_a_failed_project_stays_named_while_the_rotation_asks_the_others` | red; passes now |
| with the flag on, a project a limit leaves out stays named | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1648`, `:1650` | `::test_a_failed_project_a_limit_leaves_out_stays_named` | red; passes now |
| the marker counts the failures of every run and names the first candidate's cause | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1572` | `::test_the_marker_counts_the_failures_of_every_run` | red; passes now |
| a project PyPI no longer serves, or that the mapping no longer names, is not counted | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:301`, `:1575` | `::test_a_failed_project_pypi_no_longer_serves_is_named_no_more` (404 and 410, flag on and off) and `::test_a_failed_project_is_named_only_while_the_mapping_names_it` | the first holds what must not change; the second is red where the project comes back |
| a run with nothing to ask keeps the marker while a failed project stands, and removes it when none does | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1613` | `::test_a_run_with_nothing_to_ask_keeps_the_name_the_serials_leave_out` and `::test_a_run_with_nothing_to_ask_ends_a_marker_no_project_stands_behind` | red (the second without serials); pass now |
| a project whose answer could not be written is named after the next good write | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:308` | `::test_a_project_whose_answer_was_not_written_is_named_after_the_next_good_write` | red with the flag on and off; passes now |
| after an outage, or a run that broke off, what failed is named until it is read | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1553`, `:1648` | `::test_an_outage_leaves_its_projects_named_until_each_is_read` and `::test_a_run_that_broke_off_leaves_what_had_failed_named` | red; pass now |
| names that cannot be written are still in that run's marker, and a file that cannot be read names nobody | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1572` | `::test_names_that_cannot_be_kept_are_still_in_the_runs_own_marker` and `::test_a_file_of_names_that_cannot_be_read_names_nobody` | hold what must not change |
| no kept cause carries an exception's text | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:301` | `::test_no_marker_carries_an_exceptions_text` | red, since there was no file; passes now |
| what is asked, and when, does not change | no line of the selection changed | the order `ab`, `ca`, `bc` in the first test, and the unchanged tests of `test_pypi_json_phase_h.py` and `test_pypi_json_request_dataset.py` | hold what must not change |
| a run that breaks off, or is under way, keeps the marker | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1650` | `::test_a_run_that_broke_off_leaves_what_had_failed_named` | red on the first version of this fix too; passes now |
| one chunk that could not be written names its own projects only, and its reason stands to the end of the run | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1648` | `::test_a_chunk_that_could_not_be_written_stays_named` and `::test_a_run_that_broke_off_after_a_write_failed_gives_that_reason` | hold what must not change, but for the names, which are new |
| each line of the fix is held by a test | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py` | 28 changes to the fix, each on its own copy of the package, after an unchanged copy passed | a test fails for every one |
| the row is proved at its fix commit | the ledger's `fixed` line of `DW-atlas-10-10` | `pyforge steward preflight prove-row DW-atlas-10-10 --station atlas --per-hunk` | exit 0: 5 hunks each pinned by a test, and the helpers the fix uses prepared |
| both halves of atlas's suite | this change | `pyforge-atlas-test` and `pyforge-atlas-live-test` in `-e pyforge-atlas` | 3351 passed, 19 skipped; 59 passed, 5 skipped; 390 passed; 166 passed; 103 passed; both exit 0 |
| independent review | this change | a reviewer that built none of it | merge after fixes on the first look (five findings: two fixed, two said in the Dream and the notes, one reworded), then merge, with no defect found. Its random runs, 4,825 and then 5,447, sent the same requests and stored the same rows as the code before. Afterwards the helpers moved from the class to the module; over 3,669 random runs the store does the same as the reviewed version in every field |

## Notes

- With the flag off a run asks 200 projects unless a limit is set, so with a long list a failed project waits many runs for its turn, and the marker stands that long. It is true that long. Asking failed projects first would change what is asked, and a project refused for good would take a place in every run.
- `failed.json` keeps a project the mapping has dropped, without counting it: if the mapping names it again before it was read, it is counted again.
- A marker from any version before this one has no `failed.json` behind it. A run with the flag on, no snapshot and nothing due removes it, where the code before kept it. That can happen only until the first run that asks something writes the file.
- A project that fails with the flag off, and is current or known to be gone when the flag goes on, stays named until its serial moves or its 30 days are over: nothing asks it before. The marker always ends.
- A `failed.json` that cannot be read names nobody, as a damaged `misses.json` does.
- A run that breaks off does not name the projects of the chunk it was in, at most 500; with the flag off, of its batch.
