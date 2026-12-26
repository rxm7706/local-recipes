---
type: epic
title: "Keep the files a run reads and writes (pyforge-pipeline-workbench E19; PPLWKB-CAP-9, PPLWKB-CAP-10, PPLWKB-CAP-11)"
parent: initiative-pyforge-steward
covers: [PPLWKB-CAP-9, PPLWKB-CAP-10, PPLWKB-CAP-11]
okrs: [OKR-10, OKR-13, OKR-14]
invariants: [INV-3, INV-10, INV-13, INV-14, INV-15, INV-19, INV-30, INV-31]
sources: [docs/dreams/pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: []
refined: true
risk: high
---

# Keep the files a run reads and writes (pyforge-pipeline-workbench E19; PPLWKB-CAP-9, PPLWKB-CAP-10, PPLWKB-CAP-11)

## Description

The ledger opens with files. A dataset that the project's catalog keeps as a file inside the checkout becomes a kept file: a run finds the right version at its usual path, and what it writes becomes a new version. A dataset page lists the versions and the run that wrote each, and the project's catalog stays as it is. It is the PRD's `E19`, in release Run, on ruling 19. If the stage runs late, the PRD moves this epic to Watch; Epics 176 and 177 stay together.

## Outcome

A person who holds a figure reaches the run that made it, and a run finds the files it needs.

## OKRs

The PRD's rows as written, without their links. Each band stays a proposal until its figure has been measured (ruling 35).

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-10** Estate pipelines | Pipelines of the reference project, out of 12, that run here with no change to their nodes and write the same outputs as on the host | 0 | 3 | 8 | 12 | Each pipeline run in both places against the same recorded answers of its outside sources, each release | E01, E19, E20 |
| **OKR-13** Design tasks passed | Of the design's 8 tasks, those that 8 of 10 people pass with no help | None tested | 5 | 7 | 8 | The same watched sessions as OKR-3; a task counts once its epic has shipped, and the task of turning a part on counts once the parts page has (ruling 28) | E02, E03, E07, E16, E17, E19 |
| **OKR-14** From a figure to its run | Time a person needs to get from a figure on a page, dashboard, slide or sheet to the run that made it | Not possible from the reference project's dashboard | 5 min | 3 min | 1 min | Watched sessions with five figures, before each release that adds a way out | E13, E19, E25, E27, E29 |

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-3 — Honest data: This epic shall keep the rule as the PRD states it.
- INV-10 — People approve: This epic shall keep the rule as the PRD states it.
- INV-13 — One row for each version: This epic shall keep the rule as the PRD states it.
- INV-14 — Projects stay apart: This epic shall keep the rule as the PRD states it.
- INV-15 — The record outlives the data: This epic shall keep the rule as the PRD states it.
- INV-19 — Usable by keyboard and screen reader: This epic shall keep the rule as the PRD states it.
- INV-30 — Every refusal explains itself: This epic shall keep the rule as the PRD states it.
- INV-31 — One look: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copies of the parent's `PPLWKB-CAP` lines and a line marked as this epic's own, binds the epic to what its brackets name in the PRD, the spine, the design, the test design or a ruling, as it is stated there. Those words govern, except where a Note of this epic decides a `Source conflict:`, or marks a part as parked or not carried here. The line here names the part, and states none of its figures or conditions.

A Story that covers a line owes all of what governs for that line or named part, whether or not its checks name each condition. Where several Stories cover the same line, they owe it together, and the one that comes last in the order of the store owes whatever the others' checks do not show. Story 178.11 counts the numbered PRD lines of release Run against the tests and signed reviews at the end of that release. That count finds a line with nothing behind it, not a missed condition. For conditions, the review of the last covering Story is the check.

- PPLWKB-CAP-9: WHEN a run reads or writes a kept file, the store shall record the version and what made it. (E19, INV-3, INV-13)
- PPLWKB-CAP-10: WHEN the service refuses or ends something, the service shall name the reason and one next act. (INV-30)
- PPLWKB-CAP-11: The console shall let a person finish every step by keyboard or screen reader, in one look from the design's tokens. (INV-19, INV-31)
- E19-L01 (PRD `E19` line 1): This epic shall meet the line on an upload in the console as the PRD states it. ← PPLWKB-CAP-9
- E19-L02 (PRD `E19` line 2): This epic shall meet the line on the placing of fixed versions as the PRD states it. ← PPLWKB-CAP-9
- E19-L03 (PRD `E19` line 3): This epic shall meet the line on a dataset that adds to its own past as the PRD states it. ← PPLWKB-CAP-9
- E19-L04 (PRD `E19` line 4): This epic shall meet the line on a node that has not finished as the PRD states it. ← PPLWKB-CAP-9
- E19-L05 (PRD `E19` line 5): This epic shall meet the line on a dataset outside the store as the PRD states it. ← PPLWKB-CAP-9
- E19-L06 (PRD `E19` line 6): This epic shall meet the line on the latest version on a day as the PRD states it. ← PPLWKB-CAP-9
- E19-L07 (PRD `E19` line 7): This epic shall meet the line on a picture as the PRD states it. ← PPLWKB-CAP-9
- E19-L08 (PRD `E19` line 8): This epic shall meet the line on a version that a run has fixed as the PRD states it. ← PPLWKB-CAP-9
- E19-L09 (PRD `E19` line 9): This epic shall meet the line on an input file of the commit as the PRD states it. ← PPLWKB-CAP-9
- E19-L10 (PRD `E19` line 10): This epic shall meet the line on a cache that a pipeline fills as the PRD states it. ← PPLWKB-CAP-9
- E19-L11 (PRD `E19` line 11): This epic shall meet the line on a run that succeeds as the PRD states it. ← PPLWKB-CAP-9
- E19-L12 (PRD `E19` line 12): This epic shall meet the line on a prune as the PRD states it. ← PPLWKB-CAP-9
- E19-M1 (OKR-10): This epic shall take the figure of OKR-10 as the PRD states it. ← PPLWKB-CAP-9
- E19-M2 (OKR-13; EXPERIENCE.md, Testing with Outside People): This epic shall take the figure of OKR-13 for the task on a figure as the PRD and the design state it. ← PPLWKB-CAP-9
- E19-M3 (OKR-14): This epic shall take the figure of OKR-14 as the PRD states it. ← PPLWKB-CAP-9
- RUN-R01 (test design, gate `QG-003`): This epic shall meet the gate on the coverage of the release's lines and invariants as the test design states it. ← PPLWKB-CAP-9
- RUN-R02 (test design, gate `QG-009` and the seam *Load seeder*; ruling 76): This epic shall meet the load test of the release as the test design states it. ← PPLWKB-CAP-9
- RUN-R03 (test design, Exit Criteria, gates `QG-001` to `QG-009`): This epic shall pass the gates of release Run at one commit as the test design states them. ← PPLWKB-CAP-9
- RUN-R04 (this epic's own; `docs/how-to/plan-and-build-a-pyforge-product.md`, level 1, line 3): WHEN the gates have passed, a person shall install the release by hand from its files and use it once. ← PPLWKB-CAP-9
- RUN-R05 (this epic's own; rulings 62, 66, 110 and 111): WHEN the rehearsal has passed and the name search is done, the release shall be published on GitHub. ← PPLWKB-CAP-9
- RUN-R06 (this epic's own; PRD `E06`, line 8, whose first form this is): The release shall carry one guide to installing, setting up and using it, naming what it lacks and does not protect against. ← PPLWKB-CAP-9

## Done when

- `seed_gaps` reads four uploaded files and leaves four new versions, with no changed line in the reference project's nodes or catalog (OKR-10).
- A person who has a dataset's name and a day reaches the run or the upload that made its version (OKR-14, INV-13).
- Two requested runs that add to one dataset leave both additions, and another project can neither overwrite nor prune it (INV-14).
- Each of the PRD's 12 numbered lines under `E19` has a passing check (gate `QG-003`).
- The load test of release Run stands on record with its figures (gate `QG-009`).
- `pixi run gates` exits 0 at the commit of the release, a person has rehearsed that release by hand, and it is published on GitHub with its warning on personal data (rulings 110 to 112).

## Boundaries

- Non-goal: dataset rows in PostgreSQL (`E04`) and DuckLake (`E15`); a comparison of two versions (`E07`); a run outside the product that saves (ruling 12).
- Touch point: `pyforge-atlas` — its owner's marks on which files are caches and which add to their own past; owner: atlas.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, PPLWKB-CAP-9, PPLWKB-CAP-10, PPLWKB-CAP-11
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E19: Keep the files a run reads and writes
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Capability map, the row E19, and section The reference project
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Find the run behind a version
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/mockups/dataset.html
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/pyforge-pipeline-workbench-handoff.md, section Run: E19

## Notes

- Decision: 2026-12-25 — the import of a file by command is part of the thin path (Epic 174), and this epic adds its page. The prune, with its preview, is `E19` line 12 and belongs here.
- Decision: 2026-12-25, later the same day — this epic is cut into Stories before the trials are read, and nothing of it is built before then. A trial's result may rewrite a Story (ruling 55).
- Decision: 2026-12-25 — the sketch that the References name is redrawn when this epic is taken up (ruling 46). Until then the text of `EXPERIENCE.md` wins, and the design's `ux-system-pyforge-pipeline-workbench.md` lists what differs under *Sketches that are behind*.
- Parked: OKR-3 — named only in the measure of OKR-13.
- The trademark search for the product's name is due before release Run publishes anything (rulings 70 and 111). It holds Story 178.16, which publishes, and no other Story. The name is chosen (rulings 65 to 68).
- Source conflict: INV-30 asks each refusal for one next act, and `pyforge-pipeline-workbench:AD-21` has the refusal of an input without a version offer two answers, to import a file or to mark a cache.
- Source conflict: PRD `E19` line 12 has an owner order each prune, while `pyforge-pipeline-workbench:AD-34`, the design's sketch of a pruned version and the test design's handoff (`P1-017`) speak of a standing rule that removes versions by itself. The design's text and `P1-017` follow the PRD since 2026-12-25; the sketch and the spine's words stay as they are until their owners change them.
- Source conflict: INV-14 and `P0-026` ask the refusals against each backend, with a project that writes another's name into its own catalog; release Run has the `file` backend alone and no class that names a dataset (`pyforge-pipeline-workbench:AD-35`, `E04`). Files are tried here, and `E04` runs them again on rows.
- Decision: 2026-12-25 — in each conflict that these Notes name, the entries follow the PRD, and a ruling where one speaks. This is the product owner's reading; whoever keeps the other document brings it into line, or says why not.
- Decision: 2026-12-25 — kept files ship in release Run with a warning: the product says that no personal data may be put in until its removal is decided (ruling 112). This replaces the date that ruling 38 gave. The operator takes the PRD's recommendation for the estate's own use (ruling 99), and the question for counsel stays open and stops no Story of release Run. The warning stands beside the upload, before the import by command, in the guide and in the notes of the release.
- Decision: 2026-12-25, later the same day — this epic is cut into Stories. The import by command stands in Epic 174 as `TRIAL-R14`, and `E19-L01` here is its page. The first form of the classes of a dataset comes with the thin path; the Stories here finish each class and give it its page. Story 178.11 counts the numbered lines of all four epics (gate `QG-003`), so it comes after every Story that builds one, `tickets.toml` lets this epic wait on Epics 175 and 177 too, and if `E19` moves to Watch the Story and `RUN-R01` move to Epic 176. The risk stays high, as that of its Stories.
- Decision: 2026-12-25, after the operator's list for release Run — rulings 91, 97 to 99, 102 to 104 and 107 answer the questions that held the Stories of this epic. One is left: the walks of 178.10 wait for the Windows machine and the Mac (ruling 80). Story 178.12, new, builds the load seeder and runs the load test (ruling 76). It waits for 178.11. If `E19` moves to Watch, it moves to Epic 176 with RUN-R02, as 178.11 does with RUN-R01.
- Decision: 2026-12-25, after ruling 109 — the screen-reader walks of 178.10 are waived for release Run. No question holds a Story of this epic.
- Decision: 2026-12-25, after five reviews of release Run and one reading of it against the shared page — four Stories are new and close the release. 178.13 finishes its guide, 178.14 runs its gates at one commit, 178.15 rehearses it by hand, and 178.16 publishes it on GitHub (rulings 110 to 113). Story 182.1, which opens release Watch, waits for 178.16. If `E19` moves to Watch, the four move to Epic 176 with RUN-R03 to RUN-R06.
- Decision: 2026-12-26 — a Story that needs a person carries `hitl` and says in its Unknown line whom and what it waits for, as the ticket rules of `docs/how-to/plan-and-build-a-pyforge-product.md` ask. The ticket tool shows an approved Story with such a line as blocked until the line is cleared, which happens when its turn has come and the person has answered: through `bmad-agent-po`, with a line on this epic's memlog. Clearing it changes neither the description nor the Verify that the operator approved.
- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
