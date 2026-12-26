---
id: 3
type: story
title: "An agent reads what a parameter means, and project text comes back as data"
parent: epic-django-kedro-let-an-agent-work-through-the-same-door
covers: [DJKDRO-CAP-25, E10-L03, E10-R01]
invariants: [INV-7]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md]
after: [2]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# An agent reads what a parameter means, and project text comes back as data

## Description

An agent reads what each parameter of a pipeline means. Text that a project wrote reaches it as data, and never inside the description of a tool.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests with a pipeline whose description holds an instruction pass; an agent reads of a parameter its name, its type, its limits, its description and its value, as the service holds them, and of a sensitive parameter its name with no value (E10-R01); the instruction comes back in the data of a result and stands in no tool's name, description or input schema (E10-L03); the same holds for log text and dataset values that hold an instruction; the door checks the caller's grants before it fetches any text; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-django-kedro-let-an-agent-work-through-the-same-door/epic-django-kedro-let-an-agent-work-through-the-same-door.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, section E10: Let an agent work through the same door, line 3
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, `django-kedro:AD-14`, `django-kedro:AD-48`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, section AI and probabilistic boundaries
