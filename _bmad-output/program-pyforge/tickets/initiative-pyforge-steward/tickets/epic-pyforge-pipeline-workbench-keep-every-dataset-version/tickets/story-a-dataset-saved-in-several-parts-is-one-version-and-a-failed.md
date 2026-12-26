---
id: 6
type: story
title: "A dataset saved in several parts is one version, and a failed node leaves none of it"
parent: epic-pyforge-pipeline-workbench-keep-every-dataset-version
covers: [DJKDRO-CAP-18, E04-L03, E04-L14]
invariants: [INV-13]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [5]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product
---

# A dataset saved in several parts is one version, and a failed node leaves none of it

## Description

A generator node that saves a dataset part by part makes one version for the run. A node that fails after some of its saves leaves no version at all.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a dataset saved in parts and of a node that fails at a later part pass (this Story's part of `P0-021`); a generator node that saves ten parts makes one ledger row, whose rows are the ten parts in order (E04-L14); a generator node that fails at its third part leaves no version of that dataset, and the run record names what was dropped (E04-L03); a run that ends any other way than well keeps only the versions of nodes that were heard as done (`pyforge-pipeline-workbench:AD-20`, `pyforge-pipeline-workbench:AD-31`); a project that turns Kedro's own log messages off keeps every version of a run that succeeds; only the run itself reads a pending version; every sample of this Story that fills a disk, floods, forks, kills, reads the host or reaches outside runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included, until the operator says otherwise (the Notes of Epic 174); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-keep-every-dataset-version/epic-pyforge-pipeline-workbench-keep-every-dataset-version.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E04: Keep every dataset version, lines 3 and 14
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Invariants and decisions, `pyforge-pipeline-workbench:AD-20` and `pyforge-pipeline-workbench:AD-31`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, `P0-021`
