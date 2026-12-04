---
name: "a-full-pr-preflight-run-as-its-own-systemd-run-user-collect"
description: "Post a full preflight's receipt by hand after the push when the run was its own systemd unit; the unit kills the waiter"
metadata:
  type: feedback
---

A full `pr-preflight` run as its own `systemd-run --user --collect` unit (the way to keep its memory out of the Claude app's cgroup) posts no `pyforge/preflight-full` receipt. A green full run on a clean tree hands the post to a detached waiter, which waits for the push; the waiter dies with the unit, and the log ends at `preflight: pyforge/preflight-full receipt for <sha>: waiting`. The Detectors job's last step then waits for a status that never comes.

**Why:** seen on PR #2471 (2026-12-03) and again on PR #2489 (2026-12-04, steward Story 117.48), whose receipt was posted by hand after the push.

**How to apply:** after pushing the exact commit the green full run journaled, run `pixi run -e pyforge-guild pyforge steward preflight receipt post --sha <that sha>` from the worktree and read its exit code. It posts only a receipt the full run recorded, naming a journal run that is green, full and on that SHA on a clean tree (CAP-159); anything else exits 2 and posts nothing.
