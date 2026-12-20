---
name: "cursor-session-log-is-not-liveness"
description: "Judge a Cursor dispatch session's liveness by its worktree and process, never by a silent session.log"
metadata:
  type: feedback
---

A Cursor dispatch session (`cursor-agent -p`, print mode) writes its transcript to the run's `session.log` only when it ends, so a log that has not grown for an hour is normal, not a hang. Judge liveness from the worktree and the process.

**Why:** on 2026-10-04 atlas 27.3's Cursor session was killed after its `session.log` sat at 104 bytes for 45 minutes on a "Connection lost, reconnecting" line. It had been working the whole time: the supervisor found real changes in the worktree after the kill. The supervisor's journal heartbeat ticks for a dead session too, so neither file measures progress.

**How to apply:** before calling a Cursor dispatch hung, look in `.worktrees/dispatch-<slug>-<key>`: the newest mtime among the paths `git status --porcelain` lists, the git index mtime, and `wip: <key> (auto-checkpoint)` commits. The supervisor commits a dirty worktree once `session.log` has been unchanged for 60 s (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_supervisor/__main__.py`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/worktree_checkpoint.py`), so a working silent session keeps producing them. Treat it as hung only when all of these are older than about 20 minutes and the session's process uses no CPU.
