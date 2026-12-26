---
type: epic
title: "The trials before the Run stage (pyforge-pipeline-workbench; PPLWKB-CAP-1)"
parent: initiative-pyforge-steward
covers: [PPLWKB-CAP-1]
okrs: [OKR-5, OKR-10]
invariants: [INV-1, INV-4, INV-5, INV-17]
sources: [docs/dreams/pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: []
refined: true
risk: high
---

# The trials before the Run stage (pyforge-pipeline-workbench; PPLWKB-CAP-1)

## Description

The architecture spine rests on choices that nobody has tried: one container for each run, one door out of it, accounts that keep the service's parts apart, and a reference project that runs unchanged. This epic builds only the thin path (the root step, the supervisor, one door with its relay, the client's runner, the import of a file by command, and a command that signs in and calls operations, with no console), and puts it through the containment trial and the reference run. `E16` is built beside it, with the sign-in and registration that it needs (ruling 30; Epics 175 and 177). Nothing else of the product is built until both trials are read. The trials open release Run (PRD, *First, the trials*), and this epic is planned, approved and built with that release.

## Outcome

The operator reads, row by row, whether a Kedro run can be isolated on one machine and what it costs, before any later epic builds on it.

## OKRs

The PRD's rows as written, without their links. Each band stays a proposal until its figure has been measured (ruling 35).

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-5** Time to a true state | Longest time a run in the product's own container still shows `running` after its process is gone, counted while the service is up | No shared state exists | 5 min | 60 s | 15 s | Nightly test that kills processes; the administrator page | E01, E11 |
| **OKR-10** Estate pipelines | Pipelines of the reference project, out of 12, that run here with no change to their nodes and write the same outputs as on the host | 0 | 3 | 8 | 12 | Each pipeline run in both places against the same recorded answers of its outside sources, each release | E01, E19, E20 |

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-1 — No project code in the web process: This epic shall keep the rule as the PRD states it.
- INV-4 — Isolated runs: This epic shall keep the rule as the PRD states it.
- INV-5 — Limited runs: This epic shall keep the rule as the PRD states it.
- INV-17 — No silent calls: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copies of the parent's `PPLWKB-CAP` lines and a line marked as this epic's own, binds the epic to what its brackets name in the PRD, the spine, the design, the test design or a ruling, as it is stated there. Those words govern, except where a Note of this epic decides a `Source conflict:`, or marks a part as parked or not carried here. The line here names the part, and states none of its figures or conditions.

A Story that covers a line owes all of what governs for that line or named part, whether or not its checks name each condition. Where several Stories cover the same line, they owe it together, and the one that comes last in the order of the store owes whatever the others' checks do not show. Story 178.11 counts the numbered PRD lines of release Run against the tests and signed reviews at the end of that release. That count finds a line with nothing behind it, not a missed condition. For conditions, the review of the last covering Story is the check.

- PPLWKB-CAP-1: WHEN the trials end, the thin path shall give a pass or fail for each row of the containment trial and reference run. (E22, E01)
- E22-L01 (PRD `E22` line 1): This epic shall meet the line on root access and the accounts of the service as the PRD states it. ← PPLWKB-CAP-1, PPLWKB-CAP-2
- TRIAL-R01 (`pyforge-pipeline-workbench:AD-56`): This epic shall build the test lanes of the product's folder as the spine states them. ← PPLWKB-CAP-1
- TRIAL-R01.2 (`pyforge-pipeline-workbench:AD-1`, `pyforge-pipeline-workbench:AD-56`): This epic shall build a folder of the product that stands alone as the spine states it. ← PPLWKB-CAP-1
- TRIAL-R02 (`pyforge-pipeline-workbench:AD-4`, `pyforge-pipeline-workbench:AD-45`): This epic shall build the registry of operations and the chain of audit events as the spine states them. ← PPLWKB-CAP-1
- TRIAL-R03 (the spine, Before the first run, step 1, and What must be proved first; `pyforge-pipeline-workbench:AD-43`): This epic shall build the first administrator's account and the sign-in by command as the spine states them. ← PPLWKB-CAP-1
- TRIAL-R04 (the spine, Before the first run, steps 2, 4 to 6 and 8, and What must be proved first; PRD `E01` line 6): This epic shall build a project's registration, lists, marks and limits by command as the spine and the PRD state them. ← PPLWKB-CAP-1
- TRIAL-R05 (the spine, Run states; `pyforge-pipeline-workbench:AD-17`): This epic shall build the states of a run and the one function that moves it as the spine states them. ← PPLWKB-CAP-1
- TRIAL-R06 (`pyforge-pipeline-workbench:AD-8`, `pyforge-pipeline-workbench:AD-9`): This epic shall build the container, the slot and the limits of a job as the spine states them. ← PPLWKB-CAP-1
- TRIAL-R07 (`pyforge-pipeline-workbench:AD-9`, `pyforge-pipeline-workbench:AD-60`): This epic shall build the disk quotas that the kernel holds as the spine states them. ← PPLWKB-CAP-1
- TRIAL-R08 (`pyforge-pipeline-workbench:AD-10`, `pyforge-pipeline-workbench:AD-62`): This epic shall build the door of a job and the names of the files that cross it as the spine states them. ← PPLWKB-CAP-1
- TRIAL-R08.2 (`pyforge-pipeline-workbench:AD-11`): This epic shall build the hello of a job as the spine states it. ← PPLWKB-CAP-1
- TRIAL-R09 (`pyforge-pipeline-workbench:AD-10`): This epic shall build the relay for a job's connections as the spine states it. ← PPLWKB-CAP-1
- TRIAL-R10 (`pyforge-pipeline-workbench:AD-23`): This epic shall build the stored log of a container as the spine states it. ← PPLWKB-CAP-1
- TRIAL-R11 (`pyforge-pipeline-workbench:AD-46`, `pyforge-pipeline-workbench:AD-61`): This epic shall build the fetch of a commit and the keeping of its code as the spine states them. ← PPLWKB-CAP-1
- TRIAL-R12 (`pyforge-pipeline-workbench:AD-13`, `pyforge-pipeline-workbench:AD-61`): This epic shall build a project's environment and its keeping as the spine states them. ← PPLWKB-CAP-1
- TRIAL-R13 (`pyforge-pipeline-workbench:AD-6`, `pyforge-pipeline-workbench:AD-14`): This epic shall build the check job and its two documents as the spine states them. ← PPLWKB-CAP-1
- TRIAL-R14 (PRD `E19` line 1, by command; `pyforge-pipeline-workbench:AD-64`): This epic shall build the import of a file by command as the PRD and the spine state it. ← PPLWKB-CAP-1, PPLWKB-CAP-9
- TRIAL-R15 (`pyforge-pipeline-workbench:AD-15`, `pyforge-pipeline-workbench:AD-22`): This epic shall build the fixed request and the claim of a queued run as the spine states them. ← PPLWKB-CAP-1
- TRIAL-R15.2 (`pyforge-pipeline-workbench:AD-9`): This epic shall build the rule on free disk before a job starts as the spine states it. ← PPLWKB-CAP-1
- TRIAL-R16 (`pyforge-pipeline-workbench:AD-20`, `pyforge-pipeline-workbench:AD-28`, `pyforge-pipeline-workbench:AD-57`): This epic shall build the runner for an unchanged Kedro pipeline as the spine states it. ← PPLWKB-CAP-1
- TRIAL-R17 (`pyforge-pipeline-workbench:AD-21`, `pyforge-pipeline-workbench:AD-31`): This epic shall build the ways in and out of the classes of a dataset as the spine states them. ← PPLWKB-CAP-1
- TRIAL-R18 (the spine, Run states and Repair; `pyforge-pipeline-workbench:AD-17`): This epic shall build the end of a run and its repair as the spine states them. ← PPLWKB-CAP-1
- TRIAL-R18.2 (the spine, The reference run): This epic shall build the times that a run records as the spine states them. ← PPLWKB-CAP-1
- TRIAL-R19 (OKR-5): This epic shall take the figure of OKR-5 for a run that was killed as the PRD states it. ← PPLWKB-CAP-1
- TRIAL-R20 (test design, Hostile-project suite): This epic shall build the hostile-project suite as the test design states it. ← PPLWKB-CAP-1
- TRIAL-R21 (the spine, The containment trial, the row on what the id of a slot uses; `pyforge-pipeline-workbench:AD-9`): This epic shall try the row on what a job uses as the spine states it. ← PPLWKB-CAP-1
- TRIAL-R22 (OKR-10): This epic shall take the figure of OKR-10 for the pipeline of the reference run as the PRD states it. ← PPLWKB-CAP-1
- TRIAL-R23 (the spine, The containment trial; test design, The trials): This epic shall run and record the containment trial as the spine and the test design state it. ← PPLWKB-CAP-1
- TRIAL-R24 (the spine, The reference run; ruling 35): This epic shall run and record the reference run as the spine states it. ← PPLWKB-CAP-1
- TRIAL-R25 (the spine, What must be proved first): This epic shall act on each failed row of the two trials as the spine states it. ← PPLWKB-CAP-1
- TRIAL-R25.2 (this epic's own; ruling 55): WHEN a decision of the spine falls, the product owner shall write again each Story that rests on it before its build. ← PPLWKB-CAP-1
- TRIAL-R26 (the spine, The reference run, the row on the time from claim to first node): This epic shall act on the time from claim to first node as the spine states it. ← PPLWKB-CAP-1
- TRIAL-R27 (`pyforge-pipeline-workbench:AD-60`): This epic shall build the quotas of a door and of a log as the spine states them. ← PPLWKB-CAP-1
- TRIAL-R28 (`pyforge-pipeline-workbench:AD-2`, `pyforge-pipeline-workbench:AD-54`, `pyforge-pipeline-workbench:AD-59`): This epic shall build the units of the service and the accounts that they start under as the spine states them. ← PPLWKB-CAP-1
- TRIAL-R29 (test design, NFR Test Coverage Plan, the row *Security: supply*; gate `QG-007`): This epic shall build the scans of the product's code, lock and files as the test design states them. ← PPLWKB-CAP-1
- TRIAL-R30 (ruling 48; test design, QA Infrastructure Setup, the installed machine): This epic shall set up the disposable virtual machine as the ruling and the test design state it. ← PPLWKB-CAP-1
- TRIAL-R31 (this epic's own; ruling 113): WHEN a signed record stands in the product's folder, the folder's check shall report its completeness, its author and any open failure. ← PPLWKB-CAP-1

## Done when

- Every row of the containment trial stands recorded as pass or fail on the two hosts that the spine names, the estate's workstation and a virtual machine of 4 processors and 16 GB, except the row on Kedro-Viz, with the measurement and the settings of the host beside it (gate `QG-008`; INV-4, INV-5, INV-17). A host with SELinux is neither of them, and counts as untested until the trial has passed on one. On the workstation a row that reads the host, reaches for other hosts, fills a disk, floods or forks stands as not run there, in place of pass or fail (rulings 77 and 78), and so does a row that ignores a stop, by the lead session's instruction of 2026-12-25, which is no ruling.
- The trial has said whether the run engine can read how much disk a run uses, and PRD `E01` line 6 and its run states hold the answer.
- `seed_gaps` has gone from the request to a closed record, and its outputs equal those of a run on the host against the same recorded answers, or each difference has a cause (OKR-10).
- The time from claim to first node stands recorded for 20 warm runs. At 10 seconds or less at the 95th percentile the spine's bar is met; over 60 seconds, ruling 10 goes back to the operator. The disk that the reference run uses stands recorded, and sets the disk size of the reference machine (ruling 35).
- Each failed row names the decision that falls and what takes its place. The spine has been changed to match, and each Story that rests on that decision has been written again, and the row has been run again and passes, or its gate allows the miss, before Epic 176 and lines 2, 3, 7, 13 and 14 of `E22` (Epic 175) are built (gate `QG-008`).
- After the root step no process of the product runs as root, each container belongs to the account for runs, none of the six accounts can read a secret of another, and each account opens only what its row of the access table allows (`E22` line 1).

## Boundaries

- Non-goal: the store trial, which comes before `E04`; the row on Kedro-Viz and the proof of node states under Kedro's runners, which come before the Watch stage.
- Non-goal: a console, an installer for others, or any setting placed by hand that the design says the product makes.
- Touch point: `pyforge-atlas` — its pipeline `seed_gaps` is the reference run; owner: atlas.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, PPLWKB-CAP-1
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section What must be proved first, and section The reference project
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section The trials: pass line, fail line, what falls
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-architecture.md, section BLOCKERS
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Scope and non-goals, the row Run, and section What the estate's own project needs first

## Notes

- Decision: 2026-12-24 — this epic is not in the PRD's epic map. The spine puts its trials before the first build, so they get an epic of their own; the rest of the stage follows the map as written.
- Decision: 2026-12-25 — Epics 175 and 177 no longer wait for this epic as wholes, because `E16` is built beside the thin path (ruling 30); `E01`, `E19` and lines 2, 3, 7, 13 and 14 of `E22` still wait. Rulings 39 and 40 keep the design that the trials test: the product's own run engine, with a container for each run.
- Decision: 2026-12-25, later the same day — the trials run by hand, on the estate's workstation and on a local virtual machine, and their results are kept as files (rulings 48 and 59). The runner of ruling 48 waits until the product's folder has a private repository, because this repository is public. The reference project is `pyforge-atlas` (ruling 51). The thin path opens the product's folder in this repository, with a lock of its own (rulings 49 and 57; `pyforge-pipeline-workbench:AD-56`). This epic is cut into Stories now, as the four others are (ruling 55). It stands first in the build order, so it owns the first form of the sign-in, which Epic 175 shares, and of the client package, which Epics 176 and 177 share.
- Decision: 2026-12-25, after ruling 60 — the condition that the line above gives for the runner is open again. Ruling 59 has it come when the product's folder has a private repository, and ruling 60 gives the product no repository of its own. The lead session reads that as changing the condition, and no ruling says what replaces it. The operator decides that, and until then the trials run by hand, and their results are kept as files. The question is on the parent's ticket. A self-hosted runner must never take pull requests of the public repository, because they carry untrusted code.
- Decision: 2026-12-25 — no Story of this epic waits for a name. The product's package, its folder and its command (rulings 65 to 67), the client's package, both import names and which package brings the command (ruling 71) are ruled, and the Stories carry them. The trademark search for the product's name is due before release Run publishes anything (rulings 70 and 111); it holds Story 178.16 alone, and no Story of this epic.
- Decision: 2026-12-25 — ruling 83 settles what ends a run at two of its limits, on which PRD `E01` line 6 and `pyforge-pipeline-workbench:AD-9` differed. At its process limit the kernel refuses the new process, and the supervisor, which reads the count of refusals every 5 seconds, stops the run by the limit's name. At its processor limit nothing stops it: it is slowed down, and the time limit ends it if it then takes too long. PRD 1.14.0 and spine 1.6.0 say so.
- Source conflict: INV-30 asks each refusal for one next act, and `pyforge-pipeline-workbench:AD-21` has the refusal of an input without a version offer two answers, to import a file or to mark a cache.
- Decision: 2026-12-25 — the test design had a fetch of another project's commit refused without a credential, and the PRD gives private repositories and their credentials to `E20`, in release Watch. The row of the containment trial now asks what release Run can show: a second project gets a fetch of its own and no byte of the first one's archive (`pyforge-pipeline-workbench:AD-61`).
- Decision: 2026-12-25 — a case or a row that fills a disk, floods, forks, reads the host or reaches for other hosts runs on the disposable virtual machine alone, in a lane and in the trial, and never on the workstation (rulings 77 and 78). The trial's file gives such a row as not run there. The spine and the test design say the same since. A case that kills, ignores a stop, writes outside its folder, uses a folder of the host or takes a prerequisite away runs there alone too: that is the lead session's instruction of 2026-12-25 and no ruling. Where a Story's `verify` still says "until the operator says otherwise (the Notes of Epic 174)", this line is what it means.
- Decision: 2026-12-25 — in each other conflict that these Notes name, the entries follow the PRD, and a ruling where one speaks. This is the product owner's reading; whoever keeps the other document brings it into line, or says why not.
- Not carried here: 2026-12-25 — of the hostile suite, `cancel-ignore` comes with 176.9. The thin path builds no `hook-flood`, secret case, `form-values`, `markup` or `viewer`: their parts come with `E16`, `E20`, `E03` and `E02`. The class for rows comes with `E04`, and an attached folder with 176.15.
- Not carried here: two writers of one carried dataset (178.6), the backup and the upgrade without root of line 1 of `E22` (`E21`), the sealing of a version when its node is done (178.1), the projects' turns in the short lane (176.13), the parameters' schemas (`E03`), what a reader of a log sees, the setting for local packages that need installing and the change of a quota by an administrator.
- Decision: 2026-12-25 — Story 174.32, new, sets up the virtual machine of the trials and marks it disposable. The work stays steward's (`test-design-qa.md`, the table of *Implementation Planning Handoff*), and the operator does what needs root. Until now it stood on no board. Story 174.2 is the first to use the machine and waits for it.
- Decision: 2026-12-25 — the spine takes the six testability seams as one decision, `pyforge-pipeline-workbench:AD-72` (ruling 81). The Story that first needs a seam builds its first form, which is the product owner's reading. The load seeder comes with Story 178.12 (ruling 76). The hosts are settled (rulings 48 and 59). The table of which account may open which folder and socket falls to `E22`, and the containment trial needs it first (`pyforge-pipeline-workbench:AD-59`; test design, improvement 4).
- Waits on two acts of the operator before the code of Story 174.1 is pushed because: this repository's private vulnerability reporting has to be on when the first code is public, and it was not on when ruling 72 was given; and the check of INV-23 runs as a pre-push hook before each push from the operator's machine, once the operator has written its list of names (rulings 73, 75 and 108). A session writes the script outside this repository. Every push from that machine runs it, an agent session's too, and a pull request that anyone else made waits for the operator's own run (ruling 108). What starts the product's tests and which test environments its lock carries are ruled (74), and Story 174.1 builds both.
- Decision: 2026-12-25, later the same day — this epic is cut into Stories. A Story is one part of the thin path that a check can see, and not a whole journey; the two trials are spikes, because a measurement is their outcome. Story 174.30 reads the trials, and each Story that waits for them reaches it through its `after`. `E22-L01` stands here, and so does the import by command (`TRIAL-R14`), because an id is covered by a Story of the epic that holds its line. Neither PPLWKB-CAP-2 nor PPLWKB-CAP-9, which these two lines serve as well, can read shipped before them: the last Stories that cover either wait for 174.30. The risk stays high, as that of its Stories.
- Decision: 2026-12-25, after the operator's list for release Run — rulings 75 to 107 answer each question that held a Story of this epic, but one: 174.1 asks whether the script of ruling 73 also runs before a push that an agent or another person makes. The reference project keeps DuckDB 2.0.1 with Ibis 12.0.0 (ruling 104). Until the reference run answers it, ruling 98 says which fields of a catalog entry count as its path.
- Decision: 2026-12-25, after ruling 108 — no question holds a Story of this epic. The script of ruling 73 is to be installed as a pre-push hook on the operator's machine, which answers what 174.1 asked, except for a push from a cloud session: the Notes of steward's ticket keep that question.
- Decision: 2026-12-25, after five reviews of release Run — three Stories are new. 174.31 builds the scans that gate `QG-007` asks for, 174.32 sets up the disposable virtual machine, and 174.33 builds the command that checks a signed record (ruling 113). The files of both trials stand in `evidence/trials/` of the product's folder, because the product's commands read nothing outside it (`pyforge-pipeline-workbench:AD-56`). `pixi run test`, which 174.1 makes, is the command that every Story of release Run names.
- Decision: 2026-12-26 — a Story that needs a person carries `hitl` and says in its Unknown line whom and what it waits for, as the ticket rules of `docs/how-to/plan-and-build-a-pyforge-product.md` ask. The ticket tool shows an approved Story with such a line as blocked until the line is cleared, which happens when its turn has come and the person has answered: through `bmad-agent-po`, with a line on this epic's memlog. Clearing it changes neither the description nor the Verify that the operator approved.
- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
