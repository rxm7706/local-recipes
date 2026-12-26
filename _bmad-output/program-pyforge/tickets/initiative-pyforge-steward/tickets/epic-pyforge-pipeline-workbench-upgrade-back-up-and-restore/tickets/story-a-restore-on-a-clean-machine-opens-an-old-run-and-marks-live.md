---
id: 4
type: story
title: "A restore on a clean machine opens an old run and marks live runs as lost"
parent: epic-pyforge-pipeline-workbench-upgrade-back-up-and-restore
covers: [PPLWKB-CAP-17, PPLWKB-CAP-10, E21-L03]
invariants: [INV-6, INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [1, '176.10']
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A restore on a clean machine opens an old run and marks live runs as lost

## Description

An administrator restores a backup on a clean machine with the recovery key, and an old run opens. A run that was live when the backup was made reads as lost.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a restore, of a live run in the backup and of a backup signed by somebody else pass (this Story's part of `P0-007`); a backup is made while a run goes on and is restored on a clean machine as part of the root step, with the private half of the recovery key and the public half of the signing key; an old run opens with its log and its kept versions; a backup that an upgrade took before it changed anything restores the earlier release (E21-L01); the run that was live reads lost, with when it was last seen and when it was declared lost (E21-L03); a backup with another signature is refused with the reason and one next act (INV-30), and so is one that the key given does not open; every sample of this Story that restores a machine or kills a run runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included, until the operator says otherwise (the Notes of Epic 174); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-upgrade-back-up-and-restore/epic-pyforge-pipeline-workbench-upgrade-back-up-and-restore.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E21: Upgrade, back up and restore, line 3
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-55`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-17`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Exit Criteria, `QG-010`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, row P0-007
