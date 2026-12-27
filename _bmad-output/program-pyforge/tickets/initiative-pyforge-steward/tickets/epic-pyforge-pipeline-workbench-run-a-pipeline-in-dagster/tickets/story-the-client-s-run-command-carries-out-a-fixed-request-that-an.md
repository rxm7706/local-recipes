---
id: 3
type: story
title: "The client's run command carries out a fixed request that another system hands it"
parent: epic-pyforge-pipeline-workbench-run-a-pipeline-in-dagster
covers: [PPLWKB-CAP-32, E23-R01]
invariants: [INV-24]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md]
after: [1]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# The client's run command carries out a fixed request that another system hands it

## Description

A task of an orchestrator calls the client's run command with a dispatch id. The command reads the fixed request, loads the pinned versions, runs the pipeline and reports it, and it cannot save to the store.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the run command pass against a real PostgreSQL. Given a dispatch id and a token, the client's `run` command reads the fixed request, runs the whole run of its pipeline with its parameters and loads the pinned version of each input (E23-R01); it cannot save to the store, and what a pipeline with a store dataset among its outputs then does is as the answer to the open question says; its reports are grouped by the dispatch id, so that several processes make one run; each fact that it sends is marked as reported (INV-24); a token that is wrong, ended or of another project is refused; a dispatch id that the service did not give makes no run; the command reports how the run ended, when the pipeline raises too; it is pure Python and needs only the standard library, as the client package does (`pyforge-pipeline-workbench:AD-28`); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-run-a-pipeline-in-dagster/epic-pyforge-pipeline-workbench-run-a-pipeline-in-dagster.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E23: Run a pipeline in Dagster, Delivers
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E16: Record a run started elsewhere
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-26`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-27`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-28`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-29`
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings, ruling 15

## Notes

- Unknown: the architect says which token the command uses and how it reaches the orchestrator's environment, and how that environment gets the code, the packages and the project's secrets; the architect says whether a handed-over run may save to the store: `pyforge-pipeline-workbench:AD-26` says that it cannot, and PRD `E23` says nothing of a pipeline with a store dataset (PRD `E04` line 17 stops such a run outside the product)
- Needs the client package and the record of a reported run of `E16`.
