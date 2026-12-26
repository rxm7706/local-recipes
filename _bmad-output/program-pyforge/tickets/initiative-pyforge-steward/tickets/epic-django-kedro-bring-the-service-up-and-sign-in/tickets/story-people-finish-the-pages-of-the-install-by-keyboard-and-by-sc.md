---
id: 15
type: story
title: "People finish the pages of the install by keyboard and by screen reader"
parent: epic-django-kedro-bring-the-service-up-and-sign-in
covers: [DJKDRO-CAP-11]
invariants: [INV-19]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/EXPERIENCE.md]
after: [10, 11, 12, 13, 14]
refined: false
hitl: true
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# People finish the pages of the install by keyboard and by screen reader

## Description

People walk every page of the install by keyboard and by screen reader and sign the record, and what they find is fixed. Every step on those pages can then be finished by either.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. This Story adds no test of its own unless a walk finds a fault, and each fault is fixed here and gets a test; the tests of `P0-003` for the epic's pages stay green; the pages are sign-in, 'Not here', set-up, Your page, the list of projects, the form that registers one, and the label at the foot of every page of a trial install; the scan of each, in both themes, finds nothing (INV-19); a keyboard walk through each ends, with focus in the design's order, from the skip link to the page in reading order, and no trap; a screen-reader walk is made with NVDA in Firefox and with VoiceOver in Safari (proposed), and every step can be finished; the walk with NVDA is made in Windows in a virtual machine and the one with VoiceOver on a borrowed Mac; without a Mac that one walk has a written waiver that ends before anyone outside the estate is offered the product (ruling 80); each walk leaves a signed record with commit, date, pages and result, and none names a failure (`QG-006`); every page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-django-kedro-bring-the-service-up-and-sign-in/epic-django-kedro-bring-the-service-up-and-sign-in.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, section Invariants, INV-19
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, section Test Coverage Plan, P0, row P0-003
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, section NFR Test Coverage Plan, Interface and access, and Exit Criteria, gate QG-006
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/EXPERIENCE.md, section Accessibility Floor
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/DESIGN.md, section Colors

## Notes

- Unknown: the operator says that the Windows virtual machine for the walk with NVDA stands, and which Mac is borrowed for the walk with VoiceOver or that its waiver is written (ruling 80)
