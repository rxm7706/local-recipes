---
id: 2
type: spike
title: "Can DuckLake write, read and prune one dataset of the reference project?"
parent: epic-pyforge-pipeline-workbench-run-a-pipeline-that-keeps-no-data
covers: [DJKDRO-CAP-31, E31-R01]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, docs/reference/library-llms-full.md]
after: [1]
refined: false
hitl: true
risk: medium
---

# Can DuckLake write, read and prune one dataset of the reference project?

## Description

A small trial writes, reads and prunes one dataset of the reference project in DuckLake, before any session's lake is built on it. It yields a record and no product code.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. It adds no test: the record is the measurement, and a row that fails is an answer and no failing test. A record in `trials/` of the unit's folder `pyforge-pipeline-workbench/` says, for one dataset of the reference project, whether it was written, read and pruned (E31-R01), once with the catalog of the lake in PostgreSQL, as `pyforge-pipeline-workbench:AD-66` has it, and once with the catalog in a DuckDB file, as `pyforge-pipeline-workbench:AD-67` has it, with the data in Parquet in both, and whether it read back with the same values, column names and types; on which DuckDB and DuckLake versions; how long opening a lake with 1,000 versions took, set against 1 second (proposed); whether a prune left a file, from a listing of the files after it; whether saves at the same moment failed or only waited; and, where one of the three fails, that the shape which `pyforge-pipeline-workbench:AD-66` gives falls, with what the architect puts in its place, and the spine is changed to match before a Story that rests on it starts. No extension is downloaded while it runs (`pyforge-pipeline-workbench:AD-66`). The record names no person and no machine

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-run-a-pipeline-that-keeps-no-data/epic-pyforge-pipeline-workbench-run-a-pipeline-that-keeps-no-data.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E31: Run a pipeline that keeps no data, Needs
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E15: Keep large datasets in DuckLake, Known before the start
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-66`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-67`

## Notes

- Unknown: the keeper of the reference project says which DuckDB the project keeps beside its Ibis (PRD, decision DuckDB and Ibis); the architect says which DuckDB and DuckLake versions the trial uses, since the spine read them on 2026-12-24; steward says who adds DuckLake and its extension files to the library catalog, which lists neither, and where the trial gets them with no download
- The PRD names this spike as `E15`'s, and release Grow, which holds `E15`, comes after this release. It stands here so that this release can wait on it. The epic of `E15` cuts no spike of its own: Story 204.2 waits on this one.
