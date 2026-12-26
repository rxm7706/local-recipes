---
id: 6
type: story
title: "A release publishes its notes, and without them it stops"
parent: epic-pyforge-pipeline-workbench-learn-the-product-from-a-public-site
covers: [PPLWKB-CAP-39, E33-L05]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prfaq-pyforge-pipeline-workbench-2026-12-23/prfaq-pyforge-pipeline-workbench.md, docs/dreams/pyforge-pipeline-workbench.md]
after: [1]
refined: false
hitl: false
risk: low
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A release publishes its notes, and without them it stops

## Description

Each release says on the site what is new, what an administrator must do and which faults are known, and cannot be made without saying it.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a release with its notes and of one without them pass; the notes of a release stand on the site and say what is new, what an administrator must do and which faults are known (E33-L05); with the notes left out, the release stops and says why; with one of the three parts left empty and unexplained, the release stops too; the notes are built from files in the product's folder, with the release they belong to; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-learn-the-product-from-a-public-site/epic-pyforge-pipeline-workbench-learn-the-product-from-a-public-site.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E33: Learn the product from a public site, line 5
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings (2026-12-23), ruling 62
- dream — docs/dreams/pyforge-steward.md, the entry 'A product is built here, stands alone and moves as it is'
