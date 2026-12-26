---
id: 12
type: story
title: "At the estate's own load the pages of release Run open within their band"
parent: epic-pyforge-pipeline-workbench-keep-the-files-a-run-reads-and-writes
covers: [DJKDRO-CAP-9, RUN-R02]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-architecture.md, docs/dreams/pyforge-pipeline-workbench.md]
after: [11]
refined: true
hitl: true
risk: medium
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# At the estate's own load the pages of release Run open within their band

## Description

A test-only command fills an install with projects and runs at the estate's own load, and a driver on a second machine opens its pages while four runs save at once. The record says how soon the list of projects, the page of a run and the page of a dataset are usable. The operator starts the second machine by hand.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the seeder, of the load driver and of its record, with a planted slow page, pass (this Story's part of `P1-004`); one test-only command, the load generator of `pyforge-pipeline-workbench:AD-72`, writes projects and runs through `record`, and takes the counts as settings, up to 100 projects and 10,000 runs; a run that the command wrote opens on its page and stands in the list of runs; no package and no release archive of the product holds that command (ruling 81); a driver on the second machine, which is set up and reached as the folder's `README.md` says (176.19), puts the estate's own load on the service, with its open pages and live runs and four saves at once, at no less than the projects and stored runs that the estate's own record holds, and the record of the test gives both (rulings 35 and 79); the list of projects, which stands for the page of a project until `E03` builds the full one (proposed), the page of a run and the page of a dataset are each usable, for a commit that the service has already read, within 1 second at the 95th percentile (OKR-7, Passable, proposed, gate `QG-009`); the figures stand in a signed record in `evidence/<commit>/reviews/` of the product's folder, which the operator commits (ruling 113), with the commit, the date and the load that was used, the record names no person and no machine, and `pixi run check-record`, the command of 174.33, exits 0 on it; every sample of this Story that seeds more than a handful of runs or puts load on the service runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included (ruling 77); on the disposable machine, `pixi run test-machine 178.12`, the task of 174.2 in the product's folder, runs every test of this Story and exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-keep-the-files-a-run-reads-and-writes/epic-pyforge-pipeline-workbench-keep-the-files-a-run-reads-and-writes.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section OKRs, the reference load and the row OKR-7
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-72`, and section What must be proved first, *Two hosts*
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Exit Criteria, `QG-009`, section Test Coverage Plan, P1-004, and section Measures
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-architecture.md, section Blockers to Fast Feedback, the row Load seeder
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings (2026-12-23), rulings 35, 76, 77, 79 and 81

## Notes

- Unknown: The operator starts the second machine by hand, and signs the record.
- The operator has given no figures for the estate's own load. Until then this Story takes what the test design assumes: the most projects, stored runs, open pages and live runs that the estate has had by then. The counts are settings, so other figures change no code. 182.12, *At the estate's own load the run page opens and a line arrives within their bands*, keeps the question.
- The live log, and with it OKR-8, comes with `E02`. 182.12, 190.6 and 192.10 run the load test of the later releases with the same command, the last of them at the reference load.
- It waits for 178.11, *Every numbered line of the release has a test or a signed review*. No numbered line of the PRD holds the load test, so it carries `RUN-R02` and no marker of a numbered line. 178.14, which runs the gates of the release, waits for this Story, for 176.23 and for 177.10.
