---
id: 20
type: story
title: "A run's end comes from its container, and a killed run gets an end state"
parent: epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage
covers: [PPLWKB-CAP-1, TRIAL-R18, TRIAL-R18.2, TRIAL-R19]
okrs: [OKR-5]
invariants: [INV-5]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-architecture.md]
after: [9, 10, 18]
refined: true
hitl: false
risk: high
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A run's end comes from its container, and a killed run gets an end state

## Description

The supervisor takes a run's end from its container, and calls it a success only when the exit code is zero and the runner said that the pipeline ended. A run whose container is gone gets an end state while the service is up, and the delay stands on record.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the end that follows from the container and of each row of the repair table pass (this Story's part of `P0-020` and `P1-003`); exit code zero with the runner's word reads `succeeded`, exit code zero without it reads `failed` with the reason `ended_early`, and any other exit reads `failed`; a run that a limit ended reads `stopped`, with the name of the limit, `disk` for one that the helper of 174.10 ended (INV-5); the runner, the container and the supervisor are killed in turn, and each row of the spine's repair table is seen to do what it says; a claimed run whose container is 60 seconds old (proposed) and whose hello was not acknowledged is started once more, and a younger container is left alone, and after a second failed attempt reads `failed`; a run whose container is gone without an exit record reads `lost`, with the time at which it was last seen and the time at which it was declared lost; the record of a run holds the times of claim, creation, acknowledgement, project load and first node; for each kill the time from the loss of the container, or from the return of the service where that came later, to the end state stands on record and is at most 5 minutes, the band Passable (OKR-5, band proposed); the part of `run-record.schema.json` for a run made here exists, and each closed record holds to it; the repair runs at the start of the supervisor and then every 5 seconds; every sample of this Story that kills a process, a container or a machine runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included; on the disposable machine, `pixi run test-machine 174.20`, the task of 174.2 in the product's folder, runs every test of this Story and exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E01: Run a pipeline from a page, line 12; section Invariants, INV-5 and INV-6; and section OKRs, OKR-5
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-17`, and section Design paradigm and boundaries, *Run states* and *Repair*
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, scenarios `P0-020` and `P1-003`, and section NFR Test Coverage Plan, *Measures*, OKR-5
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-architecture.md, section Testability Concerns and Architectural Gaps, *Blockers to Fast Feedback*

## Notes

- The reference run reads the five times that this Story stores.
- 177.2, *The service takes a run's reports and marks each fact as reported*, writes the part of the same contract for a reported run.
- Check beyond the criteria: a word that the pipeline ended, sent while the container still runs, ends no run (source: the test design, `P0-020`; `pyforge-pipeline-workbench:AD-17`).
- Of the six seams of `pyforge-pipeline-workbench:AD-72` (ruling 81) this Story needs the one clock and the named failure points in the supervisor and the gateway. Which Story builds which is the product owner's reading.
