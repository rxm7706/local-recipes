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
      builds each hook op once, for the whole `__default__` pipeline, and `RunAdmissionHooks.before_pipeline_run`
      locks `pipeline.all_outputs()` (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/admission.py:823`), so a job
      that runs three nodes would lock every output of the DAG and two cadence jobs could not overlap; the op also
      names every such run `__default__`. `kedro-dagster`'s sensor for `on_pipeline_error` is not among atlas's four
      sensors either. Severity medium: the single-writer rule of AD-23 and the pipeline span of ATLAS-REQ-12 are absent
      on the Dagster plane, whose live schedules are not brought up yet (`DW-C1-1`). The remedy `DW-AD23-2` gives for
      its residuals 2 and 4, a run-scoped Dagster resource, could carry both. The operator rules on it.
    location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/orchestration/definitions.py:815
    severity: medium
---

# 6.3 result

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| ATLAS-REQ-12 — the hook takes `kedro-dagster`'s call | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/observability.py:317`, `def after_pipeline_run(self)` | `src/shared/packages/pyforge-atlas/tests/unit/orchestration/test_pipeline_hook_ops.py::test_the_two_hook_ops_run_atlas_hooks_to_the_end`, written first and run on the hook as it stood | red: `1 failed, 1 passed`; the failing step is `after_pipeline_run_hook___default__`, `HookCallError: hook call must provide argument 'run_result'`. With the fix: `2 passed` |
| ATLAS-REQ-12 — the pipeline span is closed | the same line | the same test: the before-op and the after-op `kedro-dagster` builds from atlas's project, each as its own run in one process, with an in-memory exporter on the hook `settings.HOOKS` registers | one finished `pipeline_run` span, its status not `ERROR`, `pyforge.pipeline` equal to `__default__` |
| what atlas's jobs run | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/orchestration/definitions.py:815`, `node_ops` | `test_pipeline_hook_ops.py::test_no_job_atlas_defines_holds_a_pipeline_hook_op`, and a script that lists each job's nodes | the translated job `local____default__` has 94 nodes, two of them hook ops; none of the fifteen jobs of `defs` holds one, and the translated job is not among them. The test passes before and after the fix: it holds a fact, not the fix |
| admission's release on both call shapes | `src/shared/packages/pyforge-atlas/tests/unit/test_admission.py:747`, the test that pinned the raise, rewritten | that test and `tests/unit/observability/test_observability_fixtures.py`, run against a copy of the source with the old hook | red: `18 failed, 4 passed, 9 errors`; the admission test fails on `HookCallError`, the others on `TypeError: after_pipeline_run() missing 4 required positional arguments`. On the tree: `107 passed`, `30 passed` |
| the fourteen positional call sites | thirteen in `tests/unit/observability/test_observability_fixtures.py`, one in `tests/unit/pipelines/derived_artifacts/test_derived_artifacts_e2e.py:257` | the two files | `30 passed`, `2 passed` |
| atlas's meta and orchestration tests | the four corrected comments and the changed docstring of `admission.py` | `tests/meta`, `tests/unit/test_no_deprecated_kedro_call.py` and `tests/unit/orchestration` | `165 passed` |
| the ledger | `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/deferred-work-ledger.md:1173`, the dated line of `DW-AD23-2`; `:5872`, the row `DW-atlas-6-3` | `deferred-work-check` | exit 0 |
| the chain and the docs | the Dream entry of 2026-12-24, Epic 6's memlog, Epic 59's Outcome and Boundaries, atlas's memlog (nine paths named) | `story-status-check`, `ticket-trace-check`, `chain-completeness-check`, `spec-lint-check`, `docs-currency-check`, `llms-full-check`, `spec-surface-check`, `chain_currency_sweep_check.py --project pyforge-atlas`, scribe's `tests/meta`, `lint-types` | exit 0 each; chain-currency reports no finding; `751 passed, 1 skipped`; no path of this change is among spec-surface's findings |

## Notes

- Measured before any change, by scripts kept outside the repository: `kedro-dagster` 0.8.1's after-op, taken from the job it translates from atlas's project and run alone or after the before-op, fails with `HookCallError` on `run_result`. The closure of Epic 59 had said so from a reading only.
- Read, not run: that the node hooks fire inside each node's op (`kedro_dagster/nodes.py`), and that `kedro-dagster`'s `on_pipeline_error` sensor calls the error's class name, a string (`kedro_dagster/kedro.py:252`). That sensor is not among atlas's four sensors.
- Not done, and the operator's to decide: adding the two hook ops to atlas's jobs. `DW-atlas-6-3` says why it is a decision. Residuals 2, 3 and 4 of `DW-AD23-2` stay open.
- The test of the two ops runs each op as its own run. Selected together they share no edge, since the node ops between them are left out, and Dagster then runs the after-op first.
- The Story carries no flag key. The value `no-new-user-surface` reaches `main` with another change, whose session adds the key.
