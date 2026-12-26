---
id: 15
type: story
title: "A project gets a folder of the host that its runs can only read"
parent: epic-django-kedro-run-a-pipeline-from-a-page
covers: [DJKDRO-CAP-6, E01-L14]
invariants: [INV-3]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/wireframes/the-rest-of-the-map.html]
after: [2, 5]
refined: false
hitl: false
risk: medium
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-django-kedro-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A project gets a folder of the host that its runs can only read

## Description

An administrator attaches a folder of the host to a project, and the project's runs read what is in it and cannot change it. The record marks each dataset that came from there as unpinned.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of attaching a folder and of a run that reads it and cannot change it pass (this Story's part of `P1-025`); an administrator attaches a folder of the host to a project on its settings page, and an account that is no administrator cannot; attaching a folder of the host answers `capability_off` while the flag `project-setup` is off (ruling 82); a dataset that is named for the folder is copied from it into the workspace and read at its catalog path (`django-kedro:AD-21`); a sample reads a file from the folder, its attempts to write, change and delete there fail, and the folder is the same before and after the run; the record and the receipt mark each dataset that was read from the folder as unpinned (INV-3); every sample of this Story that reads or writes a folder of the host runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included, until the operator says otherwise (the Notes of Epic 174); on the disposable machine, `pixi run test-machine 176.15`, the task of 174.2 in the product's folder, runs every test of this Story and exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there; the scan of the page, in both themes, finds nothing; the keyboard walk ends; the page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-django-kedro-run-a-pipeline-from-a-page/epic-django-kedro-run-a-pipeline-from-a-page.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, section E01: Run a pipeline from a page, line 14, and section Invariants, INV-3
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, section Invariants and decisions, `django-kedro:AD-9` and `django-kedro:AD-21`, and section Before the first run
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, section Test Coverage Plan, `P1-025`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/DESIGN.md, section Components
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/EXPERIENCE.md, sections Information Architecture and State Patterns
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/wireframes/the-rest-of-the-map.html, state `psettings`

## Notes

- The folders of 174.6 are folders of the repository, an owner's. Attaching a folder of the host is an act of its own, an administrator's, and this Story builds it.
- Stories of other epics that this one names: 174.6, *An administrator registers a project and its marks by command*.
