---
type: epic
title: "Open a dashboard as a signed-in person (pyforge-pipeline-workbench E25; PPLWKB-CAP-29, PPLWKB-CAP-10, PPLWKB-CAP-11)"
parent: initiative-pyforge-steward
covers: [PPLWKB-CAP-29, PPLWKB-CAP-10, PPLWKB-CAP-11]
okrs: [OKR-14]
invariants: [INV-4, INV-7, INV-14, INV-15, INV-17, INV-19, INV-20, INV-25, INV-26, INV-30, INV-31]
sources: [docs/dreams/pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: []
refined: true
risk: high
---

# Open a dashboard as a signed-in person (pyforge-pipeline-workbench E25; PPLWKB-CAP-29, PPLWKB-CAP-10, PPLWKB-CAP-11)

## Description

A person opens a project's Vizro dashboard from a run or a dataset version, already signed in, reads which versions it shows and follows a link back. The dashboard runs in a container of its own, at an address that shares nothing with the console, and the core never depends on Vizro. It is the PRD's `E25`, on ruling 15, in release Show. These Stories are drafts, and the release is revisited before any of them is built.

## Outcome

The people who may see a project read its dashboard without a second sign-in, nobody else reaches it, and every page of it says what it was made from.

## OKRs

The PRD's rows as written, without their links. Each band stays a proposal until its figure has been measured (ruling 35).

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-14** From a figure to its run | Time a person needs to get from a figure on a page, dashboard, slide or sheet to the run that made it | Not possible from the reference project's dashboard | 5 min | 3 min | 1 min | Watched sessions with five figures, before each release that adds a way out | E13, E19, E25, E27, E29 |

## Requirements

Each line below, but the copies of the parent's `PPLWKB-CAP` lines and a line marked as this epic's own, binds the epic to what its brackets name in the PRD, the spine, the design, the test design or a ruling, as it is stated there. Those words govern, except where a Note of this epic decides a `Source conflict:`, or marks a part as parked or not carried here. The line here names the part, and states none of its figures or conditions.

A Story that covers a line owes all of what governs for that line or named part, whether or not its checks name each condition. Where several Stories cover the same line, they owe it together, and the one that comes last in the order of the store owes whatever the others' checks do not show. For conditions, the review of the last covering Story is the check.

- PPLWKB-CAP-29: WHERE a project has a dashboard, the service shall open it for a signed-in person with a grant and for nobody else. (E25)
- PPLWKB-CAP-10: WHEN the service refuses or ends something, the service shall name the reason and one next act. (INV-30)
- PPLWKB-CAP-11: The console shall let a person finish every step by keyboard or screen reader, in one look from the design's tokens. (INV-19, INV-31)
- E25-L01 (PRD `E25` line 1): This epic shall meet the line on a dashboard whose person loses the grant as the PRD states it. ← PPLWKB-CAP-29
- E25-L02 (PRD `E25` line 2): This epic shall meet the line on the address of a dashboard as the PRD states it. ← PPLWKB-CAP-29
- E25-L03 (PRD `E25` line 3): This epic shall meet the line on the product with Vizro absent as the PRD states it. ← PPLWKB-CAP-29
- E25-L04 (PRD `E25` line 4): This epic shall meet the line on a dashboard that nobody uses as the PRD states it. ← PPLWKB-CAP-29
- E25-M1 (OKR-14): This epic shall take the figure of OKR-14 as the PRD states it. ← PPLWKB-CAP-29

## Invariants

The rules whose check comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-4 — Isolated runs: This epic shall keep the rule as the PRD states it.
- INV-7 — Refuse by default: This epic shall keep the rule as the PRD states it.
- INV-14 — Projects stay apart: This epic shall keep the rule as the PRD states it.
- INV-15 — The record outlives the data: This epic shall keep the rule as the PRD states it.
- INV-17 — No silent calls: This epic shall keep the rule as the PRD states it.
- INV-19 — Usable by keyboard and screen reader: This epic shall keep the rule as the PRD states it.
- INV-20 — Behind a flag: This epic shall keep the rule as the PRD states it.
- INV-25 — A plug-in admits what it weakens: This epic shall keep the rule as the PRD states it.
- INV-26 — No silent fallback: This epic shall keep the rule as the PRD states it.
- INV-30 — Every refusal explains itself: This epic shall keep the rule as the PRD states it.
- INV-31 — One look: This epic shall keep the rule as the PRD states it.

## Done when

- The reference project's dashboard opens for a person with a grant and for nobody else, and each page leads to the versions behind it (PRD `E25`, *Done when*).
- The build installs no Vizro and the product passes its tests.
- Each of the PRD's 4 numbered lines under `E25` has a passing check or a signed review.

## Boundaries

- Non-goal: writing or editing a dashboard in the product; a dashboard's definition lives in the project's code (`pyforge-pipeline-workbench:AD-70`).
- Non-goal: the dashboard of a run that keeps no data (`E31`); the agent that writes a pipeline and shows it (`E26`); a picture that a node saved, which `E19` shows.
- Non-goal: any promise on the accessibility or the contrast of a page that Vizro draws (INV-19).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, PPLWKB-CAP-29, PPLWKB-CAP-10, PPLWKB-CAP-11
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E25: Open a dashboard as a signed-in person
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Capability map, the row E25, with `pyforge-pipeline-workbench:AD-52` and `pyforge-pipeline-workbench:AD-70`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Optional Parts, *Pages the project controls* and *Dashboards, there and back*
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, section How far the look reaches into a dashboard, and section Components, *Source line*
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the states dashboards and board
- knowledge base — .claude/docs/kedro-ecosystem-knowledge-base.md
- catalog — docs/reference/library-llms-full.md

## Notes

- Decision: 2026-12-25 — this epic is cut into draft Stories. Story 195.1 revisits the release before anything of it is built.
- Needs (PRD): `E05`, for grants and groups, and `E17`, for the part and its flag, both of release Repeat, and `E19`, for kept files, of release Run. The wait on the release before stands on Story 195.1.
- A designer draws, before release Show is revisited: the tab of dashboards redrawn (the one sketch is from the design's first version); the hand-off page before a dashboard opens; where the source line stands on a dashboard page and how it looks in both themes of a page that the product does not draw; "Shown in" on a version, with an older version; a dashboard that is starting, that could not start, that was closed for no use and that was closed because access ended; an install with one host name; and the narrow width. No screen is decided here.
- Source conflict: the design puts the source line at the head of every dashboard, and `pyforge-pipeline-workbench:AD-52` has the service pass a viewer's files on unopened. The entries ask what PRD `E25` asks, that each page leads to the versions behind it, and leave the means to the open question.
- Source conflict: PRD `E25` line 4 counts whether anybody has used a dashboard, and `pyforge-pipeline-workbench:AD-70` ends a view after a time without a request. The entries follow the PRD.
- The figures in lines 1 and 4 of PRD `E25` are proposals of the PRD, and so are the 15 minutes of a ticket in `pyforge-pipeline-workbench:AD-52` and in the design.
- Check for the reference project: its dashboard has 34 pages and no sign-in (PRD `E25`), a figure of 2026-12-24 that can change.
- Open question: `pyforge-pipeline-workbench`, the operator, before release Show is revisited: how far does the product depend on Vizro, whose maintainers said that their public work is slowing (the PRD's decision table, needed before `E25`)?
- Open question: `pyforge-pipeline-workbench`, the architect, with the designer, before release Show is revisited: how does the source line get onto a page that the product does not draw? The design puts it at the head of every dashboard; `pyforge-pipeline-workbench:AD-52` has `web` send the files of a viewer on unopened and run no console code for that host name.
- Open question: `pyforge-pipeline-workbench`, the architect, before release Show is revisited: may the dashboards of two projects share one origin in the browser? `pyforge-pipeline-workbench:AD-52` says that viewers which need the rights of their host's origin share one, where only a path that nobody can guess keeps them apart and one page can read what another left.
- Open question: `pyforge-pipeline-workbench`, the architect, before release Show is revisited: what does a live dashboard do on an install that has one host name only? `pyforge-pipeline-workbench:AD-52` turns the viewer off and offers a built site as a download, and a live dashboard has no such build.
- Open question: `pyforge-pipeline-workbench`, the architect, before release Show is revisited: do two people who open the same versions of one dashboard share a container, or does each get one?
- Open question: `pyforge-pipeline-workbench`, the architect, before release Show is revisited: which requests count as somebody using a dashboard? A page left open may ask for data by itself.
- Open question: `pyforge-pipeline-workbench`, the architect, before release Show is revisited: does opening a dashboard from a run count as the part touching that run, so that the run names what the part weakens (INV-25)?
- Open question: `pyforge-pipeline-workbench`, the product manager, before release Show is revisited: the design lists a dashboard that runs elsewhere and says that the console does not know what it shows; no line of `E25` asks for it. Is it part of this release?
- Open question: `pyforge-pipeline-workbench`, the designer, before release Show is revisited: what do the pages that lead to and from a dashboard look like, as the designer's list in these Notes names them?
- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
