---
name: "a-full-pr-preflight-run-as-its-own-systemd-run-user-collect"
description: "Push before a systemd-unit full preflight, or post its receipt by hand after; the unit kills the waiter"
metadata:
  type: feedback
---

A green full `pr-preflight` on a clean tree posts its `pyforge/preflight-full` receipt itself when its HEAD is already on `origin`. When HEAD is not pushed yet, it hands the post to a detached waiter that waits for the push. Run as its own `systemd-run --user --collect` unit (the way to keep its memory out of the Claude app's cgroup), the waiter dies with the unit: the log ends at `preflight: pyforge/preflight-full receipt for <sha>: waiting`, and the Detectors job's last step waits for a status that never comes.

**Why:** PR #2471 (2026-12-03) and PR #2489 (2026-12-04, steward Story 117.48) ran their unit before the push, and both receipts were posted by hand. PR #2490 ran its unit after the push, and its log reads `receipt for b85060a10706: posted`.

**How to apply:** push first, then run the full preflight as a unit, and read the receipt line at the end of its log. If the run came before the push, after pushing the exact commit the green full run journaled, run `pixi run -e pyforge-guild pyforge steward preflight receipt post --sha <that sha>` from the worktree and read its exit code. It posts only a receipt the full run recorded, naming a journal run that is green, full and on that SHA on a clean tree (STEWRD-CAP-159); anything else exits 2 and posts nothing.
