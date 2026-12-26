---
type: epic
title: "Record a run started elsewhere (pyforge-pipeline-workbench E16; PPLWKB-CAP-8, PPLWKB-CAP-10, PPLWKB-CAP-11)"
parent: initiative-pyforge-steward
covers: [PPLWKB-CAP-8, PPLWKB-CAP-10, PPLWKB-CAP-11]
okrs: [OKR-11, OKR-13]
invariants: [INV-7, INV-19, INV-24, INV-30, INV-31]
sources: [docs/dreams/pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: []
refined: true
risk: high
---

# Record a run started elsewhere (pyforge-pipeline-workbench E16; PPLWKB-CAP-8, PPLWKB-CAP-10, PPLWKB-CAP-11)

## Description

A run started from a terminal, an agent's tool, a scheduled job or an orchestrator reports itself through a hook: commit, package lock, parameters, node states, datasets and end. It stands in the same list as the others, marked as reported. It is the PRD's `E16`, the reporting hook of ruling 11, and it gives the estate a use on the first day, because it needs no container. It is built beside the thin path, with the sign-in and registration that it needs from Epic 175 (ruling 30), and ships with the run button, in release Run. A run of the reference project's Dagster jobs ends as `lost`, because those jobs hold no step that reports their end (ruling 39).

## Outcome

The keeper of the estate's pipelines sees every run in one place, whoever or whatever started it.

## OKRs

The PRD's rows as written, without their links. Each band stays a proposal until its figure has been measured (ruling 35).

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-11** Runs on record | Share of the reference project's runs in a week that have a record here, whoever started them | 0% | 90% | 98% | 100% | A count of its runs that the project keeps without the product's hook (see who counts), against the record, weekly from release Run | E16, E23 |
| **OKR-13** Design tasks passed | Of the design's 8 tasks, those that 8 of 10 people pass with no help | None tested | 5 | 7 | 8 | The same watched sessions as OKR-3; a task counts once its epic has shipped, and the task of turning a part on counts once the parts page has (ruling 28) | E02, E03, E07, E16, E17, E19 |

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-7 — Refuse by default: This epic shall keep the rule as the PRD states it.
- INV-19 — Usable by keyboard and screen reader: This epic shall keep the rule as the PRD states it.
- INV-24 — Observed or reported: This epic shall keep the rule as the PRD states it.
- INV-30 — Every refusal explains itself: This epic shall keep the rule as the PRD states it.
- INV-31 — One look: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copies of the parent's `PPLWKB-CAP` lines and a line marked as this epic's own, binds the epic to what its brackets name in the PRD, the spine, the design, the test design or a ruling, as it is stated there. Those words govern, except where a Note of this epic decides a `Source conflict:`, or marks a part as parked or not carried here. The line here names the part, and states none of its figures or conditions.

A Story that covers a line owes all of what governs for that line or named part, whether or not its checks name each condition. Where several Stories cover the same line, they owe it together, and the one that comes last in the order of the store owes whatever the others' checks do not show. Story 178.11 counts the numbered PRD lines of release Run against the tests and signed reviews at the end of that release. That count finds a line with nothing behind it, not a missed condition. For conditions, the review of the last covering Story is the check.

- PPLWKB-CAP-8: WHEN a run started elsewhere reports through the hook, the service shall list it beside the others, each fact marked observed or reported. (E16, INV-24)
- PPLWKB-CAP-10: WHEN the service refuses or ends something, the service shall name the reason and one next act. (INV-30)
- PPLWKB-CAP-11: The console shall let a person finish every step by keyboard or screen reader, in one look from the design's tokens. (INV-19, INV-31)
- E16-L01 (PRD `E16` line 1): This epic shall meet the line on a hook that is not set up as the PRD states it. ← PPLWKB-CAP-8
- E16-L02 (PRD `E16` line 2): This epic shall meet the line on the reach of a reporting token as the PRD states it. ← PPLWKB-CAP-8
- E16-L03 (PRD `E16` line 3): This epic shall meet the parts on a silent service and on a run without a record as the PRD states them. ← PPLWKB-CAP-8
- E16-L03.2 (PRD `E16` line 3): This epic shall meet the part on the gap that the run page shows as the PRD states it. ← PPLWKB-CAP-8
- E16-L04 (PRD `E16` line 4): This epic shall meet the line on log text and error messages as the PRD states it. ← PPLWKB-CAP-8
- E16-L05 (PRD `E16` line 5): This epic shall meet the line on a silent run as the PRD states it. ← PPLWKB-CAP-8
- E16-L06 (PRD `E16` line 6): This epic shall meet the line on several processes of one run as the PRD states it. ← PPLWKB-CAP-8
- E16-L07 (PRD `E16` line 7): This epic shall meet the line on what a reported run cannot offer as the PRD states it. ← PPLWKB-CAP-8
- E16-L09 (PRD `E16` line 9): This epic shall meet the line on the versions of the client package as the PRD states it. ← PPLWKB-CAP-8
- E16-L10 (PRD `E16` line 10): This epic shall meet the line on a project's reporting tokens as the PRD states it. ← PPLWKB-CAP-8
- E16-L11 (PRD `E16` line 11): This epic shall meet the line on the sign of life as the PRD states it. ← PPLWKB-CAP-8
- E16-L12 (PRD `E16` line 12): This epic shall meet the line on a late report as the PRD states it. ← PPLWKB-CAP-8
- E16-L13 (PRD `E16` line 13): This epic shall meet the line on a sensitive parameter as the PRD states it. ← PPLWKB-CAP-8
- E16-M1 (OKR-11): This epic shall take the figure of OKR-11 as the PRD states it. ← PPLWKB-CAP-8

## Done when

- The reference project's runs from a terminal, an agent's tool and its weekly job all stand in one list, each marked as reported (INV-24).
- With the service switched off, no such run stops or fails, and none ends more than 5 seconds later (*proposed*; gate `QG-009`).
- A project's own run counter, which does not use the hook, stands beside the record, so that OKR-11 can be read each week.
- Each of the PRD's 13 numbered lines under `E16` has a passing check (gate `QG-003`), line 8 once Epic 176 can fetch a commit.

## Boundaries

- Non-goal: handing a run to an orchestrator (`E23`, `E24`); a cancel, a log or any isolation for a run that only reports itself.
- Touch point: `pyforge-atlas` — the hook in its lock and its settings; owner: atlas.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, PPLWKB-CAP-8, PPLWKB-CAP-10, PPLWKB-CAP-11
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E16: Record a run started elsewhere
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Capability map, the row E16
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section State Patterns
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/mockups/receipt.html, its state reported
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/pyforge-pipeline-workbench-handoff.md, section Run: E16

## Notes

- Decision: 2026-12-24 — this epic may be built beside Epic 176, because the record does not know the run engine (the PRD's epic map; `pyforge-pipeline-workbench:AD-3`). Both ship the client package, so the first of the two to be sliced owns that package's first form. (Replaced by the line of 2026-12-25 below.)
- Decision: 2026-12-25 — this epic is built beside the thin path of Epic 174, and stands before Epic 176 in the build order (ruling 30). Epics 174, 176 and 177 all ship a part of the client package, so the first of the three to be sliced owns that package's first form.
- Decision: 2026-12-25, later the same day — all five Run epics are cut into Stories together (ruling 55), so the first to be sliced is no longer an answer: Epic 174 stands first in the build order and owns the client package's first form. A Story of this epic that needs the package names a Story of Epic 174 in its `after`, and still waits for no trial. The hook sends small events of the product's own, and the service turns them into OpenLineage for others (ruling 50; `pyforge-pipeline-workbench:AD-27`). The first pages are built in the design's one direction, and the operator looks again when the first real page of this epic exists, before more pages follow (ruling 47).
- Decision: 2026-12-25 — the sketch that the References name is redrawn when this epic is taken up (ruling 46). Until then the text of `EXPERIENCE.md` wins, and the design's `ux-system-pyforge-pipeline-workbench.md` lists what differs under *Sketches that are behind*.
- The trademark search for the product's name is due before release Run publishes anything (rulings 70 and 111). It holds Story 178.16 alone, which publishes, and no Story of this epic. The name is chosen (rulings 65 to 68).
- Source conflict: the design's map gives the place *Runs* to `E03`, in release Watch, while the PRD's `E16`, in release Run, has a reported run stand in the same list as the others.
- Decision: 2026-12-25 — Story 177.5 follows the PRD and builds the list without the filters of `E03`. This is the product owner's reading; the designer settles the page when the sketch is redrawn (ruling 46).
- Waits on atlas because: Story 177.10 reads the runs that `pyforge-atlas` reports, beside the project's own count of them. Both are changes of atlas's own, with a Dream entry, a requirement line and Stories in atlas's initiative: one epic with two Stories, the hook in its lock and settings and the counter, built after Story 177.3 and landed before the measured week begins (rulings 105 and 106). They are atlas's Stories 60.1 and 60.2, minted on 2026-12-26.
- Source conflict: the PRD's `E16` has the hook report the state of each node, in release Run, and the spine's contract index gives the node states of run events to `E02`, in release Watch.
- Source conflict: PRD `E16` line 9 speaks of the versions of the client package, and `pyforge-pipeline-workbench:AD-28` of protocol versions.
- Decision: 2026-12-25 — in each conflict that these Notes name, the entries follow the PRD, and a ruling where one speaks. This is the product owner's reading; whoever keeps the other document brings it into line, or says why not.
- Parked: OKR-13 — its watched task needs a page of both kinds of run; `E16-M2` in Epic 176 measures it.
- Parked: OKR-3 — named only in the measure of OKR-13.
- Decision: 2026-12-25, later the same day — this epic is cut into Stories. None waits for a trial. Story 177.5 is the first real page of `E16`, and its closing act is the operator's second look (ruling 47). Line 8 of `E16` stands in Epic 176 as `E16-L08`. OKR-13 stays here, as the PRD has it, and is measured in Epic 176 (`E16-M2`). Epic 176 waits on this epic for line 8 and for the pages that show both kinds of run. The risk stays medium in this file. Story 177.3 carries a risk that the test design scores at 9, a secret that reaches a reader, and to raise the epic's risk for it is the operator's to say.
- Decision: 2026-12-25, after the operator's list for release Run — rulings 81, 82, 91, 96, 102, 105 and 106 answer the questions that held the Stories of this epic. One is left: the walks of 177.11 wait for the Windows machine and the Mac (ruling 80).
- Decision: 2026-12-25, after ruling 109 — the screen-reader walks of 177.11 are waived for release Run. One question holds a Story of this epic: 177.10 waits for the operator's answer on how the runs of the project's weekly job, which runs on a hosted runner of GitHub, get on record, and for atlas's Stories 60.1 and 60.2 to land (minted 2026-12-26, ruling 106). Through 177.10 it holds 178.14 to 178.16, which gate, rehearse and publish the release. No other Story waits for it.
- Decision: 2026-12-26 — ruling 115: the weekly job is run once on the machine that holds the service, and its run on GitHub's runner is not counted. Atlas's Stories 60.1 and 60.2 are minted. 177.10 waits for them to land, and no question of the operator's holds it.
- Decision: 2026-12-26 — ruling 125: the risk is raised to high in this file, which matches the score of Story 177.3.
- Decision: 2026-12-26 — a Story that needs a person carries `hitl` and says in its Unknown line whom and what it waits for, as the ticket rules of `docs/how-to/plan-and-build-a-pyforge-product.md` ask. The ticket tool shows an approved Story with such a line as blocked until the line is cleared, which happens when its turn has come and the person has answered: through `bmad-agent-po`, with a line on this epic's memlog. Clearing it changes neither the description nor the Verify that the operator approved.
- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
