---
id: 14
type: story
title: "A package lock becomes an environment that belongs to one project"
parent: epic-django-kedro-the-trials-before-the-run-stage
covers: [DJKDRO-CAP-1, TRIAL-R12]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, docs/dreams/django-kedro.md]
after: [13]
refined: false
hitl: false
risk: high
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-django-kedro-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A package lock becomes an environment that belongs to one project

## Description

The supervisor builds a project's environment from its package lock alone, and keeps it for that project. A commit without a supported lock is refused, with the command that makes one.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the build from `pixi.lock`, of the refused locks and of the environment that one project keeps pass (this Story's part of `P0-023` and `P1-014`); a commit with a `pixi.lock` gives one image, for which the build installed what the lock names and resolved nothing, under a key that `environment-key.md` describes: project, lock, environment name and platform; the nearest lock counts, from the project's directory up to the root of the repository; a second commit with the same lock starts no build; a second project with the same lock gets an image of its own, with another id; a commit without a supported lock is refused, and the command that the refusal shows makes a lock that is accepted; a lock that names a package only as source is refused by that package's name, and one that names local packages by a path inside the commit, as the reference project's does, is accepted; a build that asks for a host that is not on the install's list does not reach it; two builds that are asked for at once run one after the other, under the build user's id and in no slot (`django-kedro:AD-9`); the build writes the list of the environment's packages in the CycloneDX form (`django-kedro:AD-13`); every sample of this Story that tries to reach a host that nobody listed runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included (ruling 78); on the disposable machine, `pixi run test-machine 174.14`, the task of 174.2 in the product's folder, runs every test of this Story and exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-django-kedro-the-trials-before-the-run-stage/epic-django-kedro-the-trials-before-the-run-stage.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, section E01: Run a pipeline from a page, lines 5 and 22
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, `django-kedro:AD-9`, *Builds*, `django-kedro:AD-13`, `django-kedro:AD-61`, and section Contract index
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, scenarios `P0-023` and `P1-014`; and section QA Infrastructure Setup (Pre-Implementation), *Hostile-project suite*, cases `cache-theft` and `build-backend`
- dream — docs/dreams/django-kedro.md, section Operator rulings (2026-12-23), ruling 33

## Notes

- Check beyond the criteria: the digest of the base image is kept with the image and is no part of the key, so a new base image rebuilds nothing (source: `django-kedro:AD-13`).
