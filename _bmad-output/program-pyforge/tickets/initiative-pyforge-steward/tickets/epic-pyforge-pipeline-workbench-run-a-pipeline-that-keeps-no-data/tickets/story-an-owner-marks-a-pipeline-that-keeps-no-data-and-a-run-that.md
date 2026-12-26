---
id: 3
type: story
title: "An owner marks a pipeline that keeps no data, and a run that would write elsewhere is refused"
parent: epic-pyforge-pipeline-workbench-run-a-pipeline-that-keeps-no-data
covers: [PPLWKB-CAP-31, PPLWKB-CAP-10, PPLWKB-CAP-11, E31-L04]
invariants: [INV-19, INV-30, INV-31]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html]
after: [1]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# An owner marks a pipeline that keeps no data, and a run that would write elsewhere is refused

## Description

A project owner marks a pipeline as one that keeps no data, and every run of it carries that mark. A run of it that would write to a place outside its session, which the owner has not allowed, is refused before it starts.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the mark, of the refusal and of the tag pass. An owner sets and clears the mark on a pipeline, in project settings and through the API, each change leaves an audit event, and anyone who is no owner is refused by every way in; the tag 'Keeps no data' stands on the pipeline, on its form, on each of its runs and, where it has one, on its timer; the fixed request of such a run says that it keeps no data; only the product's own container executes it, and no other place takes it (`pyforge-pipeline-workbench:AD-39`); a pipeline that writes to a place outside the session which its owner has not allowed by name is refused before it starts, and no container of a run is made (E31-L04); the sample of that refusal is a pipeline that writes to a store dataset, as the PRD's check has it, and it starts once the owner has allowed that dataset by name; the refusal names the dataset and one next act, on the page and in the API's answer (INV-30); where the registry names a flag for marking a pipeline or for running one that keeps no data, that call answers `capability_off` while the flag is off; the scan of each page, in both themes, finds nothing and the keyboard walk ends; each page works with scripts off, live updates excepted, and no request leaves for another origin; the build check on the tokens passes; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-run-a-pipeline-that-keeps-no-data/epic-pyforge-pipeline-workbench-run-a-pipeline-that-keeps-no-data.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E31: Run a pipeline that keeps no data, line 4
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-39`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-67`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Runs That Keep No Data
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings, ruling 17

## Notes

- Unknown: the architect says which outputs count as outside the session: the PRD's check names a store dataset, while `pyforge-pipeline-workbench:AD-67` has the run save rows and kept files through its door into the private lake; the architect says what stops a write that no entry of the catalog names
