---
name: "stage-and-commit-by-explicit-path-git-add-paths-git-commit-p"
description: "Stage and commit by explicit path and read git diff --cached --stat in full; never git add -A or a bare commit"
metadata:
  type: feedback
---

Stage and commit by explicit path (git add <paths>, git commit -- <paths>) and read git diff --cached --stat in full before committing; never git add -A, and never a bare git commit in a tree another agent can touch.

**Why:** on 2026-08-22 a bare git commit in a shared tree swept another agent's staged dev pass, seven code files among it, into an unrelated commit under the wrong subject, and the push carried it to main. A glance at the top of the staged list missed the seven files.

**How to apply:** check the branch and git status -sb before each commit and push; a pathspec commit records only the named paths, whatever else is staged.

Enforcement: prose — this record
