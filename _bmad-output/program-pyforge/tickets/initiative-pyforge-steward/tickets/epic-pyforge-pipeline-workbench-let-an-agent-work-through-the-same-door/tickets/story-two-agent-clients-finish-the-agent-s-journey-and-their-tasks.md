---
id: 10
type: story
title: "Two agent clients finish the agent's journey, and their tasks are counted"
parent: epic-pyforge-pipeline-workbench-let-an-agent-work-through-the-same-door
covers: [DJKDRO-CAP-25, E10-M1, E10-R01]
okrs: [OKR-9]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [4, 5, 6, 7]
refined: false
hitl: true
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# Two agent clients finish the agent's journey, and their tasks are counted

## Description

Two different agent clients go through the agent's journey of the PRD, with a person giving the approvals, and the number of its ten tasks that each finishes goes on record.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. This Story adds no test of its own unless the trial finds a fault, and each fix made here comes with a test; two different agent clients each finish the agent's journey of the PRD, with a person giving the approvals, and the record of the run names both the agent and its person (E10-R01); a scripted trial counts, for each client, how many of the ten tasks under `E10` it finishes through the agent door alone (E10-M1); the count stands on record with commit, date and client beside the bands of OKR-9 (proposed); the trial's project holds invented data and no secret, its service runs on the virtual machine, marked disposable, and no client is started without the operator's word, since it starts a model session outside the product; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-let-an-agent-work-through-the-same-door/epic-pyforge-pipeline-workbench-let-an-agent-work-through-the-same-door.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E10: Let an agent work through the same door, Done when and the ten tasks
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section OKRs, the row OKR-9
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Journeys, Ana's agent asks

## Notes

- Unknown: the operator says which two agent clients are used and gives the word to start them
