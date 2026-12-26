---
id: 1
type: story
title: "A project's page lists its pipelines and parameters, each with its origin"
parent: epic-pyforge-pipeline-workbench-read-a-project-page-that-nobody-wrote
covers: [PPLWKB-CAP-27, PPLWKB-CAP-10, PPLWKB-CAP-11, E28-L01]
invariants: [INV-1, INV-7, INV-22, INV-31]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/ux-system-pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html]
after: ['195.1']
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A project's page lists its pipelines and parameters, each with its origin

## Description

A person who has a grant on a project opens one page that nobody wrote and reads its pipelines and parameters, and for each text which commit or run it came from.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the page of a project, of the origin of each text and of a caller without a grant pass; a project has a page that lists its pipelines, its parameters and what each means where the code says so, and its datasets; it is read from the stored facts when someone opens it, and no file of it is written (`pyforge-pipeline-workbench:AD-53`); each text on the page names its commit or its run (E28-L01); no process of the service loads Kedro or project code to draw the page: a sample project whose import writes a marker file leaves no marker (INV-1); project text stands as text; a project that has no run yet shows what the answer to the open question on it says; a person without a grant gets the same page and status as for a thing that does not exist (INV-7); the API gives what the page gives (INV-22); where the registry names a flag for the project page, that call answers `capability_off` while the flag is off; the scan of each console page of this Story, in both themes, finds nothing; the keyboard walk ends; each page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-read-a-project-page-that-nobody-wrote/epic-pyforge-pipeline-workbench-read-a-project-page-that-nobody-wrote.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E28: Read a project page that nobody wrote, line 1
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-1, INV-7 and INV-22
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-4`, `pyforge-pipeline-workbench:AD-38`, `pyforge-pipeline-workbench:AD-53`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Exports, Lineage and Meaning
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the state about

## Notes

- Unknown: the architect says what the page shows for a project whose commits have not run here; the product manager confirms that the page is read when it is opened, and is not built after a run; the designer draws the project page (the Notes of Epic 196)
