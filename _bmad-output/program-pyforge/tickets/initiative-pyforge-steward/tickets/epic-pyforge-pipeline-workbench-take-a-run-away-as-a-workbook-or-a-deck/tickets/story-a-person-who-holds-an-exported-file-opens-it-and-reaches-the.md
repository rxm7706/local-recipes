---
id: 8
type: story
title: "A person who holds an exported file opens it and reaches the run"
parent: epic-pyforge-pipeline-workbench-take-a-run-away-as-a-workbook-or-a-deck
covers: [PPLWKB-CAP-26, PPLWKB-CAP-11, E27-L05, E27-M1]
okrs: [OKR-14]
invariants: [INV-19, INV-27]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/ux-system-pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html]
after: [3, 6, 7]
refined: false
hitl: true
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A person who holds an exported file opens it and reaches the run

## Description

People open each format in its usual program and go from a figure in it to the run that made it, and time how long that takes.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. This Story adds no test of its own unless a walk finds a fault, and each fault is fixed here and gets a test; the workbook and the slide deck open in their office program, and the HTML of the Markdown deck in a browser, without a warning, and a person records each; Office's Document Inspector is run on a workbook and a deck, and the printed source is still there after it (INV-27); the office program's own accessibility checker finds no slide without a title and no picture without a text alternative (E27-L05); from the file alone a person reaches the run that made a figure in it, as the answer to the open question on that person says; the time from a figure on a slide or a sheet to the run that made it is measured with five figures and stands on record beside the bands of OKR-14 (proposed), as findings while the estate is the only user (E27-M1); a keyboard walk and a signed screen-reader walk through the pages of Export end with every step finished (INV-19); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-take-a-run-away-as-a-workbook-or-a-deck/epic-pyforge-pipeline-workbench-take-a-run-away-as-a-workbook-or-a-deck.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E27: Take a run away as a workbook or a deck, *Done when*
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section OKRs, OKR-14
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-19 and INV-27
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Accessibility Floor

## Notes

- Unknown: the product manager says who the person is that holds only the file, given that a run is closed to anyone without a grant
