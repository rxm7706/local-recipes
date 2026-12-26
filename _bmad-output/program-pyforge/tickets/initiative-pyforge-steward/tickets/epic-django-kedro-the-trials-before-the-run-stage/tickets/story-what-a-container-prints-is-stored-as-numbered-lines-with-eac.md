---
id: 9
type: story
title: "What a container prints is stored as numbered lines, with each cut marked"
parent: epic-django-kedro-the-trials-before-the-run-stage
covers: [DJKDRO-CAP-1, TRIAL-R10]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md]
after: [8]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# What a container prints is stored as numbered lines, with each cut marked

## Description

What a container prints can be read back as numbered lines, in the order in which they were printed. Each place where the supervisor cut something is marked.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the numbered lines of a log and of each marked cut pass (this Story's part of `P1-010`); a job prints numbered lines while the supervisor is stopped and started again, and the stored lines are the printed ones, in order, with none missing and none twice; a line longer than 64 KB is cut, and the cut is marked; of a job that prints more than the 100 MB (proposed) that are kept, the start and the end are stored and the cut between them is marked; a log file that turned over before the supervisor had read it leaves a mark too; nothing that a container prints stands in the machine's journal; every sample of this Story that fills a disk, floods or starts processes without end runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included, until the operator says otherwise (the Notes of Epic 174); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-django-kedro-the-trials-before-the-run-stage/epic-django-kedro-the-trials-before-the-run-stage.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, section E01: Run a pipeline from a page, line 18, the log
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, `django-kedro:AD-23`, `django-kedro:AD-60`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, scenario `P1-010`; and section Dependencies & Test Blockers, *The trials: pass line, fail line, what falls*, the row on flooding
