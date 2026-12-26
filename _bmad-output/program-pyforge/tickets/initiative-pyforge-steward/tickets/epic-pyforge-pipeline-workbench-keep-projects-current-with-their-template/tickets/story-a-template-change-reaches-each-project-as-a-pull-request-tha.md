---
id: 2
type: story
title: "A template change reaches each project as a pull request that keeps its own edits"
parent: epic-pyforge-pipeline-workbench-keep-projects-current-with-their-template
covers: [DJKDRO-CAP-38, DJKDRO-CAP-10, E14-R01]
invariants: [INV-1, INV-4, INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md]
after: [1, '209.4']
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A template change reaches each project as a pull request that keeps its own edits

## Description

When a template changes, each project made from it gets a pull request with the difference. What the project changed for itself stays.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of an update pass, against a git host that the test lane provides. A change of a template gives each project made from it one pull request with the difference, rendered in a job sealed as a run is (E14-R01, INV-4); an edit that a project made where the change does not touch is kept; no shared branch is pushed to; a project that cannot be reached, because its repository is gone or the host refuses, is named with the reason and one next act, and the other projects still get theirs (INV-30); each pull request leaves an audit event; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-keep-projects-current-with-their-template/epic-pyforge-pipeline-workbench-keep-projects-current-with-their-template.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E14: Keep projects current with their template
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-46`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-6`

## Notes

- Unknown: the product manager, with the architect, says whose rights open the pull request of an update, since no person asks for it and PRD `E12` line 2 has a pull request opened with the requesting person's rights; and what happens when the update before it is still open
