---
id: 10
type: story
title: "An install without root says on every page that it is a trial"
parent: epic-pyforge-pipeline-workbench-bring-the-service-up-and-sign-in
covers: [DJKDRO-CAP-2, DJKDRO-CAP-11, E22-L02]
invariants: [INV-31]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: [9]
refined: true
hitl: false
risk: medium
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# An install without root says on every page that it is a trial

## Description

An engineer without root access can install the service for a trial, and every page and every run record of that install says that it is a trial with weaker isolation.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the install without root and of its word on each page and in each run record pass (this Story's part of `P1-006`); the health page of `P1-006` is no part of this Story; on a prepared machine an engineer without root chooses the trial install with the option `--trial` on the same install command (ruling 85), and the installer brings the service up, with every process and container under the installer's own account; the foot of every page of that install, sign-in and set-up included, says 'Trial install: runs are less separated from the service' (E22-L02); every run record made on that install says that it is a trial with weaker isolation; a supported install shows the label on no page and in no run record; the scan of the pages with the label, in both themes, finds nothing; the keyboard walk ends; the pages work with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes (INV-31); `pixi run test 175.10`, the task of 174.1 in the product's folder, exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-bring-the-service-up-and-sign-in/epic-pyforge-pipeline-workbench-bring-the-service-up-and-sign-in.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E22: Bring the service up and sign in, line 2
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-31
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-54`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, P1, row P1-006
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section State Patterns, A trial install
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, section Components
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings, rulings 22 and 47

## Notes

- Unknown: the operator looks at the page of Story 177.5, the first real page of `E16`, before this page is built (rulings 47 and 91)
- Operator, ruling 22: "Both, documented".
- The record of a reported run gets the word too, and 176.5, *A finished run reads as a receipt of all that it was given*, shows it: Epic 177 is built after this one. A health page is no part of this release.
