---
id: 3
type: story
title: "An administrator lists the parts and turns one on or off by command"
parent: epic-django-kedro-see-and-switch-the-parts
covers: [DJKDRO-CAP-21, E17-L05]
invariants: [INV-20]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, docs/dreams/django-kedro.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/EXPERIENCE.md]
after: [1, '175.1']
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product
---

# An administrator lists the parts and turns one on or off by command

## Description

An administrator lists each part with its point, its flag and what it weakens, and turns one on or off on the command line. Each change is on the record.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the list and of a change pass (this Story's part of `P0-027`); the command lists each part with its point, its flag, its default, its state and what it weakens; a change is a row in the database that wins over the default, and each change leaves one audit event (E17-L05, `django-kedro:AD-5`); a caller who is not an administrator is refused the list and the change; with a part's flag off in turn, its acts answer `capability_off` by every way in, and no act that was refused before is allowed (INV-20); a default turned off is replaced by nothing: the acts that need it are refused; no page lists the parts (ruling 28); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-django-kedro-see-and-switch-the-parts/epic-django-kedro-see-and-switch-the-parts.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, section E17: See and switch the parts, Delivers and line 5
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, section Shared nouns and seams, Extension points
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, section Invariants and decisions, `django-kedro:AD-5`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, section Invariants and decisions, `django-kedro:AD-7`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, section Test Coverage Plan, `P0-027`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/EXPERIENCE.md, section Optional Parts
- dream — docs/dreams/django-kedro.md, section Operator rulings (2026-12-23), ruling 28

## Notes

- Operator, ruling 28, on the parts page: "Hold the page".
- 175.1 built the flag of each group of acts and the audit event of its change; this Story gives each part its flag and the list of parts.
- Stories of other epics that this one names: 175.1, *A capability is switched by its flag, and off removes no check*.
