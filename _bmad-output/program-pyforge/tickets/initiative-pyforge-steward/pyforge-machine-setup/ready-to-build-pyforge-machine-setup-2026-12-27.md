---
title: "pyforge-machine-setup: where the plan stands and how building starts"
date: "2026-12-27"
---

# Where the plan stands and how building starts

The bar is on the shared page, [How to plan and build a pyforge product](../../../../../docs/how-to/plan-and-build-a-pyforge-product.md),
in its section *When building may start*. This file holds what a session needs to carry release Match from here, in any
harness.

**Today the plan is written and reviewed, and it is not approved.** The operator, 2026-12-27: "no we will not build now, we want to raise a PR
with all the planning / required work" and "we will build them later -- through cursor or duet or gemini".

## Release Match

Release Match is nine epics and 32 Stories, in steward's `tickets.toml` in the order 212 to 220. Epic 212 lays the folder and holds the four
trials that could sink the product. Every other Story waits on them. Story 220.1 builds the gates, 220.2 fills this repository's
lists, 220.3 writes the README, 220.4 is the rehearsal by hand and 220.5 is the tag. Something new goes to a later release unless the
operator says otherwise.

| Level 1, line | Today |
|---|---|
| 1 Scope frozen | Listed; frozen by the approval |
| 2 Documents and their reviews | Written; three reviews and one recheck stand in `reviews/`, with what became of each finding |
| 3 Gates, rehearsal, publication | 220.1, 220.4 and 220.5. The last one is a tag and no publication (ruling 4), an exception named below |
| 4 Every Story names its check | Yes |
| 5 Nothing blocked, every `unknown` has its answerer | Yes; listed below |
| 6 The operator approved every Story | **Open.** All 37 read `refined: false` |
| 7 The shared rules are followed | The exceptions are named below |
| 8 What every first release carries | Reviewed; the exceptions are named below |
| 9 Compared with the other products, and the operator chose what to fix | **Open.** To do before the approval |

## What the operator is asked, before the first Story

1. Is the name `pyforge-machine-setup`?
2. Is bash to be the default shell on macOS and Windows too? The plan is written on "yes".
3. Is it right that an agent never starts a write? Word 9 of the Dream speaks of "an agent / skills" that make the process repeatable. The plan lets an agent check
   and show the preview, and a person start each write.
4. Are the 32 Stories of release Match approved as they stand at the commit that is named then?
5. The one yes for the release, and the harness that builds it.

## The first Story

Story 212.1 lays the product's folder and its job. It needs nothing but the approval. In the harness of the operator's choice, the session
follows `docs/reference/agent-brief-template.md` and works in a worktree of its own. By marshal the command is this one, not yet run:

```bash
pixi run -e pyforge-guild marshal factory dispatch pyforge-steward 212.1 --hold-landing
```

`--hold-landing` opens a draft pull request, on which the product's own jobs run. Every Story of Epics 212 to 220 is built that way, because nearly each one is
proved on macOS and Windows too, and no local gate runs there. Whoever merges reads with `gh pr checks` that these jobs ran.

## What a Story needs before it can be dispatched

Each Story file declares its `surface`, and steward's `marshal-policy.toml` has an entry for each epic 212 to 225. Four paths are missing from
the entries, because no tracked file stands behind them yet: `src/domains/pyforge-machine-setup/**` and `.github/workflows/pyforge-machine-setup.yml`, which Story 212.1
creates, and `docs/governance/machine-setup.toml` with its schema, which steward’s Story 211.8 creates. The branch that creates a path adds it to the entries of the epics that use it; Story 212.1 has the policy file in its surface for that.

A Story that adds or changes a job also changes `docs/governance/ci-surfaces.yaml`, `docs/reference/github-workflows.md`, `scripts/pixi_version_registry.py` and
steward's memlog. The surfaces of 212.1 and 220.1 hold them, and those of the trials hold what a trial changes.

## Acts owed during release Match

| Story | Act | Who |
|---|---|---|
| 212.1 | GitHub's private vulnerability reports are on (done for the first product, 2026-12-25) | none |
| 212.1 | The repository's actions policy allows the product's workflow (it allows all actions, read on 2026-12-27) | none |
| Before 213.1 | Set up one computer by the guide, with a clock, so that the rehearsal has a figure to be compared with (press release, second stop rule) | The operator |
| 212.2 to 212.5 | Only where a trial fails: an answer to the question that the spine puts beside it | The operator |
| 220.2 | Read which private files a public file will name, and sign `gates/records/lists.md` | The operator |
| 220.4 | One computer of each system that may be changed, about an hour each, and three signed records | The operator |
| 220.5 | The tag | The operator |

## Open questions

| Question | Who answers | Does it stop a Story of release Match? |
|---|---|---|
| The name (Dream, 1) | The operator, with the approval | No; a change is an edit of the plan |
| Does Epic 211's guard join the product? (Dream, 2) | The operator, at release Share | No |
| Where is it published? (Dream, 3) | The operator, before Epic 222 | No |
| Does the product fetch the archive? (Dream, 4) | The operator, before Epic 225 | No |
| Does `winget` take an exact version for each program? (spine, 1) | Story 212.2 | No; the list may say `any` |
| Which harnesses mark their child processes? (spine, 2) | Story 212.3 | No; the terminal rule holds without a marker |
| May each private file's name stand in a public file? | The operator, Story 220.2 | Only 220.2 and what follows it |

## Waits for a later release

- Release Share: Epics 221, 222 and 223, one outline Story each. Release Watch: Epics 224 and 225. Each release's plan is revisited before its first Story.
- After release Match: one row of `steward init` runs the product's `check`, and `bmad-agent-steward` offers its procedures. That is a Story of steward's own,
  written at the release's end, because the row needs the command to exist.
- After release Match: every copy of the first, hand-made archive is deleted, which the guide will say.

## Exceptions to the shared page

- **No publication.** Line 3 of level 1 asks for one. Ruling 4 reads "nowhere for now", so Story 220.5 ends at a tag, and the rules on publishers, provenance and a second
  install over a bad one wait for Epic 222.
- Each capability line states its outcome and names the PRD's epic, in place of the words "as the PRD states it", as the first product does.
- Stories 220.2, 220.4 and 220.5 hold a person's act. The last two show no failing test first.
- A trial's record is written by its builder. The gate checks that it stands and passes, not who wrote it.

## Where this product waits on others

- **Steward's Epic 211.** Story 220.2 waits on 211.8 and 211.9, which start the lists file and fix the versions. No other Story waits on that epic.
- **The list of programs** that Story 211.8 writes has the fields of this product's schema 1 (PRD, *The lists*). A change of one is a change of both.
- The repository's `.gitignore` drops every new `pixi.lock`; Story 212.1 makes the exception.
- The product's glob joins the `surface` of its unit in steward's ticket in the pull request that first tracks a file there.
- One full local gate runs at a time on the development machine.

## Lessons for the shared page

For the session that writes it. None is on the page on 2026-12-27.

- **Ask "does a tool already do this" before the PRD, and try that tool.** Here the answer changed the product from an engine to a thin layer.
- A product may be planned with no place to publish it. The page's level 1, line 3, then needs a named exception.
- Where the first release is proved on macOS or Windows, the Story that makes the folder and its jobs comes before the trials.
- **Write the table before the sentence.** "A file that changed on both computers is a conflict" read well, and a review found three ways in which it lost a newer key. The table of
  every case, for each command, showed them at once.
- A reviewer who runs the plan's claims against the real tools finds more than one who reads. Here that found a version that one system lacks, a flag that skips a row and ends at 0, and a
  sign-in check that says the same signed out and offline.
- A step that several epics need, here "a person at a terminal", stands in the earliest epic that needs it, so that no two epics wait on each other.
