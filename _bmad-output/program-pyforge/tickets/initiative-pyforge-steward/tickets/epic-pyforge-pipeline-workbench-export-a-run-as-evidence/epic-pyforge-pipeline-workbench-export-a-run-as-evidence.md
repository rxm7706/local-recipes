---
type: epic
title: "Export a run as evidence (pyforge-pipeline-workbench E08; PPLWKB-CAP-4, PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-22)"
parent: initiative-pyforge-steward
covers: [PPLWKB-CAP-4, PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-22]
okrs: [OKR-6]
invariants: [INV-7, INV-12, INV-16, INV-19, INV-24, INV-27, INV-30, INV-31]
sources: [docs/dreams/pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: []
refined: true
risk: high
---

# Export a run as evidence (pyforge-pipeline-workbench E08; PPLWKB-CAP-4, PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-22)

## Description

A reviewer exports one signed file that says who asked, what ran, what it read and wrote, in which environment, and what changed since the run before, in formats that other tools read. An administrator sets how long records are kept and exports the audit events of a period. It is the PRD's `E08`, the first epic of release Prove.

## Outcome

A person who had no part in a run can check its receipt on a computer of their own.

## OKRs

The PRD's rows as written, without their links. Each band stays a proposal until its figure has been measured (ruling 35).

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-6** Reviewer's answers | Time for a reviewer who had no part in the run, with only the evidence bundle, to answer five questions: who asked, who approved, what code, what data, what changed | Not possible | 30 min | 15 min | 5 min | Watched sessions with 3 reviewers, before the release that ships the bundle and yearly | E08, E09, E29 |

## Invariants

The rules whose check first comes due here, or that this epic extends to a new act or way in. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-7 — Refuse by default: This epic shall keep the rule as the PRD states it.
- INV-12 — Masked secrets: This epic shall keep the rule as the PRD states it.
- INV-16 — Append-only audit: This epic shall keep the rule as the PRD states it.
- INV-19 — Usable by keyboard and screen reader: This epic shall keep the rule as the PRD states it.
- INV-24 — Observed or reported: This epic shall keep the rule as the PRD states it.
- INV-27 — Exports say where they came from: This epic shall keep the rule as the PRD states it.
- INV-30 — Every refusal explains itself: This epic shall keep the rule as the PRD states it.
- INV-31 — One look: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copies of the parent's `PPLWKB-CAP` lines and a line marked as this epic's own, binds the epic to what its brackets name in the PRD, the spine, the design, the test design or a ruling, as it is stated there. Those words govern, except where a Note of this epic decides a `Source conflict:`, or marks a part as parked or not carried here. The line here names the part, and states none of its figures or conditions.

A Story that covers a line owes all of what governs for that line or named part, whether or not its checks name each condition. Where several Stories cover the same line, they owe it together, and the one that comes last in the order of the store owes whatever the others' checks do not show. Story 192.11 counts the numbered PRD lines of release Prove against the tests and signed reviews at the end of that release. That count finds a line with nothing behind it, not a missed condition. For conditions, the review of the last covering Story is the check.

- PPLWKB-CAP-22: WHEN a reviewer exports a run, the service shall write one signed file that another machine can check. (E08, INV-27)
- PPLWKB-CAP-4: The service shall record each act as an audit event that no role changes or deletes before its retention ends. (E22, INV-16)
- PPLWKB-CAP-10: WHEN the service refuses or ends something, the service shall name the reason and one next act. (INV-30)
- PPLWKB-CAP-11: The console shall let a person finish every step by keyboard or screen reader, in one look from the design's tokens. (INV-19, INV-31)
- E08-L01 (PRD `E08` line 1): This epic shall meet the line on the parts of a bundle as the PRD states it. ← PPLWKB-CAP-22
- E08-L02 (PRD `E08` line 2): This epic shall meet the line on rows, files and the log in a bundle as the PRD states it. ← PPLWKB-CAP-22
- E08-L03 (PRD `E08` line 3): This epic shall meet the line on how long records and events are kept as the PRD states it. ← PPLWKB-CAP-4
- E08-L04 (PRD `E08` line 4): This epic shall meet the line on a shortened period as the PRD states it. ← PPLWKB-CAP-4
- E08-L05 (PRD `E08` line 5): This epic shall meet the line on a short period as the PRD states it. ← PPLWKB-CAP-4
- E08-L07 (PRD `E08` line 7): This epic shall meet the line on what a bundle says of approval as the PRD states it. ← PPLWKB-CAP-22
- E08-L08 (PRD `E08` line 8): This epic shall meet the line on the signature of a bundle as the PRD states it. ← PPLWKB-CAP-22
- E08-L09 (PRD `E08` line 9): This epic shall meet the line on the first page of a bundle as the PRD states it. ← PPLWKB-CAP-22
- E08-L11 (PRD `E08` line 11): This epic shall meet the line on the public half of the signing key as the PRD states it. ← PPLWKB-CAP-22
- E08-L12 (PRD `E08` line 12): This epic shall meet the line on a replaced signing key as the PRD states it. ← PPLWKB-CAP-22
- E08-R01 (PRD `E08`, *Delivers*): This epic shall meet the part on the export of audit events as the PRD states it. ← PPLWKB-CAP-4
- E08-M1 (OKR-6): This epic shall take the figure of OKR-6 as the PRD states it. ← PPLWKB-CAP-22

## Done when

- A check on another machine passes for an untouched bundle, and fails for one that somebody edited and gave fresh digests, or signed with another key.
- A bundle holds no dataset row, file or log that its exporter may not read (INV-7).
- No record or audit event goes before its date, and no role changes or deletes an event through the product or in the database (INV-16).
- The scan, the keyboard walk and the signed screen-reader walk pass for every page this epic ships (INV-19; gate `QG-006`).
- Each of the PRD's numbered lines under `E08`, the held and the moved one left out, has a passing check (gate `QG-003`).

## Boundaries

- Non-goal: the workbook and the decks (`E27`); a signature or content mark inside another program's file; an outside witness for the audit chain.
- Non-goal: the act of blanking a personal value in a record that lasts (ruling 38), which no epic carries.
- Non-goal: the approver's name in a bundle (`E09`).
- Needs: what `E05` and `E07` build, of release Repeat (PRD, `E08`).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, PPLWKB-CAP-4, PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-22
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E08: Export a run as evidence
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Capability map, the row E08, and `pyforge-pipeline-workbench:AD-45`, `pyforge-pipeline-workbench:AD-49`, `pyforge-pipeline-workbench:AD-50`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Exports, Lineage and Meaning, and Flow 3
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the state evidence
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/pyforge-pipeline-workbench-handoff.md, section Prove: E08, E06

## Notes

- Decision: 2026-12-25 — the operator asked for every release to be planned now, and to be checked and refined with each one ("All of it - I want to reach a point where the entire product and all releases and planning complete - we can always edit and enhance as we progress and check / refine with every release - e.g revisit at run ready"). These Stories are drafts: release Prove is revisited, in Story 191.1, before anything of it is built, and a Story may then be changed or dropped.
- Parked: PRD `E08` line 6 — the PRD holds it until a registered project logs to MLflow. It has no requirement line and no Story here.
- Not carried here: PRD `E08` line 10, which moved to `E07`, line 10.
- Not carried here: the approver's name, the second half of PRD `E08` line 7. It comes with `E09` (Epic 193).
- Source conflict: PRD `E08` line 1 puts the comparison into the bundle, and the sketch of the export page offers it as a choice (`the-rest-of-the-map.html`, state evidence).
- Decision: 2026-12-25 — in each conflict that these Notes name, the entries follow the PRD, and a ruling where one speaks. This is the product owner's reading; whoever keeps the other document brings it into line, or says why not.
- Open question: `pyforge-pipeline-workbench`, the product manager, before release Prove is revisited: which project role may export a run's bundle? PRD `E05` line 4 says that whoever may see a dataset may export it, and says nothing of a run.
- Open question: `pyforge-pipeline-workbench`, the product manager, before release Prove is revisited: which run is the run before, and are the changed rows of a comparison dataset rows that `E08` line 2 holds back?
- Open question: `pyforge-pipeline-workbench`, the product manager, with the architect, before release Prove is revisited: where is a bundle that was signed with a lost key named as doubtful, when the check of the PRD runs on another machine with common tools?
- Open question: `pyforge-pipeline-workbench`, the designer, before release Prove is revisited: on which page does a signed-in person read the signing key and its fingerprint? The design has no place for them.
- Open question: `pyforge-pipeline-workbench`, the architect, before release Prove is revisited: does an administrator replace the signing key by command or on a page?
- Open question: `pyforge-pipeline-workbench`, the product manager, before release Prove is revisited: what does retention take of a run record, and does a shortened period reach records that are already kept? `E08` line 4 speaks of events.
- Open question: `pyforge-pipeline-workbench`, the architect, before release Prove is revisited: `pyforge-pipeline-workbench:AD-45` removes events from the oldest end only, so an event under a shorter period stays until every older one has passed its date. Is that what `E08` line 4 means?
- Open question: `pyforge-pipeline-workbench`, the product manager, before release Prove is revisited: in which format do the audit events of a period leave, is the file signed, and what does it show of a project on which the administrator holds no grant (INV-7)?
- Open question: `pyforge-pipeline-workbench`, the operator, before release Prove is revisited: who are the three reviewers of OKR-6?
- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
