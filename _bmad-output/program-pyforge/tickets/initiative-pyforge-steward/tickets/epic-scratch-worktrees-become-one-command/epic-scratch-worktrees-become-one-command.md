---
type: epic
title: "Scratch worktrees become one command"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-76, STEWRD-CAP-77, STEWRD-CAP-104, STEWRD-CAP-105, STEWRD-CAP-106, STEWRD-CAP-107, STEWRD-CAP-108, STEWRD-CAP-155, STEWRD-CAP-157, STEWRD-CAP-158]
sources: []
companions: []
after: []
status: done
risk: low
---

# Scratch worktrees become one command

## Description

**Spec binding.** Decomposes `spec-scratch-worktree-lifecycle` (this station's specs/ dir;
authored 2026-08-14 from the best-evidenced dream of its batch — the hand-typed five-step
scratch-worktree ritual observed a dozen-plus times in one session's landing passes).
Deliberately deferred while the Epic 10-12 run was live (feed mutation under a live run is
the stuck-baseline failure mode); decomposed at the run's stop. Quick-dev-sized by design —
prefer `bmad-build` over a loop re-spin for these two stories if hand-picked.

## Outcome

Spec binding.

## Requirements

- STEWRD-CAP-76: repo sets + coordinated start
- STEWRD-CAP-77: set-level status + safe teardown
- STEWRD-CAP-104: `workspace start` creates a scratch worktree on a new branch
- STEWRD-CAP-105: `workspace ls` enumerates the tool's open worktrees, no git subprocess
- STEWRD-CAP-106: `workspace status` reports dirty, ahead and merged per worktree
- STEWRD-CAP-107: `workspace clean` removes merged worktrees, archived rather than deleted
- STEWRD-CAP-108: only the worktrees it created; Marshal's loop-homes stay invisible
- STEWRD-CAP-155: `workspace clean` archives the work, never the environments, and one undecidable record never stops the sweep
- STEWRD-CAP-157: `workspace clean` keeps a note, not a tarball, for a worktree already on its source
- STEWRD-CAP-158: steward reads `origin/main` and its own branches by their full refs

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-76, STEWRD-CAP-77, STEWRD-CAP-104, STEWRD-CAP-105, STEWRD-CAP-106, STEWRD-CAP-107, STEWRD-CAP-108, STEWRD-CAP-155, STEWRD-CAP-157, STEWRD-CAP-158 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 13` (ledger key `epic-13`: done).
