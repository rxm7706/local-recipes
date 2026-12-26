---
id: 3
type: story
title: "A sample agent takes a new pipeline from its merge to a dashboard through the door"
parent: epic-pyforge-pipeline-workbench-let-one-agent-write-run-and-show
covers: [DJKDRO-CAP-30, DJKDRO-CAP-10]
invariants: [INV-8, INV-10, INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, .claude/docs/kedro-ecosystem-knowledge-base.md, docs/reference/library-llms-full.md]
after: [2, '198.7']
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A sample agent takes a new pipeline from its merge to a dashboard through the door

## Description

On a sample project, a scripted client of the agent door asks for a run of a newly merged pipeline, waits until a person approves, and shows the result on the project's dashboard.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The test of the whole path on a sample project passes; a pipeline that a commit adds to a listed branch of a sample repository is listed to the client through the agent door, and the client asks for its run; the run waits; a person of the test database approves it in the console, and the client cannot approve it by any way in (INV-10); the client comes back, reads how the run ended and what it wrote, and gives its person the way to the project's dashboard, which shows the result to a person with a grant; the record names both the agent and its person; each refusal on the way gives the client the reason and one next act (INV-30); looking at the dashboard apart, the only acts by a person in the test are the merge and the approval; every sample of this Story that serves a sample git host or runs a sample dashboard runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-let-one-agent-write-run-and-show/epic-pyforge-pipeline-workbench-let-one-agent-write-run-and-show.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E26: Let one agent write, run and show, *Done when*
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E09: Approve a run before it starts
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E10: Let an agent work through the same door
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-8, INV-10 and INV-30
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-48`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section People and Agents

## Notes

- The agent door is `E10` and the approval is `E09`, both in release Ask.
