---
id: 11
type: story
title: "People read the pages of reported runs by keyboard and by screen reader"
parent: epic-django-kedro-record-a-run-started-elsewhere
covers: [DJKDRO-CAP-11]
invariants: [INV-19, INV-24]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/EXPERIENCE.md]
after: [6, 7, 9]
refined: false
hitl: true
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# People read the pages of reported runs by keyboard and by screen reader

## Description

People walk the list of runs, the page of a reported run and the Access page by keyboard and by screen reader, and sign the record. What they find is fixed in this Story.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. This Story adds no test of its own unless a walk or the scan finds a fault, and each fault is fixed here and gets a test; the tests of `P0-003` for these pages stay green; the scan of Runs, of a reported run and of Access finds nothing in both themes, and the keyboard walk of the three ends; the screen-reader walks, with NVDA in Firefox and with VoiceOver in Safari (proposed), finish every step on the three pages; the walk with NVDA is made in Windows in a virtual machine and the one with VoiceOver on a borrowed Mac; without a Mac that one walk has a written waiver that ends before anyone outside the estate is offered the product (ruling 80); on a reported run that failed, the listener names the node that failed and why; the listener says which facts of a reported run the service checked and which it was only told (INV-24); each walk leaves a signed record with its commit, date, pages and result (INV-19); each page works with scripts off, live updates excepted, and no request leaves for another origin; the build check on the tokens passes; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-django-kedro-record-a-run-started-elsewhere/epic-django-kedro-record-a-run-started-elsewhere.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, section Invariants (INV-19 and INV-24), and section OKRs, The bar for the interface
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, `django-kedro:AD-51`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, scenario P0-003, the section Interface and access, and gate QG-006
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/EXPERIENCE.md, section Accessibility Floor
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/DESIGN.md, section Colors

## Notes

- Unknown: the operator says that the Windows virtual machine for the walk with NVDA stands, and which Mac is borrowed for the walk with VoiceOver or that its waiver is written (ruling 80)
