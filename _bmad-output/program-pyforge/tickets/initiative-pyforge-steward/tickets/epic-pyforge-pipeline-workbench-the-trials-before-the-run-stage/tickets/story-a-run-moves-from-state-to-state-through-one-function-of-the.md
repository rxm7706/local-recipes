---
id: 7
type: story
title: "A run moves from state to state through one function of the database"
parent: epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage
covers: [PPLWKB-CAP-1, TRIAL-R05]
invariants: [INV-1]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-architecture.md]
after: [4]
refined: true
hitl: false
risk: high
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A run moves from state to state through one function of the database

## Description

One function of the database moves a run from state to state, and writes who moved it, why and when. The record of a run works without a container and without the run engine, so that a run started elsewhere can stand on it too.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the table of run states and of the marks that the service sets pass (this Story's part of `P0-004`); each move in the spine's table of run states is made from its old state by the component that the table names, and leaves a row with mover, reason and time; any other move is refused and leaves no row, a move out of an end state included; of two callers that move one run out of the same state at once, one succeeds and the other is refused; each group of facts in the record carries `observed` or `reported`, which the service sets, and a caller who tries to set it is refused; the tests of the module `record` pass on reported runs with the module `engine` left out, an import rule refuses `engine` and `gateway` there, and the list of modules of a process that has loaded `record` names neither Kedro nor a project's code (INV-1); `pixi run test 174.7`, the task of 174.1 in the product's folder, exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Shared nouns and seams, the states of a run; and section Invariants, INV-1 and INV-24
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Design paradigm and boundaries, *Run states* and *Module dependencies*, and `pyforge-pipeline-workbench:AD-3`, `pyforge-pipeline-workbench:AD-17`, `pyforge-pipeline-workbench:AD-18`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, scenario `P0-004`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-architecture.md, section Testability Concerns and Architectural Gaps, *Blockers to Fast Feedback*

## Notes

- This is the first form of the module `record`, which never imports the engine (`pyforge-pipeline-workbench:AD-3`). Epic 177 builds on the same record.
- Check beyond the criteria: the record has room for a dispatch id, which the first release keeps for a later orchestrator (source: the spine, section Consistency conventions).
- Of the six seams of `pyforge-pipeline-workbench:AD-72` (ruling 81) this Story needs the one clock, the named failure point at the claim, and the stored time of the claim. Which Story builds which is the product owner's reading.
