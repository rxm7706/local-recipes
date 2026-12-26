---
type: epic
title: "Take a run away as a workbook or a deck (pyforge-pipeline-workbench E27; PPLWKB-CAP-26, PPLWKB-CAP-10, PPLWKB-CAP-11)"
parent: initiative-pyforge-steward
covers: [PPLWKB-CAP-26, PPLWKB-CAP-10, PPLWKB-CAP-11]
okrs: [OKR-14]
invariants: [INV-7, INV-15, INV-17, INV-19, INV-20, INV-22, INV-24, INV-25, INV-26, INV-27, INV-30, INV-31]
sources: [docs/dreams/pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: []
refined: true
risk: medium
---

# Take a run away as a workbook or a deck (pyforge-pipeline-workbench E27; PPLWKB-CAP-26, PPLWKB-CAP-10, PPLWKB-CAP-11)

## Description

A person takes a run, a comparison or a dataset version away as a workbook, a slide deck or a Markdown deck. Each format is a part behind the extension point for what leaves the product, has a flag of its own and can ship by itself; the workbook comes first. It is the PRD's `E27`, on ruling 16, and release Show starts with it. These Stories are drafts, and the release is revisited before any of them is built.

## Outcome

Someone who was not at a run has its figures in the program that they work in, and can tell from the file which run and which versions made them.

## OKRs

The PRD's rows as written, without their links. Each band stays a proposal until its figure has been measured (ruling 35).

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-14** From a figure to its run | Time a person needs to get from a figure on a page, dashboard, slide or sheet to the run that made it | Not possible from the reference project's dashboard | 5 min | 3 min | 1 min | Watched sessions with five figures, before each release that adds a way out | E13, E19, E25, E27, E29 |

## Requirements

Each line below, but the copies of the parent's `PPLWKB-CAP` lines and a line marked as this epic's own, binds the epic to what its brackets name in the PRD, the spine, the design, the test design or a ruling, as it is stated there. Those words govern, except where a Note of this epic decides a `Source conflict:`, or marks a part as parked or not carried here. The line here names the part, and states none of its figures or conditions.

A Story that covers a line owes all of what governs for that line or named part, whether or not its checks name each condition. Where several Stories cover the same line, they owe it together, and the one that comes last in the order of the store owes whatever the others' checks do not show. For conditions, the review of the last covering Story is the check.

- PPLWKB-CAP-26: WHEN a person exports a run, comparison or dataset, the exporter shall write a workbook or deck that names its source run. (E27, INV-27)
- PPLWKB-CAP-10: WHEN the service refuses or ends something, the service shall name the reason and one next act. (INV-30)
- PPLWKB-CAP-11: The console shall let a person finish every step by keyboard or screen reader, in one look from the design's tokens. (INV-19, INV-31)
- E27-L01 (PRD `E27` line 1): This epic shall meet the line on project text and formulas as the PRD states it. ← PPLWKB-CAP-26
- E27-L02 (PRD `E27` line 2): This epic shall meet the line on what the person who asked may read as the PRD states it. ← PPLWKB-CAP-26
- E27-L03 (PRD `E27` line 3): This epic shall meet the line on a dataset with more rows than a format can hold as the PRD states it. ← PPLWKB-CAP-26
- E27-L04 (PRD `E27` line 4): This epic shall meet the line on the container that makes an export as the PRD states it. ← PPLWKB-CAP-26
- E27-L05 (PRD `E27` line 5): This epic shall meet the line on slide titles and text alternatives as the PRD states it. ← PPLWKB-CAP-26
- E27-M1 (OKR-14): This epic shall take the figure of OKR-14 as the PRD states it. ← PPLWKB-CAP-26

## Invariants

The rules whose check comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-7 — Refuse by default: This epic shall keep the rule as the PRD states it.
- INV-15 — The record outlives the data: This epic shall keep the rule as the PRD states it.
- INV-17 — No silent calls: This epic shall keep the rule as the PRD states it.
- INV-19 — Usable by keyboard and screen reader: This epic shall keep the rule as the PRD states it.
- INV-20 — Behind a flag: This epic shall keep the rule as the PRD states it.
- INV-22 — The API can do what the console can: This epic shall keep the rule as the PRD states it.
- INV-24 — Observed or reported: This epic shall keep the rule as the PRD states it.
- INV-25 — A plug-in admits what it weakens: This epic shall keep the rule as the PRD states it.
- INV-26 — No silent fallback: This epic shall keep the rule as the PRD states it.
- INV-27 — Exports say where they came from: This epic shall keep the rule as the PRD states it.
- INV-30 — Every refusal explains itself: This epic shall keep the rule as the PRD states it.
- INV-31 — One look: This epic shall keep the rule as the PRD states it.

## Done when

- Each format opens in its usual program without a warning, and from a file alone a person reaches the run that made a figure in it (PRD `E27`, *Done when*).
- Every sheet and slide of every export prints its source, and Office's Document Inspector leaves it there (INV-27).
- Each of the PRD's 5 numbered lines under `E27` has a passing check or a signed review.

## Boundaries

- Non-goal: the evidence bundle, which is `E08`; an export of a project's page or of a lineage path; a content credential inside a file (`pyforge-pipeline-workbench:AD-68`).
- Non-goal: packages of exporters that others write (`E32`); the tray of a run that keeps no data (`E31`).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, PPLWKB-CAP-26, PPLWKB-CAP-10, PPLWKB-CAP-11
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E27: Take a run away as a workbook or a deck
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Capability map, the row E27, with `pyforge-pipeline-workbench:AD-49` and `pyforge-pipeline-workbench:AD-68`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Exports, Lineage and Meaning
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, section Components, *Source line*
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the state export
- catalog — docs/reference/library-llms-full.md

## Notes

- Decision: 2026-12-25 — this epic is cut into draft Stories, on the operator's word that all releases be planned and checked again at each release. Story 195.1 revisits the release before anything of it is built.
- Needs (PRD): `E08`, for the export document, the stamp and the job, and `E17`, for the flags and the seam. Both are of releases before Show, and the wait on the release before stands on Story 195.1.
- A designer draws, before release Show is revisited: the Export page for a run, a comparison and a dataset version (the one sketch is from the design's first version and shows the parts at its foot, which are held); the sheets of the workbook and where the printed source stands on each; the slides of the deck, with their titles; the slides of the Markdown deck; and the states of an export while it is made, when it fails, when rows were left out, when a format is off and when the file is offered no longer. No screen is decided here.
- Source conflict: the design leaves a column classed as personal out of an export unless the person asks, and no line of PRD `E27` does; a classification comes with `E30`, in release Grow. The entries follow the PRD, and the open question on it stands.
- Source conflict: `pyforge-pipeline-workbench:AD-68` has the Markdown deck hold Marp's HTML, and `pyforge-pipeline-workbench:AD-54` describes the tool image of an `export` job as Python and DuckDB.
- Check for `pyforge-pipeline-workbench:AD-68`: the spine names XlsxWriter for the workbook and `python-pptx` for the deck; the build reads the versions again.
- Open question: `pyforge-pipeline-workbench`, the product manager, before release Show is revisited: the design leaves a column classed as personal out of an export unless the person asks; no line of `E27` says so, and a classification is meaning, which `E30` brings in release Grow. Does an export of release Show hold such a column back, and by what would it know one?
- Open question: `pyforge-pipeline-workbench`, the architect, before release Show is revisited: which key makes the detached signature that goes with an export (`pyforge-pipeline-workbench:AD-68`), and how does a person who holds the file check it?
- Open question: `pyforge-pipeline-workbench`, the architect, before release Show is revisited: the Markdown deck is the text file and Marp's HTML (`pyforge-pipeline-workbench:AD-68`), and the tool image of an `export` job holds Python and DuckDB (`pyforge-pipeline-workbench:AD-54`). Which program makes the HTML, and in which image?
- Open question: `pyforge-pipeline-workbench`, the product manager, before release Show is revisited: a worksheet has a limit of its own; how many rows may a slide deck and a Markdown deck take of one dataset before the file says that it left rows out?
- Open question: `pyforge-pipeline-workbench`, the product manager, before release Show is revisited: the PRD's *Done when* has a person who holds only the file reach the run that made a figure, and INV-7 closes a run to anyone without a grant. Is the sentence read right as: from the file alone, with no other knowledge, a signed-in person with a grant reaches the run?
- Open question: `pyforge-pipeline-workbench`, the designer, before release Show is revisited: what do the Export page, the files and the states of an export look like, as the designer's list in these Notes names them?
- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
