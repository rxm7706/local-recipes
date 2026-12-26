---
id: 6
type: story
title: "A run that lacks something fixed is refused, with the way to fix it"
parent: epic-django-kedro-run-a-pipeline-from-a-page
covers: [DJKDRO-CAP-7, DJKDRO-CAP-10, E01-L05, E01-L22]
invariants: [INV-2, INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/mockups/run-form.html, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/mockups/receipt.html]
after: [5]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A run that lacks something fixed is refused, with the way to fix it

## Description

A run that lacks a commit, a package lock or the version of a pinned input never starts, and its receipt says which one is missing and how to put it right. A package that the lock names only as source is refused by its name until an owner of the project allows it.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the record and the receipt of a refused run, of an owner's leave for a source-only package (`P0-015`) and of the codes that this Story adds (`P1-021`) pass; the cases of `P0-025` for a missing item, which 174.17 built, stay green; a request without a commit, one for a commit without a package lock and one whose pinned input has no version are each refused, and none of them gets a run container (INV-2); the values that a job gets equal those of the stored fixed request, the comparison that the test design makes until the question on the clause of INV-2 on parameters has its answer; for a commit without a `pixi.lock`, one that holds a `uv.lock` alone included, the form and the receipt show the command that makes a `pixi.lock`, never the `uv lock` of the sketches, and a commit with the lock that this command made is accepted; a lock that names a package only as source is refused and the package is named, and the same request is accepted after an owner has allowed that package, which an account that is no owner cannot do; the reference project's lock, which names its own packages by a path in the commit, is accepted; each refused request leaves a run in state `refused`, whose receipt says what is missing and that nothing ran; each refusal has its code, the reason and one next act on the page and in the API, and a code without a test case fails the build (INV-30); the test lane built the product's packages, installed them into a clean environment and ran from there; to allow a source-only package is an act of the project settings, and where the registry names a flag for it, a call of it answers `capability_off` while that flag is off; the scan of the page, in both themes, finds nothing; the keyboard walk ends; the page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-django-kedro-run-a-pipeline-from-a-page/epic-django-kedro-run-a-pipeline-from-a-page.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, section E01: Run a pipeline from a page, lines 5 and 22, and section Invariants, INV-2 and INV-30
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, section Invariants and decisions, `django-kedro:AD-13`, `django-kedro:AD-15`, `django-kedro:AD-21` and `django-kedro:AD-47`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, section Test Coverage Plan, `P0-015`, `P0-025` and `P1-021`, and section Invariant coverage map
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/DESIGN.md, section Components
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/EXPERIENCE.md, sections State Patterns, Fill in a typed form and Read a finished run as a receipt
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/mockups/run-form.html, state `nolock`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/mockups/receipt.html, state `refused`

## Notes

- Unknown: the operator looks at the first real page of `E16` a second time before more pages follow (ruling 47); the product manager, with the architect, says what proves the clause of INV-2 on parameters that are not fixed
- Stories of other epics that this one names: 174.17, *A requested run is fixed first, and then claimed by memory*.
