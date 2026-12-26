---
type: epic
title: "Start a pipeline on a timer (pyforge-pipeline-workbench E18; PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-16)"
parent: initiative-pyforge-steward
covers: [PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-16]
okrs: [OKR-12]
invariants: [INV-7, INV-8, INV-19, INV-20, INV-22, INV-30, INV-31]
sources: [docs/dreams/pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: []
refined: true
risk: high
---

# Start a pipeline on a timer (pyforge-pipeline-workbench E18; PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-16)

## Description

A project owner gives a pipeline one schedule in words, such as every weekday at a time in a named zone. It asks for the same run each time, with fixed values, and its runs stand in the same list. It knows no other pipeline, fills in no past dates and retries nothing. It is the PRD's `E18`.

## Outcome

One pipeline starts by itself on its days, and the page names every time that did not start and why.

## OKRs

The PRD's rows as written, without their links. Each band stays a proposal until its figure has been measured (ruling 35).

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-12** Started here | Share of the reference project's runs in a month that start from the page, a timer or the API, and not from a terminal or another job | 0% | 30% | 60% | 85% | The record, monthly from release Watch | E03, E18, E20, E21, E23, E31 |

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-7 — Refuse by default: This epic shall keep the rule as the PRD states it.
- INV-8 — One set of rules: This epic shall keep the rule as the PRD states it.
- INV-19 — Usable by keyboard and screen reader: This epic shall keep the rule as the PRD states it.
- INV-20 — Behind a flag: This epic shall keep the rule as the PRD states it.
- INV-22 — The API can do what the console can: This epic shall keep the rule as the PRD states it.
- INV-30 — Every refusal explains itself: This epic shall keep the rule as the PRD states it.
- INV-31 — One look: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copies of the parent's `PPLWKB-CAP` lines and a line marked as this epic's own, binds the epic to what its brackets name in the PRD, the spine, the design, the test design or a ruling, as it is stated there. Those words govern, except where a Note of this epic decides a `Source conflict:`, or marks a part as parked or not carried here. The line here names the part, and states none of its figures or conditions.

A Story that covers a line owes all of what governs for that line or named part, whether or not its checks name each condition. Where several Stories cover the same line, they owe it together, and the one that comes last in the order of the store owes whatever the others' checks do not show. For conditions, the review of the last covering Story is the check.

Story 186.12 counts the numbered PRD lines of release Watch against the tests and signed reviews at the end of that release. That count finds a line with nothing behind it, not a missed condition.

- PPLWKB-CAP-10: WHEN the service refuses or ends something, the service shall name the reason and one next act. (INV-30)
- PPLWKB-CAP-11: The console shall let a person finish every step by keyboard or screen reader, in one look from the design's tokens. (INV-19, INV-31)
- PPLWKB-CAP-16: WHEN a pipeline's timer fires, the service shall request one run with its setter's rights at that moment. (E18)
- E18-L01 (PRD `E18` line 1): This epic shall meet the line on the number of timers on a pipeline as the PRD states it. ← PPLWKB-CAP-16
- E18-L02 (PRD `E18` line 2): This epic shall meet the line on the rights with which a timer requests a run as the PRD states it. ← PPLWKB-CAP-16
- E18-L03 (PRD `E18` line 3): This epic shall meet the line on the pause of a timer after refused starts as the PRD states it. ← PPLWKB-CAP-16
- E18-L04 (PRD `E18` line 4): This epic shall meet the line on a last run that is still going as the PRD states it. ← PPLWKB-CAP-16
- E18-L05 (PRD `E18` line 5): This epic shall meet the line on starts after downtime as the PRD states it. ← PPLWKB-CAP-16
- E18-L06 (PRD `E18` line 6): This epic shall meet the line on a short interval as the PRD states it. ← PPLWKB-CAP-16
- E18-L07 (PRD `E18` line 7): This epic shall meet the line on a change of the clocks as the PRD states it. ← PPLWKB-CAP-16
- E05-L11.2 (PRD `E05` line 11): This epic shall meet the part on a timer's run of a commit on no listed branch as the PRD states it. ← PPLWKB-CAP-16
- E18-M1 (OKR-12): This epic shall take the figure of OKR-12 as the PRD states it. ← PPLWKB-CAP-16

## Done when

- One pipeline of the reference project has started from a timer for four weeks, and the page names every time that did not start with its reason.
- A timer requests its run with its setter's rights of that moment, and three refused starts for a cause that only a person can remove pause it.
- The scan, the keyboard walk and the signed screen-reader walks pass for every page this epic ships (INV-19; gate `QG-006`).
- Each of the PRD's 7 numbered lines under `E18`, and the part of `E05` line 11 on a timer, has a passing check (gate `QG-003`).

## Boundaries

- Non-goal: an orchestrator. A timer knows no other pipeline, fills in no past dates and retries nothing; a team that needs those keeps its orchestrator.
- Non-goal: handing a timer over to an orchestrator (`E23`), a timer of a run that keeps no data (`E31`), and a mail or chat message when a timed run fails, which has no epic yet.
- Non-goal: the block of a single commit (`E05`; ruling 42).
- Until `E05` the first administrator's account is the only one, so a check of a grant taken away uses a database that the test suite makes (ruling 29).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-16
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E18: Start a pipeline on a timer
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Scope and non-goals, Never
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Capability map, the row E18, with the decisions that every epic keeps
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Timers
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the states timer and timers
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/pyforge-pipeline-workbench-handoff.md, section Watch: E02, E03, E20, E18, E21

## Notes

- Decision: 2026-12-25 — release Watch is cut into Stories at draft level; Story 182.1 revisits this epic before anything of it is built.
- Source conflict: PRD `E18` says that a timer asks for the same run each time, with fixed values, while `pyforge-pipeline-workbench:AD-25` lets a timer name one commit or the newest commit of a listed branch, and `pyforge-pipeline-workbench:AD-15` and the test design (`P0-029`) speak of a timer's newest commit.
- Open question (product manager, with the architect; before release Watch is revisited): whether a timer may follow the newest commit of a branch.
- Open question (product manager, with the designer; before release Watch is revisited): whether a schedule can also be written as cron.
- Open question (product manager; before release Watch is revisited): when a timer starts if its time of day does not exist, or comes twice, on a day of a change of the clocks. Line 7 asks only that the time of day is kept.
- Open question (keeper of the reference project; before release Watch is revisited): which pipeline runs on a timer for four weeks.
- Decision: 2026-12-25 — the part of `E05` line 11 on a timer, which Epic 176 left, is carried here as `E05-L11.2`.
- Decision: 2026-12-25 — where a source is silent or two disagree, the entries follow the PRD, and a ruling where one speaks. Where the PRD is silent on a commit, Story 185.1 carries the spine's choice and its open question. This is the product owner's reading; whoever keeps the other document brings it into line, or says why not.
- Decision: 2026-12-25 — the sketches that the References name are redrawn when this epic is taken up (ruling 46). Until then the text of `EXPERIENCE.md` wins.
- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
