---
id: 5
type: story
title: "A finished run reads as a receipt of all that it was given"
parent: epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page
covers: [PPLWKB-CAP-5, PPLWKB-CAP-11, E01-L12, E01-L19, E01-L20]
invariants: [INV-3, INV-9, INV-19]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/mockups/receipt.html]
after: [4, '175.10']
refined: true
hitl: false
risk: medium
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A finished run reads as a receipt of all that it was given

## Description

A person who opens an ended run reads its receipt: who asked, the commit, package lock, parameters and inputs that it was given, and how it ended. The receipt also names each credential that was empty, the client package that the service added, and the time to the first node.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the receipt, of what it holds and of the comparison of its images pass (this Story's part of `P0-004`, `P1-014`, `P2-003`, `P2-004` and `P3-002`); the receipt of an ended run gives who asked and by which way in, the whole commit id, the digest of the package lock, the pipeline and the Kedro configuration, the effective parameters, each input with its version, under the commit or as unpinned, whichever the record has, what the run wrote and how and when it ended, each as the run record holds it; the record holds the time from leaving the queue to the first node, and the receipt shows it; `seed_gaps`, whose catalog names credentials that nobody has set, starts with an empty entry for each, and the receipt names them; the receipt gives the version and the digest of the client package beside the package lock, for a project on Kedro 1.9.0 and for one on the newest 1.x; a sample that reads one file and writes another outside the store has both datasets marked as unpinned (INV-3); each fact is marked as observed or reported by the service, the failed node of a run made here among the reported ones, and a request that tries to set who asked, a state, a time or a result is rejected (INV-9, INV-24); a run that succeeded, one that failed and one that was lost show the words and shapes that `EXPERIENCE.md` gives, and a question of the receipt without an answer says so; a person without a grant on the project gets the same page as for a run that does not exist; the closed record validates against `run-record.schema.json`, its digest covers a digest of each field, and the guide says what cannot be removed from a record; the images of the receipt in both themes, at the widths that the test design names, are compared with the accepted ones, a planted change of a token or of the layout makes the comparison fail, and a difference stays failed until a person accepts it, and the review of this Story looks at each first image before it stands; on a trial install the receipt of a run made here and the page of a reported one each say that the runs of this install are less separated from the service, and the record of a reported run, as the API gives it, says that it was made on a trial install; `pixi run test 176.5`, the task of 174.1 in the product's folder, exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there; the scan of the page, in both themes, finds nothing; the keyboard walk ends with every step of the page done (INV-19); the page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page/epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E01: Run a pipeline from a page, lines 12, 19 and 20, and section Invariants, INV-3 and INV-24
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Invariants and decisions, `pyforge-pipeline-workbench:AD-12`, `pyforge-pipeline-workbench:AD-17`, `pyforge-pipeline-workbench:AD-18`, `pyforge-pipeline-workbench:AD-21`, `pyforge-pipeline-workbench:AD-28`, `pyforge-pipeline-workbench:AD-50` and `pyforge-pipeline-workbench:AD-57`, and section Contract index
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, `P0-004`, `P1-014`, `P2-003`, `P2-004` and `P3-002`, and section NFR Test Coverage Plan, Interface and access
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, sections Components and Print
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, sections State Patterns and Read a finished run as a receipt
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/mockups/receipt.html, states `succeeded`, `failed`, `lost` and `noaccess`

## Notes

- Of `P3-002` it compares the images of the receipt, the one of the design's five moments that `E01` builds: the typed form is `E03`, and the graph with its log is `E02`.
