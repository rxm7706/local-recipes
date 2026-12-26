---
type: epic
title: "Add a part that someone else wrote (pyforge-pipeline-workbench E32; PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-37)"
parent: initiative-pyforge-steward
covers: [PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-37]
okrs: [OKR-2]
invariants: [INV-19, INV-20, INV-25, INV-26, INV-30, INV-31]
sources: [docs/dreams/pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: []
refined: true
risk: high
---

# Add a part that someone else wrote (pyforge-pipeline-workbench E32; PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-37)

## Description

A developer outside the product writes a part as an installable package, tests it with the suite that the product's own parts pass, and an administrator installs it. It is the PRD's `E32`, split from `E17` by ruling 24.

## Outcome

A team adds a part that the product does not have, without changing the product's code.

## OKRs

The PRD's rows as written, without their links. Each band stays a proposal until its figure has been measured (ruling 35).

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-2** Outside teams | Teams outside the maintainers that ran their own project for 30 days and said so in public | 0 | 3 | 10 | 40 | Adopters file and issue tracker, six months after the product is first offered outside | E05, E06, E11, E12, E13, E14, E15, E24, E32, E33 |

## Invariants

The rules whose check this epic runs on something new. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-19 — Usable by keyboard and screen reader: This epic shall keep the rule as the PRD states it.
- INV-20 — Behind a flag: This epic shall keep the rule as the PRD states it.
- INV-25 — A plug-in admits what it weakens: This epic shall keep the rule as the PRD states it.
- INV-26 — No silent fallback: This epic shall keep the rule as the PRD states it.
- INV-30 — Every refusal explains itself: This epic shall keep the rule as the PRD states it.
- INV-31 — One look: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copies of the parent's `PPLWKB-CAP` lines and a line marked as this epic's own, binds the epic to what its brackets name in the PRD, the spine, the design, the test design or a ruling, as it is stated there. Those words govern, except where a Note of this epic decides a `Source conflict:`, or marks a part as parked or not carried here. The line here names the part, and states none of its figures or conditions.

A Story that covers a line owes all of what governs for that line or named part, whether or not its checks name each condition. Where several Stories cover the same line, they owe it together, and the one that comes last in the order of the store owes whatever the others' checks do not show. For conditions, the review of the last covering Story is the check.

- PPLWKB-CAP-37: WHERE an administrator has listed another party's package, the service shall load its part at one extension point. (E32)
- PPLWKB-CAP-10: WHEN the service refuses or ends something, the service shall name the reason and one next act. (INV-30)
- PPLWKB-CAP-11: The console shall let a person finish every step by keyboard or screen reader, in one look from the design's tokens. (INV-19, INV-31)
- E32-L01 (PRD `E32` line 1): This epic shall meet the line on which packages the service loads as the PRD states it. ← PPLWKB-CAP-37
- E32-L02 (PRD `E32` line 2): This epic shall meet the line on what the console says when a package is listed as the PRD states it. ← PPLWKB-CAP-37
- E32-L03 (PRD `E32` line 3): This epic shall meet the line on a part written for another version as the PRD states it. ← PPLWKB-CAP-37

## Done when

- A storage part that lives outside the product's code passes the suite, stands on the parts page with what it weakens, and leaves no sign when it is off.
- A package that is installed and not listed stays unloaded.
- Each of the PRD's 3 numbered lines under `E32` has a passing check.

## Boundaries

- Non-goal: a part that runs apart from the service: a listed part is trusted code inside it (`pyforge-pipeline-workbench:AD-71`).
- Non-goal: the product's own parts (`E15`, `E23`, `E24`, `E25`, `E27`).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-37
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E32: Add a part that someone else wrote, and section Scope and non-goals, the table of the later releases
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Capability map, the row E32, with `pyforge-pipeline-workbench:AD-7` and `pyforge-pipeline-workbench:AD-71` and the decisions that every epic keeps
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Optional Parts
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the state parts
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Not in Scope

## Notes

- Decision: 2026-12-25 — this epic is cut into Stories as drafts, because the operator asked for all releases to be planned now. Story 204.1 reads each of them again, and no Story of release Grow is built before it.
- Decision: 2026-12-25 — the PRD gives this epic a trigger of its own, *a team that wants a part the product does not have*. Story 204.1 reads whether it has happened.
- Waits on `E17` (release Repeat) because: the seams, their suites and the flags come from it. Two parts at one extension point, which the PRD asks to ship first, are the file and the JSONB backends.
- Waits on `E10` (release Ask) because: Story 194.8 builds the parts page that `E17` holds back (ruling 28; PRD `E17`, *Delivers*), on which Stories 208.2 to 208.4 stand, and which the PRD's *Needs* line of `E32` does not name. If another part has brought the page by then, the wait moves to that Story.
- Source conflict: PRD `E32` speaks of a part at an extension point, of which there are six, while `pyforge-pipeline-workbench:AD-71` gives an entry-point group to each protocol, and four of the points are protocols.
- Decision: 2026-12-25 — the entries cover the four protocols and leave the other two points to the open question. This is the product owner's reading; whoever keeps the other document brings it into line, or says why not.
- Open question: `pyforge-pipeline-workbench`, the architect, before release Grow is revisited: do what starts a run and what an agent can reach take a package from outside, and which package carries the suites to a developer outside?
- Open question: `pyforge-pipeline-workbench`, the product manager, before release Grow is revisited: how does a package come into the service's environment, which a release packs as one (`pyforge-pipeline-workbench:AD-54`), does it stay there through an upgrade (`pyforge-pipeline-workbench:AD-55`), and does the release's list of packages name it (`E06` line 7)?
- Open question: `pyforge-pipeline-workbench`, the architect, before release Grow is revisited: what holds back a part from outside that runs inside the store's process, the only writer of the store, and does INV-17 bind what such a part sends? Ruling 41 has the operator decide again on a taken-over part before the first offer outside.
- Open question: `pyforge-pipeline-workbench`, the test architect, before release Grow is revisited: which scenarios and which gates cover this epic? The test design of 2026-12-24 covers the first release alone (`test-design-qa.md`, *Not in Scope*), so no Story here names a scenario or a gate of it.
- Decision: 2026-12-25 — no Story of this epic records OKR-2, which the PRD reads from an adopters file and an issue tracker, six months after the product is first offered outside.
- Parked: OKR-2 — no Story of this epic takes its figure; the release's revisit decides where it is counted.
- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
