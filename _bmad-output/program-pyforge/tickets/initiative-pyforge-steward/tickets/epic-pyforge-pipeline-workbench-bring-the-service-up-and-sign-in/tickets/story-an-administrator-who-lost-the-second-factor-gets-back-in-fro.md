---
id: 12
type: story
title: "An administrator who lost the second factor gets back in from the machine"
parent: epic-pyforge-pipeline-workbench-bring-the-service-up-and-sign-in
covers: [PPLWKB-CAP-2, PPLWKB-CAP-11, E22-L13]
invariants: [INV-19]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html]
after: [4, 9, '174.30']
refined: true
hitl: false
risk: high
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# An administrator who lost the second factor gets back in from the machine

## Description

An administrator who has lost the second factor gets a new set-up code from the installer on the machine itself, and with it gets back in. The code works once, and the last step of set-up names the command.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a new set-up code, of its one use and of the page that names the command pass (this Story's part of `P1-025`); on the machine itself, and without root access, which ruling 52 keeps for four other things, the installer gives a new set-up code (E22-L13); with that code the administrator gets back into the same account and ends with a second factor that works, and no second account comes of it; the same code is refused the second time, with the reason and one next act; no way in over the network gives a code; the last step of set-up names the command that gives a new code; the lost factor stops working at the moment the new one is set, every open sign-in of that account ends (ruling 88); the scan of that page, in both themes, finds nothing; the keyboard walk ends (INV-19); the page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes; a wrong code counts like a failed sign-in under the limit of 175.5, a code that nobody has used ends after 24 hours (proposed), and a new code ends the one before it (ruling 87); `pixi run test 175.12`, the task of 174.1 in the product's folder, exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-bring-the-service-up-and-sign-in/epic-pyforge-pipeline-workbench-bring-the-service-up-and-sign-in.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E22: Bring the service up and sign in, line 13
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-43`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-54`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, P1, row P1-025
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, section Components
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section People and Agents, the last step of set-up
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the state setup

## Notes

- Unknown: the operator looks at the page of Story 177.5, the first real page of `E16`, before this page is built (rulings 47 and 91)
- The design has the last step of set-up name that command, and 175.4 is built before the command exists.
- Check beyond the criteria: the sign-in that follows the recovery leaves an audit event (source: PRD, `E22` line 9), and neither the new code nor its link stands in a log of the service (source: the spine, Consistency conventions, the row Service log).
