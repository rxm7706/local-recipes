---
id: 2
type: story
title: "A run leaves as a workbook that names its source"
parent: epic-pyforge-pipeline-workbench-take-a-run-away-as-a-workbook-or-a-deck
covers: [DJKDRO-CAP-26, DJKDRO-CAP-10, DJKDRO-CAP-11, E27-L04]
invariants: [INV-17, INV-19, INV-20, INV-24, INV-25, INV-26, INV-27, INV-30, INV-31]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/ux-system-pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html]
after: [1]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A run leaves as a workbook that names its source

## Description

A person presses Export on a run and takes away a workbook that prints, on every sheet, which run and which dataset versions it was made from. It is made in a container that reaches nothing.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the Export button on a run, of the `export` job and of the printed source pass; Export on a run offers a workbook; the service builds an export document from the record, and the exporter makes the file from it in an `export` job on the tool image, with no network and no project code (E27-L04); a sample exporter that calls out reaches nothing, and the person is told that the export failed, with the reason and one next act (E27-L04, INV-30); every sheet prints the stamp where a reader sees it: run ids, version ids and digests, the record digest, who exported and when, the marks and an address to check it (INV-27); the stamp stands as printed text in cells, so that a test that drops custom properties, hidden sheets and notes from the file still finds it; a fact that was only reported is printed as reported (INV-24); a detached signature over the file's digest goes with the export, made and checked as the answer to the open question on its key says; the file is offered for as long as `pyforge-pipeline-workbench:AD-49` says, to the person who asked and to nobody else; the export leaves an audit event that names the person and the run; the exporter stands behind the extension point for what leaves the product, states its flag and what it weakens, and a chosen exporter that does not answer refuses the export and names it (INV-25, INV-26); where the registry names a flag for exporting a workbook, that call answers `capability_off` while the flag is off; every sample of this Story that calls out from a job runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included; the scan of each console page of this Story, in both themes, finds nothing; the keyboard walk ends; each page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-take-a-run-away-as-a-workbook-or-a-deck/epic-pyforge-pipeline-workbench-take-a-run-away-as-a-workbook-or-a-deck.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E27: Take a run away as a workbook or a deck, line 4
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-24, INV-25, INV-26 and INV-27
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-7`, `pyforge-pipeline-workbench:AD-9`, `pyforge-pipeline-workbench:AD-49`, `pyforge-pipeline-workbench:AD-68`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Exports, Lineage and Meaning
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, section Components, *Source line*
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the state export

## Notes

- Unknown: the architect says which key signs an export and how a holder of the file checks the signature; the designer draws the page and the files of this Story (the Notes of Epic 195)
