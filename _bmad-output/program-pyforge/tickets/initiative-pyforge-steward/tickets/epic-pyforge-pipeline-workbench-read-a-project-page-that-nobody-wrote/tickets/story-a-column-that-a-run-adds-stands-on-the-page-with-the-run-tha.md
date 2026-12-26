---
id: 2
type: story
title: "A column that a run adds stands on the page with the run that added it"
parent: epic-pyforge-pipeline-workbench-read-a-project-page-that-nobody-wrote
covers: [DJKDRO-CAP-27, DJKDRO-CAP-11, E28-L01, E28-L02]
invariants: [INV-7, INV-15]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/ux-system-pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html]
after: [1]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A column that a run adds stands on the page with the run that added it

## Description

A person sees each dataset's columns as the ledger has them, and how they and the parameters have changed, without anyone having written it down.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a column that a run adds and of a dataset that the code does not describe pass; the columns of a dataset are read from the ledger and not from Kedro's description of the project (E28-L02); a dataset that a run wrote and the code does not describe stands on the page with its columns; after a run that adds a column, the page shows the column and the run that added it, with no act by a person; the page says how each pipeline, each parameter, each dataset and each dataset's columns have changed, each change with the run or the commit that made it (E28-L01); a sample commit that adds a node to a pipeline and drops a dataset shows both on the page; a version whose rows were pruned still counts in that history (INV-15); a dataset of another project that the reader may not see is not named (INV-7); a dataset for which the ledger holds no columns says so; the scan of each console page of this Story, in both themes, finds nothing; the keyboard walk ends; each page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-read-a-project-page-that-nobody-wrote/epic-pyforge-pipeline-workbench-read-a-project-page-that-nobody-wrote.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E28: Read a project page that nobody wrote, lines 1 and 2, and *Done when*
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-7 and INV-15
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-33`, `pyforge-pipeline-workbench:AD-38`, `pyforge-pipeline-workbench:AD-53`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Exports, Lineage and Meaning
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the state about

## Notes

- Unknown: the architect says whether the ledger holds the columns of a kept file; the designer draws the project page (the Notes of Epic 196)
