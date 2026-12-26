---
type: epic
title: "Start a project from a template (pyforge-pipeline-workbench E12; PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-38)"
parent: initiative-pyforge-steward
covers: [PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-38]
okrs: [OKR-2]
invariants: [INV-1, INV-2, INV-4, INV-5, INV-7, INV-8, INV-12, INV-17, INV-19, INV-20, INV-22, INV-30, INV-31]
sources: [docs/dreams/pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: []
refined: true
risk: high
---

# Start a project from a template (pyforge-pipeline-workbench E12; PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-38)

## Description

A person picks a template, answers a few questions and gets a pull request with a new Kedro project in it. The product renders the template in a job sealed as a run is, opens the request with the person's own rights and records in the project which template it came from. It is the PRD's `E12`, the first epic of release Start.

## Outcome

A team that has no Kedro project gets one that runs, without writing it by hand.

## OKRs

The PRD's rows as written, without their links. Each band stays a proposal until its figure has been measured (ruling 35).

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-2** Outside teams | Teams outside the maintainers that ran their own project for 30 days and said so in public | 0 | 3 | 10 | 40 | Adopters file and issue tracker, six months after the product is first offered outside | E05, E06, E11, E12, E13, E14, E15, E24, E32, E33 |

## Invariants

The rules that the acts and the pages of this epic must keep. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-1 — No project code in the web process: This epic shall keep the rule as the PRD states it.
- INV-2 — Fixed before start: This epic shall keep the rule as the PRD states it.
- INV-4 — Isolated runs: This epic shall keep the rule as the PRD states it.
- INV-5 — Limited runs: This epic shall keep the rule as the PRD states it.
- INV-7 — Refuse by default: This epic shall keep the rule as the PRD states it.
- INV-8 — One set of rules: This epic shall keep the rule as the PRD states it.
- INV-12 — Masked secrets: This epic shall keep the rule as the PRD states it.
- INV-17 — No silent calls: This epic shall keep the rule as the PRD states it.
- INV-19 — Usable by keyboard and screen reader: This epic shall keep the rule as the PRD states it.
- INV-20 — Behind a flag: This epic shall keep the rule as the PRD states it.
- INV-22 — The API can do what the console can: This epic shall keep the rule as the PRD states it.
- INV-30 — Every refusal explains itself: This epic shall keep the rule as the PRD states it.
- INV-31 — One look: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copies of the parent's `PPLWKB-CAP` lines and a line marked as this epic's own, binds the epic to what its brackets name in the PRD, the spine, the design, the test design or a ruling, as it is stated there. Those words govern, except where a Note of this epic decides a `Source conflict:`, or marks a part as parked or not carried here. The line here names the part, and states none of its figures or conditions.

A Story that covers a line owes all of what governs for that line or named part, whether or not its checks name each condition. Where several Stories cover the same line, they owe it together, and the one that comes last in the order of the store owes whatever the others' checks do not show. For conditions, the review of the last covering Story is the check.

- PPLWKB-CAP-38: The factory shall deliver each project from a template, and each later template change, as a pull request. (E12, E14)
- PPLWKB-CAP-10: WHEN the service refuses or ends something, the service shall name the reason and one next act. (INV-30)
- PPLWKB-CAP-11: The console shall let a person finish every step by keyboard or screen reader, in one look from the design's tokens. (INV-19, INV-31)
- E12-L01 (PRD `E12` line 1): This epic shall meet the line on how a new project is delivered as the PRD states it. ← PPLWKB-CAP-38
- E12-L02 (PRD `E12` line 2): This epic shall meet the line on whose rights open the pull request as the PRD states it. ← PPLWKB-CAP-38
- E12-L03 (PRD `E12` line 3): This epic shall meet the line on the isolation in which a project is generated as the PRD states it. ← PPLWKB-CAP-38
- E12-L04 (PRD `E12` line 4): This epic shall meet the line on the record of the template and its version as the PRD states it. ← PPLWKB-CAP-38
- E12-R01 (PRD `E12`, Delivers and Done when): This epic shall meet the part on a template, its questions and a project that runs as the PRD and the spine state it. ← PPLWKB-CAP-38

## Done when

- The merged pull request runs its first pipeline with no edit by hand.
- A hostile template harms nothing outside the job that renders it (INV-4).
- Each of the PRD's 4 numbered lines under `E12` has a passing check.

## Boundaries

- Non-goal: editing a project's code in the console, since pipeline changes go through git; updates of a project when its template changes, which is the next epic; a push to a shared branch.
- Non-goal: a catalogue or market of templates.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-38
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E12: Start a project from a template
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Capability map, the row E12, with `pyforge-pipeline-workbench:AD-46` and `pyforge-pipeline-workbench:AD-6`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Information Architecture, Room kept for later
- catalog — docs/reference/library-llms-full.md, the rows on templates

## Notes

- Decision: 2026-12-25 — this epic is cut into Stories as drafts, on the operator's word: "All of it - I want to reach a point where the entire product and all releases and planning complete - we can always edit and enhance as we progress and check / refine with every release - e.g revisit at run ready". Nothing of it is built before Story 209.1 has read it again, and that reading may write a Story again or drop it.
- Waits on the epic of `E05` because: the PRD's `E12` needs it. It also uses the private repositories and secrets of `E20` and the typed form of `E03`. The store holds these waits through Story 192.11, the close of release Prove. It is brought in by a team without a Kedro project.
- Source conflict: `pyforge-pipeline-workbench:AD-46` gives each private project a key or a token of its own and the service no identity of its own, while PRD `E12` line 2 opens the pull request with the requesting person's own rights.
- Decision: 2026-12-25 — in each conflict that these Notes name, the entries follow the PRD, and a ruling where one speaks. This is the product owner's reading; whoever keeps the other document brings it into line, or says why not.
- Open question: the architect, before release Start is revisited: how do a person's own rights on a git host reach the service and stay safe there?
- Open question: the product manager, before release Start is revisited: into which repository and directory does a new project go, and who may ask for one?
- Open question: the owner of `E12`, before release Start is revisited: what is a template, where is it kept, who adds one, which ship with a release, and which git hosts open pull requests?
- Open question: the architect, before release Start is revisited: which tool renders a template, and how is the package lock of a generated project made when the job has no network?
- Open question: the designer, before release Start is revisited: what do the button and the form look like? Neither has a sketch.
- Open question: steward, before release Start is revisited: which git host do the tests use?
- Open question: the operator, before release Start is revisited: who lends the machines for the screen-reader walks?
- Parked: OKR-2 — it is counted six months after the product is first offered outside; no Story of this epic can take it.
- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
