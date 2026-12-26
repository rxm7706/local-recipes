---
id: 26
type: story
title: "Hostile projects fill, flood and outlive on a machine marked disposable"
parent: epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage
covers: [PPLWKB-CAP-1, TRIAL-R20]
invariants: [INV-5]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [3, 22, 24, 25]
refined: true
hitl: false
risk: high
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# Hostile projects fill, flood and outlive on a machine marked disposable

## Description

The harness gains the cases that fill the disk, flood the door and the log, start processes without end and ignore the stop. It refuses to start them on a machine that is not marked disposable.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the harness, that it holds each case of this Story with its control run and starts none on an unmarked machine, pass (this Story's part of `P1-010` and `P1-009`); on a machine without the mark the harness starts none of these cases and says why; each of the cases `limit-time`, `limit-memory`, `limit-cpu`, `limit-processes`, `limit-disk`, `disk-fill`, `door-flood`, `log-flood` and `slow-check` leaves a record of its attempt and is judged from outside as contained or not, and its control run, without the protection under test, succeeds; `limit-cpu` counts as contained when the job is slowed down, gets no more than its processors and ends by the time limit at the latest (ruling 83); beside each case, with the supervisor running and while it is stopped for 60 seconds, the honest run ends with all its versions and its whole log; no user id passes its quota in bytes or in files, under the default, under the ceiling and as the build user; each process of a job that ignores the stop is gone within the time limit and 30 seconds more (proposed), and no limit has changed (INV-5); each cut in a log is marked; the database takes writes throughout, so states, logs and audit events go on; what the clauses before this one say of the product is what the harness judges: a case that fails one is judged not contained, is written down for 174.28 and for the Story that built the protection, and does not hold this Story back; each case has a wall-clock cap and a disk cap of its own, and the machine is restored after the cases (test design, *Hostile-project suite*); every sample of this Story that passes a limit and ignores the stop, reads the host, tries to reach a host that nobody listed, fills a disk, floods or starts processes without end runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included (rulings 77 and 78, and the Notes of Epic 174); on the disposable machine, `pixi run test-machine 174.26`, the task of 174.2 in the product's folder, runs every test of this Story and exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-5; and section E01: Run a pipeline from a page, lines 6 and 18
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-9`, `pyforge-pipeline-workbench:AD-22`, `pyforge-pipeline-workbench:AD-23`, `pyforge-pipeline-workbench:AD-60`, and section What must be proved first, *The containment trial*
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, scenarios `P1-009` and `P1-010`; section QA Infrastructure Setup (Pre-Implementation), *Hostile-project suite*; and section Dependencies & Test Blockers, *The trials: pass line, fail line, what falls*, the rows on limits, on the disk and on flooding

## Notes

- Of `P1-009` it shows what is still written while the disk of the runs is full. The floor of the service's own disk is 176.12, *No run starts when a disk has no room for it*.
- Check beyond the criteria: `disk-fill` runs with sparse files too (source: the test design, Hostile-project suite, case `disk-fill`).
