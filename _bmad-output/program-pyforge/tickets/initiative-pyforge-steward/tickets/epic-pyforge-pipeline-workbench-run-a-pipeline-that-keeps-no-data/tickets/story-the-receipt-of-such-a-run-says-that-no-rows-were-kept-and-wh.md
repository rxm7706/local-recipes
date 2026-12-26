---
id: 8
type: story
title: "The receipt of such a run says that no rows were kept and what it cannot do"
parent: epic-pyforge-pipeline-workbench-run-a-pipeline-that-keeps-no-data
covers: [PPLWKB-CAP-31, PPLWKB-CAP-11, E31-L05]
invariants: [INV-13, INV-15, INV-19, INV-24, INV-31]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html]
after: [6]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# The receipt of such a run says that no rows were kept and what it cannot do

## Description

After the session, the run's receipt holds the code, the settings, the sources that were read and what came out. It opens with what the product can no longer do for this run, and no row of data is in it.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the receipt and of the ledger rows of such a run pass. The receipt opens with what it cannot do: it cannot repeat the run against sources that have since changed, or compare its rows (E31-L05); it says that no rows were kept, save as the answer to the open question on a dataset written outside the session says, and keeps the fixed request, the times, the state and the sources read; the ledger holds one row for each dataset that the session held, with the state `removed`, and its shape and a fingerprint, or its name alone, as the owner chose (`pyforge-pipeline-workbench:AD-41`); each fingerprint is keyed by a secret of the install, so that the same data gives another fingerprint on another install; what the receipt shows of a source's columns, row count and fingerprint is as the operator's answer says; each fact is marked as observed or reported (INV-24); the API and each export of the run give the same as the page; a search of the record for a marked value of the data finds nothing; the scan of the page, in both themes, finds nothing and the keyboard walk ends; the page works with scripts off, and no request leaves for another origin; the build check on the tokens passes; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-run-a-pipeline-that-keeps-no-data/epic-pyforge-pipeline-workbench-run-a-pipeline-that-keeps-no-data.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E31: Run a pipeline that keeps no data, line 5
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Deferred decisions and risks, What a receipt may say about data that was not kept
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-41`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Runs That Keep No Data
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the state nreceipt

## Notes

- Unknown: the operator says what a receipt may say about data that was not kept (PRD decision table; Dream question 14); the designer says where the sentence on what it cannot do stands, since PRD `E31` line 5 has the receipt open with it and the design keeps the receipt's questions in one order and answers it under 'Can it be repeated'; the product manager, with the architect, says what the receipt and the ledger say of a dataset that the owner allowed the run to write outside its session (`E31`, line 4)
