---
type: epic
title: "Let one agent write, run and show (pyforge-pipeline-workbench E26; PPLWKB-CAP-30, PPLWKB-CAP-10)"
parent: initiative-pyforge-steward
covers: [PPLWKB-CAP-30, PPLWKB-CAP-10]
okrs: [OKR-9]
invariants: [INV-7, INV-8, INV-10, INV-30]
sources: [docs/dreams/pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: []
refined: true
risk: medium
---

# Let one agent write, run and show (pyforge-pipeline-workbench E26; PPLWKB-CAP-30, PPLWKB-CAP-10)

## Description

A project carries the settings that put Kedro's and Vizro's own agent tools and skills beside the agent door. One agent then writes a pipeline as a pull request, asks for a run, waits for a person, and shows the result on a dashboard. Kedro's and Vizro's tools stay on the agent's side and hold no right in the product. It is the PRD's `E26`, on ruling 15, in release Show. These Stories are drafts, and the release is revisited before any of them is built.

## Outcome

A person writes what is wanted, merges what the agent wrote and approves its run, and has the result on a dashboard without doing anything else.

## OKRs

The PRD's rows as written, without their links. Each band stays a proposal until its figure has been measured (ruling 35).

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-9** Agent tasks | Tasks out of the 10 listed under `E10` that a general agent finishes through the agent door alone, with a person giving the approvals | 0 | 6 | 8 | 10 | Scripted trial with two different agent clients, each release | E10, E26, E28, E30 |

## Requirements

Each line below, but the copies of the parent's `PPLWKB-CAP` lines and a line marked as this epic's own, binds the epic to what its brackets name in the PRD, the spine, the design, the test design or a ruling, as it is stated there. Those words govern, except where a Note of this epic decides a `Source conflict:`, or marks a part as parked or not carried here. The line here names the part, and states none of its figures or conditions.

A Story that covers a line owes all of what governs for that line or named part, whether or not its checks name each condition. Where several Stories cover the same line, they owe it together, and the one that comes last in the order of the store owes whatever the others' checks do not show. For conditions, the review of the last covering Story is the check.

- PPLWKB-CAP-30: WHERE a project carries the agent settings, one agent shall write a pipeline, ask for its run and show the result. (E26)
- PPLWKB-CAP-10: WHEN the service refuses or ends something, the service shall name the reason and one next act. (INV-30)
- E26-L01 (PRD `E26` line 1): This epic shall meet the line on what the settings hold as the PRD states it. ← PPLWKB-CAP-30
- E26-L02 (PRD `E26` line 2): This epic shall meet the line on the two agent clients that complete the path as the PRD states it. ← PPLWKB-CAP-30
- E26-M1 (OKR-9): This epic shall take the figure of OKR-9 as the PRD states it. ← PPLWKB-CAP-30

## Invariants

The rules whose check comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-7 — Refuse by default: This epic shall keep the rule as the PRD states it.
- INV-8 — One set of rules: This epic shall keep the rule as the PRD states it.
- INV-10 — People approve: This epic shall keep the rule as the PRD states it.
- INV-30 — Every refusal explains itself: This epic shall keep the rule as the PRD states it.

## Done when

- One agent completes the path on the reference project from a written request, and the only acts by a person are the merge and the approval (PRD `E26`, *Done when*).
- A scan of the project's files finds no token and no person's own address.
- Each of the PRD's 2 numbered lines under `E26` has a passing check or a signed record.

## Boundaries

- Non-goal: new tools of the agent door; `E10` owns the door and its ten tasks. A server of another party inside the service (`pyforge-pipeline-workbench:AD-48`).
- Non-goal: opening pull requests by the product itself (`E12`, release Start); an agent-to-agent protocol, which a named user must ask for first.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, PPLWKB-CAP-30, PPLWKB-CAP-10
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E26: Let one agent write, run and show
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Capability map, the row E26, with `pyforge-pipeline-workbench:AD-48`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section People and Agents
- knowledge base — .claude/docs/kedro-ecosystem-knowledge-base.md
- catalog — docs/reference/library-llms-full.md

## Notes

- Decision: 2026-12-25 — this epic is cut into draft Stories. Story 195.1 revisits the release before anything of it is built.
- Needs (PRD): `E10`, of release Ask, and `E25`, Epic 198. The wait on the release before stands on Story 195.1.
- A designer draws, before release Show is revisited: whether the settings have any place in the console and, if they have, how an owner gets them and reads what they hold; the design has no sketch of this epic, and gives an agent no page of its own. No screen is decided here.
- Known before the start: the research found no published path that joins an agent's writing of a pipeline to a governed run of it (PRD `E26`).
- The trial of Story 199.4 starts model sessions and opens a pull request on the reference project; the estate's rules ask for the operator's explicit ask for each.
- Open question: `pyforge-pipeline-workbench`, the architect, with the product manager, before release Show is revisited: how do the settings get into a project: by a command that a person runs in the checkout, as a download from the console, or as a pull request? Opening pull requests comes with `E12`, in release Start.
- Open question: `pyforge-pipeline-workbench`, the owner of `E10`, before release Show is revisited: which two agent clients are the two of `E10`, by which each release completes the path?
- Open question: `pyforge-pipeline-workbench`, the architect, before release Show is revisited: where does the agent's own credential (`E10`, line 9) live, given that the settings in the project hold no token?
- Open question: `pyforge-pipeline-workbench`, the product manager, before release Show is revisited: if one of Kedro's or Vizro's agent tools still does not start when the release is taken up, does the release ship the settings without it, or wait?
- Open question: `pyforge-pipeline-workbench`, the designer, before release Show is revisited: do the agent settings have any place in the console, and what does it look like?
- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
