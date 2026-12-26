---
id: 6
type: story
title: "An owner moves a dataset to DuckLake, and each version keeps its digest"
parent: epic-pyforge-pipeline-workbench-keep-large-datasets-in-ducklake
covers: [DJKDRO-CAP-33, DJKDRO-CAP-10, DJKDRO-CAP-11]
invariants: [INV-7, INV-19, INV-30, INV-31]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html]
after: [2, 5]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product
---

# An owner moves a dataset to DuckLake, and each version keeps its digest

## Description

A project owner moves a dataset that has grown too large for JSONB to DuckLake in the project's settings. Its versions keep their ids, digests, grants and ledger rows, and each version's page says where the rows are held.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a move of a dataset with several versions, of a move by a person who is not an owner and of the pages with the part off pass; an owner of the project chooses where one dataset's rows are held, on the project's settings page and by the API; a person who is not its owner is refused (INV-7); each version that was moved has the same id, digest, row count, columns and types as before, loads with the same values, and keeps its ledger row and its tags; the grants and the load options of the dataset are unchanged, and the next run saves to the new place with no change to the project; a move that cannot be done is refused or ends with the reason and one next act (INV-30), and the move leaves an audit event; a version's page says that its rows are held in DuckLake, and while the part is off no page but an administrator's shows a sign of it; where the registry names a flag for a move, that call answers `capability_off` while the flag is off; the scan of each page of this Story, in both themes, finds nothing; the keyboard walk ends; each page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-keep-large-datasets-in-ducklake/epic-pyforge-pipeline-workbench-keep-large-datasets-in-ducklake.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E15: Keep large datasets in DuckLake, *Delivers* and *Done when*
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-33`, `pyforge-pipeline-workbench:AD-35`, `pyforge-pipeline-workbench:AD-66`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, sections Optional Parts and What a Team May Change
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the state psettings
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the state parts

## Notes

- Unknown: the architect says what a move that stops halfway leaves, whether a dataset can be moved back, and whether every held version moves or only those saved after the move
