---
id: 3
type: story
title: "Each job's disk quota is held by the kernel, with the supervisor down too"
parent: epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage
covers: [DJKDRO-CAP-1, TRIAL-R07]
invariants: [INV-5]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, docs/dreams/pyforge-pipeline-workbench.md]
after: [2]
refined: true
hitl: true
risk: high
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# Each job's disk quota is held by the kernel, with the supervisor down too

## Description

The files of all jobs live on a file system of a fixed size, where the kernel holds a quota in bytes and in files for each user id of a slot and for the build user. The machine's administrator runs the root step again, as root, to make it.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the quota in bytes and in files for each user id of a slot and for the build user pass (this Story's part of `P1-010`); on the virtual machine a process under each of the two user ids of a slot, and one under the build user, writes bytes until it is refused and then makes empty files until it is refused, and the kernel's own count for that id never passes its quota; the kernel's list of quotas shows both ids of every slot and the build user, in each slot one id with the default disk limit of 10 GB as its quota in bytes and the other with the ceiling of 50 GB, and each of the two with a quota of 1,000,000 files (all proposed); the same holds while no process of the product runs, so the quotas need no supervisor (INV-5); an id that has filled its quota stops no write of another id, and takes no space from the disk that holds the database's folder; the root step, run again with a higher ceiling or another number of files, moves that quota, and leaves the files that are there; every sample of this Story that fills a disk, floods or starts processes without end runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included (ruling 77); on the disposable machine, `pixi run test-machine 174.3`, the task of 174.2 in the product's folder, runs every test of this Story and exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E01: Run a pipeline from a page, line 6, the default and the ceiling; section E22: Bring the service up and sign in, line 1; and section Invariants, INV-5
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-9`, *Disk* and *Builds*, `pyforge-pipeline-workbench:AD-54`, `pyforge-pipeline-workbench:AD-60`, and section Assumptions
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, scenario `P1-010`; and section Dependencies & Test Blockers, *The trials: pass line, fail line, what falls*, the row on filling the disk
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings (2026-12-23), ruling 52

## Notes

- Unknown: The operator runs the root step again, as root, on the virtual machine.
- Check beyond the criteria: a file that a process in a rootless container writes counts against the quota of that container's user id. The spine lists this among the general knowledge that no input states and that a trial has to check (source: the spine, section Assumptions).
