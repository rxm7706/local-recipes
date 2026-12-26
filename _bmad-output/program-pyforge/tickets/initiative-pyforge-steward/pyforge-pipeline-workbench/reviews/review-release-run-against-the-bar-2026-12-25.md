# Release Run read against the planning bar, 2026-12-25

A session that wrote none of release Run compared it on 2026-12-25 and changed nothing. It held the release's Stories
and planning documents at commit `9f641576` against the section *When building may start* of the page
[Plan and build a PyForge product](../../../../../../docs/how-to/plan-and-build-a-pyforge-product.md), as `origin/main`
held it at `39360397`. It also held them against the other product, pyforge-knowledge-packs: the sixteen gaps of its release
Keep, and its ready-to-build note. The operator chose to have every point of parts A and B fixed (ruling 122). A helper
session that made none of the fixes checked the outcomes below on 2026-12-26, against the tree at commit `93e86f86`.

Result: 9 misses (A), 11 points worth adding before building (B), 6 that can wait (C). Of A, all nine are fixed. Of B,
eight are fixed, B2 and B11 wait for their turn, and B3 is a file of the estate's. Of C, two are fixed and four are
recorded as waiting. No point is left unfixed or unrecorded.

A Story id with a line, such as `178.14:24`, is that line of the Story's file in [the ticket tree](../../tickets/). Short
names: [Dream](../../../../../../docs/dreams/pyforge-pipeline-workbench.md),
[PRD](../prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md),
[spine](../arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md),
[QA](../test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md),
[EXPERIENCE](../ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md),
[build note](../ready-to-build-pyforge-pipeline-workbench-2026-12-25.md), steward's [ticket](../../initiative-pyforge-steward.md) and [policy](../../marshal-policy.toml).

## Part A: misses against the bar

| Id | Item | Outcome |
|---|---|---|
| A1 | Four of the release's gates reached no Story, and no one command ran them all. | Fixed. 178.14:24: `pixi run gates` gives a result for each of `QG-001` to `QG-009` at one commit and exits 0. By the `after` lists, 178.14 waits for every other Story of the release but 178.15 and 178.16. |
| A2 | No Story rehearsed the release by hand, and none published it. | Fixed. 178.15:24 rehearses. 178.16:24 publishes: the exact tag pattern, the name search first, the files with their digests, not marked as latest. A tag that differs from a package's version publishes nothing (178.14:24). The notes come from 178.13:24; the archive's contents stand in 175.9:26 and 175.14:25. |
| A3 | Rulings 110 to 113 stood only in the Dream, some notes were out of date, and no Story had the product say that no personal data may be put in. | Fixed. Carried in PRD:2056-2058, spine:2031 and 2209-2210, QA:431, EXPERIENCE:769 and ticket:784. The notes are right: 175.9:41, 178.8:45, 178.10:46, ticket:793. The warning is checked in 174.16:24 and 178.5:25, and stands in the guide and release notes of 178.13:24, which 178.16:24 puts on the release. |
| A4 | No list said which ways lead to a green result without judging, each with the test that closes it. | Fixed. QA:456-480, with the ways that the comparison named (QA:463, 471, 472, 475). Two rows name no test and say so: a test that passes with its change taken out (QA:479, ruling 120), and a record that an agent commits under the operator's name (QA:480, the limit of ruling 113). |
| A5 | Nothing compared a signed record's commit with the release's commit, and no check asked who committed the record. | Fixed. 178.14:24 wants the record's commit to be an ancestor of the release's, with the product's source and lock unchanged, or a dated waiver (ruling 121). 174.33:24 checks the author and the changed paths. QA:429-439 says the same. |
| A6 | 17 Stories that need a person had no Unknown line. | Fixed: 174.1:40, 174.2:36, 174.3:37, 174.23:36, 174.28:36, 174.29:36, 174.30:38, 175.14:38, 175.15:38, 176.19:36, 176.22:39, 176.23:40, 177.5:42, 177.10:39, 177.11:38, 178.10:45, 178.12:37. The five other Stories that carry `hitl` now have one too. |
| A7 | Four documents had no saved review, and three older reviews gave no outcome for each finding. | Fixed. Each finding has an outcome for the [press release](review-prfaq-2026-12-25.md) (3), [naming study](review-naming-2026-12-25.md) (10), [design](review-design-2026-12-25.md) (16) and [test design](review-test-design-2026-12-25.md) (15), and for the older reviews of the [PRD](review-prd-2026-12-23-outcomes.md) (40), [spine](review-architecture-2026-12-24-outcomes.md) (37) and [seven lenses](review-egm-lenses-2026-12-24-outcomes.md) (66; the other 10 were already answered). Five of the last read Open, each with who answers. |
| A8 | The PRD gave the trials to no release, the epics named release Run only in passing, and `E19` could still move. | Fixed. PRD:249 has the trials open release Run (proposed). Each of the five epic files names the release at its line 19. That `E19` may move is a named exception (build note:136-137; ruling 123, Dream:640). |
| A9 | 177.10 waited for two Stories of atlas that nobody had minted. | Fixed. Atlas's epic 60 and its two Stories stand in [atlas's ticket tree](../../../initiative-pyforge-atlas/tickets/), and 177.10:40 names them as `needs: atlas:60.*`. They carry `refined: false`, so 177.10 waits for work that is not yet approved (build note:82). Ruling 115 says how the weekly run gets on record. |

## Part B: worth adding before building

| Id | Item | Outcome |
|---|---|---|
| B1 | Nobody was named to make the disposable machine, and nothing said how a session reaches it or who runs its samples. | Fixed. 174.32:24 and 35: the operator does the root steps, `pixi run check-machine` passes only on a marked machine, the folder's `README.md` says how a session reaches it, and the session has root there (ruling 119). Each later Story whose Verify names the machine waits for 174.32. |
| B2 | A dispatched Story was checked by steward's tests alone. | Waits: the product's test task joins `verify_commands` right after 174.1 has landed, because it does not exist before (build note:63-66; policy:49-51 holds steward's suite alone). Found beside it and done: each of the 98 Story files declares a `surface`, and the policy has an entry for each of the five epics (from policy:2373). |
| B3 | The repository's file for GitHub Actions says that they are off and names no workflow of the product. | Not ours: it is the estate's file, and it still reads `enabled = false` (`.github/actions-policy.toml:18`). The build note records that GitHub had Actions on, with all actions allowed, on 2026-12-25, and that the file must not be applied as it is (build note:148-150). |
| B4 | A broken-off install, a fixed build and a bad release had no way out, and the release had no dry run. | Fixed. 175.9:26 finishes a broken install with the same command. 178.13:24 says how a newer build goes over an install and how a release is taken back (the latter proposed). 178.15:24 rehearses the broken install and the newer build. 178.14:24 and 178.16:24 run the workflow by hand before the tag and end in a draft. |
| B5 | Two Stories said "the guide says", and no Story wrote a guide. | Fixed. 175.9:26 writes its first form, 178.13:24 finishes it with each thing the comparison named, and 178.15:24 installs from it alone. |
| B6 | No Story ran the supply scans or looked at the licences of what the archive brings. | Fixed. 174.31:24 runs `bandit`, `osv-scanner`, `pip-audit` and a secret scan. 175.14:25 lists each part with its licence and holds two lists of accepted ones (ruling 116). |
| B7 | Nothing refused a request that another site sends with a person's cookie, and no length of a sign-in was written. | Fixed. spine:1051-1058 gives 24 hours (proposed) and the rule; 175.3:25, 175.6:25, 175.8:25 and 176.7:25 check it. |
| B8 | A log line may hold bytes that the database refuses, and no check covered it. | Fixed. spine:866-869 (proposed) and 174.9:24, for a NUL byte, bytes that are no UTF-8 and terminal codes. |
| B9 | Only refusals had words, not an unforeseen fault, a broken install or the exit codes. | Fixed. EXPERIENCE:259-279, with `pyforge-pipeline-workbench:AD-47` and `pyforge-pipeline-workbench:AD-54`; 175.3:25, 175.8:25 and 175.9:26 check it. |
| B10 | There was no ready-to-build note, and no ruling on who starts a Story after the approval. | Fixed. The build note gives the first Story and the dispatch command (build note:28-50), the acts owed with who and when (from 71) and the open questions (from 96). Ruling 114 says who starts Stories; that go-ahead is not yet given. |
| B11 | No ruleset protected the product's release tags. | Waits: the operator adds the ruleset `product-release-tags` on GitHub before 178.16 pushes the first tag (ruling 117; ticket:816; build note:92), and 178.16:24 asks for it. The document of protected refs cannot hold such a pattern (ticket:816). |

## Part C: can wait

| Id | Item | Outcome |
|---|---|---|
| C1 | The version matrix asks for Python 3.14, and the product's lock stops at 3.13. | Waits for release Watch (build note:124). QA:552 still reads 3.11 to 3.14. |
| C2 | No operating system is named for the client package and its hook. | Waits for release Watch (build note:125). |
| C3 | A test's marker had two forms. | Fixed: `covers("E22-L01")` in 174.1:24 and the same form at QA:830 ([review of the test design](review-test-design-2026-12-25.md), F-TD-06). |
| C4 | The watched sessions ask for 8 of 10 people, with one maintainer. | Waits for release Prove; in release Run the figure is a finding and no grade (build note:127). |
| C5 | The files of release Run carry no signature. | Waits for release Prove, `E06` (build note:128). 178.13:24 has the guide and the notes say so. |
| C6 | `QG-005` did not say how a risk of a later release is judged. | Fixed. QA:447: the gate judges the risks of its own stage and of earlier ones. |

## Found while the answers were written

- Marshal pushes a Story's branch by itself, before it runs its checks. Story 174.1 has a person read the whole first commit
  before the push (ruling 100), so 174.1 is built in an interactive session that pushes only after the operator's yes
  (ruling 118; build note:35-40).

## Beside the items

- The comparison listed two points as already in hand. Each of the 98 `verify` entries in the five `tickets.toml` now
  names a `pixi run` command and exit code 0, and [the review of the Stories](review-stories-run-2026-12-25.md) is saved.
- It noted no risk row for a false green or a bad publication. QA:313-314 now holds `R-046` and `R-047`.
- It left the approval as the last step. The operator approved the 98 Stories at `e39dc15a` (ruling 123, Dream:638-643),
  with the exceptions named there and in the build note (from 131).

## What was read

- By the comparison: about 20 of the 91 Stories in full, the rest by keyword and title; the gates and risks of the test
  design; passages of the PRD, the design, the spine and the rulings; the marshal policy, the policy for GitHub Actions
  and the document of the protected refs.
- By this check: rulings 109 to 125; 174.31 to 174.33 and 178.13 to 178.16; the other Stories and documents at the lines
  above; the `tickets.toml` of the five epics by script; the outcome columns of the reviews.

## What was not read

- By the comparison: most of the spine, PRD, `EXPERIENCE.md` and `DESIGN.md`; the press release, the naming study, the
  research, the architecture half of the test design but its headings, the hand-off, most review bodies; later releases.
- By this check: the spine, PRD, design, test design and Dream from end to end; the bodies of the reviews; later
  releases; atlas's Stories beyond their marks. GitHub itself was not read.
- Neither ran a test, a detector or a pixi task.
