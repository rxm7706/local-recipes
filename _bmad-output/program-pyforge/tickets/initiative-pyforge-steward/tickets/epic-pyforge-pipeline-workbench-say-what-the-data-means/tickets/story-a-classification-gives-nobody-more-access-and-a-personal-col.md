---
id: 2
type: story
title: "A classification gives nobody more access, and a personal column stays out of an export"
parent: epic-pyforge-pipeline-workbench-say-what-the-data-means
covers: [PPLWKB-CAP-35, E30-L02, E30-L03]
invariants: [INV-7]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: [1, '195.6', '195.7']
refined: false
hitl: false
risk: high
flag-exempt: standalone-product
---

# A classification gives nobody more access, and a personal column stays out of an export

## Description

Changing the class of a dataset or a column widens no grant, and a column classed as personal is left out of each export unless the person who asks for the export asks for that column.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of each change of class and of one export of each kind, with and without the personal columns, pass; the class of a dataset and of a column is changed to each class in turn, and after each change no person, role, token or agent can read or do anything that it could not before (E30-L02); each kind of export that the product has by then leaves out a column classed as personal, its name and its values, unless the person asks for it, and holds it when the person does (E30-L03); a person who may not read a dataset gets none of it by asking for the personal columns (INV-7); where the registry names a flag for a change of class, that call answers `capability_off` while the flag is off, and a class that already stands keeps its effect on an export; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-say-what-the-data-means/epic-pyforge-pipeline-workbench-say-what-the-data-means.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E30: Say what the data means, lines 2 and 3
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-38`, `pyforge-pipeline-workbench:AD-49`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Exports, Lineage and Meaning, *Export*
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the state meaning

## Notes

- Unknown: the product manager says which classes there are and how a dataset's class follows the classes of its columns, and whether a published view of `E13` leaves a personal column out too
