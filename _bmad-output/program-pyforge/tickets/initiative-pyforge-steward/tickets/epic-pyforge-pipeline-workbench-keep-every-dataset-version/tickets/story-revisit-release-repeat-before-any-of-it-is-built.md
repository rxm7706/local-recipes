---
id: 1
type: story
title: "Revisit release Repeat before any of it is built"
parent: epic-pyforge-pipeline-workbench-keep-every-dataset-version
covers: [DJKDRO-CAP-18]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/pyforge-pipeline-workbench-handoff.md, docs/dreams/pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md]
after: ['186.12']
refined: false
hitl: true
risk: high
flag-exempt: planning-ledger-only
---

# Revisit release Repeat before any of it is built

## Description

A person reads each epic and Story of release Repeat against what releases Run and Watch showed and against the proof that the PRD's Releases table asks, and updates or drops them. Until that person says continue, nothing of the release is built.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. This Story adds no test, because a person reads plans and changes no code. A dated record, which names no person and no machine, says for each epic and each Story of release Repeat, in Epics 187 to 190, whether it stands, was changed or was dropped, and why, as what releases Run and Watch showed asks; it says for the proof that the PRD's Releases table asks before Repeat, the store trial, that 187.2 to 187.4 carry it, and which of its rows releases Run or Watch have already shown; it records the answer, or a new date, for each open question in the Notes of the four epics; it says what the test design, looked at again for this release (ruling 69), changes, and which sketches are redrawn as each epic is taken up (ruling 46); it records whether the estate's identity provider gives offline access or 188.1 is still to show it, and who runs the second machine of the load test; each changed Story is written again before its build, with the decision on its epic's memlog; a person has said "continue" before any Story that waits for this one starts

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-keep-every-dataset-version/epic-pyforge-pipeline-workbench-keep-every-dataset-version.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Scope and non-goals, the Releases table, the rows Run, Watch and Repeat
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Deferred decisions and risks, *Decisions someone must take*
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E04: Keep every dataset version, section E05: Give each person the access they need, section E07: Replay a run and see what changed and section E17: See and switch the parts
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section What must be proved first and section Explicitly deferred decisions
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Exit Criteria, `QG-011`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/pyforge-pipeline-workbench-handoff.md, section Repeat: E04, E05, E07, E17
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings (2026-12-23), rulings 25, 27, 28, 43, 46, 55 and 69

## Notes

- These Stories are drafts, cut before release Run is built. This Story is the check that they still hold.
- The lead's wait on release Watch stands on this Story, so every Story of release Repeat waits on Watch through it.
- Decision points that fall by the end of Repeat stand in the PRD's decision table: outside evidence (operator), and the stop rule on Started here (ruling 43), which is read after Repeat.
