---
name: "promote-a-dispatch-twin-before-removing-its-worktree"
description: "After a dispatch lands, check the tracked spec has its Auto Run Result; if not, copy in the worktree's Tier-3 twin"
metadata:
  type: feedback
---

A dispatched session can write its Review Triage Log, `## Auto Run Result` and `deferred:` items to a Tier-3 twin, `<slug>/implementation-artifacts/spec-<key>-*.md` inside its dispatch worktree, and only flip `status:` on the tracked spec. Finalize does not merge that twin in: `_already_promoted_keys` (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/deploy.py`) counts any valid, committed tracked spec as already promoted, and every minted story has one. This is item (6) of the 2026-09-19 entry in `docs/dreams/pyforge-marshal.md`, still open.

**Why:** marshal 50.5 landed on 2026-09-18 with only a status flip on its tracked spec, which was left at `in-progress`; 51.2 and 51.9 needed the same hand promotion. The twin is untracked, so removing the worktree deletes the record and the deferrals the ledger would otherwise get.

**How to apply:** after every dispatch landing, run `grep -c '^## Auto Run Result'` on the tracked spec. If it prints 0 and `.worktrees/dispatch-<slug>-<key>` holds a twin, copy the twin over the tracked spec (restore the title prefix, `type:` and Binding the session dropped), run `python scripts/deferred_work_intake.py --fix --project <short-name>` (`marshal`, not `pyforge-marshal`), and land it in a fallout PR with the `maintenance` label. Do it before the worktree is removed.
