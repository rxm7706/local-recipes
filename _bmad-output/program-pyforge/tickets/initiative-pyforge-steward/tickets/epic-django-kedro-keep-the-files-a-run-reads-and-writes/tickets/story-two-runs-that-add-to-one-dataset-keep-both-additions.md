---
id: 6
type: story
title: "Two runs that add to one dataset keep both additions"
parent: epic-django-kedro-keep-the-files-a-run-reads-and-writes
covers: [DJKDRO-CAP-9, DJKDRO-CAP-10, E19-L03]
invariants: [INV-3]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/django-kedro-handoff.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/EXPERIENCE.md]
after: [2, 5, '176.13']
refined: false
hitl: false
risk: high
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-django-kedro-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# Two runs that add to one dataset keep both additions

## Description

Two runs that add to one dataset go on one after the other, so that both additions stay. The dataset's page says when a file imported in between is not in the newest version.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of two runs that add to one dataset and of a file imported between them pass (this Story's part of `P0-010`); of two runs that write one carried dataset, requested before the first ends, the second waits and its page says what it waits for, it starts only after the first has ended, and the dataset then holds what both added; the second run gets the newest version that exists when it leaves the queue, and its record names that version, while the record of a first run says that there was none; two runs that fill one cache go on together; a file imported while a run carries the dataset is recorded, and the dataset's page then opens with a notice that the version of that run does not hold the import, which version it was built on and how to keep both; two runs that write one dataset outside the store do not go on together, and each record marks it as unpinned; `pixi run test 178.6`, the task of 174.1 in the product's folder, exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there; the scan of each page of this Story, in both themes, finds nothing; the keyboard walk ends; each page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-django-kedro-keep-the-files-a-run-reads-and-writes/epic-django-kedro-keep-the-files-a-run-reads-and-writes.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, section E19: Keep the files a run reads and writes, line 3
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, section Invariants, INV-2 and INV-3
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, section Invariants and decisions, `django-kedro:AD-15`, `django-kedro:AD-21`, `django-kedro:AD-22`, `django-kedro:AD-64`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, section Capability map, the row E19
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, section Test Coverage Plan, P0-010
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/django-kedro-handoff.md, section Run: E19
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/DESIGN.md, the tokens and section Components
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/EXPERIENCE.md, section Find the run behind a version
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/EXPERIENCE.md, section State Patterns, A run, the row queued
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/EXPERIENCE.md, section Accessibility Floor

## Notes

- Check beyond the criteria: a later run that needs no such dataset starts while the second one waits, because a run that waits for a dataset is passed over (source: spine, `django-kedro:AD-22`).
