---
id: 3
type: story
title: "The archive holds all that the service needs, and the whole suite passes with the network blocked"
parent: epic-pyforge-pipeline-workbench-install-on-one-machine-with-or-without-the-internet
covers: [PPLWKB-CAP-23, E06-L10]
invariants: [INV-17]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [1]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# The archive holds all that the service needs, and the whole suite passes with the network blocked

## Description

Everything that the service needs at run time comes in the archive, the extensions of its database engines included. The full test suite passes on a network that blocks and logs every host that nobody listed.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The test of a part that is left out of the archive on purpose, which makes the suite fail, passes (this Story's part of `P1-028`); from the release archive alone, on a network that blocks and logs every other host, the full test suite passes (E06-L10); the log holds no attempt to reach a host that no administrator listed, from a service process, from a run or from a browser on the same network that opens every page (INV-17); an online install downloads the same archive and takes the same path (`pyforge-pipeline-workbench:AD-54`); the suite holds hostile and outside-reaching cases, so it runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-install-on-one-machine-with-or-without-the-internet/epic-pyforge-pipeline-workbench-install-on-one-machine-with-or-without-the-internet.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E06: Install on one machine, with or without the internet, line 10
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-17
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-54`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Exit Criteria, gate QG-012
