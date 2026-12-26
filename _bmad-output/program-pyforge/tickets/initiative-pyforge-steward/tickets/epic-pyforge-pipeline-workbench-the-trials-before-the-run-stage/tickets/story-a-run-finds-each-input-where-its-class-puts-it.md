---
id: 19
type: story
title: "A run finds each input where its class puts it"
parent: epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage
covers: [DJKDRO-CAP-1, TRIAL-R17]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [18]
refined: true
hitl: false
risk: high
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A run finds each input where its class puts it

## Description

A run finds each dataset that it reads where the dataset's class puts it: the commit's own file, the pinned version, the newest version at the claim, or the outside source. A file comes with its modification time and with the marker files beside it.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the way in of each class of dataset, with its time and its markers, pass (this Story's part of `P0-025`); a sample reads one dataset of each class but the class for rows, which comes with `E04`; the digest of a kept file inside the container equals the one in the ledger, and the record names the version; a file that the commit holds is the commit's own, and the record names it under the commit; a carried dataset and a cache come in their newest version at the claim, and where none exists the run starts without it and the record names it as absent; a dataset of the class *Outside* gives what its source answers, and the record marks it as unpinned; each file has the modification time with which it was stored, and a marker such as `prices.parquet.staleness.json` stands beside its file; a kept file that the run needs and that has no version refuses the run, and the refusal names the dataset, the reason and one next act (INV-30); a scripted door that hands out another archive or another file than the orders name makes the run fail before project code starts; `pixi run test 174.19`, the task of 174.1 in the product's folder, exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E19: Keep the files a run reads and writes, lines 2, 9 and 10
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-11`, `pyforge-pipeline-workbench:AD-15`, `pyforge-pipeline-workbench:AD-21`, `pyforge-pipeline-workbench:AD-31`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, scenario `P0-025`

## Notes

- Files come with their modification times and the markers beside them, because projects judge by these whether a file is fresh (`pyforge-pipeline-workbench:AD-21`).
- A file of the commit is recorded under the commit (PRD `E19` line 9). It is not marked unpinned (ruling 97), and 178.2 rests on it.
- Stories of other epics that this one names: 178.2, *A run finds the fixed version of each input at its usual path*.
- Check beyond the criteria: a file beside a dataset that another entry of the catalog names is not taken along as its marker (source: `pyforge-pipeline-workbench:AD-21`).
- The path of a dataset is read from the fields `filepath`, `path` and `filename` of its catalog entry, in that order, at any depth, and entries that lead to the same path are one dataset. That holds until the reference run answers it (ruling 98).
