---
type: epic
title: "Keep projects current with their template (pyforge-pipeline-workbench E14; PPLWKB-CAP-10, PPLWKB-CAP-38)"
parent: initiative-pyforge-steward
covers: [PPLWKB-CAP-10, PPLWKB-CAP-38]
okrs: [OKR-2]
invariants: [INV-1, INV-4, INV-7, INV-30]
sources: [docs/dreams/pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: []
refined: true
risk: medium
---

# Keep projects current with their template (pyforge-pipeline-workbench E14; PPLWKB-CAP-10, PPLWKB-CAP-38)

## Description

When a template changes, each project made from it gets a pull request with the difference. The project's own edits stay, and where the change meets one, the request shows both. It is the PRD's `E14`, the second epic of release Start.

## Outcome

A fix to a template reaches the projects made from it without anyone copying it by hand.

## OKRs

The PRD's rows as written, without their links. Each band stays a proposal until its figure has been measured (ruling 35).

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-2** Outside teams | Teams outside the maintainers that ran their own project for 30 days and said so in public | 0 | 3 | 10 | 40 | Adopters file and issue tracker, six months after the product is first offered outside | E05, E06, E11, E12, E13, E14, E15, E24, E32, E33 |

## Invariants

The rules that the acts and the pages of this epic must keep. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-1 — No project code in the web process: This epic shall keep the rule as the PRD states it.
- INV-4 — Isolated runs: This epic shall keep the rule as the PRD states it.
- INV-7 — Refuse by default: This epic shall keep the rule as the PRD states it.
- INV-30 — Every refusal explains itself: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copies of the parent's `PPLWKB-CAP` lines and a line marked as this epic's own, binds the epic to what its brackets name in the PRD, the spine, the design, the test design or a ruling, as it is stated there. Those words govern, except where a Note of this epic decides a `Source conflict:`, or marks a part as parked or not carried here. The line here names the part, and states none of its figures or conditions.

A Story that covers a line owes all of what governs for that line or named part, whether or not its checks name each condition. Where several Stories cover the same line, they owe it together, and the one that comes last in the order of the store owes whatever the others' checks do not show. For conditions, the review of the last covering Story is the check.

- PPLWKB-CAP-38: The factory shall deliver each project from a template, and each later template change, as a pull request. (E12, E14)
- PPLWKB-CAP-10: WHEN the service refuses or ends something, the service shall name the reason and one next act. (INV-30)
- E14-L01 (PRD `E14` line 1): This epic shall meet the line on a template change that meets a project's own edit as the PRD states it. ← PPLWKB-CAP-38
- E14-R01 (PRD `E14`, Delivers and Done when): This epic shall meet the part on template pull requests as the PRD and the spine state it. ← PPLWKB-CAP-38

## Done when

- A template fix reaches ten projects as ten pull requests that keep each project's own edits.
- Where a change meets a project's own edit, the pull request shows both.
- The PRD's one numbered line under `E14` has a passing check.

## Boundaries

- Non-goal: merging a pull request for a team; a push to a shared branch; updates of a project that no template made.
- Non-goal: a page of its own for updates, which the design does not have.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, PPLWKB-CAP-10, PPLWKB-CAP-38
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E14: Keep projects current with their template
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E12: Start a project from a template
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Capability map, the row E14, with `pyforge-pipeline-workbench:AD-46` and `pyforge-pipeline-workbench:AD-6`

## Notes

- Decision: 2026-12-25 — this epic is cut into Stories as drafts, on the operator's word: "All of it - I want to reach a point where the entire product and all releases and planning complete - we can always edit and enhance as we progress and check / refine with every release - e.g revisit at run ready". Nothing of it is built before Story 209.1, the first of release Start, has read it again, and that reading may write a Story again or drop it.
- Waits on the epic before it because: the PRD's `E14` needs `E12`, and it is brought in by ten projects made by `E12`. Until those exist it is not built, and how it waits for them is the operator's to say at the revisit.
- Decision: 2026-12-25 — in each conflict that these Notes name, the entries follow the PRD, and a ruling where one speaks. This is the product owner's reading; whoever keeps the other document brings it into line, or says why not.
- Open question: the product manager, with the architect, before release Start is revisited: who or what starts an update, how does the product learn that a template changed, whose rights open the pull request, and what happens when the update before it is still open?
- Open question: the designer, before release Start is revisited: where does a person see which projects got a pull request and which were refused? The design names no place.
- Parked: OKR-2 — it is counted six months after the product is first offered outside; no Story of this epic can take it.
- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
