---
id: 4
type: story
title: "A template fix reaches ten projects as ten pull requests that keep their edits"
parent: epic-pyforge-pipeline-workbench-keep-projects-current-with-their-template
covers: [DJKDRO-CAP-38, E14-R01]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md]
after: [3]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A template fix reaches ten projects as ten pull requests that keep their edits

## Description

A fix to one template reaches the ten projects that were made from it. Each gets its own pull request, and each keeps what it changed for itself.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The test of ten projects passes. Ten projects are made from one template and each is given an edit of its own; one fix to the template gives ten pull requests, one for each project, and each keeps its project's edits (E14-R01); once merged, each project still runs its first pipeline; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-keep-projects-current-with-their-template/epic-pyforge-pipeline-workbench-keep-projects-current-with-their-template.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E14: Keep projects current with their template, Done when
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Scope and non-goals, the Releases table of the later releases
