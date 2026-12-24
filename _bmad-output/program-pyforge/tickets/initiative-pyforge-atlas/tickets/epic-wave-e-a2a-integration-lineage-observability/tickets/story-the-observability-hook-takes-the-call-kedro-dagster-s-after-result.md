---
title: "the observability hook takes the call kedro-dagster's after-op makes"
ticket: 3
status: in-progress
interactive: true
review: none
deferred:
  - summary: "No job atlas defines holds `kedro-dagster`'s two pipeline hook ops, so on a Dagster run of an atlas job run admission takes no lock and no pipeline span opens; adding the ops needs a decision on what admission locks for a job that runs part of the pipeline."
    evidence: >-
      2026-12-24. Measured while building atlas Story 6.3, by listing the nodes of each job. The job `kedro-dagster`
      0.8.1 translates from atlas's project, `local____default__`, holds `before_pipeline_run_hook___default__` and
      `after_pipeline_run_hook___default__`. None of the fifteen jobs of `pyforge.atlas.orchestration.definitions.defs`
      holds either, and the translated job is not among them: `build_definitions` makes each Kedro job a selection of
      `node_ops`, which leaves the hook ops out
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/orchestration/definitions.py:815`).
      `test_no_job_atlas_defines_holds_a_pipeline_hook_op` holds it
      (`src/shared/packages/pyforge-atlas/tests/unit/orchestration/test_pipeline_hook_ops.py`). By a reading of
      `kedro_dagster/nodes.py`, the node hooks fire inside each node's op. Not fixed in the Story: `kedro-dagster`
      builds one pair of hook ops for each `jobs:` entry of `conf/base/dagster.yml`, over that entry's pipeline. Atlas
      declares one entry, `__default__`, and `RunAdmissionHooks.before_pipeline_run` locks `pipeline.all_outputs()`
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/admission.py:827`), so a job that selected that pair and
      ran three nodes would lock every output of the DAG, and two cadence jobs could not overlap; the pair also names
      every such run `__default__`. `kedro-dagster`'s sensor for `on_pipeline_error` is not among atlas's four sensors
      either. Severity medium: the single-writer rule of AD-23 and the pipeline span of ATLAS-REQ-12 are absent on the
      Dagster plane, whose live schedules are not brought up yet (`DW-C1-1`). Two records say otherwise and are not
      changed here: the initiative ticket's constraint "One execution plane"
      (`_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md:190`) and the
      spine's rule
      (`_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/architecture-pyforge-atlas-2026-07-17/architecture-pyforge-atlas-2026-07-17.md:228`)
      say that every entry point, a scheduled job and a sensor included, runs identical machinery and that run
      admission is implemented. Two routes, neither tried: an entry of `conf/base/dagster.yml` for each cadence job,
      each over its own filtered pipeline, so that each job gets its own pair of hook ops and locks its own outputs
      (found by the Story's review, which built one such entry on a copy; not tried against the glue's budgets, op
      selections and schedules); or the remedy `DW-AD23-2` gives for its residuals 2 and 4, a run-scoped Dagster
      resource. The operator rules on it.
    location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/orchestration/definitions.py:815
    severity: medium
  - summary: "`ProjectHooks.after_catalog_created` gives `conf_catalog` and `parameters` default values, and pluggy never passes an argument that has a default, so no TTL from `params:ttls` reaches an `IncrementalParquetDataset` on any plane and the hook's guard for a missing TTL never runs."
    evidence: >-
      2026-12-24. Found by the independent review of atlas Story 6.3, which asked which other hook of `settings.HOOKS`
      misses arguments. `pluggy._hooks.varnames` on the method gives `('catalog',)` as the arguments pluggy passes, and
      `conf_catalog`, `conf_creds`, `parameters`, `save_version` and `load_versions` as never passed
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/hooks.py:49`). The body then reads
      `(parameters or {}).get("ttls")` and finds nothing, and its guard reads `conf_catalog or {}` and finds no flipped
      entry. The reviewer's probe of a real `KedroSession` found 16 incremental entries and none with a TTL.
      `src/shared/packages/pyforge-atlas/tests/unit/test_hooks.py` calls the method directly with its arguments, so it
      passes. Not fixed in Story 6.3: it is another hook and another requirement (FR-3, AD-5), and no code under `src/`
      calls the dataset's `stale_mask`, `fresh_mask` or `is_stale`
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/incremental_parquet.py:313`), so what the missing
      TTL changes at run time is not measured. Dropping the defaults makes pluggy pass the arguments and turns the
      guard on for every plane, which needs its own Story and a run of each plane. Severity medium until that is
      measured.
    location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/hooks.py:49
    severity: medium
---

# 6.3 result

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| ATLAS-REQ-12 — the hook takes `kedro-dagster`'s call | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/observability.py:319`, `def after_pipeline_run(self)` | `src/shared/packages/pyforge-atlas/tests/unit/orchestration/test_pipeline_hook_ops.py::test_the_two_hook_ops_run_atlas_hooks_to_the_end`, written first and run on the hook as it stood | red: `1 failed, 1 passed`; the failing step is `after_pipeline_run_hook___default__`, `HookCallError: hook call must provide argument 'run_result'`. With the fix: `2 passed` |
| ATLAS-REQ-12 — the pipeline span is closed | the same line | the same test: the before-op and the after-op `kedro-dagster` builds from atlas's project, each as its own run in one process, with an in-memory exporter on the hook `settings.HOOKS` registers | one finished `pipeline_run` span, its status not `ERROR`, `pyforge.pipeline` equal to `__default__`; admission holds one ticket after the before-op and none after the after-op |
| what atlas's jobs run | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/orchestration/definitions.py:815`, `node_ops` | `test_pipeline_hook_ops.py::test_no_job_atlas_defines_holds_a_pipeline_hook_op`, and a script that lists each job's nodes | the translated job `local____default__` has 94 nodes, two of them hook ops; none of the fifteen jobs of `defs` holds one, and the translated job is not among them. The test passes before and after the fix: it holds a fact, not the fix |
| admission's release on both call shapes | `src/shared/packages/pyforge-atlas/tests/unit/test_admission.py:747`, the test that pinned the raise, rewritten | that test and `tests/unit/observability/test_observability_fixtures.py`, run against a copy of the source with the old hook | red: `18 failed, 4 passed, 9 errors`; the admission test fails on `HookCallError`, the others on `TypeError: after_pipeline_run() missing 4 required positional arguments`. On the tree: `107 passed`, `30 passed` |
| the fourteen positional call sites | thirteen in `tests/unit/observability/test_observability_fixtures.py`, one in `tests/unit/pipelines/derived_artifacts/test_derived_artifacts_e2e.py:257` | the two files | `30 passed`, `2 passed` |
| atlas's meta and orchestration tests | the corrected comments and docstrings of `definitions.py`, `settings.py`, `admission.py`, `observability.py` and `conf/base/dagster.yml` | `tests/meta`, `tests/unit/orchestration` and `tests/unit/test_admission.py`, after the review's corrections | `268 passed` |
| both halves of atlas's suite | the whole change, before the review's corrections (`3b9da5eb`) | `pyforge-atlas-test` and `pyforge-atlas-live-test` in `-e pyforge-atlas` | exit 0 each: `3066 passed, 19 skipped`, `59 passed, 5 skipped`, `389 passed`; `166 passed`, `103 passed` |
| the ledger | `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/deferred-work-ledger.md:1173`, the dated line of `DW-AD23-2`; `:5872`, the row `DW-atlas-6-3`; `:5883`, the row `DW-atlas-6-3-2` | `deferred-work-check` | exit 0 |
| the chain and the docs | the Dream entry of 2026-12-24, Epic 6's memlog, Epic 59's Outcome and Boundaries, atlas's memlog (nine paths named) | `story-status-check`, `ticket-trace-check`, `chain-completeness-check`, `spec-lint-check`, `docs-currency-check`, `llms-full-check`, `spec-surface-check`, `chain_currency_sweep_check.py --project pyforge-atlas`, scribe's `tests/meta`, `lint-types` | exit 0 each; chain-currency reports no finding; `751 passed, 1 skipped`; no path of this change is among spec-surface's findings |

## Notes

- Measured before any change, by scripts kept outside the repository: `kedro-dagster` 0.8.1's after-op, taken from the job it translates from atlas's project and run alone or after the before-op, fails with `HookCallError` on `run_result`. The closure of Epic 59 had said so from a reading only.
- Read, not run: that the node hooks fire inside each node's op (`kedro_dagster/nodes.py`), and that `kedro-dagster`'s `on_pipeline_error` sensor calls the error's class name, a string (`kedro_dagster/kedro.py:252`). That sensor is not among atlas's four sensors.
- Not done, and the operator's to decide: adding the two hook ops to atlas's jobs. `DW-atlas-6-3` says why it is a decision. Residuals 2, 3 and 4 of `DW-AD23-2` stay open.
- The test of the two ops runs each op as its own run. Selected together they share no edge, since the node ops between them are left out, and Dagster then runs the after-op first.
- Found by the review and not fixed here: `ProjectHooks.after_catalog_created` declares its arguments with defaults, pluggy passes none of them, and so no TTL from `params:ttls` reaches a dataset on any plane (`DW-atlas-6-3-2`). It is another hook and another requirement, and what it changes at run time is not measured.
- The Story carries no flag key. The value `no-new-user-surface` reaches `main` with another change, whose session adds the key.

## Review

An independent review by a context that built nothing read the change at `3b9da5eb` and ran its tests against a copy of the old hook. Verdict: do not merge yet. It found the fix and its tests sound: the hook is called with Kedro's call and with `kedro-dagster`'s, nothing else calls it with arguments, the first new test is red on the old hook and the second fails when a job takes the hook ops, and no assertion was lost in the fourteen call sites. It built the definitions itself and confirmed fifteen jobs with no hook op, a translated job of 94 nodes with two, and four sensors.

- Blocking, answered: four passages in files the Story had edited still said the Dagster plane inherits admission or runs nodes through `KedroSession.run` (`orchestration/definitions.py`, twice; `admission.py`, twice; `observability.py`). Each is corrected.
- Should fix, answered: "`kedro-dagster` builds each hook op once, for the whole `__default__` pipeline" said more than the evidence held. It builds one pair for each `jobs:` entry of `conf/base/dagster.yml`, and atlas declares one. Seven places are corrected or, for a memlog, corrected by a later line; `DW-atlas-6-3` names an entry for each cadence job as one route.
- Should fix, answered: the initiative ticket's constraint and the spine's rule still say every entry point runs identical machinery. `DW-atlas-6-3` names both lines. They are not changed here.
- Note, answered: the test of the two ops holds admission's ticket taken and released.
- Note, answered: two of atlas's fifteen jobs are asset jobs; the comments say "each Kedro job".
- Note, recorded: the TTL hook, `DW-atlas-6-3-2`.
