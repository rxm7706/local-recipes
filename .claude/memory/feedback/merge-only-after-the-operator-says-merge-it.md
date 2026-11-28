---
name: "merge-only-after-the-operator-says-merge-it"
description: "Run gh pr merge only after the operator says 'Merge it'; 'is green' alone is refused by the permission check"
metadata:
  type: feedback
---

The auto-mode permission check refuses `gh pr merge` when the operator says only that a PR is green; it passes once the operator says 'Merge it'. Report the checks, then ask.

**Why:** PR #2407 (2026-11-26).

**How to apply:** Ask for the merge in words; never treat a status remark as consent.

**Source:** archive/.claude/memory/feedback/traps-met-in-the-second-pass-on-the-preflight-and-ci-time-20.md item (12)
