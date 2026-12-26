---
id: 18
type: story
title: "An unchanged Kedro pipeline runs in its container and says when it has ended"
parent: epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage
covers: [PPLWKB-CAP-1, TRIAL-R16]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, docs/dreams/pyforge-pipeline-workbench.md]
after: [17]
refined: true
hitl: false
risk: high
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# An unchanged Kedro pipeline runs in its container and says when it has ended

## Description

The runner, a program of the client package, runs a Kedro project that nobody has changed for it, inside the run's container. It tells the service when the pipeline has ended.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the runner on the two releases of Kedro, of its word that the pipeline has ended and of a local package by path pass (this Story's part of `P0-020` and `P1-014`); the sample project that the product ships runs to its end on Kedro 1.9.0 and on the newest 1.x, with no line in it for the product; the word that the pipeline ended comes only after Kedro has finished it, and a node that leaves halfway with exit code zero sends none; Kedro's own usage reporting sends no packet; a credential that the catalog names and nobody has set reaches the project as an empty entry, and the record names it; the record gives the version and digest of the client package that the service brought, beside the digest of the package lock, also when the project's environment holds a copy of its own; `kedro_adapter` is the only module of the client package that imports Kedro, and an import rule holds that; a sample whose lock names a local package by path imports it in a run, and the image holds no installed copy of it (`pyforge-pipeline-workbench:AD-13`); every sample of this Story that tries to reach a host that nobody listed runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included (ruling 78); on the disposable machine, `pixi run test-machine 174.18`, the task of 174.2 in the product's folder, runs every test of this Story and exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E01: Run a pipeline from a page, lines 10, 19 and 20
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-12`, `pyforge-pipeline-workbench:AD-13`, `pyforge-pipeline-workbench:AD-20`, `pyforge-pipeline-workbench:AD-28`, `pyforge-pipeline-workbench:AD-57`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, scenarios `P0-020` and `P1-014`
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings (2026-12-23), rulings 32 and 33

## Notes

- Operator, ruling 33, on the oldest Kedro: "1.9.0 and later"
- `kedro_adapter`, the one module that imports Kedro, begins with 174.15, *A check job says what a project holds, and the service loads none of it*; this Story gives it what a run needs.
- Check beyond the criteria: under Kedro's parallel runner each worker process finds the job's door, because one environment variable holds its path for the whole container (source: `pyforge-pipeline-workbench:AD-19`).
