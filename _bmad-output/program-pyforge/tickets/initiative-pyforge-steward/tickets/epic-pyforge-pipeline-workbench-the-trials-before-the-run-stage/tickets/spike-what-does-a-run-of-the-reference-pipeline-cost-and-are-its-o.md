---
id: 29
type: spike
title: "What does a run of the reference pipeline cost, and are its outputs equal?"
parent: epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage
covers: [DJKDRO-CAP-1, TRIAL-R22, TRIAL-R24]
okrs: [OKR-10]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, docs/dreams/pyforge-pipeline-workbench.md, src/shared/packages/pyforge-atlas/conf/base/catalog.yml]
after: [27, 33]
refined: true
hitl: true
risk: high
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
---

# What does a run of the reference pipeline cost, and are its outputs equal?

## Description

A series of runs of `seed_gaps` says whether its outputs equal those of a run on the host, and how long a run takes from its claim to its first node. A person starts the series by hand on the virtual machine.

## Requirements

Verify: It adds no test: the file is the measurement, and a row that misses its bar is an answer and no failing test. `reference-run.md`, in `evidence/trials/` of the product's folder, has one line for each row of the reference run, which says pass or fail by the pass line of the test design, gives the measurement and, where it failed, names the decision that falls and what takes its place; it reports one cold run from the request to a closed record, one with a source cut off, one with Kedro's logger at `WARNING`, and 20 warm runs; for each warm run it gives the times of claim, creation, acknowledgement, project load and first node, and for all of them the time from claim to first node at the 95th percentile, beside the bar of 10 seconds (proposed) and the 60 seconds over which ruling 10 goes back to the operator; for each output of `seed_gaps` it says that it equals the one of the host run on the same recorded answers, or gives the cause of the difference (OKR-10, band proposed), and that nodes and catalog have no changed line; it gives the most memory that each `check` job used, the disk that each run used, and the time from a request for a commit that was already read to `queued`; the run with a source cut off names the host that it could not reach; the file names the commit of the reference project, and the commit and the lock digest of the release under test, which the root step installed before the first run, and it names no person and no machine; the four input files that other pipelines write were imported by command before the first run, and none was put in by hand (`pyforge-pipeline-workbench:AD-64`); the file gives for each row the paths of the folder that it rests on, the operator commits it (ruling 113), and `pixi run check-record evidence/trials/reference-run.md --rows`, the command of 174.33, exits 0, which it does only when each row has a result; a row without one makes it exit with another code

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E01: Run a pipeline from a page, line 12; section OKRs, OKR-10; and section Scope and non-goals, *First, the trials*
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section What must be proved first, *The reference run*, section Structural seed and operations, *The reference project*, and `pyforge-pipeline-workbench:AD-11`, `pyforge-pipeline-workbench:AD-13`, `pyforge-pipeline-workbench:AD-15`, `pyforge-pipeline-workbench:AD-20`, `pyforge-pipeline-workbench:AD-21`, `pyforge-pipeline-workbench:AD-22`, `pyforge-pipeline-workbench:AD-31`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Dependencies & Test Blockers, *The trials: pass line, fail line, what falls*, *Reference run*; scenarios `P1-001` and `P2-003`; and gate `QG-008`
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings (2026-12-23), rulings 10, 35, 48, 51 and 59

## Notes

- Unknown: The operator says who runs the series on the virtual machine, and signs its file.
- Operator, ruling 59, on how the trials run: "By hand until private home"
- It begins with another run of the root step of 174.23, *The root step starts each part of the service under an account of its own*, with the release under test.
- The spine has the reference run on the machine of 16 GB, which is the virtual machine.
- Check beyond the criteria: the file says how the runner found the source folder of a local package, and which fields of a catalog entry counted as its path, with what it found for the two entries of the reference project that name a second path, `pypi_json_raw` with `mapping_filepath` and `catalog_index_raw` with both `filepath` and `path`. The spine puts both off until the reference run ends (source: the spine, section Explicitly deferred decisions).
- The reference project keeps DuckDB 2.0.1 with Ibis 12.0.0, as its floors and the lock have them, and nothing changes for the trials (ruling 104).
