---
id: 11
type: story
title: "Every numbered line of the release has a test or a signed review"
parent: epic-django-kedro-keep-the-files-a-run-reads-and-writes
covers: [DJKDRO-CAP-9, RUN-R01]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/django-kedro-handoff.md]
after: [10, '175.15', '176.20', '176.22', '177.8', '177.11']
refined: false
hitl: false
risk: low
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# Every numbered line of the release has a test or a signed review

## Description

A manifest names, for each numbered line of the four epics of release Run, the test or the signed review that proves it, and says which line has neither. When none is left without one, gate `QG-003` passes.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the manifest, with a planted line without a marker and a marker that names no line, pass (this Story's part of `P1-025`); the manifest reads the markers of the tests and the signed reviews, and gets its list of the numbered lines, and the place of the signed reviews, in the way that the open question on them was answered; a planted line without a marker is named, and so is a marker that names no line; for each numbered line of `E22`, `E01`, `E16` and `E19`, moved and held lines left out, and for each invariant in scope, it names a passing test or a signed review (gate `QG-003`); it runs from the installed packages and reads nothing outside the product's folder (`django-kedro:AD-56`); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-django-kedro-keep-the-files-a-run-reads-and-writes/epic-django-kedro-keep-the-files-a-run-reads-and-writes.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, sections E22, E01, E16 and E19, the numbered lines
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, `django-kedro:AD-56`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, section Exit Criteria, `QG-003`, section Test Coverage Plan, P1-025, and Appendix A, *Tagging*
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/django-kedro-handoff.md, sections Run: E22, Run: E01, Run: E16 and Run: E19

## Notes

- Unknown: the architect says where the coverage manifest gets its list of the numbered lines, and where the signed reviews stand that it reads
- 174.1, *The product's folder builds, installs and tests its own packages*, sets the marker by which a test names its line.
- It comes after every Story that builds a numbered line. 177.10, *A week of the reference project's runs stands beside the project's own count*, and 176.23, *People say what the service did not check of a reported run*, hold none, so they may end later. If `E19` moves to Watch, it moves to Epic 176 with its line.
