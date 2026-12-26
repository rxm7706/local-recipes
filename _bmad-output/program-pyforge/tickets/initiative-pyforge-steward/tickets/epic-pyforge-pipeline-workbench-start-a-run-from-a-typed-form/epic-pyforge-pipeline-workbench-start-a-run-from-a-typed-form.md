---
type: epic
title: "Start a run from a typed form (pyforge-pipeline-workbench E03; PPLWKB-CAP-3, PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-14)"
parent: initiative-pyforge-steward
covers: [PPLWKB-CAP-3, PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-14]
okrs: [OKR-3, OKR-7, OKR-12, OKR-13]
invariants: [INV-1, INV-2, INV-7, INV-19, INV-20, INV-22, INV-30, INV-31]
sources: [docs/dreams/pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: []
refined: true
risk: high
---

# Start a run from a typed form (pyforge-pipeline-workbench E03; PPLWKB-CAP-3, PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-14)

## Description

One page lists every project a person may see. A person who does not write YAML starts a run with changed parameters, in a form built from the types that the pipeline declares, and finds past runs by project, pipeline, person and state. It is the PRD's `E03`. From here a request can carry parameter values, so it also takes over the part of `E01` line 2 that release Run left.

## Outcome

A person who writes no YAML changes a parameter, starts a run and finds it again.

## OKRs

The PRD's rows as written, without their links. Each band stays a proposal until its figure has been measured (ruling 35).

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-3** Unaided run | Share of Kedro users new to the console who change a parameter, run, and find the result without help in 5 minutes, less the time the pipeline and its first install take | Not possible | 60% | 80% | 90% | Watched sessions with 10 people, before each release that changes the console | E02, E03 |
| **OKR-7** Page time | 95th percentile time to a usable project, run or dataset page, at the reference load, for a commit the service has already read | No console exists | 1 s | 500 ms | 200 ms | Load test each release; the administrator page | E02, E03, E28 |
| **OKR-12** Started here | Share of the reference project's runs in a month that start from the page, a timer or the API, and not from a terminal or another job | 0% | 30% | 60% | 85% | The record, monthly from release Watch | E03, E18, E20, E21, E23, E31 |
| **OKR-13** Design tasks passed | Of the design's 8 tasks, those that 8 of 10 people pass with no help | None tested | 5 | 7 | 8 | The same watched sessions as OKR-3; a task counts once its epic has shipped, and the task of turning a part on counts once the parts page has (ruling 28) | E02, E03, E07, E16, E17, E19 |

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-1 — No project code in the web process: This epic shall keep the rule as the PRD states it.
- INV-2 — Fixed before start: This epic shall keep the rule as the PRD states it.
- INV-7 — Refuse by default: This epic shall keep the rule as the PRD states it.
- INV-19 — Usable by keyboard and screen reader: This epic shall keep the rule as the PRD states it.
- INV-20 — Behind a flag: This epic shall keep the rule as the PRD states it.
- INV-22 — The API can do what the console can: This epic shall keep the rule as the PRD states it.
- INV-30 — Every refusal explains itself: This epic shall keep the rule as the PRD states it.
- INV-31 — One look: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copies of the parent's `PPLWKB-CAP` lines and a line marked as this epic's own, binds the epic to what its brackets name in the PRD, the spine, the design, the test design or a ruling, as it is stated there. Those words govern, except where a Note of this epic decides a `Source conflict:`, or marks a part as parked or not carried here. The line here names the part, and states none of its figures or conditions.

A Story that covers a line owes all of what governs for that line or named part, whether or not its checks name each condition. Where several Stories cover the same line, they owe it together, and the one that comes last in the order of the store owes whatever the others' checks do not show. For conditions, the review of the last covering Story is the check.

Story 186.12 counts the numbered PRD lines of release Watch against the tests and signed reviews at the end of that release. That count finds a line with nothing behind it, not a missed condition.

- PPLWKB-CAP-3: IF a caller holds no grant on a project, THEN the service shall refuse every act by every way in. (E22, INV-7, INV-8)
- PPLWKB-CAP-10: WHEN the service refuses or ends something, the service shall name the reason and one next act. (INV-30)
- PPLWKB-CAP-11: The console shall let a person finish every step by keyboard or screen reader, in one look from the design's tokens. (INV-19, INV-31)
- PPLWKB-CAP-14: WHEN a person picks a pipeline, the console shall offer a form built from that pipeline's own typed parameters. (E03)
- E01-L02.2 (PRD `E01` line 2): This epic shall meet the part on a request with parameter values as the PRD states it. ← PPLWKB-CAP-14
- E03-L01 (PRD `E03` line 1): This epic shall meet the line on the form of a pipeline's parameters as the PRD states it. ← PPLWKB-CAP-14
- E03-L02 (PRD `E03` line 2): This epic shall meet the line on a parameter without a declared type as the PRD states it. ← PPLWKB-CAP-14
- E03-L03 (PRD `E03` line 3): This epic shall meet the line on a value that breaks a limit as the PRD states it. ← PPLWKB-CAP-14
- E03-L04 (PRD `E03` line 4): This epic shall meet the line on a start from a past run as the PRD states it. ← PPLWKB-CAP-14
- E03-L05 (PRD `E03` line 5): This epic shall meet the line on a project with several Kedro configurations as the PRD states it. ← PPLWKB-CAP-14
- E03-L06 (PRD `E03` line 6): This epic shall meet the line on a value that would change the catalog as the PRD states it. ← PPLWKB-CAP-14
- E03-L07 (PRD `E03` line 7): This epic shall meet the line on the tags of a request as the PRD states it. ← PPLWKB-CAP-14
- E03-L08 (PRD `E03` line 8): This epic shall meet the line on the commit at which the form opens as the PRD states it. ← PPLWKB-CAP-14
- E03-L09 (PRD `E03` line 9): This epic shall meet the line on the address of a run, a list and a log line as the PRD states it. ← PPLWKB-CAP-14
- E03-L10 (PRD `E03` line 10): This epic shall meet the line on a parameter that a project names as sensitive as the PRD states it. ← PPLWKB-CAP-14
- E03-M1 (OKR-3): This epic shall take the figure of OKR-3 as the PRD states it. ← PPLWKB-CAP-14
- E03-M2 (OKR-7): This epic shall take the figure of OKR-7 for a project page and the form as the PRD states it. ← PPLWKB-CAP-14
- E03-M3 (OKR-13; EXPERIENCE.md, Testing with Outside People): This epic shall take the figure of OKR-13 for the task on a changed parameter as the PRD and the design state it. ← PPLWKB-CAP-14

## Done when

- A pipeline that gains a typed parameter shows a new field with no change to the product.
- A person who writes no YAML starts a run with changed parameters, and finds past runs by project, pipeline, person and state.
- A value that the pipeline, the catalog or the project does not allow makes no run, and the refusal names why and one next act (INV-30).
- The scan, the keyboard walk and the signed screen-reader walks pass for every page this epic ships (INV-19; gate `QG-006`).
- Each of the PRD's 10 numbered lines under `E03`, and the part of `E01` line 2 that came here, has a passing check (gate `QG-003`).

## Boundaries

- Non-goal: the secrets themselves (`E20`); a timer (`E18`); loading a version by its tag (`E04`); replay and comparison (`E07`); a text about a parameter that a person wrote (`E28`); approval (`E09`).
- Non-goal: the live graph and log, which Epic 182 builds.
- Until `E05` the first administrator's account is the only one, and it is the owner of each project that it registers (ruling 29).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, PPLWKB-CAP-3, PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-14
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E03: Start a run from a typed form
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E01: Run a pipeline from a page, line 2
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Capability map, the row E03, with the decisions that every epic keeps
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, sections Information Architecture, Component Patterns, State Patterns and Key Screens, Fill in a typed form
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/mockups/run-form.html
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the states projects, noprojects and project
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/pyforge-pipeline-workbench-handoff.md, section Watch: E02, E03, E20, E18, E21

## Notes

- Decision: 2026-12-25 — release Watch is cut into Stories at draft level; Story 182.1 revisits this epic before anything of it is built.
- Open question (product owner, with the operator; before release Watch is revisited): the PRD delivers with `E03` a list of every project a person may see and a search of past runs, and no `PPLWKB-CAP` line states either. Stories 183.1 and 183.2 cover `PPLWKB-CAP-14` and `PPLWKB-CAP-3`.
- Open question (product manager, with the designer; before release Watch is revisited): whether the list of runs also filters by where a run ran, as `EXPERIENCE.md` (Information Architecture) names it. The PRD names four filters.
- Open question (architect; before release Watch is revisited): how an owner names a field that a form's value may change (`pyforge-pipeline-workbench:AD-16`).
- Open question (architect; before release Watch is revisited): how a run gets the value of a sensitive parameter that stands among the project's secrets. A secret reaches a run as an environment variable or a credential (`pyforge-pipeline-workbench:AD-12`), and no source joins one to a parameter.
- Open question (product manager; before release Watch is revisited): whether a reported run can be started again.
- Open question (product manager; before release Watch is revisited): which epic counts the design's task of fixing a refused run (OKR-13).
- Not carried here: the parts of `E03` line 1 from `E28` on, of line 7 from `E04` on and of line 9 from `E05` on, each named by its line.
- Decision: 2026-12-25 — the sketches that the References name are redrawn when this epic is taken up (ruling 46). Until then the text of `EXPERIENCE.md` wins.
- Decision: 2026-12-25 — where a source is silent or two disagree, the entries follow the PRD, and a ruling where one speaks. This is the product owner's reading; whoever keeps the other document brings it into line, or says why not.
- Parked: OKR-12 — no Story of this epic takes its figure; Stories 185.7 and 185.8 count it.
- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
