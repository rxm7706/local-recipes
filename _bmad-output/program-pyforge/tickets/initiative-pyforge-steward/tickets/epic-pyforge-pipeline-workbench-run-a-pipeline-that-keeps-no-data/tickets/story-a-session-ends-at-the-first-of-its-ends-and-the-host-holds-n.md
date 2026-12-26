---
id: 6
type: story
title: "A session ends at the first of its ends, and the host holds nothing of it"
parent: epic-pyforge-pipeline-workbench-run-a-pipeline-that-keeps-no-data
covers: [PPLWKB-CAP-31, PPLWKB-CAP-10, E31-L01]
invariants: [INV-16, INV-29, INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html]
after: [5]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A session ends at the first of its ends, and the host holds nothing of it

## Description

A session ends when its person ends it, when it has gone unused, or at the latest a set time after the run. Its containers and data are then removed, and the product checks that nothing is left.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of each end of a session and of the removal pass. A session ends at the first of these: its person ends it, 15 minutes pass without use (proposed), or 2 hours pass after the run (proposed); one session is ended in each of the three ways (E31-L01); whether a session also ends when its run does not succeed is as the answer to the open question on it says; then the supervisor removes the containers and the gateway deletes the folder, both check that nothing is left, and one audit event says `removed`; after each end the host lists no container, volume, table or file of the session (INV-29); where the run engine or the host is stopped while a session is open, the repair loop removes the session when it comes back; where something cannot be removed, the service says what is still there and that it keeps trying, and no audit event says `removed`; each sample that stops the run engine or the host runs on the virtual machine, marked disposable, and never on the workstation; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-run-a-pipeline-that-keeps-no-data/epic-pyforge-pipeline-workbench-run-a-pipeline-that-keeps-no-data.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E31: Run a pipeline that keeps no data, line 1 and Done when
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-29
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-39`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Runs That Keep No Data

## Notes

- Unknown: the owner of `E31` settles the 15 unused minutes and the 2 hours, which the PRD marks as proposed; the product manager, with the architect, says whether a run that does not succeed ends its session at once, as `pyforge-pipeline-workbench:AD-39` has it and PRD `E31` line 1 does not
