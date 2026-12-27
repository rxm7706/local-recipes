---
id: 5
type: story
title: "A prune takes a version's Parquet files off the disk"
parent: epic-pyforge-pipeline-workbench-keep-large-datasets-in-ducklake
covers: [PPLWKB-CAP-33, E15-L04]
invariants: [INV-15]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md]
after: [2]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product
---

# A prune takes a version's Parquet files off the disk

## Description

WHEN retention prunes a version kept in DuckLake, its files leave the disk, which DuckLake alone would keep until its snapshots expire, and its ledger row stays.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a prune by count, by age and of one named version of a dataset kept in DuckLake pass; a listing of the files before and after shows that the pruned version's Parquet files are gone from disk, with the lake's snapshots expired; every other version of the dataset still loads with its digest; the ledger row stays, marked as pruned, and the run that wrote the version still opens and shows it as pruned (INV-15); a version that a waiting or live run has fixed is removed by no prune; a prune and a save to one table never write at once; each prune leaves an audit event; where the registry names a flag for a prune, that call answers `capability_off` while the flag is off; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-keep-large-datasets-in-ducklake/epic-pyforge-pipeline-workbench-keep-large-datasets-in-ducklake.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E15: Keep large datasets in DuckLake, line 4
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E19: Keep the files a run reads and writes, lines 8 and 12
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-15
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-34`, `pyforge-pipeline-workbench:AD-66`
