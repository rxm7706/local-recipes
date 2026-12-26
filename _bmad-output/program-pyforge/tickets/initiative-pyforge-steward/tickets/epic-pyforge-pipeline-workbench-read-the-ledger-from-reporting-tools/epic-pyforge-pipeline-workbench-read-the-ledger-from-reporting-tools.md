---
type: epic
title: "Read the ledger from reporting tools (pyforge-pipeline-workbench E13; PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-34)"
parent: initiative-pyforge-steward
covers: [PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-34]
okrs: [OKR-2, OKR-14]
invariants: [INV-7, INV-14, INV-19, INV-30, INV-31]
sources: [docs/dreams/pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: []
refined: true
risk: high
---

# Read the ledger from reporting tools (pyforge-pipeline-workbench E13; PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-34)

## Description

An analyst's reporting tool reads a dataset as an ordinary typed view, without knowing how the store keeps it. It is the PRD's `E13`, the sixth requirement of the operator's storage specification.

## Outcome

A dashboard of a team's own tool shows what the runs wrote, to those who may see it and to nobody else.

## OKRs

The PRD's rows as written, without their links. Each band stays a proposal until its figure has been measured (ruling 35).

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-2** Outside teams | Teams outside the maintainers that ran their own project for 30 days and said so in public | 0 | 3 | 10 | 40 | Adopters file and issue tracker, six months after the product is first offered outside | E05, E06, E11, E12, E13, E14, E15, E24, E32, E33 |
| **OKR-14** From a figure to its run | Time a person needs to get from a figure on a page, dashboard, slide or sheet to the run that made it | Not possible from the reference project's dashboard | 5 min | 3 min | 1 min | Watched sessions with five figures, before each release that adds a way out | E13, E19, E25, E27, E29 |

## Invariants

The rules whose check this epic runs on something new. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-7 — Refuse by default: This epic shall keep the rule as the PRD states it.
- INV-14 — Projects stay apart: This epic shall keep the rule as the PRD states it.
- INV-19 — Usable by keyboard and screen reader: This epic shall keep the rule as the PRD states it.
- INV-30 — Every refusal explains itself: This epic shall keep the rule as the PRD states it.
- INV-31 — One look: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copies of the parent's `PPLWKB-CAP` lines and a line marked as this epic's own, binds the epic to what its brackets name in the PRD, the spine, the design, the test design or a ruling, as it is stated there. Those words govern, except where a Note of this epic decides a `Source conflict:`, or marks a part as parked or not carried here. The line here names the part, and states none of its figures or conditions.

A Story that covers a line owes all of what governs for that line or named part, whether or not its checks name each condition. Where several Stories cover the same line, they owe it together, and the one that comes last in the order of the store owes whatever the others' checks do not show. For conditions, the review of the last covering Story is the check.

- PPLWKB-CAP-34: WHERE an analyst's reporting tool holds a reader role, the store shall answer it with a typed view of each published dataset. (E13)
- PPLWKB-CAP-10: WHEN the service refuses or ends something, the service shall name the reason and one next act. (INV-30)
- PPLWKB-CAP-11: The console shall let a person finish every step by keyboard or screen reader, in one look from the design's tokens. (INV-19, INV-31)
- E13-L01 (PRD `E13` line 1): This epic shall meet the line on what a view that fails to build leaves in place as the PRD states it. ← PPLWKB-CAP-34
- E13-L02 (PRD `E13` line 2): This epic shall meet the line on what the run page shows of a view that fails to build as the PRD states it. ← PPLWKB-CAP-34
- E13-L03 (PRD `E13` line 3): This epic shall meet the line on a refresh of a view as the PRD states it. ← PPLWKB-CAP-34
- E13-L04 (PRD `E13` line 4): This epic shall meet the line on the columns of a view as the PRD states it. ← PPLWKB-CAP-34
- E13-L05 (PRD `E13` line 5): This epic shall meet the line on a reader's database role as the PRD states it. ← PPLWKB-CAP-34
- E13-L06 (PRD `E13` line 6): This epic shall meet the line on a grant that ends as the PRD states it. ← PPLWKB-CAP-34
- E13-M1 (OKR-14): This epic shall take the figure of OKR-14 as the PRD states it. ← PPLWKB-CAP-34

## Done when

- A dashboard keeps answering while its dataset is written again, and a view that cannot be built leaves the data and the old view in place.
- A reader's role reads the published views of what its holder may see and nothing else, and an ended grant stops its next query (INV-7).
- The minutes from a figure on a tool's dashboard to the run that made it stand on record beside the bands of OKR-14 (proposed).
- Each of the PRD's 6 numbered lines under `E13` has a passing check.

## Boundaries

- Non-goal: a dashboard that the product opens (`E25`); a write by a reporting tool; a file taken away from the product (`E27`).
- Touch point: `pyforge-atlas` — the reference project, only if its keeper has a dataset of it kept as rows for the dashboard of Story 205.6; owner: atlas.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-34
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E13: Read the ledger from reporting tools, and section Scope and non-goals, the table of the later releases
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Capability map, the row E13, with `pyforge-pipeline-workbench:AD-36` and `pyforge-pipeline-workbench:AD-66` and the decisions that every epic keeps
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, sections State Patterns and Accessibility Floor
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Not in Scope

## Notes

- Decision: 2026-12-25 — this epic is cut into Stories as drafts, because the operator asked for all releases to be planned now. Story 204.1 reads each of them again, and no Story of release Grow is built before it.
- Decision: 2026-12-25 — the PRD gives this epic a trigger of its own, *a reporting tool that must read what runs wrote*. Story 204.1 reads whether it has happened.
- Waits on `E04` and `E05` (release Repeat) because: the dataset versions and the grants that a view and a reader's role follow come from them.
- Decision: 2026-12-25 — `E07` line 5 has the versions of a replay left out of the views from `E13` on. Story 205.1 owes that part.
- Source conflict: PRD `E13` has a tool read a dataset without knowing how the store keeps it, while the spine draws a view over the rows in PostgreSQL (`pyforge-pipeline-workbench:AD-36`), says `pyforge-pipeline-workbench:AD-66` binds `E13`, and lets nothing but the store open a lake. No document says how a dataset in DuckLake becomes a view.
- Decision: 2026-12-25 — the entries follow the PRD and leave the way to the architect. This is the product owner's reading; whoever keeps the other document brings it into line, or says why not.
- Open question: `pyforge-pipeline-workbench`, the architect, before release Grow is revisited: how is a view built of a dataset that DuckLake holds?
- Open question: `pyforge-pipeline-workbench`, the architect, before release Grow is revisited: how does a reporting tool on another machine reach the database, which the spine has listen on a local socket (spine, *Deployment*), and how is that connection protected?
- Open question: `pyforge-pipeline-workbench`, the product manager, before release Grow is revisited: who may publish a dataset and withdraw it, and which datasets can be published?
- Open question: `pyforge-pipeline-workbench`, the product manager, before release Grow is revisited: does a view name the run and the version that it shows, so that a person gets from a figure on another tool's dashboard to the run that made it (OKR-14)?
- Open question: `pyforge-pipeline-workbench`, the architect, before release Grow is revisited: when does a reader's role learn that its holder left a group at the identity provider? The service reads groups again on a request to it (`E05` line 5), and a query on the database is none.
- Open question: `pyforge-pipeline-workbench`, the architect, before release Grow is revisited: which indexes does a view have (`pyforge-pipeline-workbench:AD-36`)?
- Open question: `pyforge-pipeline-workbench`, the product manager, before release Grow is revisited: does a view that fails change anything about the state of its run?
- Open question: `pyforge-pipeline-workbench`, the designer, before release Grow is revisited: how does the run page show a failed view? No sketch holds it.
- Open question: `pyforge-pipeline-workbench`, the test architect, before release Grow is revisited: which scenarios and which gates cover this epic? The test design of 2026-12-24 covers the first release alone (`test-design-qa.md`, *Not in Scope*), so no Story here names a scenario or a gate of it.
- Decision: 2026-12-25 — no Story of this epic records OKR-2, which the PRD reads from an adopters file and an issue tracker, six months after the product is first offered outside.
- Parked: OKR-2 — no Story of this epic takes its figure; the release's revisit decides where it is counted.
- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
