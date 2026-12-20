---
name: "fast-forward-primary-main-before-dispatch"
description: "Fast-forward the primary checkout's main after a chain PR merges and before dispatching its stories, or MRS-DISP-005"
metadata:
  type: feedback
---

`marshal factory dispatch` resolves the story's ticket (`tickets.py find`) and checks it is startable in the PRIMARY checkout's initiative folder (`_bmad-output/program-pyforge/tickets/initiative-pyforge-<station>/`), not on `origin/main`. A story whose chain PR merged a moment ago is refused with MRS-DISP-005 ("no ticket <station>:<ref> in <initiative folder>") while the primary's local `main` is behind.

**Why:** on 2026-10-03 steward 84.5 and herald 35.2 refused MRS-DISP-005 after their chain PR #1797 had merged; the primary checkout's `main` was hours behind. Dispatch takes its repo root from `git rev-parse --git-common-dir`, which names the primary checkout from any worktree, and reads the spec there (`resolve_story_spec_path` in `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py`); only the worktree it provisions starts from `origin/main`. A dispatch landing's finalize fast-forwards a clean primary `main` (Story 51.9), but a hand-merged chain or planning PR does not.

**How to apply:** after a chain or planning PR merges, and before dispatching its stories, confirm the primary checkout is on a clean `main`, then run `git fetch origin && git merge --ff-only origin/main` there. Never commit in the primary. MRS-DISP-005 for a freshly merged story means the primary is stale.
