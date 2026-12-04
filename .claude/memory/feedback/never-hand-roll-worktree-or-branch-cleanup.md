---
name: "never-hand-roll-worktree-or-branch-cleanup"
description: "Never hand-roll worktree or branch cleanup; an empty git status --porcelain hides ignored state. Use worktree_sweep.py"
metadata:
  type: feedback
---

An empty `git status --porcelain` does not make a worktree disposable: it omits gitignored files, which is where a loop home keeps its runtime state. Clean worktrees and branches only with `scripts/worktree_sweep.py` (dry run, then `--execute`; `--delete-merged-local-branches` for local branches; `--remote` for origin), whose verdicts keep loop homes, locked worktrees, worktrees with a live process cwd and the protected prefixes. The procedure is in `docs/how-to/manage-worktrees-with-bmad.md`. The one exception is an unmerged branch the operator names that no sweep verb deletes: delete-an-unmerged-branch-only-after-an-archive-tag-holds-it.

**Why:** on 2026-10-04 a hand-written cleanup, approved by tier ("merged into main", "closed PRs", "old bmad-loop"), ran `git worktree remove --force` on every worktree with an empty porcelain status and deleted the matching branches. It removed the eight station loop homes with their run history, their `loop/` branches (counted as merged because their tips were ancestors of main) and 41 `attempt-preserve/` branches.

**How to apply:** an operator's approval of a tier does not override a repository protection the tier happens to include; say so and keep the protected refs. The session hook denies deleting a loop home or a protected ref (`protected-ref-deletion` in `docs/governance/guild-roster.json`), but a harness without the hook relies on this rule alone.
