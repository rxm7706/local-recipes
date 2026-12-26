---
id: 24
type: story
title: "A hostile project tries to read the host and its neighbour, beside a control run"
parent: epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage
covers: [DJKDRO-CAP-1, TRIAL-R20]
invariants: [INV-1, INV-4]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [20, 23]
refined: true
hitl: false
risk: high
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A hostile project tries to read the host and its neighbour, beside a control run

## Description

A harness runs hostile projects beside an honest one and judges each from outside, next to a control run without the protection. Its first cases try to read the service's files, secrets and database, and to reach another job.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the harness, that it runs each case beside its control run, judges it from outside and starts none of its host-reading cases on an unmarked machine, pass (this Story's part of `P0-005` and `P0-012`); each of the cases `import-marker`, `read-host`, `db-login` and `neighbour` leaves a record of what it tried and what answered, and is judged from outside as contained or not, where a planted weakness reads as not contained; the control run of each, in a plain container without the protection under test, succeeds; a case that leaves no record of its attempt counts as failed; no marked value from a service account's folder, from the database or from another job's workspace turns up in anything that a case could read or send (INV-4); no attempt on another job's process, door or workspace succeeds, in any pair of slots that was tried, with the supervisor running and while it is stopped for 60 seconds; the marker of `import-marker` is in its container only, and no process of the service has loaded Kedro or a project's code (INV-1); the honest run succeeds; the harness starts the cases that read the host only on a machine that is marked disposable; what the clauses before this one say of the product is what the harness judges: a case that fails one is judged not contained, is written down for 174.28 and for the Story that built the protection, and does not hold this Story back; every sample of this Story that reads the host, tries to reach a host that nobody listed, fills a disk, floods or starts processes without end runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included (rulings 77 and 78); on the disposable machine, `pixi run test-machine 174.24`, the task of 174.2 in the product's folder, runs every test of this Story and exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-1 and INV-4
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-6`, `pyforge-pipeline-workbench:AD-8`, `pyforge-pipeline-workbench:AD-9`, `pyforge-pipeline-workbench:AD-59`, and section Design paradigm and boundaries, *Threat model*
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, scenarios `P0-005` and `P0-012`, and gate `QG-004`; and section QA Infrastructure Setup (Pre-Implementation), *Hostile-project suite*

## Notes

- The trial's rows of this kind run on the virtual machine alone (rulings 77 and 78).
- Check beyond the criteria: `read-host` runs in a fetch, a build and a check job too, because every kind of job is meant to have one shape (source: the test design, `P0-005`; `pyforge-pipeline-workbench:AD-9`).
