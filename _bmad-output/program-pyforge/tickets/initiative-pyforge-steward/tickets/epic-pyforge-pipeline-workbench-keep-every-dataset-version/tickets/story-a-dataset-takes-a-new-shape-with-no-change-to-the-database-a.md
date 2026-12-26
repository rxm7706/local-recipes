---
id: 5
type: story
title: "A dataset takes a new shape with no change to the database, and a broken save leaves no row"
parent: epic-pyforge-pipeline-workbench-keep-every-dataset-version
covers: [DJKDRO-CAP-18, E04-L01, E04-L02]
invariants: [INV-13]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [4]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product
---

# A dataset takes a new shape with no change to the database, and a broken save leaves no row

## Description

A dataset whose columns changed is saved as it is, and the database keeps its schema. The rows of one save go in as one transaction, so a save that breaks leaves nothing of itself.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of two shapes of one dataset and of a save broken halfway pass (this Story's part of `P0-021`); two versions of one dataset with different columns are saved and loaded, and the database schema is the same before and after (E04-L01); the rows of one save are written in one transaction, in chunks of 50,000 rows by default (E04-L02); a save broken halfway, once by the connection cut and once by the gateway killed, leaves no row of it; a save that is sent again changes nothing (`pyforge-pipeline-workbench:AD-31`); where the registry names a flag for keeping rows in PostgreSQL, that call answers `capability_off` while the flag is off; every sample of this Story that fills a disk, floods, forks, kills, reads the host or reaches outside runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included, until the operator says otherwise (the Notes of Epic 174); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-keep-every-dataset-version/epic-pyforge-pipeline-workbench-keep-every-dataset-version.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E04: Keep every dataset version, lines 1 and 2
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section What the storage specification becomes, requirements 1 and 2
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Invariants and decisions, `pyforge-pipeline-workbench:AD-30` and `pyforge-pipeline-workbench:AD-31`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, `P0-021`
