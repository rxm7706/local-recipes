---
type: epic
title: "Bring the service up and sign in (pyforge-pipeline-workbench E22; PPLWKB-CAP-2, PPLWKB-CAP-3, PPLWKB-CAP-4, PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-12)"
parent: initiative-pyforge-steward
covers: [PPLWKB-CAP-2, PPLWKB-CAP-3, PPLWKB-CAP-4, PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-12]
okrs: [OKR-1]
invariants: [INV-7, INV-8, INV-11, INV-16, INV-18, INV-19, INV-20, INV-21, INV-22, INV-23, INV-30, INV-31]
sources: [docs/dreams/pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: []
refined: true
risk: high
---

# Bring the service up and sign in (pyforge-pipeline-workbench E22; PPLWKB-CAP-2, PPLWKB-CAP-3, PPLWKB-CAP-4, PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-12)

## Description

An engineer runs one command on one Linux machine, signs in as the first administrator, and registers a project by its repository address and directory. Until `E05` that is the only account (ruling 29). It is the PRD's `E22`, in release Run, small on purpose: it gives every later epic a place to stand, and with it the registry of operations, the permission check, the audit record and the first pages.

## Outcome

A team has the service running on its own machine, closed to everyone but the one account that the installer made, in one command.

## OKRs

The PRD's rows as written, without their links. Each band stays a proposal until its figure has been measured (ruling 35).

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-1** Time to first run | Minutes from the install command to a finished sample run on a clean reference machine, downloads included | No shared install exists | 60 | 30 | 10 | Timed script on a clean machine, each release | E01, E06, E11, E22 |

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-7 — Refuse by default: This epic shall keep the rule as the PRD states it.
- INV-8 — One set of rules: This epic shall keep the rule as the PRD states it.
- INV-11 — No shared defaults: This epic shall keep the rule as the PRD states it.
- INV-16 — Append-only audit: This epic shall keep the rule as the PRD states it.
- INV-18 — Everything is open: This epic shall keep the rule as the PRD states it.
- INV-19 — Usable by keyboard and screen reader: This epic shall keep the rule as the PRD states it.
- INV-20 — Behind a flag: This epic shall keep the rule as the PRD states it.
- INV-21 — A clean name: This epic shall keep the rule as the PRD states it.
- INV-22 — The API can do what the console can: This epic shall keep the rule as the PRD states it.
- INV-23 — Nothing of the concept: This epic shall keep the rule as the PRD states it.
- INV-30 — Every refusal explains itself: This epic shall keep the rule as the PRD states it.
- INV-31 — One look: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copies of the parent's `PPLWKB-CAP` lines and a line marked as this epic's own, binds the epic to what its brackets name in the PRD, the spine, the design, the test design or a ruling, as it is stated there. Those words govern, except where a Note of this epic decides a `Source conflict:`, or marks a part as parked or not carried here. The line here names the part, and states none of its figures or conditions.

A Story that covers a line owes all of what governs for that line or named part, whether or not its checks name each condition. Where several Stories cover the same line, they owe it together, and the one that comes last in the order of the store owes whatever the others' checks do not show. Story 178.11 counts the numbered PRD lines of release Run against the tests and signed reviews at the end of that release. That count finds a line with nothing behind it, not a missed condition. For conditions, the review of the last covering Story is the check.

- PPLWKB-CAP-2: WHEN an engineer runs one command on a prepared machine, the installer shall bring up a service its first administrator signs in to. (E22)
- PPLWKB-CAP-3: IF a caller holds no grant on a project, THEN the service shall refuse every act by every way in. (E22, INV-7, INV-8)
- PPLWKB-CAP-4: The service shall record each act as an audit event that no role changes or deletes before its retention ends. (E22, INV-16)
- PPLWKB-CAP-10: WHEN the service refuses or ends something, the service shall name the reason and one next act. (INV-30)
- PPLWKB-CAP-11: The console shall let a person finish every step by keyboard or screen reader, in one look from the design's tokens. (INV-19, INV-31)
- PPLWKB-CAP-12: The product shall ship every feature in one open-source edition under Apache-2.0. (INV-18)
- E22-L02 (PRD `E22` line 2): This epic shall meet the line on an install without root as the PRD states it. ← PPLWKB-CAP-2
- E22-L03 (PRD `E22` line 3): This epic shall meet the line on a missing prerequisite as the PRD states it. ← PPLWKB-CAP-2
- E22-L04 (PRD `E22` line 4): This epic shall meet the line on the secrets of an install as the PRD states it. ← PPLWKB-CAP-2
- E22-L05 (PRD `E22` line 5): This epic shall meet the line on the first administrator's account as the PRD states it. ← PPLWKB-CAP-2
- E22-L06 (PRD `E22` line 6): This epic shall meet the line on any other account as the PRD states it. ← PPLWKB-CAP-2
- E22-L07 (PRD `E22` line 7): This epic shall meet the line on an administrator and somebody else's project as the PRD states it. ← PPLWKB-CAP-3
- E22-L08 (PRD `E22` line 8): This epic shall meet the line on the address on which the service answers as the PRD states it. ← PPLWKB-CAP-2
- E22-L09 (PRD `E22` line 9): This epic shall meet the line on the audit events of sign-in and registration as the PRD states it. ← PPLWKB-CAP-4
- E22-L10 (PRD `E22` line 10): This epic shall meet the line on failed sign-ins and failed tokens as the PRD states it. ← PPLWKB-CAP-2
- E22-L11 (PRD `E22` line 11): This epic shall meet the line on times and time zones as the PRD states it. ← PPLWKB-CAP-2
- E22-L12 (PRD `E22` line 12): This epic shall meet the line on who registers a project as the PRD states it. ← PPLWKB-CAP-3
- E22-L13 (PRD `E22` line 13): This epic shall meet the line on a lost second factor as the PRD states it. ← PPLWKB-CAP-2
- E22-L14 (PRD `E22` line 14): This epic shall meet the line on a person's own API tokens as the PRD states it. ← PPLWKB-CAP-3
- E22-M1 (this epic's own, the first part of OKR-1): At each release, a timed script shall record minutes from install command to the signed-in project list on a clean reference machine, downloads included. ← PPLWKB-CAP-2

## Done when

- A machine that holds only the prerequisites reaches a signed-in, empty list of projects, and shows the same page after a restart; the time taken is on record against the bands of OKR-1.
- Every operation is refused, through every way in, to an anonymous caller and to anyone without a grant (INV-7, INV-8).
- No role changes or deletes an audit event, through the product or in the database (INV-16).
- The scan and the keyboard walk pass for every page this epic ships; the screen-reader walks are waived for release Run and are due at release Watch (ruling 109) (INV-19; gate `QG-006`).
- Each of the PRD's 14 numbered lines under `E22` has a passing check (gate `QG-003`).

## Boundaries

- Non-goal: invitations and further local accounts, held until a team without an identity provider asks (ruling 29); sign-in through an identity provider, project roles and the granted right to register (`E05`); upgrade, backup and restore (`E21`); the signed offline archive (`E06`); private repositories and secrets (`E20`).
- Non-goal: reading a project's pipelines. This epic registers a project before the service has fetched it; Epic 176 fetches, reads and runs it.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, PPLWKB-CAP-2, PPLWKB-CAP-3, PPLWKB-CAP-4, PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-12
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E22: Bring the service up and sign in
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Capability map, the row E22, with the decisions that every epic keeps
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Information Architecture, and Flow 2
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the sketches of sign-in, the first run and registering a project
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/pyforge-pipeline-workbench-handoff.md, section Run: E22

## Notes

- Decision: 2026-12-25 — this epic no longer waits on Epic 174 as a whole (ruling 30). Lines 4 to 6 and 8 to 12 of `E22` are what `E16` needs (the spine, *What must be proved first*), so they are built beside the thin path. Line 1, the root step, is part of the thin path. Lines 2, 3, 7, 13 and 14 wait until both trials are read, and each Story that holds one names Epic 174 in its `after`. The command of the thin path signs in too, so whichever of Epics 174 and 175 is sliced first owns the sign-in.
- Decision: 2026-12-25, later the same day — this epic is cut into Stories before the trials are read (ruling 55). What the line above says of waiting holds for building: lines 2, 3, 7, 13 and 14 of `E22` are not built before then, and a trial's result may rewrite a Story that holds one. Epic 174 stands first in the build order, so it owns the sign-in's first form. The first operation that has a flag comes with this epic, and with it the product's own fixture, which tests each capability with its flag on and off (ruling 54; test design, improvement 6). After the install, root is used for the four things that line 1 lists (ruling 52).
- Decision: 2026-12-25 — the sketches that the References name are redrawn when this epic is taken up (ruling 46). Until then the text of `EXPERIENCE.md` wins, and the design's `ux-system-pyforge-pipeline-workbench.md` lists what differs under *Sketches that are behind*.
- The trademark search for the product's name is due before release Run publishes anything (rulings 70 and 111). It holds Story 178.16 alone, which publishes, and no Story of this epic. The name is chosen (rulings 65 to 68).
- Source conflict: PRD `E22` line 2 puts the word on a trial install on each page and each run record, and `pyforge-pipeline-workbench:AD-54` and the test design (`P1-006`) put it on a health page too, which no line of release Run asks for.
- Decision: 2026-12-25 — in each conflict that these Notes name, the entries follow the PRD, and a ruling where one speaks. This is the product owner's reading; whoever keeps the other document brings it into line, or says why not.
- Decision: 2026-12-25, later the same day — this epic is cut into Stories. Stories 175.1 to 175.8 are what `E16` needs, in the product owner's reading, and are built beside the thin path; 175.9 to 175.15 wait for Story 174.30. Line 1 of `E22` stands in Epic 174 as `E22-L01`. The pages of 175.3, 175.4, 175.6 and 175.7 come before the operator's second look, because the first real page of `E16` cannot be reached without them; those of 175.10 and 175.13 come after it (ruling 47). `E22-M1` ends its clock at the signed-in list of projects, and Epic 176 at a finished sample run. The risk stays high, as that of its Stories.
- Not carried here: 2026-12-25 — parts of the sources that this epic's lines name come later and are not built here: the sign-in through the provider of line 6 of `E22`, the invitations of line 9, and the widening of line 12.
- Decision: 2026-12-25, after the operator's list for release Run — rulings 82, 85 to 90, 100 and 102 answer the questions that held the Stories of this epic. Two are left. The walks of 175.15 wait for the Windows machine and the Mac (ruling 80). The pages of 175.10, 175.12 and 175.13 wait for the operator's second look at Story 177.5 (rulings 47 and 91), and keep it as their question: Epic 177 comes later in the build order and waits on this epic, so an `after` on 177.5 would be a conflict of order.
- Decision: 2026-12-25, after ruling 109 — the screen-reader walks of 175.15 are waived for release Run, so that question has gone. One is left: the pages of 175.10, 175.12 and 175.13 wait for the operator's second look at Story 177.5.
- Decision: 2026-12-26 — a Story that needs a person carries `hitl` and says in its Unknown line whom and what it waits for, as the ticket rules of `docs/how-to/plan-and-build-a-pyforge-product.md` ask. The ticket tool shows an approved Story with such a line as blocked until the line is cleared, which happens when its turn has come and the person has answered: through `bmad-agent-po`, with a line on this epic's memlog. Clearing it changes neither the description nor the Verify that the operator approved.
- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
