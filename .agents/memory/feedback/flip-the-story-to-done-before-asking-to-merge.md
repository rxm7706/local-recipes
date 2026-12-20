---
name: "flip-the-story-to-done-before-asking-to-merge"
description: "Flip a story to done in the last commit before asking to merge: epics Status, spec, feed, ledger sync, TEA"
metadata:
  type: feedback
---

Flip the story to done (epics.md Status line, story spec frontmatter, Tier-3 feed plus `sprint-ledger-sync`, TEA matrix regeneration) in the last commit before asking to merge; finding it at merge time costs a CI rerun.

**Why:** PR #2448 (2026-11-28).

**How to apply:** Make the done flip the final commit of every story PR.

**Source:** archive/.claude/memory/feedback/traps-met-fitting-the-station-tests-under-the-account-s-job.md item (9)
