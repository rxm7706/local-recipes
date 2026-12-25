---
title: "what each run fetches again, and where a TTL gate can stand"
ticket: 5
status: in-review
interactive: true
review: none
deferred:
  - summary: "No last-good copy survives between runs of the weekly workflow: the Actions cache refuses every save under a spending budget and keeps an entry seven days, so each run starts from nothing and fetches everything again."
    evidence: >-
      2026-12-24. Measured while building atlas Story 2.5, from the logs of the `vizro` job in the three runs of
      `kedro-viz-publish.yml` that built the data since 2026-12-20: runs 50657246643 (2026-12-20), 50734980329
      (2026-12-21) and 51653339221 (2026-12-24). In each, the restore step logged `Cache not found for input keys:
      pyforge-atlas-last-good-<run>-1, pyforge-atlas-last-good-`, and the save step logged `Failed to save: Unable to
      reserve cache`; the run of 2026-12-24 gives the reason, `Cache reservation failed: You have reached your
      configured budget, your cache is now read only to prevent additional charges`. Each run then built from nothing:
      its log says `vdb is -1 s old (cadence 604800 s): rebuilding it` and `pypi_json_raw: 21829 of 21829 candidates
      eligible this run` (21815 and 21816 in the two earlier runs), and it took 86.1, 81.5 and 92.8 minutes. Read on
      2026-12-24 with `gh api repos/rxm7706/local-recipes/actions/cache/usage` (exit 0): 11,015,059,481 bytes in 19
      entries; `.../actions/cache/storage-limit` (exit 0): 70 GB; `.../actions/cache/retention-limit` (exit 0): 7
      days. The closed row `DW-atlas-37-12-1` recorded 40 GB and 45 days on 2026-10-25, and a restore that worked.
      Seven days is the gap between two weekly runs, so an entry saved by one would be at its limit when the next
      reads it. The steps are `.github/workflows/kedro-viz-publish.yml:236` and `:259`. Not fixed in the Story: the
      budget and the retention are settings of the repository and its account, the operator's, never changed from a
      session. Until they are raised, no fetch gate has a store to read on the weekly run, whatever is wired. Severity
      medium: a source that cannot be reached on a run serves an empty table there instead of its last copy, which is
      what Story 37.12 was built to prevent, and each run fetches about 80 minutes of data again.
    location: .github/workflows/kedro-viz-publish.yml:236
    severity: medium
  - summary: "`GitHubRequestDataset.save` deletes the store's stale marker when a refresh is not yet due, so the rows a partly failed refresh could not read lose their marker for up to the cadence and are not asked again."
    evidence: >-
      2026-12-24. Found while building atlas Story 2.5. The gate reads `if not data.force and not
      self._refresh_due(data.cadence_seconds): self._clear_stale(); return`
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1119`), and a partly failed
      refresh writes the store and marks it stale (the same file, `:1041` to `:1052`). The stores of the hosts and of
      the registries also ask `not self.is_stale()` before they skip
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/vcs_sources.py:810`, `:928`), so they ask again
      after a failed run; this one does not. Run on the class with a scratch store and no network (`unshare -rn`, a
      script kept outside the repository): after a store and a marker are written, `is_stale()` is `True`; after one
      `save` of a request whose cadence is 604800, `is_stale()` is `False` and the marker file is gone, and nothing
      was fetched. Not fixed in the Story: the operator said no wiring yet, and the fix changes what a run fetches.
      Severity low: the fetch needs a credential, and in the three real runs of the weekly workflow this store sent
      nothing (0 seconds each).
    location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1119
    severity: low
---

# 2.5 result

## Verification & AC Proof

| ID | Where | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| ATLAS-REQ-3 — a row for each of the 16 incremental entries | the first table below | a script that walks the project's registered pipelines and its catalog on a real session, kept outside the repository | 16 entries, written by 13 nodes; none of the 13 reads an entry it writes |
| ATLAS-CAP-3 — the gate before each fetch, with path and line | the second table below | read from the source, each cited line read again by the author; nine test files that hold the gates, run in `-e pyforge-atlas`: `tests/unit/datasets/test_s3_downloads.py`, `test_pypi_json_phase_h.py`, `test_refresh_assets.py`, `test_vcs_sources.py`, `test_failure_budget.py`, `test_vulnerability_stores_live.py`, `test_clickhouse_downloads.py`, `test_core_sources_last_good.py` and `tests/integration/test_plain_run_fresh_root.py` | exit 0: `281 passed` |
| the seconds of each source in three real runs | the second table below, last column | `gh run view --job <id> --log` for the `vizro` job of runs 50657246643, 50734980329 and 51653339221, parsed by a script that takes each `Loading data from`, `Saving data to` and `Running node` line and the time to the next one | 536 steps in each run; the steps add up to 5158, 4886 and 5566 seconds, against Kedro's own totals in the logs, 5157.7, 4886.7 and 5566.4 |
| ATLAS-REQ-3 — what the dataset's fetch stamp means | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/incremental_parquet.py:249` to `:250` and `:271` | a probe on the real class with a pinned clock, kept outside the repository | run 1 stamps every row with its own time; eight days later 3 of 3 rows read stale; run 2 saves the same rows, stamps them with its own time, and 0 of 3 read stale; no row of run 1's file is kept |
| ATLAS-CAP-3 — the design options and a recommendation | the section "Where a TTL gate can stand" below | none: a design | five places, each with what it needs and what it breaks |
| `DW-atlas-2-4` carries the measure | `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/deferred-work-ledger.md`, the row's `verified` line | `deferred-work-check` | exit 0 |
| no file under `src/` is changed | the change itself | `git diff --stat origin/main -- src` | no output: nothing under `src/` differs from `origin/main` |

## What each incremental entry reads

| Incremental entry | TTL, s | Written by | Reads | Its TTL value is read by |
| --- | --- | --- | --- | --- |
| `core_downloads` | 604800 | `compute_downloads` (core) | `core_anaconda_downloads_raw`, `core_s3_download_stats_raw` | nothing but the hook |
| `core_downloads_channel_breakdown` | 604800 | `compute_downloads` (core) | `core_anaconda_downloads_raw`, `core_s3_download_stats_raw` | nothing but the hook |
| `core_downloads_platform_breakdown` | 604800 | `compute_downloads` (core) | `core_anaconda_downloads_raw`, `core_s3_download_stats_raw` | nothing but the hook |
| `core_downloads_pyver_breakdown` | 604800 | `compute_downloads` (core) | `core_anaconda_downloads_raw`, `core_s3_download_stats_raw` | nothing but the hook |
| `core_version_download_history` | 604800 | `compute_version_download_history` (core) | `core_anaconda_downloads_raw`, `core_s3_version_downloads_raw` | nothing but the hook |
| `pypi_cross_channel_flags` | 604800 | `flag_cross_channel` (pypi_intelligence) | `pypi_cross_channel_repodata_raw` | nothing but the hook |
| `pypi_current_versions` | 604800 | `fetch_pypi_current_versions` (pypi_intelligence) | `pypi_json_raw`, `pypi_universe` | `refresh_pypi_json_store`, as the cadence of `pypi_json_raw` (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/pypi_intelligence/nodes.py:951`) |
| `pypi_downloads_monthly` | 2592000 | `fetch_pypi_downloads` (pypi_intelligence) | `pypi_clickhouse_downloads_raw`, `pypi_bigquery_downloads_raw` | nothing but the hook |
| `pypi_intelligence_enriched` | 604800 | `enrich_pypi_intelligence` (pypi_intelligence) | `pypi_json_raw` | nothing but the hook |
| `pypi_tier3_channel_flags` | 604800 | `flag_tier3_channels` (pypi_intelligence) | `discovery_homebrew_packages_raw`, `discovery_nixpkgs_packages_raw`, `discovery_spack_packages_raw`, `discovery_debian_packages_raw`, `discovery_fedora_packages_raw` | nothing but the hook |
| `pypi_universe` | 604800 | `enumerate_pypi_universe` (pypi_intelligence) | `pypi_simple_index_raw` | nothing but the hook |
| `vcs_live_health` | 86400 | `fetch_live_health` (vcs_health) | `vcs_github_api_raw` | nothing but the hook |
| `vcs_registry_versions` | 604800 | `track_registry_versions` (vcs_health) | `vcs_registry_npm_raw`, `vcs_registry_cran_raw`, `vcs_registry_cpan_raw`, `vcs_registry_luarocks_raw`, `vcs_registry_crates_raw`, `vcs_registry_rubygems_raw`, `vcs_registry_maven_raw`, `vcs_registry_nuget_raw` | `refresh_vcs_registry_stores`, as a store cadence (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/vcs_health/nodes.py:154`) |
| `vcs_upstream_versions` | 604800 | `track_upstream_versions` (vcs_health) | `vcs_github_api_raw`, `vcs_gitlab_api_raw`, `vcs_codeberg_api_raw` | `refresh_vcs_github_store` and `refresh_vcs_host_stores`, as a store cadence (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/vcs_health/nodes.py:114`, `:131`) |
| `vulnerability_package_rollup` | 604800 | `summarize_vdb_vulns` (vulnerability) | `vulnerability_vdb_store`, `vulnerability_cisa_kev`, `vulnerability_epss_scores`, `vulnerability_cwe_categories`, `core_packages_enumerated` | nothing but the hook |
| `vulnerability_package_version_vulns` | 2592000 | `per_version_vulns` (vulnerability) | `vulnerability_vdb_store`, `core_version_download_history`, `vulnerability_cisa_kev`, `vulnerability_epss_scores` | nothing but the hook |

Thirteen of the sixteen TTL values are read by no code but the hook, which sets them on a dataset that nothing asks. `vcs_live_health` declares 86400 seconds (`src/shared/packages/pyforge-atlas/conf/base/parameters.yml:59`), and the store it reads refreshes on the 604800 of `vcs_upstream_versions`.

## What each source fetches, and what stands before the fetch

| Source entry | Fetches in | Gate before the fetch today | A second run a minute later, stores kept | Seconds in the runs of 12-20 / 12-21 / 12-24 |
| --- | --- | --- | --- | --- |
| `core_anaconda_downloads_raw` | none is needed | `load()` returns an empty frame and opens no connection (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:398`) | nothing, as on the first | 0 / 0 / 0 |
| `core_s3_download_stats_raw`, `core_s3_version_downloads_raw` | `load()` | an ETag for each month file (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/s3_downloads.py:311`), behind the flag `live_public_sources` (`:355`); the listing has none (`:300`) | the listing again, once for each entry; no month file | 65 / 90 / 94 |
| `pypi_cross_channel_repodata_raw` | `load()` | none (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/core_sources.py:1179`) | every channel again | 3 / 5 / 4 |
| `pypi_json_raw` | `save()`, on a request from `refresh_pypi_json_store` | flag on: a rule for each project, never fetched, serial moved, or fetched more than 30 days ago (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1374`, `:1381`, `:1383`; the 30 days are a constant, `:189`). Flag off: the store's cadence (`:1578`) | flag on: the eligible projects only. Flag off: nothing | 2181 / 2182 / 2184 |
| `pypi_clickhouse_downloads_raw` | `load()` | the flag only (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/clickhouse_downloads.py:275`); no cadence | every query again | 2 / 2 / 2 |
| `pypi_bigquery_downloads_raw` | none is needed | `load()` returns an empty frame or raises (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1599`) | nothing, as on the first | 0 / 0 / 0 |
| `discovery_homebrew_packages_raw`, `discovery_nixpkgs_packages_raw` and 3 more of its kind | `save()`, on a request from `refresh_discovery_*_store` | the store's cadence (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:347`), which is `ttls[<store>]` (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/pypi_intelligence/nodes.py:957`), behind the flag (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/tier3_sources.py:293`) | nothing | 6 / 6 / 6 |
| `pypi_simple_index_raw` | `load()`, by two nodes | none (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/core_sources.py:1035`; `src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/pypi_intelligence/pipeline.py:77`, `:89`) | the whole index again, twice | 7 / 8 / 6 |
| `vcs_github_api_raw` | `save()`, on a request from `refresh_vcs_github_store` | the store's cadence (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1119`), then a credential | nothing; and the not-due run deletes the store's stale marker (`DW-atlas-2-5-2`) | 0 / 0 / 0 |
| `vcs_registry_npm_raw`, `vcs_registry_cran_raw` and 6 more of its kind | `save()`, on a request from `refresh_vcs_registry_stores` | not stale and not due (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/vcs_sources.py:928`) | nothing after a clean run; every identifier again after a run its failure budget stopped | 245 / 226 / 225 |
| `vcs_gitlab_api_raw`, `vcs_codeberg_api_raw` | `save()`, on a request from `refresh_vcs_host_stores` | not stale and not due (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/vcs_sources.py:810`) | nothing after a clean run; every identifier again after a stopped one | 402 / 438 / 430 |
| `vulnerability_vdb_store` | `save()`, on a request from `refresh_vdb_store` | the store's cadence (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:347`) and the database's own age (`:553`); the cadence is `refresh_cadences` (`src/shared/packages/pyforge-atlas/conf/base/parameters.yml:102`) | nothing | 1893 / 1591 / 2250 |


The seconds are the wall time of the source's own load and save steps in the `vizro` job of the three runs. Together these sources took 4805, 4546 and 5202 seconds, 93 percent of each run's steps. The runs took 86.1, 81.5 and 92.8 minutes.

What the sources said in those runs:

- `pypi_json_raw`: `21815 of 21815`, `21816 of 21816` and `21829 of 21829 candidates eligible this run`. In the last, 158 projects failed, all with 404. The fan-out took 2181, 2182 and 2184 seconds.
- `vulnerability_vdb_store`: `vdb is -1 s old (cadence 604800 s): rebuilding it` in each; 35458, 35460 and 35479 targets; 1893, 1591 and 2250 seconds.
- GitLab: 412 identifiers asked in each; the host answered 429 to unauthenticated traffic, and the run stopped at its failure budget (`361 s spent on failed requests (budget 300 s)`) with 45, 63 and 63 finished. A stopped store is marked stale, so the next run asks all 412 again.
- RubyGems, npm, Codeberg, Maven and crates finished clean: 164, 216, 34, 3 and 10 identifiers in the last run.
- `vcs_github_api_raw`, the Anaconda download counts and BigQuery sent nothing: no credential, and two entries whose `load()` fetches nothing by design.
- `pypi_simple_index_raw` was loaded twice in each run.

## Every run of the weekly workflow starts from nothing

The workflow restores the sources' last-good copies before the build and saves them after (`.github/workflows/kedro-viz-publish.yml:236`, `:259`). In all three runs the restore found no entry and the save was refused. `DW-atlas-2-5` carries the lines and the limits. Two more facts are the workflow's own design, not a fault:

- `stores/vdb` is left out of the cache (`:244`; the comment at `:221` gives 9.6 GB), so the vulnerability database is rebuilt on every run even when the cache works.
- No output layer is kept (`:226`): "so a stopped node's table in `intermediate/`, `primary/` or `derived/` cannot hide behind an old file". The incremental entries are output-layer files. The closed row `DW-atlas-37-12-2` says the same of them: they "stay uncached by design".

So on the weekly run a second run does not exist today. With the stores kept, by the gates above and their tests, not by a run: the PyPI JSON fan-out would ask only the projects its rule finds eligible, the clean registries and Codeberg would skip (about four and a half minutes), GitLab would ask all 412 again, the vulnerability database would still be rebuilt, and the four sources with no gate would fetch as now.

## What stands between the dataset's TTL and a fetch

1. The dataset is written after the fetch. The fetch happens when the source is loaded, or when a refresh node saves a request to it; the node that writes the incremental entry runs later.
2. No node reads the entry it writes, and Kedro refuses one that would (`kedro/pipeline/node.py:720`, "A node cannot have the same inputs and outputs"). So a node never sees the rows of the run before.
3. The file is overwritten whole on each save (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/incremental_parquet.py:271`). There is no row kept from the run before to be fresh.
4. No node hands the dataset a fetch time, so the dataset stamps every row with the time of the save (`:249` to `:250`). The stamp says when the run wrote the row, not when its data was fetched. The probe above shows what follows: a source that served its last-good copy still yields rows that read fresh. On this machine's data root, written by one run on 2026-10-17, `pypi_universe` holds 916,440 rows with one stamp and `pypi_cross_channel_flags` 12,054 with one.
5. On the weekly workflow no output layer is kept between runs, by its own rule.

The catalog contract says a node calls the mask to decide which rows need fetching again (`_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/catalog-contract.md:319`). As the pipelines are built, no node can.

## Where a TTL gate can stand

Each place is judged by what it needs and what it breaks. None is wired here.

**0. First, let a second run exist on the weekly workflow.** The operator raises or clears the cache's spending budget and sets a retention longer than a week (it was 45 days), and rules on whether `stores/vdb` joins the cache. Needs: two repository settings, and a ruling on 9.6 GB. Breaks: nothing. Without it nothing below changes what the weekly run fetches.

**1. Keep the gate in the source, and take its cadence from the entry's TTL.** The gate stays where the fetch is. Each source store's cadence is read from the TTL of the incremental entry it feeds, as three already are; the stores of the OS indexes and the vulnerability database read keys of their own today. The four sources with no gate get the store gate their siblings have: the cross-channel repodata, the PyPI simple index, ClickHouse, and the S3 listing. Needs: four gates, each with its last-good copy; the cadence wiring for thirteen entries; a ruling on `vcs_live_health`, one day declared against seven in force; and new wording for ATLAS-CAP-3 and three lines of the catalog contract, which say the dataset class makes the decision. Breaks: a source that is fetched on every run today is then fetched once in its TTL, so its rows can be up to a TTL old on a warm run.

**2. Make the stamp true.** The dataset carries the time its source fetched, not the time of the save: each of the thirteen nodes passes a fetch time through, or the dataset is handed its source's. The verdict then tells a reader how old a row's data is. It is still not a fetch gate. Needs: a fetch time from each source (PyPI JSON keeps one for each row, a store has its file's time). Breaks: the meaning of `fetched_at` for whatever reads it now; the provenance read shows it (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/provenance.py:257`).

**3. A rule for each row inside the sources that fetch row by row, on the TTL.** PyPI JSON already has one, with a constant of 30 days that comes from the legacy phase (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:189`, `:1383`); the hosts and the registries ask every identifier of a due store. The rule would read the entry's TTL and ask only what is older. The mask's arithmetic could be shared; the state it reads is the source store's, which is kept between runs. Needs: a design for each source, and a ruling on leaving parity with the legacy 30 days. Breaks: the parity tests of that phase.

**4. Let the output be read back.** A second catalog entry on the same file, handed to the node that builds the request, so the request asks only for what the mask calls stale; and the output layers kept between runs. This is the only place where the mask is used as the contract words it. Needs: sixteen more catalog entries or a merge in the dataset's save, true stamps (2), and the workflow's rule on output layers reversed. Breaks: that rule, which exists so a stopped node cannot hide behind an old file.

**Recommended.** 0 is the operator's and comes first, since it is the only one that changes the weekly run now. Then 1: it puts every fetch under one kind of gate, in the layer that is kept, and makes each TTL value mean something. 2 is small and separate, and worth doing if the stamp is to be shown to readers. 3 waits for a ruling on parity. 4 is not recommended: it reverses a rule the workflow keeps on purpose, to reach a result 1 and 3 reach without it.

## Notes

- No live run of the pipelines was made. A run sends requests to outside hosts, and nothing about the repository goes to an outside service without the operator's explicit ask. The three runs are the workflow's own; their logs were read with `gh`.
- What a warm run fetches is reasoned from the gates and their tests. No warm run of the whole pipeline exists to measure: every real run was cold, and this machine's data root holds one run from 2026-10-17 in which most sources returned nothing.
- Which flags were on in the three runs is read from their effect, not from a setting: the PyPI JSON fan-out logged the eligible count, which only its flag-on path logs (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1511`), and GitLab was asked for identifiers.
- The gate map was first drawn by a read-only subagent and then checked: every line cited in the tables was read again by the author, and nine test files were run.
- Two things the measure found beside the question are rows of this Story: `DW-atlas-2-5`, the cache that keeps nothing, and `DW-atlas-2-5-2`, the GitHub store that deletes its stale marker on a run that is not due.
- The numbers for the run of 2026-12-20 and for 2026-12-21 come from the same parser as those of 2026-12-24. A step's seconds run from its log line to the next step's line, so the lines a dataset logs in between belong to it.
