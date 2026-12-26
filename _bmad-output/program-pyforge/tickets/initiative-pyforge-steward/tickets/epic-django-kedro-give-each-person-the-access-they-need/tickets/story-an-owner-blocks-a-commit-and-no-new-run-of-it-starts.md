---
id: 12
type: story
title: "An owner blocks a commit, and no new run of it starts"
parent: epic-django-kedro-give-each-person-the-access-they-need
covers: [DJKDRO-CAP-4, DJKDRO-CAP-10, DJKDRO-CAP-11, DJKDRO-CAP-40, E05-L14]
invariants: [INV-16, INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/django-kedro-handoff.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/wireframes/the-rest-of-the-map.html, docs/dreams/django-kedro.md]
after: [3, '176.2', '176.6']
refined: false
hitl: false
risk: high
flag-exempt: standalone-product
---

# An owner blocks a commit, and no new run of it starts

## Description

An owner of a project blocks one commit by its id. Every new run of it is refused until an owner lifts the block, and a run of it that still waits is cancelled.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a block, of its lift and of the runs that it reaches pass (this Story's part of `P0-031`); before the block, a dialog says what follows and what it does not reach, as the design has it; a new run of a blocked commit is refused from the page, from the API and by a timer, until an owner lifts the block (E05-L14); a run of it that is `queued`, and a `waiting` one that the test suite seeds, ends as `cancelled`, and says who blocked the commit and when; a run that is going on is not stopped; the commits built on the blocked one still run, and the versions that it wrote stay; only an owner blocks and lifts, and each act leaves one audit event; after the lift the commit is accepted again; the supervisor checks the block again when it claims a run (`django-kedro:AD-15`); the scan of each page of this Story, in both themes, finds nothing; the keyboard walk ends; each page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-django-kedro-give-each-person-the-access-they-need/epic-django-kedro-give-each-person-the-access-they-need.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, section E05: Give each person the access they need, line 14
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, section Invariants and decisions, `django-kedro:AD-46`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, section Run states
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, section Test Coverage Plan, `P0-031`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/django-kedro-handoff.md, section Repeat: E04, E05, E07, E17
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/EXPERIENCE.md, section State Patterns, *A blocked commit*
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/DESIGN.md, the tokens and section Components
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/wireframes/the-rest-of-the-map.html, the state `psettings`
- dream — docs/dreams/django-kedro.md, section Operator rulings (2026-12-23), ruling 42

## Notes

- Operator, ruling 42, on blocking one commit: "No until E05, then yes".
- The refusal of a replay of a blocked commit is 189.3. A timer comes with `E18`, in release Watch.
- Stories of other epics that this one names: 176.2, *An owner says on which branches a commit may run*; 176.6, *A run that lacks something fixed is refused, with the way to fix it*.
