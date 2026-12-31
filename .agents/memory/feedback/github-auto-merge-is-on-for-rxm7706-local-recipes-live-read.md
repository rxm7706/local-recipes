---
name: "github-auto-merge-is-on-for-rxm7706-local-recipes-live-read"
description: "Auto-merge is on for the repository; read every check, then merge with --merge"
supersedes: "feedback/read-the-checks-then-merge-auto-merge-is-off"
metadata:
  type: feedback
---

GitHub auto-merge is on for rxm7706/local-recipes. Live read on 2026-12-31: gh api repos/rxm7706/local-recipes --jq .allow_auto_merge printed true, and the GraphQL field autoMergeAllowed was true. Read every check, then merge with gh pr merge --merge. Never --admin. This record supersedes feedback/read-the-checks-then-merge-auto-merge-is-off.

Enforcement: prose — this record
