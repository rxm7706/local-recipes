---
id: 1
type: story
title: "From a dataset version a person walks back to the first inputs and forward to what used it"
parent: epic-pyforge-pipeline-workbench-walk-from-a-figure-back-to-its-sources
covers: [DJKDRO-CAP-28, DJKDRO-CAP-11, E29-L01]
invariants: [INV-7, INV-20, INV-22, INV-24, INV-31]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/ux-system-pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html]
after: ['195.1']
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# From a dataset version a person walks back to the first inputs and forward to what used it

## Description

A person opens a dataset version and sees where it came from and what used it, across projects, drawn from the ledger.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a path in both directions, of a path across two projects and of a reported run that names a false input pass; a dataset version and a receipt offer the way to where it came from; the path goes back to the first inputs and forward to what used the version, across projects; the path is drawn from the ledger alone: the run and the node that wrote each version, and the versions that each run read; no second store of a graph exists (E29-L01, `pyforge-pipeline-workbench:AD-37`); a run that reports a false input leaves the step standing as reported, marked as reported (INV-24); the path stands as a graph and as a list that shows every fact of the graph; the API gives the same path (INV-22); a person without a grant on the version gets the same page as for a thing that does not exist (INV-7); no name, id or column of a project on which the reader holds no grant stands in the path or in the answer of the API (INV-7); where the registry names a flag for lineage, that call answers `capability_off` while the flag is off; the scan of each console page of this Story, in both themes, finds nothing; the keyboard walk ends; each page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-walk-from-a-figure-back-to-its-sources/epic-pyforge-pipeline-workbench-walk-from-a-figure-back-to-its-sources.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E29: Walk from a figure back to its sources, line 1
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-7, INV-22 and INV-24
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-18`, `pyforge-pipeline-workbench:AD-37`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Exports, Lineage and Meaning
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the state lineage

## Notes

- Unknown: the designer draws the pages of this Story (the Notes of Epic 197)
