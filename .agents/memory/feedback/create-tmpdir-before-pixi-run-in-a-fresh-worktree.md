---
name: "create-tmpdir-before-pixi-run-in-a-fresh-worktree"
description: "Create the folder TMPDIR names before pixi run; a missing TMPDIR fails environment activation"
metadata:
  type: feedback
---

`pixi run -e site docs-site-install` (and any activation) fails with "failed to activate 'site' … No such file or directory" when `TMPDIR` names a folder that does not exist, as it can in a fresh worktree.

**Why:** PR #2426 (2026-11-27).

**How to apply:** `mkdir -p "$TMPDIR"` before the first pixi run in a new shell or worktree.

**Source:** archive/.claude/memory/feedback/traps-met-making-herald-s-test-builds-keep-the-docs-pages-th.md item (8)
