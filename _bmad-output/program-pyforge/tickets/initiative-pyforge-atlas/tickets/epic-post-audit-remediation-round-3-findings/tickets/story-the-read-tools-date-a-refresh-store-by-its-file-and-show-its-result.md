---
title: "the read tools date a refresh store by its file and show its stale marker"
ticket: 7
status: done
interactive: true
review: none
deferred:
  - summary: "The MCP read tools still give no age and no stale marker for 42 catalog entries that keep one, the GitLab, Codeberg and registry stores among them, and still call the read of an Anaconda downloads entry that fetches nothing a live fetch."
    evidence: >-
      2026-12-24. Measured while building atlas Story 10.7 and by its independent review, by reading each entry
      through the read face with no network. All 42 answer `unavailable`, "no provenance available for dataset type
      ..." (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/provenance.py:329`), which is an honest gap and not a
      false claim. Ten are the GitLab, Codeberg and registry stores. Their file's time cannot be given as it stands: a
      run its failure budget stopped rewrites the file with last-good rows, only to record what it asked
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/vcs_sources.py:583`), so after an outage the file
      is dated today though no row is. The review showed it with a fetcher that always fails. Keeping the file's time
      on such a run, or giving the marker with no time, would settle it. Sixteen are the stores whose class derives
      from `ExternalRefreshDataset`: the vulnerability and OSV stores, the five OS indexes, the Basilisk package list,
      trending, `pypi_conda_map_store` and six discovery and identity stores. Sixteen more keep a marker of their own:
      the two Basilisk advisory entries, `vulnerability_rollup_snapshots`, the six migration entries, three tables
      that degrade to empty (`core_feedstock_attribution`, `identity_packages_primary`, `vcs_migration_categories`),
      three tracked seeds (`discovery_curated_groups_seed`, `seed_cwe_categories`, `seed_spdx_schema`) and
      `repo_dependency_history`. The count is of the classes of atlas's own catalog that can write a marker. And
      `core_anaconda_downloads_raw`, whose `load()` returns an empty frame and opens no connection
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:398`), answers `live-fetch`
      with zero rows, since it holds an HTTP dataset inside
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/provenance.py:318`). Not fixed in the Story: the operator
      asked for the GitHub store. Severity low: the gap says it is one, and the empty entry holds no row to misread.
    location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/provenance.py:329
    severity: low
---

# 10.7 result

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| the store is dated by its file and shows its marker | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:991`, `refreshed` and `last_good_path`; `src/shared/packages/pyforge-atlas/src/pyforge/atlas/provenance.py:284` | `src/shared/packages/pyforge-atlas/tests/unit/mcp/test_read_surface.py::test_read_dataset_gives_a_refresh_stores_own_age_and_its_stale_marker`, one case for each of the two stores, through the real `read_dataset`; written first and run on the code as it stood | red in both: `live-fetch` and the time of the call. With the fix: `file-mtime`, the file's own time, and `stale: repositories that failed: 1 (HTTP 500) -- they keep last-good` |
| a clean store, and one never written | the same lines | `test_read_dataset_of_a_clean_refresh_store_is_dated_by_its_file` (two cases) and `test_read_dataset_of_a_refresh_store_never_written_says_so` | red in all three; now `not fetched this load: the copy as last fetched`, and `unavailable` with `stale: store absent (never refreshed)`. The whole file: `5 failed, 25 passed` on the code as it stood, `30 passed` now |
| a host or registry store is never dated by its file | they are not among the stores at `:284` | `test_read_dataset_never_dates_a_host_or_registry_store_by_its_file` (two cases), written after the review | passes on the code as it stood; fails on this Story's first version (`2 failed, 28 passed`), which dated them |
| a read that is the fetch still says so | unchanged | `test_read_dataset_api_dataset_reports_live_fetch` and `test_resolve_for_catalog_dataset_request_dataset_composing_an_api_dataset_is_a_live_fetch` | pass before and after |
| the entries of atlas's own catalog | the same lines | a script that reads every such entry of atlas's own catalog through the read face, with a six-day-old file and a marker, under `unshare -rn` | the GitHub and PyPI JSON entries: `live-fetch` before, `file-mtime` with the marker's reason after. The ten host and registry entries: `unavailable` before and after |
| the row is proved at its fix commit | the ledger's `fixed` line of `DW-atlas-35-6-5` | `pixi run --frozen -e pyforge-guild pyforge steward preflight prove-row DW-atlas-35-6-5 --station atlas --per-hunk` | exit 0: `without-fix: fails`, `with-fix: passes`, `origin-main: absent`; two hunks, a docstring and a comment, are inert |
| both halves of atlas's suite | the whole change | `pyforge-atlas-test` and `pyforge-atlas-live-test` in `-e pyforge-atlas` | on `432bec62`, exit 0 each: `3083 passed, 19 skipped`, `59 passed, 5 skipped`; `389 passed`, `166 passed`, `103 passed` |

## Notes

- The fix covers the GitHub store the operator named and the PyPI JSON store, which made the same false claim for the same reason.
- The first version of the fix covered the class those two share with the GitLab, Codeberg and registry stores, and dated ten more entries by their file. The review showed that such a file can be dated today when no row is, so they are left out, as they were.
- After a partly failed refresh the file's time is the time of that refresh, though some rows are older. The store does not keep a time for each row it could not read. The marker's reason is what says so, which is why both are given.
- The kind and the wording are the ones the read face already uses for a source that served its last-good copy. No key of the answer is new.
- `DW-atlas-10-7` carries what is left: 42 entries that keep a marker and do not show it, and one entry that fetches nothing and says `live-fetch`.
- A clean PyPI JSON answer is dated by the last write of the file. A refresh in which some projects fail leaves no marker, so some rows can be older; they carry their own `fetched_at`. Read, not run.
- The two members stand at the end of the class, so no line above them moves and the citations other rows make into that file still hold.

## Review

An independent review by a context that built nothing read the change at `72408185` and ran its tests against the old source. Verdict: pass with corrections. It found the fix right for the GitHub store, no other reader of the answer changed, and no request sent by any read.

- Should fix, answered by a change of the code: for the host and registry stores a run that fetched nothing rewrites the file, so the first version gave a time no row has. They are left out again, and a test holds that.
- Notes, answered: `DW-atlas-10-7` counts every entry that keeps a marker the read tools hide; the Story no longer names a requirement its epic does not cover; the epic's memlog has a line that gives the operator's words as they were written.

A second pass by the same context read the narrowed change at `432bec62`. Verdict: pass with corrections, of one count. It found the ten host and registry entries answer exactly as on `main` before the Story, and of the catalog's 147 entries only the two stores differ; five changes of its own to the code each failed a test.

- Should fix, answered: the entries that keep a marker the read tools hide are 42, not 35. The author counted them again from the catalog.
- Note, answered: the test on the host and registry stores now also holds the reason, so a resolver that failed would not pass it.
- Note, recorded: a GitHub store written before its rows had a `kind` is rewritten once by a run that got nothing, which moves its time that once. Not changed.
