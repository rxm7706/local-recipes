---
id: 9
type: story
title: "One command installs the service, or names what the machine lacks"
parent: epic-pyforge-pipeline-workbench-bring-the-service-up-and-sign-in
covers: [DJKDRO-CAP-2, DJKDRO-CAP-10, E22-L03, E22-M1]
okrs: [OKR-1]
invariants: [INV-11, INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, docs/dreams/pyforge-steward.md]
after: [4, 7, '174.30']
refined: true
hitl: false
risk: high
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# One command installs the service, or names what the machine lacks

## Description

An engineer runs one command on a prepared machine and reaches the signed-in, empty list of projects, and on a machine that lacks a prerequisite is told what is missing before anything changes. Each release records how many minutes that took.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the one command on a clean machine, of a missing prerequisite and of the timed script pass (this Story's part of `P1-013` and `P0-011`); with each prerequisite taken away in turn (Linux on x86-64 with systemd, Podman, OpenSSH, and root access at install) the installer names it, with the reason and one next act, and a snapshot of the machine before and after is the same (E22-L03, INV-30); without root and without the option `--trial` the missing one is root access, and the next act that the installer names is that option (ruling 85); on a clean machine that holds only the prerequisites, one command installs the service from one release archive, which `pixi run build-release` (name proposed), a task that this Story adds to the product's folder, writes with the two packages and a list of their digests, brings the rest, PostgreSQL included, and prints the set-up link and its code; the path from that link ends at the signed-in, empty list of projects, and the page is the same after a restart; after the install no process of the product runs as root, and every container belongs to the account for runs; the installed service holds no example value and refuses to start with one (INV-11); two installs by the command share no secret value, and no file of the release archive holds a secret that an install uses; the release archive holds no failure point, no test certificate, no test-only command and no `axe-core`, and a planted one of each fails the check (`pyforge-pipeline-workbench:AD-72`, rulings 81 and 102); a second run of the command over an install finds the existing database, changes nothing, says so and names the next step (ruling 86); at each release a timed script records the minutes from the install command to the signed-in list of projects on a clean reference machine, downloads included, and the figure stands on record beside the bands of OKR-1 (proposed) (E22-M1), and the record holds no set-up link, code or secret; the product's folder and the archive hold the guide of release Run in its first form, with the steps of the install, what the isolation does not protect against (the spine, *What this design does not protect against*), and that no personal data may be put in until its removal is decided (ruling 112); later Stories add to that one guide; every sample of this Story that takes a prerequisite away runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included, and the clean machine of this Story is the disposable virtual machine that the test design calls the installed machine (*QA Infrastructure Setup*, *Test Environments*), restored to a snapshot that holds the prerequisites alone; the install is broken off after each of its steps in turn, and says at which step it stopped, why, and that the same command goes on from there; the same command then ends in the same state as an install that nobody broke off, and starts no database afresh over one that it finds (`pyforge-pipeline-workbench:AD-54`); the installer ends with exit code 0 when it has installed or found nothing to do, 1 when it refused and changed nothing, 2 when the command was written wrongly, 3 when it was broken off, and 70 on a fault of its own (proposed), and each is shown; on the disposable machine, `pixi run test-machine 175.9`, the task of 174.2 in the product's folder, runs every test of this Story and exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-bring-the-service-up-and-sign-in/epic-pyforge-pipeline-workbench-bring-the-service-up-and-sign-in.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E22: Bring the service up and sign in, Done when and line 3
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section OKRs, OKR-1
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-54`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-59`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, P0 row P0-011 and P1 row P1-013
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section NFR Test Coverage Plan, Measures, the row OKR-1
- dream — docs/dreams/pyforge-steward.md, the entry 'A product is built here, stands alone and moves as it is'

## Notes

- How a product is released from this repository, its tag included, stands in steward's Dream under the heading *A product is built here, stands alone and moves as it is*; the tag of a release is `<slug>-YYYY.M.D` (ruling 62). Release Run is published on GitHub alone, and package indexes come with a later release (ruling 110); 178.16 publishes it.
- It calls what makes the secrets (175.2) and what makes the set-up link and its code (175.4).
- Check beyond the criteria: on a host that runs SELinux the installer says that the host is untested (source: the spine, What must be proved first; test design, `P2-005`).
