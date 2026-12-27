---
id: 6
type: story
title: "The pages of release Repeat stay within their times at the estate's own load"
parent: epic-pyforge-pipeline-workbench-see-and-switch-the-parts
covers: [PPLWKB-CAP-21, REPEAT-R06]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, docs/dreams/pyforge-pipeline-workbench.md]
after: [2, '187.8', '188.8', '189.7']
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product
---

# The pages of release Repeat stay within their times at the estate's own load

## Description

A load test at the estate's own load, with saves going on, shows that the project, run, dataset and comparison pages and the live log are as quick as the release asks.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the load lane, with a planted slow page, pass (this Story's part of `P1-004` and `P1-005`); at the estate's own load, with four saves at once, a project, a run, a dataset version of rows and a comparison are usable within 1 second at the 95th percentile (OKR-7, Passable, proposed); a log line reaches a watching browser within 3 seconds at the 95th percentile (OKR-8, Passable, proposed); the load, the figures and the commit stand on record, and name no person and no machine (gate `QG-011`); the load runs on the virtual machine, marked disposable, and never on the workstation; every sample of this Story that fills a disk, floods, forks, kills, reads the host or reaches outside runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included, until the operator says otherwise (the Notes of Epic 174); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-see-and-switch-the-parts/epic-pyforge-pipeline-workbench-see-and-switch-the-parts.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section OKRs, the reference load and the rows OKR-7 and OKR-8
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, `P1-004` and `P1-005`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Exit Criteria, `QG-011`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section What must be proved first, *Two hosts*
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings (2026-12-23), ruling 35

## Notes

- Unknown: steward and the operator say who runs the second machine that makes the load
