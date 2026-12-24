---
id: 3
type: story
title: "the observability hook takes the call kedro-dagster's after-op makes"
parent: epic-wave-e-a2a-integration-lineage-observability
covers: [ATLAS-REQ-12]
after: []
refined: false
hitl: false
risk: low
flag-exempt: no-new-user-surface   # the hook takes the call as kedro-dagster makes it, and the comments and docstrings that said otherwise are corrected; no command, option or setting is added
---

# the observability hook takes the call kedro-dagster's after-op makes

## Description

`AtlasObservabilityHooks.after_pipeline_run` declares no argument, so it takes Kedro's call and the call `kedro-dagster`'s after-op makes, which omits `run_result`. A test runs `kedro-dagster`'s own before-op and after-op in one process against atlas's hooks. A second test holds that no job atlas defines runs a hook op, and the records that said otherwise are corrected.

## Requirements

Verify: the test of the two hook ops fails on the code as it stood, with `HookCallError` on `run_result`, and passes with the fix; it holds the pipeline span closed; the test of atlas's jobs passes while no job holds a hook op; `tests/unit/test_admission.py` holds admission's release on both call shapes; both halves of atlas's suite pass in `-e pyforge-atlas`; `DW-AD23-2` carries a line dated 2026-12-24 that cites the fix by path and line, and a new deferral row carries the hook ops atlas's jobs leave out.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wave-e-a2a-integration-lineage-observability/epic-wave-e-a2a-integration-lineage-observability.md
