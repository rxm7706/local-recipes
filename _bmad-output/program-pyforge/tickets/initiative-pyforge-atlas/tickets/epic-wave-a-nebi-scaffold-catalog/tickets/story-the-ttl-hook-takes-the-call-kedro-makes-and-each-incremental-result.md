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
      `src/` are on another class and pass no frame
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/vcs_sources.py:810`, `:928`). So outside the
      class itself nothing reads the verdict the TTL feeds
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/incremental_parquet.py:313`). ATLAS-REQ-3 says
      the class shall preserve TTL gating, and ATLAS-CAP-3 that freshness, resumption and re-fetch decisions are made
      in the dataset class and never in a node: the class can give the verdict and no fetch asks for it. The catalog
      contract states the same intent, and its lines are not changed here: "Row re-fetches; fresh rows skip"
      (`_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/catalog-contract.md:257`), "Nodes never read
      TTLs" (`:265`), while nodes of three pipelines bind `params:ttls` as cadences, and "A node calls the mask"
      (`:319`). Not measured: what each pipeline that writes one of the 16 entries fetches on a second run, every row
      again or a part by some other gate. Fetches are gated by other routes, none of them this verdict. A source
      dataset skips a refresh that is not yet due by a cadence a node reads from `params:ttls`
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/vcs_sources.py:810`, `:928`;
      `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1119`, `:1578`). For three
      incremental entries, `vcs_upstream_versions`, `vcs_registry_versions` and `pypi_current_versions`, that cadence
      is the entry's own value in `params:ttls`
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/vcs_health/nodes.py:114`, `:154`;
      `src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/pypi_intelligence/nodes.py:951`): the value gates
      a whole refresh there, while the TTL the dataset holds gates nothing. One source dataset also picks rows by
      rules of its own: `PyPIJsonFanOutDataset._eligible` takes a name never fetched, one whose serial moved, or one
      fetched more than 30 days ago
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1339`). Not fixed in the
      Story: which fetch gates on the dataset's verdict is a decision for each pipeline's port, and the fetches sit in
      source datasets, so it is more than a call added to a node. Severity medium: a requirement and a capability rest
      on a verdict nothing reads. The Dagster schedules are not brought up yet (`DW-C1-1`); a weekly workflow does run
      the pipelines, on a fresh runner (`.github/workflows/kedro-viz-publish.yml:37`, `:252`). Corrected after the
      Story's independent review: an earlier wording of this line named a recheck in a node, which is not on the run
      path, said no schedule fetches on a cadence, and named one gate where there are several.
    location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/incremental_parquet.py:313
    severity: medium
  - summary: "An environment file that sets any key of `ttls` replaces the whole block, because Kedro merges an environment's parameters one top-level key at a time: a file that leaves an incremental entry without a TTL makes the TTL hook's guard fail every catalog build, and a file that names all sixteen builds and drops every other cadence without a word."
    evidence: >-
      2026-12-24. Found by the independent review of atlas Story 2.4, on copies of the project with a
      `conf/local/parameters.yml` of three kinds (the review's logs, kept outside the repository; read by the Story's
      author, not run again). A file that sets one incremental entry's key: the catalog build fails with the guard's
      `ValueError`, which names the other fifteen. A file that sets one key of another class: it fails and names all
      sixteen. A file that sets all sixteen incremental keys: the build passes, and `trending_candidates` is gone from
      `ttls`. With the hook as it stood before the Story every such build passed and every TTL was `None`. Kedro's
      config loader merges destructively unless told otherwise (`kedro/config/omegaconf_config.py:626`, `:801`), and
      atlas's `CONFIG_LOADER_ARGS` name no `merge_strategy`
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/settings.py:109`). A node that reads a cadence gets a
      default for a key that is missing: `_coerce_cadence` and `clamp_ttl_cadence`
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/upstream_discovery/nodes.py:37`,
      `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:825`). So the silent loss of cadences
      predates the Story, and since the Story the guard stops the build in the first two cases before any node runs. A
      run-time override of one TTL merges deep and works. Not fixed in the Story: a `merge_strategy` of `soft` for
      parameters would merge every parameter block deep, which changes what every environment file means; the operator
      rules on it. Severity low: the likely mistake, a file that sets one key, is loud and names the entries; the
      silent case needs a file that names all sixteen incremental entries; `conf/base/parameters.yml` is the only
      parameters file git tracks, and `conf/local/` is ignored.
    location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/settings.py:109
    severity: low
---

# 2.4 result

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| ATLAS-REQ-3 — pluggy hands the hook the arguments it reads | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/hooks.py:79`, `def after_catalog_created(self, catalog, conf_catalog, parameters)`, no default | `src/shared/packages/pyforge-atlas/tests/unit/test_hooks.py::test_kedro_s_own_call_gives_each_incremental_dataset_its_ttl`, written first and run on the hook as it stood; it makes the call through Kedro's own hook manager with all six arguments of the hookspec | red: `assert {'ds_a': None, 'ds_b': None} == {'ds_a': 604800, 'ds_b': 2592000}`. With the fix it passes. With the old signature alone put back on a copy of the source it fails the same way |
| ATLAS-REQ-3 — the hook reads the key Kedro passes | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/hooks.py:92`, `.get("params:ttls")` | the same test, with the old key put back on a copy of the source; and `tests/unit/orchestration/test_ttl_reaches_each_plane.py::test_kedro_keys_the_ttls_params_ttls`, which reads what `KedroContext._get_parameters` builds on a real session | with the old key: `ValueError: IncrementalParquetDataset catalog entries have no params:ttls.<name> and would silently never re-fetch: ['ds_a', 'ds_b']`. Dropping the defaults without this line would have failed every session. The second test holds a fact of Kedro, not the fix: it passes before and after |
| the guard runs on the call Kedro makes | the same two lines, and the guard at `:104` | `tests/unit/test_hooks.py::test_kedro_s_own_call_reaches_the_guard_for_an_entry_with_no_ttl`, written first | red: `Failed: DID NOT RAISE ValueError`. With the fix it passes. After the review it matches the one entry with no TTL, `['ds_b']`, so it cannot pass on a message that names every entry |
| each plane holds the TTLs | the same lines | four tests of `src/shared/packages/pyforge-atlas/tests/unit/orchestration/test_ttl_reaches_each_plane.py`, written first: a session's catalog, the catalog `KedroSession.run` hands its runner, the catalog of the MCP face's `bootstrapped_session` and `loaded_catalog`, and the IO managers of `pyforge.atlas.orchestration.definitions.defs` | red: all four fail, each with `None` for every one of the 16 incremental entries. With the fix all four pass. A script run before and after gave the same counts: 0 of 16 and then 16 of 16 on each of the four, and on the Dagster plane the IO manager's `ttl_seconds` field and the dataset it wraps agree |
| the hook builds the incremental entries and no other | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/hooks.py:120`, the loop, and `:121`, its skip | `tests/unit/test_hooks.py::test_only_incremental_entries_are_built`, written after the review and run on the first fix (`6a4659f7`), which built every entry `params:ttls` names | red on the first fix: the entry of another class is built. Passes now. On a real session of atlas's project a catalog build leaves 96 of 227 entries built, the 80 parameter entries and the 16 incremental ones; the first fix left 116, and the hook as it stood before the Story 80 |
| an incremental entry that cannot be built fails the build with its own error | the same loop, which no longer catches | `tests/unit/test_hooks.py::test_an_incremental_entry_that_cannot_be_built_fails_the_build_with_its_own_error`, written after the review and run on the first fix | red on the first fix: `DID NOT RAISE`, the error was swallowed. A script on the first fix showed what the swallow left: `'broken' in catalog` is `False` afterwards and `catalog["broken"]` raises `DatasetNotFoundError: Dataset 'broken' not found in the catalog`. Now the build raises `DatasetError`, which names the argument |
| each part of the change is held by a test | the three hunks of the hook's code against `origin/main`: the signature, the key with the old loop's removal, and the new loop | `tests/unit/test_hooks.py`, against five copies of the source: the hook of `origin/main`, the first fix, and each hunk put back alone | `9 failed, 2 passed`; `2 failed, 9 passed`; `3 failed, 8 passed`, `9 failed, 2 passed` and `6 failed, 5 passed`. `test_kedro_s_own_call_gives_each_incremental_dataset_its_ttl` fails in each of the last three |
| the hook's older unit tests pass the shape Kedro passes | `src/shared/packages/pyforge-atlas/tests/unit/test_hooks.py`, `_as_kedro_passes` | the file, on the hook as it stood and with the fix | on the hook as it stood the older tests that inject fail on the guard's `ValueError`, because the old key finds no TTL. The two test files together: `11 failed, 3 passed` on the hook as it stood before the review's tests were added; `16 passed` now |
| what a catalog build costs and touches | the same loop | scripts kept outside the repository, on a real session of atlas's project | building a catalog with the fix created no path under the project and tried no socket connection. In one script run on this machine, before the fix, building the 16 incremental entries by hand on a fresh catalog took 5.2 ms at best of five, against 178.6 ms for the catalog; the review measured 3.4 ms against 121.5 ms |
| the row is proved at its fix commit | the ledger's `fixed` line of `DW-atlas-6-3-2` | `pixi run --frozen -e pyforge-guild pyforge steward preflight prove-row DW-atlas-6-3-2 --station atlas --per-hunk` | exit 0 at `6dc2f91d`, the commit that carries the review's change: `without-fix: fails`, `with-fix: passes`, `origin-main: absent`. Of the five hunks of the hook against `origin/main`, three are `pinned` and two, both of the module docstring, `inert`. The same command at the first fix, `6a4659f7`, exited 0 too |
| both halves of atlas's suite | the whole change, with the review's corrections | `pyforge-atlas-test` and `pyforge-atlas-live-test` in `-e pyforge-atlas` | exit 0 each: `3074 passed, 19 skipped`, `59 passed, 5 skipped`; `389 passed`, `166 passed`, `103 passed`. On the first fix, before the review: exit 0 each, `3072 passed, 19 skipped` and the same other counts |
| steward's trigger-map test, which reads every test file | the new test file | `python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q` | exit 0: `72 passed` |

## Notes

- Measured before any change, by scripts kept outside the repository, with `kedro` 1.9.0, `pluggy` 1.6.0, `kedro-dagster` 0.8.1 and `dagster` 1.13.28. `pluggy._hooks.varnames` on the hook as it stood gives `('catalog',)` as the arguments pluggy passes. Kedro's `parameters` argument on atlas's project has 80 keys, among them `parameters` and `params:ttls`, and no key `ttls` (`kedro/framework/context/context.py:297`, `:307`, `:321`, `:338`).
- The operator's line for the Story said to drop the defaults. That alone would have made the guard raise on every session, on every plane, because the hook would then be handed `parameters` and still find no TTL in it. The Story does both.
- The hook declares three of the six arguments of the hookspec, the three it reads. pluggy passes an implementation any subset.
- `params:ttls` names 36 entries, 16 incremental and 20 of other classes. The first fix kept the hook's old rule and built all 36. The review showed what that rule costs once the hook really runs: an entry the hook could not build was swallowed and left the catalog. The hook now builds the 16 and lets a build error through. `conf/base` is held by the catalog gate, which builds every entry (`src/shared/packages/pyforge-atlas/tests/unit/catalog/test_catalog_resolution.py:72`), so the case needs a mistake outside `conf/base`: an environment's own file, or an environment variable. The review set `PYFORGE_ATLAS_DATA_ROOT` to a root whose protocol has no backend: the hook as it stood before the Story built its catalog, and the build now fails with `DatasetError: Protocol not known` (the review's log; read, not run again). Such a root could be neither read nor written before.
- What the guard and the dataset's setter now stop, which nothing reached before: an environment file that sets one key of `ttls` replaces the whole block, and every catalog build fails, naming the entries the file dropped (`DW-atlas-2-4-2`); a TTL that is not a whole number of seconds, or is negative, fails the build; `null` passes the guard and leaves that dataset with no TTL, with a warning. A run-time override of one TTL merges deep and works. Read from the review's log, not run again here.
- `(conf_catalog or {})` and `(parameters or {})` stay in the body, though neither argument can be absent now, and `logger` stays defined though nothing logs. Removing any of them changes no behaviour, so no test could hold the change, and the row proof fails a hunk no test holds.
- Not done, and why: no node asks an incremental dataset whether its rows are stale, so the TTL a dataset holds changes no fetch. `DW-atlas-2-4` carries it, and names the three lines of the catalog contract that state the intent. For three incremental entries the same value in `params:ttls` does gate a whole refresh by another route: a node hands it to a source dataset as a cadence. The row names the lines. What the fix changes at run time is the TTL each dataset holds and describes, the `ttl_seconds` field of its Dagster IO manager, and what fails a catalog build.
- A weekly workflow runs the pipelines on a fresh runner with stub credentials (`.github/workflows/kedro-viz-publish.yml:37`, `:252`). Its paths do not include `hooks.py`, so the merge does not start it; its next run, by schedule, by hand or by a push to one of its paths, is the first with this hook. The review built all 36 entries with empty credential stubs and saw no build error. Not run here: the workflow itself, which fetches live data.
- Read, not run: a Dagster run launched by the daemon imports atlas's definitions in its own process, which builds the catalog there and fires the hook again. The test reads the IO managers of one process.
- Two knowledge-base pages under `.claude/docs/` describe `after_catalog_created`. Neither says how pluggy picks arguments or how Kedro keys `parameters`. They belong to another change; its session has the two facts.
- The review's first run built a session from a copy of the package that lacked the project's `.telemetry` file, so `kedro-telemetry` logged that it was sending anonymous usage data. The review reports it; whether the send succeeded is not known. Every session the author's own scripts built used the project's own path, whose tracked `.telemetry` file says `consent: false`, and atlas's test runs set `KEDRO_DISABLE_TELEMETRY` and `DO_NOT_TRACK` themselves (`src/shared/packages/pyforge-atlas/tests/conftest.py:74`).

## Review

An independent review by a context that built nothing read the change at `1b6795ea`, ran its tests against copies of the old hook and of each half of the fix, and probed Kedro, pluggy and `kedro-dagster` itself. Verdict: pass with corrections. It found the fix right and complete: pluggy passes the three arguments now and `catalog` alone before, the key and the four citations of `context.py` are right, nothing else calls the hook with arguments, and no other hook implementation of atlas has a defaulted argument. It reproduced the red runs and the counts.

- Should fix, answered: `DW-atlas-2-4` named a 30-day recheck in a node. That function is not on the run path; the recheck that runs is in a dataset (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1339`). The row and this file's frontmatter are corrected.
- Should fix, answered: the same row said no live schedule fetches on a cadence. A weekly workflow runs the pipelines. Corrected, and the note above says what the merge does and does not start.
- Should fix, answered: "nodes read those as cadences" was said of all twenty keys that name no incremental entry. Three pipelines bind `params:ttls`; the Dream entry says so now.
- Should fix, answered by a row: an environment file that sets one key of `ttls` fails every catalog build. `DW-atlas-2-4-2` carries the decision on Kedro's merge strategy, and the hook's docstring states the boundary.
- Should fix, answered by a change of the hook: the branch that swallowed a build error was reached by no test, and a swallowed error left the catalog without the entry. The hook builds the incremental entries only and no longer catches; two tests hold it.
- Should fix, answered: three passages of the hook's module said it matters only at pipeline run time, that it injects at pipeline-build time, and that there are 15 flipped entries. Each is corrected.
- Should fix, answered: the test helper's docstring said the planes test reads the same shape from a real session. `test_kedro_keys_the_ttls_params_ttls` now does.
- Note, answered: the two guard tests match the one entry with no TTL.
- Note, recorded and not changed: three lines of the catalog contract state an intent the code does not meet. `DW-atlas-2-4` names them.
- Note, answered: the Dream entry says "outside the class itself", and lists what now fails a catalog build.
- Note, answered: the timings are marked as of this machine.

A second pass by the same context read the change at `9e50cba0`. Verdict: pass with corrections, of records only. It found the second change of the hook right and each of its parts held by a test: it put each code hunk back alone, and tried four changes of its own (no skip, a skip by `ttls`, the swallow back, the guard after the loop), and each failed a test. It confirmed 96 of 227 entries built, and that no entry is lost by reading the raw type: no subclass, no factory pattern, and all sixteen entries spell the full type.

- Should fix, answered: the summary of `DW-atlas-2-4-2` said the guard fails every build and that nodes fall back to defaults, which cannot both happen. The review ran three kinds of file; the row now says which does which. Its id is kept and its fingerprint moved.
- Should fix, answered: the team-memory record said tests found the fault. Story 6.3's review and a script on a real session did. The record says so now and holds one rule; the second rule, removing a branch to prove its test, is a record of its own.
- Note, answered: three tests go through Kedro's hook manager, not two; a remote data root fails the build too; `DW-atlas-2-4` named one gate where there are several, and for three incremental entries the value in `params:ttls` gates a refresh as a cadence; the workflow's next run need not be a scheduled one; the timing row says its two figures come from one run.
- Note, kept: `logger` and its import stay though nothing logs, and the `isinstance` check stays though the guard makes it redundant for atlas's own entries. Removing either changes no behaviour, and the row proof fails a hunk no test holds. The comment and the message that name kedro 1.5.0 are older text and are left.
