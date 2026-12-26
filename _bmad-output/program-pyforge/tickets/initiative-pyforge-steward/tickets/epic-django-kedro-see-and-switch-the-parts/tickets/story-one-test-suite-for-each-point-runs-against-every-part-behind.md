---
id: 2
type: story
title: "One test suite for each point runs against every part behind it"
parent: epic-django-kedro-see-and-switch-the-parts
covers: [DJKDRO-CAP-21, E17-L04]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md]
after: [1, '187.7', '187.9']
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product
---

# One test suite for each point runs against every part behind it

## Description

Each interface has one test suite, and the build runs it against every part that a release ships for it.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the suites, with a planted part that breaks a rule of a suite, pass; the build runs the suite of each extension point against every part that the release ships for it (E17-L04); one suite passes for files and for JSONB rows; a part that is registered and not run against its suite fails the build; the suite of an interface with no shipped part runs against a part of the test suite; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-django-kedro-see-and-switch-the-parts/epic-django-kedro-see-and-switch-the-parts.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, section E17: See and switch the parts, line 4
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, section Invariants and decisions, `django-kedro:AD-7`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, section Invariants and decisions, `django-kedro:AD-35`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, section Test Coverage Plan, `P1-019`
