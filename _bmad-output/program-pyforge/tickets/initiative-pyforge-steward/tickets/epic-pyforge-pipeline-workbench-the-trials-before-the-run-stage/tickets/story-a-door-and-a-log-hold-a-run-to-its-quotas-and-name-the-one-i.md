---
id: 22
type: story
title: "A door and a log hold a run to its quotas and name the one it met"
parent: epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage
covers: [DJKDRO-CAP-1, TRIAL-R27]
invariants: [INV-5]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [9, 12, 20, 21]
refined: true
hitl: false
risk: high
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A door and a log hold a run to its quotas and name the one it met

## Description

A run that sends more through its door, or prints more, than its quotas allow is stopped, slowed, cut or refused, as that quota says. The record names the quota that it met, and the other runs go on.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of each quota of the door and of the log, and of its name in the record pass (this Story's part of `P1-010`); for each quota of a run that is executed here, in the table of `pyforge-pipeline-workbench:AD-60`, but those on rows, which come with `E04`, and the one on the files of the workspace, which the kernel holds, a sample passes the default (proposed) and gets what the table says; the record names the quota each time; an honest run beside each sample ends with all its versions and its whole log (INV-5); nothing that a job sends resets or raises its own count; every sample of this Story that fills a disk, floods or starts processes without end runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included (ruling 77); on the disposable machine, `pixi run test-machine 174.22`, the task of 174.2 in the product's folder, runs every test of this Story and exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E01: Run a pipeline from a page, line 18; and section Invariants, INV-5
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-23`, `pyforge-pipeline-workbench:AD-60`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, scenario `P1-010`; and section QA Infrastructure Setup (Pre-Implementation), *Hostile-project suite*, cases `door-flood` and `log-flood`

## Notes

- Without this Story the containment trial would flood a door that has no bound, and drop a decision that nobody had built (`pyforge-pipeline-workbench:AD-60`). 176.11, *A run that floods the service is stopped, and the others go on*, adds the words on the page and the end state that a person reads.
- Check beyond the criteria: the quotas of the door hold while the supervisor is stopped, because the gateway counts what crosses a door (source: `pyforge-pipeline-workbench:AD-60`).
