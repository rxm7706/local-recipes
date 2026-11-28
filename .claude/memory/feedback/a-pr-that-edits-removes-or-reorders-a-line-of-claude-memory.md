---
name: "a-pr-that-edits-removes-or-reorders-a-line-of-claude-memory"
description: "Land a PR that edits or removes MEMORY.md or hub lines right after merging main, with no other memory PR open"
metadata:
  type: feedback
---

A PR that edits, removes or reorders a line of .claude/memory/MEMORY.md or a hub is not append-only, so marshal's landing heal escalates its conflict instead of unioning it: merge origin/main into the branch right before landing it, and land it while no other team-memory capture PR is open. Why: the two-tier restructure of 2026-11-28 (scribe Epic 37) rewrote the index and every hub. How to apply: check open PRs touching .claude/memory/ before merging such a branch.
