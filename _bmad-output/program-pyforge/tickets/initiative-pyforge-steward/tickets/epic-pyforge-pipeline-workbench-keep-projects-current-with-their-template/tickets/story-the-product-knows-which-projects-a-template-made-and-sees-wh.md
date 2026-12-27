---
id: 1
type: story
title: "The product knows which projects a template made and sees when the template changes"
parent: epic-pyforge-pipeline-workbench-keep-projects-current-with-their-template
covers: [PPLWKB-CAP-38, E14-R01]
invariants: [INV-7]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md]
after: ['209.3']
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# The product knows which projects a template made and sees when the template changes

## Description

The product keeps which projects each template made, and at which version. When a template has a newer version, it names each project that is behind.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the list of projects made from a template pass. After several projects are made, the service names each with the template version that the project records (E14-R01); when the template gets a newer version, the service sees it in the way that the answer to the open question gives, and names each project that is behind; a project that no template made is not named; a person is shown only projects that they hold a grant on (INV-7); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-keep-projects-current-with-their-template/epic-pyforge-pipeline-workbench-keep-projects-current-with-their-template.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E14: Keep projects current with their template, Delivers
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E12: Start a project from a template, line 4

## Notes

- Unknown: the product manager, with the architect, says who or what starts an update when a template changes, and how the product learns of the change
