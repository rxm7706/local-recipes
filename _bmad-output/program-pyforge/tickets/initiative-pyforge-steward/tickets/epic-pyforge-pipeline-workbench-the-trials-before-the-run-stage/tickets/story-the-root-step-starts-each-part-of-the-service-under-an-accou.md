---
id: 23
type: story
title: "The root step starts each part of the service under an account of its own"
parent: epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage
covers: [DJKDRO-CAP-1, E22-L01, TRIAL-R28]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, docs/dreams/pyforge-pipeline-workbench.md]
after: [5, 8, 11, 16]
refined: true
hitl: true
risk: high
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# The root step starts each part of the service under an account of its own

## Description

The root step brings the units, the database and the packages of one release onto a machine, and each part of the service starts under an account of its own. The machine's administrator runs it on both hosts, the workstation and the virtual machine, as root.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the units, of the account that each starts under and of the sockets that each may open pass (this Story's part of `P0-011`); on both hosts the units of `web`, `supervisor`, `gateway` and `database` start, each under its own account; no process of the product runs as root, and every container belongs to the account for runs; a shell as each account tries every folder and every socket of `access-table.md`, and opens those that its row allows and no other; the Podman socket of the account for runs opens for the supervisor and for no other part of the service, and the gateway's file socket for `web` alone; the database answers on a local socket only, no password for it is on the machine, and each account's role has the rights that the spine's table of components gives it; the root step, run again over the install with a newer build, starts that build and leaves the accounts, their folders and the data in place; nothing was set by hand on either host that the root step is meant to make; on both hosts `web` answers on the loopback address alone (`pyforge-pipeline-workbench:AD-54`); the release files belong to `install` and no other account can change them, and a member of the group of administrators starts and stops a unit without root (`pyforge-pipeline-workbench:AD-54`, `pyforge-pipeline-workbench:AD-59`); every sample of this Story that reads the host runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included (ruling 78); on the disposable machine, `pixi run test-machine 174.23`, the task of 174.2 in the product's folder, runs every test of this Story and exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E22: Bring the service up and sign in, line 1
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-2`, `pyforge-pipeline-workbench:AD-8`, `pyforge-pipeline-workbench:AD-54`, `pyforge-pipeline-workbench:AD-59`, section Design paradigm and boundaries, *Components and accounts*, and section What must be proved first
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, scenario `P0-011`; and section Dependencies & Test Blockers, *The trials: pass line, fail line, what falls*, the rows on service accounts and on sockets
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings (2026-12-23), rulings 34, 48, 52 and 59

## Notes

- Unknown: The operator runs the root step, as root, on the workstation and on the virtual machine.
- The relay, the runner and the quotas are built after this Story or beside it, so the root step has to run again over an install. The upgrade between releases is `E21`. One archive for others, and what names a missing prerequisite, come with 175.9, *One command installs the service, or names what the machine lacks*.
- Check beyond the criteria: after a restart of the virtual machine the four units are up again (source: PRD `E22`, *Done when*).
