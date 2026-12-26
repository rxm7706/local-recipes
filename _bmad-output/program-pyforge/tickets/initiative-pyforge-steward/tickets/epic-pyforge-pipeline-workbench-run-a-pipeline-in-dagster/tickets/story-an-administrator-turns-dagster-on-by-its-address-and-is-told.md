---
id: 2
type: story
title: "An administrator turns Dagster on by its address and is told that it has no sign-in"
parent: epic-pyforge-pipeline-workbench-run-a-pipeline-in-dagster
covers: [DJKDRO-CAP-32, DJKDRO-CAP-11, DJKDRO-CAP-10, E23-L04]
invariants: [INV-17, INV-19, INV-20, INV-30, INV-31]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html]
after: [1, '194.8']
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# An administrator turns Dagster on by its address and is told that it has no sign-in

## Description

An administrator turns the Dagster part on by the address of the team's Dagster. The console says, where the address is entered, that Dagster's open-source web server has no sign-in.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the turning on and off of the part pass. An administrator enters Dagster's address on the Parts page, and the console says that Dagster's open-source web server has no sign-in (E23-L04), and a person reads the page; a check of the connection says whether Dagster answered, and an address that is wrong or silent is named with one next act (INV-30); the service opens a connection to that host and to no other new one (INV-17); each turning on and off leaves an audit event, and anyone but an administrator is refused by every way in; with the part on, nothing changes for a project until its owner picks Dagster; with the part off, no page shows a sign of it to anyone but an administrator; where the registry names a flag for an act of the Dagster part, that call answers `capability_off` while the flag is off; the part is registered by name at its extension point, and a build rule refuses a reference that goes round it; the scan of each page, in both themes, finds nothing and the keyboard walk ends; each page works with scripts off, and no request of the console leaves for another origin; the build check on the tokens passes; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-run-a-pipeline-in-dagster/epic-pyforge-pipeline-workbench-run-a-pipeline-in-dagster.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E23: Run a pipeline in Dagster, line 4
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E17: See and switch the parts
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-7`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-5`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Optional Parts
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the states turnon, turnoff and parts
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings, ruling 28

## Notes

- Unknown: the architect says how the service signs in to a Dagster that stands behind a gate of its own, and where that token is kept: the design's sketch of turning Dagster on asks for a token and the PRD names none
- The PRD has the Parts page built with the first part that a team chooses, which in its order is `E10` (`E17`). This Story adds Dagster to that page, and waits on Story 194.8, which builds it.
