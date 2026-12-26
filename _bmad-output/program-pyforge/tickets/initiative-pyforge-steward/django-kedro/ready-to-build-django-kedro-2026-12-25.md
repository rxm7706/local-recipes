---
title: "pyforge-pipeline-workbench: where the plan stands and how building starts"
date: "2026-12-26"
---

# Where the plan stands and how building starts

The bar is on the shared page, [How to plan and build a pyforge product](../../../../../docs/how-to/plan-and-build-a-pyforge-product.md),
in its section *When building may start*. This file holds what a session needs to carry release Run from here: the
first Story, the acts owed, the open questions, and what waits for a later release. The product's working id in this
repository is `django-kedro`.

## Release Run

Release Run is five epics and 98 Stories, listed in steward's `tickets.toml` in the order 174, 175, 177, 176, 178. Epic
174 holds the two trials that could sink the product, and nothing outside it that rests on a trial starts before the
operator has read both (174.30). Story 178.14 builds the gates, 178.15 is the rehearsal by hand and 178.16 is the
publication, on GitHub alone (ruling 110). Something new goes to a later release unless the operator says otherwise.

**The operator approved the Stories of release Run at commit `________`.** Not filled in: no approval is given yet.
Whoever records it writes the commit here, and the operator's words as a ruling in the product's Dream.

Releases after Run are not approved, and each is revisited first. Before a session dispatches, it reads the seven lines
of the page's level 1 again. A Story whose wording has moved since that commit needs a new approval, except where only
its Unknown line was cleared or its `refined` mark was set.

## The first Story

Story 174.1 lays the product's folder and the task that runs its tests. It is `hitl`, and its Unknown line asks the
operator for one thing: whether the list of names for the check before a push stands on the operator's machine. Once
it does, `bmad-agent-po` clears the line and records it on the epic's memlog. GitHub's private vulnerability reporting,
which the Story also asks for, is on since 2026-12-25.

**How 174.1 is built (ruling 118).** The operator reads the whole first commit before it is pushed (ruling 100), and marshal pushes a
dispatched Story's branch by itself, before it runs its own checks. So 174.1 is not dispatched. It is built in one
interactive session in a worktree of its own, the path that `CLAUDE.md` documents. That session shows the commit, waits,
and pushes and opens the pull request only after the operator's yes. Once that pull request is merged, the Story's mark
goes to `done` with `_bmad/method/scripts/tickets.py mark`, or every Story that waits for 174.1 stays blocked.

That branch also adds `src/domains/pyforge-pipeline-workbench/**` and `.github/workflows/pyforge-pipeline-workbench*.yml`
to the entries of Epics 174 to 178 in steward's `marshal-policy.toml`. Until then those two paths stand in the Story
surfaces and not in the policy, because a policy glob that matches no tracked file reds marshal's test.

Every later Story of the release goes through the dispatch. The command, from `marshal factory dispatch --help`, not yet
run for this product:

```bash
pixi run -e pyforge-guild marshal factory dispatch pyforge-steward <story> --hold-landing
```

The dispatched session commits and does not push. Marshal pushes the branch and then runs its checks. When they pass, it
opens a pull request, as a draft with `--hold-landing`, on which the product's own workflow runs. 178.16, which a workflow
run proves, is never dispatched without that option. The command starts from `origin/main`.

Marshal starts a ticket only if its Story file declares a `surface`, and checks the change against the paths that
stand both there and in the epic's entry of steward's `marshal-policy.toml`. Both are written for the 98 Stories. It also
starts none that the tree lists as ready to refine (`MRS-DISP-070`), and all 98 say `refined: false`. Once the operator
has approved them, `bmad-agent-po` sets `refined: true` on each, which moves no approved wording.

The operator gives one yes for each release, and the building session then dispatches that release's Stories itself
(ruling 114 in the product's Dream, passed on by another session). That yes for release Run is not given yet either.

Right after 174.1 has landed, the product's own test task joins steward's `verify_commands` in `marshal-policy.toml`, in a
pull request of its own: `pixi run --frozen --manifest-path src/domains/pyforge-pipeline-workbench/pixi.toml test`. Until then
a dispatched Story is verified with steward's suite alone. Added earlier, the line would fail every dispatch of
steward's, because the folder does not exist.

Whoever merges a pull request that changes the product's folder reads first that the product's own job ran on it and
passed. Marshal's landing waits only for the check runs that exist, so it does not check this.

## Acts owed during release Run

| When | Story | Act | Who |
|---|---|---|---|
| Before the first push | 174.1 | The list of names for the check before a push stands on the operator's machine; the first commit is read whole before it is pushed (rulings 75, 100 and 108) | The operator |
| Trials | 174.32 | Make the disposable virtual machine, its prerequisites, its snapshot and the account by which a session has root there, as root | The operator |
| Trials | 174.2, 174.3 | Run the root step on that machine | The operator |
| Trials | 174.23 | Run the root step on the workstation and on the machine | The operator |
| Trials | 174.28, 174.29 | Say who runs each trial by hand, and sign its file | The operator |
| Trials | 174.30 | Read each row, decide each failed one, set the size of release Run and say "continue" | The operator |
| Before most pages | 177.5 | Look at the first real page in both themes. 175.10, 175.12 and 175.13 wait for it | The operator |
| After 177.3 lands | Atlas 60.1, 60.2 | Build and land atlas's two Stories (ruling 106), minted on 2026-12-26. 177.10 names them as `needs: atlas:60.*` | Atlas |
| Before 177.10 | 177.10 | The measured week of the reference project, with its weekly job run once on the operator's machine, and its record | The keeper of the reference project; the operator signs |
| With the pages | 175.15, 177.11, 176.22 | Walk the pages by keyboard, and sign | The operator names who |
| With the machine lanes | 176.19, 178.12 | Start the second machine by hand | The operator |
| Late | 175.14 | Sign the short review that no feature is held back | The operator |
| Late | 176.23 | Name who takes part in the watched sessions | The operator |
| Late | 178.10 | Look for the runs behind five figures, and walk the pages | Somebody of the estate; the operator signs |
| Closing | 178.11 | Name who compares the list of numbered lines with the PRD, line by line, and the risk register with the test design, and commit the record | The operator |
| Closing | 178.14 | Read the list of the gates, each record with its commit and its paths. For a record taken before the product's source or lock last changed, have it taken again or give a dated waiver | The operator |
| Closing | 178.15 | Install and use the release by hand as the guide says | The operator names who, and signs |
| Closing | 178.16 | The trademark search and the written name review (ruling 111), then the run by hand, the ruleset `product-release-tags` on GitHub, the tag, the check of the draft, and who installs the release on a machine of the estate | The operator |

The screen-reader walks are waived for release Run (ruling 109).

## Open questions

Three questions stood here, and the operator has answered each of them (2026-12-26). Rulings 118 to 121 of the same day
settled how 174.1 is built, root on the disposable machine, the one way to green with no test, and stale records.

| Question | The answer |
|---|---|
| How do the runs of the reference project's weekly job, which runs on GitHub's machines, get on record in the measured week? | The job is run once on the operator's machine in that week, and its run on GitHub's machines is not counted (ruling 115, 177.10) |
| Which licences may the parts have that the release archive brings? | Libraries that the product imports: permissive ones, the LGPL or the MPL. Separate programs: any open-source licence. All of them are listed (ruling 116, 175.14) |
| Does a ruleset on GitHub keep the product's release tags from being moved or deleted? | Yes. The operator adds it before the first release (ruling 117, 178.16) |

Five more touch the product, are open, and stop no Story of release Run:

- Is the risk of Epic 177 raised to match the test design's score of 9 for a secret that reaches a reader? The
  operator says.
- May herald's surfaces show the product's name before a trademark search has cleared it, and if not, what do they call
  it? Herald's Story 76.2 carries that question, and 76.3 and 76.4 wait through it.
- What does the estate's own runner wait for (ruling 48)? Until that is said, the lanes of the installed machine are
  started by hand.
- Does the check of private names run when a cloud session pushes a file of the product's folder (INV-23, ruling 108)?
  Until that is said, no cloud session pushes one.
- How is personal data removed beside a record that lasts? The operator, with counsel, before any outside team. Release
  Run ships with a warning (ruling 112).

## Waits for a later release

Each item is taken up at the revisit of its release, before that release's first Story.

| Release | Item | Where it was found |
|---|---|---|
| Watch | The version matrix asks for Python 3.11 to 3.14 (`P1-014`), and the product's lock holds 3.11 to 3.13 (ruling 74). The reference project runs 3.14, where atlas's own suite covers the client | [Reading against the bar](reviews/review-release-run-against-the-bar-2026-12-25.md), C1 |
| Watch | No operating system is named for the client package and its hook. Only the server's host and the browsers are | the same, C2 |
| Watch | Four Stories of Epic 182 carry questions for the architect and the product manager: 182.2, 182.4, 182.5 and 182.8. A fifth, 182.12, asks the operator for the estate's own load | Epic 182 |
| Prove | "8 of 10 people" in the watched sessions, with one maintainer: the figure is a finding of release Run and no grade | the bar's review, C4 |
| Prove | The files of release Run carry digests and no signature. Signing is `E06` | the same, C5 |
| Later | Nine revisit Stories open the later releases and carry no Unknown line: 182.1, 187.1, 191.1, 193.1, 195.1, 201.1, 202.1, 204.1 and 209.1 | the same, exceptions |

## Exceptions to the shared page

The page's level 1, line 7, asks each to be named.

- Epic 177 and parts of Epic 175 may be built beside the trials epic, because they rest on no trial (ruling 30).
- `E19` may move from release Run to release Watch when the trials are read (rulings 36 and 107). Its Stories stand in
  Epic 178, and the four that close the release move to Epic 176 with their lines if it does.
- The later releases open with a revisit Story, in place of an Unknown line on their first Story.
- Release Run registers no environment for a package index, because it goes to none (ruling 110).
- The product's plan lines stand in the ticket of its unit, steward.
- One way to a green result has no failing test: a test that passes with its change taken out. Each Story shows its test
  failing first, and the review of the Story reads that.
- The checks that a hosted runner cannot run, those of the sandbox and of two machines, have no CI job until the estate
  has a runner. A person starts them by hand, and publication needs them through `gates.json` (178.14).

## Where this product waits on others

- `.github/actions-policy.toml` says `enabled = false`. GitHub was read on 2026-12-25, and Actions are enabled there with all
  actions allowed. The file is stale and is the estate's, not this product's to change. Until it is corrected, nobody
  runs the script that applies it, which would turn Actions off and stop this product's workflow with the rest.
- The repository's `.gitignore` drops `pixi.lock`, `lib/`, `build/`, `dist/`, `env/` and `logs/` at any depth, so the product's
  folder needs a `.gitignore` that takes its own files back.
- The product's glob joins the `surface` of steward's ticket in the pull request that first tracks a file there, and that
  stamps the shared spec-surface baseline.
- The branch rules are on GitHub. Applying any ruleset is the operator's act.

## Lessons for the shared page

For the session that writes it.

- Marshal starts a Story only if its Story file declares a `surface`, in one line. The two products' Stories had none, so
  the dispatch command of each ready-to-build note would have been refused.
- A Story whose commit a person reads before the push cannot be landed by marshal, which pushes by itself.
- The unit's marshal policy holds the paths that each epic may change. A product's folder lies outside the station's default,
  so each release's epics need an entry before the first dispatch, or the scope check reports every Story. Knowledge
  packs needs the same.
- The policy's `verify_commands` belong to the station and not to an epic, so a product's lane joins them for the whole
  station, and only once its folder exists.
- A `hitl` Story carries an Unknown line. Clearing it is an act of its own, and the approval says that it moves no
  approved wording.
- A release needs a guide before its gates and its rehearsal, or the rehearsal has nothing to follow.
- A release workflow that ends in a draft can be tried without publishing anything.
- A signed record names its commit and the paths it rests on, and the command that checks it refuses one that names none.
- A Story that adds a workflow or a job also names, in its `surface` and in the policy entry, the registry of CI
  surfaces, the generated workflows page, the register of pixi version pins and the unit's memlog.
- A roster entry of protected refs is an exact ref unless it ends in a slash, so a tag pattern `<slug>-*` cannot stand there today.
- A warning that a release ships with belongs in the page, in the command and in the release notes, each with a test.
