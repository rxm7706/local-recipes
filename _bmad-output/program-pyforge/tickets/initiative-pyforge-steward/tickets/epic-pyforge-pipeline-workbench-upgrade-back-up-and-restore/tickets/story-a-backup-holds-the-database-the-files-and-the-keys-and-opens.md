---
id: 1
type: story
title: "A backup holds the database, the files and the keys, and opens with one key"
parent: epic-pyforge-pipeline-workbench-upgrade-back-up-and-restore
covers: [DJKDRO-CAP-17, E21-L08, E22-L01.2]
invariants: [INV-11]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: ['182.2', '175.9', '178.1']
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A backup holds the database, the files and the keys, and opens with one key

## Description

An administrator starts a backup with no root access, and it holds what a restore needs. Nothing in it can be read without the recovery key, whose private half the installer shows once.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of what a backup holds, of opening it without the key and of a start without root pass (this Story's part of `P0-007` and `P0-011`); a backup holds a dump of the database, the kept files, the code archives and the keys, is signed, and is encrypted to the recovery key; the installer shows the private half once and keeps none of it; without that key nothing in the backup can be read (E21-L08); each service account writes its own keys already encrypted, so the account that makes the backup sees none in clear; a member of the group of administrators starts it with no root access, and the walk of the accounts stays green (E22-L01.2); environment images are left out unless an administrator asks for them; every sample of this Story that reads the keys or files of the host runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included, until the operator says otherwise (the Notes of Epic 174); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-upgrade-back-up-and-restore/epic-pyforge-pipeline-workbench-upgrade-back-up-and-restore.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E21: Upgrade, back up and restore, line 8
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E22: Bring the service up and sign in, line 1
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-55`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-59`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, rows P0-007, P0-011
