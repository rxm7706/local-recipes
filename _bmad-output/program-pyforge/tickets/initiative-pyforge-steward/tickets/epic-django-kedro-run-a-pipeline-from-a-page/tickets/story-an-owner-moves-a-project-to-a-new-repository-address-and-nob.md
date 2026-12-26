---
id: 17
type: story
title: "An owner moves a project to a new repository address, and nobody else can"
parent: epic-django-kedro-run-a-pipeline-from-a-page
covers: [DJKDRO-CAP-6, DJKDRO-CAP-10, E01-L23]
invariants: [INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/wireframes/the-rest-of-the-map.html, docs/dreams/django-kedro.md]
after: [2, 7]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# An owner moves a project to a new repository address, and nobody else can

## Description

An owner gives a project a new repository address, and an audit event says who did it and when. A new run of an earlier commit is then accepted only if a listed branch at the new address holds it, and somebody who is no owner cannot make the change.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the change of address, of who may make it and of an earlier commit after it pass (this Story's part of `P0-032`); the owner changes the address in the console and once more through the API, and one audit event for each change says who and when; an account that may only start runs and an administrator without a grant on the project, both made by the test suite, try by every way in, are refused, and the address stays; a file address, a private network address and an address on a host that no administrator listed are each refused as a new address, and so is one that is neither HTTPS nor SSH; after the change a new run of an earlier commit that no listed branch at the new address holds is refused, and one that such a branch holds runs; the page says before the change what follows from it, and afterwards who changed the address and when; each refusal gives its reason and one next act, on the page and in the API (INV-30); a run that is queued when the address changes ends or goes on as the open question on it was answered; every sample of this Story that tries to reach a host that nobody listed runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included, until the operator says otherwise (the Notes of Epic 174); the test lane built the product's packages, installed them into a clean environment and ran from there; where the registry names a flag for changing the address, a call of it answers `capability_off` while that flag is off; the scan of the page, in both themes, finds nothing; the keyboard walk ends; the page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-django-kedro-run-a-pipeline-from-a-page/epic-django-kedro-run-a-pipeline-from-a-page.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, section E01: Run a pipeline from a page, lines 16 and 23, and section E05: Give each person the access they need, line 11
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, section Invariants and decisions, `django-kedro:AD-44`, `django-kedro:AD-45`, `django-kedro:AD-46` and `django-kedro:AD-61`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, section Test Coverage Plan, `P0-032`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/DESIGN.md, section Components
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/EXPERIENCE.md, section State Patterns
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/wireframes/the-rest-of-the-map.html, state `psettings`
- dream — docs/dreams/django-kedro.md, section Operator rulings (2026-12-23), ruling 44

## Notes

- Unknown: the operator looks at the first real page of `E16` a second time before more pages follow (ruling 47); the architect says whether a change of a project's repository address needs a sign-in confirmed in the last 10 minutes; the architect says what becomes of a run that is queued when its project gets a new repository address
- Operator, ruling 44, asked who may change the address: "An owner of the project". Until `E05` that is the one account.
- Check beyond the criteria: a commit that both addresses hold is fetched again from the new one after the change, and the archive that was kept from the old one is not used (source: `django-kedro:AD-61`).
