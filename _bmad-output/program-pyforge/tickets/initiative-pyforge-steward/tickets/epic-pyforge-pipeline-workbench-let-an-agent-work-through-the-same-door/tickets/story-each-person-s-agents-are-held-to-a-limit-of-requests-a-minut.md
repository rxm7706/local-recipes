---
id: 7
type: story
title: "Each person's agents are held to a limit of requests a minute"
parent: epic-pyforge-pipeline-workbench-let-an-agent-work-through-the-same-door
covers: [PPLWKB-CAP-25, PPLWKB-CAP-10, E10-L04]
invariants: [INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [2]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# Each person's agents are held to a limit of requests a minute

## Description

The agent door takes only so many requests a minute from all the agents of one person.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the limit, with two agents of one person, pass; the 61st request within a minute from the agents of one person, two agents together, is refused with the reason and one next act, the figure being the PRD's proposal (E10-L04, INV-30); another person's agents go on; the count is kept in the service's database and needs no further service (`pyforge-pipeline-workbench:AD-47`); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-let-an-agent-work-through-the-same-door/epic-pyforge-pipeline-workbench-let-an-agent-work-through-the-same-door.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E10: Let an agent work through the same door, line 4
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-47`
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E05: Give each person the access they need, line 12

## Notes

- Unknown: the product manager says whether calls that an agent makes at the API with its own credential count towards the limit, and how this limit stands beside the limit on run requests of line 12 of `E05`
