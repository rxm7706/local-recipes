---
id: 4
type: story
title: "The run record keeps each node's state under every runner"
parent: epic-pyforge-pipeline-workbench-watch-a-run-as-it-happens
covers: [DJKDRO-CAP-13, E02-L01, E02-L05]
invariants: [INV-7, INV-24]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: [2, '176.4', '176.9', '176.10']
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# The run record keeps each node's state under every runner

## Description

While a run goes on, the service records when each node starts, saves, ends or fails, and marks it as reported. A node whose save fails is never recorded as done.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of node states under the three runners, of a failing save and of a generator node pass (this Story's part of `P1-008`); for one sample under the sequential, thread and parallel runners the record gives each node's true state while the run goes on and after it (E02-L05); a node is recorded as running, then saving, and done only when Kedro's runner has finished it, and a node whose save fails is never done; a node that sent no signal reads not reported until the pipeline has ended well, and then done; after a failed, stopped, cancelled or lost run each node reads as `EXPERIENCE.md` names it under *A node*; under a runner that reports no nodes every node reads not reported and no progress figure is given; each node state is marked reported (INV-24); the states are read through the API by a registered operation, and a person without a grant on the project is refused (INV-7); `run-event.schema.json` and `run-record.schema.json` change with them; a runner that 182.2 failed is handled as the spike's file says; every sample of this Story that kills a run runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included, until the operator says otherwise (the Notes of Epic 174); where the registry names a flag for reading node states, that call answers `capability_off` while the flag is off; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-watch-a-run-as-it-happens/epic-pyforge-pipeline-workbench-watch-a-run-as-it-happens.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E02: Watch a run as it happens, lines 1 and 5
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-20`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-18`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Contract index, the row on run events and the run record
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section State Patterns, A node
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, row P1-008

## Notes

- Unknown: the architect says how a run made here is told which of Kedro's runners to use; no source says
- Stories of other epics that this one names: 176.4, *A run's page gives its state, the step that goes on and its stored log*, which records the node that failed and no other node state.
