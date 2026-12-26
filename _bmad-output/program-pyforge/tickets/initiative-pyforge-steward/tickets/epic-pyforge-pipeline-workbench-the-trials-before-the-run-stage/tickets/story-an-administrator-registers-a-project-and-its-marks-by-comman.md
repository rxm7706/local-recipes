---
id: 6
type: story
title: "An administrator registers a project and its marks by command"
parent: epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage
covers: [PPLWKB-CAP-1, TRIAL-R04]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [5]
refined: true
hitl: false
risk: medium
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# An administrator registers a project and its marks by command

## Description

An administrator registers a project by its repository address and directory from the command, and sets the hosts, the folders, the owner-set variables, the limits and the marks for caches and carried datasets that a run will need. A second command shows what the first has set.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of registering a project, of its lists, limits and marks by command, and of who may set each pass (this Story's part of `P0-017`); the second command gives back the address, the directory, the listed hosts with their ports, the listed folders of the repository, the owner-set variables, the limits and both kinds of mark as the first has set them; each of these acts is a registered operation, can be called through the API too, and leaves one audit event that says who and when; an account that is no administrator, made by the test suite, tries to register a project by the command and through the API, and is refused both times; whoever registers a project is its owner; with accounts that the test suite makes, an owner who is no administrator can list no host, and an administrator who is not the owner can mark no dataset; an administrator lowers a project's memory limit and raises its disk limit up to the ceiling of the install, and an owner who is no administrator can change no limit; an administrator lists the git hosts and the package hosts that the install may reach, each with its port, and an SSH git host with its host keys; a project that has just been registered has the default limits of line 6 of `E01`: 1 hour, 2 processors, 4 GB of memory, 10 GB of disk and 256 processes (all proposed); a disk limit above the ceiling of the install, which the test sets, is refused, and the answer names the ceiling; `pixi run test 174.6`, the task of 174.1 in the product's folder, exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E22: Bring the service up and sign in, line 12
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Design paradigm and boundaries, *Before the first run*, and `pyforge-pipeline-workbench:AD-10`, `pyforge-pipeline-workbench:AD-13`, `pyforge-pipeline-workbench:AD-21`, `pyforge-pipeline-workbench:AD-44`, `pyforge-pipeline-workbench:AD-9`, `pyforge-pipeline-workbench:AD-46`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, scenario `P0-017`

## Notes

- The containment trial needs a raised disk limit and low memory limits, and the trials set nothing by hand. The page for limits and the state that names one are 176.8, *An administrator sets a project's limits, and a run past one is stopped by its name*.
