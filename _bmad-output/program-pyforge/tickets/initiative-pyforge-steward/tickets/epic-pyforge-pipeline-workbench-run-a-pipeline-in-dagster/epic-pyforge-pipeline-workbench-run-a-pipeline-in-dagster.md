---
type: epic
title: "Run a pipeline in Dagster (pyforge-pipeline-workbench E23; PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-32)"
parent: initiative-pyforge-steward
covers: [PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-32]
okrs: [OKR-11, OKR-12]
invariants: [INV-8, INV-17, INV-19, INV-20, INV-24, INV-25, INV-26, INV-30, INV-31]
sources: [docs/dreams/pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: []
refined: true
risk: high
---

# Run a pipeline in Dagster (pyforge-pipeline-workbench E23; PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-32)

## Description

A project owner picks Dagster as the place where the project's runs execute. The product checks the permission and fixes the request as always. Dagster then executes the whole run, and the hook reports it. The timers of the project move with it. It is the PRD's `E23`, the first of the two epics of release Hand over.

## Outcome

A team that has a Dagster starts and reads its runs here, and each run says which guarantees it did not have.

## OKRs

The PRD's rows as written, without their links. Each band stays a proposal until its figure has been measured (ruling 35).

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-11** Runs on record | Share of the reference project's runs in a week that have a record here, whoever started them | 0% | 90% | 98% | 100% | A count of its runs that the project keeps without the product's hook (see who counts), against the record, weekly from release Run | E16, E23 |
| **OKR-12** Started here | Share of the reference project's runs in a month that start from the page, a timer or the API, and not from a terminal or another job | 0% | 30% | 60% | 85% | The record, monthly from release Watch | E03, E18, E20, E21, E23, E31 |

## Invariants

The rules that the acts and the pages of this epic must keep. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-8 — One set of rules: This epic shall keep the rule as the PRD states it.
- INV-17 — No silent calls: This epic shall keep the rule as the PRD states it.
- INV-19 — Usable by keyboard and screen reader: This epic shall keep the rule as the PRD states it.
- INV-20 — Behind a flag: This epic shall keep the rule as the PRD states it.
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
- E23-L01 (PRD `E23` line 1): This epic shall meet the line on a timer that is handed to an orchestrator as the PRD states it. ← PPLWKB-CAP-32
- E23-L02 (PRD `E23` line 2): This epic shall meet the line on an orchestrator that is turned off as the PRD states it. ← PPLWKB-CAP-32
- E23-L03 (PRD `E23` line 3): This epic shall meet the line on a replay of a handed-over run as the PRD states it. ← PPLWKB-CAP-32
- E23-L04 (PRD `E23` line 4): This epic shall meet the line on what the console says of Dagster's web server as the PRD states it. ← PPLWKB-CAP-32
- E23-R01 (PRD `E23`, Delivers; `pyforge-pipeline-workbench:AD-26`): This epic shall meet the part on the hand-over of one whole run as the PRD and the spine state it. ← PPLWKB-CAP-32
- E23-R02 (PRD `E23`, Done when; INV-25): This epic shall meet the part on what the record says that Dagster does not give as the PRD and the spine state it. ← PPLWKB-CAP-32
- E23-M1 (OKR-11): This epic shall take the figure of OKR-11 as the PRD states it. ← PPLWKB-CAP-32
- E23-M2 (OKR-12): This epic shall take the figure of OKR-12 as the PRD states it. ← PPLWKB-CAP-32

## Done when

- A run asked for on a page executes in Dagster, and its record names each guarantee that Dagster does not give (INV-25).
- A timer that was handed over starts its pipeline once each time and never twice.
- With the part turned off, its timers are paused, and nothing runs in another place in its stead (INV-26).
- Each of the PRD's 4 numbered lines under `E23` has a passing check.

## Boundaries

- Non-goal: dependencies between pipelines, past dates filled in or retries, which stay the orchestrator's; a library of Dagster inside the service (`pyforge-pipeline-workbench:AD-26`); Airflow, which is the next epic.
- Non-goal: a run that keeps no data, which only the product's own container executes (`pyforge-pipeline-workbench:AD-39`).
- Touch point: `pyforge-atlas` — how its Dagster calls the client's `run` command; owner: atlas.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-32
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E23: Run a pipeline in Dagster
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Extension points
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Capability map, the row E23, with `pyforge-pipeline-workbench:AD-26` and `pyforge-pipeline-workbench:AD-7`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section The estate's Dagster translation, behind a sign-in
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, sections Optional Parts, Timers and Key Flows, Flow 5
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the states turnon, turnoff and parts
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, the row P1-008; the test design plans nothing else of this release

## Notes

- Decision: 2026-12-25 — this epic is cut into Stories as drafts, on the operator's word: "All of it - I want to reach a point where the entire product and all releases and planning complete - we can always edit and enhance as we progress and check / refine with every release - e.g revisit at run ready". Nothing of it is built before Story 202.1 has read it again, and that reading may write a Story again or drop it.
- Waits on the epics of `E16`, `E17` and `E18` because: the PRD's `E23` needs the hook, the seams with their flags and the timer. It also uses the approval of `E09`, the roles of `E05` and the replay of `E07`. The store holds `E09` and the Parts page as waits on Stories 193.3 and 194.8; the others come through Story 192.11. It is brought in when the estate starts its Dagster daemon.
- Decision: 2026-12-25 — the Parts page is not built here: the PRD has it built with the first part that a team chooses (`E17`). Story 202.2 adds Dagster to it.
- Source conflict: `pyforge-pipeline-workbench:AD-26` says that a handed-over run cannot save, and PRD `E23` says nothing of a pipeline that writes a store dataset.
- Source conflict: the design's sketch of turning Dagster off has Dagster keep its schedule until someone stops it there, while `pyforge-pipeline-workbench:AD-26` is to keep two clocks off one pipeline and PRD `E23` has a handed-over timer start its pipeline once each time and never twice.
- Source conflict: the design's sketch of turning Dagster on asks for a token, and the PRD and the spine name none.
- Decision: 2026-12-25 — in each conflict that these Notes name, the entries follow the PRD, and a ruling where one speaks. This is the product owner's reading; whoever keeps the other document brings it into line, or says why not.
- Open question: the architect, before release Hand over is revisited: may a handed-over run save to the store, and if not, what happens with a pipeline that has a store dataset among its outputs, and what does a replay compare?
- Open question: the architect, before release Hand over is revisited: who writes the Dagster job that calls the client's `run` command, with which token, and how does that environment get the code, the packages and the secrets?
- Open question: the architect, before release Hand over is revisited: how is a timer's schedule made in Dagster, how does a run that the schedule starts get its fixed request and its permission check, and what stops that schedule when the part is turned off?
- Open question: the architect, before release Hand over is revisited: when does a handed-over run that nobody hears from become `lost`, and how does the service sign in to a Dagster behind a gate of its own?
- Open question: steward, before release Hand over is revisited: which Dagster versions are supported and tested?
- Open question: the operator, before release Hand over is revisited: who lends the machines for the screen-reader walks?
- Open question: atlas, before release Hand over is revisited: how does the estate's Dagster come to call the client's `run` command?
- Waits on atlas because: Story 202.9 needs the estate's Dagster to call the client's `run` command, which is a change of atlas's own, with a Dream entry, a requirement line and a Story in atlas's initiative. None is minted yet.
- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
