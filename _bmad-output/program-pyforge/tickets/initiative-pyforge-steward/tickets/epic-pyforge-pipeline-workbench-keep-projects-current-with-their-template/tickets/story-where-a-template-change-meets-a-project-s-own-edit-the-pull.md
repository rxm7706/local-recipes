---
id: 3
type: story
title: "Where a template change meets a project's own edit, the pull request shows both"
parent: epic-pyforge-pipeline-workbench-keep-projects-current-with-their-template
covers: [DJKDRO-CAP-38, E14-L01]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md]
after: [2]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# Where a template change meets a project's own edit, the pull request shows both

## Description

A project has edited a place that the template now changes. Its pull request shows the template's change and the project's own edit, and drops neither.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a change that meets an edit pass. One project among ten has an edit of its own in a place that the change also changes, and its pull request shows both the template's change and the project's edit (E14-L01); neither is dropped, and the request says where the two meet; the other nine get their pull requests with no such mark; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-keep-projects-current-with-their-template/epic-pyforge-pipeline-workbench-keep-projects-current-with-their-template.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E14: Keep projects current with their template, line 1
