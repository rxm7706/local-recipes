---
type: epic
title: "Let an agent work through the same door (pyforge-pipeline-workbench E10; PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-21, PPLWKB-CAP-24, PPLWKB-CAP-25)"
parent: initiative-pyforge-steward
covers: [PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-21, PPLWKB-CAP-24, PPLWKB-CAP-25]
okrs: [OKR-9, OKR-13]
invariants: [INV-6, INV-7, INV-8, INV-9, INV-10, INV-19, INV-20, INV-26, INV-30, INV-31]
sources: [docs/dreams/pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: []
refined: true
risk: high
---

# Let an agent work through the same door (pyforge-pipeline-workbench E10; PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-21, PPLWKB-CAP-24, PPLWKB-CAP-25)

## Description

An agent that acts for a named person lists pipelines, reads what a parameter means, requests a run, comes back to it later and compares results, through the Model Context Protocol. It is the PRD's `E10`, the second epic of release Ask. It brings the held page of `E17`, because in the recommended order the agent door is the first part that a team chooses (PRD `E17`; ruling 28).

## Outcome

An agent does for its person what that person may do and no more, waits where a person must decide, and the record names both.

## OKRs

The PRD's rows as written, without their links. Each band stays a proposal until its figure has been measured (ruling 35).

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-9** Agent tasks | Tasks out of the 10 listed under `E10` that a general agent finishes through the agent door alone, with a person giving the approvals | 0 | 6 | 8 | 10 | Scripted trial with two different agent clients, each release | E10, E26, E28, E30 |
| **OKR-13** Design tasks passed | Of the design's 8 tasks, those that 8 of 10 people pass with no help | None tested | 5 | 7 | 8 | The same watched sessions as OKR-3; a task counts once its epic has shipped, and the task of turning a part on counts once the parts page has (ruling 28) | E02, E03, E07, E16, E17, E19 |

## Invariants

The rules whose check first comes due here, or that this epic extends to a new act or way in. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-6 — True end states: This epic shall keep the rule as the PRD states it.
- INV-7 — Refuse by default: This epic shall keep the rule as the PRD states it.
- INV-8 — One set of rules: This epic shall keep the rule as the PRD states it.
- INV-9 — Facts come from the service: This epic shall keep the rule as the PRD states it.
- INV-10 — People approve: This epic shall keep the rule as the PRD states it.
- INV-19 — Usable by keyboard and screen reader: This epic shall keep the rule as the PRD states it.
- INV-20 — Behind a flag: This epic shall keep the rule as the PRD states it.
- INV-26 — No silent fallback: This epic shall keep the rule as the PRD states it.
- INV-30 — Every refusal explains itself: This epic shall keep the rule as the PRD states it.
- INV-31 — One look: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copies of the parent's `PPLWKB-CAP` lines and a line marked as this epic's own, binds the epic to what its brackets name in the PRD, the spine, the design, the test design or a ruling, as it is stated there. Those words govern, except where a Note of this epic decides a `Source conflict:`, or marks a part as parked or not carried here. The line here names the part, and states none of its figures or conditions.

A Story that covers a line owes all of what governs for that line or named part, whether or not its checks name each condition. Where several Stories cover the same line, they owe it together, and the one that comes last in the order of the store owes whatever the others' checks do not show. For conditions, the review of the last covering Story is the check.

- PPLWKB-CAP-25: WHEN an agent acts for a named person, the agent door shall give it that person's rights and no more. (E10)
- PPLWKB-CAP-10: WHEN the service refuses or ends something, the service shall name the reason and one next act. (INV-30)
- PPLWKB-CAP-11: The console shall let a person finish every step by keyboard or screen reader, in one look from the design's tokens. (INV-19, INV-31)
- PPLWKB-CAP-21: WHILE a part's flag is off, the service shall refuse its acts and keep every permission, approval and audit check. (E17, INV-20)
- PPLWKB-CAP-24: WHERE a project asks for approval, the service shall hold each run until a person approves it. (E09, INV-10)
- E10-L01 (PRD `E10` line 1): This epic shall meet the part on the protocol's revision as the PRD states it. ← PPLWKB-CAP-25
- E10-L01.2 (PRD `E10` line 1): This epic shall meet the part on a run as a task as the PRD states it. ← PPLWKB-CAP-25
- E10-L02 (PRD `E10` line 2): This epic shall meet the line on a run that an agent requests as the PRD states it. ← PPLWKB-CAP-25
- E10-L03 (PRD `E10` line 3): This epic shall meet the line on text that comes back as data as the PRD states it. ← PPLWKB-CAP-25
- E10-L04 (PRD `E10` line 4): This epic shall meet the line on the limit of requests as the PRD states it. ← PPLWKB-CAP-25
- E10-L05 (PRD `E10` line 5): This epic shall meet the line on an agent's own name as the PRD states it. ← PPLWKB-CAP-25
- E10-L06 (PRD `E10` line 6): This epic shall meet the line on a project that is not opened to agents as the PRD states it. ← PPLWKB-CAP-25
- E10-L07 (PRD `E10` line 7): This epic shall meet the line on an agent's access that is ended as the PRD states it. ← PPLWKB-CAP-25
- E10-L08 (PRD `E10` line 8): This epic shall meet the line on the run's state beside the task's state as the PRD states it. ← PPLWKB-CAP-25
- E10-L09 (PRD `E10` line 9): This epic shall meet the line on a credential of an agent's own as the PRD states it. ← PPLWKB-CAP-25
- E10-R01 (PRD `E10`, *Delivers*, *Done when* and the ten tasks): This epic shall meet the part on what an agent can do as the PRD states it. ← PPLWKB-CAP-25
- E09-L02.2 (PRD `E09` line 2; `E10` line 2): This epic shall meet the part on a person who approves a request of their own agent as the PRD states it. ← PPLWKB-CAP-24
- E17-L02 (PRD `E17` line 2): This epic shall meet the line on turning a part off as the PRD states it. ← PPLWKB-CAP-21
- E17-R01 (PRD `E17`, *Delivers*; ruling 28; design, *Optional Parts*): This epic shall meet the part on the held parts page as the PRD and the design state it. ← PPLWKB-CAP-21
- E10-M1 (OKR-9): This epic shall take the figure of OKR-9 as the PRD states it. ← PPLWKB-CAP-25
- E10-M2 (OKR-13; EXPERIENCE.md, Testing with Outside People): This epic shall take the figure of OKR-13 for the task on a part as the PRD and the design state it. ← PPLWKB-CAP-21

## Done when

- Two different agent clients finish the agent's journey of the PRD, and the record names both the agent and its person.
- An agent gets nothing that its person may not get (INV-7), and the agent door answers nothing about a project that is not opened to agents (`E10` line 6).
- No agent approves a run (INV-10).
- With the agent door off, each of its tools answers `capability_off` and the rest of the product works (INV-20, INV-26).
- The scan, the keyboard walk and the signed screen-reader walk pass for every page this epic ships (INV-19; gate `QG-006`).
- Each of the PRD's 9 numbered lines under `E10`, and line 2 of `E17`, has a passing check.

## Boundaries

- Non-goal: an agent that writes a pipeline or a dashboard, which is `E26`; `kedro-mcp`, `kedro-skills` and `vizro-mcp`, which run beside the agent and hold no right in the product.
- Non-goal: a text or term that an agent proposes (`E30`); an agent-to-agent protocol, for which no epic stands.
- Needs: `E07` of release Repeat and `E09` (PRD, `E10`). The PRD brings `E10` in when `E09` is done.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-21, PPLWKB-CAP-24, PPLWKB-CAP-25
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings, ruling 28
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E10: Let an agent work through the same door
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E17: See and switch the parts
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Capability map, the row E10, `pyforge-pipeline-workbench:AD-48`, and section AI and probabilistic boundaries
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, sections People and Agents and Optional Parts, and Flow 4
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the states parts, turnon, turnoff, whatson and approve
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, P2-010

## Notes

- Decision: 2026-12-25 — the operator asked for every release to be planned now, and to be checked and refined with each one ("All of it - I want to reach a point where the entire product and all releases and planning complete - we can always edit and enhance as we progress and check / refine with every release - e.g revisit at run ready"). These Stories are drafts: release Ask is revisited, in Story 193.1, before anything of it is built, and a Story may then be changed or dropped.
- Not carried here: the agent's suggestions of a description or a term (design, *People and Agents*), which belong to `E30`.
- Decision: 2026-12-25 — the page that `E17` holds back stands in this epic (ruling 28; PRD, `E10`, *Needs*): Stories 194.8, 194.9 and 194.12. If another part has brought it by then, they are dropped at the revisit.
- Source conflict: the design says that an agent has no page and no place of its own, and draws no place where a person makes its credential or an owner opens a project to it, which `E10` lines 6, 7 and 9 need.
- Decision: 2026-12-25 — in each conflict that these Notes name, the entries follow the PRD, and a ruling where one speaks. This is the product owner's reading; whoever keeps the other document brings it into line, or says why not.
- Open question: `pyforge-pipeline-workbench`, the architect, before release Ask is revisited: what are an agent's identity and its credential (`E10` line 9; spine, *Explicitly deferred decisions*)?
- Open question: `pyforge-pipeline-workbench`, the architect, before release Ask is revisited: how do the states of a run map to the states of a task (spine, *Explicitly deferred decisions*)?
- Open question: `pyforge-pipeline-workbench`, the architect, before release Ask is revisited: which library serves the protocol's revision and its tasks extension, and by which transport and address does the door answer?
- Open question: `pyforge-pipeline-workbench`, the designer, before release Ask is revisited: on which pages does a person make and end an agent's credential, and an owner open a project to agents and turn the hold off for a pipeline?
- Open question: `pyforge-pipeline-workbench`, the product manager, before release Ask is revisited: what becomes of a run that waits or goes on when its agent's access ends?
- Open question: `pyforge-pipeline-workbench`, the product manager, before release Ask is revisited: can an owner close a project to agents again, and what then becomes of the runs that agents have asked for? `E10` line 6 speaks of opening it.
- Open question: `pyforge-pipeline-workbench`, the product manager, before release Ask is revisited: does the limit of `E10` line 4 count an agent's calls at the API, and how does it stand beside `E05` line 12?
- Open question: `pyforge-pipeline-workbench`, the operator, before release Ask is revisited: which two agent clients make the trial of OKR-9, and on whose word are they started?
- Open question: `pyforge-pipeline-workbench`, the test architect, before release Ask is revisited: which gates does release Ask pass? The test design puts `P2-010` in no gate of its plan and counts no lines of `E10`.
- Open question: `pyforge-pipeline-workbench`, the product owner, before release Ask is revisited: has another part brought the page of `E17` first?
- Open question: `pyforge-pipeline-workbench`, the product manager, with the architect, before release Ask is revisited: which acts is an agent's own credential refused, whatever its person may do: saying which runs wait for approval, letting a requester approve, turning the hold of `E10` line 2 off, opening a project to agents, setting a timer, whose runs line 2 does not hold, and making a token or another credential? Does the act that turns the hold off need a fresh sign-in (`pyforge-pipeline-workbench:AD-43`)?
- Open question: `pyforge-pipeline-workbench`, the product manager, with the architect, before release Ask is revisited: does the agent door take a person's API token at all (`E10` lines 2 and 9), and does line 6 bind an agent's own credential at the API?
- Parked: OKR-3 — no Story of this epic takes its figure; the release's revisit decides where it is counted.
- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
