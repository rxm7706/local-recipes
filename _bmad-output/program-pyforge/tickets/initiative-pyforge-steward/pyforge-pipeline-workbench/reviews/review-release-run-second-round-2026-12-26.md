# Release Run: the second round on three reviews, 2026-12-26

Three sessions that wrote none of the change reviewed it before it was committed. One read the Stories of release Run,
one read the planning documents, and one read release Run against the section *What every first release carries* of the
page [How to plan and build a pyforge product](../../../../../../docs/how-to/plan-and-build-a-pyforge-product.md), as
`origin/main` holds it. Their fixes overlapped and were applied as one set. A fourth session, which wrote none of the
change, none of the three reviews and nothing of that set, checked each finding against the tree at commit `5e3b757e`
and wrote this record.

**Read this first.** The tree at `5e3b757e` does not yet say what it should in seven places. None needs a new ruling of
the operator's. They are listed as C1 to C7 under *Corrections*. An outcome below that names one of them holds only once
that correction is applied.

Result: no finding is left unfixed, and none is open.

| Review | Findings | Outcome |
|---|---|---|
| Stories (`R-ST`) | 22 | 18 fixed, 4 fixed otherwise |
| Documents (`R-DC`) | 10 | 10 fixed |
| Against the page: bullets found not met | 14 | 14 fixed, one of them with a named exception beside it |
| Against the page: bullet found met with a named exception | 1 | named exception |
| Against the page: bullets found met | 15 | not checked again, but for two named below |

A Story id with a line, such as `178.14:24`, is that line of the Story's file in [the ticket tree](../../tickets/).
Short names: [build note](../ready-to-build-pyforge-pipeline-workbench-2026-12-25.md),
[QA](../test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md),
[ARCH](../test-design-pyforge-pipeline-workbench-2026-12-24/test-design-architecture.md),
[spine](../arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md),
[PRD](../prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md),
[EXPERIENCE](../ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md),
[policy](../../marshal-policy.toml) (steward's marshal policy).

## Corrections

| Id | Where | What is wrong | Correction |
|---|---|---|---|
| C1 | 174.32:24 and its entry | It says that a Story whose test runs the root step on the disposable machine needs no further act of the operator. 174.2, 174.3 and 174.23 have the operator run it (their Unknown lines, build note:77-78). Ruling 119 names four other Stories. | Name those four: 175.9, 176.20, 176.21 and 178.13. |
| C2 | 178.14:24 and its entry; QA:438-439 and 478 | A stale row of a trial "is run again by hand before it counts". The same Verify, its Note at line 38, build note:90 and ruling 121 let a dated waiver stand for a stale record, and ruling 121 speaks of trials. | A dated waiver may name such a row. It answers the changed path and nothing else. |
| C3 | 175.14:25 and its entry | Nothing says that the release review is committed after the commit it looks at, so the build that asks for it cannot run from that commit alone (the last fact of R-ST-7). | One clause says so, marked proposed. |
| C4 | 174.1:46 and its entry | The Note says that the Unknown line holds two acts of the operator. It holds one question (174.1:40). The change brought the sentence in. | Say one question. |
| C5 | Build note:23 | A session is told to read "the seven lines" of the page's level 1. Since the last merge of `main` the page has nine. | Say "the lines". |
| C6 | PRD:65-67; steward's ticket:702 (under *References*, no requirement or invariant line) | Both count 114 operator rulings. The Dream has 121. | Say 121, rulings 115 to 121 being of 2026-12-26. |
| C7 | `ux-system-pyforge-pipeline-workbench.md`:160, the same sentence in the rendered page, and row F-UX-16 of [the design review](review-design-2026-12-25.md) | They say that the rendered page shows version 1.4.0. It was rendered again from 1.5.0. | Say 1.5.0. |

C2 takes ruling 121 as it was asked: walks and trials. Trial rows that no waiver can cover would be a stricter rule
than the ruling, and the operator's to give.

## The Stories review

| Id | Finding | Outcome |
|---|---|---|
| R-ST-1 (Blocker) | 174.33 cannot pass on the record that 174.1 leaves. | Fixed. 174.1:24 asks the record for the commit, date, steps, results and paths. 174.33:24 finds each on it, given the commit that it names. |
| R-ST-2 (Major) | 178.11 needs a person and is not `hitl`. | Fixed: 178.11:10, with its Unknown line at :36. |
| R-ST-3 (Major) | `QG-003` passes without the line-by-line comparison, and with invariants left out. | Fixed. 178.14:24 runs `check-record` on the comparison. 178.11:24 lists the invariants in scope in `contracts/numbered-lines.toml`. |
| R-ST-4 (Major) | `QG-005` reads a file outside the product's folder and drops two conditions. | Fixed otherwise. 178.11, not 178.14, makes `contracts/risk-register.toml` (178.11:24). Open defects stand in a list of their own. 178.14:24 holds all three conditions and refuses an empty register. |
| R-ST-5 (Major) | `QG-008` passes a trial row that was never run. | Fixed: 174.33:24, with or without `--rows`. 174.28:24 asks no line for the Kedro-Viz row. |
| R-ST-6 (Major) | `QG-008` and 174.30 allow a miss that their own command refuses. | Fixed: 174.33:24, marked proposed. |
| R-ST-7 (Major) | No Story makes the command that builds the release, and 178.15 leans on 178.16. | Fixed with C3. 175.9:26 adds `build-release`, 178.14:24 writes the digests, 178.15:24 takes those files, 178.14:41 has the workflow read records and digests from `main`. |
| R-ST-8 (Major) | 175.3's surface lacks the library catalog. | Fixed: 175.3:13 and policy:2393. |
| R-ST-9 (Major) | 177.10 does not tell marshal that it waits for atlas. | Fixed otherwise. 177.10:40 holds `needs: atlas:60.*`. The Unknown line (:39) now asks when the week begins, after atlas lands. The epic's Notes (lines 99 and 108) and line 17 of atlas's epic 60 say the rest. |
| R-ST-10 (Major) | 175.14 holds one licence list. | Fixed: 175.14:25 has two, with a planted case; the Note at :40 gives the ruling. |
| R-ST-11 (Minor) | 177.10 counts GitHub's own weekly run. | Fixed: 177.10:21 and :25. |
| R-ST-12 (Minor) | The policy comment names a stop that the default mode does not make. | Fixed: policy:2366-2368. |
| R-ST-13 (Minor) | 174.30 may change the Dream, which its surface does not hold. | Fixed: 174.30:13 and policy:2384. |
| R-ST-14 (Minor) | One clause of the gates names no command and no record. | Fixed: 178.14:24 names the run, the log that `gates.json` names and a planted failure. |
| R-ST-15 (Minor) | The waiver of ruling 109 has nothing in the folder to read. | Fixed otherwise: `contracts/waivers.toml`, which the operator commits, and whose end may be a release (178.14:24). |
| R-ST-16 (Minor) | "Nothing outside `evidence/`" can be read as the whole repository. | Fixed: 178.14:24 says the product's folder. |
| R-ST-17 (Minor) | A project's small page is in no walk. | Fixed: 177.11:21 and :25; 178.14:24 refuses a served page that no walk names, marked proposed. |
| R-ST-18 (Minor) | 176.5 does not say who accepts the first images. | Fixed by the second of the two choices: the review of the Story looks at each first image (176.5:25). |
| R-ST-19 (Minor) | No planted test for a missing trademark record. | Fixed otherwise: the planted case moved with the workflow to 178.14:24. |
| R-ST-20 (Minor) | Two decisions stand unmarked. | Fixed: 178.12:24 and 174.1:24 mark them proposed. |
| R-ST-21 (Minor) | Atlas's Stories 60.1 and 60.2 do not hold atlas's memlog. | Fixed: line 11 of both Story files, and line 702 of atlas's marshal policy. |
| R-ST-22 (Minor) | `QG-001` passes a `P0` scenario that no test names. | Fixed: 178.14:24. The list has no file name yet and is marked proposed. |

## The documents review

| Id | Finding | Outcome |
|---|---|---|
| R-DC-001 (Blocker) | The way 174.1 was to be dispatched would push the first commit before it is read. | Fixed: build note:34-38 (ruling 118, one interactive session) and :44-53 (marshal pushes before it checks). The same is right in [the reading against the bar](review-release-run-against-the-bar-2026-12-25.md), lines 65-66. |
| R-DC-002 (Major) | The dispatch command is refused while a Story says `refined: false`. | Fixed: build note:24-25 and :55-58. |
| R-DC-003 (Minor) | The PRD counts 113 rulings. | Fixed with C6. It was brought to 114, and rulings 115 to 121 came after. |
| R-DC-004 (Minor) | OKR-11 counts GitHub's own weekly run. | Fixed: PRD:157. Line 31 of two epic tickets (the reported runs, and Dagster) still copies "whoever started them" without the exception. The PRD is the source, and a change of those lines goes through `bmad-agent-po`. |
| R-DC-005 (Minor) | The PRD counts the trials with release Run and marks it nowhere. | Fixed: PRD:249, marked proposed. |
| R-DC-006 (Minor) | The words on signing in decide two things that nobody ruled. | Fixed: EXPERIENCE:559 and :564. |
| R-DC-007 (Minor) | The text on a project's page reads as a second tab order. | Fixed: EXPERIENCE:127-128. |
| R-DC-008 (Minor) | The rendered design page is older than the design. | Fixed: the page is rendered again. C7 corrects the sentence on its version. |
| R-DC-009 (Minor) | A review record says that all 98 Stories carry a clause that three do not. | Fixed: [the Stories review of Run](review-stories-run-2026-12-25.md), line 29. |
| R-DC-010 (Minor) | The spine's line on a newer build is not marked proposed. | Fixed: spine:1217. |

## Against what every first release carries

The review named its bullets by group: G gates and signed records, S Stories, U what a user meets, P publication, C
security and supply chain, L landing and testing, H the hand-off.

| Id | Bullet, and what was missing | Outcome |
|---|---|---|
| G1 | One command runs every gate. A score-6 risk passed unverified. | Fixed: 178.14:24 and QA:447. |
| G2 | What a gate reads is a file in the folder. No register, no waivers file, no PRD version check. | Fixed: 178.11:24 and 178.14:24. The list of `P0` scenarios and that of open defects are each "a list in `contracts/`" with no file name, and the spine's contract index has no row for them. |
| G4 | Each way to green without judging has a test. Two ways had none. | Fixed (QA:473-477, 174.24:25), with one named exception for a test that passes with its change taken out (ruling 120, QA:479, build note:143-144). |
| G6 | A record speaks for the released code. No waiver could say why. | Fixed by ruling 121: 178.14:24, QA:439, build note:90. C2 removes the sentence against it. |
| G7 | A check that one machine cannot run names its jobs. | Named exception: build note:145-146, QA:434-435. |
| G10 | A Story that needs a machine says who, how and who runs it. | Fixed by ruling 119: 174.32:24, 176.19:25, 176.20:25, 176.21:26, 178.12:24, 178.16:24. C1 narrows one sentence. |
| S2 | A Story built before its checking command says how it asserts. | Fixed: 174.1:24 and 174.33:24. |
| S5 | The order is the order in `tickets.toml`, and a Story that a workflow run proves is held at landing. | Fixed: the order of the trials epic's `tickets.toml`, and build note:52-53. |
| U1 | Words and status for each way a command or a page fails. | Fixed: EXPERIENCE:259-281, spine:1124 and 1214-1222. |
| U2 | Outside text is escaped, bad bytes handled, the output encoding set. | Fixed: spine:866-875, 174.9:24, 174.11:25, 174.15:25, 175.8:25, 177.2:25. |
| P1 | The release workflow runs once without publishing. | Fixed: 178.14:24 writes it, 178.16:24 runs it by hand before the tag, 178.13:24 writes the notes and the way to withdraw. |
| C2 | Dependency floors are set and tested. | Fixed: 174.31:24. |
| L1 | Whoever merges reads that the product's job ran. | Fixed: build note:68-69. The change in marshal stays held by no Story, as the page says. |
| L4 | A false pass of a gate and a bad publication each have a risk. | Fixed: R-046 and R-047 (QA:313-314; ARCH:162-163, 622 and 630). |
| H1 | One file says how to start and what the operator owes. 178.11's act had no owner. | Fixed: build note:73-92 and 178.11:10 and :36. Each `hitl` Story of the five epics stands in that table. |

The two questions of that review are answered: root on the disposable machine by ruling 119 (174.32:24, build note:76),
and the way to green with no test by ruling 120. Its two points in passing are fixed: the surface of 175.3
(175.3:13, policy:2393) and the half of 177.10's Unknown line that the ruling on the weekly job had answered
(177.10:39). Of the bullets it found met, two were touched again here: no text of the five epics or the build note now
says that atlas's Stories are still to be minted, and rulings 115 to 121 stand in the Dream.

## What else was checked

- Texts of release Run that contradict each other, the rulings or the page: C1, C2, C4, C5 and C6. The record of 174.1,
  the place of the release workflow, the exit codes and the gate table were read where the Stories, the spine, the test
  design and the build note meet on them, and there they agree.
- By script: the 98 entries of release Run and the two of atlas agree with their Story files. The waiting order has no
  cycle, and in no epic does a Story stand before one that it waits for. QA and ARCH both give 47 risks, 29 of score 6
  or more and four of score 9.
- The added lines of commits `876041ab` and `5e3b757e` hold no home path, user or machine name, scratch path, session
  id or e-mail address. Of the earlier private concept they say only that it exists. No relative link in an added file
  is broken.

One thing outside the three reviews was owed before the operator approved: level 1, line 9 of the page asks for a ruling
in the product's Dream that names what the release was compared with and what the operator chose to fix. The operator
gave it on 2026-12-26 (ruling 122).

## What was not read

- The PRD, spine, test design, design system and Dream from end to end. They were read where a finding or a search led.
- The naming study, the hand-off, `DESIGN.md`, the mock pages and the wireframes. The rendered design page was searched
  and not looked at in a browser.
- The sentences of the Stories that no finding touches, except as the scripts above compared them.
- The review records of 2026-12-25, beyond the rows named here.
- No test, detector, pixi task or network call was run, and no dispatch was tried.
