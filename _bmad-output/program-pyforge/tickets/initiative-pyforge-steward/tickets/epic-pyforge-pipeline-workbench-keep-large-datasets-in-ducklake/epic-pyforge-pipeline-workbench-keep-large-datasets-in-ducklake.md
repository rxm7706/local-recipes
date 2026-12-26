---
type: epic
title: "Keep large datasets in DuckLake (pyforge-pipeline-workbench E15; PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-33)"
parent: initiative-pyforge-steward
covers: [PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-33]
okrs: [OKR-2]
invariants: [INV-4, INV-7, INV-13, INV-14, INV-15, INV-17, INV-19, INV-25, INV-26, INV-30, INV-31]
sources: [docs/dreams/pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: []
refined: true
risk: high
---

# Keep large datasets in DuckLake (pyforge-pipeline-workbench E15; PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-33)

## Description

A project owner moves a dataset that is too large for JSONB to DuckLake: the data in Parquet files, the catalog in PostgreSQL, and DuckDB to read and write it. The ledger, the grants and the load options stay the same. It is the PRD's `E15`, on rulings 6 and 20, and the PRD calls it the least certain epic, so a spike on one dataset of the reference project comes before the backend.

## Outcome

A dataset that has outgrown the database stays under the same ledger, grants and versions.

## OKRs

The PRD's rows as written, without their links. Each band stays a proposal until its figure has been measured (ruling 35).

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-2** Outside teams | Teams outside the maintainers that ran their own project for 30 days and said so in public | 0 | 3 | 10 | 40 | Adopters file and issue tracker, six months after the product is first offered outside | E05, E06, E11, E12, E13, E14, E15, E24, E32, E33 |

## Invariants

The rules whose check this epic runs on something new. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-4 — Isolated runs: This epic shall keep the rule as the PRD states it.
- INV-7 — Refuse by default: This epic shall keep the rule as the PRD states it.
- INV-13 — One row for each version: This epic shall keep the rule as the PRD states it.
- INV-14 — Projects stay apart: This epic shall keep the rule as the PRD states it.
- INV-15 — The record outlives the data: This epic shall keep the rule as the PRD states it.
- INV-17 — No silent calls: This epic shall keep the rule as the PRD states it.
- INV-19 — Usable by keyboard and screen reader: This epic shall keep the rule as the PRD states it.
- INV-25 — A plug-in admits what it weakens: This epic shall keep the rule as the PRD states it.
- INV-26 — No silent fallback: This epic shall keep the rule as the PRD states it.
- INV-30 — Every refusal explains itself: This epic shall keep the rule as the PRD states it.
- INV-31 — One look: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copies of the parent's `PPLWKB-CAP` lines and a line marked as this epic's own, binds the epic to what its brackets name in the PRD, the spine, the design, the test design or a ruling, as it is stated there. Those words govern, except where a Note of this epic decides a `Source conflict:`, or marks a part as parked or not carried here. The line here names the part, and states none of its figures or conditions.

A Story that covers a line owes all of what governs for that line or named part, whether or not its checks name each condition. Where several Stories cover the same line, they owe it together, and the one that comes last in the order of the store owes whatever the others' checks do not show. For conditions, the review of the last covering Story is the check.

- PPLWKB-CAP-33: WHERE a dataset is too large for JSONB, the store shall keep it in DuckLake under the same ledger and grants. (E15)
- PPLWKB-CAP-10: WHEN the service refuses or ends something, the service shall name the reason and one next act. (INV-30)
- PPLWKB-CAP-11: The console shall let a person finish every step by keyboard or screen reader, in one look from the design's tokens. (INV-19, INV-31)
- E15-L01 (PRD `E15` line 1): This epic shall meet the line on the version that a run wrote or read as the PRD states it. ← PPLWKB-CAP-33
- E15-L02 (PRD `E15` line 2): This epic shall meet the line on the writer of the DuckLake catalog as the PRD states it. ← PPLWKB-CAP-33
- E15-L03 (PRD `E15` line 3): This epic shall meet the line on data whose ledger row never came as the PRD states it. ← PPLWKB-CAP-33
- E15-L04 (PRD `E15` line 4): This epic shall meet the line on a prune and the files it leaves as the PRD states it. ← PPLWKB-CAP-33

## Done when

- The checks of `E04` for loading, tags, latest, grants and digests pass on both backends, and a version moved from one to the other has the same digest.
- The spike's file says pass or fail for each fall that the spine names, and the spine matches it.
- A save, a load and a prune work on a network that blocks every unlisted host (INV-17).
- Each of the PRD's 4 numbered lines under `E15` has a passing check.

## Boundaries

- Non-goal: any storage backend beside this one; the private lake of a run that keeps no data (`E31`, `pyforge-pipeline-workbench:AD-67`); typed views for reporting tools (`E13`).
- Touch point: `pyforge-atlas` — the dataset that the spike uses, and the DuckDB that its own lock keeps; owner: atlas.
- Touch point: the library catalog — DuckLake and its extension files; owner: steward.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-33
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E15: Keep large datasets in DuckLake, and section Scope and non-goals, the table of the later releases
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Capability map, the row E15, with `pyforge-pipeline-workbench:AD-35` and `pyforge-pipeline-workbench:AD-66` and the decisions that every epic keeps
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Optional Parts, the slot *Where rows live*
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Not in Scope

## Notes

- Decision: 2026-12-25 — this epic is cut into Stories as drafts, because the operator asked for all releases to be planned now. Story 204.1 reads each of them again, and no Story of release Grow is built before it.
- Decision: 2026-12-25 — the PRD gives this epic a trigger of its own, *a dataset that passes the size the JSONB store accepts*. Story 204.1 reads whether it has happened.
- Decision: 2026-12-25 — the spike that the PRD puts before this epic is Story 201.2, of release Leave nothing: it is the spike's file that *Done when* means, and Story 204.2 waits on it.
- Open question: the operator, before release Grow is revisited: Story 201.2 waits on the revisit of release Leave nothing (Story 201.1), so is that release revisited first, or does the spike move here?
- Waits on `E04` and `E17` (release Repeat) because: the rows in PostgreSQL, the checks that run on both backends, the seam for where rows live and its flag come from them.
- Waits on Story 201.2 (release Leave nothing) because: it is the spike on one dataset of the reference project that the PRD names for `E15`, and no Story of this epic repeats it. If the revisit of Leave nothing drops that Story, this epic cuts the spike itself.
- Source conflict: the PRD's decision *DuckDB and Ibis* is needed before `E15`, while the spine has the store depend on neither the project's DuckDB nor Ibis and puts that question to the reference run (spine, open questions; `pyforge-pipeline-workbench:AD-66`).
- Decision: 2026-12-25 — the entries follow the PRD: Story 204.2 carries the question. This is the product owner's reading; whoever keeps the other document brings it into line, or says why not.
- Open question: `pyforge-pipeline-workbench`, the architect, before release Grow is revisited: do the two sizes of `E04` line 15 hold for a dataset kept in DuckLake, and what does the refusal of a large save then name as its next act? That line names the file as the way out, and a dataset that passes the size is what brings this epic in.
- Open question: `pyforge-pipeline-workbench`, the architect, before release Grow is revisited: what does a backup of `E21` hold of a lake, how does a restore keep the catalog and the files in step, and can a pruned version come back (`pyforge-pipeline-workbench:AD-55`, `pyforge-pipeline-workbench:AD-66`)?
- Open question: `pyforge-pipeline-workbench`, the architect, before release Grow is revisited: what does a move that stops halfway leave, can a dataset be moved back, and does every held version move or only those saved after the move?
- Open question: `pyforge-pipeline-workbench`, the keeper of the reference project, before release Grow is revisited: which DuckDB does the project keep beside its Ibis (PRD, decision *DuckDB and Ibis*)?
- Open question: `pyforge-pipeline-workbench`, steward, before release Grow is revisited: who adds DuckLake and its extension files to the library catalog, which lists neither (spine, *Stack*)?
- Open question: `pyforge-pipeline-workbench`, the test architect, before release Grow is revisited: which scenarios and which gates cover this epic? The test design of 2026-12-24 covers the first release alone (`test-design-qa.md`, *Not in Scope*), so no Story here names a scenario or a gate of it.
- Decision: 2026-12-25 — no Story of this epic records OKR-2, which the PRD reads from an adopters file and an issue tracker, six months after the product is first offered outside.
- Parked: OKR-2 — no Story of this epic takes its figure; the release's revisit decides where it is counted.
- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
