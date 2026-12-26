---
id: 1
type: story
title: "Revisit release Watch before any of it is built"
parent: epic-pyforge-pipeline-workbench-watch-a-run-as-it-happens
covers: [PPLWKB-CAP-13]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, docs/dreams/pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/ux-system-pyforge-pipeline-workbench.md]
after: ['178.16']
refined: false
hitl: true
risk: medium
flag-exempt: planning-ledger-only   # a person's act, which changes no code
---

# Revisit release Watch before any of it is built

## Description

A person reads each epic and Story of release Watch against what release Run showed and against the proof that the PRD asks of this stage. What no longer holds is changed or dropped before anything of the release is built.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. This Story adds no test and changes no code, because it is a person's act; a fault that it finds gets a Story of its own, with its test. A dated record stands with the unit's folder `pyforge-pipeline-workbench/` and names the commit that it was read at; it lists each of Epics 182 to 186 and each of their Stories as kept, changed or dropped, with the reason for each change; it gives what release Run showed that bears on them, its figures read as measured at the estate's own load (ruling 35); it says of the proof that the PRD's Releases table asks of Watch, which of Kedro's runners report their nodes, whether a release before has given it, and if none has, that 182.2 makes it before anything else of the release is built; it gives each open question of the five epics its answer, or says that it is still open and who answers it; it names the sketches that the epics name and that the designer redraws (ruling 46); no Story of the release is started before the record is made.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-watch-a-run-as-it-happens/epic-pyforge-pipeline-workbench-watch-a-run-as-it-happens.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Scope and non-goals, the Releases table, the row Watch
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Epic map
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings, rulings 35, 46 and 55
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/ux-system-pyforge-pipeline-workbench.md, Sketches that are behind

## Notes

- It changes tickets and no code. It waits on release Run through 178.16, which publishes it.
- The Stories of this release are drafts until this act is done: the lead session's choice under ruling 69 of the Dream.
- The screen-reader walks of release Run's pages, waived by ruling 109 of the Dream, are due at release Watch, and no Story of this release is written to make them: this act names the Story that does.
