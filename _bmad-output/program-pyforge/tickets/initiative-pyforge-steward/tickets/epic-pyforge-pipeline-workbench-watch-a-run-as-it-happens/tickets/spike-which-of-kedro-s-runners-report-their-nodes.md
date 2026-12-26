---
id: 2
type: spike
title: "Which of Kedro's runners report their nodes?"
parent: epic-pyforge-pipeline-workbench-watch-a-run-as-it-happens
covers: [PPLWKB-CAP-13, E02-L05]
invariants: [INV-24]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [1]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# Which of Kedro's runners report their nodes?

## Description

One sample pipeline runs under Kedro's sequential, thread and parallel runners, and a file says for each runner whether every node's true state could be heard. The result decides whether the line on the runners and the spine's way of hearing a saved node both stand.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. It adds no test of the product: the file is the measurement, and a runner that fails is an answer and no failing test. `node-states.md`, in `trials/` of the unit's folder `pyforge-pipeline-workbench/`, has one line for each of the sequential, thread and parallel runners on Kedro 1.9.0 and on the newest 1.x; each line says whether each node's start, save, success and failure was heard, for a node whose save fails, for a generator node and with Kedro's own logger turned down; a node whose save fails is heard as done under no runner; the file tries both private places that `pyforge-pipeline-workbench:AD-20` names, says which one hears every finished node and names it as the one to build on; for a runner that fails, it says whether the mechanism of `pyforge-pipeline-workbench:AD-20` or `E02` line 5 changes, as the test design says; the parallel runner is tried first; the measurement runs from the installed packages; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-watch-a-run-as-it-happens/epic-pyforge-pipeline-workbench-watch-a-run-as-it-happens.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E02: Watch a run as it happens, line 5
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-20`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-57`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Dependencies & Test Blockers, the row on node states under Kedro's runners
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Explicitly deferred decisions, the row on the two private places

## Notes

- Unknown: the architect says which of the two private places is used if the store trial, which the spine names as the time to decide it, has not yet run
- The test design has this proof before release Watch; the spine's deferred table waits for the store trial, which comes before `E04`. The entries follow the PRD.
