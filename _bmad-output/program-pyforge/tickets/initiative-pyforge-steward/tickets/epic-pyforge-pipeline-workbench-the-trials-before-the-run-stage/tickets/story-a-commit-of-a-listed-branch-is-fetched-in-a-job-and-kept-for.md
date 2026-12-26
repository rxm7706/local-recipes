---
id: 13
type: story
title: "A commit of a listed branch is fetched in a job and kept for one project"
parent: epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage
covers: [PPLWKB-CAP-1, TRIAL-R11]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, docs/dreams/pyforge-pipeline-workbench.md]
after: [12]
refined: true
hitl: false
risk: high
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A commit of a listed branch is fetched in a job and kept for one project

## Description

The service fetches a commit of a listed branch in a job, and keeps the code as one archive for that project alone. An address outside the rules and a commit on no listed branch are refused.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the fetch of a commit, of the refused addresses and of the archive that one project keeps pass (this Story's part of `P0-015`, `P0-016` and `P0-023`); a branch and a tag each become a full commit id, and the job leaves one archive with its digest, which no process of the service opens; a file address, an address on a private network, a host that nobody listed, an address with a user or a password in it and a name that starts with a dash are each refused, and so is an SSH host whose key has changed; a commit that no listed branch holds is refused, also when the git host serves it by its id; a commit that was fetched before a force-push took it off its listed branch can still be used; no submodule and no large-file object is fetched; a second request of the same project for the commit starts no new fetch; a second project that names the same commit gets a fetch of its own and no byte of the first one's archive; where the owner has listed folders of the repository, the archive holds those and no other, and a changed list starts a new fetch (`pyforge-pipeline-workbench:AD-13`, `pyforge-pipeline-workbench:AD-61`); an address that is neither HTTPS nor SSH is refused; every sample of this Story that tries to reach a host that nobody listed runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included (ruling 78); on the disposable machine, `pixi run test-machine 174.13`, the task of 174.2 in the product's folder, runs every test of this Story and exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E01: Run a pipeline from a page, line 16
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-6`, `pyforge-pipeline-workbench:AD-46`, `pyforge-pipeline-workbench:AD-61`, `pyforge-pipeline-workbench:AD-62`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, scenarios `P0-015`, `P0-016` and `P0-023`; and section QA Infrastructure Setup (Pre-Implementation), *Hostile-project suite*, cases `repository` and `unlisted-commit`
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings (2026-12-23), ruling 23

## Notes

- Check beyond the criteria: a repository with a git filter and one with a very large tree are refused too (source: the test design, Hostile-project suite, case `repository`).
