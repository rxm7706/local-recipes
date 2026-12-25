---
id: 4
type: story
title: "the TTL hook takes the call Kedro makes, and each incremental dataset gets its TTL"
parent: epic-wave-a-nebi-scaffold-catalog
covers: [ATLAS-REQ-3]
after: []
refined: false
hitl: false
risk: low
flag-exempt: no-new-user-surface   # the hook takes the call as Kedro makes it and reads the key Kedro passes; no command, option or setting is added
---

# the TTL hook takes the call Kedro makes, and each incremental dataset gets its TTL

## Description

`ProjectHooks.after_catalog_created` declares the three arguments it reads, none with a default, so pluggy passes them, and it reads the TTLs from `params:ttls`, the key Kedro passes them under. Each `IncrementalParquetDataset` then holds the TTL `conf/base/parameters.yml` gives it on every plane, and the guard for an incremental entry with no TTL runs. A test makes the call through Kedro's own hook manager, and tests read the TTLs from a real session of atlas's project, from a session run, from the MCP face's catalog and from the Dagster IO managers.

## Requirements

Verify: the test of Kedro's own call and the tests of the four catalogs fail on the code as it stood, with no TTL on any of the 16 incremental entries, and pass with the fix; with the defaults dropped and the old key kept, the test of Kedro's own call fails on the guard's `ValueError`; the hook's unit tests pass the shape Kedro passes; both halves of atlas's suite pass in `-e pyforge-atlas`; `DW-atlas-6-3-2` carries a `fixed` line that cites the fix by path and line and names its tests, and `pyforge steward preflight prove-row DW-atlas-6-3-2 --station atlas --per-hunk` exits 0; a new deferral row carries that no node asks an incremental dataset for its staleness verdict.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wave-a-nebi-scaffold-catalog/epic-wave-a-nebi-scaffold-catalog.md
