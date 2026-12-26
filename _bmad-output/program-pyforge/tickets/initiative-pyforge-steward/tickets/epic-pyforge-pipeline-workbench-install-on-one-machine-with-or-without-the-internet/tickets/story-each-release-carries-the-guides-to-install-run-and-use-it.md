---
id: 8
type: story
title: "Each release carries the guides to install, run and use it"
parent: epic-pyforge-pipeline-workbench-install-on-one-machine-with-or-without-the-internet
covers: [DJKDRO-CAP-23, E06-L08]
invariants: [INV-12, INV-16]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [2, 5, 7, '191.7']
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# Each release carries the guides to install, run and use it

## Description

Each release publishes three guides, one to install it, one to run it and one to use it, with a plain list of what isolation does not protect against.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests that a release without one of the guides fails to build, and that each command in a guide runs, pass (this Story's part of `P1-028`); the test that runs the commands of a guide, the root step and the installer among them, runs them on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included; each release holds a guide to install it, one to run it and one to use it, in the archive and published with it (E06-L08); the guides hold the list of what isolation does not protect against and what taking over each part of the service gives, as the spine has them (ruling 41); the install guide says how to check the signature before unpacking, against a fingerprint from outside the archive (`pyforge-pipeline-workbench:AD-54`); the guides say that a database superuser can rewrite the audit chain (INV-16), that a secret which a project prints in another form is not masked (INV-12), and how a reviewer checks a bundle; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-install-on-one-machine-with-or-without-the-internet/epic-pyforge-pipeline-workbench-install-on-one-machine-with-or-without-the-internet.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E06: Install on one machine, with or without the internet, line 8
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-12 and INV-16
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Threat model, *What this design does not protect against*, and section Components and accounts
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-54`

## Notes

- The public site of `E33` is of a later release. These guides go with the release itself.
