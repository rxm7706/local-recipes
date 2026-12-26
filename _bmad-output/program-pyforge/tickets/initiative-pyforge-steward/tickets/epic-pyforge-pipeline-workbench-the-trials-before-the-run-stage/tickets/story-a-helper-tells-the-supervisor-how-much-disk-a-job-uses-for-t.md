---
id: 10
type: story
title: "A helper tells the supervisor how much disk a job uses, for the trial to judge"
parent: epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage
covers: [PPLWKB-CAP-1, TRIAL-R21]
invariants: [INV-5]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [3, 8]
refined: true
hitl: false
risk: medium
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A helper tells the supervisor how much disk a job uses, for the trial to judge

## Description

A helper outside a job's container asks the kernel how much disk the job uses and whether it has met its quota, and tells the supervisor. The containment trial judges whether that answer is right, quick and out of the job's reach.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the helper's answer, of a job that it ends and of a job that tries to change the answer pass (this Story's part of `P1-010`); on the virtual machine one job writes bytes and one makes empty files, and for both the supervisor's answer stands beside the kernel's own count for that user id, with the delay between the two in seconds; when that answer says that a job has filled its quota, or has passed a disk limit, given to the job at its start, that lies below the quota, the supervisor, while it is up, ends the job and records the limit by the name `disk` (INV-5); code in the job that asks the kernel for the quota itself is refused, and code that tries to change the answer leaves a record of what it tried and of what the supervisor read then; while the helper gives no answer, a job with a full quota gets a write error, and the quotas still hold; the times are on record for 174.28 to judge against its bar; every sample of this Story that fills a disk, floods or starts processes without end runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included (ruling 77); on the disposable machine, `pixi run test-machine 174.10`, the task of 174.2 in the product's folder, runs every test of this Story and exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E01: Run a pipeline from a page, line 6, any other disk limit; section Invariants, INV-5; and section Deferred decisions and risks, *Can the run engine read how much disk a run uses?*
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-9`, *What a job uses*, and section What must be proved first, *The containment trial*
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, scenario `P1-010`; and section Dependencies & Test Blockers, *The trials: pass line, fail line, what falls*, the row on what a slot uses

## Notes

- This Story builds the candidate that the spine names, its lane, and the means to answer the ticket's question whether the run engine can read how much disk a run uses. The trial gives the answer (174.28, *What holds when a hostile project runs beside an honest one?*), so this Story waits for none.
- It ends the job and records the name `disk`. That the run then reads `stopped` comes with 174.20, *A run's end comes from its container, and a killed run gets an end state*.
