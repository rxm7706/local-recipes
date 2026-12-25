---
title: "the read tools give the reason of every stale marker"
ticket: 8
status: done
interactive: true
review: none
deferred:
  - summary: "A stale marker that cannot be parsed reads as no marker in the refresh, Basilisk and migration stores, so the read tools do not show it, while a snapshot, table or seed store calls such a marker stale."
    evidence: >-
      2026-12-25. Found by the independent review of atlas Story 10.8, which put a garbled marker beside the
      vulnerability and Basilisk package stores and read no `stale:`. Their `staleness()` answers `None` for one
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:315` and the readers like it), and two
      tests hold that on purpose:
      `tests/unit/datasets/test_refresh_assets.py::test_staleness_robust_to_malformed_marker` and
      `tests/unit/datasets/test_vulnerability_feeds.py::test_a_garbled_marker_reads_as_none`. `read_staleness`
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/snapshot_history.py`) says `staleness marker
      unreadable` instead. The fix is to choose one rule for both and change the other's tests. Not done in the Story:
      it reverses a rule those tests state. Severity low: the markers are written whole or not at all, so one is
      garbled only by hand or by a failing disk.
    location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:315
    severity: low
  - summary: "The Basilisk advisory and migration detail stores keep the marker of a read that found nothing after a later read finds rows, so the read tools show it beside them."
    evidence: >-
      2026-12-25. Found by the second independent review of atlas Story 10.8 and run by the reviewer, with no network:
      a store read empty (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/basilisk.py:457` and `:620`,
      `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/migration_status.py:500`), then filled by hand,
      then read again gives its row and the marker `not yet populated` or `no detail partitions yet`. The next refresh
      that writes the store clears it. Story 10.8 has a good read clear such a marker in the two refresh families, the
      tables and the seeds; these two classes write theirs in their own way and were left. The fix is the same: say in
      the marker that a read wrote it, and clear it on a read that finds rows. Severity low: it needs a store filled
      by hand, and it errs towards calling good data stale.
    location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/basilisk.py:457
    severity: low
  - summary: "A good read that clears a marker can delete one a refresh wrote between its look and its delete."
    evidence: >-
      2026-12-25. Found by the second independent review of atlas Story 10.8, which forced the order of the two steps:
      `_clear_read_marker` (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:223`) reads the
      marker, a refresh in another process writes its own, and the delete removes that one. The time between the two
      steps is very short, and only a marker a read had written opens it. A lock, or a rename before the look, would
      close it. Severity low: the next refresh that fails marks the store again.
    location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:223
    severity: low
---

# 10.8 result

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| every entry that keeps a marker shows its reason, and no time | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/provenance.py:333` | `src/shared/packages/pyforge-atlas/tests/unit/orchestration/test_no_stale_marker_is_hidden.py::test_no_entry_of_the_catalog_hides_the_marker_it_keeps`, run against a copy of the code as it stood | red: `42 of 58 entries keep a stale marker and do not show it`; with the fix none is hidden |
| a host or registry store gives the reason and no time, and with no marker answers as before | the same line | `src/shared/packages/pyforge-atlas/tests/unit/mcp/test_read_surface.py::test_read_dataset_never_dates_a_host_or_registry_store_by_its_file` (two cases), through the real `read_dataset` | red in both; now `no provenance available for dataset type ...; stale: <reason>`, and without the second half once the marker is gone |
| the table and seed classes give their marker, and a good read removes it | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/degraded_json.py:46`, `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/degrading_parquet.py:62` | `src/shared/packages/pyforge-atlas/tests/unit/datasets/test_story_27_2_degraded_datasets.py::test_a_degraded_read_leaves_a_marker_and_the_next_good_read_removes_it` (two cases) | red in both; pass now |
| the repository history gives its marker | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/dependency_history.py:692` | `src/shared/packages/pyforge-atlas/tests/unit/datasets/test_dependency_history.py::test_the_marker_a_degraded_repository_leaves_is_readable` | red; passes now |
| an entry whose read fetches nothing is no live fetch | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/provenance.py:321` | `src/shared/packages/pyforge-atlas/tests/unit/mcp/test_read_surface.py::test_read_dataset_of_an_entry_that_fetches_nothing_is_no_live_fetch` | red: `live-fetch`; now `unavailable` with the reason |
| a good read of a refresh store removes what a degraded read said, and nothing a refresh said | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:223`, `:310`, `:976` | `src/shared/packages/pyforge-atlas/tests/unit/orchestration/test_no_stale_marker_is_hidden.py::test_a_good_read_of_a_refresh_store_removes_what_a_degraded_read_said_and_nothing_else` | red: `28 refresh stores answer a good read with a marker that is not true`; now none |
| no marker holds a URL's user and password, written or read | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:208` | `src/shared/packages/pyforge-atlas/tests/unit/datasets/test_refresh_assets.py::test_a_marker_never_holds_the_user_and_password_of_a_url` (five cases, three of which hold what must stay) and the two cases of `test_read_dataset_never_dates_a_host_or_registry_store_by_its_file` | red: `4 failed, 57 passed`; pass now |
| a good read with no marker deletes nothing | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/degraded_json.py:53`, `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/degrading_parquet.py:69` | `src/shared/packages/pyforge-atlas/tests/unit/datasets/test_story_27_2_degraded_datasets.py::test_a_good_read_with_no_marker_deletes_nothing` (two cases) | red in both on this Story's first fix; pass now |
| both rows are proved at their fix commits | the ledger's `fixed` lines of `DW-atlas-10-7` and `DW-atlas-35-6-3` | `pyforge steward preflight prove-row <row> --station atlas --per-hunk` | exit 0 each: `DW-atlas-10-7`, nine code hunks pinned and two import lines a pinned hunk uses; `DW-atlas-35-6-3`, seventeen pinned |
| both halves of atlas's suite | the three Stories of this change together | `pyforge-atlas-test` and `pyforge-atlas-live-test` in `-e pyforge-atlas` | exit 0 each: `3100 passed, 19 skipped` and `59 passed, 5 skipped`; `390 passed`, `166 passed` and `103 passed` |

## Notes

- No time goes with the reason. A file's time is not always its rows': the review of Story 10.7 showed a host store's file rewritten by a run that fetched nothing.
- The first run of the catalog-wide test failed for a fault of its own and not of the code. It was corrected and run again against a copy of the code as it stood; the figure in the table is that run's.
- A table or a seed writes its marker in `load()`, when it finds no file or cannot read it. Nothing removed a seed's marker, and a table's went only when the table was saved. Shown as it was, it would have called a file that came back stale for ever. A good read now removes it. The catalog index, which reads the same files, gains the same.
- The review found the same fault in the refresh stores, which this Story made visible, so the open row `DW-atlas-35-6-3` is closed here for every such store. Two other families still keep such a marker, which is a row.
- Two things settle at the next refresh that writes the store. A marker a read wrote before this change does not say so, and stays through a good read. A Basilisk marker that names a walk over a store it kept, written before Story 36.4, holds that store partial.
- `kind` stays `unavailable`: the tools still do not know how old these rows are, and now say so beside the marker.
