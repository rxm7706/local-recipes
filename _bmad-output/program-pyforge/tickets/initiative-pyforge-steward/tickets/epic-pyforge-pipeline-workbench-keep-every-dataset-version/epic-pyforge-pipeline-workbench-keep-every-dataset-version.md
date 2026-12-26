---
type: epic
title: "Keep every dataset version (pyforge-pipeline-workbench E04; PPLWKB-CAP-6, PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-18)"
parent: initiative-pyforge-steward
covers: [PPLWKB-CAP-6, PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-18]
okrs: [OKR-4]
invariants: [INV-2, INV-4, INV-5, INV-8, INV-13, INV-14, INV-15, INV-19, INV-30, INV-31]
sources: [docs/dreams/pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: []
refined: true
risk: high
---

# Keep every dataset version (pyforge-pipeline-workbench E04; PPLWKB-CAP-6, PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-18)

## Description

A dataset that a project sends to the store gets its rows kept in PostgreSQL as JSONB, one version for each run. The project adds one entry to its own Kedro catalog for it, and loads any past version it kept. A run outside the product may load with a token and may not save (ruling 12). It is the PRD's `E04`, narrower than before: it keeps the rows, under the ledger that `E19` opened. It belongs to release Repeat, and its Stories are drafts, revisited before anything of the release is built (187.1).

## Outcome

A project's tables are kept row for row, and any version that it kept comes back as it was saved.

## OKRs

The PRD's rows as written, without their links. Each band stays a proposal until its figure has been measured (ruling 35).

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-4** Matching replays | Share of replays whose output digests equal the original's, over a reference set: deterministic pipelines that `E07` chooses | Not measured | 95% | 99% | 100% | Nightly reference set; the administrator page counts real replays | E04, E07 |

## Invariants

The rules whose check comes due here, for what this epic builds. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-2 — Fixed before start: This epic shall keep the rule as the PRD states it.
- INV-4 — Isolated runs: This epic shall keep the rule as the PRD states it.
- INV-5 — Limited runs: This epic shall keep the rule as the PRD states it.
- INV-13 — One row for each version: This epic shall keep the rule as the PRD states it.
- INV-14 — Projects stay apart: This epic shall keep the rule as the PRD states it.
- INV-15 — The record outlives the data: This epic shall keep the rule as the PRD states it.
- INV-19 — Usable by keyboard and screen reader: This epic shall keep the rule as the PRD states it.
- INV-30 — Every refusal explains itself: This epic shall keep the rule as the PRD states it.
- INV-31 — One look: This epic shall keep the rule as the PRD states it.
- INV-8 — One set of rules: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copies of the parent's `PPLWKB-CAP` lines and a line marked as this epic's own, binds the epic to what its brackets name in the PRD, the spine, the design, the test design or a ruling, as it is stated there. Those words govern, except where a Note of this epic decides a `Source conflict:`, or marks a part as parked or not carried here. The line here names the part, and states none of its figures or conditions.

A Story that covers a line owes all of what governs for that line or named part, whether or not its checks name each condition. Where several Stories cover the same line, they owe it together, and the one that comes last in the order of the store owes whatever the others' checks do not show. Story 190.7 counts the numbered PRD lines of release Repeat against the tests and signed reviews at the end of that release. That count finds a line with nothing behind it, not a missed condition. For conditions, the review of the last covering Story is the check.

- PPLWKB-CAP-18: WHEN a run saves a dataset to the store, the store shall keep its rows as one version that loads back unchanged. (E04)
- PPLWKB-CAP-6: The run engine shall execute each run in a container of its own, under limits, without any service credential. (E01, INV-1, INV-4, INV-5, INV-17)
- PPLWKB-CAP-10: WHEN the service refuses or ends something, the service shall name the reason and one next act. (INV-30)
- PPLWKB-CAP-11: The console shall let a person finish every step by keyboard or screen reader, in one look from the design's tokens. (INV-19, INV-31)
- E04-L01 (PRD `E04` line 1): This epic shall meet the line on a dataset whose columns changed as the PRD states it. ← PPLWKB-CAP-18
- E04-L02 (PRD `E04` line 2): This epic shall meet the line on the transaction and the chunks of a save as the PRD states it. ← PPLWKB-CAP-18
- E04-L03 (PRD `E04` line 3): This epic shall meet the line on a node that fails after some of its saves as the PRD states it. ← PPLWKB-CAP-18
- E04-L04 (PRD `E04` line 4): This epic shall meet the line on what the ledger row of a version holds as the PRD states it. ← PPLWKB-CAP-18
- E04-L05 (PRD `E04` line 5): This epic shall meet the line on an empty dataset as the PRD states it. ← PPLWKB-CAP-18
- E04-L07 (PRD `E04` line 7): This epic shall meet the line on what a load returns as the PRD states it. ← PPLWKB-CAP-18
- E04-L08 (PRD `E04` line 8): This epic shall meet the line on a column that cannot come back unchanged as the PRD states it. ← PPLWKB-CAP-18
- E04-L09 (PRD `E04` line 9): This epic shall meet the line on the kinds of load as the PRD states it. ← PPLWKB-CAP-18
- E04-L10 (PRD `E04` line 10): This epic shall meet the line on a save to a pinned input as the PRD states it. ← PPLWKB-CAP-18
- E04-L11 (PRD `E04` line 11): This epic shall meet the line on keeping the last versions as the PRD states it. ← PPLWKB-CAP-18
- E04-L12 (PRD `E04` line 12): This epic shall meet the line on the processes of a run under Kedro's runners as the PRD states it. ← PPLWKB-CAP-18
- E04-L13 (PRD `E04` line 13): This epic shall meet the line on the command line that lists and prunes as the PRD states it. ← PPLWKB-CAP-18
- E04-L14 (PRD `E04` line 14): This epic shall meet the line on a dataset saved in several parts as the PRD states it. ← PPLWKB-CAP-18
- E04-L15 (PRD `E04` line 15): This epic shall meet the line on the dataset sizes that warn and refuse as the PRD states it. ← PPLWKB-CAP-18
- E04-L16 (PRD `E04` line 16): This epic shall meet the line on the digest of a version as the PRD states it. ← PPLWKB-CAP-18
- E04-L17 (PRD `E04` line 17): This epic shall meet the line on a store dataset among the outputs of a run outside the product as the PRD states it. ← PPLWKB-CAP-18
- E04-L18 (PRD `E04` line 18): This epic shall meet the line on a load of what the same run wrote as the PRD states it. ← PPLWKB-CAP-18
- E04-L19 (PRD `E04` line 19): This epic shall meet the line on which version is latest as the PRD states it. ← PPLWKB-CAP-18
- E01-L18.2 (PRD `E01` line 18): This epic shall meet the part on the limit on rows as the PRD states it. ← PPLWKB-CAP-6
- REPEAT-R01 (the spine, *What must be proved first*, the store trial): This epic shall meet the part on the path that the trial runs on as the spine states it. ← PPLWKB-CAP-18
- REPEAT-R02 (the spine, *What must be proved first*, the store trial; test design, store trial): This epic shall meet the part on the running of the trial as the spine and the test design state it. ← PPLWKB-CAP-18
- REPEAT-R03 (the spine, *What must be proved first*, the store trial): This epic shall meet the part on what follows a failed row as the spine states it. ← PPLWKB-CAP-18

## Done when

- A mixed-type table of 100,000 rows (proposed; the store trial sets the size) comes back with the same values, row order, column names and types; an empty table is a version with zero rows; and a laptop run that would save stops before its first node.
- The store trial has been read, and each failed row has its replacement (the PRD's Releases table).
- A catalog that names another project is refused a load without a grant, and a save and a prune always (INV-14).
- Each of the PRD's 18 numbered lines under `E04` that did not move has a passing check (gate `QG-003`).

## Boundaries

- Non-goal: DuckLake and the second backend's part of line 16 (`E15`); typed views for reporting tools (`E13`); replay and comparison (`E07`); roles and the grant of a read to another project (`E05`); a run outside the product that saves (ruling 12).
- Non-goal: kept files, their pages and the prune of files, which `E19` built in release Run.
- Touch point: `pyforge-atlas` — one small dataset of the reference project may move to the store, so that the epic has a real user; owner: atlas.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, PPLWKB-CAP-6, PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-18
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E04: Keep every dataset version
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Capability map, the row E04, and sections What the storage specification becomes and What must be proved first
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Find the run behind a version
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/mockups/dataset.html
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/pyforge-pipeline-workbench-handoff.md, section Repeat: E04, E05, E07, E17

## Notes

- Decision: 2026-12-25 — this epic is cut into draft Stories with the rest of release Repeat (ruling 69). Nothing of it is built before 187.1 has run and the store trial has been read.
- Decision: 2026-12-25 — the store trial stands here as Stories 187.2 to 187.4, as the trials of release Run stood in Epic 174. The PRD's Releases table asks it before release Repeat starts, and the spine before `E04`. The entries follow the PRD: of the release, only 187.1, the trial's own path in 187.2 and the person's proof in 188.1 come before the trial is read.
- Parked: OKR-4 — its reference set is chosen by `E07` and counted there (`E07-M1`).
- Not carried here: line 6 moved to `E19`, line 5. The part of line 16 on two backends comes with `E15`.
- Source conflict: PRD `E01` line 18 stops a run at its limit on rows, and `pyforge-pipeline-workbench:AD-60` refuses the save, so that its node fails. Story 187.17 follows the PRD.
- Source conflict: PRD `E04` line 11 has a project keep the last versions, PRD `E19` line 12 has an owner order each prune, and `pyforge-pipeline-workbench:AD-34` speaks of a number in the project's catalog that an owner's setting overrides.
- Source conflict: the spine has `E02`, in release Watch, choose between the two private places of `pyforge-pipeline-workbench:AD-20` once the store trial ends, and the trial comes before `E04`, in release Repeat.
- Source conflict: the store trial has a row on a replay, and replays come with `E07`, after `E04`.
- Decision: 2026-12-25 — in each conflict that these Notes name, the entries follow the PRD, and a ruling where one speaks. This is the product owner's reading; whoever keeps the other document brings it into line, or says why not.
- Open question: `pyforge-pipeline-workbench`, this epic's owner, before release Repeat is revisited: which logical types are on the store's list, does polars stand beside pandas, is an index that is not a range kept, at which sizes do rows warn and refuse, and how is the row table partitioned (spine, *Explicitly deferred decisions*; each is due when the store trial ends)?
- Open question: `pyforge-pipeline-workbench`, the product manager with the architect, before release Repeat is revisited: does a run that passes its limit on rows stop, or does its save fail, and is the size that refuses a save (line 15) that same limit?
- Open question: `pyforge-pipeline-workbench`, the product manager, before release Repeat is revisited: does keeping the last versions remove rows by itself or only on an owner's order, and where is the number set?
- Open question: `pyforge-pipeline-workbench`, the product manager with the architect, before release Repeat is revisited: can an owner upload into a store dataset, so that an upload gives a version of rows (lines 4 and 19)?
- Open question: `pyforge-pipeline-workbench`, the product manager, before release Repeat is revisited: where does the warning of line 15 show?
- Open question: `pyforge-pipeline-workbench`, the architect, before release Repeat is revisited: in which shape does a load of all versions reach a node, and how does the store trial try a replay (spine, open questions)?
- Open question: `pyforge-pipeline-workbench`, the keeper of the reference project, before release Repeat is revisited: which small dataset moves to the store, so that `E04` has a real user (PRD, decision *Who uses the rows first*)?
- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
