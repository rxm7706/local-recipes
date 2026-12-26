# Staged EGM review of the pyforge-pipeline-workbench PRD and spine, 2026-12-24

This is the record of two reviews that followed the staged protocol of the Elephant-Goldfish Model plugin,
`egm@egm` version 0.2.0. It replaces nothing: the ad hoc pass of the same day keeps its own record,
[review-egm-lenses-2026-12-24.md](review-egm-lenses-2026-12-24.md). The findings themselves, 106 on the PRD and 98
on the spine, are in the stage reports. Those reports are execution output and are not tracked: they stand in two
folders, `pyforge-pipeline-workbench-prd-2026-12-24` and `pyforge-pipeline-workbench-spine-2026-12-24`, under steward's Tier-3
`implementation-artifacts/egm/`. This page says what ran, what the operator decided, what changed, and what is
still owed.

## What ran

| | PRD | Spine |
|---|---|---|
| Target | `prd-pyforge-pipeline-workbench-2026-12-23.md`, version 1.6.0, 1,766 lines | `arch-spine-pyforge-pipeline-workbench-2026-12-23.md`, 1,522 lines |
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
   [Dream](../../../../../../docs/dreams/pyforge-pipeline-workbench.md#operator-rulings-2026-12-23).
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
| `E22`, line 14; `E01`, line 17; What has a flag | A citation of the spine stood beside more than the decision says (pyforge-pipeline-workbench:AD-44, pyforge-pipeline-workbench:AD-47, pyforge-pipeline-workbench:AD-5) | Each citation stands beside what its decision states |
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

## The spine: what was decided

The plugin's resolve step classed all 98 findings for a fix; none was contested, declined or escalated. A
subagent acting as the architect drafted the classes and the exact edits. Upstream recommends that the session
which wrote the document resolves it; the spine was written by a specialist subagent, so no such session existed.

1. **Reviewed before the operator saw it.** The PRD's accepted text had needed ten corrections after it was
   applied. So this time six reviewers who had not written the draft read the proposed text first, each with
   one scope: references to the PRD and the rulings; the spine against itself; facts about the libraries, read
   in the installed source; the security of the design; and whether each finding was answered (two reviewers).
   All six failed the first draft, with 21 Major findings between them. All passed at the fourth round. A fifth
   round fixed small points, and three of the reviewers then passed the revision for the operator's decisions.
2. **Two calls of the lead session,** which the operator could overrule and did not.
   - The proposed text follows the PRD as approved. The first draft added about fourteen refusals, waits or
     duties for users that no PRD line has. Most were dropped. Of the rest, some are rows in the spine's table
     of differences, and all are listed below under *What a user can meet*.
   - The claim that a taken-over web process reaches no project secret was withdrawn, not defended. Two drafts
     of walls that would make it true failed the security review, because each could be walked around. The
     spine now says once that whoever takes over the web process, the gateway, the account for runs or the
     database is assumed to get the secrets of every project that runs afterwards, and to be able to falsify a
     record. The walls between projects, between roles and around project code (ruling 10) stay as claims.
3. **Four decisions.** The operator took them one at a time. They are rulings 39 to 42 of the
   [Dream](../../../../../../docs/dreams/pyforge-pipeline-workbench.md#operator-rulings-2026-12-23).
4. **All edits together.** The operator then accepted all 182 edits in one step, and did not rule on the
   findings one by one. The spine is now version 1.1.0 and has 2,109 lines. Its 71 decisions keep their ids and
   their order.

How the three Blockers were answered: the false claim about a taken-over web process is withdrawn, and a list
says what the design does not protect; a new section, *Alternatives considered*, holds the comparison that
ruling 37 asked for; and the sentence "It needs no change to a node or a catalog entry" now states an intent
that the reference run tests.

Four statements of the earlier spine about the libraries were wrong and are corrected from the installed source
of Kedro 1.9.0 and `kedro-dagster` 0.8.1: Kedro picks the pipeline first and then resolves every credential of
the catalog; the client needs Python 3.11; a launch can change the parameter values of a step; and pipeline hooks
cannot be relied on under Dagster.

**Readings that go past a ruling's words.** They came in with the edits. The lead session showed the operator
the readings on rulings 40 and 42 and pointed to the full list; the operator then accepted the edits together.
None was confirmed one by one, and each can be struck.

- Ruling 30: the hook needs lines 4 to 6 and 8 to 12 of `E22`, and no container; a project is registered before
  anyone has fetched it; the web process itself calls a silent reported run `lost`.
- Rulings 28 and 24: until packages by others arrive (`E32`), the protocol of an extension point may change from
  release to release.
- Ruling 33: which epic reads `uv.lock` before release Prove ends is left to the product owner.
- Ruling 35: releases Run, Watch and Repeat are load-tested at the estate's own load.
- Rulings 36 and 38: if `E19` moves to release Watch, the date of ruling 38 stays before release Run ships.
- Ruling 38: the record's digest covers each field from release Run on, so that any remedy can still be built.
- Ruling 41: the first release assumes the loss and says so; the walls between projects, between roles and
  around project code are not touched.
- Ruling 40: the PRD's condition is kept. A run that needs over 60 seconds to its first node still brings
  ruling 10 back to the operator.
- Ruling 42: every run of a blocked commit that has not started is refused; one that already waits ends as
  `cancelled`; one that is going on is not stopped. An owner can lift a block. A block covers neither the commits
  built on the blocked one nor the versions that it already wrote.

**Where the spine departed from PRD 1.7.0.** Six places, each a row in the spine's table of differences. PRD
version 1.8.0 has taken all six over (see *The PRD catch-up* below):

| PRD line | What the spine says |
|---|---|
| `E01`, lines 6 and 15 | An administrator can raise a project's disk limit only up to a ceiling that the install sets, 50 GB (*proposed*), and a run with a raised limit waits until the whole ceiling is free. A limit that is neither the default nor the ceiling holds only if the containment trial finds a way to read what a job uses |
| `E01`, line 2 | A request with parameter values names a commit that the service has read, and no branch or tag |
| `E02`, line 10, and the check of INV-17 | The policy of a viewer's page blocks what the page loads. The page can still send what it shows elsewhere |
| `E03`, line 6 | An owner cannot name the type or the credentials of a dataset for a form |
| `E05`, line 11 | After a new repository address a commit runs again, in a replay too, only if a listed branch there holds it |
| `E05`, line 11 and `E07`, line 2 | From `E05` on an owner can block one commit, and every run of it is refused (ruling 42) |

**What stays open in the spine.** The operator decides again, before the product is offered to an outside team,
whether it needs a design against a taken-over component (ruling 41). How the supervisor learns what a job's
disk use is, and so whether a disk limit that is neither the default nor the ceiling can be held, is left to the
containment trial;
three ways that were written down in turn did not survive a reading of the installed tools.

**What a user can meet that no line of PRD 1.7.0 had.** *The PRD catch-up* below says which of them version 1.8.0
holds. The spine's decisions hold these rules, and the resolve
report lists them as new commitments. Each new value among them is marked *proposed* in the spine.

- A disk limit above the ceiling, or another number of files in a workspace, needs the root step again.
- A run of a project with a raised disk limit waits until the whole ceiling is free.
- A lowered disk limit, or one between the default and the ceiling, holds only if the containment trial finds a
  way to read what a job uses.
- A new environment cannot be built while the space set aside for environments is full.
- A job of another kind than a run also ends after the project's time limit, 1 hour by default.
- A fetch, check, compare or export job can wait behind slow jobs of other projects, each up to its time limit.
- An import made while a run carries the dataset is recorded, and the next run does not see it. To keep both,
  the owner puts the change into the run's version and imports the result.
- The API refuses a request with values before release Watch, and after that one that names a branch, a tag or
  a commit which the service has not read.
- A timer is refused, and paused after three starts, when its commit names one of its parameters as sensitive.
- An owner cannot name the type or the credentials of a dataset for a form.
- After a new repository address an owner enters the secrets again, and an earlier run can be replayed only if
  a listed branch at the new address holds its commit.
- From `E05` on, a replay, a timer or a request of a commit that an owner has blocked is refused (ruling 42).
- A restore needs the public half of the key that signs backups, and refuses a backup with another signature.

## The PRD catch-up, 2026-12-25

After the spine landed, the operator asked for the PRD's part of the list above. A subagent acting as the product
manager drafted exact edits, and three reviewers who had not written them read the proposed text before the
operator saw it: its match with the spine and the rulings, the PRD against itself, and its facts against the
installed source. The facts passed at once. The other two reviewers failed the first draft on five Major points
and passed the second.

The operator accepted all 47 edits together, the four optional ones included. The PRD is now version 1.8.0 and
has 2,073 lines. `E05` gains line 14, the block of a commit (ruling 42); `E01` gains lines 21 and 22, and `E20`
line 8. No other numbered line changes its number.

What the edits carry: the six departures of the spine; four corrected sentences of fact (the order in which
Kedro 1.9.0 resolves credentials, what the translators pass of a form's values, DuckDB and plain Parquet, one
link); what rulings 39 to 42 settle, with one open row for ruling 41; rows that were out of date; two citations.

Five points were put to the operator with the edits, and accepted with them as drafted. None was ruled on by
itself, and each can be changed.

- A second use of root. Ruling 22 says that the install uses root once. `E22`, line 1 now names a later use, for a
  disk ceiling above the one set at install, as the spine has it. The spine also uses root for an upgrade that
  changes a unit or an account and for a restore on a clean machine; the PRD does not name those.
- A rule in an earlier release. `E01`, line 16 now refuses a commit on an unlisted branch and lets an owner take a
  branch off the list, from release Run on. Before, only `E05`, line 11 in release Repeat had the rule, so that
  ruling 42's "until `E05` the one account can take the whole branch off the list" had nothing behind it when
  secrets arrive in release Watch.
- Who may change a project's repository address. Nothing was decided: no numbered line gives anyone the act.
- The open row for ruling 41 recommends nothing yet.
- The four optional edits were all taken: two refusals in `E01` (a request above the whole memory budget; a
  package that the lock names only as source, local packages by path excepted); in `E16`, line 5, silence counts
  while the service is up; in `E20`, secrets are entered again after a new repository address; and a decision row
  on what holds if the containment trial finds no way to read what a run uses.

Two questions of the drafter were answered by the lead session: `E05`, line 14 says what a block does not reach,
which is the spine's own text; and the decision on the look falls due with the first page of `E16`, which is the
lead session's answer alone.

Of the list *What a user can meet that no line of the PRD has*, the PRD now holds the disk ceiling and the wait
for it, the limit that depends on the trial, the request with values from release Watch on, the type and the
credentials of a form, the new repository address, and the blocked commit. It does not hold the others: another
number of files in a workspace, the full space for environments, the time limit of jobs that are not runs, the
wait in the short lane, an import while a run carries the dataset, the refusal of values before release Watch, a
timer whose parameter has become sensitive, and the signature check on a restore.

Not checked for the catch-up: nothing was run; `kedro-airflow` is not installed, so what the PRD says of it rests
on the knowledge base; the design's sketches were searched for words and not looked at.

## The neighbours catch-up, 2026-12-25

After the PRD caught up, the operator asked that the design, the test design and steward's ticket take rulings
27 to 42. Three subagents drafted, one as the designer, one as the test architect and one as the product owner.
The first two wrote exact edits. The third wrote a plan, because nobody edits by hand a requirement line of the
ticket or an entry of its memlog: the plan gave the final wording and the steps of the tooling. A reviewer who
had not written a draft read each one before the operator saw it. The design passed both readings. The test
design failed the first on three Major points, two checks that had lost their test case and a load test that two
gates did not ask for, and passed the second. The ticket plan failed the first on five Major points and passed
the second.

The operator accepted the three drafts together, with their authors' choices where a question was open. None of
those choices was ruled on by itself, and each can be changed.

- **The design**, 87 edits in three files. `ux-system-pyforge-pipeline-workbench.md` is version 1.1.0. It brings nine of the
  eleven points of the PRD's table of differences into line and keeps two things of its own, the word "Checked"
  for an observed fact and its five slots, as the spine names them. It holds back the parts page, and with it
  the page *What is on here* and the part names at the foot of every page (ruling 28), shows one account until
  `E05` (ruling 29), and has places for what this record had listed for it as new, the block of a commit among
  them (ruling 42).
- **The test design**, 223 edits in three files: 76 scenarios where there were 66, and 644 test cases where
  there were 560, the counts being the author's estimates as before. The reference load applies from release
  Prove on (ruling 35); the releases before it are measured at the estate's own load. One risk, R-045, moves
  from low to medium.
- **Steward's ticket**, 121 changes in ten files. The lead session appended the seven decisions first, with the
  product owner's memlog tool, then applied the 112 changes outside the memlog by script, from the plan's
  exact texts, and appended the two event entries last. One line joins, `PPLWKB-CAP-40`: "WHILE an owner's
  block stands on a commit, the service shall refuse every new run of it, a replay and a timer's run
  included." `PPLWKB-CAP-8` is reworded: each fact
  is marked "observed or reported", where it said "as reported". One Constraints line now lets `E16` be built
  beside the trials (ruling 30). Of 51 open questions on this unit, 13 leave, 15 change and 6 join, so 44 stand.
  The epic of `E16` moves before the epic of the run button, and the epic of `E22` is split by its lines: line 1
  is in the thin path, lines 4 to 6 and 8 to 12 are built beside it, and lines 2, 3, 7, 13 and 14 wait for the
  trials. The id map and the ledger hold the new line as they hold its siblings, with no ready marker and a
  defaulted mode.

The plan had four more changes, a new date and a dated section in each of steward's own PRD and architecture,
so that a check on dates would stay green. Both files took this date from another change before the plan was
applied, the check passes without the sections, and they were left out.

What was put to the operator with the drafts, and accepted as drafted:

- Ruling 28 names only the parts page. The design also holds back the page *What is on here* and the part names
  at the foot of every page, because they say the same facts.
- A session of a run that keeps no data ends 2 hours after the run, and no press moves that end (`E31`, line 1).
  Nobody has checked this against WCAG 2.2, rule 2.2.1.
- The design gives nobody a button to change a repository address, because no numbered line gives anyone the
  act.
- "The estate's own load" has no definition. The test design assumes the most projects, stored runs, open pages
  and live runs that the estate has had by then, with four saves at once.
- PostgreSQL 16 leaves the test lanes, because PRD 1.8.0 supports 17 only.
- The load test now starts in release Run, and its seeder belongs to `E03`, in release Watch. Nobody is named to
  build it in Run.
- Seven open questions leave the ticket on text of the PRD or the spine and not on a ruling, and two more on the
  design's new version. One promises a user less than one might expect: a secret inside a name that a project
  chose, such as a dataset's or a file's, is not masked.
- The ticket asks which epic reads `uv.lock` (ruling 33). Its author's pick is `E06`; no file says so, because
  the PRD has no numbered line for it yet.

Not checked for this catch-up: no test and no trial was run. The ticket's tooling and the estate's detectors
ran, and say that the tree is consistent, not that a sentence is true. The design's sketches were read as text
by a script and not looked at, and none was redrawn. Nobody has judged whether the design's new rows still read
well on a phone. In the test design, the older citations of rows that no edit touches were not opened one by
one. That steward's own PRD and architecture say nothing of this unit was searched by word and not read line by
line.

A reviewer who had not applied the changes read the result before it was pushed. It found the applied files
equal to the approved texts, but for the last clause of the last memlog entry, and failed the result on six
Major points, which are corrected here, five of them in this record's own wording. The sixth was a sentence of
the test design, which the operator had approved with the rest: `test-design-qa.md` said that the tests follow
the PRD where the design and the PRD differ on roles and on a silent reported run. Since the design's version
1.1.0 the two agree, and the sentence now says that. A second reading found one more Major point in this
record, the order in which the ticket's changes were made, and it is corrected above.

## The close-out, 2026-12-25

After the neighbours had caught up, the operator asked for the remaining open points to be closed, and then for
everything that must be settled before the first code. The answers are rulings 43 to 60 of the Dream. Rulings 43
to 55 and 57 to 59 were chosen from offered answers; rulings 56 and 60 are in the operator's own words.

**The documents.** A subagent drafted exact edits in three rounds, as the rulings came: 60 edits in eight files
for rulings 43 to 46, 65 in seven files for rulings 47 to 56, and 36 in five files for rulings 57 to 59. A
reviewer that had not written them read each round. Each round failed its first reading on one to three Major
points and was corrected, and the first two failed a second reading on one Major point each. No reviewer read a
round again after its last corrections, which were the reviewer's own wordings; the lead session read those. The
applied files equal the corrected copies. The PRD is version 1.9.0, the spine 1.2.0 and the design 1.2.0; the
stress test is 1.3.2. The test design has 77 scenarios and 652 test cases. The two rendered pages were built
again from the new text and looked at in a browser. The naming study gained a second round, because the operator
took none of the first round's words; no name is chosen.

**What the rulings changed.** The four stop rules are accepted, and the unit reads ready (ruling 43). An owner
may change a project's repository address, which is PRD `E01`, line 23 (ruling 44). The look is taken for the
first pages, and the operator looks again at the first real page of `E16` (ruling 47). The hook sends events of
the product's own, the reference project is `pyforge-atlas`, and root is used for four things after the install
(rulings 50 to 52). The Run epics are to be cut into Stories before the trials are read, with `[NAME]` in the
place of the name (rulings 55 and 56). The code is to be built in this repository, in one folder that every test
lane installs as a package, and the two trials run by hand (rulings 57 and 59). Ruling 45 gave the ledger rows
the mode `B-only`; ruling 57 changed that on the same day, and the rows read `A-only` with the expiry `flip`.
The mode `B-only` never stood on `main`.

**Steward's ticket.** A subagent acting as the product owner wrote a plan, and a reviewer read each of its four
versions. The first three failed, the second on a Blocker: three texts cited rulings 5 and 56 for a rule that no
ruling states. The fourth passed. The lead session then appended nine decisions to the memlog first and applied
the other edits by script. Three Constraints lines change, and no capability line joins or changes its wording.
The unit's open questions go from 44 to 42.

**The flag rule.** The estate's closed list of flag exemptions has a seventh value, `standalone-product` (ruling
58). It came through a Story of its own, doctor Story 89.8, which one subagent built test-first and another
reviewed: pass, with four Minor points, all taken. The guild's record 3.15 points to it.

**Checks.** The estate's detectors exit 0 on the commit that holds the ticket and on the commit that holds the
Story. The first full local gate was red on one lane, scribe's suite, because its PostgreSQL server was down
after a restart of the machine; the gate passed once the server was started. The pull request says which head
the last gate ran on.

What is not done, and why:

- Ruling 60, one monorepo with no repository of the product's own, stands in the Dream alone. The operator asked
  to see its edits as a list first; the table below names them.

- The Stories of the five Run epics. A map was drafted twice. Its first version, 84 Stories and 115 requirement
  lines, failed two reviews without a Blocker, on 15 and 9 Major points, among them requirement lines that drop
  a condition of their PRD line and a thin path that lacks two parts the trials need. The second version, 88
  Stories and 136 requirement lines, is not yet reviewed. It is to be applied after its review and the pattern
  below.

- The pattern that this product shares with a second one, the knowledge-pack tooling: the slot in the tree, the
  chain home, the id prefix, and how a product is released from the monorepo. Another session defines it, and
  the operator rules on it as one question.


What building in this repository opens, for the operator:

- This repository is public, so the code is public from its first commit. The check for names, files and
  credentials of the earlier private proof (INV-23) was to run before an export, and its list was never to be
  exported. There is no export step now, and the list cannot be tracked here. Due before the first code is
  committed.

- The address for security reports, a response time and the list of what isolation does not protect against fall
  due with the first code, unless the operator sets another date.

- The cutover contract calls the foundry private, permanently (`fnd:AD-14`), and the estate has a Constraint "No
  package fold and no tree copy". Ruling 60 makes the foundry the target-state monorepo and gives the product no
  repository of its own. Where the public source stands after the root of record moves, and how the folder gets
  there, is not decided.

- A self-hosted runner must not serve a public repository, so the trials run by hand until that changes.


Not checked for the close-out: no test and no trial of the product was run, since none of it is built. The lead
session did not read every edit word by word before applying it; it checked each by machine and read the last
diff of each round. The design's sketches were not redrawn. The wording of this section and of the Dream's log
entry was read by a reviewer before the change was pushed.

## Rulings 60 to 64 and the Stories, 2026-12-25

The close-out left two things undone: ruling 60 in the documents, and the Stories of the five Run epics. Both
waited for the pattern that this product shares with the estate's second product. The operator settled that pattern
the same day, in rulings 61 to 64. [Steward's record of the
pattern](../../../../../../docs/dreams/pyforge-steward.md#2026-12-25--a-product-is-built-here-stands-alone-and-moves-as-it-is)
holds the four answers and what the two planning sessions had agreed before them. This section says what followed,
and how it was checked. The close-out above stays as it was written.

**What the rulings changed.**

- Ruling 60: one monorepo, and no repository of the product's own. The PRD, the spine and the ticket's Constraints
  now say so. The question on a public repository of its own has left the ticket. Three texts of herald now have
  the product's public site built from the product's folder.
- Ruling 61: the plan stays a Spec unit under steward, and products get no tier. The question on a tier has left
  the PRD's open decisions and the ticket.
- Ruling 62: a release carries the tag `<slug>-YYYY.M.D`. No line of the ticket on this product had named a tag, so
  none changed. The PRD points to the ruling. Where the packages are published is a new question on the ticket.
- Ruling 63: this repository holds the public source until the cutover. The PRD, the spine and the ticket now say
  that the operator decides before the cutover where it stands afterwards.
- Ruling 64: the folder moves to the foundry as it is. The spine says so, and the ticket's non-goal on a package
  fold and the rules of the ledger's modes name the exception. Which mode and which expiry the unit's ledger rows
  take at the cutover is still a question to the operator.

**What the estate's own runner waits for is open, and the operator decides it.** Ruling 59 has that runner come
when the product's folder has a private repository, and ruling 60 gives the product no repository of its own. The
first draft of the edits concluded that the runner waits until the folder has moved to the foundry. An independent
review refused that conclusion. The answer that the operator chose for ruling 59 reads "By hand until private
home"; ruling 60 names no replacement; and ruling 64 says how the folder moves, not when. So the spine, the test
design and the ticket ask the question and do not answer it. Until it is answered the trials run by hand.

**The documents.** 29 edits were drafted in five files: the PRD, the spine, two files of the test design and the
Dream. An independent reviewer read them twice. The first reading failed on 4 Major and 9 Minor points. The second
failed on 1 Major and 2 Minor points, and the Major was the table at the end of this record, which still described
the state before the change. All of them were taken, the table with this section. The corrections brought in a
sixth document, the stress test, with its rendered page. The PRD is version 1.10.0, the spine 1.3.0 and the stress
test 1.3.3. The design stays at 1.2.0.

**How the Stories were made.** The close-out says that nobody had reviewed the second version of the map and of its
requirement lines. Two reviews then failed it without a Blocker, on 2 Major points each. The corrected third
version went to five writers, one for each epic, with no further reading first. The product owner merged their 88
Stories, changed 72 of them and settled the gaps between the epics, which added one Story. Independent reviewers then
read the whole set in six lanes, and each lane kept its reviewer through all its readings. After the first reading one
Story was split in two, which makes 90.

The table gives each verdict with its Blocker, Major and Minor points, in this order, as counted in the body of
each review.

| Lane | First reading | Second reading | Third reading | Fourth reading |
|---|---|---|---|---|
| The ticket, the memlogs and herald's texts | Pass: 0, 0, 12 | Fail: 0, 4, 2 | Pass: 0, 0, 6 | Pass: 0, 1, 3 |
| The requirement lines | Fail: 0, 11, 16 | Pass: 0, 0, 7 | None | None |
| Epic 174, the trials | Fail: 0, 13, 19 | Fail: 0, 4, 10 | Pass: 0, 0, 7 | None |
| Epics 175 and 177, `E22` and `E16` | Fail: 2, 10, 13 | Fail: 2, 1, 8 | Pass: 0, 0, 7 | None |
| Epic 176, `E01` | Fail: 0, 18, 17 | Fail: 0, 2, 10 | Pass: 0, 0, 7 | None |
| Epic 178, `E19`, and the map | Fail: 1, 10, 8 | Fail: 0, 2, 5 | Fail: 0, 2, 5 | Pass: 0, 0, 3 |
| Together | 3, 62, 85 | 2, 13, 42 | 0, 2, 32 | 0, 1, 6 |

By the product owner's reports, two of these 248 points were taken in part and the others in full, some merged with
another or in other words. The reviews are execution output and are not tracked.

**The rule for the third and fourth readings** is the lead session's and not the operator's. A reading failed only
for one of these reasons: a Blocker or a Major of the reading before had not been taken; or changed text decided an
open question, held a private detail, weakened a safety clause, stated something false, or left a Story unbuildable
for want of a wait. A condition of a covered source line that no check names counted as Minor, because the closing
rule described below still binds the Story to it. The ticket's fourth reading passed with one Major point, because that
point fell under none of these reasons. The point was that two texts still asked for a row of the containment trial that
the lead session's instruction on machines, also below, keeps off the workstation. Both texts name that row now.

**Three changes of design came from the readings.**

1. A requirement line of the epics points to its source and says that the epic meets it "as the PRD states it", or
   as the spine or the test design does. It repeats no figure and no condition. The reason: three reviews had found
   lines that dropped a condition of the text they stood for. Two lines have no such source and say all of
   themselves, and so do the copies of the ticket's own lines.
2. Each Story that adds a test carries one fixed sentence: "Red first: each test that this Story adds is run and
   shown failing before the change that makes it pass, and a test that passes before that change is no proof of
   this Story." No Story now names which new tests fail before its change. The reason: the first reading found such
   predictions wrong, the product owner then changed the clause in 64 Stories that no finding had named, and the second
   reading found it wrong again. The usual cause was that an earlier Story had already built what the test checks. Two
   things stay open. Twenty Stories still say which cases of an earlier Story stay green. Stories 175.11, 178.2 and
   178.9 check a rule that an earlier Story built, so their tests can pass on the first run, which the fixed sentence
   counts as no proof; each says instead that its tests fail with the rule taken out.
3. Each epic has a closing rule for a Story that covers a requirement line. Such a Story owes all of what governs for
   that line, whether or not its checks name each condition. The reason: a line that only points can hide a condition
   that no check names. The third reading mended the rule. As first written, it made one Story owe cases that cannot be
   built there; those are now marked as not carried. It also called the count of Story 178.11 the check of the rule.
   That count finds a line with nothing behind it, not a missed condition. Stories that share a line owe it together,
   and for conditions the check is the review of the last of them.

**Samples that could harm a machine.** Epic 174's memlog holds an instruction of the lead session, given on
2026-12-25: "Until the operator says otherwise, every sample, and every row of a trial, that could harm a machine
runs on the virtual machine alone and never on the workstation: one that fills a disk, floods, starts processes
without end, kills, ignores a stop, takes a prerequisite away, reads the host or reaches outside." It is no ruling.
The spine runs the whole table of the containment trial on both hosts. The instruction follows the test design
instead. That document starts destructive cases, cases that reach out and cases that read the host only on a
machine marked as disposable, and it assumes that the rows of the trial that fill a disk, flood or fork run on the
virtual machine only. The ticket asks the operator two questions, both due before the trials, on five of these kinds:
filling a disk, flooding, forking, reading the host and reaching outside. No question asks about samples that kill,
ignore a stop or take a prerequisite away.

**After the last reading** the lead session applied the set, and the estate's citation detector then failed on it.
The epics' new requirement ids had the form that the estate keeps for the ids of its capability map. No reading had
run the detectors, and neither had the product owner's trial on a copy. The lead session renamed the ids by script
in 95 files: line 1 of `E22` is now `E22-L01`, a line for a figure is `E01-M1`, and a line of the trials is
`TRIAL-R04`. The lead session reports that mapping the new ids back gave every file as it was, byte for byte, and that
the citation detector, the store's status and trace and the linter then exited 0 on its own runs. No reviewer ran them,
and no file here records those runs.

**What the store holds now.** The five epics have 90 Stories: 30 in Epic 174, 15 in Epic 175, 11 in Epic 177, 23 in
Epic 176 and 11 in Epic 178. The two trials are spikes among the 30. The epics have 125 requirement lines, of which
19 are copies of the ticket's own. 87 Stories carry the exemption `standalone-product`. Story 174.30 reads the
trials, changes documents and tickets alone, and carries `planning-ledger-only`; the two spikes carry none.

- One Story is blocked: 174.1, which writes the first code. The PRD makes the product's name due before that code,
  and only the operator lifts the block. Every other Story waits for 174.1, directly or through another.
- All Stories of Epics 176 and 178, and Stories 175.9 to 175.15, wait until the trials are read: each waits, directly
  or through another, for Story 174.30. Stories 175.1 to 175.8 and Epic 177 do not wait for it. They are `E16` and what
  `E16` needs, which ruling 30 lets somebody build beside the trials.
- The ticket's open questions on this unit go from 42 to 59. Eighteen join, most of them raised by the writers and
  the reviewers, one leaves and three change.

Not checked for this change: no code of the product exists, so no test, trial or build of it ran. The full local gate
had not run when this section was written. Nobody has estimated whether each Story fits one build. For 39 Stories the
product owner proposes that a person checks the plan; these are proposals, none is set, and the list is not in this
tree. Nobody compared every condition of every source line with the Stories' checks once more; by the closing rule that
is the review of the last covering Story. The searches for samples that could harm a machine read words, so a sample in
other words would be missed. The reviewers ran none of the store's tools, no detector and no test. The lead session
reports that the product owner ran the store's status and trace, the linter and the flag gate on a copy, and that the
lead session ran them on the tree itself. The third and fourth readings judged under the lead session's rule. The
corrections after a lane's last reading were not read again in that lane. In its fourth reading the reviewer of the map
read a sample of them. Nobody read in full those that came after that reading; a reviewer of this section later found
them in the tree by their words. No reviewer read the renamed files: the check was the mapping back and the tools. The
lead session did not read every Story word by word.

## Rulings 65 to 68, the product's name, 2026-12-25

The operator named the product after the change above had landed. This section says what was ruled, what the documents
now say, and what is left.

**What was ruled.**

- Ruling 65: the package is `pyforge-pipeline-workbench`. The prefix `pyforge-` is the estate's brand, and every
  product's package carries it. The lead session reads this as changing ruling 5, which asked for a new brand.
- Ruling 66: the product's folder is `src/domains/pyforge-pipeline-workbench/`, and a release's tag is
  `pyforge-pipeline-workbench-YYYY.M.D`. The rule holds for every product.
- Ruling 67: the command that a person types is the package's name.
- Ruling 68: in a title and on a page the name is PyForge Pipeline Workbench.

**What the documents now say.** The PRD is version 1.11.0, the spine 1.4.0, the design 1.3.0 and the stress test
1.3.4. The PRD moves the name to its settled rows and keeps an open row for what is left. Its check of INV-21 now says
what the name review has to look at. The spine writes the name, the folder and the command. `pyforge-pipeline-workbench:AD-1` gains
two rules on the product's own names: the import names stand outside the estate's `pyforge` namespace, and the
product's command is no sub-command of the estate's. They are the lead session's instruction and no ruling, and the
architect confirms them. The design writes the ruled form in every sentence in which the product acts. The test design
names the product and the new versions. The stress test notes the name at its head and keeps its body. The naming study
gains a section on the ruled name. Steward's Dream has an entry of this date, [*Every product's package, folder and
release tag carry the brand's
prefix*](../../../../../../docs/dreams/pyforge-steward.md#2026-12-25--every-products-package-folder-and-release-tag-carry-the-brands-prefix),
with what holds for every product.

**What is not ruled.**

- The name of the client's package, the names under which the two packages are imported, and which of the two brings
  the command. The spine asks the architect, before the first code Story.
- How the design's brand slot, drawn for a name of 5 to 11 letters, holds a name of 24, and whether a sentence on a
  page may use a shorter form. The design asks both. Its sketches keep `[NAME]` until each is redrawn (ruling 46).

**What is not checked.** No trademark register and no domain was searched, so nobody can say yet that the name meets
INV-21. The lead session's lookups of 2026-12-25 found the package name free on PyPI, conda-forge and npm, the bare
name `pyforge` taken on PyPI by another author. A web search that day found no trademark record for "PyForge" and no
product called "Pipeline Workbench", which is no clearance. None of this was repeated for this record. It says what was
found on that day, and it reserves nothing.

**How this change was checked.** An independent reviewer read the documents' edits once. That reading failed on 6
Major and 8 Minor points. All were taken, three of them in the lead session's wording, and no reviewer read the
corrected texts as a whole again. A second reviewer read the edits to the ticket, the epics, the Stories, the
memlogs and herald's texts twice: the first reading failed on 2 Major and 7 Minor points, all taken, and the second
passed with 1 Minor, taken.

On the tree the lead session ran, each with exit 0: the ticket tool's trace for steward's and herald's initiatives,
the citation detector, the flag gate, the scripts library tests, scribe's `tests/meta`, `steward cutover plan
--check`, and the light detector suite, after one scoped spec-surface stamp of the guild's charter for the Dreams
index. No file here records these runs. Both pages were rendered again from their sources and opened once: no page
error, no outside request, nothing wider than the window. No full gate had run when this was written. No reviewer
ran the store's tools or a detector, and no test of the product ran, since none of it is built. The lead session did
not read every edit word by word.

## What other files owe

The review's edits stayed inside the PRD and the spine. On 2026-12-25 the documents, steward's ticket and its epics took
over most of what their rows listed, and what of rulings 43 to 68 touches them (the four sections above). Rulings 69 to
107 came after those sections, and no section here records them. The rows name the rulings that each file carries; the
Stories that ruling 69 added for the later releases have no row of their own. The row on the reference project's
`orchestration/definitions.py` is that of the close-out, the row on atlas now names its Story, herald's row is new, and
the other rows are rewritten. The Notes of steward's ticket and of the epics hold the open questions that came with the
Stories, and the rows of the PRD, the spine and the design do not repeat them. Nor do they repeat what a document owes
for a *Source conflict* of the epics' Notes; the row on the epics names those. What each file still owes:

| File | Owner | What is needed |
|---|---|---|
| The PRD | Product manager | Version 1.14.0 carries rulings 43 to 107. Still open: the trademark search on the product's name, which is the operator's and due before the first release (ruling 70); `uv.lock` (ruling 33) and the pipelines of the reference set of OKR-4, which each need a numbered line before an epic can hold them |
| The spine | Architect | Version 1.6.0 carries rulings 43 to 107. Still open: the lead session's instruction that the command is no sub-command of the estate's `pyforge` command (`pyforge-pipeline-workbench:AD-1`); what the estate's own runner waits for (a row of its *Open questions*); the store trial stands before `E04`, and `E02`, a release earlier, needs its answer (`pyforge-pipeline-workbench:AD-20`) |
| The design, `EXPERIENCE.md` and `ux-system-pyforge-pipeline-workbench.md` | Designer | Version 1.4.0 carries rulings 44, 46, 47, 68, 80, 89, 90, 93, 94, 95 and 102, and its one page is rendered from it. Still open: words for a project that is "Not read yet" (ruling 92) and for a queued run that a new repository address cancelled (ruling 94); each sketch, when its epic is taken up (ruling 46); the look, a second time, at the first real page of `E16` (ruling 47); the end of a session against WCAG 2.2, rule 2.2.1; whether a silent run that was handed to Dagster (`E23`) reads `lost` too; when `E01` and `E02` are taken up, a place that names the hosts a run could not reach and a state for the supervisor's old heartbeat |
| The stress test | Product manager | Nothing owed: version 1.3.4 says at its head that the name is chosen, points its rows on the hook and on the stop rules to the PRD, marks its row on standing alone as answered in part, and its page is rendered from it. It is a dated text whose body stands as written, its sentences on a public repository of the product and on code built in a private repository included |
| The test design | Test architect | It carries rulings 43 to 107. Still open: what the estate's own runner waits for, which the operator decides; how one virtual machine serves as a runner and as the machine with no route to a network, when the runner comes (ruling 59); what "the estate's own load" is; a scenario for a project that was registered before any fetch, and scenarios for what rulings 87, 88, 94 and 96 add; an estimate of the effort |
| Steward's ticket | Product owner | The ticket carries rulings 43 to 107, PRD 1.14.0 and spine 1.6.0, and its memlog and the rules of the ledger's modes record what the new rulings change. The capabilities companion says what rulings 83, 97 and 100 say. One question is open before the first code is pushed, the operator's: whether the script of ruling 73 also runs before a push that an agent or another person makes. Two acts of the operator are due then too: to turn on this repository's private vulnerability reporting (ruling 72), and to run the check of INV-23 (ruling 73). Still open later: the trademark search on the product's name, before the first release (ruling 70), what the estate's own runner waits for, where outside changes are taken, where the packages are published, and, before the root of record moves, where the public source stands from then on and which mode the ledger rows take (all the operator's). The Notes hold the rest, each with its person and its moment. In the companion, `P1-033` stands in no block, because no numbered line of the PRD holds the short lane, and some older scenarios are missing from blocks whose PRD lines they cite. The ticket asks the owner of `E23` whether a run handed to an orchestrator also sends its log, and the design asks the architect |
| The trials epic and the four Run epics | Product owner | They carry their requirement lines and 91 Stories, and rulings 75 to 107. Eight Stories keep an open question: 174.1; 175.10, 175.12 and 175.13, which wait for the operator's second look and cannot name Story 177.5 in their `after`, because its epic comes later in the build order; and the walks 175.15, 176.22, 177.11 and 178.10, which wait for the Windows machine and the Mac. No Story is refined and none has a plan. Story 174.1, the first code, keeps one open question, the one on the script that the row above names (rulings 70 to 74 answer the others), and waits for the two acts of the operator named there. With it the ticket's `surface:` gets the product's folder. Before Story 174.2 steward sets up the virtual machine and marks it as disposable. The operator looks a second time at the first real page, Story 177.5 (ruling 47), and says whether Epic 177's risk is raised for Story 177.3, where the test design scores the risk of a secret that reaches a reader at 9. In 17 lines, *Source conflict*, the Notes name two documents that say different things: the Stories follow the PRD, or a ruling where one speaks, unless a Note there says otherwise, and whoever keeps the other document brings it into line or says why not. What a line leaves to a later epic is marked in the Notes as parked or not carried here |
| The reference project, `orchestration/definitions.py` | Keeper of the reference project | Its comments say that a running daemon enforces the time tag of each step. Dagster 1.13.28 reads that tag from the run's tags only, and the project sets it on steps, so nothing enforces it |
| The reference project's station, atlas | Atlas | A chain of its own for the hook in the reference project (ruling 51): the hook in its lock and settings, its marks and its run counter. Rulings 105 and 106 give it one epic with two Stories, the hook and the counter, built after Story 177.3 and landed before the measured week of 177.10. Neither is minted yet |
| The Dream, `docs/dreams/pyforge-pipeline-workbench.md` | Lead session | Nothing owed: it carries rulings 60 to 107 |
| Herald's Epic 76 and its texts on this product | Herald | They carry the name (rulings 65 to 68). Still open: whether herald's surfaces for this product may show the name before a trademark search has cleared it, which is the operator's and which Stories 76.2 and 76.5 wait for; and whether the poster joins the gallery and the deck families on the Pages site, also the operator's, before Story 76.3 lands. Stories 76.2, 76.3 and 76.4 stay marked as blocked, because no search has cleared the name, and only the operator lifts a mark |
| The cutover ledger | Steward | The unit's rows read `A-only` with the expiry `flip` until the root of record moves (ruling 57). The folder moves as it is (ruling 64), and no mode names a move. The expiry raises the question of the rows' mode at the flip. Steward's ticket asks the operator which mode and which expiry they take, before the root of record moves |

## What was not checked

- Two of the web links that the edits add were opened on 2026-12-24, the Airflow and Argo Workflows pages on
  sign-in; both load and say what the PRD says of them. No other web link was opened.
- Nothing was run. That the newest `kedro-mcp` does not import is taken from the Dream's log and the library
  catalog.
- The lead session read in full the edits that carry a ruling, the new section on alternatives and the contest.
  It checked every edit by machine (each replaced text stood exactly once, no two edits overlapped, every
  local link and table still holds) and did not read each remaining edit word by word before the operator
  ruled on it.
- For the spine: nothing was run and no web page was opened. What its text says of disk quotas for a user id
  under rootless Podman, of virtual machines and of an old gateway process that keeps its connections through
  an upgrade is general knowledge, marked so in the text, with a row in a trial where there is one. The
  operator accepted the 182 edits together and did not rule on each. The reviewers read all of them but the last
  nine small fixes, which only the lead session read. The fifteen fixes of the fifth round were read by two of
  the six, inside a later diff.
