---
id: 2
type: story
title: "A person picks a template beside registering a project and answers its questions"
parent: epic-pyforge-pipeline-workbench-start-a-project-from-a-template
covers: [DJKDRO-CAP-38, DJKDRO-CAP-10, DJKDRO-CAP-11, E12-R01]
invariants: [INV-7, INV-8, INV-19, INV-20, INV-22, INV-30, INV-31]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html]
after: [1]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A person picks a template beside registering a project and answers its questions

## Description

Beside 'Register a project' a person can start from a template. They pick one, answer its few questions and ask for the project.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the choice of a template and of its questions pass. A button 'Start from a template' stands beside 'Register a project' for a person who may use it, and is absent for anyone else; the person picks one of the templates that are offered and answers its questions, and a missing or wrong answer is refused with the reason and one next act (E12-R01, INV-30); the request is an operation that the API and the command line offer too (INV-22), with an audit event; anyone who may not make it is refused by every way in (INV-7, INV-8); where the registry names a flag for making a project from a template, that call answers `capability_off` while the flag is off; the scan of each page, in both themes, finds nothing and the keyboard walk ends; each page works with scripts off, and no request leaves for another origin; the build check on the tokens passes; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-start-a-project-from-a-template/epic-pyforge-pipeline-workbench-start-a-project-from-a-template.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E12: Start a project from a template, Delivers
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Information Architecture, Room kept for later
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Shared nouns and seams
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings, ruling 2

## Notes

- Unknown: the owner of `E12` says what a template is, where it is kept, who adds one and which templates a release ships, which the PRD leaves to this epic; the product manager says who may start a project from one; the designer draws the button and the form, which have no sketch
- Needs the roles of `E05`, which the wait on Story 192.11 holds.
