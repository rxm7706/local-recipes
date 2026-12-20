---
name: "deepen-history-in-dispatch-checkouts-for-merge-base"
description: "In a workflow_dispatch checkout fetch main shallowly and deepen until git merge-base resolves"
metadata:
  type: feedback
---

A `workflow_dispatch` checkout of a branch holds only that branch: `refs/remotes/origin/main` is missing and a test that runs `git merge-base origin/main HEAD` fails. Fetch main with `--depth=1`, then deepen both sides (25, 100, then 400) until merge-base resolves.

**Why:** PR #2444 (2026-11-27, doctor Story 71.1).

**How to apply:** Give any step that needs a merge base this fetch-and-deepen loop.

**Source:** archive/.claude/memory/feedback/traps-met-making-the-guild-image-s-secret-scans-pass-and-run.md item (5)
