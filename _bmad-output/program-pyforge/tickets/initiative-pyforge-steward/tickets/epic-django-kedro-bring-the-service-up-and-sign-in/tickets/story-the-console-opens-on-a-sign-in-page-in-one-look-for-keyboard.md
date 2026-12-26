---
id: 3
type: story
title: "The console opens on a sign-in page in one look, for keyboard and screen reader"
parent: epic-django-kedro-bring-the-service-up-and-sign-in
covers: [DJKDRO-CAP-10, DJKDRO-CAP-11]
invariants: [INV-19, INV-30, INV-31]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/ux-system-django-kedro.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/wireframes/the-rest-of-the-map.html]
after: [1, 2]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# The console opens on a sign-in page in one look, for keyboard and screen reader

## Description

A person who is not signed in gets a sign-in page, where the first administrator signs in with a password and a second factor by keyboard or screen reader, and a wrong address gets one plain page. Every page from here on takes its colours, sizes and fonts from the design's tokens, and the build checks it.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the sign-in page, of the page for an address that leads nowhere and of the build check on the tokens pass (this Story's part of `P0-003`, `P2-008`, `P1-021` and `P1-023`); a signed-out visit to an address of the console leads to the sign-in page, and after the sign-in back to that address; on that page the first administrator signs in with a password and a second factor, and a password alone is refused; a refused sign-in says on the page why and what to do next, and the same refusal through the API carries a reason and one next act (INV-30); an address that does not exist and a page whose permission check refuses, which a view of the test suite stands for until a page of a project exists, get the same page and status, which reads 'Either no such page exists, or it belongs to a project you have no access to'; the foot of each of the two pages names the version and the licence, and a signed-in person sees the top bar with what the answer to the open question on it says; the scan of both pages, in both themes, finds nothing; the keyboard walk ends; each page works with scripts off, live updates excepted; no request leaves for another origin; the build fails on a planted colour, size or font that is not a token (INV-31); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-django-kedro-bring-the-service-up-and-sign-in/epic-django-kedro-bring-the-service-up-and-sign-in.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, section E22: Bring the service up and sign in, line 5
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, section Invariants, INV-19, INV-30 and INV-31
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, `django-kedro:AD-43`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, `django-kedro:AD-51`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, section Test Coverage Plan, rows P0-003, P1-021, P1-023 and P2-008
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/DESIGN.md, sections Colors, Typography, Layout & Spacing and Components
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/EXPERIENCE.md, sections Information Architecture, State Patterns and Accessibility Floor
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/ux-system-django-kedro.md, Sketches that are behind
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/wireframes/the-rest-of-the-map.html, the state signin
- dream — docs/dreams/django-kedro.md, section Operator rulings, ruling 46

## Notes

- Unknown: the product manager says how INV-18, INV-21, INV-23 and INV-31 are checked; steward says which accessibility scanner joins the library catalog; the designer says what the top bar and the list of projects show in release Run; the designer says how the brand slot holds the product's name, and the operator says whether a sentence on a page may use a shorter form of it
- Operator, ruling 46: "Re-render pages, sketches per epic". The designer redraws the sketches that the epic names when the epic is taken up; until then the text of EXPERIENCE.md wins, and the sketch of sign-in still shows an identity provider that comes with `E05`.
- The check that only the design's tokens style a page is built here; the comparison of images waits for the receipt (176.5, *A finished run reads as a receipt of all that it was given*).
