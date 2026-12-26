---
id: 1
type: story
title: "Revisit release Show before any of it is built"
parent: epic-pyforge-pipeline-workbench-take-a-run-away-as-a-workbook-or-a-deck
covers: [DJKDRO-CAP-26]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, docs/dreams/pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md]
after: ['193.10', '194.10', '194.12']
refined: false
hitl: true
risk: medium
flag-exempt: planning-ledger-only   # it changes tickets and documents, and no code
---

# Revisit release Show before any of it is built

## Description

A person reads each epic and Story of release Show against what the releases before it showed, and against what the PRD says brings the release in, and updates or drops them.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. This Story adds no test: it is a person's act that changes tickets and, where a decision changes, the PRD, the spine and the design, and no code; the memlog of the ticket holds, with its date, one line for each epic from 195 to 200 and for each Story of them that says kept, changed or dropped, and why; for each of those epics the record says whether what the PRD says brings it in has been seen, and an epic whose reason has not come is parked and not built; for release Show the record says whether someone other than the runner needs the figures, and for `E33` whether a first public release is in sight (the PRD's table of later releases); the record sets what the releases before this one showed beside each Story that rests on it: the exporter seam, the evidence bundle, the flags, the grants, the kept files and rows, the agent door and the archive of a release; each open question in the Notes of those epics has its answer with its date, or a new date, and each `unknown` that an answer closes is taken out of its Story; each drawing that a designer owes, as the Notes of the epics name it, exists, or the Story that needs it keeps an `unknown`; a person has said "continue" before any Story that waits for this one starts

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-take-a-run-away-as-a-workbook-or-a-deck/epic-pyforge-pipeline-workbench-take-a-run-away-as-a-workbook-or-a-deck.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Scope and non-goals, the table of later releases
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Deferred decisions and risks, *Decisions someone must take*
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings (2026-12-23), rulings 15, 16 and 46
