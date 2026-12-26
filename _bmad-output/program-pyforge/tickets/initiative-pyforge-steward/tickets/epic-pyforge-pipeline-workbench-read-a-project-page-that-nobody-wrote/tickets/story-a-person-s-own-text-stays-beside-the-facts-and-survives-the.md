---
id: 3
type: story
title: "A person's own text stays beside the facts and survives the next run"
parent: epic-pyforge-pipeline-workbench-read-a-project-page-that-nobody-wrote
covers: [PPLWKB-CAP-27, PPLWKB-CAP-10, PPLWKB-CAP-11, E28-L01, E28-L03]
invariants: [INV-7, INV-20, INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/ux-system-pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html]
after: [2]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A person's own text stays beside the facts and survives the next run

## Description

A person writes what a parameter, a dataset or a column means. The text carries the person's name, stays when new runs come, and is what the run form says about that parameter.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a person's text after a new run and of its origin pass; a person writes a text beside a parameter, a dataset or a column, and the page names the person as its origin, with the day (E28-L01); the text stands beside what the code says, and first; after the next run, and after a new commit, the text is still there (E28-L03); from this Story on the run form of `E03` shows a person's text as what a parameter means (PRD `E03` line 1), and the API gives it; a text that holds markup or a script stands as text; writing, changing and taking away a text each leave an audit event; a person without the role that the open question names, or without a grant, is refused with the reason and one next act (INV-7, INV-30); the store keeps the text as a statement with subject, field, value, origin, author, time and status, as `pyforge-pipeline-workbench:AD-38` says; where the registry names a flag for writing a text beside the facts, that call answers `capability_off` while the flag is off; the scan of each console page of this Story, in both themes, finds nothing; the keyboard walk ends; each page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-read-a-project-page-that-nobody-wrote/epic-pyforge-pipeline-workbench-read-a-project-page-that-nobody-wrote.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E28: Read a project page that nobody wrote, lines 1 and 3
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E03: Start a run from a typed form, line 1
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-38`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Exports, Lineage and Meaning
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the state about

## Notes

- Unknown: the product manager says which role may write and change a text beside what the page shows; the designer draws the project page (the Notes of Epic 196)
