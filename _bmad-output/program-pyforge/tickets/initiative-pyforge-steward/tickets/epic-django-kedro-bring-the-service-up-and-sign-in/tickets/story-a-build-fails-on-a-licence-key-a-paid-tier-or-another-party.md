---
id: 14
type: story
title: "A build fails on a licence key, a paid tier or another party's mark"
parent: epic-django-kedro-bring-the-service-up-and-sign-in
covers: [DJKDRO-CAP-12]
invariants: [INV-18, INV-21, INV-23]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md]
after: [9]
refined: false
hitl: true
risk: low
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A build fails on a licence key, a paid tier or another party's mark

## Description

On every merge a search over the product's source and its release archive fails the build on a licence key, a paid tier or another party's mark. The product ships every feature in one open-source edition under Apache-2.0.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a planted licence key, a planted paid tier and a planted mark pass (this Story's part of `P2-007`); on every merge a search runs over `src/domains/pyforge-pipeline-workbench/` and over the release archive, and a planted licence key, a planted paid tier and a planted mark of another party each fail the build (INV-18, INV-21); no licence key, account tier or paid tier stands in the source or the documentation, and the licence in the folder and in the archive is Apache-2.0; for each release a person signs a short review that no feature is held back, which no search can show (INV-18, ruling 100), and a written name review with commit, date and result stands before the first public package (INV-21); the script that INV-23 asks, which runs before each push from the operator's machine, as a pre-push hook, with its list in a private file outside the repository (rulings 73 and 108), fails on its planted case where it runs, and neither the script, its list nor that case stands in this repository (`P0-028`, INV-23); the review that a person signs for a release also says that each large addition since the first commit was read, and the build of a release fails without that line (INV-23, ruling 100); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-django-kedro-bring-the-service-up-and-sign-in/epic-django-kedro-bring-the-service-up-and-sign-in.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, section Invariants, INV-18, INV-21 and INV-23
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, `django-kedro:AD-54`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, `django-kedro:AD-56`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, section Test Coverage Plan, rows P0-028 and P2-007, and Invariant coverage map
- dream — docs/dreams/django-kedro.md, section Operator rulings, rulings 57 and 73

## Notes

- New against 174.1, *The product's folder builds, installs and tests its own packages*, which only puts the licence file in place: the search over the source and the archive, on every merge, with a planted case.
