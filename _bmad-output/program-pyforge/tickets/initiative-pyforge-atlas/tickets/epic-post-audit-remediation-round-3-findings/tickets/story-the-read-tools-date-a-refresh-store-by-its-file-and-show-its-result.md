---
title: "the read tools date a refresh store by its file and show its stale marker"
ticket: 7
status: in-review
interactive: true
review: none
deferred:
  - summary: "The MCP read tools still give no age and no stale marker for fifteen refresh stores of the other family, and still call the read of an Anaconda downloads entry that fetches nothing a live fetch."
    evidence: >-
      2026-12-24. Measured while building atlas Story 10.7, by reading each entry through the read face with no
      network. Fifteen catalog entries whose class derives from `ExternalRefreshDataset`
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:213`) answer `unavailable`, "no
      provenance available for dataset type ..."
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/provenance.py:326`), though each has a store file and a
      marker: the vulnerability and OSV stores, the five OS indexes, the Basilisk package list, trending, and the six
      other discovery and identity stores. That is an honest gap and not a false claim. `pypi_conda_map_store`, of the
      same family, was not tried. And `core_anaconda_downloads_raw`, whose `load()` returns an empty frame and opens
      no connection (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:398`), answers
      `live-fetch` with zero rows, since it holds an HTTP dataset inside
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/provenance.py:315`). Not fixed in the Story: the operator
      asked for the GitHub store, and these do not share its class. Severity low: the gap says it is one, and the
      empty entry holds no row to misread.
    location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/provenance.py:326
    severity: low
---

# 10.7 result

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| ATLAS-REQ-7 — a refresh store is dated by its file and shows its marker | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:991`, `refreshed` and `last_good_path`; `src/shared/packages/pyforge-atlas/src/pyforge/atlas/provenance.py:283` | `src/shared/packages/pyforge-atlas/tests/unit/mcp/test_read_surface.py::test_read_dataset_gives_a_refresh_stores_own_age_and_its_stale_marker`, one case for each of the four store classes, through the real `read_dataset`; written first and run on the code as it stood | red in all four: `live-fetch` for the GitHub and PyPI JSON stores, `unavailable` for a host and a registry. With the fix: `file-mtime`, the file's own time, and `stale: repositories that failed: 1 (HTTP 500) -- they keep last-good` |
| a clean store, and one never written | the same lines | `test_read_dataset_of_a_clean_refresh_store_is_dated_by_its_file` (four cases) and `test_read_dataset_of_a_refresh_store_never_written_says_so` | red in all five; now `not fetched this load: the copy as last fetched`, and `unavailable` with `stale: store absent (never refreshed)`. The file: `9 failed, 23 passed` before, all pass after |
| a read that is the fetch still says so | unchanged | `test_read_dataset_api_dataset_reports_live_fetch` and `test_resolve_for_catalog_dataset_request_dataset_composing_an_api_dataset_is_a_live_fetch` | pass before and after |
| the twelve catalog entries | the same lines | a script that reads every such entry of atlas's own catalog through the read face, with a six-day-old file and a marker, under `unshare -rn` | before: two `live-fetch`, ten `unavailable`. After: twelve `file-mtime` with the marker's reason |
| the row is proved at its fix commit | the ledger's `fixed` line of `DW-atlas-35-6-5` | `pixi run --frozen -e pyforge-guild pyforge steward preflight prove-row DW-atlas-35-6-5 --station atlas --per-hunk` | exit 0: `without-fix: fails`, `with-fix: passes`, `origin-main: absent`; two hunks, a docstring and a comment, are inert |
| both halves of atlas's suite | the whole change | `pyforge-atlas-test` and `pyforge-atlas-live-test` in `-e pyforge-atlas` | @@SUITES@@ |

## Notes

- The fix is in the class the stores share, so it reaches eleven entries beside the GitHub store the row names. One of them, PyPI JSON, made the same false claim.
- After a partly failed refresh the file's time is the time of that refresh, though some rows are older. The store does not keep a time for each row it could not read. The marker's reason is what says so, which is why both are given.
- The kind and the wording are the ones the read face already uses for a source that served its last-good copy. No key of the answer is new.
- `DW-atlas-10-7` carries what is left: fifteen stores of the other family give no age and no marker, and one entry that fetches nothing says `live-fetch`.
- The two members stand at the end of the class, so no line above them moves and the citations other rows make into that file still hold.
