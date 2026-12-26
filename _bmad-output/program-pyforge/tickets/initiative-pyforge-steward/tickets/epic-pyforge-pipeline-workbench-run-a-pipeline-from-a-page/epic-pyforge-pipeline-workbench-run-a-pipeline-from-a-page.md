---
type: epic
title: "Run a pipeline from a page (pyforge-pipeline-workbench E01; PPLWKB-CAP-5, PPLWKB-CAP-6, PPLWKB-CAP-7, PPLWKB-CAP-8, PPLWKB-CAP-10, PPLWKB-CAP-11)"
parent: initiative-pyforge-steward
covers: [PPLWKB-CAP-5, PPLWKB-CAP-6, PPLWKB-CAP-7, PPLWKB-CAP-8, PPLWKB-CAP-10, PPLWKB-CAP-11]
okrs: [OKR-1, OKR-5, OKR-10, OKR-13]
invariants: [INV-1, INV-2, INV-3, INV-4, INV-5, INV-6, INV-9, INV-17, INV-19, INV-24, INV-30, INV-31]
sources: [docs/dreams/pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: []
refined: true
risk: high
---

# Run a pipeline from a page (pyforge-pipeline-workbench E01; PPLWKB-CAP-5, PPLWKB-CAP-6, PPLWKB-CAP-7, PPLWKB-CAP-8, PPLWKB-CAP-10, PPLWKB-CAP-11)

## Description

A person picks a pipeline and a commit of a registered project, and gets a run in a container of its own with a stored log, a run record and a true end state. The person can cancel it, and the same acts work through the HTTP API. It is the PRD's `E01`, in release Run, and its riskiest epic. The runner ships in the client package, which Epic 177 shares.

## Outcome

A person starts a real pipeline from a page and can believe what the page then says about it.

## OKRs

The PRD's rows as written, without their links. Each band stays a proposal until its figure has been measured (ruling 35).

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-1** Time to first run | Minutes from the install command to a finished sample run on a clean reference machine, downloads included | No shared install exists | 60 | 30 | 10 | Timed script on a clean machine, each release | E01, E06, E11, E22 |
| **OKR-5** Time to a true state | Longest time a run in the product's own container still shows `running` after its process is gone, counted while the service is up | No shared state exists | 5 min | 60 s | 15 s | Nightly test that kills processes; the administrator page | E01, E11 |
| **OKR-10** Estate pipelines | Pipelines of the reference project, out of 12, that run here with no change to their nodes and write the same outputs as on the host | 0 | 3 | 8 | 12 | Each pipeline run in both places against the same recorded answers of its outside sources, each release | E01, E19, E20 |
| **OKR-13** Design tasks passed | Of the design's 8 tasks, those that 8 of 10 people pass with no help | None tested | 5 | 7 | 8 | The same watched sessions as OKR-3; a task counts once its epic has shipped, and the task of turning a part on counts once the parts page has (ruling 28) | E02, E03, E07, E16, E17, E19 |

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-1 — No project code in the web process: This epic shall keep the rule as the PRD states it.
- INV-2 — Fixed before start: This epic shall keep the rule as the PRD states it.
- INV-3 — Honest data: This epic shall keep the rule as the PRD states it.
- INV-4 — Isolated runs: This epic shall keep the rule as the PRD states it.
- INV-5 — Limited runs: This epic shall keep the rule as the PRD states it.
- INV-6 — True end states: This epic shall keep the rule as the PRD states it.
- INV-9 — Facts come from the service: This epic shall keep the rule as the PRD states it.
- INV-17 — No silent calls: This epic shall keep the rule as the PRD states it.
- INV-19 — Usable by keyboard and screen reader: This epic shall keep the rule as the PRD states it.
- INV-24 — Observed or reported: This epic shall keep the rule as the PRD states it.
- INV-30 — Every refusal explains itself: This epic shall keep the rule as the PRD states it.
- INV-31 — One look: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copies of the parent's `PPLWKB-CAP` lines and a line marked as this epic's own, binds the epic to what its brackets name in the PRD, the spine, the design, the test design or a ruling, as it is stated there. Those words govern, except where a Note of this epic decides a `Source conflict:`, or marks a part as parked or not carried here. The line here names the part, and states none of its figures or conditions.

A Story that covers a line owes all of what governs for that line or named part, whether or not its checks name each condition. Where several Stories cover the same line, they owe it together, and the one that comes last in the order of the store owes whatever the others' checks do not show. Story 178.11 counts the numbered PRD lines of release Run against the tests and signed reviews at the end of that release. That count finds a line with nothing behind it, not a missed condition. For conditions, the review of the last covering Story is the check.

- PPLWKB-CAP-5: WHEN a person starts a pipeline at a commit, the run engine shall carry the run to a true end state. (E01, INV-6, INV-9)
- PPLWKB-CAP-6: The run engine shall execute each run in a container of its own, under limits, without any service credential. (E01, INV-1, INV-4, INV-5, INV-17)
- PPLWKB-CAP-7: IF a run's commit, package lock, parameters or pinned input is not fixed, THEN the run engine shall refuse it. (E01, INV-2)
- PPLWKB-CAP-8: WHEN a run started elsewhere reports through the hook, the service shall list it beside the others, each fact marked observed or reported. (E16, INV-24)
- PPLWKB-CAP-10: WHEN the service refuses or ends something, the service shall name the reason and one next act. (INV-30)
- PPLWKB-CAP-11: The console shall let a person finish every step by keyboard or screen reader, in one look from the design's tokens. (INV-19, INV-31)
- E01-L01 (PRD `E01` line 1): This epic shall meet the line on the fetch at registration as the PRD states it. ← PPLWKB-CAP-5
- E01-L02 (PRD `E01` line 2): This epic shall meet the line on the commit of a request as the PRD states it. ← PPLWKB-CAP-5
- E01-L03 (PRD `E01` line 3): This epic shall meet the line on the reading of a project as the PRD states it. ← PPLWKB-CAP-5
- E01-L04 (PRD `E01` line 4): This epic shall meet the line on the project directory as the PRD states it. ← PPLWKB-CAP-6
- E01-L05 (PRD `E01` line 5): This epic shall meet the line on a commit without a package lock as the PRD states it. ← PPLWKB-CAP-7
- E01-L06 (PRD `E01` line 6): This epic shall meet the line on the limits of a run as the PRD states it. ← PPLWKB-CAP-6
- E01-L07 (PRD `E01` line 7): This epic shall meet the line on the cancel of a run as the PRD states it. ← PPLWKB-CAP-5
- E01-L09 (PRD `E01` line 9): This epic shall meet the line on the hosts that a run may reach as the PRD states it. ← PPLWKB-CAP-6
- E01-L10 (PRD `E01` line 10): This epic shall meet the line on Kedro's own usage reporting as the PRD states it. ← PPLWKB-CAP-5
- E01-L11 (PRD `E01` line 11): This epic shall meet the line on the code and the environment of a kept run as the PRD states it. ← PPLWKB-CAP-5
- E01-L12 (PRD `E01` line 12): This epic shall meet the line on the time to the first node as the PRD states it. ← PPLWKB-CAP-5
- E01-L13 (PRD `E01` line 13): This epic shall meet the line on the queue and the memory budget as the PRD states it. ← PPLWKB-CAP-5
- E01-L14 (PRD `E01` line 14): This epic shall meet the line on a folder of the host as the PRD states it. ← PPLWKB-CAP-6
- E01-L15 (PRD `E01` line 15): This epic shall meet the line on free disk as the PRD states it. ← PPLWKB-CAP-6
- E01-L16 (PRD `E01` line 16): This epic shall meet the part on the addresses that code is fetched from as the PRD states it. ← PPLWKB-CAP-6
- E01-L16.2 (PRD `E01` line 16; `E05` line 11): This epic shall meet the part on the branches that a project lists as the PRD states it. ← PPLWKB-CAP-6
- E01-L17 (PRD `E01` line 17): This epic shall meet the line on the changes of the API as the PRD states it. ← PPLWKB-CAP-5
- E01-L18 (PRD `E01` line 18): This epic shall meet the line on a run that sends the service too much as the PRD states it. ← PPLWKB-CAP-6
- E01-L19 (PRD `E01` line 19): This epic shall meet the line on a credential that nobody has set as the PRD states it. ← PPLWKB-CAP-5
- E01-L20 (PRD `E01` line 20): This epic shall meet the line on the client package in the run record as the PRD states it. ← PPLWKB-CAP-5
- E01-L21 (PRD `E01` line 21): This epic shall meet the line on a memory limit above the budget as the PRD states it. ← PPLWKB-CAP-6
- E01-L22 (PRD `E01` line 22): This epic shall meet the line on a package that the lock names only as source as the PRD states it. ← PPLWKB-CAP-7
- E01-L23 (PRD `E01` line 23): This epic shall meet the line on the repository address of a project as the PRD states it. ← PPLWKB-CAP-6
- E16-L08 (PRD `E16` line 8): This epic shall meet the line on a reported commit as the PRD states it. ← PPLWKB-CAP-8
- E01-M1 (OKR-1): This epic shall take the figure of OKR-1 as the PRD states it. ← PPLWKB-CAP-5
- E01-M2 (OKR-5): This epic shall take the figure of OKR-5 as the PRD states it. ← PPLWKB-CAP-5
- E01-M3 (OKR-10): This epic shall take the figure of OKR-10 as the PRD states it. ← PPLWKB-CAP-5
- E16-M2 (OKR-13; EXPERIENCE.md, Testing with Outside People): This epic shall take the figure of OKR-13 for the task on a reported run as the PRD and the design state it. ← PPLWKB-CAP-8

## Done when

- On a clean machine a sample project succeeds from the page and from the API, and a hostile sample project is contained while the service keeps answering (INV-1, INV-4; gate `QG-004`).
- Every kill of the run, the engine and the host reaches a true end state within the Passable band of OKR-5 (INV-6; gate `QG-009`).
- A run request with a missing commit, package lock or pinned input version is refused with its reason, and so is one for a commit on no branch that the project lists (INV-2, INV-30; ruling 23).
- Each of the PRD's 22 numbered lines under `E01` that did not move has a passing check (gate `QG-003`).
- A reported commit that the registered repository holds reads as observed on every page and in the API, and one that it does not hold stays reported (`E16` line 8; INV-24).

## Boundaries

- Non-goal: the live graph and log (`E02`); the typed form (`E03`); secrets and private repositories (`E20`); the block of a single commit (`E05`; ruling 42); keeping what a run wrote, which is Epic 178.
- Until `E05` the first administrator's account is the only one, and it is the owner of each project that it registers (ruling 29).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, PPLWKB-CAP-5, PPLWKB-CAP-6, PPLWKB-CAP-7, PPLWKB-CAP-8, PPLWKB-CAP-10, PPLWKB-CAP-11
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E01: Run a pipeline from a page
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Capability map, the row E01, and sections A run, end to end, Run states and Threat model
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, sections State Patterns and Read a finished run as a receipt
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/mockups/receipt.html
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/pyforge-pipeline-workbench-handoff.md, section Run: E01

## Notes

- Decision: 2026-12-25 — the branch list of ruling 23 comes with this epic (PRD `E01` line 16), where it came with `E05`; the block of a single commit still comes with `E05` (PPLWKB-CAP-40). A disk limit that is neither the default nor the ceiling holds only if the containment trial finds a way to read what a run uses (PRD `E01` line 6).
- Decision: 2026-12-25, later the same day — an owner of a project changes its repository address in this epic (PRD `E01` line 23; ruling 44), and until `E05` that is the one account. A commit that no listed branch at the new address holds is refused from here on (`E05` line 11). That each secret entered for the old address counts as not set comes with `E20`, and the refusal of a replay with `E07`.
- Decision: 2026-12-25, later the same day — this epic is cut into Stories before the trials are read, and nothing of it is built before then. A trial's result may rewrite a Story (ruling 55).
- Decision: 2026-12-25 — the sketch that the References name is redrawn when this epic is taken up (ruling 46). Until then the text of `EXPERIENCE.md` wins, and the design's `ux-system-pyforge-pipeline-workbench.md` lists what differs under *Sketches that are behind*.
- The trademark search for the product's name is due before release Run publishes anything (rulings 70 and 111). It holds Story 178.16 alone, which publishes, and no Story of this epic. The name is chosen (rulings 65 to 68).
- Parked: OKR-3 — named only in the measure of OKR-13.
- Source conflict: the design's map reaches the run form from the page of one project and gives that page to `E03`, in release Watch, while the PRD delivers a run from a page with `E01`, in release Run.
- Decision: 2026-12-25 — Story 176.3 follows the PRD and reaches the form from *Projects*, through the small page that the design now gives a project in release Run (`EXPERIENCE.md`, *Every place*; proposed). Its row of tabs holds only what works. The designer settles the route when the sketch is redrawn (ruling 46).
- Decision: 2026-12-25 — ruling 83 settles what ends a run at two of its limits, on which PRD `E01` line 6 and `pyforge-pipeline-workbench:AD-9` differed: a run at its process limit is stopped by the limit's name, and one at its processor limit is slowed down and not stopped. PRD 1.14.0 and spine 1.6.0 say so.
- Source conflict: PRD `E01` line 18 stops a run at its limit on rows, and `pyforge-pipeline-workbench:AD-60` refuses the save, so that its node fails. It counts from `E04` on, when a run can send rows.
- Source conflict: PRD `E16` line 8 marks a reported commit that is in the registered repository, while `pyforge-pipeline-workbench:AD-27` marks it when a fetch finds it, and `pyforge-pipeline-workbench:AD-46` fetches no commit that no listed branch holds.
- Source conflict: `pyforge-pipeline-workbench:AD-24` binds the live stream of a page from release Run on, and the PRD gives live states and the live log to `E02`, in release Watch.
- Decision: 2026-12-25 — INV-24 and `pyforge-pipeline-workbench:AD-18` mark each fact on every page of a run. The design gave a run made here no marks, and says since the review of release Run that it carries them too (EXPERIENCE.md, State Patterns).
- Decision: 2026-12-25 — ruling 95 settles Kedro's usage reporting, on which PRD `E01` line 10 and `pyforge-pipeline-workbench:AD-57` differed: an administrator allows it for one project at a time, and the runner turns it off for every other.
- Source conflict: the sketches of the run form (state `nolock`) and of the receipt (state `refused`) show `uv.lock` and `uv lock`, while the PRD (*Supported versions*) and `pyforge-pipeline-workbench:AD-13` read `pixi.lock` alone until `uv.lock` comes, before release Prove ends (ruling 33).
- Source conflict: the PRD gives the state of each node of a run made here to `E02` (lines 1 and 5), and so does the spine's contract index, while `EXPERIENCE.md` (State Patterns) has a failed run name its node and the test design's screen-reader walk ends on that name.
- Decision: 2026-12-25 — Story 176.4 has the runner report the node that failed and the type of its error, and no other node state. This is the product owner's reading; it goes past the PRD's `E01` and takes nothing from `E02`.
- Source conflict: INV-30 asks each refusal for one next act, and `pyforge-pipeline-workbench:AD-21` has the refusal of an input without a version offer two answers, to import a file or to mark a cache.
- Not carried here: the sentence of PRD `E01` line 2 on a request with parameter values. Values come with `E03`, and until then such a request is refused (`pyforge-pipeline-workbench:AD-15`). From `E03` on such a request names a commit that the service has already read, and no branch or tag; the epic of `E03` carries that.
- Not carried here: the part of PRD `E01` line 12 on the administrator page — the page shows the figure from `E21` on, and the epic of `E21` carries that.
- Not carried here: the parts of PRD `E05` line 11 on a timer and on a replay — timers come with `E18` and replays with `E07`.
- Parked: the limit on rows of PRD `E01` line 18 — Story 176.11 builds the line but for rows, which no run can send before `E04`; the slicing of `E04` writes that part as a Story of its own.
- Decision: 2026-12-25 — in each other conflict that these Notes name, the entries follow the PRD, and a ruling where one speaks. This is the product owner's reading; whoever keeps the other document brings it into line, or says why not.
- Decision: 2026-12-25, later the same day — this epic is cut into Stories, and Story 176.1 waits for Story 174.30. It carries line 8 of `E16` as `E16-L08`, so it covers PPLWKB-CAP-8 and holds INV-24 too, and it carries the watched session of `E16` (`E16-M2`), which needs a page of both kinds of run. `tickets.toml` lets it wait on Epic 177, which builds the list of runs and the page of a run first; so each page here comes after the operator's second look at Story 177.5 (ruling 47). The risk stays high, as that of its Stories.
- Decision: 2026-12-25, after the operator's list for release Run — rulings 77, 79, 81, 83, 84, 91 to 95, 101, 102, 104 and 107 answer the questions that held the Stories of this epic. One is left: the walks of 176.22 wait for the Windows machine and the Mac (ruling 80).
- Decision: 2026-12-25, after ruling 109 — the screen-reader walks of 176.22 are waived for release Run. No question holds a Story of this epic.
- Decision: 2026-12-26 — a Story that needs a person carries `hitl` and says in its Unknown line whom and what it waits for, as the ticket rules of `docs/how-to/plan-and-build-a-pyforge-product.md` ask. The ticket tool shows an approved Story with such a line as blocked until the line is cleared, which happens when its turn has come and the person has answered: through `bmad-agent-po`, with a line on this epic's memlog. Clearing it changes neither the description nor the Verify that the operator approved.
- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
