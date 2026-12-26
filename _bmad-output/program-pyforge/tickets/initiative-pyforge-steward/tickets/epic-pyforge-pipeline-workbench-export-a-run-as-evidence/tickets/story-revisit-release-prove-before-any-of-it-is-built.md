---
id: 1
type: story
title: "Revisit release Prove before any of it is built"
parent: epic-pyforge-pipeline-workbench-export-a-run-as-evidence
covers: [DJKDRO-CAP-22]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, docs/dreams/pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md]
after: ['190.7']
refined: false
hitl: true
risk: medium
flag-exempt: planning-ledger-only   # it changes tickets and, where a source changes, the planning documents, and no code
---

# Revisit release Prove before any of it is built

## Description

A person reads each epic and Story of release Prove against what releases Run, Watch and Repeat showed and against the proof that the PRD asks before Prove starts, and updates or drops them. Nothing of the release is built before.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. This Story adds no test: it changes tickets and, where a source changes, the PRD, the spine or the design, and no code; a record with date and commit says that a restore on a clean machine (`E21`) passed, which the PRD's Releases table asks before Prove starts (test design, *Restore on a clean machine*); a record with date says what Started here (OKR-12) has read and whether the stop rule of ruling 43 has fired (the share stayed under Passable for 8 weeks after release Repeat); where it has, no Story of release Prove or of a later release starts; each epic and each Story of the release carries a mark, kept, updated or dropped, with the reason on the ticket's memlog; the test design is looked at again for the release, and the record says what changed (ruling 69); each open question in the Notes of the two epics has its answer or a new date, and no Story still carries an `unknown` whose answer was given; each numbered line of the PRD under `E08` and `E06` is still held by a Story, or the PRD says why not; a person has said "continue" before any Story that waits for this one starts

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-export-a-run-as-evidence/epic-pyforge-pipeline-workbench-export-a-run-as-evidence.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Scope and non-goals, the table of the four releases, the row Prove
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E08: Export a run as evidence
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E06: Install on one machine, with or without the internet
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Sprint 0 and the proofs before a stage, the row *Restore on a clean machine*
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings, ruling 25
- ticket — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Notes, the open questions on `pyforge-pipeline-workbench`

## Notes

- The wait on release Repeat is the wait on 190.7, its closing Story.
- `E08` needs what `E05` and `E07` build, and `E06` needs `E08` and `E21` (PRD, the two epics). The revisit reads what those releases in fact built.
