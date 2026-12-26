---
id: 12
type: story
title: "An administrator who lost the second factor gets back in from the machine"
parent: epic-django-kedro-bring-the-service-up-and-sign-in
covers: [DJKDRO-CAP-2, DJKDRO-CAP-11, E22-L13]
invariants: [INV-19]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/wireframes/the-rest-of-the-map.html]
after: [4, 9, '174.30']
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# An administrator who lost the second factor gets back in from the machine

## Description

An administrator who has lost the second factor gets a new set-up code from the installer on the machine itself, and with it gets back in. The code works once, and the last step of set-up names the command.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a new set-up code, of its one use and of the page that names the command pass (this Story's part of `P1-025`); on the machine itself, and without root access, which ruling 52 keeps for four other things, the installer gives a new set-up code (E22-L13); with that code the administrator gets back into the same account and ends with a second factor that works, and no second account comes of it; the same code is refused the second time, with the reason and one next act; no way in over the network gives a code; the last step of set-up names the command that gives a new code; what becomes of the lost factor is as the open question on it was answered; the scan of that page, in both themes, finds nothing; the keyboard walk ends (INV-19); the page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes; whether a wrong code counts against a limit, and whether an unused one ends, is as the answer to the open question on them says; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-django-kedro-bring-the-service-up-and-sign-in/epic-django-kedro-bring-the-service-up-and-sign-in.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, section E22: Bring the service up and sign in, line 13
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, `django-kedro:AD-43`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, `django-kedro:AD-54`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, section Test Coverage Plan, P1, row P1-025
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/DESIGN.md, section Components
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/EXPERIENCE.md, section People and Agents, the last step of set-up
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/wireframes/the-rest-of-the-map.html, the state setup

## Notes

- Unknown: the operator looks at the first real page of `E16` a second time before more pages follow (ruling 47); the product manager says whether the lost second factor stops working after a recovery; the product manager, with the architect, says whether a wrong set-up code counts against a limit and whether an unused code expires
- The design has the last step of set-up name that command, and 175.4 is built before the command exists.
- Check beyond the criteria: the sign-in that follows the recovery leaves an audit event (source: PRD, `E22` line 9), and neither the new code nor its link stands in a log of the service (source: the spine, Consistency conventions, the row Service log).
