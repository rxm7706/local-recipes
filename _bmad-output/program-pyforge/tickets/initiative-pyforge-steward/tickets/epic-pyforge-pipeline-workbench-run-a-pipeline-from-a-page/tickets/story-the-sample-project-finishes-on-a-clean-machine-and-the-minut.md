---
id: 20
type: story
title: "The sample project finishes on a clean machine, and the minutes are on record"
parent: epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page
covers: [PPLWKB-CAP-5, E01-M1]
okrs: [OKR-1]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [7, 19, '175.9']
refined: true
hitl: false
risk: medium
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# The sample project finishes on a clean machine, and the minutes are on record

## Description

On a clean machine one script installs the service, runs the shipped sample project to its end and writes down the minutes that this took. Each release gets a figure that can be set beside the bands of OKR-1.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The test that the script goes on from the signed-in list to a finished sample run, and stops its clock there, passes; the timed script to the signed-in list, which 175.9 built, stays green; the cases of `P1-024` for the `E01` steps of the journeys (Mirela 3, Ana 3, Jonas 5, Ruth 2, without what `E19` and later epics add) pass on an installed machine; on a clean reference machine, which is the disposable machine of 174.32 restored to its snapshot and reached as the folder's `README.md` says, the sample project ends as `succeeded` from the page and from the API; the script starts its clock at the install command and stops it when the record of the sample run is closed as `succeeded`, downloads included; the minutes of each try, and the longest of them, stand on record with the commit of the release, beside the bands of OKR-1 (proposed); `pixi run test 176.20`, the task of 174.1 in the product's folder, exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page/epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section OKRs, OKR-1, and section E01: Run a pipeline from a page, Done when, and section Journeys
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Invariants and decisions, `pyforge-pipeline-workbench:AD-54`, and section How this design aims at the OKRs
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, `P1-024`, and section NFR Test Coverage Plan, the measure of OKR-1

## Notes

- Stories of other epics that this one names: 175.9, *One command installs the service, or names what the machine lacks*.
