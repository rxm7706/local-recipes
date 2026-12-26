---
id: 1
type: story
title: "Revisit release Ask before any of it is built"
parent: epic-pyforge-pipeline-workbench-approve-a-run-before-it-starts
covers: [PPLWKB-CAP-24]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, docs/dreams/pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md]
after: ['192.11']
refined: false
hitl: true
risk: medium
flag-exempt: planning-ledger-only   # it changes tickets and, where a source changes, the planning documents, and no code
---

# Revisit release Ask before any of it is built

## Description

A person reads each epic and Story of release Ask against what releases Run, Watch, Repeat and Prove showed and against what the PRD says brings Ask in, and updates or drops them. Nothing of the release is built before.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. This Story adds no test: it changes tickets and, where a source changes, the PRD, the spine or the design, and no code; a record with date says that the first release is in use and that the estate's agents start runs that nobody approves, which the PRD's table of later releases says brings Ask in; each epic and each Story of the release carries a mark, kept, updated or dropped, with the reason on the ticket's memlog; the test design is looked at again for the release, and the record says what changed (ruling 69); each open question in the Notes of the two epics has its answer or a new date, the rows of the spine that wait for `E09` and `E10` included, and no Story still carries an `unknown` whose answer was given; the revision of the Model Context Protocol that line 1 of `E10` names is confirmed or changed in the PRD; each numbered line of the PRD under `E09` and `E10` is still held by a Story, or the PRD says why not; a person has said "continue" before any Story that waits for this one starts

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-approve-a-run-before-it-starts/epic-pyforge-pipeline-workbench-approve-a-run-before-it-starts.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Scope and non-goals, the table of later releases, the row Ask
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E09: Approve a run before it starts
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E10: Let an agent work through the same door
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Explicitly deferred decisions, the rows E09 and E10
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings, rulings 25 and 28
- ticket — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Notes, the open questions on `pyforge-pipeline-workbench`

## Notes

- The wait on release Prove is the wait on 192.11, its closing Story.
