---
id: 2
type: story
title: "A reviewer exports a run as one file of its record, events and package list"
parent: epic-pyforge-pipeline-workbench-export-a-run-as-evidence
covers: [DJKDRO-CAP-22, DJKDRO-CAP-10, E08-L01]
invariants: [INV-7, INV-27, INV-31]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/pyforge-pipeline-workbench-handoff.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html]
after: [1]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A reviewer exports a run as one file of its record, events and package list

## Description

From a run's receipt a person who may read it makes one bundle that holds the run record, its OpenLineage events, the list of the environment's packages and a digest of each part. The service builds it from only what that person may read.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the export document, of the parts of a bundle, of a refused export and of its audit event pass (this Story's part of `P1-020` and `P2-001`); from a receipt, Export opens a page that lists what the bundle holds and each format, and one press makes one ZIP file with the run record, as JSON and as a page to print, the OpenLineage events made from the record, the CycloneDX list of the environment's packages and `SHA256SUMS`, whose digests `sha256sum` confirms (E08-L01); the supervisor builds the export document with only what the asker may read, and an `export` job with no network and no project code renders it (`pyforge-pipeline-workbench:AD-49`); the first page of the bundle names the runs and dataset versions that it was made from (INV-27); the export leaves one audit event that says who and when, and the file is kept for 24 hours for the person who asked (`pyforge-pipeline-workbench:AD-49`); a person without a grant on the project, whom the suite makes, is refused by the page and through the API, as for a thing that does not exist (INV-7); the same bundle is made through the API (INV-22); where the registry names a flag for the export, that call answers `capability_off` while the flag is off, and no control for it is shown; the scan of each page of this Story, in both themes, finds nothing; the keyboard walk ends; each page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-export-a-run-as-evidence/epic-pyforge-pipeline-workbench-export-a-run-as-evidence.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E08: Export a run as evidence, line 1
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-27
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-37`, `pyforge-pipeline-workbench:AD-49`, `pyforge-pipeline-workbench:AD-50`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, rows P1-020 and P2-001
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/pyforge-pipeline-workbench-handoff.md, section Prove: E08, E06
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Information Architecture, the row Export, and section Exports, Lineage and Meaning
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the state evidence

## Notes

- Unknown: the product manager says which project role may export a run's bundle: line 4 of `E05` speaks of who may see a dataset and says nothing of a run
- The designer redraws the sketch of the export page when this epic is taken up (ruling 46).
