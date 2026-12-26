---
id: 8
type: story
title: "Turning Dagster off leaves its timers paused until a person turns each on"
parent: epic-pyforge-pipeline-workbench-run-a-pipeline-in-dagster
covers: [PPLWKB-CAP-32, PPLWKB-CAP-10, E23-L02]
invariants: [INV-26, INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html]
after: [7]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# Turning Dagster off leaves its timers paused until a person turns each on

## Description

When an administrator turns Dagster off, or a project comes back from it, the timers that Dagster kept are paused. No timer starts here again until a person turns it on.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a part that is turned off with a handed-over timer pass. Before the part goes off, the page names the projects that depend on it; each timer that was handed over then reads `paused`, none fires here, and a person turns each on by itself (E23-L02); turning the part on again turns no timer on; a new run of a project that is set to Dagster is refused with the reason and one next act, and runs nowhere else (INV-26); a run that was going goes on in Dagster and is still recorded; when an owner sets a project back to run here, its timer returns paused; what stops Dagster's own schedule, so that no two clocks start one pipeline, is as the answer to the open question says; each of these acts leaves an audit event; the scan and the keyboard walk of the pages pass; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-run-a-pipeline-in-dagster/epic-pyforge-pipeline-workbench-run-a-pipeline-in-dagster.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E23: Run a pipeline in Dagster, line 2 and Done when
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-26`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Timers
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the state turnoff

## Notes

- Unknown: the architect says what happens to Dagster's own schedule when the part is turned off or a project comes back: the design's sketch has it go on there until someone stops it there, while `pyforge-pipeline-workbench:AD-26` is to keep two clocks off one pipeline and PRD `E23` has a handed-over timer start its pipeline once each time and never twice
