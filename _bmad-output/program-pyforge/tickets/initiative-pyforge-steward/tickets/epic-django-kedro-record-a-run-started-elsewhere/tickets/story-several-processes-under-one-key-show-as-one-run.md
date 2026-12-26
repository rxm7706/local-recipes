---
id: 7
type: story
title: "Several processes under one key show as one run"
parent: epic-django-kedro-record-a-run-started-elsewhere
covers: [DJKDRO-CAP-8, E16-L06]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md]
after: [5]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# Several processes under one key show as one run

## Description

A pipeline that runs as several processes under one run key shows as one run. Without a key each process shows as a part of a run and says that it is one.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of several processes under one key and without one pass (this Story's part of `P1-002`); processes that carry one value of the variable that the scheduler sets for the whole run show as one run, with the node states of all of them on one page; without such a value each process shows on its own and says that it is a part; two runs that share Kedro's own run id and carry different values show as two (`django-kedro:AD-27`); the same value sent with another project's token adds nothing to a run of this project; the run ends when, and in the state that, the answer to the open question on several processes says; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-django-kedro-record-a-run-started-elsewhere/epic-django-kedro-record-a-run-started-elsewhere.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, section E16: Record a run started elsewhere, line 6
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, `django-kedro:AD-27`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, scenario P1-002

## Notes

- Unknown: the architect says when a reported run of several processes ends, and in which state if they disagree
