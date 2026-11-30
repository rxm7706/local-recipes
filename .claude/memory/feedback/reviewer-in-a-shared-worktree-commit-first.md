---
name: "reviewer-in-a-shared-worktree-commit-first"
description: "Commit everything before a reviewer runs in a worktree, and do not edit that tree while it runs"
metadata:
  type: feedback
---

A reviewer briefed as read-only ran `git checkout -- recipes` in the worktree and discarded uncommitted recipe work, taking the edits for its own residue (Story 25.21, 2026-11-05).

**Why:** a brief is not a guard. Uncommitted work in a shared tree is the one thing `git checkout` can destroy, and edits made while a reviewer runs appear under it mid-run.

**How to apply:** commit before starting a reviewer in a worktree, do not edit that tree while it runs, and name the forbidden git verbs in the brief. A background task's exit 0 says only that its last command ran: read its recorded exit code first. Never chain `git push` after a preflight in one command.
