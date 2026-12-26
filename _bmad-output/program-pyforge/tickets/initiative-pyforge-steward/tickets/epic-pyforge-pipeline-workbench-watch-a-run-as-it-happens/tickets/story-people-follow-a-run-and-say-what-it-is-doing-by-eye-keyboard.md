---
id: 13
type: story
title: "People follow a run and say what it is doing, by eye, keyboard and screen reader"
parent: epic-pyforge-pipeline-workbench-watch-a-run-as-it-happens
covers: [PPLWKB-CAP-11, E02-L08, E02-L09, E02-M3]
okrs: [OKR-13]
invariants: [INV-19]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: [7, 8, 10, 11, 12]
refined: false
hitl: true
risk: medium
flag-exempt: planning-ledger-only   # a person's act, which changes no code
---

# People follow a run and say what it is doing, by eye, keyboard and screen reader

## Description

People walk the pages of this epic by keyboard and by screen reader, and watched people say what a run is doing while it prepares, when it was stopped and when the connection is lost. The record says what they could do.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. This Story adds no test and changes no code, because it is a person's act; a fault that it finds gets a Story of its own, with its test. Walks with NVDA in Firefox and with VoiceOver in Safari (proposed) go through every page of this epic, and one follows a run with the screen reader and the list only and ends with the listener naming the node that failed (E02-L08, E02-L09); a keyboard walk finishes every step, and the scan finds nothing in either theme (INV-19); each walk leaves a signed record with its commit, date, pages and result, and none names a fault that is still open (gate `QG-006`); a signed record of the watched sessions says how many of 10 people told right what a run was doing while preparing, when stopped and when the connection was lost, against 8 of 10 (OKR-13, band proposed, `EXPERIENCE.md`, *Testing with Outside People*); while the estate is the only user, what the sessions show is a finding and fails no build.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-watch-a-run-as-it-happens/epic-pyforge-pipeline-workbench-watch-a-run-as-it-happens.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E02: Watch a run as it happens, lines 8 and 9
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Testing with Outside People
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Accessibility Floor
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Exit Criteria, `QG-006`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, row P0-003
