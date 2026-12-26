---
id: 12
type: story
title: "At the estate's own load the run page opens and a line arrives within their bands"
parent: epic-pyforge-pipeline-workbench-watch-a-run-as-it-happens
covers: [DJKDRO-CAP-13, E02-L02, E02-M1, E02-M2]
okrs: [OKR-7, OKR-8]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [7, '175.9']
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# At the estate's own load the run page opens and a line arrives within their bands

## Description

A load test drives the service as the estate uses it, and records how soon a run's page is usable and how soon a written line reaches a watching browser. A watcher who loses the connection and returns has missed no line.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the load driver and of its record pass (this Story's part of `P1-004`, `P1-005` and gate `QG-010`); a driver on a second machine puts the estate's own load on the service, with four saves at once (ruling 35); it records the 95th percentile of the time from a run writing a line to a watching browser showing it (OKR-8), and of the time to a usable run page for a commit that was already read (OKR-7), each beside its bands (proposed); it counts the lines written against the lines stored, and none is missing without a mark of a cut; a watcher who loses the connection and returns has missed no line; the figures stand on record with the commit, the date and the load that was used; every sample of this Story that puts load on the service runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included, until the operator says otherwise (the Notes of Epic 174); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-watch-a-run-as-it-happens/epic-pyforge-pipeline-workbench-watch-a-run-as-it-happens.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E02: Watch a run as it happens, Done when
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section OKRs, the rows OKR-7 and OKR-8
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section NFR Test Coverage Plan, Measures, the rows OKR-7 and OKR-8
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, rows P1-004, P1-005
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Exit Criteria, `QG-010`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section How this design aims at the OKRs

## Notes

- Unknown: the operator says what figures stand for the estate's own load; the operator says who runs the second machine that the load comes from
