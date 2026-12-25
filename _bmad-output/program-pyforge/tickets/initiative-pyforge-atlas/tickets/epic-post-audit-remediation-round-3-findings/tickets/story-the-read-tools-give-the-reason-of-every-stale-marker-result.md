---
title: "the read tools give the reason of every stale marker"
ticket: 8
status: in-progress
interactive: true
review: none
deferred: []
---

# 10.8 result

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| every entry that keeps a marker shows its reason, and no time | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/provenance.py:333` | `src/shared/packages/pyforge-atlas/tests/unit/orchestration/test_no_stale_marker_is_hidden.py::test_no_entry_of_the_catalog_hides_the_marker_it_keeps`, run against a copy of the code as it stood | red: `42 of 57 entries keep a stale marker and do not show it`; with the fix none is hidden |
| a host or registry store gives the reason and no time, and with no marker answers as before | the same line | `src/shared/packages/pyforge-atlas/tests/unit/mcp/test_read_surface.py::test_read_dataset_never_dates_a_host_or_registry_store_by_its_file` (two cases), through the real `read_dataset` | red in both; now `no provenance available for dataset type ...; stale: <reason>`, and without the second half once the marker is gone |
| the table and seed classes give their marker, and a good read removes it | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/degraded_json.py:46`, `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/degrading_parquet.py:62` | `src/shared/packages/pyforge-atlas/tests/unit/datasets/test_story_27_2_degraded_datasets.py::test_a_degraded_read_leaves_a_marker_and_the_next_good_read_removes_it` (two cases) | red in both; pass now |
| the repository history gives its marker | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/dependency_history.py:692` | `src/shared/packages/pyforge-atlas/tests/unit/datasets/test_dependency_history.py::test_the_marker_a_degraded_repository_leaves_is_readable` | red; passes now |
| an entry whose read fetches nothing is no live fetch | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/provenance.py:321` | `src/shared/packages/pyforge-atlas/tests/unit/mcp/test_read_surface.py::test_read_dataset_of_an_entry_that_fetches_nothing_is_no_live_fetch` | red: `live-fetch`; now `unavailable` with the reason |
| the row is proved at its fix commit | the ledger's `fixed` line of `DW-atlas-10-7` | `pyforge steward preflight prove-row DW-atlas-10-7 --station atlas --per-hunk` | @@PROVE2@@ |
| both halves of atlas's suite | the three Stories of this change together | `pyforge-atlas-test` and `pyforge-atlas-live-test` in `-e pyforge-atlas` | @@SUITES@@ |

## Notes

- No time goes with the reason. A file's time is not always its rows': the review of Story 10.7 showed a host store's file rewritten by a run that fetched nothing.
- The first run of the catalog-wide test failed for a fault of its own and not of the code. It was corrected and run again against a copy of the code as it stood; the figure in the table is that run's.
- A table or a seed writes its marker in `load()`, when it finds no file or cannot read it. Nothing removed a seed's marker, and a table's went only when the table was saved. Shown as it was, it would have called a file that came back stale for ever. A good read now removes it. The catalog index, which reads the same files, gains the same.
- `kind` stays `unavailable`: the tools still do not know how old these rows are, and now say so beside the marker.
