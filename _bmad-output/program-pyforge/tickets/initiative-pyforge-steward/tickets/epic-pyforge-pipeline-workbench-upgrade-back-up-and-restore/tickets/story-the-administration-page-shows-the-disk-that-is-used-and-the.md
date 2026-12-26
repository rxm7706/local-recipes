---
id: 7
type: story
title: "The administration page shows the disk that is used and the day each disk fills"
parent: epic-pyforge-pipeline-workbench-upgrade-back-up-and-restore
covers: [DJKDRO-CAP-17, DJKDRO-CAP-11, E21-L05]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html]
after: [6]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# The administration page shows the disk that is used and the day each disk fills

## Description

An administrator sees what environments, kept files, rows and logs take, and the day on which each disk will be full at the rate of the last month.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the figures against the machine's own and of the day forecast pass (this Story's part of `P1-009`); the page shows the disk that environments, kept files, rows and logs use, and for each file system the day on which it reaches its floor at the rate of the last 30 days (E21-L05); the figures agree with the machine's own; a disk with no growth says so in words; every sample of this Story that fills a disk runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included, until the operator says otherwise (the Notes of Epic 174); where the registry names a flag for reading the health of the service, that call answers `capability_off` while the flag is off; the scan of each page that this Story ships or changes, in both themes, finds nothing; the keyboard walk ends with every step of the page done (INV-19); each page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes (INV-31); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-upgrade-back-up-and-restore/epic-pyforge-pipeline-workbench-upgrade-back-up-and-restore.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E21: Upgrade, back up and restore, line 5
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-65`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-60`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the state admin
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, row P1-009
