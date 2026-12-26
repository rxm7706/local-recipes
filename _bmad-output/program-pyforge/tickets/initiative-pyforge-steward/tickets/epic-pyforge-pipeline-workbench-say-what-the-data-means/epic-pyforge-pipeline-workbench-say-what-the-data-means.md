---
type: epic
title: "Say what the data means (pyforge-pipeline-workbench E30; PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-35)"
parent: initiative-pyforge-steward
covers: [PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-35]
okrs: [OKR-9]
invariants: [INV-7, INV-19, INV-27, INV-28, INV-30, INV-31]
sources: [docs/dreams/pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: []
refined: true
risk: medium
---

# Say what the data means (pyforge-pipeline-workbench E30; PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-35)

## Description

A dataset and its columns get an owner, a description and a classification, and the team gets a glossary of its terms with how they relate. An agent may propose any of them; a person accepts, and the record names both. The description of a dataset leaves as an Open Data Contract Standard file. It is the PRD's `E30`, on ruling 16.

## Outcome

A person or an agent who asks what a column means gets an answer that somebody vouches for.

## OKRs

The PRD's rows as written, without their links. Each band stays a proposal until its figure has been measured (ruling 35).

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-9** Agent tasks | Tasks out of the 10 listed under `E10` that a general agent finishes through the agent door alone, with a person giving the approvals | 0 | 6 | 8 | 10 | Scripted trial with two different agent clients, each release | E10, E26, E28, E30 |

## Invariants

The rules whose check this epic runs on something new. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-7 — Refuse by default: This epic shall keep the rule as the PRD states it.
- INV-19 — Usable by keyboard and screen reader: This epic shall keep the rule as the PRD states it.
- INV-27 — Exports say where they came from: This epic shall keep the rule as the PRD states it.
- INV-28 — A proposal is not a fact: This epic shall keep the rule as the PRD states it.
- INV-30 — Every refusal explains itself: This epic shall keep the rule as the PRD states it.
- INV-31 — One look: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copies of the parent's `PPLWKB-CAP` lines and a line marked as this epic's own, binds the epic to what its brackets name in the PRD, the spine, the design, the test design or a ruling, as it is stated there. Those words govern, except where a Note of this epic decides a `Source conflict:`, or marks a part as parked or not carried here. The line here names the part, and states none of its figures or conditions.

A Story that covers a line owes all of what governs for that line or named part, whether or not its checks name each condition. Where several Stories cover the same line, they owe it together, and the one that comes last in the order of the store owes whatever the others' checks do not show. For conditions, the review of the last covering Story is the check.

- PPLWKB-CAP-35: WHEN an agent proposes a description or a term, the service shall show it as a proposal until a person accepts it. (E30, INV-28)
- PPLWKB-CAP-10: WHEN the service refuses or ends something, the service shall name the reason and one next act. (INV-30)
- PPLWKB-CAP-11: The console shall let a person finish every step by keyboard or screen reader, in one look from the design's tokens. (INV-19, INV-31)
- E30-L01 (PRD `E30` line 1): This epic shall meet the line on a replaced description as the PRD states it. ← PPLWKB-CAP-35
- E30-L02 (PRD `E30` line 2): This epic shall meet the line on a classification and grants as the PRD states it. ← PPLWKB-CAP-35
- E30-L03 (PRD `E30` line 3): This epic shall meet the line on a column classed as personal as the PRD states it. ← PPLWKB-CAP-35
- E30-L04 (PRD `E30` line 4): This epic shall meet the line on what a proposal shows as the PRD states it. ← PPLWKB-CAP-35
- E30-M1 (OKR-9): This epic shall take the figure of OKR-9 as the PRD states it. ← PPLWKB-CAP-35

## Done when

- An agent has proposed a description for each column of one dataset of the reference project, a person has accepted, changed or refused each, and `datacontract-cli` reads the exported file without an error.
- A proposal appears in no export and on no page as fact before a person accepts it (INV-28).
- The count of agent tasks finished stands on record beside the bands of OKR-9 (proposed).
- Each of the PRD's 4 numbered lines under `E30` has a passing check.

## Boundaries

- Non-goal: a catalogue of a company's data (PRD, *Never*); lineage and its events (`E29`); the project page that nobody wrote (`E28`); a measure defined outside project code (`pyforge-pipeline-workbench:AD-38`).
- Touch point: a catalogue that a team already has, such as DataHub or OpenMetadata, which reads the exported file; owner: the team.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-35
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E30: Say what the data means, and section Scope and non-goals, the table of the later releases
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Capability map, the row E30, with `pyforge-pipeline-workbench:AD-38` and `pyforge-pipeline-workbench:AD-69` and the decisions that every epic keeps
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Exports, Lineage and Meaning, and section People and Agents, *Suggestions*
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the state meaning
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Not in Scope

## Notes

- Decision: 2026-12-25 — this epic is cut into Stories as drafts, because the operator asked for all releases to be planned now. Story 204.1 reads each of them again, and no Story of release Grow is built before it.
- Decision: 2026-12-25 — the PRD gives this epic a trigger of its own, *a second person or an agent asks what a column means, and `E28` has no answer*. Story 204.1 reads whether it has happened.
- Waits on `E05` (release Repeat) and `E28` (release Show) because: who may write and accept follows the roles, and what a column means stands on the page that `E28` builds.
- Waits on `E08` (release Prove) and `E27` (release Show) because: the exporters that `E30` line 3 speaks of come from them, which the PRD's *Needs* line of `E30` does not name.
- Waits on `E10` (release Ask) because: an agent reaches the product through the agent door (`pyforge-pipeline-workbench:AD-48`), which the PRD's *Needs* line of `E30` does not name.
- Source conflict: PRD `E30` says that a person accepts a proposal, and `pyforge-pipeline-workbench:AD-38` says that an owner accepts.
- Decision: 2026-12-25 — the entries follow the PRD, and name the role as an open question. This is the product owner's reading; whoever keeps the other document brings it into line, or says why not.
- Decision: 2026-12-25 — the sketch of meaning that the References name is redrawn when this epic is taken up (ruling 46). Until then the text of `EXPERIENCE.md` wins.
- Open question: `pyforge-pipeline-workbench`, the operator, before release Grow is revisited: how much of what data means is kept here, and how much is sent on to a catalogue (PRD, decision *How much meaning to keep here*)?
- Open question: `pyforge-pipeline-workbench`, the product manager, before release Grow is revisited: which role may write a description, and which may accept a proposal?
- Open question: `pyforge-pipeline-workbench`, the product manager, before release Grow is revisited: which classes of classification are there, and how does a dataset's class follow the classes of its columns?
- Open question: `pyforge-pipeline-workbench`, the product manager, before release Grow is revisited: does a published view of `E13` leave out a column classed as personal? `E30` line 3 speaks of the exporter alone.
- Open question: `pyforge-pipeline-workbench`, the product manager, before release Grow is revisited: who may read and who may write the one glossary of an install, when a term says something about a project?
- Open question: `pyforge-pipeline-workbench`, the architect, before release Grow is revisited: which verbs relate two terms (spine, *Explicitly deferred decisions*)?
- Open question: `pyforge-pipeline-workbench`, the architect, before release Grow is revisited: how does an agent state what a proposal was made from, does the service check it, and when do two refused texts count as the same?
- Open question: `pyforge-pipeline-workbench`, the architect, before release Grow is revisited: which version of the Open Data Contract Standard does the file follow? The research of 2026-12-23 found that DataHub reads 3.0 to 3.2 and that OpenMetadata imports 3.1.
- Open question: `pyforge-pipeline-workbench`, the test architect, before release Grow is revisited: which scenarios and which gates cover this epic? The test design of 2026-12-24 covers the first release alone (`test-design-qa.md`, *Not in Scope*), so no Story here names a scenario or a gate of it.
- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
