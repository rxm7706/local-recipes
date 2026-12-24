---
type: epic
title: "Record a run started elsewhere (django-kedro E16; DJKDRO-CAP-8, DJKDRO-CAP-10, DJKDRO-CAP-11)"
parent: initiative-pyforge-steward
covers: [DJKDRO-CAP-8, DJKDRO-CAP-10, DJKDRO-CAP-11]
okrs: [OKR-11, OKR-13]
invariants: [INV-7, INV-19, INV-24, INV-30, INV-31]
sources: [docs/dreams/django-kedro.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/EXPERIENCE.md]
after: []
refined: false
risk: medium
---

# Record a run started elsewhere (django-kedro E16; DJKDRO-CAP-8, DJKDRO-CAP-10, DJKDRO-CAP-11)

## Description

A run started from a terminal, an agent's tool, a scheduled job or an orchestrator reports itself through a hook: commit, package lock, parameters, node states, datasets and end. It stands in the same list as the others, marked as reported. It is the PRD's `E16`, the reporting hook of ruling 11, and it gives the estate a use on the first day, because it needs no container.

## Outcome

The keeper of the estate's pipelines sees every run in one place, whoever or whatever started it.

## OKRs

The PRD's rows as written. Each band is a proposal, and the operator has agreed none.

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-11** Runs on record | Share of the reference project's runs in a week that have a record here, whoever started them | 0% | 90% | 98% | 100% | A run counter that the project keeps, against the record, weekly from release Run | E16, E23 |
| **OKR-13** Design tasks passed | Of the design's 8 tasks, those that 8 of 10 people pass with no help | None tested | 5 | 7 | 8 | The same watched sessions as OKR-3; a task counts once its epic has shipped | E02, E03, E07, E16, E17, E19 |

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-7 — Refuse by default: This epic shall keep the rule as the PRD states it.
- INV-19 — Usable by keyboard and screen reader: This epic shall keep the rule as the PRD states it.
- INV-24 — Observed or reported: This epic shall keep the rule as the PRD states it.
- INV-30 — Every refusal explains itself: This epic shall keep the rule as the PRD states it.
- INV-31 — One look: This epic shall keep the rule as the PRD states it.

## Done when

- The reference project's runs from a terminal, an agent's tool and its weekly job all stand in one list, each marked as reported (INV-24).
- With the service switched off, no such run stops or fails, and none ends more than 5 seconds later (*proposed*; gate `QG-009`).
- A project's own run counter, which does not use the hook, stands beside the record, so that OKR-11 can be read each week.
- Each of the PRD's 9 numbered lines under `E16` has a passing check (gate `QG-003`).

## Boundaries

- Non-goal: handing a run to an orchestrator (`E23`, `E24`); a cancel, a log or any isolation for a run that only reports itself.
- Touch point: `pyforge-atlas` — the hook in its lock and its settings; owner: atlas.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, DJKDRO-CAP-8, DJKDRO-CAP-10, DJKDRO-CAP-11
- dream — docs/dreams/django-kedro.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, section E16: Record a run started elsewhere
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, section Capability map, the row E16
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/EXPERIENCE.md, section State Patterns
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/mockups/receipt.html, its state reported
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/django-kedro-handoff.md, section Run: E16

## Notes

- Decision: 2026-12-24 — this epic may be built beside Epic 176, because the record does not know the run engine (the PRD's epic map; `django-kedro:AD-3`). Both ship the client package, so the first of the two to be sliced owns that package's first form.
- Waits on the product's name (ruling 5) because: no Story is minted before it.
- Assumption: the risk is a first guess from the test design's risks for this epic, to be set again when it is sliced.
