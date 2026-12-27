---
id: 2
type: story
title: "The root step makes six accounts, and each opens only what its row allows"
parent: epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage
covers: [PPLWKB-CAP-1, E22-L01]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, docs/dreams/pyforge-pipeline-workbench.md]
after: [1, 32]
refined: true
hitl: true
risk: high
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# The root step makes six accounts, and each opens only what its row allows

## Description

The root step makes the six accounts of the service on a machine, with their folders, and a shell as any of them opens only what that account's row of the access table allows. The operator runs the root step once, as root, on the disposable virtual machine that 174.32 set up. A second command of the folder starts there the tests that only that machine may run.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the six accounts, of their folders and secrets and of what a shell as each may open pass (this Story's part of `P0-011`); on the virtual machine the root step makes six accounts, for runs, the web process, the run engine, the store, the database and the installer, and nobody can log in as any of them; `access-table.md` says which account may open which folder and which socket; a shell as each account tries every folder of the table, and opens those that its row allows and no other; a marked value in the secret folder of each account can be read by that account and by none of the other five; after the step no process of the product runs as root, and nothing asks for root again but for a higher ceiling of the disk limit, another number of files in a workspace, an upgrade that changes a unit or an account, and a restore on a clean machine (PRD `E22` line 1); a second run of the step ends well, makes no further account and leaves what the folders hold; the folder's second task, `test-machine`, which this Story adds, runs on the disposable machine every test that only that machine may run together with those of the lane, whole or for one Story, by the same rule for its exit code as `test` (174.1); on a machine on which `pixi run check-machine` (174.32) does not exit 0 it starts nothing and exits with another code, and is shown doing so; the folder's `README.md` says who runs the root step again there with a newer build; the account for runs has the ranges of user ids that the slots and the build user take (`pyforge-pipeline-workbench:AD-54`); the step makes each secret that `access-table.md` lists for an account, the cookie key of `web`, the sealing keys and the signing key of the supervisor among them, on the machine, each in the folder of that part's account, and none stands in the product's folder; every sample of this Story that reads the host runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included (ruling 78); on the disposable machine, `pixi run test-machine 174.2`, the task of this Story, runs every test of this Story and exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E22: Bring the service up and sign in, line 1
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-54`, `pyforge-pipeline-workbench:AD-59`, section Design paradigm and boundaries, *Components and accounts*, and section Contract index
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, scenario `P0-011`
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings (2026-12-23), rulings 22, 34, 48 and 52

## Notes

- Unknown: The operator runs the root step, as root, on the virtual machine of 174.32.
- Operator, ruling 34, on six system accounts: "Yes, six accounts"
- The rows of the table on sockets are written here and proved by 174.23, *The root step starts each part of the service under an account of its own*, because no socket exists yet. Three of the four later uses of root come with later epics.
- This is the first form of what makes the secrets; 175.2, *An install makes its own secrets and answers on its own machine only*, takes it over for line 4 of `E22`.
- Check beyond the criteria: as the account `install`, which may read the kept files for a backup, try to change one; it is refused (source: `pyforge-pipeline-workbench:AD-59`).
