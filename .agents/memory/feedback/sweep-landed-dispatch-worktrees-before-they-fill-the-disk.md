---
name: "sweep-landed-dispatch-worktrees-before-they-fill-the-disk"
description: "Remove landed dispatch worktrees every few landings; each grows its own .pixi/envs of 2-3 GB"
metadata:
  type: feedback
---

Every worktree that runs a pixi task installs its own `.pixi/envs`, about 2-3 GB for a dispatch worktree, so landed worktrees left in place fill the disk. Remove them every few landings, not at the end of a campaign.

**Why:** on 2026-10-10, 223 dispatch and chain worktrees took a 1.8 TB root filesystem to 100%; ENOSPC broke pr-preflight, platform-ci-local and tool output alike. Removing 201 of them freed 519 GB.

**How to apply:** run `python scripts/worktree_sweep.py --format json` (a dry run) and act only on its DELETE and PRESERVE-THEN-DELETE rows. It keeps a worktree with a live process inside or an unmerged story that is not ledger-done, but it cannot see a worktree an agent staged work in and left, so exclude any worktree a running agent or supervisor names. Then `--execute`, which acts on more rows than those two (worktree-sweep-execute-acts-on-worktrees-whatever-branch-fla). A worktree holding a Go module cache needs `chmod -R u+w` before removal.
