---
id: 1
type: story
title: "The product's folder builds, installs and tests its own packages"
parent: epic-django-kedro-the-trials-before-the-run-stage
covers: [DJKDRO-CAP-1, TRIAL-R01, TRIAL-R01.2]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, docs/dreams/django-kedro.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, docs/dreams/pyforge-steward.md]
after: []
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# The product's folder builds, installs and tests its own packages

## Description

The product has a folder of its own, `src/domains/pyforge-pipeline-workbench/`, with its manifest, its lock, its licence and the first form of two packages, the service's and the client's. One test lane builds both, installs them into a clean environment and runs there, and it fails when a module comes from the source folder.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests for a module loaded from the source folder, for a planted import and for a planted read pass; the test lane built the product's packages, installed them into a clean environment and ran from there; the lane fails when a module of the product was loaded from the source folder; the folder imports nothing of the estate and reads nothing outside itself (ruling 57): a planted import of an estate package and a planted read of a path outside the folder each fail the lane; every file under `src/domains/pyforge-pipeline-workbench/` has a governing surface, because the lead has put the folder's glob on the ticket's `surface:` for `django-kedro`, with its scoped stamp, in the same pull request; every `pixi.lock` under the folder, a sample project's too, is tracked, and no other file of the product is left out, because a `.gitignore` in the folder takes back in what the repository's own ignores; the pull request changes nothing outside `src/domains/pyforge-pipeline-workbench/` but the lead's surface line on the ticket, its memlog line and its surface stamp; the check of INV-23 (`P0-028`) has run before the commit, and runs on every merge from that commit on, in the way that the open question on it was answered; the folder holds the text of the Apache-2.0 licence, and a `SECURITY.md` with the address that the open question on it gave, the time within which a report is answered and what the isolation does not protect against; a test names the line or rule that it covers by a marker, and a listing of the lane's tests shows it; it is written down which command and which exit code prove the success of `DJKDRO-CAP-1`, the capability that this epic covers

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-django-kedro-the-trials-before-the-run-stage/epic-django-kedro-the-trials-before-the-run-stage.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, section Scope and non-goals, *First, the trials*, and section Invariants, INV-23
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, `django-kedro:AD-1`, `django-kedro:AD-28`, `django-kedro:AD-56`, and section Structural seed and operations, *Folders*
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, scenario `P0-028`, gates `QG-003` and `QG-007`, and Appendix A, *Tagging*
- dream — docs/dreams/pyforge-steward.md, *A product is built here, stands alone and moves as it is*
- dream — docs/dreams/django-kedro.md, section Operator rulings (2026-12-23), rulings 56 to 58, 60 and 65 to 67
- ticket — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Constraints, the lines on `django-kedro`

## Notes

- Unknown: the operator says whether a trademark search clears the product's name; the architect says what the client's package is called, under which names the packages are imported, and which of the two brings the command; the operator says where people report a security problem, and in what time a report is answered; the operator, with the architect, says where the check of INV-23 runs and where its list is kept; steward says what starts the product's test lanes in this repository; steward says whether the product's lock may carry test environments for Python 3.11 to 3.13 and pandas 2 and 3
- Operator, ruling 60: "django-kedro is built here in local-recipes as a standalone, installable package." and "The product gets no repository of its own."
- This is the first commit of code, and it is public at once. The folder, the product's package and the command get their name here, `pyforge-pipeline-workbench` (rulings 65 to 67).
- Two things have to be there with that commit: the glob on the ticket's `surface:`, which is the lead's bookkeeping and no work of this Story, because a tracked file without one is ungoverned and a glob without a file is stale; and the answer on the check of INV-23.
- The lanes are defined in the product's folder. What starts them in this repository is steward's answer, and a change of steward's own.
- Decision: 2026-12-25 — the product has its name (rulings 65 to 68 of `docs/dreams/django-kedro.md`), so that question has left the Unknown line. The line keeps the trademark search, and the names that no ruling gives.
