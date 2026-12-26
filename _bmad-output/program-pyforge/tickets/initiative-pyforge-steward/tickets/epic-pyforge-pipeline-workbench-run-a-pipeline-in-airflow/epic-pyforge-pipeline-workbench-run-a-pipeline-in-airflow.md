---
type: epic
title: "Run a pipeline in Airflow (pyforge-pipeline-workbench E24; PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-32)"
parent: initiative-pyforge-steward
covers: [PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-32]
okrs: [OKR-2]
invariants: [INV-19, INV-24, INV-25, INV-26, INV-30, INV-31]
sources: [docs/dreams/pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: []
refined: true
risk: medium
---

# Run a pipeline in Airflow (pyforge-pipeline-workbench E24; PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-32)

## Description

A team that runs Airflow gets what the Dagster epic gives: its project's runs execute in Airflow, the product checks and fixes each request, and the record names what Airflow does not give. A cancelled run reads as cancelled, although Airflow lists it as failed. It is the PRD's `E24`, the second epic of release Hand over.

## Outcome

A team outside the estate runs its pipelines on its own Airflow and reads them here.

## OKRs

The PRD's rows as written, without their links. Each band stays a proposal until its figure has been measured (ruling 35).

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-2** Outside teams | Teams outside the maintainers that ran their own project for 30 days and said so in public | 0 | 3 | 10 | 40 | Adopters file and issue tracker, six months after the product is first offered outside | E05, E06, E11, E12, E13, E14, E15, E24, E32, E33 |

## Invariants

The rules that the acts and the pages of this epic must keep. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-19 — Usable by keyboard and screen reader: This epic shall keep the rule as the PRD states it.
- INV-24 — Observed or reported: This epic shall keep the rule as the PRD states it.
- INV-25 — A plug-in admits what it weakens: This epic shall keep the rule as the PRD states it.
- INV-26 — No silent fallback: This epic shall keep the rule as the PRD states it.
- INV-30 — Every refusal explains itself: This epic shall keep the rule as the PRD states it.
- INV-31 — One look: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copies of the parent's `PPLWKB-CAP` lines and a line marked as this epic's own, binds the epic to what its brackets name in the PRD, the spine, the design, the test design or a ruling, as it is stated there. Those words govern, except where a Note of this epic decides a `Source conflict:`, or marks a part as parked or not carried here. The line here names the part, and states none of its figures or conditions.

A Story that covers a line owes all of what governs for that line or named part, whether or not its checks name each condition. Where several Stories cover the same line, they owe it together, and the one that comes last in the order of the store owes whatever the others' checks do not show. For conditions, the review of the last covering Story is the check.

- PPLWKB-CAP-32: WHERE a team picks Dagster or Airflow, the service shall hand over the whole run and record each guarantee given up. (E23, E24, INV-25)
- PPLWKB-CAP-10: WHEN the service refuses or ends something, the service shall name the reason and one next act. (INV-30)
- PPLWKB-CAP-11: The console shall let a person finish every step by keyboard or screen reader, in one look from the design's tokens. (INV-19, INV-31)
- E24-L01 (PRD `E24` line 1): This epic shall meet the line on a run that a person cancels as the PRD states it. ← PPLWKB-CAP-32
- E24-R01 (PRD `E24`, Delivers and Done when; `pyforge-pipeline-workbench:AD-26`): This epic shall meet the part on the same hand-over for Airflow 3 as the PRD and the spine state it. ← PPLWKB-CAP-32

## Done when

- The checks of `E23` pass against Airflow, on an outside team's own install.
- A cancelled run reads as cancelled and says that Airflow lists it as failed.
- The PRD's one numbered line under `E24` has a passing check.

## Boundaries

- Non-goal: Airflow before version 3; a library of Airflow inside the service (`pyforge-pipeline-workbench:AD-26`); the sentence on Dagster's web server, which is Dagster's own.
- Non-goal: an Airflow of the estate's own, which has none.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-32
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E24: Run a pipeline in Airflow
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E23: Run a pipeline in Dagster
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Capability map, the row E24, with `pyforge-pipeline-workbench:AD-26`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, sections Optional Parts and Timers
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the states turnon and parts

## Notes

- Decision: 2026-12-25 — this epic is cut into Stories as drafts, on the operator's word: "All of it - I want to reach a point where the entire product and all releases and planning complete - we can always edit and enhance as we progress and check / refine with every release - e.g revisit at run ready". Nothing of it is built before Story 202.1, the first of release Hand over, has read it again, and that reading may write a Story again or drop it.
- Waits on the Dagster epic because: the PRD's `E24` needs `E23`. It is brought in by an outside team that runs Airflow, since the estate has none; until such a team exists, this epic waits, and the hook records what an orchestrator runs.
- Source conflict: the PRD has the checks of `E23` pass against Airflow, and line 4 of `E23` speaks of Dagster's web server alone.
- Decision: 2026-12-25 — in each conflict that these Notes name, the entries follow the PRD, and a ruling where one speaks. This is the product owner's reading; whoever keeps the other document brings it into line, or says why not.
- Open question: the product manager, before release Hand over is revisited: which of `E23`'s checks hold for Airflow, and does Airflow need a sentence of its own where its address is entered?
- Open question: the architect, before release Hand over is revisited: which Airflow versions are supported, how does the task reach the team's Airflow, how does the service sign in to it, and how is a timer's schedule made there?
- Open question: steward, before release Hand over is revisited: how do the tests get an Airflow 3, which the library catalog does not list?
- Open question: the operator, before release Hand over is revisited: which outside team will try it?
- Parked: OKR-2 — it is counted six months after the product is first offered outside; no Story of this epic can take it.
- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
