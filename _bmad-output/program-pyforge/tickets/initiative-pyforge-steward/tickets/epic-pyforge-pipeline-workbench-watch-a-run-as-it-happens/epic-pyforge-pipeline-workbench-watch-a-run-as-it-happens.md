---
type: epic
title: "Watch a run as it happens (pyforge-pipeline-workbench E02; PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-13)"
parent: initiative-pyforge-steward
covers: [PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-13]
okrs: [OKR-3, OKR-7, OKR-8, OKR-13]
invariants: [INV-1, INV-4, INV-7, INV-17, INV-19, INV-20, INV-22, INV-24, INV-30, INV-31]
sources: [docs/dreams/pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: []
refined: true
risk: high
---

# Watch a run as it happens (pyforge-pipeline-workbench E02; PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-13)

## Description

Everyone allowed to see a run, which is one person until `E05`, watches its nodes change state on the pipeline graph beside its log, during the run and after it. It is the PRD's `E02`. It is the first epic of release Watch, so it holds the act that revisits the release before anything of it is built, and the proof that the PRD asks first: which of Kedro's runners report their nodes. A project's Kedro-Viz opens from here, built in a container and served where it shares nothing with the console.

## Outcome

A person follows a run from its page, without a terminal, and can believe what the page says when the connection has gone.

## OKRs

The PRD's rows as written, without their links. Each band stays a proposal until its figure has been measured (ruling 35).

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-3** Unaided run | Share of Kedro users new to the console who change a parameter, run, and find the result without help in 5 minutes, less the time the pipeline and its first install take | Not possible | 60% | 80% | 90% | Watched sessions with 10 people, before each release that changes the console | E02, E03 |
| **OKR-7** Page time | 95th percentile time to a usable project, run or dataset page, at the reference load, for a commit the service has already read | No console exists | 1 s | 500 ms | 200 ms | Load test each release; the administrator page | E02, E03, E28 |
| **OKR-8** Log delay | 95th percentile time from a run writing a line to a watching browser showing it, at the reference load | No console exists | 3 s | 1 s | 300 ms | Load test each release; the administrator page | E02 |
| **OKR-13** Design tasks passed | Of the design's 8 tasks, those that 8 of 10 people pass with no help | None tested | 5 | 7 | 8 | The same watched sessions as OKR-3; a task counts once its epic has shipped, and the task of turning a part on counts once the parts page has (ruling 28) | E02, E03, E07, E16, E17, E19 |

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-1 — No project code in the web process: This epic shall keep the rule as the PRD states it.
- INV-4 — Isolated runs: This epic shall keep the rule as the PRD states it.
- INV-7 — Refuse by default: This epic shall keep the rule as the PRD states it.
- INV-17 — No silent calls: This epic shall keep the rule as the PRD states it.
- INV-19 — Usable by keyboard and screen reader: This epic shall keep the rule as the PRD states it.
- INV-20 — Behind a flag: This epic shall keep the rule as the PRD states it.
- INV-22 — The API can do what the console can: This epic shall keep the rule as the PRD states it.
- INV-24 — Observed or reported: This epic shall keep the rule as the PRD states it.
- INV-30 — Every refusal explains itself: This epic shall keep the rule as the PRD states it.
- INV-31 — One look: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copies of the parent's `PPLWKB-CAP` lines and a line marked as this epic's own, binds the epic to what its brackets name in the PRD, the spine, the design, the test design or a ruling, as it is stated there. Those words govern, except where a Note of this epic decides a `Source conflict:`, or marks a part as parked or not carried here. The line here names the part, and states none of its figures or conditions.

A Story that covers a line owes all of what governs for that line or named part, whether or not its checks name each condition. Where several Stories cover the same line, they owe it together, and the one that comes last in the order of the store owes whatever the others' checks do not show. For conditions, the review of the last covering Story is the check.

Story 186.12 counts the numbered PRD lines of release Watch against the tests and signed reviews at the end of that release. That count finds a line with nothing behind it, not a missed condition.

- PPLWKB-CAP-10: WHEN the service refuses or ends something, the service shall name the reason and one next act. (INV-30)
- PPLWKB-CAP-11: The console shall let a person finish every step by keyboard or screen reader, in one look from the design's tokens. (INV-19, INV-31)
- PPLWKB-CAP-13: WHILE a run goes on, the console shall show each node's state on the graph beside the log. (E02)
- E02-L01 (PRD `E02` line 1): This epic shall meet the line on node states on the graph as the PRD states it. ← PPLWKB-CAP-13
- E02-L02 (PRD `E02` line 2): This epic shall meet the line on the log after a reconnect as the PRD states it. ← PPLWKB-CAP-13
- E02-L03 (PRD `E02` line 3): This epic shall meet the line on a project's own text as the PRD states it. ← PPLWKB-CAP-13
- E02-L04 (PRD `E02` line 4): This epic shall meet the line on a log past its size limits as the PRD states it. ← PPLWKB-CAP-13
- E02-L05 (PRD `E02` line 5): This epic shall meet the line on node states under Kedro's runners as the PRD states it. ← PPLWKB-CAP-13
- E02-L06 (PRD `E02` line 6): This epic shall meet the line on the build of Kedro-Viz as the PRD states it. ← PPLWKB-CAP-13
- E02-L07 (PRD `E02` line 7): This epic shall meet the line on a lost connection as the PRD states it. ← PPLWKB-CAP-13
- E02-L08 (PRD `E02` line 8): This epic shall meet the line on the list beside the graph as the PRD states it. ← PPLWKB-CAP-13
- E02-L09 (PRD `E02` line 9): This epic shall meet the line on what a screen reader announces as the PRD states it. ← PPLWKB-CAP-13
- E02-L10 (PRD `E02` line 10): This epic shall meet the line on the browser address of Kedro-Viz as the PRD states it. ← PPLWKB-CAP-13
- E02-L11 (PRD `E02` line 11): This epic shall meet the line on the script that a page sends as the PRD states it. ← PPLWKB-CAP-13
- E02-M1 (OKR-8): This epic shall take the figure of OKR-8 as the PRD states it. ← PPLWKB-CAP-13
- E02-M2 (OKR-7): This epic shall take the figure of OKR-7 for the page of a run as the PRD states it. ← PPLWKB-CAP-13
- E02-M3 (OKR-13; EXPERIENCE.md, Testing with Outside People): This epic shall take the figure of OKR-13 for the run status task as the PRD and the design state it. ← PPLWKB-CAP-13

## Done when

- At the estate's own load (ruling 35), a person who loses the connection and returns has missed no line.
- Under Kedro's sequential, thread and parallel runners, each node's true state shows, or the line on the runners has been changed as 182.2 found (gate `QG-010`).
- The row of the containment trial on Kedro-Viz has its result, and viewers are off where it failed (gate `QG-008`).
- A written line reaches a watching browser, and a run's page is usable, within the Passable bands of OKR-8 and OKR-7 at the estate's own load.
- The scan, the keyboard walk and the signed screen-reader walks pass for every page this epic ships (INV-19; gate `QG-006`).
- Each of the PRD's 11 numbered lines under `E02` has a passing check (gate `QG-003`).

## Boundaries

- Non-goal: the typed form and the search of past runs (`E03`); a secret and its masking (`E20`); replay and comparison (`E07`); dashboards (`E25`).
- Non-goal: what a run's page gave already in release Run, its state, its stored log and its receipt, which Epic 176 built.
- Until `E05` the first administrator's account is the only one, so a check of a person without a grant uses accounts that the test suite makes (ruling 29).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-13
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E02: Watch a run as it happens
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Scope and non-goals, the Releases table, the row Watch
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Capability map, the row E02, with the decisions that every epic keeps
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, sections Live Updates, State Patterns, Accessibility Floor and Key Screens, Watch the graph and the log
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/mockups/watch.html
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/pyforge-pipeline-workbench-handoff.md, section Watch: E02, E03, E20, E18, E21

## Notes

- Decision: 2026-12-25 — release Watch is cut into Stories at draft level, the lead session's choice under ruling 69 (operator, the same day: "we can always edit and enhance as we progress and check / refine with every release"). Story 182.1 revisits it before anything of it is built.
- Decision: 2026-12-25 — the PRD's Releases table asks, before release Watch starts, which of Kedro's runners report their nodes. Story 182.2 makes that proof, and every Story of the release that builds anything waits on it, through others where not directly. The spike on Kedro-Viz, 182.3, runs beside it.
- Source conflict: the spine's deferred table has the choice between the two private places of `pyforge-pipeline-workbench:AD-20` made when the store trial ends, which comes before `E04` in release Repeat, while `E02` needs it now. Story 182.2 tries both places.
- Source conflict: PRD `E02` line 9 allows a change of state to be announced at most once in its interval, while `EXPERIENCE.md` (Accessibility Floor) announces a refused, failed, stopped or lost run and a lost connection at once.
- Open question (product manager, with the designer; before release Watch is revisited): which of the two holds for those messages. Story 182.8 carries it.
- Open question (product manager, with the designer; before release Watch is revisited): what graph a reported run gets when the service cannot read its commit. The design has the node list take the log's place.
- Open question (operator; before release Watch is revisited): what figures stand for the estate's own load in the load test, and who runs the second machine. The test design assumes the most that the estate has had by then.
- Decision: 2026-12-25 — where a source is silent or two disagree, the entries follow the PRD, and a ruling where one speaks. This is the product owner's reading; whoever keeps the other document brings it into line, or says why not.
- Decision: 2026-12-25 — the sketches that the References name are redrawn when this epic is taken up (ruling 46). Until then the text of `EXPERIENCE.md` wins.
- Parked: OKR-3 — its figure for release Watch is taken by Epic 183, with the task that changes a parameter and runs.
- Not carried here: that a lost grant closes a live page within the time of `E05` line 8 is `E05`'s own line. This epic has the stream check the grant (`pyforge-pipeline-workbench:AD-24`).
- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
