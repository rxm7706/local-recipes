---
id: 8
type: story
title: "An administrator sets a project's limits, and a run past one is stopped by its name"
parent: epic-django-kedro-run-a-pipeline-from-a-page
covers: [DJKDRO-CAP-6, DJKDRO-CAP-10, E01-L06, E01-L21]
invariants: [INV-5, INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/wireframes/the-rest-of-the-map.html, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/mockups/watch.html]
after: [5]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# An administrator sets a project's limits, and a run past one is stopped by its name

## Description

An administrator sets how much time, processor, memory, disk and how many processes the runs of a project may have, and a run that passes one of these limits is stopped and names it. A limit that is above what the machine can give is refused, and the answer names the bound.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the page of limits and of the name of the limit on the page and in the API pass, and the refusal above the ceiling that 174.6 built stays green; the limit cases of `P1-010` that 174.8, 174.17 and 174.20 built stay green; a project that nobody has changed has the default limits of line 6 of `E01`: 1 hour, 2 processors, 4 GB of memory, 10 GB of disk and 256 processes, under a disk ceiling of 50 GB (all proposed); an administrator lowers each limit for one project on its settings page and raises its disk limit up to the ceiling there, and an account that is no administrator can do neither; for each lowered limit a sample that passes it and ignores the stop ends as `stopped`, and the page and the API name that limit (INV-5); a disk limit other than the default and the ceiling is in that check only if the containment trial found a way to read what a run uses, and it then holds while the supervisor is up; with the supervisor down the kernel still holds a run at the default disk limit, and a run whose limit was raised at the ceiling; a disk limit above the ceiling is refused, and the answer names the ceiling; a request for a run whose memory limit is above the machine's whole budget is refused, and the answer names the budget; each stopped run and each refusal gives the reason and one next act (INV-30); every sample of this Story that passes a limit and ignores the stop, fills a disk, floods or starts processes without end runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included, until the operator says otherwise (the Notes of Epic 174); the test lane built the product's packages, installed them into a clean environment and ran from there; the scan of the page, in both themes, finds nothing; the keyboard walk ends; the page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-django-kedro-run-a-pipeline-from-a-page/epic-django-kedro-run-a-pipeline-from-a-page.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, section E01: Run a pipeline from a page, lines 6 and 21, and section Invariants, INV-5
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, section Invariants and decisions, `django-kedro:AD-9`, `django-kedro:AD-17` and `django-kedro:AD-22`, and section Run states
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, section Test Coverage Plan, `P1-010`, and section QA Infrastructure Setup (Pre-Implementation), the hostile-project suite, and section Backend/Architecture Dependencies (Pre-Implementation), the containment trial
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/DESIGN.md, section Components
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/EXPERIENCE.md, sections State Patterns and What a Team May Change
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/wireframes/the-rest-of-the-map.html, state `psettings`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/mockups/watch.html, state `stopped`

## Notes

- Unknown: the operator looks at the first real page of `E16` a second time before more pages follow (ruling 47); the containment trial, and then the product manager, says whether the run engine can read how much disk a run uses; the architect says what ends a run that passes its processor limit or its process limit
- New against 174.6, which sets the limits by command: the page and the state that names the limit.
- Stories of other epics that this one names: 174.6, *An administrator registers a project and its marks by command*; 174.8, *A job runs in a sealed container and is stopped at its limits*; 174.17, *A requested run is fixed first, and then claimed by memory*; 174.20, *A run's end comes from its container, and a killed run gets an end state*.
- Check beyond the criteria: a run that tries to raise its own limit changes no value of its control group (source: test design, containment trial, the row *Outlive the time limit, raise a limit, ignore the stop*).
