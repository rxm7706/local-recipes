---
name: "prove-a-stacked-prs-commits-reached-main-before-deleting"
description: "A stacked PR merged into its base branch is not on main; check its base, and prove commits with --is-ancestor"
metadata:
  type: feedback
---

A PR whose base is another feature branch merges into that branch, not into `main`. If the base PR has already merged, the stacked PR still reads `MERGED` on GitHub, and once the intermediate branch is deleted its commits are reachable from no branch at all. PR state and a merge commit SHA prove content reached `main` only when the PR's base was `main`.

**Why:** 2026-09-06, PRs #1074 and #1075: #1075 was based on #1074's branch; both merged in order with `--merge` and both read `MERGED`, then both branches were deleted. #1075 had only merged into the intermediate branch, so about seven commits (Stories 14.6 to 14.8) were on no branch. `git merge-base --is-ancestor` caught it; recovery was a new branch at the orphaned tip, a merge of `origin/main`, and a fresh PR #1076 with base `main`.

**How to apply:** After the base PR merges, check the stacked PR's base reads `main` (`gh pr view <n> --repo rxm7706/local-recipes --json baseRefName`) before merging it, and retarget it if not. Before deleting any branch of a stack, run `git merge-base --is-ancestor <sha> origin/main` for the top PR's merge commit and for commits from every PR in the stack. On Claude Code and Cursor the session hook's `unreachable-ref-deletion` refuses deleting a branch whose tip is off `origin/main`; other harnesses and people have only this check.
