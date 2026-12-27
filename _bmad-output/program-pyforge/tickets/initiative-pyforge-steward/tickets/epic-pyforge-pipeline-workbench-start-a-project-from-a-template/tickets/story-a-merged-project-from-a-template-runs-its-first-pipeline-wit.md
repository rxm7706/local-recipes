---
id: 5
type: story
title: "A merged project from a template runs its first pipeline with no edit by hand"
parent: epic-pyforge-pipeline-workbench-start-a-project-from-a-template
covers: [PPLWKB-CAP-38, E12-R01]
invariants: [INV-2]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md]
after: [4]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A merged project from a template runs its first pipeline with no edit by hand

## Description

A person merges the pull request, registers the project and starts its first pipeline. It runs, and nobody has changed a file by hand.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a generated project from merge to run pass. For each template that the release ships, its pull request is merged with no edit, the project is registered, and its first pipeline is asked for on a page and ends as `succeeded` (E12-R01); the commit holds a package lock, so that the request can be fixed (INV-2); no file of the project is changed by hand between the merge and the run; the run reads as any other run does; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-start-a-project-from-a-template/epic-pyforge-pipeline-workbench-start-a-project-from-a-template.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E12: Start a project from a template, Done when
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-2
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Supported versions, Package lock

## Notes

- Unknown: the architect says how the package lock of a generated project is made, since the job that renders it has no network
