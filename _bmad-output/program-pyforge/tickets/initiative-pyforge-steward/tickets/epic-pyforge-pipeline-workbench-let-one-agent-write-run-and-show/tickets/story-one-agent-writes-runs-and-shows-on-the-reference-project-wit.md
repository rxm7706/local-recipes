---
id: 4
type: story
title: "One agent writes, runs and shows on the reference project, with two agent clients"
parent: epic-pyforge-pipeline-workbench-let-one-agent-write-run-and-show
covers: [DJKDRO-CAP-30, E26-L02, E26-M1]
okrs: [OKR-9]
invariants: [INV-10]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, .claude/docs/kedro-ecosystem-knowledge-base.md, docs/reference/library-llms-full.md]
after: [3, '198.8']
refined: false
hitl: true
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# One agent writes, runs and shows on the reference project, with two agent clients

## Description

From a written request, one agent writes a pipeline as a pull request on the reference project, asks for its run, waits for a person and shows the result on the dashboard, once with each of two agent clients.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. This Story adds no test of its own unless the trial finds a fault, and each fault is fixed here and gets a test; before any agent session starts and before any pull request is opened, the operator has asked for it; with each of the two agent clients of `E10`, one agent goes from the written request to the result on a dashboard (E26-L02); the only acts by a person are the merge and the approval, and the record lists every act with who did it; no token and no person's own address stands in the pull request or in the files that the agent wrote; the record stands with the release, and says for each client what it did and where it stopped; each later release runs the same scripted trial with both clients before it is made, and a release whose record does not show the path completed with each of them is not made (E26-L02); the count of the ten agent tasks of `E10` stands beside the bands of OKR-9 (proposed) (E26-M1); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-let-one-agent-write-run-and-show/epic-pyforge-pipeline-workbench-let-one-agent-write-run-and-show.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E26: Let one agent write, run and show, line 2 and *Done when*
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section OKRs, OKR-9
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E10: Let an agent work through the same door, the ten tasks
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings (2026-12-23), ruling 15

## Notes

- Unknown: the owner of `E10` names the two agent clients
