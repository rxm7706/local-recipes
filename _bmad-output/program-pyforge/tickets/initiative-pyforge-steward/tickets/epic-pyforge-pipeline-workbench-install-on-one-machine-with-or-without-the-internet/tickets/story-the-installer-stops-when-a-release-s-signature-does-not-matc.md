---
id: 2
type: story
title: "The installer stops when a release's signature does not match its files"
parent: epic-pyforge-pipeline-workbench-install-on-one-machine-with-or-without-the-internet
covers: [DJKDRO-CAP-23, DJKDRO-CAP-10, E06-L06, E06-L11]
invariants: [INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [1]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# The installer stops when a release's signature does not match its files

## Description

A person checks the signature before unpacking, and the installer checks it again. A changed file or another key stops the install before anything is changed.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a changed byte, of another key and of an upgrade with a bad archive pass (this Story's part of `P1-028`); with one byte of the archive changed, the installer stops with the reason and one next act, and a snapshot of the machine before and after is the same (E06-L06, INV-30); an archive that is signed with another key is refused by the check that a person makes before unpacking, whose command is recorded for the install guide, and by the installer (E06-L11); on an upgrade the installed release checks the new archive with the key that it kept from the first install, and stops when the signature does not match (`pyforge-pipeline-workbench:AD-54`); every sample of this Story that runs the installer runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-install-on-one-machine-with-or-without-the-internet/epic-pyforge-pipeline-workbench-install-on-one-machine-with-or-without-the-internet.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E06: Install on one machine, with or without the internet, lines 6 and 11
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-30
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-54`, `pyforge-pipeline-workbench:AD-55`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Exit Criteria, gate QG-012, and Test Coverage Plan, P1-028
