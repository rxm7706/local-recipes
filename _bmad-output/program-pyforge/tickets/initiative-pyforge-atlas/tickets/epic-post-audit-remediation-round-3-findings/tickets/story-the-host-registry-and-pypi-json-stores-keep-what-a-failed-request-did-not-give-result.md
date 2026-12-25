---
title: "the host, registry and PyPI JSON stores keep what a failed request did not give"
ticket: 10
status: done
interactive: true
review: none
deferred:
  - summary: "With the flag off, or under a cap, the PyPI JSON store's stale marker speaks only for the part of the list asked last, so a project that failed is no longer named once the next part answers."
    evidence: >-
      2026-12-25. Found by the independent review of atlas Story 10.10, and run with no network: with the flag
      off, a limit of 2 and four projects, the first run fails `a` and marks the store; the second asks `c` and
      `d`, both answer, and the marker is gone, although `a` was never read. The marker is written from the
      failures of one run
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1536`) and each good
      write clears the one before it. The default limit is 200 projects a run with the flag off, so any longer
      list shows this. Before Story 10.10 the store said nothing at all in this case. Keeping the failed names
      beside the store, as `misses.json` keeps the projects PyPI does not serve, would do. Severity low: the
      project keeps its last-good row and is asked again when its turn comes.
    location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1536
    severity: low
---

# 10.10 result

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| a repository or package the run could not read keeps its last-good version beside its error, and the marker says how many and the first cause | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/vcs_sources.py:625`, `:643`, `:245`, `:233` | `src/shared/packages/pyforge-atlas/tests/unit/datasets/test_partly_failed_refreshes.py::test_a_row_that_failed_keeps_its_last_good_version_and_marks_the_store` (four stores, eight causes) | red in all thirty-two; pass now |
| one that is gone (404, 410), that has no version, or for which no request can be made is no failure | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/vcs_sources.py:245` | `::test_a_row_that_was_read_and_holds_no_version_is_no_failure` (twelve cases) and `::test_an_identifier_no_request_can_be_made_for_is_no_failure` (two) | hold what must not change |
| the marker counts repositories, not the packages that share one, and names the first cause | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/vcs_sources.py:643` | `::test_the_marker_counts_what_was_asked_and_names_the_first_cause` | red in all four; pass now |
| a tag does not stand in for releases the host failed to give; where it gives none, or refuses them, the tag counts as before | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/vcs_sources.py:831`, `:233` | `::test_a_tag_does_not_stand_in_for_releases_the_host_failed_to_give` (eight cases), `::test_a_tag_is_the_version_where_the_host_gives_no_release` and `::test_a_repository_without_a_tag_has_no_release_to_miss` (six each) | red in the first; the other two hold what must not change |
| a store marked this way waits for its cadence and keeps its marker; one a stopped or empty run marked is due at once | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/vcs_sources.py:543` | `::test_a_store_some_requests_failed_for_waits_for_its_cadence_and_keeps_its_marker` and `::test_a_store_a_stopped_or_empty_run_marked_is_still_due_at_once` | red in the first; the second holds what must not change |
| a run the host stopped keeps its own reason and every last-good version, and a run that read no version writes nothing | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/vcs_sources.py:625` | `::test_a_run_the_host_stopped_keeps_a_refused_rows_version_and_its_own_reason`, `::test_a_row_whose_releases_failed_to_come_is_kept_as_any_failed_one`, `::test_a_refresh_that_read_no_version_writes_nothing_over_the_store` and `::test_a_first_run_the_host_stopped_writes_one_row_for_each_package` | red in the first two; the others hold what must not change |
| a PyPI project that failed marks the store, with the flag on and off; one PyPI does not serve does not | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1536`, `:1532`, `:1625` | `::test_a_project_that_failed_keeps_its_row_and_marks_the_store` (two flag states, eight causes), `::test_a_project_pypi_does_not_serve_is_no_failure` and `::test_a_run_of_only_gone_projects_is_no_outage` | red in the first, and in the last for 410; the others hold what must not change |
| an answer that is no JSON is a failed request in all eleven stores | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/vcs_sources.py:233`, `:274`, `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1274` | the `not-json` cases above and `::test_every_answer_that_is_no_json_is_an_outage` | red; pass now |
| a write that failed stays named, also when a later chunk is written | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1622`, `:1532` | `::test_a_chunk_that_could_not_be_written_stays_named`, `::test_a_batch_that_could_not_be_written_stays_named_when_a_project_failed_too` and `::test_a_write_that_failed_stays_named_when_a_request_failed_too` | red in the first; the others hold what must not change |
| with the flag off, a run of the PyPI JSON store that is not due keeps its marker | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1647` | `::test_with_the_flag_off_a_run_that_is_not_due_asks_nothing_and_keeps_the_marker` | red; passes now |
| no marker carries an exception's text | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/vcs_sources.py:643`, `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1536` | `::test_no_marker_carries_an_exceptions_text` | red, since there was no marker; passes now |
| an error object with status 200 is no answer, and a store written before the later columns is refreshed | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/vcs_sources.py:233` | the `error-object` cases above and `::test_a_store_written_before_the_later_columns_is_refreshed` | red in the first; the second is red where the old store holds a version. `::test_a_version_is_read_from_a_body_that_carries_a_message_too` holds what must not change |
| a store that cannot be read does not wait for its cadence | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/vcs_sources.py:543` | `::test_a_store_that_cannot_be_read_does_not_wait_for_its_cadence` | holds what must not change; red on the first version of this fix |
| with the flag on, a run without the serials does not clear the marker of a project that failed | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1574` | `::test_a_run_without_the_serials_does_not_take_a_failed_project_for_a_current_one` | red; passes now |
| each line of the fix is held by a test | the three files | 70 changes to single lines of the fix, each on its own copy of the package, after an unchanged copy passed | a test fails for every one |
| the row is proved at its fix commit | the ledger's `fixed` line of `DW-atlas-10-9` | `pyforge steward preflight prove-row DW-atlas-10-9 --station atlas --per-hunk` | exit 0: 21 hunks each pinned by a test, two docstrings inert, and the two helpers the fix uses prepared |
| both halves of atlas's suite | this change | `pyforge-atlas-test` and `pyforge-atlas-live-test` in `-e pyforge-atlas` | 3327 and 59 passed, 19 and 5 skipped; 390, 166 and 103 passed; both exit 0 |
| independent review | this change | a reviewer that built none of it | merge after fixes on the first look (eight findings: five fixed, two kept on purpose and said in the Dream, one is the new row `DW-atlas-10-10`), then merge on the changed fix; its five low points are fixed or are notes below |

## Notes

- A row that keeps its version carries its error too. `project_behind_upstream` leaves such a row out, as it did when the row had no version; `track_registry_versions` reads the version alone, so it now sees the last-good one where it saw none.
- One repository or package that is refused for good keeps its store marked at every refresh. It does not make the store due before its cadence, which is why the marker says whether the run finished (`partly`, `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:206`).
- The tags are still asked after the releases failed, so a host gets the requests it got before and Story 50.1's limits count the same. Their answer still settles one case: a release needs a tag, so a repository with no tag has no release to miss.
- The marker speaks for the last refresh. With the flag off the PyPI JSON store asks a part of its projects at a time, so the next part's good run removes the marker of the one before; the failed project is asked again when its turn comes.
- `they keep last-good` is said also of a row the store never held; the marker's `last_good_exists` speaks for the store, not for a row.
- A test of Story 34.2 raised an error without a status and called it a 404; it raises a real 404 now (`src/shared/packages/pyforge-atlas/tests/unit/datasets/test_pypi_json_request_dataset.py`).
- A run in which every repository or project is gone is still taken for an outage, except in the PyPI JSON store with the flag on. A host that answers 404 to everything has more likely moved than lost them all, and writing those rows would empty the store.
- After a refresh that was switched off (`PYPI_JSON_FANOUT_LIMIT=0`) or had no candidates, a run with the flag on, nothing due and no serials keeps that marker; before, it cleared any marker, the true ones too.
- An error object with status 200 is known by the keys `error`, `errors` or `message`. One with other keys still counts as an answer without a version in the host and registry stores.
