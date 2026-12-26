---
id: 21
type: story
title: "What a run writes is sent, and kept or dropped by its class"
parent: epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage
covers: [DJKDRO-CAP-1, TRIAL-R17]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [19, 20]
refined: true
hitl: false
risk: high
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# What a run writes is sent, and kept or dropped by its class

## Description

What a run writes goes out through its door, and its class says whether it becomes a version, a ledger row for an outside place, or nothing. A run that succeeds holds a version of every kept dataset that it saved, and one that breaks off keeps nothing of an unfinished node.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the way out of each class of dataset, and of a node that did not finish pass (this Story's part of `P0-021`); a run that succeeds leaves one held version of each kept file, carried dataset and cache that it saved, and each names the run; the same holds with Kedro's logger at `WARNING` and with its messages turned off; a run that is killed while a node writes a file keeps no version from that node, and the record names each version that was dropped; until a version is sealed it reads as pending, and no other run can read it; a dataset that the run writes outside the store leaves a ledger row that is marked as unpinned, and no data; a file that belongs to no dataset of the plan goes with the container, and the record lists its name; a version holds the files beside the dataset's path that are named after it, such as `prices.parquet.staleness.json`, each with its modification time, and a save that left no file makes a version that holds none (`pyforge-pipeline-workbench:AD-21`); a save that is sent a second time changes nothing (`pyforge-pipeline-workbench:AD-31`); every sample of this Story that kills a process, a container or a machine runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included; on the disposable machine, `pixi run test-machine 174.21`, the task of 174.2 in the product's folder, runs every test of this Story and exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E19: Keep the files a run reads and writes, lines 4 and 11
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-14`, `pyforge-pipeline-workbench:AD-20`, `pyforge-pipeline-workbench:AD-21`, `pyforge-pipeline-workbench:AD-30`, `pyforge-pipeline-workbench:AD-31`, `pyforge-pipeline-workbench:AD-62`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, scenario `P0-021`

## Notes

- Check beyond the criteria: a dataset that a node saved empty still makes its one version (source: PRD INV-13).
- The path of a dataset is read from the fields `filepath`, `path` and `filename` of its catalog entry, in that order, at any depth, and entries that lead to the same path are one dataset. That holds until the reference run answers it (ruling 98).
