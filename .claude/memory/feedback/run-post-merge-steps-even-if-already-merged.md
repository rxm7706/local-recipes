---
name: "run-post-merge-steps-even-if-already-merged"
description: "If a PR was merged before monitoring was set, read the merge and its checks, then still run the post-merge steps"
metadata:
  type: feedback
---

A PR can be merged under the operator's account before Auto-fix or monitoring is set; set_monitor then refuses with 'already merged'. Read the merge commit and its checks, then still run the post-merge steps (ledger sync, feed copy-back, workspace clean); the sprint-status file may already be copied.

**Why:** PR #2426 (2026-11-27).

**How to apply:** Check `gh pr view <n> --json state,mergeCommit` before assuming a PR is open.

**Source:** archive/.claude/memory/feedback/traps-met-making-herald-s-test-builds-keep-the-docs-pages-th.md item (9)
