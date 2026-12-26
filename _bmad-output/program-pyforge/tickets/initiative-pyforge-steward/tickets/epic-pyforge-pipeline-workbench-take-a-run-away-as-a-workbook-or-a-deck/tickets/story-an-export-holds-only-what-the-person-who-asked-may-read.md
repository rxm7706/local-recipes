---
id: 4
type: story
title: "An export holds only what the person who asked may read"
parent: epic-pyforge-pipeline-workbench-take-a-run-away-as-a-workbook-or-a-deck
covers: [DJKDRO-CAP-26, DJKDRO-CAP-10, E27-L02]
invariants: [INV-7, INV-22, INV-27]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/ux-system-pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html]
after: [2]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# An export holds only what the person who asked may read

## Description

Two people who export the same thing each get what their own grants allow, and nobody else gets the file. A comparison of two runs leaves as a workbook under the same rule.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of one export by two people and of a comparison as a workbook pass; the same export asked by two people with different grants holds for each only what that person may read, and the export document that the job receives holds no more than that (E27-L02); Export on a comparison offers a workbook with the printed stamp of both runs (INV-27); a caller without a grant is refused the export by every way in, and the console answers as for a thing that does not exist (INV-7); the API offers each export that the console offers (INV-22); a file that another person asked for is not to be had, and a person who has lost the grant since asking gets the file no more (INV-7); where the registry names a flag for exporting a workbook, that call answers `capability_off` while the flag is off; the scan of each console page of this Story, in both themes, finds nothing; the keyboard walk ends; each page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-take-a-run-away-as-a-workbook-or-a-deck/epic-pyforge-pipeline-workbench-take-a-run-away-as-a-workbook-or-a-deck.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E27: Take a run away as a workbook or a deck, line 2
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-7 and INV-22
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-4`, `pyforge-pipeline-workbench:AD-44`, `pyforge-pipeline-workbench:AD-49`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Exports, Lineage and Meaning

## Notes

- Unknown: the designer draws the page and the files of this Story (the Notes of Epic 195)
- Comparisons come from `E07` and the grants of a second person from `E05`, both in release Repeat.
