# Staged EGM review of the django-kedro PRD and spine, 2026-12-24

This is the record of two reviews that followed the staged protocol of the Elephant-Goldfish Model plugin,
`egm@egm` version 0.2.0. It replaces nothing: the ad hoc pass of the same day keeps its own record,
[review-egm-lenses-2026-12-24.md](review-egm-lenses-2026-12-24.md). The findings themselves, 106 on the PRD and 98
on the spine, are in the stage reports. Those reports are execution output and are not tracked: they stand in two
folders, `django-kedro-prd-2026-12-24` and `django-kedro-spine-2026-12-24`, under steward's Tier-3
`implementation-artifacts/egm/`. This page says what ran, what the operator decided, what changed, and what is
still owed.

## What ran

| | PRD | Spine |
|---|---|---|
| Target | `prd-django-kedro-2026-12-23.md`, version 1.6.0, 1,766 lines | `arch-spine-django-kedro-2026-12-23.md`, 1,522 lines |
| Context given to the reviewers | The eight files that the target links; none of its 29 web links | The five files that the target links |
| Stage 5, zoom-out and inventive catalyst | 0 Blocker, 15 Major, 6 Nit | 0 Blocker, 10 Major, 10 Nit |
| Stage 6, comprehension | 0 Blocker, 14 Major, 8 Nit | 0 Blocker, 10 Major, 9 Nit |
| Stage 7, design, structural and style | 2 Blocker, 21 Major, 35 Nit | 3 Blocker, 30 Major, 20 Nit |
| Stage 8, a second zoom-out, new findings only | 0 Blocker, 3 Major, 2 Nit | 0 Blocker, 2 Major, 4 Nit |
| All findings, as raised | 2 Blocker, 53 Major, 51 Nit: 106 | 3 Blocker, 52 Major, 43 Nit: 98 |

- The stages ran in order, one target at a time, with a checkpoint after each stage. After Stages 5, 6 and 7 the
  operator chose to go on, and after Stage 8 to conclude the review. No finding was resolved between stages, and
  neither target was edited during its review.
- Stage 9 did not run: neither target holds an implementation plan.
- Each reviewer was the plugin's own agent, started in a new context with the task fields that the plugin names
  and nothing else. Fourteen reviewer runs, none failed, none repeated.
- The comprehension reviewer was given no context file and no standard, on purpose: that stage tests whether
  the document stands alone.
- Two reviewers say that they also opened a tracked file that was not given to them: the PRD's style reviewer
  read part of one research digest, and the spine's first zoom-out reviewer the first lines of an earlier review
  of the spine.
- One departure from the plugin's defaults: each reviewer ran on a smaller model than the lead session's, by the
  operator's standing rule on the cost of subagents.
- The PRD's two Blockers are one issue raised by two reviewers: the document had no section on alternatives.

## The PRD: what was decided

The plugin's resolve step classed all 106 findings: 98 with a proposed fix, 7 declined, 1 contested, none
escalated. A subagent drafted the classes and the exact edits, and the lead session checked them against the
target. Upstream recommends that the session which wrote the document resolves it; the PRD was written by a
specialist subagent, so no such session existed.

1. **Twelve decisions.** The findings left twelve questions that only the operator could answer. The operator
   took them one at a time. They are rulings 27 to 38 of the
   [Dream](../../../../../../docs/dreams/django-kedro.md#operator-rulings-2026-12-23).
2. **Each fix and the contest, in turn.** The operator then ruled one by one on every finding that had a
   proposed fix or a contest, as 87 items (a finding that repeats another went with it). All 86 items with a proposed fix were accepted, which covers the 98 findings
   classed for a fix, and the one contest was agreed. Nothing was skipped.
3. **The edits.** All 154 edits were applied in one pass. The PRD is now version 1.7.0. It had 2,001 lines after the edits, and has 2,005 after the corrections
   named below.
   Eleven epics gained 18 numbered lines between them: `E22` 1, `E16` 4, `E19` 1, `E03` 1, `E21` 3, `E05` 1,
   `E07` 1, `E08` 2, `E06` 2, `E09` 1, `E10` 1. These are lines of the PRD, not requirement lines of steward's
   ticket. The 31 invariants, the 14 OKRs and the 33 epics keep their numbers and their order.

Three edits say more than the ruling they carry. Each was put to the operator as such, and accepted:

- Ruling 28 holds the parts page "until the first part that a team chooses". The PRD adds that, in its
  recommended order, that part is the agent door (`E10`).
- Ruling 35 keeps the OKR bands proposals until measured. The PRD therefore no longer lets open bands hold up
  the Spec's readiness: the row falls due at the first release that a band grades.
- No question named the offline half of `E06`. The PRD says that ruling 11 keeps it.

The contested finding, `catalyst-2`, asked that a run reserve its observed peak of memory in place of its limit.
The PRD does not change: the limit is a setting for each project, and a reservation by peak could end a run that
is inside its own limit.

Seven Nits were declined in the draft and were not put to the operator one by one. Any of them can be reopened.

| Finding | Why no edit |
|---|---|
| `zoom-out-13` | The retention period that it would cut is the other half of INV-16 |
| `catalyst-7` | It details a road to the public that the operator has not chosen yet |
| `design-1-19` | The run page already names each host a run could not reach; a mark on the version is left to whoever slices `E19` |
| `style-1-9`, `style-1-19` | The BMAD template for a PRD asks for the line in question |
| `style-1-26` | The words are the Dream's and the design's, and other documents use the epic's title |
| `s8-4` | The line adds a test of a mechanism that INV-6 needs anyway |

## Corrections after an independent review

Before this change was pushed, two reviewers who had not written it read the result. One read the applied PRD and
found eleven errors of reference. Ten were corrected. Each correction changes a sentence that the operator had
accepted, so each is listed here.

| Where in the PRD | What was wrong | Now |
|---|---|---|
| Later, "No epic yet" | It cited `E18`, line 3 for a notice when a timed run fails, which that line does not give. It listed the MLflow run id as having no epic, while `E08`, line 6 holds it. The operator had accepted that listing | Says what the console shows. The run id still waits for a user, and the sentence points to the held line |
| Alternatives, a virtual machine; Risks, an escape from a container | Said that the spine keeps a virtual machine as the way back if the containment trial fails. The spine names it as the last fallback for one row of that trial. The risk row said that a failed trial ships the record alone, and left out the spine's fallbacks | Says so. The risk row adds "and no fallback that the spine names holds" |
| The release table, Run | The gate excepted `E16` only. The thin path is also built before the trials are read | Names the thin path |
| First, the trials | Cited the upload of `E19`, line 1 for a path "with no console" | Adds "by command and without its page" |
| Settled rows; Assumptions | The order of the first release stood as settled, without the caveat of ruling 37 | The caveat is added in both |
| `E22`, line 14; `E01`, line 17; What has a flag | A citation of the spine stood beside more than the decision says (django-kedro:AD-44, django-kedro:AD-47, django-kedro:AD-5) | Each citation stands beside what its decision states |
| What has a flag | Cited INV-26 for a refusal that INV-20 gives | Cites both |
| Alternatives, record first | Read as if the first release had an approval to give up | Says that the words are the stress test's and that the approval comes with `E09` |
| `E07` | Its line 2 needs `E05`, line 11, and neither its "Needs" nor the diagram named `E05` | Both do |

One finding is left for the product owner. Two duties have no numbered line in any epic: choosing the pipelines of
the reference set (OKR-4), and `uv.lock` before release Prove ends. A new numbered line is a new requirement, and
none was added here.

The second reviewer read the Dream and this record against the stage reports and the operator's answers, and
found fourteen errors, two of them Major and both in this record. All were corrected before the push. Both
reviewers then read the corrections and passed them, with six smaller points that were also corrected.

## New commitments that come from no file

The resolve report names these as values and rules that the draft proposed and no file held. Each is marked
*proposed* in the PRD, and each is a commitment now that the edits are in: a backup each day, where an administrator has named a place
for backups; a restore within 4 hours; a forecast of one year of disk as the sign to evict environments; a parameter that a project names as
sensitive is sent by name only and refused in the form; a run called `lost` that reports later keeps its state,
with the later report beside it; the date for the comparison of the two alternatives (the first code of the
thin path); and the date by which a band is agreed.

## The spine: nothing decided yet

The spine's 98 findings are open. The resolve step has not run on it, and it is unedited. Its three Blockers, as
the reviewers raised them: a taken-over web process can reach project secrets through imported files and
settings that are not sealed (a reading of the design; the reviewer tested nothing); the evaluation of
alternatives is incomplete and has no section of its own; and "It needs no change to a node or a catalog entry"
is stated as a fact before anything is built.

## What other files owe

The edits stayed inside the PRD. These files still say what they said before rulings 27 to 38, and before the
PRD changed.

| File | Owner | What is needed |
|---|---|---|
| The spine | Architect | Let `E16`, with the sign-in and registration it needs, be built beside the thin path, and say which parts of `E22` those are (ruling 30). Compare the estate's Dagster translation behind a sign-in, and a virtual machine for each run, with the plan (ruling 37). Move from Kedro 1.6.0 to 1.9.0 and later, with `pixi.lock` from Run and `uv.lock` before Prove ends (ruling 33), and drop "a team's own server may be 16 or 17" from django-kedro:AD-58 until `E11`. Cite rulings 31, 32 and 34 where a choice is no longer the draft's, and close its open questions on six accounts and on the thin path. Run the load test at the estate's own load until Prove, and size the reference machine's disk from the reference run (ruling 35). Narrow local accounts to one, and note in the test of django-kedro:AD-4 that people without a grant come from the test suite until `E05` (ruling 29). Drop the rows of its table of differences that the PRD now agrees with |
| The spine | Architect | Decide what the PRD could only propose: whether a closed record can take a late report; the rule for sensitive parameters; what makes the daily backup, and the time to restore; the published fingerprint, former keys and the release key; a date for blanking a value that fits ruling 38; whether a parameter's description travels with its type. In its deferred decisions, move the fingerprint of an outside file from `E08` to `E07` and add the agent's own credential to the row on `E10`. Under *How the design meets the OKRs*, correct the source of OKR-11, which names the record alone |
| The design, `EXPERIENCE.md` and `ux-system-django-kedro.md` | Designer | Hold the parts page and its sketches (ruling 28), say whether the page *What is on here* and the parts named at the foot of every page wait with it, and change the eighth task for outside people, which needs that page. Answer its open question on the timer and the parts page: the timer belongs to the first release, and the page is held. Show one account until `E05` (ruling 29). Rename the button "Replay exactly". Add places for a person's tokens, a project's reporting tokens, a timer that missed a time, and a `lost` run that reported later |
| The stress test | Product manager | Point its open question "by hook or by OpenLineage" to the PRD's decision row |
| The test design | Test architect | Scenarios for the 18 new lines and the changed lines of `E22`; none for the held lines `E17` 2 and `E08` 6; accounts and grants that the suite makes for Run and Watch; Kedro 1.9.0 in place of 1.6.0; a change to the gate `QG-010`, which measures at the reference load in Watch, since that load applies from Prove (ruling 35) |
| Steward's ticket | Product owner | Read its open questions on `django-kedro` again: several are answered, the OKR bands no longer hold the unit back, and the date on personal data moves to before release Run ships kept files (ruling 38). Its source line names rulings 1 to 26. No change to a requirement line follows from this review |
| The trials epic and the four Run epics | Product owner | The trials epic says that nothing else is built until both trials are read, and the order of the epics puts `E22` after the trials and `E16` after `E22`: both go against ruling 30. The epic of `E22` still invites people to local accounts (ruling 29). The counts of numbered lines and the copied OKR rows are stale |

## What was not checked

- Two of the web links that the edits add were opened on 2026-12-24, the Airflow and Argo Workflows pages on
  sign-in; both load and say what the PRD says of them. No other web link was opened.
- Nothing was run. That the newest `kedro-mcp` does not import is taken from the Dream's log and the library
  catalog.
- The lead session read in full the edits that carry a ruling, the new section on alternatives and the contest.
  It checked every edit by machine (each replaced text stood exactly once, no two edits overlapped, every
  local link and table still holds) and did not read each remaining edit word by word before the operator
  ruled on it.
