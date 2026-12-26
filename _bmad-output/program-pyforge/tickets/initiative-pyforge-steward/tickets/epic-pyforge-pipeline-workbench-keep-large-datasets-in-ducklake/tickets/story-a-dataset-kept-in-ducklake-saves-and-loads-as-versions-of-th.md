---
id: 2
type: story
title: "A dataset kept in DuckLake saves and loads as versions of the same ledger"
parent: epic-pyforge-pipeline-workbench-keep-large-datasets-in-ducklake
covers: [DJKDRO-CAP-33, DJKDRO-CAP-10]
invariants: [INV-13, INV-14, INV-25, INV-26, INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/research/t9-storage-backends.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: [1, '201.2']
refined: false
hitl: false
risk: high
flag-exempt: standalone-product
---

# A dataset kept in DuckLake saves and loads as versions of the same ledger

## Description

A dataset whose owner keeps it in DuckLake saves and loads through the same door as one kept in PostgreSQL: the rows stand in Parquet files, the catalog in PostgreSQL, DuckDB reads and writes them, and the ledger, the grants and the load options stay as they are.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the `backend` protocol's suite against the DuckLake part, of the checks of `E04` for loading, tags, latest, grants and digests on both backends, and of another project that is refused pass; an owner chooses DuckLake for a dataset that has no version yet, by an operation of the service; the project changes no catalog entry for it and no node, and its run saves through its door; the rows stand in Parquet files and the lake's catalog in PostgreSQL, each project has a lake of its own, and the run adds one ledger row for the version (INV-13); each load that `E04` line 9 names returns the same values, row order, column names, column order, types and missing values from either backend, and tags and latest pick the same version; a project that holds no grant is refused to read, overwrite and prune the dataset, against this backend (INV-14); one table saved whole and in ten parts has one digest in both backends (`E04` line 16); two saves to one table never write at once, and the second one waits and ends well; the run record names the part and says that its save is not one transaction (INV-25, `pyforge-pipeline-workbench:AD-35`); where the registry names a flag for a save or a load in DuckLake, that call answers `capability_off` while the flag is off, and no run keeps the dataset in another backend in its place (INV-26); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-keep-large-datasets-in-ducklake/epic-pyforge-pipeline-workbench-keep-large-datasets-in-ducklake.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E15: Keep large datasets in DuckLake, *Delivers* and *Done when*
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E04: Keep every dataset version, lines 9, 15 and 16
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-13, INV-14, INV-25 and INV-26
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-7`, `pyforge-pipeline-workbench:AD-30`, `pyforge-pipeline-workbench:AD-31`, `pyforge-pipeline-workbench:AD-33`, `pyforge-pipeline-workbench:AD-35`, `pyforge-pipeline-workbench:AD-66`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Optional Parts, the slot *Where rows live*

## Notes

- Unknown: the architect says whether the two sizes of `E04` line 15 hold for a dataset kept in DuckLake and what the refusal of a large save then names as its next act; the architect says what a backup of `E21` holds of a lake
- A project needs no Kedro integration for DuckLake: it saves through its door as before (`pyforge-pipeline-workbench:AD-66`).
