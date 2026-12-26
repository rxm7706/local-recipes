---
id: 4
type: story
title: "Only a person or a group with the granted right registers a project"
parent: epic-pyforge-pipeline-workbench-give-each-person-the-access-they-need
covers: [PPLWKB-CAP-3, PPLWKB-CAP-4, PPLWKB-CAP-10, E05-L10, E05-L13]
invariants: [INV-7, INV-16, INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, docs/dreams/pyforge-pipeline-workbench.md]
after: [2, '175.7']
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product
---

# Only a person or a group with the granted right registers a project

## Description

An administrator grants the right to register projects to named people or groups, and takes it back. Nobody else can register one.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the granted right pass (this Story's part of `P0-017`); a new account of the provider cannot register a project by any way in (E05-L10); after an administrator grants the right to a person or to one of their groups, that person registers a project and owns it; once the right is taken from the group, the next registration is refused with its reason and one next act (INV-30); giving and taking the right is a change of a grant and needs a sign-in confirmed in the last 10 minutes, so an older sign-in and each token scope are refused (`pyforge-pipeline-workbench:AD-43`, `pyforge-pipeline-workbench:AD-44`; this Story's part of `P1-016`); each grant and each removal of the right leaves one audit event (E05-L13); the scan of each page of this Story, in both themes, finds nothing; the keyboard walk ends; each page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-give-each-person-the-access-they-need/epic-pyforge-pipeline-workbench-give-each-person-the-access-they-need.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E05: Give each person the access they need, lines 10 and 13
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Invariants and decisions, `pyforge-pipeline-workbench:AD-44`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, `P0-017`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section People and Agents, *One account until `E05`*, the row *People and sign-in*
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, the tokens and section Components
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the states `admin` and `register`
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings (2026-12-23), ruling 23

## Notes

- Operator, ruling 23, on who may register a project: "Granted right".
- Stories of other epics that this one names: 175.7, *An administrator registers a project on a page, and nobody else can*.
