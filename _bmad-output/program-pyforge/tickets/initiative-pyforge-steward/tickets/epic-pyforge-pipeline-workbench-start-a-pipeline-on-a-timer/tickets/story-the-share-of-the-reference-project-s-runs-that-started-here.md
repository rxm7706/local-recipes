---
id: 7
type: story
title: "The share of the reference project's runs that started here is counted"
parent: epic-pyforge-pipeline-workbench-start-a-pipeline-on-a-timer
covers: [DJKDRO-CAP-16, E18-M1]
okrs: [OKR-12]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [2, '177.10']
refined: false
hitl: false
risk: low
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# The share of the reference project's runs that started here is counted

## Description

A count says, for a month, how many of the reference project's runs started from the page, a timer or the API, and how many from a terminal or another job.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the count, given a record with runs of each way in, pass (this Story's part of `P1-026`); a program in the product's folder counts from the record, for a month, the runs of one project by the way in, page, timer and API beside a terminal or another job, and gives the share that started here (E18-M1, OKR-12, bands proposed), with both counts, the commit and the dates; the diff of this Story changes no file of `pyforge-atlas`; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-start-a-pipeline-on-a-timer/epic-pyforge-pipeline-workbench-start-a-pipeline-on-a-timer.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section OKRs, the row OKR-12 and Counter-metrics
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section NFR Test Coverage Plan, Measures, the row OKR-12
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section How this design aims at the OKRs
