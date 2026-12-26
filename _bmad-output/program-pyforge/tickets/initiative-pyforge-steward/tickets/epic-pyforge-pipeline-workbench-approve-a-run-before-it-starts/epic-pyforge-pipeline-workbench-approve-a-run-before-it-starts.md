---
type: epic
title: "Approve a run before it starts (pyforge-pipeline-workbench E09; PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-22, PPLWKB-CAP-24)"
parent: initiative-pyforge-steward
covers: [PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-22, PPLWKB-CAP-24]
okrs: [OKR-6]
invariants: [INV-2, INV-8, INV-10, INV-19, INV-20, INV-27, INV-30, INV-31]
sources: [docs/dreams/pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: []
refined: true
risk: high
---

# Approve a run before it starts (pyforge-pipeline-workbench E09; PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-22, PPLWKB-CAP-24)

## Description

A project owner decides which runs wait for approval, and an approver sees what will run, and what differs from the last run, before saying yes. It is the PRD's `E09`, the first epic of release Ask.

## Outcome

A run in a project that asks for approval cannot start without one, and its receipt and bundle name who gave it.

## OKRs

The PRD's rows as written, without their links. Each band stays a proposal until its figure has been measured (ruling 35).

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-6** Reviewer's answers | Time for a reviewer who had no part in the run, with only the evidence bundle, to answer five questions: who asked, who approved, what code, what data, what changed | Not possible | 30 min | 15 min | 5 min | Watched sessions with 3 reviewers, before the release that ships the bundle and yearly | E08, E09, E29 |

## Invariants

The rules whose check first comes due here, or that this epic extends to a new act or way in. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-2 — Fixed before start: This epic shall keep the rule as the PRD states it.
- INV-8 — One set of rules: This epic shall keep the rule as the PRD states it.
- INV-10 — People approve: This epic shall keep the rule as the PRD states it.
- INV-19 — Usable by keyboard and screen reader: This epic shall keep the rule as the PRD states it.
- INV-20 — Behind a flag: This epic shall keep the rule as the PRD states it.
- INV-27 — Exports say where they came from: This epic shall keep the rule as the PRD states it.
- INV-30 — Every refusal explains itself: This epic shall keep the rule as the PRD states it.
- INV-31 — One look: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copies of the parent's `PPLWKB-CAP` lines and a line marked as this epic's own, binds the epic to what its brackets name in the PRD, the spine, the design, the test design or a ruling, as it is stated there. Those words govern, except where a Note of this epic decides a `Source conflict:`, or marks a part as parked or not carried here. The line here names the part, and states none of its figures or conditions.

A Story that covers a line owes all of what governs for that line or named part, whether or not its checks name each condition. Where several Stories cover the same line, they owe it together, and the one that comes last in the order of the store owes whatever the others' checks do not show. For conditions, the review of the last covering Story is the check.

- PPLWKB-CAP-24: WHERE a project asks for approval, the service shall hold each run until a person approves it. (E09, INV-10)
- PPLWKB-CAP-10: WHEN the service refuses or ends something, the service shall name the reason and one next act. (INV-30)
- PPLWKB-CAP-11: The console shall let a person finish every step by keyboard or screen reader, in one look from the design's tokens. (INV-19, INV-31)
- PPLWKB-CAP-22: WHEN a reviewer exports a run, the service shall write one signed file that another machine can check. (E08, INV-27)
- E09-L01 (PRD `E09` line 1): This epic shall meet the line on a request that changes after an approval as the PRD states it. ← PPLWKB-CAP-24
- E09-L02 (PRD `E09` line 2): This epic shall meet the line on a requester who approves as the PRD states it. ← PPLWKB-CAP-24
- E09-L03 (PRD `E09` line 3): This epic shall meet the line on a run that a timer starts as the PRD states it. ← PPLWKB-CAP-24
- E09-L04 (PRD `E09` line 4): This epic shall meet the line on a version that an approval does not cover as the PRD states it. ← PPLWKB-CAP-24
- E09-R01 (PRD `E09`, *Delivers* and *Done when*): This epic shall meet the part on which runs wait for approval as the PRD states it. ← PPLWKB-CAP-24
- E09-R02 (PRD `E09`, *Delivers*; INV-10): This epic shall meet the part on what an approver sees and how an approval is given as the PRD states it. ← PPLWKB-CAP-24
- E08-L07.2 (PRD `E08` line 7; `E09`, *Done when*): This epic shall meet the part on the approver's name in a bundle as the PRD states it. ← PPLWKB-CAP-22
- E09-M1 (OKR-6): This epic shall take the figure of OKR-6 as the PRD states it. ← PPLWKB-CAP-24

## Done when

- A run in a project that asks for approval cannot start without an approval, by any way in, and its bundle names the approver.
- No approval comes with a token, from the agent door or from an older sign-in (INV-10).
- The scan, the keyboard walk and the signed screen-reader walk pass for every page this epic ships (INV-19; gate `QG-006`).
- Each of the PRD's 4 numbered lines under `E09` has a passing check.

## Boundaries

- Non-goal: the agent door and the hold on an agent's request (`E10`).
- Non-goal: approving several requests at once; a mail or a chat message to an approver (PRD, *Scope and non-goals*).
- Not decided here: how the supervisor checks an approval without trusting `web` (`pyforge-pipeline-workbench:AD-45`). Ruling 41 accepts a taken-over part for the first release alone, and `E09` comes after it (Notes; Story 193.3).
- Needs: `E05` of release Repeat and `E08` of release Prove (PRD, `E09`).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-22, PPLWKB-CAP-24
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E09: Approve a run before it starts
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Capability map, the row E09, and section Explicitly deferred decisions, the row on approvals
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section People and Agents, and Flow 4
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the states approve and void
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, P1-016 and P2-009

## Notes

- Decision: 2026-12-25 — the operator asked for every release to be planned now, and to be checked and refined with each one ("All of it - I want to reach a point where the entire product and all releases and planning complete - we can always edit and enhance as we progress and check / refine with every release - e.g revisit at run ready"). These Stories are drafts: release Ask is revisited, in Story 193.1, before anything of it is built, and a Story may then be changed or dropped.
- Not carried here: the check of PRD `E09` line 2 with an agent's own credential. It needs `E10` and stands in Story 194.4.
- Source conflict: INV-22 has the API offer every operation of the console, and INV-10 takes no approval that comes with an API token.
- Source conflict: the design's sketch of a void approval keeps the run and its number waiting, and the PRD and the spine say that a change is a new request.
- Source conflict: the design compares a request with the last good run, and the PRD with the last run.
- Decision: 2026-12-25 — in each conflict that these Notes name, the entries follow the PRD, and a ruling where one speaks. This is the product owner's reading; whoever keeps the other document brings it into line, or says why not.
- Open question: `pyforge-pipeline-workbench`, the product manager, before release Ask is revisited: by what does an owner say which runs wait: the whole project, each pipeline or otherwise?
- Open question: `pyforge-pipeline-workbench`, the product manager, before release Ask is revisited: what may the role approver do besides approving, and may an owner approve without it?
- Open question: `pyforge-pipeline-workbench`, the architect, before release Ask is revisited: how does the supervisor check an approval that `web` wrote (`pyforge-pipeline-workbench:AD-45`; spine, *Explicitly deferred decisions*)?
- Open question: `pyforge-pipeline-workbench`, the architect, before release Ask is revisited: by which route does the API offer an approval (INV-10, INV-22)?
- Open question: `pyforge-pipeline-workbench`, the product manager, before release Ask is revisited: does an approval lapse, and what becomes of a queued run whose approver has lost the role?
- Open question: `pyforge-pipeline-workbench`, the product manager, with the designer, before release Ask is revisited: by what act does a request change after its approval, and does the new request keep the run's number?
- Open question: `pyforge-pipeline-workbench`, the product manager, before release Ask is revisited: what does a timer do while its last run waits, and does a wait or a no count towards its pause (`E18` line 3)?
- Open question: `pyforge-pipeline-workbench`, the test architect, before release Ask is revisited: which gates does release Ask pass? The test design puts `P2-009` in no gate of its plan and counts no lines of `E09`.
- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
