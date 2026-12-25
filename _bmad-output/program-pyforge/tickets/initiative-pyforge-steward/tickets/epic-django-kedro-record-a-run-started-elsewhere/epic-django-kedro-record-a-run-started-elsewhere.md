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

A run started from a terminal, an agent's tool, a scheduled job or an orchestrator reports itself through a hook: commit, package lock, parameters, node states, datasets and end. It stands in the same list as the others, marked as reported. It is the PRD's `E16`, the reporting hook of ruling 11, and it gives the estate a use on the first day, because it needs no container. It is built beside the thin path, with the sign-in and registration that it needs from Epic 175 (ruling 30), and ships with the run button, in release Run. A run of the reference project's Dagster jobs ends as `lost`, because those jobs hold no step that reports their end (ruling 39).

## Outcome

The keeper of the estate's pipelines sees every run in one place, whoever or whatever started it.

## OKRs

The PRD's rows as written, without their links. Each band stays a proposal until its figure has been measured (ruling 35).

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-11** Runs on record | Share of the reference project's runs in a week that have a record here, whoever started them | 0% | 90% | 98% | 100% | A count of its runs that the project keeps without the product's hook (see who counts), against the record, weekly from release Run | E16, E23 |
| **OKR-13** Design tasks passed | Of the design's 8 tasks, those that 8 of 10 people pass with no help | None tested | 5 | 7 | 8 | The same watched sessions as OKR-3; a task counts once its epic has shipped, and the task of turning a part on counts once the parts page has (ruling 28) | E02, E03, E07, E16, E17, E19 |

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
- Each of the PRD's 13 numbered lines under `E16` has a passing check (gate `QG-003`), line 8 once Epic 176 can fetch a commit.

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

- Decision: 2026-12-24 — this epic may be built beside Epic 176, because the record does not know the run engine (the PRD's epic map; `django-kedro:AD-3`). Both ship the client package, so the first of the two to be sliced owns that package's first form. (Replaced by the line of 2026-12-25 below.)
- Decision: 2026-12-25 — this epic is built beside the thin path of Epic 174, and stands before Epic 176 in the build order (ruling 30). Epics 174, 176 and 177 all ship a part of the client package, so the first of the three to be sliced owns that package's first form.
- Decision: 2026-12-25, later the same day — all five Run epics are cut into Stories together (ruling 55), so the first to be sliced is no longer an answer: Epic 174 stands first in the build order and owns the client package's first form. A Story of this epic that needs the package names a Story of Epic 174 in its `after`, and still waits for no trial. The hook sends small events of the product's own, and the service turns them into OpenLineage for others (ruling 50; `django-kedro:AD-27`). The first pages are built in the design's one direction, and the operator looks again when the first real page of this epic exists, before more pages follow (ruling 47).
- Decision: 2026-12-25 — the sketch that the References name is redrawn when this epic is taken up (ruling 46). Until then the text of `EXPERIENCE.md` wins, and the design's `ux-system-django-kedro.md` lists what differs under *Sketches that are behind*.
- Waits on the product's name (ruling 5) because: the PRD's decision *Name* makes it due before the first code, and it stands in the product's folder, packages, commands and tables. The Stories of this epic are cut without it, with `[NAME]` in its place (ruling 56).
- Assumption: the risk is a first guess from the test design's risks for this epic, to be set again when it is sliced.
