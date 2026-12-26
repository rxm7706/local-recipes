---
type: epic
title: "See and switch the parts (pyforge-pipeline-workbench E17; PPLWKB-CAP-10, PPLWKB-CAP-21)"
parent: initiative-pyforge-steward
covers: [PPLWKB-CAP-10, PPLWKB-CAP-21]
okrs: [OKR-13]
invariants: [INV-20, INV-25, INV-26, INV-30, INV-31]
sources: [docs/dreams/pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: []
refined: true
risk: medium
---

# See and switch the parts (pyforge-pipeline-workbench E17; PPLWKB-CAP-10, PPLWKB-CAP-21)

## Description

Each of the six extension points is one clear seam in the code. Four are interfaces with a test suite each, and two are acts that the core already has. Each part behind one has a flag, and an administrator lists the parts and turns one on or off on the command line. The console page that does the same is held until the first part that a team chooses (ruling 28). It is the PRD's `E17`. It belongs to release Repeat, and its Stories are drafts, revisited before anything of the release is built (187.1).

## Outcome

An administrator can switch a part off by command, and the product stays whole without it.

## OKRs

The PRD's rows as written, without their links. Each band stays a proposal until its figure has been measured (ruling 35).

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-13** Design tasks passed | Of the design's 8 tasks, those that 8 of 10 people pass with no help | None tested | 5 | 7 | 8 | The same watched sessions as OKR-3; a task counts once its epic has shipped, and the task of turning a part on counts once the parts page has (ruling 28) | E02, E03, E07, E16, E17, E19 |

## Invariants

The rules whose check comes due here, for what this epic builds. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-20 — Behind a flag: This epic shall keep the rule as the PRD states it.
- INV-25 — A plug-in admits what it weakens: This epic shall keep the rule as the PRD states it.
- INV-26 — No silent fallback: This epic shall keep the rule as the PRD states it.
- INV-30 — Every refusal explains itself: This epic shall keep the rule as the PRD states it.
- INV-31 — One look: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copies of the parent's `PPLWKB-CAP` lines and a line marked as this epic's own, binds the epic to what its brackets name in the PRD, the spine, the design, the test design or a ruling, as it is stated there. Those words govern, except where a Note of this epic decides a `Source conflict:`, or marks a part as parked or not carried here. The line here names the part, and states none of its figures or conditions.

A Story that covers a line owes all of what governs for that line or named part, whether or not its checks name each condition. Where several Stories cover the same line, they owe it together, and the one that comes last in the order of the store owes whatever the others' checks do not show. Story 190.7 counts the numbered PRD lines of release Repeat against the tests and signed reviews at the end of that release. That count finds a line with nothing behind it, not a missed condition. For conditions, the review of the last covering Story is the check.

- PPLWKB-CAP-21: WHILE a part's flag is off, the service shall refuse its acts and keep every permission, approval and audit check. (E17, INV-20)
- PPLWKB-CAP-10: WHEN the service refuses or ends something, the service shall name the reason and one next act. (INV-30)
- E17-L01 (PRD `E17` line 1): This epic shall meet the line on parts reached only through their extension point as the PRD states it. ← PPLWKB-CAP-21
- E17-L03 (PRD `E17` line 3): This epic shall meet the line on what the console shows of a part that is off as the PRD states it. ← PPLWKB-CAP-21
- E17-L04 (PRD `E17` line 4): This epic shall meet the line on one test suite for each extension point as the PRD states it. ← PPLWKB-CAP-21
- E17-L05 (PRD `E17` line 5): This epic shall meet the line on the record of a changed flag as the PRD states it. ← PPLWKB-CAP-21
- REPEAT-R06 (test design, gate `QG-011`): This epic shall meet the part on page time and log delay as the test design states it. ← PPLWKB-CAP-21
- REPEAT-R07 (test design, gate `QG-003`): This epic shall meet the gate on the coverage of the release's lines and invariants as the test design states it. ← PPLWKB-CAP-21

## Done when

- With each flag off in turn, the acts of that part are refused, the rest of the product passes its tests, and the console shows no sign of the part.
- A part that is off or does not answer stops the act that needs it, and nothing takes its place (INV-26).
- Every numbered line of release Repeat has a passing test or a signed review, and page time and log delay are on record at the estate's own load (gates `QG-003`, `QG-011`).
- Each of the PRD's 4 numbered lines under `E17` that is not held has a passing check (gate `QG-003`).

## Boundaries

- Non-goal: the page that lists and switches the parts, and line 2, held with it (ruling 28); parts that others write (`E32`); Dagster, Airflow, Vizro, DuckLake and the agent door, which are later releases.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, PPLWKB-CAP-10, PPLWKB-CAP-21
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E17: See and switch the parts
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Shared nouns and seams, Extension points
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Capability map, the row E17, and section Design paradigm and boundaries, Extension points
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Optional Parts
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/pyforge-pipeline-workbench-handoff.md, section Repeat: E04, E05, E07, E17

## Notes

- Decision: 2026-12-25 — this epic is cut into draft Stories with the rest of release Repeat (ruling 69). Nothing of it is built before 187.1 and, the PRD's Releases table asking it, before the store trial has been read (187.4).
- Parked: OKR-13 — the PRD moves it with this epic only once the parts page ships, and that page is held (ruling 28).
- Not carried here: line 2, held with the parts page (ruling 28).
- Waits on release Watch for the timer (`E18`), which the PRD says this epic needs, and for the viewer of `E02`.
- Source conflict: PRD `E17` asks four interfaces with a test suite each in release Repeat, and the spine's contract index gives the exporter interface to `E08`, in release Prove.
- Source conflict: the spine's capability map governs this epic by `pyforge-pipeline-workbench:AD-65` too, the health of the service, and no numbered line of the PRD's `E17` asks for it. No Story here builds it.
- Decision: 2026-12-25 — the gates of release Repeat on coverage and load stand in this epic, its last, as release Run's count of lines stood in its last epic. Story 190.7 counts the numbered PRD lines of release Repeat at its end.
- Open question: `pyforge-pipeline-workbench`, the architect, before release Repeat is revisited: does this epic write the exporter interface, or `E08`?
- Open question: `pyforge-pipeline-workbench`, the product manager, before release Repeat is revisited: what happens to a run that is going on when a part that it uses is turned off?
- Open question: `pyforge-pipeline-workbench`, steward and the operator, before release Repeat is revisited: who runs the second machine of the load test (spine, open questions)?
- Parked: OKR-3 — no Story of this epic takes its figure; the release's revisit decides where it is counted.
- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
