---
id: 19
type: story
title: "A project cannot read, overwrite or prune the rows of another"
parent: epic-pyforge-pipeline-workbench-keep-every-dataset-version
covers: [PPLWKB-CAP-18]
invariants: [INV-14]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [11, 15, '178.9']
refined: false
hitl: false
risk: high
flag-exempt: standalone-product
---

# A project cannot read, overwrite or prune the rows of another

## Description

The walls between projects hold for rows as they do for files: a project whose catalog names another project's dataset is refused, and a process outside the run decides.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the refusals on rows pass (this Story's part of `P0-026`); a catalog that writes another project's name into a store dataset is refused a load without a grant, and a save and a prune with or without one (INV-14); a load that names, by its id, a version of another project's dataset is refused without a grant in the same way; the gateway decides, from the door that asks, and nothing that the run sends can change who it is (`pyforge-pipeline-workbench:AD-30`); the same cases on files, which 178.9 built, stay green; every sample of this Story that fills a disk, floods, forks, kills, reads the host or reaches outside runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included, until the operator says otherwise (the Notes of Epic 174); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-keep-every-dataset-version/epic-pyforge-pipeline-workbench-keep-every-dataset-version.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-14
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Invariants and decisions, `pyforge-pipeline-workbench:AD-30`, `pyforge-pipeline-workbench:AD-44` and `pyforge-pipeline-workbench:AD-61`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, `P0-026`

## Notes

- The read that a grant allows is 188.10, *An owner lets another project read a dataset, and nothing more*.
- Stories of other epics that this one names: 178.9, *A project cannot read, overwrite or prune what belongs to another*.
