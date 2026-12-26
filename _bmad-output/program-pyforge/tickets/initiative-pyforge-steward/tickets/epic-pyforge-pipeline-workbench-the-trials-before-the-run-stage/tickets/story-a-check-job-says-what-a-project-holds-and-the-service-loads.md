---
id: 15
type: story
title: "A check job says what a project holds, and the service loads none of it"
parent: epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage
covers: [PPLWKB-CAP-1, TRIAL-R13]
invariants: [INV-1]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [14]
refined: true
hitl: false
risk: medium
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A check job says what a project holds, and the service loads none of it

## Description

A check job reads a project's pipelines, parameters and datasets in the project's own environment, and hands the service two documents that say what it found. No process of the service loads Kedro or the project's code for that.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the check job, of its two documents and of its time limit pass (this Story's part of `P0-024` and `P1-033`); for a sample project the job returns a snapshot with its pipelines, nodes, datasets and parameters, and for one pipeline a plan with each dataset that it reads or writes, its path and whether the commit holds that path; both hold to `snapshot.schema.json` and `plan.schema.json`, and a document that breaks its schema or is too large is refused; a sample project whose import writes a marker leaves it in the container only, and the list of loaded modules of each service process names neither Kedro nor that project (INV-1); a project whose reading never ends is ended at its time limit, and the job behind it then runs; a second check of the same project at the same commit, with the same settings, starts no new job; the record of each check job gives the most memory that it used; the job reads the project through `kedro_adapter`, the one module of the client package that imports Kedro, whose first form this Story writes unless 177.3 was built before it, from the service's own copy of the package, mounted read-only, and it finds the local packages that the lock names by path on the import path, with none of them installed (`pyforge-pipeline-workbench:AD-13`, `pyforge-pipeline-workbench:AD-28`, `pyforge-pipeline-workbench:AD-57`); the snapshot holds the edges of the graph and the type of each dataset, the plan the credentials that each dataset names, and a check job runs in the short lane with 1 GB of memory, one job at a time (`pyforge-pipeline-workbench:AD-14`, `pyforge-pipeline-workbench:AD-22`); a sample project whose pipeline, node, dataset and parameter names hold a NUL byte, bytes that are no valid UTF-8 and the codes that colour or move a terminal gives a snapshot and a plan that hold each name cleaned as `pyforge-pipeline-workbench:AD-23` says, and none raw; `pixi run test 174.15`, the task of 174.1 in the product's folder, exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E01: Run a pipeline from a page, line 3; and section Invariants, INV-1
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-6`, `pyforge-pipeline-workbench:AD-13`, `pyforge-pipeline-workbench:AD-14`, `pyforge-pipeline-workbench:AD-22`, `pyforge-pipeline-workbench:AD-28`, `pyforge-pipeline-workbench:AD-57`, `pyforge-pipeline-workbench:AD-61`, section What must be proved first, *The reference run*, and section Contract index
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, scenarios `P0-024` and `P1-033`; and section QA Infrastructure Setup (Pre-Implementation), *Hostile-project suite*, cases `import-marker` and `slow-check`
