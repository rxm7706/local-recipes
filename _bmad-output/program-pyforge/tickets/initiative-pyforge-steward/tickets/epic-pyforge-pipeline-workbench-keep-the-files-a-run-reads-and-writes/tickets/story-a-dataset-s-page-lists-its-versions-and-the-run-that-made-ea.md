---
id: 3
type: story
title: "A dataset's page lists its versions and the run that made each"
parent: epic-pyforge-pipeline-workbench-keep-the-files-a-run-reads-and-writes
covers: [PPLWKB-CAP-9, PPLWKB-CAP-11, E19-L07]
invariants: [INV-13, INV-19, INV-31]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/pyforge-pipeline-workbench-handoff.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/mockups/dataset.html]
after: [1]
refined: true
hitl: false
risk: medium
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A dataset's page lists its versions and the run that made each

## Description

A person reads a project's datasets, the versions of each and the page of one version, and sees which run or upload made it. A kept picture shows on its version's page.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the list of datasets, of a dataset's page and of a version's page, its picture among them, pass (this Story's part of `P0-001` and `P1-023`); the list names the datasets of the project, and a dataset's page shows every name that the catalog gives it (ruling 98) and lists its versions, newest first, each with the run or the upload that made it and when; a version's page says first what wrote it, gives the file's name, size and digest, and leads to that run's record; a node that saves a chart as a PNG picture shows it on its version's page with no dashboard, as an image whose type the service fixes; every other kept file is a download and never a page; a dataset with no version, a search that finds nothing and a person with no access each get the words, shape and actions of the design's state tables; each version in the list names one run or one upload, the one on its one ledger row; `pixi run test 178.3`, the task of 174.1 in the product's folder, exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there; a person can read datasets and versions with every flag off, because reading carries none (ruling 82); the scan of each page of this Story, in both themes, finds nothing; the keyboard walk ends; each page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-keep-the-files-a-run-reads-and-writes/epic-pyforge-pipeline-workbench-keep-the-files-a-run-reads-and-writes.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E19: Keep the files a run reads and writes, line 7
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-13, INV-19 and INV-31
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Invariants and decisions, `pyforge-pipeline-workbench:AD-32`, `pyforge-pipeline-workbench:AD-51`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Consistency conventions, the row Project bytes in a browser
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Capability map, the row E19
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, P0-001 and P1-023
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/pyforge-pipeline-workbench-handoff.md, section Run: E19
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, the tokens and section Components
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Find the run behind a version
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section State Patterns, A kept file and A page
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Accessibility Floor
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/mockups/dataset.html, the states all, one, empty and nothing

## Notes

- The designer redraws the sketches that the epic names when the epic is taken up (ruling 46); until then the text of EXPERIENCE.md wins.
- That a kept file but a PNG is a download is the spine's (*Consistency conventions*) and the PRD's journey of Mirela; no numbered line asks for it.
