---
name: "commit-staged-renames-before-merging-main"
description: "Commit staged renames before git merge origin/main; they block the merge even when main changed none of the files"
metadata:
  type: feedback
---

Staged renames block `git merge origin/main` even when main changed no file involved. Commit first, then merge.

**Why:** 2026-11-25, closing fifteen named-blocker rows.

**How to apply:** Check `git status --short` for R entries before merging.

**Source:** archive/.claude/memory/feedback/traps-met-closing-fifteen-named-blocker-rows-in-one-change-2.md item (8)
