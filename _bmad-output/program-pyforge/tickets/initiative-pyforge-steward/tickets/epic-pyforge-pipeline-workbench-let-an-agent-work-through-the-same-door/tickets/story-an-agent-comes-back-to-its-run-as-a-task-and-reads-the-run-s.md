---
id: 5
type: story
title: "An agent comes back to its run as a task and reads the run's state"
parent: epic-pyforge-pipeline-workbench-let-an-agent-work-through-the-same-door
covers: [DJKDRO-CAP-25, E10-L01.2, E10-L07, E10-L08, E10-R01]
invariants: [INV-6, INV-9]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [4]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# An agent comes back to its run as a task and reads the run's state

## Description

Each run that an agent asks for is a task that it can leave and come back to. It reads the run's own state beside the task's state, and can cancel its own run.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests with the protocol's test client, with one run in each end state, pass; each run that the agent door answers about is presented as a task of the protocol's tasks extension (E10-L01.2); the answer gives the run's own state beside the task's state, for a run in each end state (E10-L08); an agent leaves while its run waits, comes back and finds it waiting, going on or ended with the versions that it wrote (E10-R01); the agent cancels its own run, and cancels no run that its person may not cancel; a person ends the agent's access while a run goes on, and the agent's next call is refused (E10-L07); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-let-an-agent-work-through-the-same-door/epic-pyforge-pipeline-workbench-let-an-agent-work-through-the-same-door.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E10: Let an agent work through the same door, lines 1, 7 and 8
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Shared nouns and seams, the states of a run
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-17`, `pyforge-pipeline-workbench:AD-48`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Explicitly deferred decisions, the row E10

## Notes

- Unknown: the architect says how the states of a run map to the states of a task (spine, *Explicitly deferred decisions*); the product manager says what becomes of a run that waits or goes on when its agent's access ends
