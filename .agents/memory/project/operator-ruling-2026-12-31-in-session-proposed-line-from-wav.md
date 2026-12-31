---
name: "operator-ruling-2026-12-31-in-session-proposed-line-from-wav"
description: "Wave 4+: combine ready Stories into one PR; build stays one Story per worktree"
metadata:
  type: project
---

Operator ruling 2026-12-31, in session. Proposed line: "From Wave 4, land ready Stories in one PR when review PASS, after-deps, and mergeable surfaces all hold; build stays one Story per worktree." Operator answer: "yes".

Build stays one agent, one worktree, one Story. Combine only at land time, and only when every Story in the PR has an independent review PASS, every after-dep is already on main or inside the same PR, and overlapping paths are only memlogs, flags, or the spec-surface baseline, or are otherwise mergeable. Do not combine a Story that still waits on one outside the PR, a Story whose review is FAIL, or files that conflict.

Enforcement: prose — this coordinator
