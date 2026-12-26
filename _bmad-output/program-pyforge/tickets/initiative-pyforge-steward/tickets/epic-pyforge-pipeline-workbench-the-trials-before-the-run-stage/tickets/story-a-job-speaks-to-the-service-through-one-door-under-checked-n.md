---
id: 11
type: story
title: "A job speaks to the service through one door, under checked names"
parent: epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage
covers: [DJKDRO-CAP-1, TRIAL-R08, TRIAL-R08.2]
invariants: [INV-4]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-architecture.md]
after: [8]
refined: true
hitl: false
risk: high
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A job speaks to the service through one door, under checked names

## Description

A job says hello, reports and sends its files through one socket that is its own, and the service takes a file only under a checked name. The runner starts no project code before the service has acknowledged the hello.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the door, of the hello before project code and of the checked names pass (this Story's part of `P0-014` and `P0-015`); `door.openapi.json` and `job-spec.schema.json` exist, and a scripted client drives the door by the first of them without a container; a message that names another run or project, one with an unknown field and a second hello are each refused; a file whose name is absolute, holds `..`, a backslash or a control character, or is longer than 1,024 bytes is refused, and so is a link; after all of these no file outside the store's folder has changed; a job gets its orders, the job spec, on standard input, and they stand in no image, no command line, no setting of the container and no file; while the service holds back its answer to the hello, a sample project whose import writes a marker leaves none; a job finds its own door and no other, and gets no credential of the service through it (INV-4); every sample of this Story that reads the host or writes outside the store's folder runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included (ruling 78, and the Notes of Epic 174); on the disposable machine, `pixi run test-machine 174.11`, the task of 174.2 in the product's folder, runs every test of this Story and exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-4 and INV-9
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-10`, `pyforge-pipeline-workbench:AD-11`, `pyforge-pipeline-workbench:AD-30`, `pyforge-pipeline-workbench:AD-62`, section Design paradigm and boundaries, *A run, end to end*, and section Contract index
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, scenarios `P0-014` and `P0-015`; and section QA Infrastructure Setup (Pre-Implementation), *Hostile-project suite*, cases `door-forge` and `names`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-architecture.md, section Testability Concerns and Architectural Gaps, *Blockers to Fast Feedback*

## Notes

- The first form of the runner, its hello and the start of project code after the answer, is written here; 174.18, *An unchanged Kedro pipeline runs in its container and says when it has ended*, gives it Kedro.
- Check beyond the criteria: a shell as an account other than the gateway's and the one for runs cannot enter the folder that holds the doors (source: `pyforge-pipeline-workbench:AD-10`).
- Of the six seams of `pyforge-pipeline-workbench:AD-72` (ruling 81) this Story needs the scripted client that speaks the door by its contract, which it builds, and the named failure point at a job's first call. Which Story builds which is the product owner's reading.
