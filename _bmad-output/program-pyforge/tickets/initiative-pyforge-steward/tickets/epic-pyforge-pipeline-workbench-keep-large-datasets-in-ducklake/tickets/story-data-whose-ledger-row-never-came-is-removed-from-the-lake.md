---
id: 4
type: story
title: "Data whose ledger row never came is removed from the lake"
parent: epic-pyforge-pipeline-workbench-keep-large-datasets-in-ducklake
covers: [DJKDRO-CAP-33, E15-L03]
invariants: [INV-13]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md]
after: [2]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product
---

# Data whose ledger row never came is removed from the lake

## Description

IF the store stops after it has written a version's data and before it has written the ledger row, it removes that data.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a store stopped between the data and its ledger row pass; the store is stopped after the lake has taken the data and before the ledger row is written; once it runs again no page and no load shows the data, the rows leave the lake, and a listing of the files on disk shows that its Parquet files are gone; a save that is sent again after such a stop ends with one ledger row and the data once; the removal takes nothing that a ledger row names and nothing that a save still in progress holds; the sample that stops the store runs on the virtual machine alone, marked disposable, and never on the workstation; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-keep-large-datasets-in-ducklake/epic-pyforge-pipeline-workbench-keep-large-datasets-in-ducklake.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E15: Keep large datasets in DuckLake, line 3
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-13
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-31`, `pyforge-pipeline-workbench:AD-35`, `pyforge-pipeline-workbench:AD-66`
