---
id: 8
type: story
title: "An administrator sets a project's limits, and a run past one is stopped by its name"
parent: epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page
covers: [PPLWKB-CAP-6, PPLWKB-CAP-10, E01-L06, E01-L21]
invariants: [INV-5, INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/mockups/watch.html]
after: [5]
refined: true
hitl: false
risk: high
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# An administrator sets a project's limits, and a run past one is stopped by its name

## Description

An administrator sets how much time, processor, memory, disk and how many processes the runs of a project may have, and a run that passes one of these limits is stopped and names it, but for the processor limit, at which a run is slowed down. A limit that is above what the machine can give is refused, and the answer names the bound.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the page of limits and of the name of the limit on the page and in the API pass, and the refusal above the ceiling that 174.6 built stays green; the limit cases of `P1-010` that 174.8, 174.17 and 174.20 built stay green; a project that nobody has changed has the default limits of line 6 of `E01`: 1 hour, 2 processors, 4 GB of memory, 10 GB of disk and 256 processes, under a disk ceiling of 50 GB (all proposed); an administrator lowers each limit for one project on its settings page and raises its disk limit up to the ceiling there, and an account that is no administrator can do neither; for each lowered limit but that on processors a sample that passes it and ignores the stop ends as `stopped`, and the page and the API name that limit (INV-5); a sample that wants more than its lowered processor limit is slowed down and not stopped, and the time limit ends it if it then takes too long (ruling 83); a disk limit other than the default and the ceiling is in that check only if the containment trial found a way to read what a run uses, and it then holds while the supervisor is up; with the supervisor down the kernel still holds a run at the default disk limit, and a run whose limit was raised at the ceiling; a disk limit above the ceiling is refused, and the answer names the ceiling; a request for a run whose memory limit is above the machine's whole budget is refused, and the answer names the budget; each stopped run and each refusal gives the reason and one next act (INV-30); every sample of this Story that passes a limit and ignores the stop, fills a disk, floods or starts processes without end runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included (ruling 77, and the Notes of Epic 174); on the disposable machine, `pixi run test-machine 176.8`, the task of 174.2 in the product's folder, runs every test of this Story and exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there; the scan of the page, in both themes, finds nothing; the keyboard walk ends; the page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page/epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E01: Run a pipeline from a page, lines 6 and 21, and section Invariants, INV-5
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Invariants and decisions, `pyforge-pipeline-workbench:AD-9`, `pyforge-pipeline-workbench:AD-17` and `pyforge-pipeline-workbench:AD-22`, and section Run states
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, `P1-010`, and section QA Infrastructure Setup (Pre-Implementation), the hostile-project suite, and section Backend/Architecture Dependencies (Pre-Implementation), the containment trial
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, section Components
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, sections State Patterns and What a Team May Change
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, state `psettings`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/mockups/watch.html, state `stopped`

## Notes

- New against 174.6, which sets the limits by command: the page and the state that names the limit.
- Stories of other epics that this one names: 174.6, *An administrator registers a project and its marks by command*; 174.8, *A job runs in a sealed container and is stopped at its limits*; 174.17, *A requested run is fixed first, and then claimed by memory*; 174.20, *A run's end comes from its container, and a killed run gets an end state*.
- Check beyond the criteria: a run that tries to raise its own limit changes no value of its control group (source: test design, containment trial, the row *Outlive the time limit, raise a limit, ignore the stop*).
