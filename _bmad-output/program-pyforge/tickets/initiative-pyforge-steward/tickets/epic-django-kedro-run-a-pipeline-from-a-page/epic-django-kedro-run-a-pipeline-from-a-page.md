---
type: epic
title: "Run a pipeline from a page (django-kedro E01; DJKDRO-CAP-5, DJKDRO-CAP-6, DJKDRO-CAP-7, DJKDRO-CAP-10, DJKDRO-CAP-11)"
parent: initiative-pyforge-steward
covers: [DJKDRO-CAP-5, DJKDRO-CAP-6, DJKDRO-CAP-7, DJKDRO-CAP-10, DJKDRO-CAP-11]
okrs: [OKR-1, OKR-5, OKR-10]
invariants: [INV-1, INV-2, INV-3, INV-4, INV-5, INV-6, INV-9, INV-17, INV-19, INV-30, INV-31]
sources: [docs/dreams/django-kedro.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/EXPERIENCE.md]
after: []
refined: false
risk: high
---

# Run a pipeline from a page (django-kedro E01; DJKDRO-CAP-5, DJKDRO-CAP-6, DJKDRO-CAP-7, DJKDRO-CAP-10, DJKDRO-CAP-11)

## Description

A person picks a pipeline and a commit of a registered project, and gets a run in a container of its own with a stored log, a run record and a true end state. The person can cancel it, and the same acts work through the HTTP API. It is the PRD's `E01` and its riskiest epic. The runner ships in the client package, which Epic 177 shares.

## Outcome

A person starts a real pipeline from a page and can believe what the page then says about it.

## OKRs

The PRD's rows as written, without their links. Each band stays a proposal until its figure has been measured (ruling 35).

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-1** Time to first run | Minutes from the install command to a finished sample run on a clean reference machine, downloads included | No shared install exists | 60 | 30 | 10 | Timed script on a clean machine, each release | E01, E06, E11, E22 |
| **OKR-5** Time to a true state | Longest time a run in the product's own container still shows `running` after its process is gone, counted while the service is up | No shared state exists | 5 min | 60 s | 15 s | Nightly test that kills processes; the administrator page | E01, E11 |
| **OKR-10** Estate pipelines | Pipelines of the reference project, out of 12, that run here with no change to their nodes and write the same outputs as on the host | 0 | 3 | 8 | 12 | Each pipeline run in both places against the same recorded answers of its outside sources, each release | E01, E19, E20 |

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-1 — No project code in the web process: This epic shall keep the rule as the PRD states it.
- INV-2 — Fixed before start: This epic shall keep the rule as the PRD states it.
- INV-3 — Honest data: This epic shall keep the rule as the PRD states it.
- INV-4 — Isolated runs: This epic shall keep the rule as the PRD states it.
- INV-5 — Limited runs: This epic shall keep the rule as the PRD states it.
- INV-6 — True end states: This epic shall keep the rule as the PRD states it.
- INV-9 — Facts come from the service: This epic shall keep the rule as the PRD states it.
- INV-17 — No silent calls: This epic shall keep the rule as the PRD states it.
- INV-19 — Usable by keyboard and screen reader: This epic shall keep the rule as the PRD states it.
- INV-30 — Every refusal explains itself: This epic shall keep the rule as the PRD states it.
- INV-31 — One look: This epic shall keep the rule as the PRD states it.

## Done when

- On a clean machine a sample project succeeds from the page and from the API, and a hostile sample project is contained while the service keeps answering (INV-1, INV-4; gate `QG-004`).
- Every kill of the run, the engine and the host reaches a true end state within the Passable band of OKR-5 (INV-6; gate `QG-009`).
- A run request with a missing commit, package lock or pinned input version is refused with its reason, and so is one for a commit on no branch that the project lists (INV-2, INV-30; ruling 23).
- Each of the PRD's 22 numbered lines under `E01` that did not move has a passing check (gate `QG-003`).

## Boundaries

- Non-goal: the live graph and log (`E02`); the typed form (`E03`); secrets and private repositories (`E20`); the block of a single commit (`E05`; ruling 42); keeping what a run wrote, which is Epic 178.
- Until `E05` the first administrator's account is the only one, and it is the owner of each project that it registers (ruling 29).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, DJKDRO-CAP-5, DJKDRO-CAP-6, DJKDRO-CAP-7, DJKDRO-CAP-10, DJKDRO-CAP-11
- dream — docs/dreams/django-kedro.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, section E01: Run a pipeline from a page
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, section Capability map, the row E01, and sections A run, end to end, Run states and Threat model
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/EXPERIENCE.md, sections State Patterns and Read a finished run as a receipt
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/mockups/receipt.html
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/django-kedro-handoff.md, section Run: E01

## Notes

- Decision: 2026-12-25 — the branch list of ruling 23 comes with this epic (PRD `E01` line 16), where it came with `E05`; the block of a single commit still comes with `E05` (DJKDRO-CAP-40). A disk limit that is neither the default nor the ceiling holds only if the containment trial finds a way to read what a run uses (PRD `E01` line 6).
- Decision: 2026-12-25, later the same day — an owner of a project changes its repository address in this epic (PRD `E01` line 23; ruling 44), and until `E05` that is the one account. A commit that no listed branch at the new address holds is refused from here on (`E05` line 11). That each secret entered for the old address counts as not set comes with `E20`, and the refusal of a replay with `E07`.
- Decision: 2026-12-25, later the same day — this epic is cut into Stories before the trials are read, and nothing of it is built before then. A trial's result may rewrite a Story (ruling 55).
- Decision: 2026-12-25 — the sketch that the References name is redrawn when this epic is taken up (ruling 46). Until then the text of `EXPERIENCE.md` wins, and the design's `ux-system-django-kedro.md` lists what differs under *Sketches that are behind*.
- Waits on the product's name (ruling 5) because: the PRD's decision *Name* makes it due before the first code, and it stands in the product's folder, packages, commands and tables. The Stories of this epic are cut without it, with `[NAME]` in its place (ruling 56).
- Assumption: the risk is a first guess from the test design's risks for this epic, to be set again when it is sliced.
