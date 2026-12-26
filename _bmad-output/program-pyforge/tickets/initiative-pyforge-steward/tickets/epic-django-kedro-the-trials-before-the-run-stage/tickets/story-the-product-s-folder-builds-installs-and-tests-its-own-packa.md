---
id: 1
type: story
title: "The product's folder builds, installs and tests its own packages"
parent: epic-django-kedro-the-trials-before-the-run-stage
covers: [DJKDRO-CAP-1, TRIAL-R01, TRIAL-R01.2]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, docs/dreams/django-kedro.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, docs/dreams/pyforge-steward.md]
after: []
refined: false
hitl: true
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# The product's folder builds, installs and tests its own packages

## Description

The product has a folder of its own, `src/domains/pyforge-pipeline-workbench/`, with its manifest, its lock, its licence and the first form of two packages, the service's and the client's. One test lane builds both, installs them into a clean environment and runs there, and it fails when a module comes from the source folder. A CI job of its own starts that lane, and only when the folder changes. The operator turns on this repository's private vulnerability reporting, and runs the check for the earlier private proof before the code is pushed.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests for a module loaded from the source folder, for a planted import and for a planted read pass; the test lane built the product's packages, installed them into a clean environment and ran from there; the lane fails when a module of the product was loaded from the source folder; the service's package is `pyforge-pipeline-workbench`, imported as `pyforge_pipeline_workbench`, and the client's is `pyforge-pipeline-workbench-client`, imported as `pyforge_pipeline_workbench_client`; the command `pyforge-pipeline-workbench` comes with the client's package, and the service's package defines no command of that name (ruling 71); a CI job of the product's own started the lane for this pull request, and a change that touches no file of the folder does not start it (ruling 74); the product's lock carries test environments for Python 3.11, 3.12 and 3.13 and for pandas 2 and 3 (ruling 74), and the client's package is installed and imported in each; the folder imports nothing of the estate and reads nothing outside itself (ruling 57): a planted import of an estate package and a planted read of a path outside the folder each fail the lane; every file under `src/domains/pyforge-pipeline-workbench/` has a governing surface, because the lead has put the folder's glob on the ticket's `surface:` for `django-kedro`, with its scoped stamp, in the same pull request, and so has the file of that job; every `pixi.lock` under the folder, a sample project's too, is tracked, and no other file of the product is left out, because a `.gitignore` in the folder takes back in what the repository's own ignores; the pull request changes nothing outside `src/domains/pyforge-pipeline-workbench/` but the file of that job, the lead's surface lines on the ticket, its memlog line and its surface stamp; the operator has run the check of INV-23 (`P0-028`) before the push, with a script that a session wrote outside this repository and a list of names that only the operator holds (ruling 75), and it found nothing (ruling 73); a person has read the whole of this first commit before the push, and the record gives the date (INV-23, ruling 100); the record gives the date and the result, and neither the script, its list nor a name from the list stands in this repository; the folder holds the text of the Apache-2.0 licence, and a `SECURITY.md` that sends whoever finds a security problem to this repository's private vulnerability reporting, says that a report is answered within 14 days, and says what the isolation does not protect against; before the code is public, a look at the repository shows that its private vulnerability reporting is on, with the date on the record, and while it is off the code is not pushed (ruling 72, and the date that the PRD sets); a test names the line or rule that it covers by a marker, and a listing of the lane's tests shows it; it is written down which command and which exit code prove the success of `DJKDRO-CAP-1`, the capability that this epic covers

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-django-kedro-the-trials-before-the-run-stage/epic-django-kedro-the-trials-before-the-run-stage.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, section Scope and non-goals, *First, the trials*, and section Invariants, INV-23
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, `django-kedro:AD-1`, `django-kedro:AD-28`, `django-kedro:AD-56`, and section Structural seed and operations, *Folders*
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, scenario `P0-028`, gates `QG-003` and `QG-007`, and Appendix A, *Tagging*
- dream — docs/dreams/pyforge-steward.md, *A product is built here, stands alone and moves as it is*
- dream — docs/dreams/django-kedro.md, section Operator rulings (2026-12-23), rulings 56 to 58, 60, 65 to 67 and 71 to 75
- ticket — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Constraints, the lines on `django-kedro`

## Notes

- Unknown: the operator says whether the script of ruling 73 also runs before a push that an agent or another person makes
- Operator, ruling 60: "django-kedro is built here in local-recipes as a standalone, installable package." and "The product gets no repository of its own."
- This is the first commit of code, and it is public at once. The folder, the product's package and the command get their name here, `pyforge-pipeline-workbench` (rulings 65 to 67), and the client's package gets `pyforge-pipeline-workbench-client` (ruling 71).
- Three things have to be there with that commit: the glob on the ticket's `surface:`, which is the lead's bookkeeping and no work of this Story, because a tracked file without one is ungoverned and a glob without a file is stale; this repository's private vulnerability reporting, which only the operator turns on and which was not on when ruling 72 was given; and the operator's run of the check of INV-23. Its script and its list stay outside this repository (INV-23), so no Story here builds them: a session writes the script, and only the operator writes and holds the list (ruling 75).
- The lanes are defined in the product's folder. The job that starts them stands outside it, because a host may read its workflow files only at the top of a repository (test design, *Where CI lives*). Nobody has ruled its name.
- Decision: 2026-12-25 — the product has its name (rulings 65 to 68 of `docs/dreams/django-kedro.md`), so that question has left the Unknown line. Ruling 70 moved the trademark search to before the first release. Rulings 71 to 74 answer everything else that the line held. Ruling 75 says who writes the script of ruling 73. The line asks what is left: whether it also runs before a push that an agent or another person makes.
