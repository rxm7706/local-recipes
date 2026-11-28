---
name: "read-the-checks-then-merge-auto-merge-is-off"
description: "Auto-merge is off and main has no required checks: read the checks once, then merge with the marshal subject"
metadata:
  type: feedback
---

GitHub auto-merge is off on this repository and main has no required checks, so the app's set_auto_merge cannot wait for green. Read the checks once (`gh pr checks <n> --repo rxm7706/local-recipes`) and merge with `gh pr merge <n> --merge --subject 'Merge <station>/<key> into main'`.

**Why:** PR #2448 (2026-11-28).

**How to apply:** Never rely on auto-merge to hold a PR for CI.

**Source:** archive/.claude/memory/feedback/traps-met-fitting-the-station-tests-under-the-account-s-job.md item (10)
