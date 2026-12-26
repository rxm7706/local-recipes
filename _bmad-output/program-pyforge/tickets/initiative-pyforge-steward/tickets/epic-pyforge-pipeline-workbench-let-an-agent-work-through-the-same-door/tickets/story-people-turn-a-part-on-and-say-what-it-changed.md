---
id: 12
type: story
title: "People turn a part on and say what it changed"
parent: epic-pyforge-pipeline-workbench-let-an-agent-work-through-the-same-door
covers: [DJKDRO-CAP-21, E10-M2]
okrs: [OKR-13]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: [11]
refined: false
hitl: true
risk: low
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# People turn a part on and say what it changed

## Description

Administrators who have not seen the parts page find it, turn a part on and name one thing that is different. What they manage goes on record.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. This Story adds no test of its own unless a session finds a fault, and each fix made here comes with a test; in watched sessions each person, with no help, finds Parts, turns a part on and names one thing that is different now; the task fails when they expect old runs to change; a signed record with commit, date and result says how many took part, how many passed and whether that is 8 of 10 (OKR-13, band proposed) (E10-M2), and names no person; while the estate is the only user the result is a finding and fails no build; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-let-an-agent-work-through-the-same-door/epic-pyforge-pipeline-workbench-let-an-agent-work-through-the-same-door.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section OKRs, the row OKR-13 and What counts while the estate is the only user
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Testing with Outside People, the last task

## Notes

- Unknown: the operator says who takes part
