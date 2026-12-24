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
