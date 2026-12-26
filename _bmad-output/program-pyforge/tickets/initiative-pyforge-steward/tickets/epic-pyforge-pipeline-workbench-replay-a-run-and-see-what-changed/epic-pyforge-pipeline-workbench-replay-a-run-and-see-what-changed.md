---
type: epic
title: "Replay a run and see what changed (pyforge-pipeline-workbench E07; PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-20)"
parent: initiative-pyforge-steward
covers: [PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-20]
okrs: [OKR-4, OKR-13]
invariants: [INV-1, INV-2, INV-3, INV-8, INV-13, INV-19, INV-24, INV-30, INV-31]
sources: [docs/dreams/pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: []
refined: true
risk: high
---

# Replay a run and see what changed (pyforge-pipeline-workbench E07; PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-20)

## Description

A person starts a finished run again with the same ingredients, where they are still kept, and sees whether the result matches. The same comparison works for any two runs. It is how a replay is judged, so the two are one epic. It is the PRD's `E07`. It belongs to release Repeat, and its Stories are drafts, revisited before anything of the release is built (187.1).

## Outcome

A person can repeat a run from the same ingredients and see what differs.

## OKRs

The PRD's rows as written, without their links. Each band stays a proposal until its figure has been measured (ruling 35).

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-4** Matching replays | Share of replays whose output digests equal the original's, over a reference set: deterministic pipelines that `E07` chooses | Not measured | 95% | 99% | 100% | Nightly reference set; the administrator page counts real replays | E04, E07 |
| **OKR-13** Design tasks passed | Of the design's 8 tasks, those that 8 of 10 people pass with no help | None tested | 5 | 7 | 8 | The same watched sessions as OKR-3; a task counts once its epic has shipped, and the task of turning a part on counts once the parts page has (ruling 28) | E02, E03, E07, E16, E17, E19 |

## Invariants

The rules whose check comes due here, for what this epic builds. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-1 — No project code in the web process: This epic shall keep the rule as the PRD states it.
- INV-2 — Fixed before start: This epic shall keep the rule as the PRD states it.
- INV-3 — Honest data: This epic shall keep the rule as the PRD states it.
- INV-8 — One set of rules: This epic shall keep the rule as the PRD states it.
- INV-19 — Usable by keyboard and screen reader: This epic shall keep the rule as the PRD states it.
- INV-24 — Observed or reported: This epic shall keep the rule as the PRD states it.
- INV-30 — Every refusal explains itself: This epic shall keep the rule as the PRD states it.
- INV-31 — One look: This epic shall keep the rule as the PRD states it.
- INV-13 — One row for each version: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copies of the parent's `PPLWKB-CAP` lines and a line marked as this epic's own, binds the epic to what its brackets name in the PRD, the spine, the design, the test design or a ruling, as it is stated there. Those words govern, except where a Note of this epic decides a `Source conflict:`, or marks a part as parked or not carried here. The line here names the part, and states none of its figures or conditions.

A Story that covers a line owes all of what governs for that line or named part, whether or not its checks name each condition. Where several Stories cover the same line, they owe it together, and the one that comes last in the order of the store owes whatever the others' checks do not show. Story 190.7 counts the numbered PRD lines of release Repeat against the tests and signed reviews at the end of that release. That count finds a line with nothing behind it, not a missed condition. For conditions, the review of the last covering Story is the check.

- PPLWKB-CAP-20: WHEN a person replays a finished run, the service shall start it from the same ingredients and compare every output. (E07)
- PPLWKB-CAP-10: WHEN the service refuses or ends something, the service shall name the reason and one next act. (INV-30)
- PPLWKB-CAP-11: The console shall let a person finish every step by keyboard or screen reader, in one look from the design's tokens. (INV-19, INV-31)
- E07-L01 (PRD `E07` line 1): This epic shall meet the line on the ingredients of a replay as the PRD states it. ← PPLWKB-CAP-20
- E07-L02 (PRD `E07` line 2): This epic shall meet the line on a replay refused for a cause as the PRD states it. ← PPLWKB-CAP-20
- E07-L03 (PRD `E07` line 3): This epic shall meet the line on an unpinned input before a replay as the PRD states it. ← PPLWKB-CAP-20
- E07-L04 (PRD `E07` line 4): This epic shall meet the line on how the comparison reports each output as the PRD states it. ← PPLWKB-CAP-20
- E07-L05 (PRD `E07` line 5): This epic shall meet the line on the versions of a replay as the PRD states it. ← PPLWKB-CAP-20
- E07-L06 (PRD `E07` line 6): This epic shall meet the line on targets outside the store as the PRD states it. ← PPLWKB-CAP-20
- E07-L07 (PRD `E07` line 7): This epic shall meet the line on the fingerprint of an unpinned input in the comparison as the PRD states it. ← PPLWKB-CAP-20
- E07-L08 (PRD `E07` line 8): This epic shall meet the line on an environment removed and built again as the PRD states it. ← PPLWKB-CAP-20
- E07-L09 (PRD `E07` line 9): This epic shall meet the line on the sentence beside every replay as the PRD states it. ← PPLWKB-CAP-20
- E07-L10 (PRD `E07` line 10): This epic shall meet the line on the fingerprint of a file read outside the store as the PRD states it. ← PPLWKB-CAP-20
- E05-L11.3 (PRD `E05` line 11): This epic shall meet the part on a replay as the PRD states it. ← PPLWKB-CAP-20
- E07-M1 (OKR-4): This epic shall take the figure of OKR-4 as the PRD states it. ← PPLWKB-CAP-20
- E07-M2 (OKR-13; EXPERIENCE.md, Testing with Outside People): This epic shall take the figure of OKR-13 for the replay tasks as the PRD and the design state it. ← PPLWKB-CAP-20

## Done when

- A replay of a deterministic pipeline reports every output as equal, although newer versions of its inputs exist, and a second run with one changed parameter names that parameter and the outputs that differ.
- A replay whose input was pruned, or whose commit may no longer run, is refused and names the cause (INV-30).
- The share of matching replays of the reference set is on record against the bands of OKR-4, with a cause for each miss.
- Each of the PRD's 10 numbered lines under `E07` has a passing check (gate `QG-003`).

## Boundaries

- Non-goal: the views of reporting tools (`E13`); the evidence bundle (`E08`); approval of a replay (`E09`).
- Non-goal: a promise that the result repeats: a replay repeats the ingredients.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-20
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E07: Replay a run and see what changed
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Capability map, the row E07
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, sections State Patterns, Read a finished run as a receipt and Lay two runs side by side
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/mockups/compare.html
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/pyforge-pipeline-workbench-handoff.md, section Repeat: E04, E05, E07, E17

## Notes

- Decision: 2026-12-25 — this epic is cut into draft Stories with the rest of release Repeat (ruling 69). Nothing of it is built before 187.1 and, the PRD's Releases table asking it, before the store trial has been read (187.4).
- Waits on release Watch for parameters from a form (`E03`), the timer's part of a blocked commit (`E18`) and the administrator page that shows the count of replays (`E21`).
- Not carried here: the part of line 5 on the views of reporting tools, which comes with `E13`.
- Source conflict: the PRD lets a person start a finished run again, and the design offers Replay only for a run that succeeded, and says that a reported run has no exact replay.
- Open question: `pyforge-pipeline-workbench`, the product manager, before release Repeat is revisited: which finished runs may be replayed, and may a run that a hook reported be replayed at all?
- Open question: `pyforge-pipeline-workbench`, this epic's owner, before release Repeat is revisited: what is the fingerprint of a file read outside the store (spine, *Explicitly deferred decisions*), and which pipelines make the reference set of OKR-4?
- Open question: `pyforge-pipeline-workbench`, the architect, before release Repeat is revisited: how does a replay asked through the API meet the ask of line 6, and where does an owner name the key columns that the comparison of rows uses (`pyforge-pipeline-workbench:AD-63`)?
- Open question: `pyforge-pipeline-workbench`, the product manager, before release Repeat is revisited: may runs of two different projects be compared?
- Parked: OKR-3 — no Story of this epic takes its figure; the release's revisit decides where it is counted.
- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
