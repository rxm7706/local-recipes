---
id: 8
type: story
title: "A version's ledger row says what made it and what it holds, an empty one too"
parent: epic-pyforge-pipeline-workbench-keep-every-dataset-version
covers: [DJKDRO-CAP-11, DJKDRO-CAP-18, E04-L04, E04-L05]
invariants: [INV-13, INV-19, INV-31]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/mockups/dataset.html]
after: [5, '178.3']
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product
---

# A version's ledger row says what made it and what it holds, an empty one too

## Description

Each version of rows has one ledger row that says who made it and what it holds, and its page shows that. A dataset saved empty is a version with no rows and all its columns.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the ledger row of a version of rows and of an empty save pass (this Story's part of `P0-001`); for one version, the ledger row holds the run or the upload, the project, the dataset, the row count, the columns and types, the commit and the tags, and the version's page and the API show each (E04-L04, INV-13); a run that saves five store datasets, one of them empty, adds five ledger rows that name that run; an empty dataset is a version with zero rows and its columns, and it loads back as an empty table with those columns (E04-L05); the version's page says that the rows are held in PostgreSQL; where the registry names a flag for reading datasets and versions, that call answers `capability_off` while the flag is off; the scan of each page of this Story, in both themes, finds nothing; the keyboard walk ends; each page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-keep-every-dataset-version/epic-pyforge-pipeline-workbench-keep-every-dataset-version.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E04: Keep every dataset version, lines 4 and 5
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Invariants and decisions, `pyforge-pipeline-workbench:AD-31` and `pyforge-pipeline-workbench:AD-33`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, sections Optional Parts and Find the run behind a version
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, the tokens and section Components
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/mockups/dataset.html, the states `one` and `all`

## Notes

- Unknown: the product manager, with the architect, says whether an owner's upload can give a version of rows to a store dataset, and from which forms of file
- Tags come to a request with `E03` line 7, in release Watch.
- Stories of other epics that this one names: 178.3, *A dataset's page lists its versions and the run that made each*.
