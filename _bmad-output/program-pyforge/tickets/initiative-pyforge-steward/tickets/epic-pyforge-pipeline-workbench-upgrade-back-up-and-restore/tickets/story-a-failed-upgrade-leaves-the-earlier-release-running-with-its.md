---
id: 2
type: story
title: "A failed upgrade leaves the earlier release running with its data"
parent: epic-pyforge-pipeline-workbench-upgrade-back-up-and-restore
covers: [PPLWKB-CAP-17, PPLWKB-CAP-10, E21-L01, E22-L01.2]
invariants: [INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [1]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A failed upgrade leaves the earlier release running with its data

## Description

An upgrade backs up first, puts the new release beside the old one and changes the database only by adding. Where it breaks, the earlier release starts again with its data.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of an upgrade broken at each point of failure and of one with no root pass (this Story's part of `P0-007` and gate `QG-010`); the installer pauses new claims, backs up the database, the kept files and the keys before it changes anything, puts the new release beside the old one, migrates and starts (E21-L01); the upgrade is broken at each of its points in turn, and each time the earlier release starts with its data; the migrations of a release only add, and the release before can be started again; an upgrade from the last release of Run that changes neither a unit nor an account needs no root access (E22-L01.2), and one that changes either needs the root step; a second installer run leaves the data; every sample of this Story that breaks or stops a part of the service runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included, until the operator says otherwise (the Notes of Epic 174); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-upgrade-back-up-and-restore/epic-pyforge-pipeline-workbench-upgrade-back-up-and-restore.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E21: Upgrade, back up and restore, line 1
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-55`
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E21: Upgrade, back up and restore, Done when
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Exit Criteria, `QG-010`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, row P0-007
