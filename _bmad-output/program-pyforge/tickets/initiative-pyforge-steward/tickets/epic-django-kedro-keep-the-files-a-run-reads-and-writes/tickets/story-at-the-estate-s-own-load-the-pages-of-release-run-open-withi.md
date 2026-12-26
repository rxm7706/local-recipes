---
id: 12
type: story
title: "At the estate's own load the pages of release Run open within their band"
parent: epic-django-kedro-keep-the-files-a-run-reads-and-writes
covers: [DJKDRO-CAP-9, RUN-R02]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-architecture.md, docs/dreams/django-kedro.md]
after: [11]
refined: false
hitl: true
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# At the estate's own load the pages of release Run open within their band

## Description

A test-only command fills an install with projects and runs at the estate's own load, and a driver on a second machine opens its pages while four runs save at once. The record says how soon a project, a run and a dataset page is usable. The operator starts the second machine by hand.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the seeder, of the load driver and of its record, with a planted slow page, pass (this Story's part of `P1-004`); one test-only command, the load generator of `django-kedro:AD-72`, writes projects and runs through `record`, and takes the counts as settings, up to 100 projects and 10,000 runs; a run that the command wrote opens on its page and stands in the list of runs; no package and no release archive of the product holds that command (ruling 81); a driver on the second machine puts the estate's own load on the service, with its open pages and live runs and four saves at once, at no less than the projects and stored runs that the estate's own record holds, and the record of the test gives both (rulings 35 and 79); a project page, the page of a run and the page of a dataset are each usable, for a commit that the service has already read, within 1 second at the 95th percentile (OKR-7, Passable, proposed, gate `QG-009`); the figures stand on record with the commit, the date and the load that was used, and the record names no person and no machine; every sample of this Story that seeds more than a handful of runs or puts load on the service runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included (ruling 77); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-django-kedro-keep-the-files-a-run-reads-and-writes/epic-django-kedro-keep-the-files-a-run-reads-and-writes.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, section OKRs, the reference load and the row OKR-7
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, `django-kedro:AD-72`, and section What must be proved first, *Two hosts*
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, section Exit Criteria, `QG-009`, section Test Coverage Plan, P1-004, and section Measures
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-architecture.md, section Blockers to Fast Feedback, the row Load seeder
- dream — docs/dreams/django-kedro.md, section Operator rulings (2026-12-23), rulings 35, 76, 77, 79 and 81

## Notes

- The operator has given no figures for the estate's own load. Until then this Story takes what the test design assumes: the most projects, stored runs, open pages and live runs that the estate has had by then. The counts are settings, so other figures change no code. 182.12, *At the estate's own load the run page opens and a line arrives within their bands*, keeps the question.
- The live log, and with it OKR-8, comes with `E02`. 182.12, 190.6 and 192.10 run the load test of the later releases with the same command, the last of them at the reference load.
- It closes release Run: it waits for 178.11, *Every numbered line of the release has a test or a signed review*. No numbered line of the PRD holds the load test, so it carries `RUN-R02` and no marker of a numbered line. 176.23 and 177.10 may end later.
