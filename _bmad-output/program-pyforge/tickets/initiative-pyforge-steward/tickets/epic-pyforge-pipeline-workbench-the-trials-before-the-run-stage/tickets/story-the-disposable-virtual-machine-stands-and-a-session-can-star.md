---
id: 32
type: story
title: "The disposable virtual machine stands, and a session can start its tests there"
parent: epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage
covers: [DJKDRO-CAP-1, TRIAL-R30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, docs/dreams/pyforge-pipeline-workbench.md]
after: [1]
refined: true
hitl: true
risk: medium
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# The disposable virtual machine stands, and a session can start its tests there

## Description

Steward sets up the virtual machine on which the samples run that destroy, flood or read a host, marks it as disposable and takes a snapshot of it. The operator does the steps that need root. A command says whether a machine is that machine, and the folder's `README.md` says how a session uses it.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the command on a machine without the mark, and on one that lacks each needed thing in turn, pass; `pixi run check-machine`, a task that this Story adds to the product's folder, exits 0 on the virtual machine of ruling 48, which carries the mark and has Linux on x86-64 with systemd, Podman, OpenSSH, 4 processors and 16 GB of memory; where one of these is missing it exits with another code and names each thing that is missing; on a machine without the mark it exits with another code and changes nothing; the machine goes back to a snapshot that holds the prerequisites alone, after which a file made since the snapshot is gone and `pixi run check-machine` exits 0 again; the folder's `README.md` says how a session reaches the machine, brings the built packages and their environment there, starts a task, fetches its report and restores the snapshot, and which of these steps need the operator because they need root; the account by which a session reaches the machine has root there without a password, which the operator sets up before the snapshot is taken, so the four Stories of ruling 119 whose tests install or run the root step there, 175.9, 176.20, 176.21 and 178.13, need no further act of the operator, and the root steps of the workstation stay the operator's; it names no machine, no address and no user; `pixi run test 174.32`, the task of 174.1 in the product's folder, exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section QA Infrastructure Setup, *Test Environments*, the installed machine, and the table of *Implementation Planning Handoff*
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section What must be proved first, *Two hosts*
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings (2026-12-23), rulings 48, 59, 77 and 78

## Notes

- Unknown: The operator does the steps that need root: the virtual machine, its prerequisites and its snapshot.
- 174.2, *The root step makes six accounts, and each opens only what its row allows*, is the first Story that uses the machine. It adds the task `test-machine`, which starts samples there.
- It is no runner: nothing starts by itself on this machine. When the estate's own runner comes is open (rulings 48, 59 and 60).
