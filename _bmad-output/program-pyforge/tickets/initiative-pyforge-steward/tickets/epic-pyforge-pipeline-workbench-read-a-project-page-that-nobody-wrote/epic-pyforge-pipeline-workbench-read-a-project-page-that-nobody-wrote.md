---
type: epic
title: "Read a project page that nobody wrote (pyforge-pipeline-workbench E28; PPLWKB-CAP-27, PPLWKB-CAP-10, PPLWKB-CAP-11)"
parent: initiative-pyforge-steward
covers: [PPLWKB-CAP-27, PPLWKB-CAP-10, PPLWKB-CAP-11]
okrs: [OKR-7, OKR-9]
invariants: [INV-1, INV-7, INV-15, INV-19, INV-20, INV-22, INV-30, INV-31]
sources: [docs/dreams/pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: []
refined: true
risk: medium
---

# Read a project page that nobody wrote (pyforge-pipeline-workbench E28; PPLWKB-CAP-27, PPLWKB-CAP-10, PPLWKB-CAP-11)

## Description

Every project has a page with its pipelines, its parameters and what they mean, its datasets and their columns, and how each has changed. The service reads it from stored facts when someone opens it, names the origin of each text, and keeps what a person wrote beside it. It is the PRD's `E28`, on ruling 16, in release Show. These Stories are drafts, and the release is revisited before any of them is built.

## Outcome

A person who did not build a project reads what it does and what its figures hold, and the page is never older than the last run.

## OKRs

The PRD's rows as written, without their links. Each band stays a proposal until its figure has been measured (ruling 35).

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-7** Page time | 95th percentile time to a usable project, run or dataset page, at the reference load, for a commit the service has already read | No console exists | 1 s | 500 ms | 200 ms | Load test each release; the administrator page | E02, E03, E28 |
| **OKR-9** Agent tasks | Tasks out of the 10 listed under `E10` that a general agent finishes through the agent door alone, with a person giving the approvals | 0 | 6 | 8 | 10 | Scripted trial with two different agent clients, each release | E10, E26, E28, E30 |

## Requirements

Each line below, but the copies of the parent's `PPLWKB-CAP` lines and a line marked as this epic's own, binds the epic to what its brackets name in the PRD, the spine, the design, the test design or a ruling, as it is stated there. Those words govern, except where a Note of this epic decides a `Source conflict:`, or marks a part as parked or not carried here. The line here names the part, and states none of its figures or conditions.

A Story that covers a line owes all of what governs for that line or named part, whether or not its checks name each condition. Where several Stories cover the same line, they owe it together, and the one that comes last in the order of the store owes whatever the others' checks do not show. For conditions, the review of the last covering Story is the check.

- PPLWKB-CAP-27: WHEN a person opens a project's page, the console shall describe its pipelines, parameters and datasets from stored facts. (E28)
- PPLWKB-CAP-10: WHEN the service refuses or ends something, the service shall name the reason and one next act. (INV-30)
- PPLWKB-CAP-11: The console shall let a person finish every step by keyboard or screen reader, in one look from the design's tokens. (INV-19, INV-31)
- E28-L01 (PRD `E28` line 1): This epic shall meet the line on the origin of each text on the page as the PRD states it. ← PPLWKB-CAP-27
- E28-L02 (PRD `E28` line 2): This epic shall meet the line on where the columns come from as the PRD states it. ← PPLWKB-CAP-27
- E28-L03 (PRD `E28` line 3): This epic shall meet the line on what a person wrote, after the page is rebuilt as the PRD states it. ← PPLWKB-CAP-27
- E28-M1 (OKR-7): This epic shall take the figure of OKR-7 as the PRD states it. ← PPLWKB-CAP-27
- E28-M2 (OKR-9): This epic shall take the figure of OKR-9 for the task on what a parameter means as the PRD states it. ← PPLWKB-CAP-27

## Invariants

The rules whose check comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-1 — No project code in the web process: This epic shall keep the rule as the PRD states it.
- INV-7 — Refuse by default: This epic shall keep the rule as the PRD states it.
- INV-15 — The record outlives the data: This epic shall keep the rule as the PRD states it.
- INV-19 — Usable by keyboard and screen reader: This epic shall keep the rule as the PRD states it.
- INV-20 — Behind a flag: This epic shall keep the rule as the PRD states it.
- INV-22 — The API can do what the console can: This epic shall keep the rule as the PRD states it.
- INV-30 — Every refusal explains itself: This epic shall keep the rule as the PRD states it.
- INV-31 — One look: This epic shall keep the rule as the PRD states it.

## Done when

- After a run that adds a column, the page shows the column and the run that added it, with no act by a person (PRD `E28`, *Done when*).
- Each text on the page names the commit, the run or the person that it came from.
- Each of the PRD's 3 numbered lines under `E28` has a passing check or a signed review.

## Boundaries

- Non-goal: descriptions and terms that an agent proposes, classifications, owners of a dataset and the glossary (`E30`, release Grow); lineage (`E29`); the public site about the product (`E33`).
- Non-goal: an export of the page; `pyforge-pipeline-workbench:AD-53` has a copy exist only as an export with a stamp, and no epic of this release makes one.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, PPLWKB-CAP-27, PPLWKB-CAP-10, PPLWKB-CAP-11
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E28: Read a project page that nobody wrote
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Capability map, the row E28, with `pyforge-pipeline-workbench:AD-38` and `pyforge-pipeline-workbench:AD-53`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Exports, Lineage and Meaning
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the state about

## Notes

- Decision: 2026-12-25 — this epic is cut into draft Stories. Story 195.1 revisits the release before anything of it is built.
- Needs (PRD): `E03`, for the typed parameters and the run form, and `E04`, for columns. Both are of releases before Show, and the wait on the release before stands on Story 195.1. Story 196.5 also needs the agent door (`E10`, release Ask).
- A designer draws, before release Show is revisited: the project's About page with its three origins (the one sketch is from the design's first version, and shows an agent's suggestion, which this release does not have); how a change of a column or a parameter shows; how a person writes, changes and takes away a text; a dataset with no columns known; a project with no run; a dataset that the code no longer names; and the page at narrow widths. No screen is decided here.
- Source conflict: the design and the Dream say that the page is rebuilt after every run, and PRD `E28` and `pyforge-pipeline-workbench:AD-53` say that it is read from stored facts when someone opens it. The entries follow the PRD.
- Not carried here: the Accept and Refuse of the sketch of the page; they belong to `E30` (INV-28).
- OKR-9 counts ten tasks through the agent door. This epic adds no tool to that door; it gives the meaning that one of the tasks reads.
- Open question: `pyforge-pipeline-workbench`, the product manager, before release Show is revisited: which role on a project may write a text beside a parameter, a dataset or a column, change it and take it away? No line of `E28` or `E05` says.
- Open question: `pyforge-pipeline-workbench`, the architect, before release Show is revisited: the page reads the snapshot of the newest commit that ran (`pyforge-pipeline-workbench:AD-53`). What does it show for a project that has no run yet, or one whose runs are all reported?
- Open question: `pyforge-pipeline-workbench`, the architect, before release Show is revisited: does the ledger hold columns and types for a kept file, or only for rows? The reference project keeps files.
- Open question: `pyforge-pipeline-workbench`, the product manager, before release Show is revisited: the design and the Dream say that the page is rebuilt after every run; the PRD and `pyforge-pipeline-workbench:AD-53` say that it is read from stored facts when someone opens it. The entries follow the PRD. Is anything wanted beyond that?
- Open question: `pyforge-pipeline-workbench`, the designer, before release Show is revisited: what do the project page and the writing of a text look like, as the designer's list in these Notes names them?
- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
