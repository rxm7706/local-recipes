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
   [Dream](../../../../../../docs/dreams/django-kedro.md#operator-rulings-2026-12-23).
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

- **The design**, 87 edits in three files. `ux-system-django-kedro.md` is version 1.1.0. It brings nine of the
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
  exact texts, and appended the two event entries last. One line joins, `DJKDRO-CAP-40`: "WHILE an owner's
  block stands on a commit, the service shall refuse every new run of it, a replay and a timer's run
  included." `DJKDRO-CAP-8` is reworded: each fact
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

## What other files owe

The review's edits stayed inside the PRD and the spine. On 2026-12-25 the design, the test design, steward's
ticket and its epics took over what their rows listed (the section above). What each file still owes:

| File | Owner | What is needed |
|---|---|---|
| The PRD | Product manager | Version 1.8.0 took over what this row listed. Still open: no numbered line says who may change a project's repository address, though `E05`, line 11, `E07`, line 2 and `E20`, line 8 say what follows from a change. `E05`, line 4 lists what an owner may do and names neither the block of a commit nor the branch list. The design's version 1.1.0 lets each row on the design leave the PRD's table of differences but two, which stay true: the mark of a fact (the design keeps the word "Checked") and where parts plug in (the design keeps five slots, and now says which point is which slot). The product manager says whether those two leave or change; the note on `E31` that the design has 1 hour with an extension goes. `uv.lock` (ruling 33) and the pipelines of the reference set of OKR-4 need a numbered line each before an epic can hold them |
| The spine | Architect | At its next version: drop the six rows on the PRD from its table of differences, and the heading *What changed on 2026-12-24*, to which no document links any more. Four of its five rows on the design leave the same table; the one on the five slots still holds, and the architect says whether it stays. The six seams that the test design asks for (a clock, failpoints, a resolver, an executor, a seeder, phase times) are still not in it. It sets the store trial before `E04`, in release Repeat, and `E02`, a release earlier, needs that trial's answer on how a finished node is heard (django-kedro:AD-20) |
| The design, `EXPERIENCE.md` and `ux-system-django-kedro.md` | Designer | Version 1.1.0 took over what this row listed. Still open: no sketch is redrawn and no new row has one, the table of sketches in `ux-system-django-kedro.md` says which show earlier text, and the one-page HTML holds the text of version 1.0.0; nobody has checked the end of a session, 2 hours after its run, against WCAG 2.2, rule 2.2.1; whether a silent run that was handed to Dagster (`E23`) reads `lost` too; the row `queued` counts places, where `E01`, line 13 counts memory |
| The stress test | Product manager | Still open: render `prfaq-django-kedro.html` again, which holds the row of version 1.3.0. The text needs nothing: since version 1.3.1 its row "by hook or by OpenLineage" points to the PRD's table of decisions |
| The test design | Test architect | The three files took over what this row listed. Still open: read the state tables of the design's version 1.1.0, which was drafted beside it and which the tests take as their oracle; say what "the estate's own load" is (ruling 35), which the text assumes; name who builds the load seeder in release Run; a scenario for a project that was registered before any fetch, once a text says what becomes of it when `E01` arrives; an estimate of the effort, which was only scaled by the counts of test cases |
| Steward's ticket | Product owner | The ticket, its capabilities companion and its memlog took over what this row listed. Still open: the four stop rules, which by the PRD's reading alone keep the unit from `ready`; the ledger mode of the unit's rows; the companion does not name the test design's ten new scenarios; the ticket asks the owner of `E23` whether a run handed to an orchestrator also sends its log, and the design asks the architect |
| The trials epic and the four Run epics | Product owner | The five epics and their order in `tickets.toml` took over what this row listed. When the epic of `E22` is sliced, each Story that holds one of its lines 2, 3, 7, 13 and 14 names the trials epic in its `after`. No epic says which process serves the viewers, so that point needed no edit |
| The reference project, `orchestration/definitions.py` | Keeper of the reference project | Its comments say that a running daemon enforces the time tag of each step. Dagster 1.13.28 reads that tag from the run's tags only, and the project sets it on steps, so nothing enforces it |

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
