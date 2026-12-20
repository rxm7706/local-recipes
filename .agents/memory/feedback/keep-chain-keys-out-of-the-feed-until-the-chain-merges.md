---
name: "keep-chain-keys-out-of-the-feed-until-the-chain-merges"
description: "Keep a chain's new story keys out of the Tier-3 feed until the chain PR merges"
metadata:
  type: feedback
---

A ledger promotion copies every Tier-3 feed key onto main. A key written to the feed before its chain PR (epics story, ledger row) merges lands as a ledger row with no epics story, and chain-completeness reds.

**Why:** 2026-10-07, nine dispatch landings in one day.

**How to apply:** Add the feed keys in the chain PR's own worktree, or after it merges.

**Source:** archive/.claude/memory/feedback/dispatch-landing-traps-learned-2026-10-07-nine-landings-in-o.md item (5)
