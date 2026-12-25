---
title: "the TTL hook takes the call Kedro makes, and each incremental dataset gets its TTL"
ticket: 4
status: in-review
interactive: true
review: none
deferred:
  - summary: "No node asks an `IncrementalParquetDataset` whether its rows are stale, so the TTL each incremental dataset holds changes no fetch."
    evidence: >-
      2026-12-24. Measured while building atlas Story 2.4, which made the TTL reach each of the 16 incremental entries
      on every plane. `git grep -n -w -I "stale_mask\|fresh_mask" -- src/shared/packages/pyforge-atlas/src` finds the
      two names in `datasets/incremental_parquet.py` and in no other file, and the two calls of `is_stale(` under
      `src/` are on another class and pass no frame (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/vcs_sources.py:810`,
      `:928`). So nothing reads the verdict the TTL feeds
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/incremental_parquet.py:313`). ATLAS-REQ-3 says
      the class shall preserve TTL gating, and ATLAS-CAP-3 that freshness, resumption and re-fetch decisions are made
      in the dataset class and never in a node: the class can give the verdict and no fetch asks for it. Not
      measured: what each pipeline that writes one of the 16 entries fetches on a second run, every row again or a
      part by some other gate. One node keeps a 30-day recheck of its own on the fetch stamp
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/pypi_intelligence/nodes.py:321`). Not fixed in
      the Story: which fetch gates on the dataset's verdict is a decision for each pipeline's port, and the fetches
      sit in source datasets, so it is more than a call added to a node. Severity medium: a requirement and a
      capability rest on a verdict nothing reads, and no live schedule fetches on a cadence yet (`DW-C1-1`).
    location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/incremental_parquet.py:313
    severity: medium
---

# 2.4 result

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| ATLAS-REQ-3 — pluggy hands the hook the arguments it reads | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/hooks.py:64`, `def after_catalog_created(self, catalog, conf_catalog, parameters)`, no default | `src/shared/packages/pyforge-atlas/tests/unit/test_hooks.py::test_kedro_s_own_call_gives_each_incremental_dataset_its_ttl`, written first and run on the hook as it stood; it makes the call through Kedro's own hook manager with all six arguments of the hookspec | red: `assert {'ds_a': None, 'ds_b': None} == {'ds_a': 604800, 'ds_b': 2592000}`. With the fix it passes. With the old signature alone put back on a copy of the source it fails the same way |
| ATLAS-REQ-3 — the hook reads the key Kedro passes | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/hooks.py:77`, `.get("params:ttls")` | the same test, with the old key alone put back on a copy of the source | fails: `ValueError: IncrementalParquetDataset catalog entries have no params:ttls.<name> and would silently never re-fetch: ['ds_a', 'ds_b']`. Dropping the defaults without this line would have failed every session |
| the guard runs on the call Kedro makes | the same two lines | `tests/unit/test_hooks.py::test_kedro_s_own_call_reaches_the_guard_for_an_entry_with_no_ttl`, written first | red: `Failed: DID NOT RAISE ValueError`. With the fix it passes |
| each plane holds the TTLs | the same two lines | the four tests of `src/shared/packages/pyforge-atlas/tests/unit/orchestration/test_ttl_reaches_each_plane.py`, written first: a session's catalog, the catalog `KedroSession.run` hands its runner, the catalog of the MCP face's `bootstrapped_session` and `loaded_catalog`, and the IO managers of `pyforge.atlas.orchestration.definitions.defs` | red: all four fail, each with `None` for every one of the 16 incremental entries. With the fix all four pass. A script run before and after gave the same counts: 0 of 16 and then 16 of 16 on each of the four, and on the Dagster plane the IO manager's `ttl_seconds` field and the dataset it wraps agree |
| the hook's older unit tests pass the shape Kedro passes | `src/shared/packages/pyforge-atlas/tests/unit/test_hooks.py`, `_as_kedro_passes` | the file, on the hook as it stood and with the fix | on the hook as it stood, five of the eight older tests fail on the guard's `ValueError`, because the old key finds no TTL. The two files together: `11 failed, 3 passed` before, `14 passed` after |
| what the hook now builds, and what that costs | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/hooks.py:82`, the loop over the entries `params:ttls` names | three scripts kept outside the repository, on a real session of atlas's project | `params:ttls` names 36 entries, 16 incremental and 20 of other classes. Building a catalog leaves 116 of 227 entries built, where it left 80. Building all 36 on a fresh catalog took 9.4 ms at best of five, against 178.6 ms for the catalog. Building a catalog with the fix created no path under the project and tried no socket connection |
| the row is proved at its fix commit | commit `6a4659f7`, the ledger's `fixed` line of `DW-atlas-6-3-2` | `pixi run --frozen -e pyforge-guild pyforge steward preflight prove-row DW-atlas-6-3-2 --station atlas --per-hunk` | exit 0: `without-fix: fails`, `with-fix: passes`, `origin-main: absent`; one hunk is listed as inert, the module docstring |
| both halves of atlas's suite | the whole change | `pyforge-atlas-test` and `pyforge-atlas-live-test` in `-e pyforge-atlas` | exit 0 each: `3072 passed, 19 skipped`, `59 passed, 5 skipped`; `389 passed`, `166 passed`, `103 passed` |
| steward's trigger-map test, which reads every test file | the new test file | `python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q` | exit 0: `72 passed` |

## Notes

- Measured before any change, by scripts kept outside the repository, with `kedro` 1.9.0, `pluggy` 1.6.0, `kedro-dagster` 0.8.1 and `dagster` 1.13.28. `pluggy._hooks.varnames` on the hook as it stood gives `('catalog',)` as the arguments pluggy passes. Kedro's `parameters` argument on atlas's project has 80 keys, among them `parameters` and `params:ttls`, and no key `ttls` (`kedro/framework/context/context.py:297`, `:307`, `:321`, `:338`).
- The operator's line for the Story said to drop the defaults. That alone would have made the guard raise on every session, on every plane, because the hook would then be handed `parameters` and still find no TTL in it. The Story does both.
- The hook declares three of the six arguments of the hookspec, the three it reads. pluggy passes an implementation any subset.
- The hook keeps its rule of touching the entries `params:ttls` names and no other. That is 36 entries, and 20 of them are not incremental: nodes read those as cadences through `params:ttls`, and the hook builds them and gives them nothing. Narrowing the hook to the 16 was weighed and not done: it saves about 4 ms and adds a second rule to a hook that needs one.
- `(conf_catalog or {})` and `(parameters or {})` stay in the body, though neither argument can be absent now. Removing them changes no behaviour, so no test could hold the change.
- Not done, and why: no node asks an incremental dataset whether its rows are stale, so the TTL changes no fetch. `DW-atlas-2-4` carries it. What the fix changes at run time is the TTL each dataset holds and describes, the `ttl_seconds` field of its Dagster IO manager, and the guard.
- Read, not run: a Dagster run launched by the daemon imports atlas's definitions in its own process, which builds the catalog there and fires the hook again. The test reads the IO managers of one process.
- Two knowledge-base pages under `.claude/docs/` describe `after_catalog_created`. Neither says how pluggy picks arguments or how Kedro keys `parameters`. They belong to another change; its session has the two facts.
