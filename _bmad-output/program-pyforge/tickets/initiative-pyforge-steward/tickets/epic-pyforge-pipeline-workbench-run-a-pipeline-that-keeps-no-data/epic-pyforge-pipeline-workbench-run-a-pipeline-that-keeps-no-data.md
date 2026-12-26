---
type: epic
title: "Run a pipeline that keeps no data (pyforge-pipeline-workbench E31; PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-31)"
parent: initiative-pyforge-steward
covers: [PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-31]
okrs: [OKR-12]
invariants: [INV-4, INV-5, INV-7, INV-12, INV-13, INV-14, INV-15, INV-16, INV-19, INV-24, INV-27, INV-29, INV-30, INV-31]
sources: [docs/dreams/pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: []
refined: true
risk: high
---

# Run a pipeline that keeps no data (pyforge-pipeline-workbench E31; PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-31)

## Description

An owner marks a pipeline as one that keeps no data. A person sets its conditions and runs it, now or on a timer. It reads its sources and works in a private lake, ends in a dashboard, a deck or a workbook, and then the working data is gone. The product holds the code, the settings and a receipt. It is the PRD's `E31`, and the whole of release Leave nothing.

## Outcome

A team can get a dashboard or a file out of data that the product does not keep, and can show afterwards what was run and what was read.

## OKRs

The PRD's rows as written, without their links. Each band stays a proposal until its figure has been measured (ruling 35).

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-12** Started here | Share of the reference project's runs in a month that start from the page, a timer or the API, and not from a terminal or another job | 0% | 30% | 60% | 85% | The record, monthly from release Watch | E03, E18, E20, E21, E23, E31 |

## Invariants

The rules that the acts and the pages of this epic must keep. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-4 — Isolated runs: This epic shall keep the rule as the PRD states it.
- INV-5 — Limited runs: This epic shall keep the rule as the PRD states it.
- INV-7 — Refuse by default: This epic shall keep the rule as the PRD states it.
- INV-12 — Masked secrets: This epic shall keep the rule as the PRD states it.
- INV-13 — One row for each version: This epic shall keep the rule as the PRD states it.
- INV-14 — Projects stay apart: This epic shall keep the rule as the PRD states it.
- INV-15 — The record outlives the data: This epic shall keep the rule as the PRD states it.
- INV-16 — Append-only audit: This epic shall keep the rule as the PRD states it.
- INV-19 — Usable by keyboard and screen reader: This epic shall keep the rule as the PRD states it.
- INV-24 — Observed or reported: This epic shall keep the rule as the PRD states it.
- INV-27 — Exports say where they came from: This epic shall keep the rule as the PRD states it.
- INV-29 — Working data is removed: This epic shall keep the rule as the PRD states it.
- INV-30 — Every refusal explains itself: This epic shall keep the rule as the PRD states it.
- INV-31 — One look: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copies of the parent's `PPLWKB-CAP` lines and a line marked as this epic's own, binds the epic to what its brackets name in the PRD, the spine, the design, the test design or a ruling, as it is stated there. Those words govern, except where a Note of this epic decides a `Source conflict:`, or marks a part as parked or not carried here. The line here names the part, and states none of its figures or conditions.

A Story that covers a line owes all of what governs for that line or named part, whether or not its checks name each condition. Where several Stories cover the same line, they owe it together, and the one that comes last in the order of the store owes whatever the others' checks do not show. For conditions, the review of the last covering Story is the check.

- PPLWKB-CAP-31: WHEN the session of a run that keeps no data ends, the run engine shall remove its working data and keep a receipt. (E31, INV-29)
- PPLWKB-CAP-10: WHEN the service refuses or ends something, the service shall name the reason and one next act. (INV-30)
- PPLWKB-CAP-11: The console shall let a person finish every step by keyboard or screen reader, in one look from the design's tokens. (INV-19, INV-31)
- E31-L01 (PRD `E31` line 1): This epic shall meet the line on the end of a session as the PRD states it. ← PPLWKB-CAP-31
- E31-L02 (PRD `E31` line 2): This epic shall meet the line on the output of a run that a timer started as the PRD states it. ← PPLWKB-CAP-31
- E31-L03 (PRD `E31` line 3): This epic shall meet the line on what goes into the tray as the PRD states it. ← PPLWKB-CAP-31
- E31-L04 (PRD `E31` line 4): This epic shall meet the line on a write to a place outside the session as the PRD states it. ← PPLWKB-CAP-31
- E31-L05 (PRD `E31` line 5): This epic shall meet the line on what the receipt opens with as the PRD states it. ← PPLWKB-CAP-31
- E31-L06 (PRD `E31` line 6): This epic shall meet the line on running such a run again as the PRD states it. ← PPLWKB-CAP-31
- E31-L07 (PRD `E31` line 7): This epic shall meet the line on the log of such a run as the PRD states it. ← PPLWKB-CAP-31
- E31-L08 (PRD `E31` line 8): This epic shall meet the line on what the console says that the word removed does not cover as the PRD states it. ← PPLWKB-CAP-31
- E31-R01 (PRD `E31`, Needs; `pyforge-pipeline-workbench:AD-66`): This epic shall meet the part on the DuckLake trial as the PRD and the spine state it. ← PPLWKB-CAP-31
- E31-R02 (PRD `E31`, Delivers; `pyforge-pipeline-workbench:AD-67`): This epic shall meet the part on the private lake of a session as the PRD and the spine state it. ← PPLWKB-CAP-31

## Done when

- After each way in which a session can end, the host lists no container, volume, table or file of it, and the receipt says that no rows were kept (INV-29).
- A run that a timer started leaves its files in the tray and nothing of its working data, and the files go in the time that ruling 21 gives.
- A pipeline that would write outside its session, where its owner has not allowed it, does not start.
- Each of the PRD's 8 numbered lines under `E31` has a passing check.

## Boundaries

- Non-goal: handing such a run to an orchestrator, since only the product's own container executes it (`pyforge-pipeline-workbench:AD-39`); a replay of it, or a comparison of its rows; a cover for disk blocks, a host's own snapshots or a file that somebody took (`E31`, line 8).
- Non-goal: keeping large datasets in DuckLake (`E15`); the dashboards themselves (`E25`); the workbook and deck formats themselves (`E27`).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-31
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E31: Run a pipeline that keeps no data
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-29
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Capability map, the row E31, with `pyforge-pipeline-workbench:AD-39`, `pyforge-pipeline-workbench:AD-41`, `pyforge-pipeline-workbench:AD-42` and `pyforge-pipeline-workbench:AD-67`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, sections Runs That Keep No Data and Key Flows, Flow 6
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the states nform, session and nreceipt
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, Invariant coverage, the row INV-29; the test design plans nothing else of this release

## Notes

- Decision: 2026-12-25 — this epic is cut into Stories as drafts, on the operator's word: "All of it - I want to reach a point where the entire product and all releases and planning complete - we can always edit and enhance as we progress and check / refine with every release - e.g revisit at run ready". Nothing of it is built before Story 201.1 has read it again, and that reading may write a Story again or drop it.
- Waits on the epics of `E18`, `E25` and `E27` because: the PRD's `E31` needs them. The store holds `E25` and `E27` as waits on their Stories; `E18` comes through Story 192.11. It is brought in by `E27` with one file format; a live dashboard also needs `E25`.
- Waits on the epics of `E03`, `E07` and `E21` because: the form that asks what to make, the replay that such a run does not offer and the backup that must leave its log out come with them.
- Source conflict: the PRD's `E31` needs the DuckLake spike of `E15`, and its Releases table puts `E15` in release Grow, after this release. Story 201.2 runs the spike here. The epic of `E15` cuts no spike of its own: Story 204.2 waits on this one.
- Source conflict: PRD `E31` line 1 ends a session at the first of three things, and `pyforge-pipeline-workbench:AD-39` adds a fourth, a run that does not succeed.
- Source conflict: the check of PRD `E31` line 4 is a pipeline that writes to a store dataset, while `pyforge-pipeline-workbench:AD-67` has the run save rows and kept files through its door into the private lake.
- Source conflict: PRD `E31` line 5 has the receipt open with what it cannot do, while the design keeps a receipt's questions in one order and answers this under 'Can it be repeated'.
- Source conflict: the design's sketches of the form and the session give a session 1 hour and 30 minutes more at a press, and the PRD and the design's text give other times; the design lists these sketches as behind.
- Source conflict: the spine's *Stack* has DuckLake and its extension files needed for `E15`, of release Grow, while `pyforge-pipeline-workbench:AD-67` builds the private lake of `E31`, of the release before it, of DuckLake.
- Source conflict: PRD `E31` line 4 lets an owner allow a write outside the session, while *Done when* has the receipt say that no rows were kept and `pyforge-pipeline-workbench:AD-41` has one ledger row for each dataset with the state `removed`.
- Decision: 2026-12-25 — in each conflict that these Notes name, the entries follow the PRD, and a ruling where one speaks. This is the product owner's reading; whoever keeps the other document brings it into line, or says why not.
- Open question: the owner of `E31`, before release Leave nothing is revisited: are 15 unused minutes and 2 hours after the run the two ends, which the PRD marks as proposed?
- Open question: the product manager, with the architect, before release Leave nothing is revisited: does a run that does not succeed end its session at once?
- Open question: the architect, before release Leave nothing is revisited: which outputs count as outside the session, and what stops a write that no entry of the catalog names?
- Open question: the operator, before release Leave nothing is revisited: what may a receipt say about data that was not kept (Dream question 14), and who may fetch from the tray, and more than once?
- Open question: the designer, before release Leave nothing is revisited: where on the receipt does the sentence on what it cannot do stand?
- Open question: the product manager, before release Leave nothing is revisited: who besides the person who asked may look at a session and end it? The design shows a second person looking, and the PRD says 'its person'.
- Open question: the keeper of the reference project and the architect, before release Leave nothing is revisited: which DuckDB and DuckLake versions does the trial use?
- Open question: steward, before release Leave nothing is revisited: who adds DuckLake and its extension files to the library catalog, which lists neither?
- Open question: the product manager, with the architect, before release Leave nothing is revisited: where an owner allows a run of such a pipeline to write a dataset outside its session, what do the receipt and the ledger say of that dataset, and may it be loaded by tag or by a day?
- Open question: the architect, before release Leave nothing is revisited: does the daily backup of `E21` hold a file of the tray, which would outlive the 72 hours?
- Open question: the architect, before release Leave nothing is revisited: does a dataset of a session have a ledger row while the session is open?
- Open question: the operator, before release Leave nothing is revisited: who lends the machines for the screen-reader walks?
- Parked: OKR-12 — the figure is taken each month from release Watch on; no Story of this epic adds a count.
- Not carried here: 2026-12-25 — the move of a large dataset to DuckLake (`E15`), which the same spike also serves.
- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
