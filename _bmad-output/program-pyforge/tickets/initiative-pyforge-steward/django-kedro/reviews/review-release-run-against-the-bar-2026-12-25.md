# Release Run read against the planning bar, 2026-12-25

One reader, who wrote none of the plan, read release Run at commit `9f641576` against *When building may start* on the page
[How to plan and build a pyforge product](../../../../../../docs/how-to/plan-and-build-a-pyforge-product.md). The operator had
every point of parts A and B fixed before any building. The outcomes were written on 2026-12-26 by the session that
made the changes, which checked each point against the tree first.

Result: nine misses against the bar (A), eleven points worth adding before release Run is built (B), six that can wait (C). Of A,
eight are fixed and one, A9, waits for atlas and for the operator. Of B, eight are fixed, B3 is no
file of this product's, and B6 and B11 each hold one question for the operator.

## What was read

- The tickets of the five Run epics: about 20 of the 91 Stories in full, the rest by keyword and title. The gates and the risks of
  the test design; passages of the PRD, the design, the spine and the operator's rulings; the marshal policy, the policy for
  GitHub Actions and the document of the protected refs.

Not read: most of the spine, the PRD and the design; the press release, the naming study, the research, the architecture half of
the test design, the hand-off and the Stories of later releases. Nothing was run.

## Part A: misses against the bar

| Id | Rule | Finding | Outcome |
|---|---|---|---|
| A1 | Line 3 | Four of the release's gates reach no Story, and no one command runs them all. | Fixed: Story 178.14, `pixi run gates`, at one commit, each gate by a command's exit code or by a signed record. |
| A2 | Line 3 | No Story rehearses the release by hand, and none publishes it. | Fixed: 178.15 and 178.16. The tag has one exact pattern, equals the version, is not marked as the latest, and nothing is published before the search for the name (rulings 110 and 111). |
| A3 | Line 5 | Rulings 110 to 113 stand in no document but the Dream. | Fixed in the PRD, the spine, the test design, the design, steward's ticket, the epics and the Stories. 174.16 and 178.5 say that no personal data may be put in, and so do 178.13 and 178.16 (ruling 112). The stale notes of 175.9, 178.8 and 178.10 are right again. |
| A4 | Test rules | No list says which ways lead to green without judging, each with the test that closes it. | Fixed: *Ways to a green result without judging* in the test design. Five of its rows come from this reading, among them a lane that nobody starts and a trial's row that ran on no host. The line list of 178.11 is held to the PRD by a count for each epic and by a signed comparison. Ruling 113's limit is a row without a closing test, and says so. |
| A5 | Line 3 | Nothing compares the commit of a signed record with the commit of the release. | Fixed: `pixi run check-record` (174.33) wants an ancestor of the release's commit and no change since then in the paths that the record names; a record that fails either is due again. It checks who committed the record (ruling 113). |
| A6 | Ticket rules | 17 Stories need a person and have no Unknown line. | Fixed: each has one, and so have 174.32 and 178.14 to 178.16. Such a line keeps an approved Story from starting until somebody clears it, so the epics' Notes say who clears it, and that this moves no approved wording. |
| A7 | Line 2 | Four documents have no saved review, and three older reviews give no outcome for each finding. | Fixed: five reviews and three pages of outcomes stand in this folder. The older reviews are unchanged. |
| A8 | Line 1 | The PRD gives the trials to no release, and `E19` may still move. | Fixed: the trials open release Run in the PRD, and each epic names its release. That `E19` may move when the trials are read (rulings 36 and 107) is a named exception. |
| A9 | Line 5 | 177.10 waits for two Stories of atlas that nobody has minted. | **Open.** Atlas's product owner mints them (ruling 106), and drafts of the epic and both Stories exist. The operator says how the runs of the weekly job get on record. |

## Part B: worth adding before release Run is built

| Id | Finding | Outcome |
|---|---|---|
| B1 | Nobody makes the disposable virtual machine, and nothing says how a session reaches it. | Fixed: Story 174.32 and `pixi run check-machine`. Every Story that needs the machine waits for it. |
| B2 | A dispatched Story is verified with steward's suite alone. | Fixed as far as it can be now: the product's lane joins `verify_commands` right after 174.1 has landed. Before that its task does not exist, and the line would fail every dispatch of steward's. The point was larger than the reading says. Marshal starts no ticket whose Story file declares no `surface`, and none of the 91 did. The station's default does not hold the product's folder either. Each Story declares its surface now, and the policy has an entry for each of the five epics. |
| B3 | The policy for GitHub Actions says that Actions are off. | No change here. GitHub was read on 2026-12-25: Actions are on, with all actions allowed, so `.github/actions-policy.toml` is stale. It is the estate's file. The [ready-to-build note](../ready-to-build-django-kedro-2026-12-25.md) says so, and that applying it would turn Actions off. |
| B4 | An install that is broken off, a fixed build and a bad release have no way out. | Fixed: 175.9 finishes a broken install with the same command. The root step puts a newer build over an older one and keeps the data, and 178.15 rehearses that. 178.16 says how a release is withdrawn, and its workflow ends in a draft (`django-kedro:AD-54`; proposed). |
| B5 | Two Stories say "the guide says", and no Story writes a guide. | Fixed: 175.9 makes its first form, and Story 178.13 finishes it before the gates. |
| B6 | No Story runs the supply scans, and none looks at the licences of what the archive brings. | Fixed: 174.31 runs the scans, and 175.14 lists each part with its licence and fails on one that is missing or not accepted. **One question is open** for the operator: which licences are accepted. 175.14 can start before the answer. |
| B7 | Nothing refuses a request that another site sends with a person's cookie, and no length of a sign-in is written. | Fixed: `django-kedro:AD-43`, 24 hours (proposed), and checks in 175.3, 175.6, 175.8 and 176.7. |
| B8 | A log line may hold bytes that the database's text does not take. | Fixed: `django-kedro:AD-23` (proposed) and a check in 174.9. |
| B9 | Only refusals have words. A fault that nobody foresaw, a broken install and the exit codes have none. | Fixed: four rows under the table of refusals in `EXPERIENCE.md`, `django-kedro:AD-47` and `django-kedro:AD-54` (proposed), and checks in 175.3, 175.8 and 175.9. |
| B10 | There is no ready-to-build note, and no ruling says who starts a Story after the approval. | Fixed: [the note](../ready-to-build-django-kedro-2026-12-25.md), and ruling 114. |
| B11 | No ruleset protects the product's release tags. | **Open** for the operator, and due before 178.16 pushes the tag. No Story moves a tag. The document of protected refs is made from a roster that reads an entry without a closing slash as one exact ref, so one more entry there would not have protected these tags. |

## Part C: can wait

| Id | Finding | Outcome |
|---|---|---|
| C1 | The version matrix asks for Python 3.14, and the product's lock stops at 3.13. | Not fixed. The revisit of release Watch takes it up. Atlas's own suite runs the client on 3.14 before that. |
| C2 | No operating system is named for the client package and its hook. | Not fixed. The revisit of release Watch takes it up. |
| C3 | The marker of a test has two forms. | Fixed with F-TD-06 of the review of the test design. |
| C4 | The watched sessions ask for 8 of 10 people, with one maintainer. | Not fixed. The figure of release Run is a finding and no grade. |
| C5 | The files of release Run carry no signature. | As planned: they carry digests, and signing is `E06`. The release notes say it. |
| C6 | `QG-005` does not say how a risk that belongs to a later release is judged. | Fixed: the gate judges the risks of its own stage and of earlier ones. R-020 belongs to Watch. |
| Seen beside them | The risk register has no row for a false green or a bad publication. | Not fixed. The test design lists the ways to green, and 178.16 covers a release that turns out bad. The rows come with the revisit of release Watch. |

## Found while the answers were written

- Marshal pushes a Story's branch by itself, before it runs its checks. Story 174.1 has a person read the whole first commit
  before the push (ruling 100), so 174.1 is built in an interactive session that shows the commit and pushes only after
  the operator's yes. Later Stories go through the dispatch.
