---
id: 1
type: story
title: "A person records who owns a dataset, what it and its columns mean, and how they are classed"
parent: epic-pyforge-pipeline-workbench-say-what-the-data-means
covers: [PPLWKB-CAP-35, PPLWKB-CAP-11, E30-L01]
invariants: [INV-7, INV-19, INV-31]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html]
after: ['204.1', '196.3']
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product
---

# A person records who owns a dataset, what it and its columns mean, and how they are classed

## Description

On a dataset's page a person records an owner, a description and a classification for the dataset and for its columns. A replaced description is kept with its author and its dates.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of an owner, a description and a classification for a dataset and for a column, and of a description replaced twice, pass; a person who may writes each of the three on the dataset's page and by the API, and each is kept as a statement with its subject, field, value, origin, author, time and status (`pyforge-pipeline-workbench:AD-38`); after a description was replaced twice, both former texts can be read with their authors and dates (E30-L01); a text that came from the project or from a measurement is told apart from one that a person wrote; a person with no grant on the project is refused to read or write any of it (INV-7); none of it stands in a run record, and changing it changes no record; each change leaves an audit event; where the registry names a flag for writing meaning, that call answers `capability_off` while the flag is off; the scan of each page of this Story, in both themes, finds nothing; the keyboard walk ends; each page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-say-what-the-data-means/epic-pyforge-pipeline-workbench-say-what-the-data-means.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E30: Say what the data means, *Delivers* and line 1
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-38`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Exports, Lineage and Meaning, *Meaning*
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the state meaning

## Notes

- Unknown: the product manager says which role may write and which may accept a text: the PRD says a person, and `pyforge-pipeline-workbench:AD-38` says an owner
