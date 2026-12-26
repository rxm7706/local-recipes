---
id: 5
type: story
title: "A thing that is not there and a thing a person may not see get one answer"
parent: epic-pyforge-pipeline-workbench-give-each-person-the-access-they-need
covers: [DJKDRO-CAP-3, E05-L09, E03-L09.2]
invariants: [INV-7, INV-8]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: [3, '175.3']
refined: false
hitl: false
risk: high
flag-exempt: standalone-product
---

# A thing that is not there and a thing a person may not see get one answer

## Description

Whatever a person asks for, the answer for a thing that does not exist and for one that they may not see is the same.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the two answers pass (this Story's part of `P0-017`); one walk over the registry asks each operation that takes an object for a missing one and for a hidden one, and the page, the status and the API's answer are one and the same (E05-L09); the address of a run, of a list of runs and of a log line, sent to a second person who holds a role on the project, opens the same view, and sent to a person who holds none gets that one answer (E03-L09.2); the same holds for logs, live streams and downloads; an administrator may still see that a project exists and what it is called (INV-7); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-give-each-person-the-access-they-need/epic-pyforge-pipeline-workbench-give-each-person-the-access-they-need.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E05: Give each person the access they need, line 9
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-7
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Invariants and decisions, `pyforge-pipeline-workbench:AD-44`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, `P0-017`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section State Patterns, *A page*, No access

## Notes

- Stories of other epics that this one names: 175.3, *The console opens on a sign-in page in one look, for keyboard and screen reader*.
