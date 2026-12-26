---
id: 5
type: story
title: "A run that keeps no data works in a private lake behind its door"
parent: epic-pyforge-pipeline-workbench-run-a-pipeline-that-keeps-no-data
covers: [PPLWKB-CAP-31, E31-R02]
invariants: [INV-4, INV-5, INV-14, INV-29]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md]
after: [2, 3]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A run that keeps no data works in a private lake behind its door

## Description

The run of such a pipeline reads its sources and saves what it makes into a lake of its own, which only the store opens and which lives as long as its session. The pipeline needs no change.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the private lake pass, on a real Podman and a real PostgreSQL. For a run of a pipeline that keeps no data the gateway makes one folder with Parquet files and a DuckDB file that lists them, and only the gateway opens it (E31-R02); code in the run, and a shell as each other account, fail to open it, and every sample that reads the host runs on the virtual machine, marked disposable, and never on the workstation; the run saves its rows and its kept files through its door, with no changed line in its nodes or catalog, and its lock names no DuckDB; every door of the session belongs to one worker of the gateway, and saves at the same moment wait and do not fail; after the run, a search of the store's tables and file area in PostgreSQL and on disk for a marked value of the data finds nothing outside the session folder; where the owner put the folder in memory, it counts inside the run budget; swap and core dumps are off for the containers of the session, and a backup taken while a session is open holds nothing of the session folder (`pyforge-pipeline-workbench:AD-39`); the release's lock holds the DuckDB and DuckLake versions that the trial's record names, its package list names each extension file, the automatic download of extensions is off, and on a network that blocks every unlisted host a run saves into its lake with no call for an extension (INV-17); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-run-a-pipeline-that-keeps-no-data/epic-pyforge-pipeline-workbench-run-a-pipeline-that-keeps-no-data.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E31: Run a pipeline that keeps no data, Capability and Delivers
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-29
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-67`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-39`
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings, ruling 17

## Notes

- Unknown: the result of the spike says whether the lake can be built as `pyforge-pipeline-workbench:AD-67` has it; the architect says whether a dataset of a session has a ledger row while the session is open, since `pyforge-pipeline-workbench:AD-41` names that row as `removed`; steward says who adds DuckLake and its extension files to the library catalog, which lists neither
