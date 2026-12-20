---
name: "copy-tier-3-feeds-between-worktree-and-primary-by-exact-key"
description: "A steward workspace worktree has no Tier-3 feed: seed it, sync, diff exact keys, copy back, delete the copy, clean"
metadata:
  type: feedback
---

Copy Tier-3 feeds between worktree and primary by exact key. AGENTS.md's backlink applies to marshal loop homes (marshal init makes `implementation-artifacts/` a symlink to the primary). `pyforge steward workspace start` makes none, so a workspace worktree has no feed (`sprint-ledger-sync` skips with 'no Tier-3 feed'), and the primary's feeds drift behind the tracked ledgers while work lands from worktrees; the tracked ledger is the record. Seed the worktree's `sprint-status.yaml` from the primary (or the worktree that last wrote it) and run a bare `sprint-ledger-sync -- --project <station>`, which repairs feed-behind-twin keys. After the merge, diff it against the primary's copy by the exact new keys (a filter like `grep -v '63-1'` also drops other stations' keys), copy it back, check the two match, delete the worktree copy, then run `workspace clean <slug> --delete`, which refuses a worktree whose Tier-3 files differ from the primary's.

**Why:** Eight landings from 2026-11-26 to 2026-11-27 (PRs #2399, #2409, #2412, #2415, #2421, #2438 and the 2026-11-26 cleanup). Settled 2026-11-28 against the code: both statements hold, by who made the worktree.

**How to apply:** Use the steps above for every steward workspace; for a loop home, write through the backlink.

**Source:** archive/.claude/memory/feedback/traps-met-building-the-remaining-test-ci-and-preflight-lever.md item (5), archive/.claude/memory/feedback/traps-met-cleaning-up-landed-worktrees-and-branches-2026-11.md item (1), item (2), archive/.claude/memory/feedback/traps-met-rebalancing-the-live-halves-ci-shards-and-cutting.md item (10), archive/.claude/memory/feedback/traps-met-renaming-registration-names-across-four-packages-2.md item (4), archive/.claude/memory/feedback/traps-met-declaring-the-estate-s-python-once-and-moving-pixi.md item (11), archive/.claude/memory/feedback/traps-met-rebalancing-herald-s-live-shards-and-fixing-its-pa.md item (10), archive/.claude/memory/feedback/traps-met-sharding-platform-ci-s-test-job-and-building-the-l.md item (7)

Enforcement: prose — this record
