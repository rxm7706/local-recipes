# Outcomes of the first review of the spine, 2026-12-25

[The first review](review-architecture-2026-12-24.md) read the spine's first version and gave 37 findings, 6 of them
blockers. It left no outcome beside them. This page adds one for each. The review of the spine that followed the staged
protocol keeps [its own record](review-egm-staged-2026-12-24.md), with what became of its 98 findings.

## What was read

- The spine, version 1.7.0: the components, the run states and repair, the threat model, the decisions that this page names,
  the trials, the capacity and the deferred decisions.
- The PRD, version 1.15.0, and the test design's traceability table, where an outcome names them.
- Each phrase that an outcome rests on was looked up in the changed text by a script, and each was found. Nothing was run:
  no code of the product exists.

**Answered**: the text now holds what the finding asked for, at the place named. **Ruled**: the operator decided it, with
that ruling. **Kept**: the text stays, for the reason given. **Open**: nobody has answered it, and the row says who does.

| Finding | Severity | Outcome | Where, or why |
|---|---|---|---|
| A-1 | Blocker | Answered | Six accounts, one for each component but the runner, with a table of who may open what (`pyforge-pipeline-workbench:AD-59`, ruling 34). What a taken-over component gives is said once, and ruling 41 accepts it for the first release. |
| A-2 | Blocker | Answered | Every kept result belongs to one project, and each key names it (`pyforge-pipeline-workbench:AD-61`, `pyforge-pipeline-workbench:AD-13`). |
| A-3 | Blocker | Answered | `pyforge-pipeline-workbench:AD-21` puts each dataset in the first class that fits, and the table of the reference project says where each of its inputs falls. A dataset that the pipeline also writes no longer counts as the commit's own file (this change). |
| A-4 | Blocker | Answered | The runner program itself says that the pipeline ended, so a project's logger decides nothing (`pyforge-pipeline-workbench:AD-20`, `pyforge-pipeline-workbench:AD-31`). |
| A-5 | Blocker | Answered | `pyforge-pipeline-workbench:AD-60`: a quota for all that crosses a door, a hook or the log, and a floor for the disk. |
| A-6 | Blocker | Answered | Carried versions are fixed when the run is claimed, and two runs that write one never go on together (`pyforge-pipeline-workbench:AD-15`, `pyforge-pipeline-workbench:AD-22`; PRD `E19`, line 3). |
| A-7 | Major | Ruled | Ruling 41 accepts the loss for the first release. Secrets are sealed to the address they were entered for (`pyforge-pipeline-workbench:AD-12`), and the guide publishes the rest. |
| A-8 | Major | Answered | The check compares the catalog with and without the values and refuses any difference, with two named exceptions (`pyforge-pipeline-workbench:AD-16`). |
| A-9 | Major | Answered | `pyforge-pipeline-workbench:AD-12` gives a project's secrets to a `run` job and the git credential to a `fetch` job; any other job gets an empty entry. |
| A-10 | Major | Ruled | Ruling 23: only a branch that the project lists may run (`pyforge-pipeline-workbench:AD-46`). |
| A-11 | Major | Ruled | Ruling 23: registering a project is a granted right (`pyforge-pipeline-workbench:AD-44`). |
| A-12 | Major | Answered | Viewers have a host name of their own, and `web` drops cookies in both directions there (`pyforge-pipeline-workbench:AD-52`). What such a page can still send is on the published list. |
| A-13 | Major | Answered | Files leave a job through its door under checked names, and no service process opens a job's volume (`pyforge-pipeline-workbench:AD-62`). |
| A-14 | Major | Answered | `web` hosts the timer, because it alone may ask the identity provider (`pyforge-pipeline-workbench:AD-25`). |
| A-15 | Major | Answered | Local packages that the lock names by path are not installed: the runner puts their folders on the import path (`pyforge-pipeline-workbench:AD-13`). |
| A-16 | Major | Answered | All jobs share one id mapping, so one copy of an image is enough; the containment trial measures it (`pyforge-pipeline-workbench:AD-8`). |
| A-17 | Major | Answered | Under Dagster the hook reports a node as done once each output that the catalog names was saved (`pyforge-pipeline-workbench:AD-27`). |
| A-18 | Major | Answered | The trials set nothing by hand that the product is meant to make. Both run on the thin path, one of the runs with Kedro's logger at `WARNING`. |
| A-19 | Major | Answered | A short lane of its own for `fetch`, `check`, `compare` and `export` jobs, and a request above the budget is refused (`pyforge-pipeline-workbench:AD-22`). |
| A-20 | Major | Answered | *Capacity* states the figures, and one browser holds four streams at most (`pyforge-pipeline-workbench:AD-24`). Nobody has measured them; the reference run gives the first. |
| A-21 | Major | Answered | A `compare` job compares two versions (`pyforge-pipeline-workbench:AD-63`). |
| A-22 | Major | Answered | `pyforge-pipeline-workbench:AD-65` holds health, retention and the forecast; `pyforge-pipeline-workbench:AD-55` says what a backup holds and what a replay after a restore needs. |
| A-23 | Major | Answered | The manifest is signed in the format of `ssh-keygen -Y sign` (`pyforge-pipeline-workbench:AD-50`). |
| A-24 | Major | Answered | An import accepts one way in, a sign-in confirmed in the last 10 minutes, and no token (`pyforge-pipeline-workbench:AD-64`). |
| A-25 | Major | Ruled | Rulings 73, 75 and 108: the check runs as a hook on the operator's machine, and neither it nor its list stands in the repository. |
| A-26 | Minor | Answered | The container lets an ordinary user bind low ports (`pyforge-pipeline-workbench:AD-10`). |
| A-27 | Minor | Answered | Only two accounts can enter the folder's parent, and the socket admits any user, because the job's user is in no host group (`pyforge-pipeline-workbench:AD-10`). |
| A-28 | Minor | Answered | No project code starts before the gateway has acknowledged the hello (`pyforge-pipeline-workbench:AD-11`). |
| A-29 | Minor | Answered | The supervisor checks grant, branch, address and hosts again at the claim (`pyforge-pipeline-workbench:AD-15`). |
| A-30 | Minor | Answered | `pyforge-pipeline-workbench:AD-33` fixes the words for not-a-number and infinity, and refuses what cannot be stored, by the column's name. |
| A-31 | Minor | Answered | An SSH host is listed with its host keys (`pyforge-pipeline-workbench:AD-46`). A credential for a private index is a deferred row, for `E20`. |
| A-32 | Minor | Answered | Every job mounts the current release's copy read-only, and the record names its version and digest (`pyforge-pipeline-workbench:AD-28`). |
| A-33 | Minor | Answered | Both decisions are later releases. The backup is told to leave unlogged data out (`pyforge-pipeline-workbench:AD-41`), and the gateway alone opens a session's folder, so no volume is shared (`pyforge-pipeline-workbench:AD-39`). |
| A-34 | Minor | Answered | The one local account has a second factor and a command that makes a new code for it (`pyforge-pipeline-workbench:AD-43`; rulings 87 and 88), and the two sentences that contradicted the group check are gone. Which kind of second factor is a row under *Open questions* now. |
| A-35 | Minor | Answered | The later decisions stand in a section of their own, *Decisions for later releases*, and each names the releases that it binds. |
| A-36 | Minor | Answered | The claims are gone from the text; the test design's appendix gives for each finding of the PRD's review and of this one the scenario that holds it. |
| A-37 | Minor | Answered | Neither phrase stands in the text any more. |

No finding of that review is open. Its five questions for the operator are answered by rulings 12, 22 to 24, 34 and 41, and by
`pyforge-pipeline-workbench:AD-52`.
