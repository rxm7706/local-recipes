---
name: "a-stacked-pr-needs-no-rebase"
description: "Leave a branch stacked on another PR unrebased; after the base merges with --merge it shows only its own commits"
metadata:
  type: feedback
---

A branch stacked on another PR needs no rebase: once the base merges with `--merge`, the stacked PR shows only its own commits.

**Why:** PRs #2409 and #2410 (2026-11-26).

**How to apply:** Merge the base first, then review the stacked PR's diff.

**Source:** archive/.claude/memory/feedback/traps-met-sharding-platform-ci-s-test-job-and-building-the-l.md item (9)
