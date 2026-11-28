---
name: "hand-build-a-fix-when-mrs-disp-034-deadlocks"
description: "When MRS-DISP-034 blocks the fix main needs, hand-build that story outside dispatch and finalize it"
metadata:
  type: feedback
---

MRS-DISP-034 can deadlock: a fix story that unblocks main cannot dispatch while an overlapping in-flight story waits on that fix. Hand-build the fix outside dispatch (an implementer agent plus orchestrator verification), land it with the `Merge <slug>/<key> into main` subject, and run `pixi run -e pyforge-guild python -m pyforge.marshal.dispatch_land_finalize <project-slug> <story-key> [<worktree>] --landing-subject "Merge <slug>/<key> into main"` (positional slug and key are required; `--help` lists the rest).

**Why:** 2026-10-11/12.

**How to apply:** Identify the deadlock from the refusal code before re-dispatching.

**Source:** archive/.claude/memory/feedback/landing-traps-learned-2026-10-11-12-1-land-through-one-seria.md item (2)
