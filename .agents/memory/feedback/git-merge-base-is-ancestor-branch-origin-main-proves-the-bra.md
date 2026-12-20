---
name: "git-merge-base-is-ancestor-branch-origin-main-proves-the-bra"
description: "Before deleting a branch, check its files reached main's tree, not only that its commits are ancestors of main"
metadata:
  type: feedback
---

`git merge-base --is-ancestor <branch> origin/main` proves the branch's commits are in `main`'s history, not that its files are in `main`'s tree. When the branch was merged into an integration branch and a later commit there reverted or removed some of its files before the PR merged, those files live only on the branch. `git branch -d` uses the same ancestry test and deletes it without a warning, and the session hook's `unreachable-ref-deletion` lets it through too, since the tip is on `origin/main`.

**Why:** 2026-09-07, PR #1080: the playwright-browsers recipe branch was merged into the batch branch, then a playwright CLI integrity-check script and its pixi task were removed to keep the PR recipes-only. The branch was an ancestor of `main`; the detector was not on `main`, and deleting the branch on the ancestry check alone would have left it recoverable only by SHA or reflog.

**How to apply:** Before deleting a branch that went through an integration branch, list the paths its tip has and `main` lacks: `git diff --diff-filter=D --name-only <branch> origin/main`. Each one must be a deliberate removal; park anything else on a preserve tag or a kept branch first.

Enforcement: prose — this record
