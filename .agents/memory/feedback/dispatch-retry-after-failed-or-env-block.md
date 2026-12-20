---
name: "dispatch-retry-after-failed-or-env-block"
description: "Re-run a failed story with a single-story dispatch, after merging main into its kept worktree and restoring main's spec"
metadata:
  type: feedback
---

A drain never re-drives a story whose latest run failed or hit an environment block: MRS-DRAIN-005 says it "is never auto-retried", and `--retry-environment-blocks` only skips past it. The override is a newer run, a single-story `marshal factory dispatch <slug> <key>`. That dispatch reuses the story's surviving worktree as it stands, with no sync to origin/main (`_ensure_dispatch_worktree` resolves an existing worktree by branch name, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py`, about line 1795), so the session reads whatever spec that worktree holds.

**Why:** on 2026-10-01 the relaunches of marshal 73.1 and 81.1 each cost a failed attempt first. On 2026-10-02, merging origin/main into blocked story 82.7's worktree raised no conflict on its spec, yet blended main's re-spec with the blocked run's `status: blocked` and its `## Auto Run Result`; the re-dispatch would have read a blocked spec.

**How to apply:** fix the cause; merge origin/main into the worktree; run `git diff --quiet origin/main -- <spec>` and, if it differs, `git checkout origin/main -- <spec>` and commit; restore any saved attempt patch as a commit; then dispatch the story singly while no other session on the station is launching or finalizing.
