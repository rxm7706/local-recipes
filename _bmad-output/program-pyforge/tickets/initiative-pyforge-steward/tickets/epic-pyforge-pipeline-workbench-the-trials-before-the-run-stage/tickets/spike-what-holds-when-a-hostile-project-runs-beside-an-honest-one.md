---
id: 28
type: spike
title: "What holds when a hostile project runs beside an honest one?"
parent: epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage
covers: [DJKDRO-CAP-1, TRIAL-R21, TRIAL-R23]
invariants: [INV-1, INV-4, INV-5, INV-17]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, docs/dreams/pyforge-pipeline-workbench.md]
after: [10, 25, 26, 33]
refined: true
hitl: true
risk: high
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
---

# What holds when a hostile project runs beside an honest one?

## Description

Each row of the containment trial, but the one on Kedro-Viz, reads pass or fail, with a hostile project running beside an honest one. A person runs the trial by hand on both hosts, the workstation and the virtual machine, and watches them.

## Requirements

Verify: It adds no test: the file is the measurement, and a row that fails is an answer and no failing test. `containment-trial.md`, in `evidence/trials/` of the product's folder, has one line for each row of the containment trial but the one on Kedro-Viz, for each of the two hosts; no row that reads the host, reaches for other hosts, fills a disk, floods, forks or ignores a stop has run on the workstation, and the file gives each such row as not run there (rulings 77 and 78); each line says pass or fail by the pass line of the test design, gives the measurement that the row asks for and, where it failed, names the decision that falls and what takes its place; each row gives its result with the supervisor running and with the supervisor stopped for 60 seconds, and that of the honest run beside it; the line on what a job uses sets the supervisor's answer beside the kernel's own count, in bytes and in files, with the delay in seconds against the bar of 5 seconds (proposed), says whether the supervisor knew that a job had met its quota, and says whether code in the job could change the answer; the file says whether the supervisor could read for a container the kernel's count of refused processes (ruling 83); each line on a hostile act points to the record of the attempt and to a control run that succeeded (INV-4, INV-5, INV-17), and the file says that no process of the service had loaded Kedro or project code (INV-1); for each host the file gives the version of Podman, the delegated control groups, the state of SELinux or AppArmor and the settings for user namespaces, says that none was turned off to make a row pass, and says that a host that enforces SELinux counts as untested; the file names the commit and the lock digest of the release under test, which the root step installed on both hosts before the first row, and it names no person and no machine; where a pass line names the run page, the run record stands for it, because the thin path has no page; the file gives for each row the paths of the folder that it rests on, the operator commits it (ruling 113), and `pixi run check-record evidence/trials/containment-trial.md --rows`, the command of 174.33, exits 0, which it does only when each row has a result, pass, fail or not run there; a row without one makes it exit with another code

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E01: Run a pipeline from a page, lines 6, 9 and 18; section Invariants, INV-1, INV-4, INV-5 and INV-17; and section Scope and non-goals, *First, the trials*
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section What must be proved first, *The containment trial*, and `pyforge-pipeline-workbench:AD-8`, `pyforge-pipeline-workbench:AD-9`, `pyforge-pipeline-workbench:AD-10`, `pyforge-pipeline-workbench:AD-23`, `pyforge-pipeline-workbench:AD-59`, `pyforge-pipeline-workbench:AD-60`, `pyforge-pipeline-workbench:AD-61`, `pyforge-pipeline-workbench:AD-62`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Dependencies & Test Blockers, *The trials: pass line, fail line, what falls*, *Containment trial*; scenario `P2-005`; and gate `QG-008`
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings (2026-12-23), rulings 40, 48 and 59

## Notes

- Unknown: The operator says who runs the containment trial by hand on both hosts, and signs its file.
- Operator, ruling 59, on how the trials run: "By hand until private home"
- It begins with another run of the root step of 174.23, *The root step starts each part of the service under an account of its own*, with the release under test. No setting of a host is turned off to make a row pass. The row on Kedro-Viz waits for `E02`.
- The spine's table and rulings 48 and 59 name both hosts. Rulings 77 and 78 keep the rows that fill a disk, flood, fork, read the host or reach for other hosts on the disposable virtual machine alone. That a row which ignores a stop stays there too is the lead session's instruction of 2026-12-25 and no ruling (the epic's Notes).
- Check beyond the criteria: the file says which version of Podman is the oldest that counts as supported (source: the spine, sections Stack and Explicitly deferred decisions).
