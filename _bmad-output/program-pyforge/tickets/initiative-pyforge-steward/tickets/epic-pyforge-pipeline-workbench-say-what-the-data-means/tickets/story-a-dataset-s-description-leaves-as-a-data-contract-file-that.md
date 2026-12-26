---
id: 5
type: story
title: "A dataset's description leaves as a data contract file that other tools read"
parent: epic-pyforge-pipeline-workbench-say-what-the-data-means
covers: [PPLWKB-CAP-35]
invariants: [INV-7, INV-27, INV-28]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/research/t13-data-product-features.md]
after: [2, 4]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product
---

# A dataset's description leaves as a data contract file that other tools read

## Description

A person takes the description of a dataset away as a file in the Open Data Contract Standard, which a catalogue that a team already has can read.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the exported file pass; a person takes the description of one dataset as a file in the Open Data Contract Standard, and `datacontract-cli` reads it without an error; the file holds the accepted owner, description and classification of the dataset and of its columns, with the terms that they name, and no proposal (INV-28); the file names the dataset version and the runs that it was made from, where a reader of the file sees it (INV-27); a column classed as personal is left out unless the person asks for it; a person with no grant on the dataset is refused the file (INV-7); where the registry names a flag for this export, that call answers `capability_off` while the flag is off; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-say-what-the-data-means/epic-pyforge-pipeline-workbench-say-what-the-data-means.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E30: Say what the data means, *Delivers* and *Done when*
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-27
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-38`, `pyforge-pipeline-workbench:AD-69`
- research — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/research/t13-data-product-features.md, the rows on the Open Data Contract Standard

## Notes

- Unknown: the architect says which version of the standard the file follows: the research of 2026-12-23 found that DataHub reads 3.0 to 3.2 and that OpenMetadata imports 3.1
