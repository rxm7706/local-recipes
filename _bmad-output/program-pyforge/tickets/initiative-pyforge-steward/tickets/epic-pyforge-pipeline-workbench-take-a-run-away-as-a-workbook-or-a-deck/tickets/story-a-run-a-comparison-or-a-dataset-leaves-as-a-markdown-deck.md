---
id: 7
type: story
title: "A run, a comparison or a dataset leaves as a Markdown deck"
parent: epic-pyforge-pipeline-workbench-take-a-run-away-as-a-workbook-or-a-deck
covers: [PPLWKB-CAP-26, PPLWKB-CAP-10, E27-L01, E27-L02, E27-L03]
invariants: [INV-17, INV-27]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/ux-system-pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html]
after: [3, 4]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A run, a comparison or a dataset leaves as a Markdown deck

## Description

A person takes the same slides away as text, and as a page that shows them, each with its source printed on it.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the Markdown file, of its HTML and of project text in both pass; Export on a run, a comparison and a dataset version offers a Markdown deck: the text file and its HTML, made by an `export` job with no network and no project code; every slide of both prints the stamp of `pyforge-pipeline-workbench:AD-49` (INV-27); every slide has a title of its own and every picture a text alternative (E27-L05); a value that holds markup or a script stands in both as text, and opening the HTML runs nothing that a project wrote; the HTML loads nothing from another host; the deck holds only what the person who asked may read, and says how many rows it left out; where the registry names a flag for exporting a Markdown deck, that call answers `capability_off` while the flag is off; every sample of this Story that opens the HTML on a network that blocks and logs every other host runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included; the scan of each console page of this Story, in both themes, finds nothing; the keyboard walk ends; each page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-take-a-run-away-as-a-workbook-or-a-deck/epic-pyforge-pipeline-workbench-take-a-run-away-as-a-workbook-or-a-deck.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E27: Take a run away as a workbook or a deck, lines 1 to 3
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-17 and INV-27
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-49`, `pyforge-pipeline-workbench:AD-68`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Exports, Lineage and Meaning

## Notes

- Unknown: the architect says how Marp's HTML is made in an `export` job, whose tool image holds Python and DuckDB; the product manager says how many rows of a dataset a slide deck and a Markdown deck take; the designer draws the page and the files of this Story (the Notes of Epic 195)
