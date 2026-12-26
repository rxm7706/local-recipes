---
id: 3
type: story
title: "Only the store writes a lake, and only the ledger says which version a run used"
parent: epic-pyforge-pipeline-workbench-keep-large-datasets-in-ducklake
covers: [DJKDRO-CAP-33, E15-L01, E15-L02]
invariants: [INV-4, INV-13]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md]
after: [2]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product
---

# Only the store writes a lake, and only the ledger says which version a run used

## Description

Which version a run wrote or read is read from the ledger alone, whatever snapshots DuckLake keeps, and no run, person or tool holds a way into a lake.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a snapshot without a ledger row and of a run that looks for a login to the catalog pass; a snapshot of a lake that has no ledger row shows on no page, and no load returns it, by latest, by tags or by name; which version a run wrote or read is taken from the ledger alone, also after the lake's snapshots have expired; a run's container and its environment hold no login, file path or key of a lake's catalog or of its Parquet files, and a sample project that looks for one finds none and cannot reach the catalog (INV-4); no process of the service but the store's opens a lake, and no job of a project does; the sample that looks through its container runs on the virtual machine alone, marked disposable, and never on the workstation; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-keep-large-datasets-in-ducklake/epic-pyforge-pipeline-workbench-keep-large-datasets-in-ducklake.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E15: Keep large datasets in DuckLake, lines 1 and 2
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-30`, `pyforge-pipeline-workbench:AD-35`, `pyforge-pipeline-workbench:AD-66`
- research — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/research/t9-storage-backends.md, on DuckLake's snapshots and its access guide
