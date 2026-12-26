---
id: 7
type: story
title: "A handed-over timer fires here until Dagster confirms its own schedule"
parent: epic-pyforge-pipeline-workbench-run-a-pipeline-in-dagster
covers: [PPLWKB-CAP-32, E23-L01]
invariants: [INV-24, INV-25, INV-26]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html]
after: [4]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A handed-over timer fires here until Dagster confirms its own schedule

## Description

When a project moves to Dagster, its timers move too. The product keeps firing a timer until Dagster confirms its own schedule, so that no start is lost and none is doubled.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the hand-over of a timer pass, against a real Dagster. When an owner picks Dagster for a project that has a timer, the product keeps firing it until Dagster confirms its own schedule, and only then marks it as handed over (E23-L01); where the hand-over fails or its answer is lost, no start is lost and none is doubled; each scheduled time has one start before, at and after the confirmation; the timer's row says that Dagster keeps it, gives the next time as Dagster tells it and links there; the record of a run that Dagster's schedule started says that the rights of the moment of the start were not those of this product's timer (INV-25); a sample that stops Dagster in the middle of a hand-over runs on the virtual machine, marked disposable, and never on the workstation; the scan and the keyboard walk of the timers page pass; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-run-a-pipeline-in-dagster/epic-pyforge-pipeline-workbench-run-a-pipeline-in-dagster.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E23: Run a pipeline in Dagster, line 1 and Done when
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E18: Start a pipeline on a timer
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-26`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-25`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Timers
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings, ruling 18

## Notes

- Unknown: the architect says how a timer's schedule is made in Dagster (spine, Explicitly deferred decisions); the architect says how a run that Dagster's own schedule starts gets its fixed request, its dispatch id and its permission check
- Needs the timer of `E18`, which the wait on Story 192.11 holds.
