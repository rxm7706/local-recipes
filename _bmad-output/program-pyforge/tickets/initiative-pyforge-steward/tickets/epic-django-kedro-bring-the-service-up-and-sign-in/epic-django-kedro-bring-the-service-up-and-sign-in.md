---
type: epic
title: "Bring the service up and sign in (django-kedro E22; DJKDRO-CAP-2, DJKDRO-CAP-3, DJKDRO-CAP-4, DJKDRO-CAP-10, DJKDRO-CAP-11, DJKDRO-CAP-12)"
parent: initiative-pyforge-steward
covers: [DJKDRO-CAP-2, DJKDRO-CAP-3, DJKDRO-CAP-4, DJKDRO-CAP-10, DJKDRO-CAP-11, DJKDRO-CAP-12]
okrs: [OKR-1]
invariants: [INV-7, INV-8, INV-11, INV-16, INV-18, INV-19, INV-20, INV-21, INV-22, INV-23, INV-30, INV-31]
sources: [docs/dreams/django-kedro.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/EXPERIENCE.md]
after: []
refined: false
risk: high
---

# Bring the service up and sign in (django-kedro E22; DJKDRO-CAP-2, DJKDRO-CAP-3, DJKDRO-CAP-4, DJKDRO-CAP-10, DJKDRO-CAP-11, DJKDRO-CAP-12)

## Description

An engineer runs one command on one Linux machine, signs in as the first administrator, and registers a project by its repository address and directory. Until `E05` that is the only account (ruling 29). It is the PRD's `E22`, small on purpose: it gives every later epic a place to stand, and with it the registry of operations, the permission check, the audit record and the first pages.

## Outcome

A team has the service running on its own machine, closed to everyone but the one account that the installer made, in one command.

## OKRs

The PRD's rows as written, without their links. Each band stays a proposal until its figure has been measured (ruling 35).

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-1** Time to first run | Minutes from the install command to a finished sample run on a clean reference machine, downloads included | No shared install exists | 60 | 30 | 10 | Timed script on a clean machine, each release | E01, E06, E11, E22 |

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-7 — Refuse by default: This epic shall keep the rule as the PRD states it.
- INV-8 — One set of rules: This epic shall keep the rule as the PRD states it.
- INV-11 — No shared defaults: This epic shall keep the rule as the PRD states it.
- INV-16 — Append-only audit: This epic shall keep the rule as the PRD states it.
- INV-18 — Everything is open: This epic shall keep the rule as the PRD states it.
- INV-19 — Usable by keyboard and screen reader: This epic shall keep the rule as the PRD states it.
- INV-20 — Behind a flag: This epic shall keep the rule as the PRD states it.
- INV-21 — A clean name: This epic shall keep the rule as the PRD states it.
- INV-22 — The API can do what the console can: This epic shall keep the rule as the PRD states it.
- INV-23 — Nothing of the concept: This epic shall keep the rule as the PRD states it.
- INV-30 — Every refusal explains itself: This epic shall keep the rule as the PRD states it.
- INV-31 — One look: This epic shall keep the rule as the PRD states it.

## Done when

- A machine that holds only the prerequisites reaches a signed-in, empty list of projects, and shows the same page after a restart; the time taken is on record against the bands of OKR-1.
- Every operation is refused, through every way in, to an anonymous caller and to anyone without a grant (INV-7, INV-8).
- No role changes or deletes an audit event, through the product or in the database (INV-16).
- The scan, the keyboard walk and the signed screen-reader walk pass for every page this epic ships (INV-19; gate `QG-006`).
- Each of the PRD's 14 numbered lines under `E22` has a passing check (gate `QG-003`).

## Boundaries

- Non-goal: invitations and further local accounts, held until a team without an identity provider asks (ruling 29); sign-in through an identity provider, project roles and the granted right to register (`E05`); upgrade, backup and restore (`E21`); the signed offline archive (`E06`); private repositories and secrets (`E20`).
- Non-goal: reading a project's pipelines. This epic registers a project before the service has fetched it; Epic 176 fetches, reads and runs it.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, DJKDRO-CAP-2, DJKDRO-CAP-3, DJKDRO-CAP-4, DJKDRO-CAP-10, DJKDRO-CAP-11, DJKDRO-CAP-12
- dream — docs/dreams/django-kedro.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, section E22: Bring the service up and sign in
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, section Capability map, the row E22, with the decisions that every epic keeps
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/EXPERIENCE.md, section Information Architecture, and Flow 2
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/DESIGN.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/wireframes/the-rest-of-the-map.html, the sketches of sign-in, the first run and registering a project
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/django-kedro-handoff.md, section Run: E22

## Notes

- Decision: 2026-12-25 — this epic no longer waits on Epic 174 as a whole (ruling 30). Lines 4 to 6 and 8 to 12 of `E22` are what `E16` needs (the spine, *What must be proved first*), so they are built beside the thin path. Line 1, the root step, is part of the thin path. Lines 2, 3, 7, 13 and 14 wait until both trials are read, and each Story that holds one names Epic 174 in its `after`. The command of the thin path signs in too, so whichever of Epics 174 and 175 is sliced first owns the sign-in.
- Decision: 2026-12-25, later the same day — this epic is cut into Stories before the trials are read (ruling 55). What the line above says of waiting holds for building: lines 2, 3, 7, 13 and 14 of `E22` are not built before then, and a trial's result may rewrite a Story that holds one. Epic 174 stands first in the build order, so it owns the sign-in's first form. The first operation that has a flag comes with this epic, and with it the product's own fixture, which tests each capability with its flag on and off (ruling 54; test design, improvement 6). After the install, root is used for the four things that line 1 lists (ruling 52).
- Decision: 2026-12-25 — the sketches that the References name are redrawn when this epic is taken up (ruling 46). Until then the text of `EXPERIENCE.md` wins, and the design's `ux-system-django-kedro.md` lists what differs under *Sketches that are behind*.
- Waits on the product's name (ruling 5) because: the PRD's decision *Name* makes it due before the first code, and it stands in the product's folder, packages, commands and tables. The Stories of this epic are cut without it, with `[NAME]` in its place (ruling 56).
- Assumption: the risk is a first guess from the test design's risks for this epic, to be set again when it is sliced.
