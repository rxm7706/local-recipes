---
id: 9
type: story
title: "One command installs the service, or names what the machine lacks"
parent: epic-django-kedro-bring-the-service-up-and-sign-in
covers: [DJKDRO-CAP-2, DJKDRO-CAP-10, E22-L03, E22-M1]
okrs: [OKR-1]
invariants: [INV-11, INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, docs/dreams/pyforge-steward.md]
after: [4, 7, '174.30']
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# One command installs the service, or names what the machine lacks

## Description

An engineer runs one command on a prepared machine and reaches the signed-in, empty list of projects, and on a machine that lacks a prerequisite is told what is missing before anything changes. Each release records how many minutes that took.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the one command on a clean machine, of a missing prerequisite and of the timed script pass (this Story's part of `P1-013` and `P0-011`); with each prerequisite taken away in turn (Linux on x86-64 with systemd, Podman, OpenSSH, and root access at install) the installer names it, with the reason and one next act, and a snapshot of the machine before and after is the same (E22-L03, INV-30); without root and without the option `--trial` the missing one is root access, and the next act that the installer names is that option (ruling 85); on a clean machine that holds only the prerequisites, one command installs the service from one release archive, brings the rest, PostgreSQL included, and prints the set-up link and its code; the path from that link ends at the signed-in, empty list of projects, and the page is the same after a restart; after the install no process of the product runs as root, and every container belongs to the account for runs; the installed service holds no example value and refuses to start with one (INV-11); two installs by the command share no secret value, and no file of the release archive holds a secret that an install uses; the release archive holds no failure point, no test certificate, no test-only command and no `axe-core`, and a planted one of each fails the check (`django-kedro:AD-72`, rulings 81 and 102); a second run of the command over an install finds the existing database, changes nothing, says so and names the next step (ruling 86); at each release a timed script records the minutes from the install command to the signed-in list of projects on a clean reference machine, downloads included, and the figure stands on record beside the bands of OKR-1 (proposed) (E22-M1), and the record holds no set-up link, code or secret; every sample of this Story that takes a prerequisite away runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included, and the clean machine of this Story is the disposable virtual machine that the test design calls the installed machine (*QA Infrastructure Setup*, *Test Environments*), restored to a snapshot that holds the prerequisites alone; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-django-kedro-bring-the-service-up-and-sign-in/epic-django-kedro-bring-the-service-up-and-sign-in.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, section E22: Bring the service up and sign in, Done when and line 3
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, section OKRs, OKR-1
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, `django-kedro:AD-54`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, `django-kedro:AD-59`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, section Test Coverage Plan, P0 row P0-011 and P1 row P1-013
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, section NFR Test Coverage Plan, Measures, the row OKR-1
- dream — docs/dreams/pyforge-steward.md, the entry 'A product is built here, stands alone and moves as it is'

## Notes

- How a product is released from this repository, its tag included, stands in steward's Dream under the heading *A product is built here, stands alone and moves as it is*; the tag of a release is `<slug>-YYYY.M.D` (ruling 62). Where the packages are published stays open until the first release.
- It calls what makes the secrets (175.2) and what makes the set-up link and its code (175.4).
- Check beyond the criteria: on a host that runs SELinux the installer says that the host is untested (source: the spine, What must be proved first; test design, `P2-005`).
