---
id: 7
type: story
title: "The release carries DuckLake and its extensions, and fetches nothing while it runs"
parent: epic-pyforge-pipeline-workbench-keep-large-datasets-in-ducklake
covers: [PPLWKB-CAP-33]
invariants: [INV-17, INV-26, INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md]
after: [2, 5]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product
---

# The release carries DuckLake and its extensions, and fetches nothing while it runs

## Description

The service's release holds DuckDB, DuckLake and their extension files, so that a dataset in DuckLake works on a machine with no internet and no call goes out to fetch a part of the engine.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a save, a load and a prune with the network blocked and of a release whose extension file is missing pass; on a network that blocks and logs every host that no administrator listed, a save, a load and a prune of a dataset in DuckLake succeed, and the log shows no call for an extension (INV-17); the automatic download of extensions is off; with an extension file missing, each act that needs the part is refused with the reason and one next act, and nothing takes the part's place (INV-26, INV-30); the release's lock holds DuckDB and DuckLake in the versions that `pyforge-pipeline-workbench:AD-66` names, read again when the release is revisited, and no Ibis, and its package list names each extension file; a project's own environment needs no DuckDB for a dataset that the store keeps; the test on the blocked network runs on the virtual machine alone, marked disposable, and never on the workstation; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-keep-large-datasets-in-ducklake/epic-pyforge-pipeline-workbench-keep-large-datasets-in-ducklake.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E06: Install on one machine, with or without the internet, line 10
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-17
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-54`, `pyforge-pipeline-workbench:AD-66`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Stack, *What this design needs and the library catalog lacks*

## Notes

- Unknown: steward says who adds DuckLake and its extension files to the library catalog, which lists neither
