---
name: "push-with-tmpdir-off-tmpfs"
description: "Push with TMPDIR off tmpfs; herald's built-site tests fail with EXDEV when the preflight's scratch is on tmpfs"
metadata:
  type: feedback
---

The preflight puts each lane's TMPDIR under a scratch folder made in the shell's TMPDIR, and git push runs the pre-push preflight with that TMPDIR. Herald's built-site tests fail when it is on tmpfs ('No cached compile metadata found', EXDEV), on main too, so that red is the TMPDIR, not the diff. Push with `TMPDIR=$HOME/.cache/pyforge-preflight-tmp/push` (create it first).

**Why:** PR #2412 (2026-11-27).

**How to apply:** Set TMPDIR to a disk folder in the shell that pushes.

**Source:** archive/.claude/memory/feedback/traps-met-rebalancing-the-live-halves-ci-shards-and-cutting.md item (6)
