---
id: 2
type: story
title: "A store dataset's rows reach PostgreSQL through the door, as the store trial needs them"
parent: epic-pyforge-pipeline-workbench-keep-every-dataset-version
covers: [DJKDRO-CAP-18, REPEAT-R01]
invariants: [INV-4, INV-13]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [1, '174.11', '174.18', '174.21', '178.1']
refined: false
hitl: false
risk: high
flag-exempt: standalone-product
---

# A store dataset's rows reach PostgreSQL through the door, as the store trial needs them

## Description

The first form of the path that keeps rows: a node saves a dataset of the product's own class, the rows cross the run's door and stand in PostgreSQL as one version, and a later node loads them. It goes only as far as the store trial needs; the Stories after the trial meet the numbered lines.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a save and a load through the door pass (this Story's part of `P0-006`); a sample node saves a mixed-type table through the product's dataset class, and a later node of the run loads it; the class ships in the client package, which takes Kedro and pandas from the project and needs nothing else beyond the standard library (`pyforge-pipeline-workbench:AD-28`); the run sends its rows to its door and holds no database login (INV-4, `pyforge-pipeline-workbench:AD-30`); the gateway supplies version id and row number, counts the rows and writes them with `COPY`; a version is pending until its node is done or the run succeeds, and held from then on (`pyforge-pipeline-workbench:AD-31`); the row table holds one JSON array for each row, and the ledger row holds the column names and types (`pyforge-pipeline-workbench:AD-33`), behind the five calls of a storage backend (`pyforge-pipeline-workbench:AD-35`); the sample runs from an ordinary node and from a generator node under Kedro's sequential, thread and parallel runners; every sample of this Story that fills a disk, floods, forks, kills, reads the host or reaches outside runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included, until the operator says otherwise (the Notes of Epic 174); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-keep-every-dataset-version/epic-pyforge-pipeline-workbench-keep-every-dataset-version.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E04: Keep every dataset version, Delivers
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Invariants and decisions, `pyforge-pipeline-workbench:AD-28`, `pyforge-pipeline-workbench:AD-30`, `pyforge-pipeline-workbench:AD-31`, `pyforge-pipeline-workbench:AD-33` and `pyforge-pipeline-workbench:AD-35`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section What must be proved first, *The store trial*
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Dependencies & Test Blockers, *The trials: pass line, fail line, what falls*, *Store trial*

## Notes

- Unknown: the architect says which of the two private places of `pyforge-pipeline-workbench:AD-20` the client listens to, or whether release Watch has already chosen one for `E02`
- It is the thin path of the store trial, as release Run had one for its trials. It claims no numbered line.
- Stories of other epics that this one names: 174.11, *A job speaks to the service through one door, under checked names*; 174.18, *An unchanged Kedro pipeline runs in its container and says when it has ended*; 174.21, *What a run writes is sent, and kept or dropped by its class*; 178.1, *A run leaves one version of each dataset it finished, and none of the rest*.
