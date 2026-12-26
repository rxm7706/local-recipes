---
type: epic
title: "Walk from a figure back to its sources (pyforge-pipeline-workbench E29; PPLWKB-CAP-28, PPLWKB-CAP-10, PPLWKB-CAP-11)"
parent: initiative-pyforge-steward
covers: [PPLWKB-CAP-28, PPLWKB-CAP-10, PPLWKB-CAP-11]
okrs: [OKR-6, OKR-14]
invariants: [INV-7, INV-12, INV-15, INV-17, INV-19, INV-20, INV-22, INV-24, INV-26, INV-30, INV-31]
sources: [docs/dreams/pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: []
refined: true
risk: high
---

# Walk from a figure back to its sources (pyforge-pipeline-workbench E29; PPLWKB-CAP-28, PPLWKB-CAP-10, PPLWKB-CAP-11)

## Description

From a dataset version a person walks back to the first inputs and forward to what used it, across projects. The path is read from the ledger alone, shows only that a step exists where the reader may not see it, and ends with a mark where the service cannot see further. The same path goes to a metadata catalogue as OpenLineage events. It is the PRD's `E29`, on ruling 16, in release Show. These Stories are drafts, and the release is revisited before any of them is built.

## Outcome

A person who holds one figure reaches what it was made from, and a team that has a catalogue finds the same path there, with a list of what the catalogue left out.

## OKRs

The PRD's rows as written, without their links. Each band stays a proposal until its figure has been measured (ruling 35).

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-6** Reviewer's answers | Time for a reviewer who had no part in the run, with only the evidence bundle, to answer five questions: who asked, who approved, what code, what data, what changed | Not possible | 30 min | 15 min | 5 min | Watched sessions with 3 reviewers, before the release that ships the bundle and yearly | E08, E09, E29 |
| **OKR-14** From a figure to its run | Time a person needs to get from a figure on a page, dashboard, slide or sheet to the run that made it | Not possible from the reference project's dashboard | 5 min | 3 min | 1 min | Watched sessions with five figures, before each release that adds a way out | E13, E19, E25, E27, E29 |

## Requirements

Each line below, but the copies of the parent's `PPLWKB-CAP` lines and a line marked as this epic's own, binds the epic to what its brackets name in the PRD, the spine, the design, the test design or a ruling, as it is stated there. Those words govern, except where a Note of this epic decides a `Source conflict:`, or marks a part as parked or not carried here. The line here names the part, and states none of its figures or conditions.

A Story that covers a line owes all of what governs for that line or named part, whether or not its checks name each condition. Where several Stories cover the same line, they owe it together, and the one that comes last in the order of the store owes whatever the others' checks do not show. For conditions, the review of the last covering Story is the check.

- PPLWKB-CAP-28: WHEN a person starts from a dataset version, the console shall show the path back to its first inputs. (E29)
- PPLWKB-CAP-10: WHEN the service refuses or ends something, the service shall name the reason and one next act. (INV-30)
- PPLWKB-CAP-11: The console shall let a person finish every step by keyboard or screen reader, in one look from the design's tokens. (INV-19, INV-31)
- E29-L01 (PRD `E29` line 1): This epic shall meet the line on where the path is drawn from as the PRD states it. ← PPLWKB-CAP-28
- E29-L02 (PRD `E29` line 2): This epic shall meet the line on a step in a project that the reader may not see as the PRD states it. ← PPLWKB-CAP-28
- E29-L03 (PRD `E29` line 3): This epic shall meet the line on the end of a path as the PRD states it. ← PPLWKB-CAP-28
- E29-L04 (PRD `E29` line 4): This epic shall meet the line on the names of datasets and runs in the events as the PRD states it. ← PPLWKB-CAP-28
- E29-M1 (OKR-6): This epic shall take the figure of OKR-6 as the PRD states it. ← PPLWKB-CAP-28
- E29-M2 (OKR-14): This epic shall take the figure of OKR-14 as the PRD states it. ← PPLWKB-CAP-28

## Invariants

The rules whose check comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-7 — Refuse by default: This epic shall keep the rule as the PRD states it.
- INV-12 — Masked secrets: This epic shall keep the rule as the PRD states it.
- INV-15 — The record outlives the data: This epic shall keep the rule as the PRD states it.
- INV-17 — No silent calls: This epic shall keep the rule as the PRD states it.
- INV-19 — Usable by keyboard and screen reader: This epic shall keep the rule as the PRD states it.
- INV-20 — Behind a flag: This epic shall keep the rule as the PRD states it.
- INV-22 — The API can do what the console can: This epic shall keep the rule as the PRD states it.
- INV-24 — Observed or reported: This epic shall keep the rule as the PRD states it.
- INV-26 — No silent fallback: This epic shall keep the rule as the PRD states it.
- INV-30 — Every refusal explains itself: This epic shall keep the rule as the PRD states it.
- INV-31 — One look: This epic shall keep the rule as the PRD states it.

## Done when

- From one version of the reference project a person reaches its source (PRD `E29`, *Done when*).
- In one named catalogue the same run stands with the same inputs and outputs under names that match, beside a published list of the fields that this catalogue dropped.
- Each of the PRD's 4 numbered lines under `E29` has a passing check or a signed review.

## Boundaries

- Non-goal: descriptions, terms and classifications sent to a catalogue (`E30`, release Grow); reading a catalogue back into the product; a second store of a graph (`pyforge-pipeline-workbench:AD-37`).
- Non-goal: the OpenLineage events of the evidence bundle, which `E08` makes; this epic uses the same function.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, PPLWKB-CAP-28, PPLWKB-CAP-10, PPLWKB-CAP-11
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E29: Walk from a figure back to its sources
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Capability map, the row E29, with `pyforge-pipeline-workbench:AD-37` and `pyforge-pipeline-workbench:AD-69`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Exports, Lineage and Meaning
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the state lineage
- catalog — docs/reference/library-llms-full.md

## Notes

- Decision: 2026-12-25 — this epic is cut into draft Stories. Story 195.1 revisits the release before anything of it is built.
- Needs (PRD): `E04`, for versions and columns, of release Repeat, and `E16`, for reported runs, of release Run. The events come from the function of `E08` (release Prove). The wait on the release before stands on Story 195.1.
- A designer draws, before release Show is revisited: where the way to the path stands on a dataset version and on a receipt; the path as graph and as list redrawn (the one sketch is from the design's first version); a step that is not the reader's; each kind of end mark; a long path; the narrow width; and, for an administrator, how the sender to a catalogue is seen to work or to fail. No screen is decided here.
- The research that the PRD links says that catalogues keep only some of the standard fields; the build reads the versions of the catalogue and of `openlineage-python` again.
- Open question: `pyforge-pipeline-workbench`, the product manager, with the operator, before release Show is revisited: which metadata catalogue is the one that is named, in which the same run must stand?
- Open question: `pyforge-pipeline-workbench`, the architect, before release Show is revisited: where are a catalogue's address and token kept, and who sets them? A secret of `E20` belongs to a project, and this belongs to the install.
- Open question: `pyforge-pipeline-workbench`, the operator, with the product manager, before release Show is revisited: whose runs are sent to a catalogue? No grant of the product governs who reads them there, and events name projects, datasets and runs. May the event of a run that is sent name an input of a project whose runs are not sent, which the console would hide from a reader without a grant (PRD `E29` line 2)?
- Open question: `pyforge-pipeline-workbench`, the architect, before release Show is revisited: are the runs that only reported themselves sent too, and how does an event show that a fact was reported (INV-24)?
- Open question: `pyforge-pipeline-workbench`, the product manager, before release Show is revisited: does a path go on past a step that the reader may not see, to a step in a project that the reader may see?
- Open question: `pyforge-pipeline-workbench`, the product manager, before release Show is revisited: where is the list of the fields that a catalogue dropped published: in the guides of a release, on the public site, or on a page of the console?
- Open question: `pyforge-pipeline-workbench`, the designer, before release Show is revisited: what do the path, its marks and the sender to a catalogue look like, as the designer's list in these Notes names them?
- Open question: `pyforge-pipeline-workbench`, the product manager, before release Show is revisited: the PRD puts `E29` under OKR-6, whose measure gives the reviewer only the evidence bundle, and the bundle holds no path of this epic. Is the measure meant so, or is the path timed apart?
- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
