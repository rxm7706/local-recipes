---
id: 22
type: story
title: "People finish the pages of a run by keyboard and by screen reader"
parent: epic-django-kedro-run-a-pipeline-from-a-page
covers: [DJKDRO-CAP-11]
invariants: [INV-19]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/mockups/receipt.html]
after: [6, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18]
refined: false
hitl: true
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# People finish the pages of a run by keyboard and by screen reader

## Description

Every step on the pages of a run can be finished by keyboard and by screen reader. People walk the pages and sign the record, and what they find is fixed here.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. This Story adds no test of its own unless a walk finds a fault, and each fault that a walk finds gets a test (this Story's part of `P0-003`); on every page of this epic and on the page of a reported run, the scan finds nothing in either theme, and a keyboard walk finishes every step (INV-19); a walk with NVDA in Firefox and one with VoiceOver in Safari (proposed) go through every page of this epic, finish every step on each and end with the listener naming the node that failed and why (INV-19); the walk with NVDA is made in Windows in a virtual machine and the one with VoiceOver on a borrowed Mac; without a Mac that one walk has a written waiver that ends before anyone outside the estate is offered the product (ruling 80); each walk leaves a signed record with its commit, date, pages and result, and none names a fault that is still open (gate `QG-006`); the pages work with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-django-kedro-run-a-pipeline-from-a-page/epic-django-kedro-run-a-pipeline-from-a-page.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, section Invariants, INV-19, and section The bar for the interface
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, section Invariants and decisions, `django-kedro:AD-18` and `django-kedro:AD-51`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, section Test Coverage Plan, `P0-003`, and section NFR Test Coverage Plan, Interface and access, and section Exit Criteria, `QG-006`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/DESIGN.md, sections Components and Colors
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/EXPERIENCE.md, sections State Patterns and Accessibility Floor
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/mockups/receipt.html, states `succeeded` and `reported`

## Notes

- Unknown: the operator says that the Windows virtual machine for the walk with NVDA stands, and which Mac is borrowed for the walk with VoiceOver or that its waiver is written (ruling 80)
- Each fault that is found gets a test. The watched session on the two kinds of run is 176.23, *People say what the service did not check of a reported run*.
