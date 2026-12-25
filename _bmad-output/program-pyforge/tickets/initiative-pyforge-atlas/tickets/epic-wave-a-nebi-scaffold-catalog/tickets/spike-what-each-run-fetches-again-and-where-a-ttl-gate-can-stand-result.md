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
      pyforge-atlas-last-good-<run>-1, pyforge-atlas-last-good-`, and the save step logged `Cache reservation failed:
      You have reached your configured budget, your cache is now read only to prevent additional charges` and `Failed
      to save: Unable to reserve cache`. Each run then built from nothing: its log says `vdb is -1 s old (cadence
      604800 s): rebuilding it` and `pypi_json_raw: 21829 of 21829 candidates eligible this run` (21815 and 21816 in
      the two earlier runs). The build took 86.1, 81.5 and 92.8 minutes by Kedro's own clock, in jobs of 88.7, 83.7
      and 95.7 minutes. Read on 2026-12-24 with `gh api repos/rxm7706/local-recipes/actions/cache/usage` (exit 0):
      11,015,059,481 bytes in 19 entries; `.../actions/cache/storage-limit` (exit 0): 70 GB;
      `.../actions/cache/retention-limit` (exit 0): 7 days. The closed row `DW-atlas-37-12-1` recorded 40 GB and 45
      days on 2026-10-25, and a restore that worked. Seven days is the gap between two weekly runs, so an entry saved
      by one would be at its limit when the next reads it. The steps are `.github/workflows/kedro-viz-publish.yml:236`
      and `:259`; the key is one for each run attempt (`:245`), so each run that saves adds an entry, whose size is
      not measured. Not fixed in the Story: the budget and the retention are settings of the repository and its
      account, the operator's, never changed from a session, and raising a budget costs money. Until they change, no
      fetch gate has a store to read on the weekly run, whatever is wired. Severity medium: a source that cannot be
      reached on a run serves an empty table there instead of its last copy, which is what Story 37.12 was built to
      prevent, and each run repeats source steps of 80 to 91 minutes, the vulnerability scan among them.
    location: .github/workflows/kedro-viz-publish.yml:236
    severity: medium
  - summary: "`GitHubRequestDataset.save` deletes the store's stale marker when a refresh is not yet due, so the rows a partly failed refresh could not read lose their marker, and are not asked again until the cadence passes."
    evidence: >-
      2026-12-24. Found while building atlas Story 2.5. The gate reads `if not data.force and not
      self._refresh_due(data.cadence_seconds): self._clear_stale(); return`
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1119`), and a partly failed
      refresh writes the store, which makes it young, and marks it stale (the same file, `:1041` to `:1052`). The
      stores of the hosts and of the registries also ask `not self.is_stale()` before they skip
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/vcs_sources.py:810`, `:928`), so they ask again
      after a failed run; this one does not. Run on the class with a scratch store and no network (`unshare -rn`, a
      script kept outside the repository, run by the author and again by the Story's review): after a store and a
      marker are written, `is_stale()` is `True`; after one `save` of a request whose cadence is 604800, `is_stale()`
      is `False` and the marker file is gone, and nothing was fetched. No test asks for this behaviour, and one holds
      the other for the hosts and the registries
      (`src/shared/packages/pyforge-atlas/tests/unit/datasets/test_failure_budget.py`,
      `test_the_run_after_a_stopped_run_asks_again_whatever_the_stores_age`). Not fixed in the Story: the operator
      said no wiring yet, and the fix changes what a run fetches. Severity low: the fetch needs a credential, and in
      the three real runs of the weekly workflow this store sent nothing (0 seconds each).
    location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1119
    severity: low
  - summary: "The weekly workflow leaves the whole of `stores/vdb` out of its cache, though the store's gate reads only the parsed file there: with that file kept, a run inside the cadence would skip the rebuild and the scan, 26 to 38 minutes of each run."
    evidence: >-
      2026-12-24. Found by the independent review of atlas Story 2.5 and run again by the author. The store's gate
      judges the age of `vdb_parsed.parquet`
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:347`, `:459`); the database under
      `home`, about 10 GB, is opened only once that file is due (`:553`), and a read needs the parsed file alone
      (`:591`). A probe on the real class with a scratch store, a stand-in for the subprocess and no network (`unshare
      -rn`, kept outside the repository): with a parsed file one day old and no `home`, a `save` runs no subprocess;
      with the file eight days old it runs the age check, the build and the extract. The workflow's cache paths
      exclude all of `stores/vdb` (`.github/workflows/kedro-viz-publish.yml:244`, `:267`), and its comment says the
      9.6 GB are rebuilt every run (`:221`). The step took 1893, 1591 and 2250 seconds in the three real runs, and
      wrote 427,712, 427,719 and 451,133 rows; the size of the parsed file is not measured. Two things stand before
      the gain. The cache must keep a copy at all (`DW-atlas-2-5`). And the cadence, 604800 seconds, equals the weekly
      schedule: the run of 2026-12-24 judged the store at 20:18 and wrote the file after 20:55, so a run one week
      later, judging at the same minute, would find it about 37 minutes short of due and skip, and the run after would
      rebuild (`:320` to `:328`; reasoned from the log, not run, and whether a restored file keeps its time is not
      checked). A kept file has a cost of its own: the scan is of the versions the packages had when it ran, so on a
      run that skips, a package that has released since reads as not affected in its current version and a new package
      has no row. A probe on the node `summarize_vdb_vulns` with made-up frames, written by the review and run again
      by the author, shows both: with the scan's version current the count of known exploited flaws is 1, with a newer
      version current it is 0. Today every run scans, so this would be new on the published pages. A third choice is
      to keep the database and scan on every run; the store's own note times a build at 16 minutes and a scan at 5
      minutes 28 seconds (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:465`), and it needs
      code. Not fixed in the Story: it is a change of the workflow's two cache path lists, a scope the operator
      approved on 2026-10-24 (`DW-atlas-37-12-2`), and whether the cache takes back one file under a folder its list
      excludes is not checked. Severity medium: it is the second largest step of a run.
    location: .github/workflows/kedro-viz-publish.yml:244
    severity: medium
  - summary: "Twenty-two source entries have no gate between runs, so each run asks for them again, and seven raw sources and stores have a TTL declared in `params:ttls` that no code reads."
    evidence: >-
      2026-12-24. Measured while building atlas Story 2.5, after its independent review found the first count short.
      Of the 69 catalog entries a real run loads or saves that are not plain files, 22 go to the network with nothing
      that remembers the run before: `core_cf_graph_raw`, which holds a copy in memory for an hour and loads 11 times
      in a run (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/core_sources.py:937`),
      `core_repodata_raw`, loaded three times (`:755`), the two channeldata entries (`:803`),
      `core_feedstock_outputs_raw` (`:711`), `pypi_simple_index_raw`, loaded twice (`:1035`),
      `pypi_cross_channel_repodata_raw` (`:1179`), `pypi_clickhouse_downloads_raw`
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/clickhouse_downloads.py:275`), the three
      vulnerability feeds (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/vulnerability_feeds.py:342`),
      `pypi_parselmouth_mapping_raw`, `pypi_endoflife_raw` and `seed_spdx_upstream_list_raw`
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/json_sources.py:158`), the six migration entries
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/migration_status.py:194`, `:328`), and the two
      Basilisk advisory entries, whose requests are always forced
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/vulnerability/nodes.py:667`, `:676`) and which
      sent nothing in the three real runs for want of a credential. Together the 22 took 120, 128 and 123 seconds in
      those runs. Seven keys of `params:ttls` name a raw source or a store and are read by no code:
      `core_cf_graph_raw` (`src/shared/packages/pyforge-atlas/conf/base/parameters.yml:28`), `pypi_conda_map_store`
      (`:36`), `pypi_endoflife_raw` (`:37`), the three feeds (`:50`, `:53`, `:54`) and
      `vulnerability_osv_offline_store` (`:55`). Each carries a `future_consumer` note that names the Story which was
      to gate the fetch; the hook hands a TTL to incremental datasets alone
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/hooks.py:124`). One of the 22 must stay as it is: the
      serials of the simple index decide which PyPI projects are asked again
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1576`). Not fixed in the
      Story: which source gets a gate, and of what kind, is a design the operator rules on. Severity low: about two
      minutes of a run of 82 to 93, and a source fetched on every run is as fresh as it can be.
    location: src/shared/packages/pyforge-atlas/conf/base/parameters.yml:28
    severity: low
  - summary: "Each run of the weekly workflow spends its whole failure budget on GitLab: the host answers 429 to requests that carry no credential, 45 to 63 of 412 identifiers finish, and the run waits six to seven minutes."
    evidence: >-
      2026-12-24. Measured while building atlas Story 2.5, from the logs of the three real runs. Each says `gitlab:
      asking for 412 identifier(s)` and then `gitlab unavailable this run: HTTP 429; 361 s spent on failed requests
      (budget 300 s); finished 63 of 412; the host said RateLimit-Name=unauthenticated_traffic_per_ip ...
      Retry-After=3600` (45 of 412 in the first run). The store's save took 380, 412 and 388 seconds. The budget is
      300 seconds of failures for a host in a run
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/rate_limit.py:211`). A stopped store is marked
      stale and is asked again on the next run whatever its age
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/vcs_sources.py:810`), the longest unasked
      identifiers first (`:549`), so with a store kept between runs each run would move on by some fifty identifiers;
      with none kept, each asks the same ones. No TTL gate changes this. Not fixed in the Story: a credential for the
      host is the operator's, and stopping at the first 429 whose `Retry-After` is longer than the budget is a change
      of the refresh. Severity low: six to seven minutes of a run, and the rows not reached keep their last-good
      values only where a store is kept.
    location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/vcs_sources.py:810
    severity: low
---

# 2.5 result

## Verification & AC Proof

| ID | Where | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| ATLAS-REQ-3 — a row for each of the 16 incremental entries | the first table below | a script that walks the project's registered pipelines and its catalog on a real session, kept outside the repository | 16 entries, written by 13 nodes; none of the 13 reads an entry it writes |
| ATLAS-CAP-3 — the gate before each fetch, with path and line | the second table below: every catalog entry a real run loads or saves that is not a plain file, 69 of them | read from the source, each cited line read again by the author; nine test files that hold the gates, run in `-e pyforge-atlas`: `tests/unit/datasets/test_s3_downloads.py`, `test_pypi_json_phase_h.py`, `test_refresh_assets.py`, `test_vcs_sources.py`, `test_failure_budget.py`, `test_vulnerability_stores_live.py`, `test_clickhouse_downloads.py`, `test_core_sources_last_good.py` and `tests/integration/test_plain_run_fresh_root.py`; and eight more that hold the gates of the other stores: `test_basilisk.py`, `test_basilisk_population.py`, `test_identity_live_sources.py`, `test_identity_sources.py`, `test_migration_status.py`, `test_repodata_uploads.py`, `test_tier3_sources.py` and `test_upstream_discovery.py` | exit 0 each: `281 passed` and `469 passed` |
| the seconds of each source in three real runs | the second table below, last column | `gh run view --job <id> --log` for the `vizro` job of runs 50657246643, 50734980329 and 51653339221, parsed by a script that takes each `Loading data from`, `Saving data to` and `Running node` line and the time to the next step's line | 443 load, node and save steps in each run; they add up to 5158, 4886 and 5566 seconds, against Kedro's own totals in the logs, 5157.7, 4886.7 and 5566.4 |
| ATLAS-REQ-3 — what the dataset's fetch stamp means | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/incremental_parquet.py:249` to `:250` and `:271` | a probe on the real class with a pinned clock, kept outside the repository | run 1 stamps every row with its own time; eight days later 3 of 3 rows read stale; run 2 saves the same rows, stamps them with its own time, and 0 of 3 read stale; no row of run 1's file is kept |
| which part of the vulnerability store its gate reads | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:347`, `:459`, `:553` | a probe on the real class with no network, written by the review and run again by the author | a parsed file one day old and no database: `subprocess calls = []`; eight days old: `['age', 'build', 'extract']` |
| ATLAS-CAP-3 — the places a gate can stand, and what to rule on first | the last two sections below | none: a design | six places, each with what it needs and what it breaks; five rulings, four in the order of the seconds each would change and last the question the row asked |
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

Four tables in that column are written by other nodes, each from entries of the second table: `vulnerability_cisa_kev` from `vulnerability_cisa_kev_raw`, `vulnerability_epss_scores` from `vulnerability_epss_raw`, `vulnerability_cwe_categories` from `vulnerability_cwe_catalog_raw`, and `core_packages_enumerated` from `core_repodata_raw` and `core_channeldata_raw`.

`params:ttls` has 36 keys. Sixteen are read by code, each as the cadence of a source store: three of them name an incremental entry, thirteen a store. Twenty are read by nothing but the hook: the other thirteen incremental entries, on whose datasets the hook sets a value that nothing asks, and seven raw sources and stores (`DW-atlas-2-5-4`). `vcs_live_health` declares 86400 seconds (`src/shared/packages/pyforge-atlas/conf/base/parameters.yml:59`), and the store it reads refreshes on the 604800 of `vcs_upstream_versions`. The vulnerability store feeds two incremental entries whose TTLs differ, 604800 and 2592000 (`:51`, `:52`); its one cadence is a third key.

## What a run fetches, and what stands before each fetch

Every catalog entry that a real run loads or saves and that is not a plain file, largest first. The entries behind the sixteen are all here: a node that writes one reads sources, or reads tables other nodes made from sources.

| Entry | Fetches in | Gate before the fetch today | A second run a minute later, stores kept | Seconds in the runs of 12-20 / 12-21 / 12-24 |
| --- | --- | --- | --- | --- |
| `vulnerability_vdb_store` | `save()`, on a request from `refresh_vdb_store` | the age of the parsed file, `vdb_parsed.parquet`, against the store's cadence (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:347`, `:459`); only once that is due, the age of the database itself (`:553`). The cadence is `refresh_cadences` (`src/shared/packages/pyforge-atlas/conf/base/parameters.yml:102`) | nothing | 1893 / 1592 / 2250 |
| `pypi_json_raw` | `save()`, on a request from `refresh_pypi_json_store` | flag on: a rule for each project, never fetched, serial moved, or fetched more than 30 days ago (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1374`, `:1381`, `:1383`; the 30 days are a constant, `:189`), and the store's cadence is not asked, on purpose (`:1576`). Flag off: the store's cadence (`:1578`) | flag on: the eligible projects only. Flag off: nothing | 2181 / 2182 / 2184 |
| `vcs_gitlab_api_raw`, `vcs_codeberg_api_raw` | `save()`, on a request from `refresh_vcs_host_stores` | not stale and not due (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/vcs_sources.py:810`); a due store asks every identifier, the longest unasked first (`:549`) | nothing after a clean run; a store its failure budget stopped is stale, and asks again | 402 / 438 / 430 |
| `vcs_registry_npm_raw`, `vcs_registry_cran_raw` and 6 more of its kind | `save()`, on a request from `refresh_vcs_registry_stores` | not stale and not due (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/vcs_sources.py:928`) | nothing after a clean run; a stopped store asks again | 245 / 226 / 225 |
| `discovery_basilisk_packages_raw` | `save()`, on a request from `refresh_basilisk_packages` | the store's cadence (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:347`), which is `ttls[<store>]` (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/upstream_discovery/nodes.py:102`), behind the flag (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/basilisk.py:842`) | nothing | 89 / 102 / 113 |
| `core_s3_download_stats_raw`, `core_s3_version_downloads_raw` | `load()` | an ETag for each month file (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/s3_downloads.py:311`), behind the flag (`:355`); the listing has none (`:300`) | the listing again, once for each entry; no month file | 65 / 90 / 94 |
| `core_cf_graph_raw` | `load()`, 11 times in a run | a copy held in memory for an hour (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/core_sources.py:937`, `:866`); nothing between runs | its four files again | 56 / 52 / 54 |
| `core_repodata_raw` | `load()`, 3 times in a run | none (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/core_sources.py:755`) | every subdir again, on each load | 36 / 43 / 37 |
| `core_repodata_uploads_raw` | `load()`, twice in a run | an ETag for each subdir (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/repodata_uploads.py:440`), behind the flag (`:504`) | a conditional request for each subdir on each load; a body only where it changed | 29 / 26 / 26 |
| `vcs_migration_detail_raw`, `vcs_migration_longterm_status_raw` and 4 more of its kind | `save()` for the detail, `load()` for the five lists | the flag only (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/migration_status.py:194`, `:328`) | everything again | 9 / 11 / 12 |
| `pypi_simple_index_raw` | `load()`, twice in a run | none (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/core_sources.py:1035`; `src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/pypi_intelligence/pipeline.py:77`, `:89`) | the whole index again, twice | 7 / 8 / 6 |
| `discovery_homebrew_packages_raw`, `discovery_nixpkgs_packages_raw` and 3 more of its kind | `save()`, on a request from `refresh_discovery_*_store` | the store's cadence (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:347`), `ttls[<store>]` (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/pypi_intelligence/nodes.py:959`), behind the flag (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/tier3_sources.py:293`) | nothing | 6 / 6 / 6 |
| `pypi_cross_channel_repodata_raw` | `load()` | none (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/core_sources.py:1179`) | every channel again | 3 / 5 / 4 |
| `discovery_aoss_premium_python_raw`, `discovery_anaconda_dist_2026x_raw` and 4 more of its kind | `save()`, each on a request from its refresh node | the store's cadence (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:347`), `ttls[<store>]` (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/upstream_discovery/nodes.py:91`, `:113`, `:133`, `:662`, `:673`, `:685`); the last two also need a credential (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/identity_sources.py:371`) | nothing | 4 / 4 / 5 |
| `trending_candidates` | `save()`, on a request from `refresh_trending_candidates` | the store's cadence (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:347`), `ttls["trending_candidates"]`, one day (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/upstream_discovery/nodes.py:62`) | nothing | 4 / 3 / 4 |
| `vulnerability_cisa_kev_raw`, `vulnerability_epss_raw` and 1 more of its kind | `load()` | none (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/vulnerability_feeds.py:342`); each has a TTL declared that nothing reads (`src/shared/packages/pyforge-atlas/conf/base/parameters.yml:50`, `:53`, `:54`) | everything again | 2 / 3 / 2 |
| `core_feedstock_outputs_raw` | `load()` | none (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/core_sources.py:711`) | the whole archive again | 2 / 2 / 2 |
| `pypi_clickhouse_downloads_raw` | `load()` | the flag only (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/clickhouse_downloads.py:275`) | every query again | 2 / 2 / 2 |
| `core_channeldata_raw`, `core_anaconda_main_channeldata_raw` | `load()` | none (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/core_sources.py:803`) | everything again | 2 / 2 / 2 |
| `vulnerability_osv_offline_store` | `save()`, on a request from `refresh_osv_offline_store` | the store's cadence (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:347`), from `refresh_cadences` (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/vulnerability/nodes.py:175`) | nothing | 2 / 2 / 2 |
| `pypi_parselmouth_mapping_raw`, `pypi_endoflife_raw` and 1 more of its kind | `load()` | none (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/json_sources.py:158`) | everything again | 1 / 1 / 1 |
| `vulnerability_basilisk_raw`, `vulnerability_basilisk_detail_raw` | `save()`, on a request that is always forced (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/vulnerability/nodes.py:667`, `:676`) | a flag and a credential (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/basilisk.py:403`, `:586`); no cadence | everything again, when the flag and the token are there | 0 / 0 / 0 |
| `vcs_github_api_raw` | `save()`, on a request from `refresh_vcs_github_store` | the store's cadence (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1119`), then a credential | nothing; and the not-due run deletes the store's stale marker (`DW-atlas-2-5-2`) | 0 / 0 / 0 |
| `core_anaconda_downloads_raw`, `pypi_bigquery_downloads_raw` | nowhere | `load()` returns an empty frame (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:398`, `:1599`) | nothing, as on the first | 0 / 0 / 0 |
| `repo_dependency_history` | `save()` can clone and fetch repositories | a flag (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/dependency_history.py:971`), and the list of repositories, which ships empty (`src/shared/packages/pyforge-atlas/conf/base/parameters.yml:148`) | nothing, as on the first | 0 / 0 / 0 |

Fourteen more read or write local files only, and took 22, 16 and 20 seconds together: `discovery_recipe_extras_raw`, `discovery_local_recipes_raw`, `catalog_index_raw`, `identity_packages_primary`, `core_feedstock_attribution`, `vcs_migration_categories`, `seed_spdx_schema`, `seed_cwe_categories`, `discovery_curated_groups_seed`, `discovery_aoss_free_python_raw`, `vulnerability_rollup_snapshots`, `pypi_conda_map_store`, `derived_purl_exports`, `derived_purl_artifacts`.

The seconds are the wall time of each entry's own load and save steps in the `vizro` job of the three runs. By the kind of gate:

| Kind of gate | Entries | Seconds in the three runs |
| --- | --- | --- |
| a cadence for the whole store | 26 | 2645 / 2372 / 3035 |
| a rule for each project (the PyPI JSON fan-out) | 1 | 2181 / 2182 / 2184 |
| an ETag for each file | 3 | 94 / 116 / 120 |
| none between runs | 22 | 120 / 128 / 123 |
| no fetch at all | 3 | 0 / 0 / 0 |

The 52 entries that go to the network took 5040, 4798 and 5462 seconds, 98 percent of each build's steps. The builds took 86.1, 81.5 and 92.8 minutes by Kedro's clock, in jobs of 88.7, 83.7 and 95.7 minutes.

What the sources said in those runs:

- `pypi_json_raw`: `21815 of 21815`, `21816 of 21816` and `21829 of 21829 candidates eligible this run`. In the last, 158 projects failed, all with 404. The fan-out took 2181, 2182 and 2184 seconds.
- `vulnerability_vdb_store`: `vdb is -1 s old (cadence 604800 s): rebuilding it` in each; 35458, 35460 and 35479 targets; its save step, the rebuild and the scan together, took 1893, 1591 and 2250 seconds (the table adds its two loads). The log prints nothing between the two, so their split is not known.
- GitLab: 412 identifiers asked in each; the host answered 429 to requests with no credential, and the run stopped at its failure budget (`361 s spent on failed requests (budget 300 s)`) with 45, 63 and 63 finished (`DW-atlas-2-5-5`).
- RubyGems, npm, Codeberg, Maven and crates finished clean: 164, 216, 34, 3 and 10 identifiers in the last run.
- `vcs_github_api_raw`, the two Basilisk advisory entries, the Anaconda download counts and BigQuery sent nothing: no credential, or a `load()` that fetches nothing by design.
- `core_cf_graph_raw` was loaded 11 times in each run, `core_repodata_raw` three times, `pypi_simple_index_raw` twice.
- Of the 52 entries that fetch, nine sent nothing in these runs: five for want of a credential (`vcs_github_api_raw`, the two Basilisk advisory entries, `ot_project_1_board_raw` and `discovery_staged_recipes_prs_raw`), and four registries with no identifier to ask (cran, cpan, luarocks and nuget).

## Every run of the weekly workflow starts from nothing

The workflow restores the sources' last-good copies before the build and saves them after (`.github/workflows/kedro-viz-publish.yml:236`, `:259`). In all three runs the restore found no entry and the save was refused: "You have reached your configured budget, your cache is now read only". `DW-atlas-2-5` carries the lines and the limits. Two more facts are the workflow's own design, not a fault:

- All of `stores/vdb` is left out of the cache (`:244`; the comment at `:221` gives 9.6 GB). The store's gate reads only the parsed file there, not the database (`DW-atlas-2-5-3`).
- Of the output layers it keeps one dataset, the vulnerability snapshot history (`:243`), by the operator's approval of 2026-10-24 (the closed row `DW-atlas-37-12-2`). "No other output-layer file persists, so a stopped node's table in `intermediate/`, `primary/` or `derived/` cannot hide behind an old file" (`:226`). None of the sixteen incremental entries' files is kept; the same row says they "stay uncached by design".

So on the weekly run a second run does not exist today, and every figure above is what each run costs.

## What stands between the dataset's TTL and a fetch

1. The dataset is written after the fetch. The fetch happens when the source is loaded, or when a refresh node saves a request to it; the node that writes the incremental entry runs later.
2. No node reads the entry it writes, and Kedro refuses one that would (`kedro/pipeline/node.py:720`, "A node cannot have the same inputs and outputs"). No second catalog entry points at one of the sixteen files. So a node never sees the rows of the run before.
3. The file is overwritten whole on each save (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/incremental_parquet.py:271`). There is no row kept from the run before to be fresh.
4. No node hands the dataset a fetch time, so the dataset stamps every row with the time of the save (`:249` to `:250`). The stamp says when the run wrote the row, not when its data was fetched. The probe above shows what follows: a source that served its last-good copy still yields rows that read fresh. On this machine's data root, written by one run on 2026-10-17, `pypi_universe` holds 916,440 rows with one stamp and `pypi_cross_channel_flags` 12,054 with one.
5. On the weekly workflow none of the sixteen files is kept between runs.

The catalog contract says a node calls the mask to decide which rows need fetching again (`_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/catalog-contract.md:319`). As the pipelines are built, no node can.

## Where a TTL gate can stand

Each place is judged by what it needs and what it breaks. None is wired here.

**A. In the source store, as its cadence.** It is there already for 26 entries. A TTL of an incremental entry reaches a store only where a refresh node reads it, which three do. Needs, to go further: a ruling for each entry on which store its TTL governs. Limits that the measure shows: the PyPI JSON fan-out does not ask its cadence on the live path, on purpose (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1576`), so the TTL of `pypi_current_versions` gates nothing there; the vulnerability store feeds two entries with different TTLs and can have one cadence; `vcs_live_health` declares a day and its store keeps seven; and a cadence equal to the schedule's interval can make a store skip every other run (see the third ruling below). Breaks: a store handed a longer TTL than its cadence today fetches less often, so its rows are older; the vulnerability store under the 30 days of `vulnerability_package_version_vulns` would be rebuilt a quarter as often.

**B. In one reusable dataset class around a source that fetches in `load()`.** The 22 entries with no gate between runs fetch that way, bar the migration detail and the two Basilisk entries. A class that wraps such a source, keeps its copy and its fetch time in a layer that is kept, and skips the fetch inside a TTL would cover them, and it is what ATLAS-CAP-3 names, "one reusable dataset class". Several already keep a last-good copy to fall back on. Needs: a way for the TTL to reach it, since the hook hands one to incremental datasets alone (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/hooks.py:124`); and a ruling for each source. Breaks: a source fetched on every run is then up to a TTL old. `pypi_simple_index_raw` must stay as it is: its serials decide which PyPI projects are asked again. Worth: these 22 took 120, 128 and 123 seconds of a run.

**C. For each row, in the host and registry stores.** They already keep the time each row was last asked and ask the longest unasked first (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/vcs_sources.py:483`, `:492`, `:549`, Story 51.1); a due store still asks every identifier. Needs: the TTL in the request the refresh node builds, and a comparison with each row's asked time before it is asked; no ruling on parity. Breaks: a row asked inside the TTL is not asked again though its upstream may have moved, where a due store asks every row today. It does not help GitLab, whose time goes on refused requests.

**D. For each project, in the PyPI JSON fan-out.** Its rule exists, with a constant of 30 days from the legacy phase (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:189`, `:1383`). Reading the TTL of `pypi_current_versions` in its place needs a ruling on leaving parity with that phase, and breaks its parity tests.

**E. Make the stamp true.** The dataset carries the time its source fetched, not the time of the save: each of the thirteen nodes passes a fetch time through, or the dataset is handed its source's. Its verdict then tells a reader how old a row's data is. It is not a fetch gate. Needs: a fetch time from each source. Breaks: the meaning of `fetched_at` for whatever reads it now; the provenance read shows it (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/provenance.py:257`).

**F. Let the output be read back.** A second catalog entry on the same file, handed to the node that builds the request, so the request asks only for what the mask calls stale; and the sixteen files kept between runs. This is the only place where the mask is used as the contract words it. Needs: sixteen more catalog entries or a merge in the dataset's save, true stamps (E), and the sixteen files added to the workflow's cache. There is a precedent: the snapshot history is an output-layer dataset that reads its own previous copy, and the workflow keeps it. Breaks: the workflow's rule that a stopped node's table cannot hide behind an old file, for sixteen tables.

## What to rule on, in the order the measure gives

A TTL gate on the incremental datasets would save nothing that was measured: they cannot gate, and what a run spends is spent where gates already stand or where a copy is not kept. Four rulings follow in the order of the seconds each would change on the weekly run, and last the question the row asked, which changes none.

1. **Let the workflow's cache keep a copy** (`DW-atlas-2-5`). The operator's: a spending budget and a retention longer than a week. It costs money, and each saving run adds an entry of a size not yet measured, under a limit of 70 GB. It is what lets the PyPI JSON fan-out ask only the projects its rule finds eligible instead of all 21,829 (36 minutes a run), and lets the clean stores skip on a run that is not due (RubyGems, the Basilisk package walk, npm, Codeberg and the small ones: about six minutes).
2. **Rule on the vulnerability store** (`DW-atlas-2-5-3`), 26 to 38 minutes of each run. Its gate reads only the parsed file, so keeping that file in the cache, in both of the workflow's path lists, would skip the rebuild and the scan on a run that is not due. What that breaks: the scan is of the versions the packages had when it ran. On a run that skips, a package that has released since reads as not affected in its current version, and a new package has no row; a probe on the node shows both, and neither reads as unknown. Today every run scans, so this would be new on the published pages. A third choice needs code: keep the database and scan on every run, which the store's own note times at 16 minutes for a build and 5 minutes 28 seconds for a scan (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:465`). Not measured: the parsed file's size, and whether the cache takes back one file under a folder its list excludes.
3. **Rule on a cadence equal to the schedule.** The cadence of every store but one is 604800 seconds (`trending_candidates` has a day), and the workflow runs weekly. A store is judged at one point of a run and written at a later one, so a week on it can be short of due: it skips, and refreshes the week after. That holds for a store that is judged late or takes long to save: the vulnerability store was judged at 20:18 and written after 20:55 in the last run, and RubyGems and npm take one to three minutes to save. For a store judged early and written within a second, such as the OS indexes, it turns on a few seconds' difference in when the job starts, either way. A cadence a day short of the interval refreshes every week; keeping 604800 lets some stores skip every other week. Reasoned from the gate and the logs' times, not run; whether a restored file keeps its time is not checked.
4. **The small ones, each on what a warm run shows**: GitLab's refused requests (`DW-atlas-2-5-5`, six to seven minutes), the sources with no gate between runs (B, about two minutes, `DW-atlas-2-5-4`), the skip for each row in the host and registry stores (C), and the GitHub store's marker (`DW-atlas-2-5-2`).
5. **What the TTL of an incremental dataset is for** (`DW-atlas-2-4`). It changes no second. The dataset's verdict is not the fetch gate and cannot be made one without F. Three choices: hand the thirteen values nothing reads to the source stores as cadences, as three are already (A); reword the contract and ATLAS-CAP-3 to say the gate is the source store's, and make the stamp true (E), so the verdict is a reader's measure of age; or leave the thirteen as declarations. The wording of a requirement and of the contract is the operator's, through the product owner.

Not recommended: F, which reverses for sixteen tables a rule the workflow keeps on purpose, to reach what A to D reach in the layer that is already kept; and any gate on the PyPI simple index.

What the first three would leave of a run of 82 to 93 minutes is not known: no warm run exists to measure, and how many PyPI projects move in a week is not in the logs.

## Notes

- No live run of the pipelines was made. A run sends requests to outside hosts, and nothing about the repository goes to an outside service without the operator's explicit ask. The three runs are the workflow's own; their logs were read with `gh`.
- What a warm run fetches is reasoned from the gates and their tests. No warm run of the whole pipeline exists to measure: every real run was cold, and this machine's data root holds one run from 2026-10-17 in which most sources returned nothing.
- Which flags were on in the three runs is read from their effect, not from a setting: the PyPI JSON fan-out logged the eligible count, which only its flag-on path logs (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1511`), and GitLab was asked for identifiers.
- The gate map was drawn by two read-only subagents and then checked: every line cited in the tables was read again by the author, and nine test files were run.
- Five things the measure found beside the question are rows of this Story: `DW-atlas-2-5`, the cache that keeps nothing; `DW-atlas-2-5-2`, the GitHub store that deletes its stale marker on a run that is not due; `DW-atlas-2-5-3`, the parsed vulnerability file left out of the cache; `DW-atlas-2-5-4`, the sources with no gate and the TTL keys nothing reads; and `DW-atlas-2-5-5`, GitLab's refused requests.
- A step's seconds run from its log line to the next step's line, so the lines a dataset logs in between belong to it. The runner is sequential.

## Review

An independent review by a context that built nothing read the first version of this file at `9505e812`. It parsed the three logs with a parser of its own, read every cited line, and ran probes with no network. Verdict: do not merge yet. It found the seconds of each source, the figures quoted from the logs, the cited lines, the first four of the five claims on what stands between the TTL and a fetch, and the row on the GitHub store right. The Story went back for three things, and the file was rewritten.

- Blocking, answered: the map held only the sources the thirteen nodes read directly, and said four sources had no gate. The sources behind the tables those nodes read were missing: the three vulnerability feeds, the conda repodata, the graph tarball and others. The map now holds every entry a real run loads or saves that is not a plain file, 69 of them; 22 have no gate between runs (`DW-atlas-2-5-4`).
- Blocking, answered: the design asked for a ruling on keeping 9.6 GB in the cache and said it broke nothing. The store's gate reads only the parsed file; the review showed it with a probe, run again here. That is `DW-atlas-2-5-3` and the second ruling. What a budget costs, and that each saving run adds an entry, is now said.
- Blocking, answered: the recommendation did not follow from the measure. Its first choice, a cadence from each entry's TTL and four new gates, would have changed about thirteen seconds of a run, and two of its reasons were false: the PyPI JSON fan-out does not ask its cadence on the live path, and the vulnerability store feeds two entries with different TTLs. The last section is now five rulings in the order of the seconds each would change.
- Should fix, answered: "no output layer is kept" was wrong. The workflow keeps one, the vulnerability snapshot history, which also is a precedent for place F.
- Should fix, answered: what the first choice would have broken was incomplete: a gate on the simple index would hold back the serials that decide what PyPI JSON asks, a cadence equal to the weekly schedule refreshes a store every other week, and nothing said how a TTL reaches a source that fetches in `load()`. A wrapper class around such a source was not listed; it is place B.
- Should fix, answered: the host and registry stores already keep the time each row was last asked (place C), and GitLab is stopped by the host after 45 to 63 identifiers, not asked for all 412 in vain.
- Should fix, answered: the 5158, 4886 and 5566 seconds are the sum of 443 load, node and save steps, not of 536.
- Notes, answered: 93 percent was the share of the first map's sources, and the share of all that fetch is 98; the vulnerability step is a rebuild and a scan; the builds' minutes are Kedro's clock, and the jobs took longer; all three logs give the budget line; the GitHub row says "until the cadence passes".

A second pass by the same context read the rework at `07bb3778`. Verdict: pass with corrections, of wording. It rebuilt the count of 69 from the three logs, found no entry missing or in the wrong kind, and found the kind totals, the 98 percent, the 36 TTL keys and every cited line right; it ran eight more test files that hold the other stores' gates.

- Should fix, answered: the second ruling did not say what a kept scan breaks. A run that skips serves the old scan against today's packages; the review's probe on the node, run again here, shows a package with a newer version reading as not affected. The ruling and `DW-atlas-2-5-3` say so now, and name a third choice.
- Should fix, answered: the third ruling claimed every such store would refresh every other week. It holds for a store judged late or slow to save; for one judged early and saved at once it turns on seconds. The ruling says which.
- Should fix, answered: the five rulings were not in the order of seconds: the one on what the TTL is for changes none and stood fourth. It is last, and it now lists place A among its choices.
- Should fix, answered: "about seven minutes" for the clean stores is about six.
- Should fix, answered: places A and C lacked what they need or break.
- Notes, answered: nine of the 52 entries that fetch sent nothing in these runs; the parsed file's size is not measured, so it is not called small; the operator approved the cache paths once, not line by line; the cache has two path lists; the eight more test files are named; the first table's four intermediate tables are traced to their sources.
