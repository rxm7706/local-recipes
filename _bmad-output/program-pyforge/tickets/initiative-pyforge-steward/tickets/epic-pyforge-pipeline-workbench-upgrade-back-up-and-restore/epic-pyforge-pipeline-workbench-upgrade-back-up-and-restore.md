---
type: epic
title: "Upgrade, back up and restore (pyforge-pipeline-workbench E21; PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-17)"
parent: initiative-pyforge-steward
covers: [PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-17]
okrs: [OKR-12]
invariants: [INV-6, INV-11, INV-16, INV-17, INV-19, INV-30, INV-31]
sources: [docs/dreams/pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: []
refined: true
risk: high
---

# Upgrade, back up and restore (pyforge-pipeline-workbench E21; PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-17)

## Description

An administrator upgrades the service, backs it up and restores it, and sees its health, its disk and its own figures on one page. It is the PRD's `E21`, split from `E06`. It is the last epic of release Watch, so it holds the count of the release's numbered lines.

## Outcome

A team upgrades the service without losing a run or its record, and can get both back on a clean machine.

## OKRs

The PRD's rows as written, without their links. Each band stays a proposal until its figure has been measured (ruling 35).

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-12** Started here | Share of the reference project's runs in a month that start from the page, a timer or the API, and not from a terminal or another job | 0% | 30% | 60% | 85% | The record, monthly from release Watch | E03, E18, E20, E21, E23, E31 |

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-6 — True end states: This epic shall keep the rule as the PRD states it.
- INV-11 — No shared defaults: This epic shall keep the rule as the PRD states it.
- INV-16 — Append-only audit: This epic shall keep the rule as the PRD states it.
- INV-17 — No silent calls: This epic shall keep the rule as the PRD states it.
- INV-19 — Usable by keyboard and screen reader: This epic shall keep the rule as the PRD states it.
- INV-30 — Every refusal explains itself: This epic shall keep the rule as the PRD states it.
- INV-31 — One look: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copies of the parent's `PPLWKB-CAP` lines and a line marked as this epic's own, binds the epic to what its brackets name in the PRD, the spine, the design, the test design or a ruling, as it is stated there. Those words govern, except where a Note of this epic decides a `Source conflict:`, or marks a part as parked or not carried here. The line here names the part, and states none of its figures or conditions.

A Story that covers a line owes all of what governs for that line or named part, whether or not its checks name each condition. Where several Stories cover the same line, they owe it together, and the one that comes last in the order of the store owes whatever the others' checks do not show. For conditions, the review of the last covering Story is the check.

Story 186.12 counts the numbered PRD lines of release Watch against the tests and signed reviews at the end of that release. That count finds a line with nothing behind it, not a missed condition.

- PPLWKB-CAP-10: WHEN the service refuses or ends something, the service shall name the reason and one next act. (INV-30)
- PPLWKB-CAP-11: The console shall let a person finish every step by keyboard or screen reader, in one look from the design's tokens. (INV-19, INV-31)
- PPLWKB-CAP-17: IF an upgrade fails, THEN the installer shall leave the earlier version running with its data. (E21)
- E21-L01 (PRD `E21` line 1): This epic shall meet the line on the backup before an upgrade as the PRD states it. ← PPLWKB-CAP-17
- E21-L02 (PRD `E21` line 2): This epic shall meet the line on live runs during an upgrade as the PRD states it. ← PPLWKB-CAP-17
- E21-L03 (PRD `E21` line 3): This epic shall meet the line on live runs in a restored backup as the PRD states it. ← PPLWKB-CAP-17
- E21-L04 (PRD `E21` line 4): This epic shall meet the line on a part that does not answer as the PRD states it. ← PPLWKB-CAP-17
- E21-L05 (PRD `E21` line 5): This epic shall meet the line on the disk that is used and the day it fills as the PRD states it. ← PPLWKB-CAP-17
- E21-L06 (PRD `E21` line 6): This epic shall meet the line on the figures of the install as the PRD states it. ← PPLWKB-CAP-17
- E21-L07 (PRD `E21` line 7): This epic shall meet the line on the last backup and the last tested restore as the PRD states it. ← PPLWKB-CAP-17
- E21-L08 (PRD `E21` line 8): This epic shall meet the line on the encryption of a backup as the PRD states it. ← PPLWKB-CAP-17
- E21-L09 (PRD `E21` line 9): This epic shall meet the line on the daily backup as the PRD states it. ← PPLWKB-CAP-17
- E21-L10 (PRD `E21` line 10): This epic shall meet the line on the time to restore as the PRD states it. ← PPLWKB-CAP-17
- E22-L01.2 (PRD `E22` line 1): This epic shall meet the part on a backup and an upgrade without root access as the PRD states it. ← PPLWKB-CAP-17
- E01-L12.2 (PRD `E01` line 12): This epic shall meet the part on the time to the first node on the administrator page as the PRD states it. ← PPLWKB-CAP-17
- WATCH-R01 (test design, gate `QG-003`): This epic shall meet the gate on the coverage of the release's lines and invariants as the test design states it. ← PPLWKB-CAP-17

## Done when

- An upgrade that fails leaves the old version running with its data.
- A restore on a clean machine opens an old run (gate `QG-010`).
- An upgrade from release Run keeps a live run, which ends with a complete log (gate `QG-010`).
- The scan, the keyboard walk and the signed screen-reader walks pass for every page this epic ships (INV-19; gate `QG-006`).
- Each of the PRD's 10 numbered lines under `E21`, the part of `E22` line 1 and the part of `E01` line 12 that came here have a passing check, and every line of release Watch has a test or a signed review (gate `QG-003`).

## Boundaries

- Non-goal: the signed offline archive and the check of its signature (`E06`); a database that a team brings (`E11`).
- Non-goal: a disk quota for each project, which the spine defers until two teams share an install.
- Non-goal: the removal of personal data from kept data and backups, which ruling 38 leaves to the operator with counsel.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-17
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E21: Upgrade, back up and restore
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E22: Bring the service up and sign in, line 1
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Capability map, the row E21, with the decisions that every epic keeps
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Structural seed and operations
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Gates before a release
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the state admin
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/pyforge-pipeline-workbench-handoff.md, section Watch: E02, E03, E20, E18, E21

## Notes

- Decision: 2026-12-25 — release Watch is cut into Stories at draft level; Story 182.1 revisits this epic before anything of it is built.
- Source conflict: PRD `E21` line 6 has the administrator page show page time and log delay, and compares it with a load test, while the spine (*How this design aims at the OKRs*) measures both in a browser in the load test and has the health page show the server's share of page time.
- Open question (product manager; before release Watch is revisited): what the page shows for replays that matched, which exist from `E07` on, in release Repeat.
- Open question (architect; before release Watch is revisited): how the page gets page time and log delay, and which kinds of place can be named for backups.
- Deferred by the spine, owner `E21`: a disk quota for each project, when two teams share an install.
- Not carried here: the identity provider of line 4, which arrives with `E05`; until then there is none to stop. The part of `E05` that adds it checks the line with it.
- Decision: 2026-12-25 — the parts of `E22` line 1 and of `E01` line 12 that release Run left are carried here, as `E22-L01.2` and `E01-L12.2`.
- Decision: 2026-12-25 — where a source is silent or two disagree, the entries follow the PRD, and a ruling where one speaks. This is the product owner's reading; whoever keeps the other document brings it into line, or says why not.
- Decision: 2026-12-25 — the sketches that the References name are redrawn when this epic is taken up (ruling 46). Until then the text of `EXPERIENCE.md` wins.
- Parked: OKR-12 — no Story of this epic takes its figure; Stories 185.7 and 185.8 count it.
- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
