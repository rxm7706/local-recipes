---
id: 8
type: story
title: "A job runs in a sealed container and is stopped at its limits"
parent: epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage
covers: [PPLWKB-CAP-1, TRIAL-R06]
invariants: [INV-4, INV-5]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, docs/dreams/pyforge-pipeline-workbench.md]
after: [3, 4]
refined: true
hitl: false
risk: high
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A job runs in a sealed container and is stopped at its limits

## Description

The supervisor starts a job in a sealed container of its own, which holds no credential of the service and has no network, and holds it to limits that the job cannot change. Each live job but a build has a numbered slot with user ids of its own.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the shape of a job's container, of its slot and of what happens at each limit pass (this Story's part of `P0-005` and `P1-010`); seen from the host, a live container has no root, no Linux capability, no way to gain privileges, the default system call filter, no network device but loopback, a read-only root and one writable workspace; a job that lists its files, its environment, its command line and its mounts finds no credential of the service or of another project (INV-4); two jobs that run at once hold two slots and have different user ids on the host; for each of time, memory and process count a sample job passes its limit and ignores the stop, and is stopped, with the name of the limit on record (INV-5); at the process limit the kernel refuses the new process, and the supervisor, which reads the count of refusals every 5 seconds, ends the job (ruling 83); a sample job that wants more than its processors is slowed down and not stopped, and the time limit ends it if it then takes too long (ruling 83); a job that has filled its disk quota gets a write error; the time limit holds while the supervisor is stopped; after a job has ended, however it ended, the supervisor can still read its exit code and whether the kernel ended it for memory; the supervisor starts, follows and ends a job through the `executor` protocol alone, and a test-only executor behind the same protocol passes the same suite (`pyforge-pipeline-workbench:AD-7`); the base image in which a job starts is built here, from the product's folder; a container has no mount but its workspace, its door and, read-only, the client package and an attached host folder, there are 24 slots (proposed), and no job runs under the user id of the account for runs (`pyforge-pipeline-workbench:AD-8`, `pyforge-pipeline-workbench:AD-9`); every sample of this Story that passes a limit and ignores the stop, fills a disk, floods or starts processes without end runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included (ruling 77, and the Notes of Epic 174); on the disposable machine, `pixi run test-machine 174.8`, the task of 174.2 in the product's folder, runs every test of this Story and exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-4 and INV-5; and section E01: Run a pipeline from a page, line 6
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-6`, `pyforge-pipeline-workbench:AD-7`, `pyforge-pipeline-workbench:AD-8`, `pyforge-pipeline-workbench:AD-9`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, scenarios `P0-005` and `P1-010`
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings (2026-12-23), rulings 10 and 40

## Notes

- Operator, ruling 10, on trust in project code: "Untrusted, container per run"
- The test-only executor serves the browser tests of the later epics (test design, *Scripted executor*). The protocol is the spine's contract of `E01`.
- Ruling 83 says what happens at the process limit and at the processor limit. What a full disk quota does besides is 174.10.
- Check beyond the criteria: a second job from the same image, in another slot, adds no second copy of the image to the disk. The containment trial measures the same with the reference environment (source: `pyforge-pipeline-workbench:AD-8`).
- Of the six seams of `pyforge-pipeline-workbench:AD-72` (ruling 81) this Story needs the scripted stand-in for containers, which it builds, the named failure point at the creation of a container, and its stored time. Which Story builds which is the product owner's reading.
