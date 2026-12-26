---
id: 3
type: story
title: "A run in a terminal reports itself once its project has set an address and a token"
parent: epic-pyforge-pipeline-workbench-record-a-run-started-elsewhere
covers: [PPLWKB-CAP-8, E16-L01, E16-L04, E16-L13]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [2, '174.1']
refined: true
hitl: false
risk: high
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A run in a terminal reports itself once its project has set an address and a token

## Description

A pipeline run in a terminal reports its start, node states, datasets and end through the hook of the client package once the project has set an address and a token, and sends nothing before that. It sends no log text, no error message and no value of a parameter that the project names as sensitive.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of what the hook sends, of what it leaves out and of its silence without an address and a token pass (this Story's part of `P1-002` and `P0-029`); with the address and the token set, a run of a sample project in a terminal leaves one record with its commit, whether the checkout had changes, the lock digest, the pipeline, the values of its parameters, the state of each node, the name, type and location of each dataset without any user or query part, and its end (`pyforge-pipeline-workbench:AD-27`); with neither of the two set, or only one of them, a run on a network that logs every call sends no request; a sample that prints its own secret and fails with it in the message sends the type of the error and the node that raised it, and a search of the database finds no secret, no error message and no log text; of a parameter that the project's settings name as sensitive (proposed) the hook sends the name and not the value, and a search of the database finds no value; under a Dagster translation a node reads done once each output that the catalog names was saved, and failed on its error (`pyforge-pipeline-workbench:AD-27`); the client package needs nothing beyond the standard library and takes Kedro from the project that it runs in (`pyforge-pipeline-workbench:AD-28`); no file that the sample project tracks holds the token, which the run takes from outside them (PRD `E16` line 10); `pixi run test 177.3`, the task of 174.1 in the product's folder, exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-record-a-run-started-elsewhere/epic-pyforge-pipeline-workbench-record-a-run-started-elsewhere.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E16: Record a run started elsewhere, lines 1, 4 and 13
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-14`, `pyforge-pipeline-workbench:AD-27`, `pyforge-pipeline-workbench:AD-28` and `pyforge-pipeline-workbench:AD-57`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, scenarios P1-002 and P0-029
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings, ruling 50

## Notes

- Operator, ruling 50: "Hook sends own events".
- Check beyond the criteria: of the client package, only the module `kedro_adapter` imports Kedro (source: `pyforge-pipeline-workbench:AD-57`). Its first form comes with whichever of this Story and 174.15, *A check job says what a project holds, and the service loads none of it*, is built first.
