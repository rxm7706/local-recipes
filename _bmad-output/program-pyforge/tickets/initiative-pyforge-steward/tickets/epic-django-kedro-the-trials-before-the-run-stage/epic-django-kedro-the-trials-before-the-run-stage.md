---
type: epic
title: "The trials before the Run stage (django-kedro; DJKDRO-CAP-1)"
parent: initiative-pyforge-steward
covers: [DJKDRO-CAP-1]
okrs: [OKR-5, OKR-10]
invariants: [INV-1, INV-4, INV-5, INV-17]
sources: [docs/dreams/django-kedro.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md]
after: []
refined: false
risk: high
---

# The trials before the Run stage (django-kedro; DJKDRO-CAP-1)

## Description

The architecture spine rests on choices that nobody has tried: one container for each run, one door out of it, accounts that keep the service's parts apart, and a reference project that runs unchanged. This epic builds only the thin path (the root step, the supervisor, one door with its relay, the client's runner, the import of a file by command, and a command that signs in and calls operations, with no console), and puts it through the containment trial and the reference run. `E16` is built beside it, with the sign-in and registration that it needs (ruling 30; Epics 175 and 177). Nothing else of the product is built until both trials are read.

## Outcome

The operator reads, row by row, whether a Kedro run can be isolated on one machine and what it costs, before any later epic builds on it.

## OKRs

The PRD's rows as written, without their links. Each band stays a proposal until its figure has been measured (ruling 35).

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-5** Time to a true state | Longest time a run in the product's own container still shows `running` after its process is gone, counted while the service is up | No shared state exists | 5 min | 60 s | 15 s | Nightly test that kills processes; the administrator page | E01, E11 |
| **OKR-10** Estate pipelines | Pipelines of the reference project, out of 12, that run here with no change to their nodes and write the same outputs as on the host | 0 | 3 | 8 | 12 | Each pipeline run in both places against the same recorded answers of its outside sources, each release | E01, E19, E20 |

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-1 — No project code in the web process: This epic shall keep the rule as the PRD states it.
- INV-4 — Isolated runs: This epic shall keep the rule as the PRD states it.
- INV-5 — Limited runs: This epic shall keep the rule as the PRD states it.
- INV-17 — No silent calls: This epic shall keep the rule as the PRD states it.

## Done when

- Every row of the containment trial stands recorded as pass or fail on the two hosts that the spine names, the estate's workstation and a virtual machine of 4 processors and 16 GB, except the row on Kedro-Viz, with the measurement and the settings of the host beside it (gate `QG-008`; INV-4, INV-5, INV-17). A host with SELinux is neither of them, and counts as untested until the trial has passed on one.
- The trial has said whether the run engine can read how much disk a run uses, and PRD `E01` line 6 and its run states hold the answer.
- `seed_gaps` has gone from the request to a closed record, and its outputs equal those of a run on the host against the same recorded answers, or each difference has a cause (OKR-10).
- The time from claim to first node stands recorded for 20 warm runs. At 10 seconds or less at the 95th percentile the spine's bar is met; over 60 seconds, ruling 10 goes back to the operator. The disk that the reference run uses stands recorded, and sets the disk size of the reference machine (ruling 35).
- Each failed row names the decision that falls and what takes its place. The spine has been changed to match, and each Story that rests on that decision has been written again, before Epic 176 and lines 2, 3, 7, 13 and 14 of `E22` (Epic 175) are built.

## Boundaries

- Non-goal: the store trial, which comes before `E04`; the row on Kedro-Viz and the proof of node states under Kedro's runners, which come before the Watch stage.
- Non-goal: a console, an installer for others, or any setting placed by hand that the design says the product makes.
- Touch point: `pyforge-atlas` — its pipeline `seed_gaps` is the reference run; owner: atlas.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, DJKDRO-CAP-1
- dream — docs/dreams/django-kedro.md, section Operator rulings
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, section What must be proved first, and section The reference project
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, section The trials: pass line, fail line, what falls
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-architecture.md, section BLOCKERS
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, section Scope and non-goals, the row Run, and section What the estate's own project needs first

## Notes

- Decision: 2026-12-24 — this epic is not in the PRD's epic map. The spine puts its trials before the first build, so they get an epic of their own; the rest of the stage follows the map as written.
- Decision: 2026-12-25 — Epics 175 and 177 no longer wait for this epic as wholes, because `E16` is built beside the thin path (ruling 30); `E01`, `E19` and lines 2, 3, 7, 13 and 14 of `E22` still wait. Rulings 39 and 40 keep the design that the trials test: the product's own run engine, with a container for each run.
- Decision: 2026-12-25, later the same day — the trials run by hand, on the estate's workstation and on a local virtual machine, and their results are kept as files (rulings 48 and 59). The runner of ruling 48 waits until the product's folder has a private repository, because this repository is public. The reference project is `pyforge-atlas` (ruling 51). The thin path opens the product's folder in this repository, with a lock of its own (rulings 49 and 57; `django-kedro:AD-56`). This epic is cut into Stories now, as the four others are (ruling 55). It stands first in the build order, so it owns the first form of the sign-in, which Epic 175 shares, and of the client package, which Epics 176 and 177 share.
- Waits on the product's name (ruling 5) because: the thin path is the first code, and the name stands in its folder, its package and its command. Its Stories are cut without the name, with `[NAME]` in its place (ruling 56).
- Waits on the testability seams, on whether the rows that fill a disk, flood or fork may run on the workstation, and, with the first commit of code, on where the check of INV-23 runs, where people report a security problem, whether the product gets a public repository of its own, and what starts the test lanes, because: the parent's open questions to the architect, the operator and steward ask for them. The hosts are settled (rulings 48 and 59). The table of which account may open which folder and socket falls to `E22`, and the containment trial needs it first (`django-kedro:AD-59`; test design, improvement 4).
- Assumption: the risk is a first guess from the test design's risks for this epic, to be set again when it is sliced.
