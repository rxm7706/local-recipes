---
id: 23
type: story
title: "The root step starts each part of the service under an account of its own"
parent: epic-django-kedro-the-trials-before-the-run-stage
covers: [DJKDRO-CAP-1, E22-L01, TRIAL-R28]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, docs/dreams/django-kedro.md]
after: [5, 8, 11, 16]
refined: false
hitl: true
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# The root step starts each part of the service under an account of its own

## Description

The root step brings the units, the database and the packages of one release onto a machine, and each part of the service starts under an account of its own. The machine's administrator runs it on both hosts, the workstation and the virtual machine, as root.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the units, of the account that each starts under and of the sockets that each may open pass (this Story's part of `P0-011`); on both hosts the units of `web`, `supervisor`, `gateway` and `database` start, each under its own account; no process of the product runs as root, and every container belongs to the account for runs; a shell as each account tries every folder and every socket of `access-table.md`, and opens those that its row allows and no other; the Podman socket of the account for runs opens for the supervisor and for no other part of the service, and the gateway's file socket for `web` alone; the database answers on a local socket only, no password for it is on the machine, and each account's role has the rights that the spine's table of components gives it; the root step, run again over the install with a newer build, starts that build and leaves the accounts, their folders and the data in place; nothing was set by hand on either host that the root step is meant to make; on both hosts `web` answers on the loopback address alone (`django-kedro:AD-54`); the release files belong to `install` and no other account can change them, and a member of the group of administrators starts and stops a unit without root (`django-kedro:AD-54`, `django-kedro:AD-59`); every sample of this Story that reads the host runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included, until the operator says otherwise (the Notes of Epic 174); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-django-kedro-the-trials-before-the-run-stage/epic-django-kedro-the-trials-before-the-run-stage.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, section E22: Bring the service up and sign in, line 1
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, `django-kedro:AD-2`, `django-kedro:AD-8`, `django-kedro:AD-54`, `django-kedro:AD-59`, section Design paradigm and boundaries, *Components and accounts*, and section What must be proved first
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, scenario `P0-011`; and section Dependencies & Test Blockers, *The trials: pass line, fail line, what falls*, the rows on service accounts and on sockets
- dream — docs/dreams/django-kedro.md, section Operator rulings (2026-12-23), rulings 34, 48, 52 and 59

## Notes

- The relay, the runner and the quotas are built after this Story or beside it, so the root step has to run again over an install. The upgrade between releases is `E21`. One archive for others, and what names a missing prerequisite, come with 175.9, *One command installs the service, or names what the machine lacks*.
- Check beyond the criteria: after a restart of the virtual machine the four units are up again (source: PRD `E22`, *Done when*).
