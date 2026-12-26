---
id: 4
type: story
title: "The project page opens in time at the reference load"
parent: epic-pyforge-pipeline-workbench-read-a-project-page-that-nobody-wrote
covers: [DJKDRO-CAP-27, E28-M1]
okrs: [OKR-7]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [3]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# The project page opens in time at the reference load

## Description

The time to a usable project page is measured at the reference load, and stands beside the bands of Page time.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The test of the timed script passes; the script measures the 95th percentile time to a usable project page at the reference load, for a commit that the service has already read; the figure stands on record with the release, beside the bands of OKR-7 (proposed) (E28-M1); the load is made as the PRD states the reference load, on the machines that the test design names; every sample of this Story that floods the service with requests or fills its database with stored runs runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-read-a-project-page-that-nobody-wrote/epic-pyforge-pipeline-workbench-read-a-project-page-that-nobody-wrote.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section OKRs, OKR-7 and the reference load
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section NFR Test Coverage Plan, Measures
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-53`
