---
name: "never-put-an-expensive-fallback-in-a-candidate-tuple"
description: "Never build an expensive fallback (resolve()) inside a candidate tuple; a tuple evaluates every element eagerly"
metadata:
  type: feedback
---

A tuple of candidates evaluates every element eagerly: `for c, b in ((x, root), (p.resolve(), root.resolve()))` resolved both paths on every call, though the first candidate almost always matched. Try the cheap candidate first and compute the fallback only when it fails.

**Why:** PR #2440 (2026-11-27).

**How to apply:** Write fallbacks as a second branch, not as a later tuple element.

**Source:** archive/.claude/memory/feedback/traps-met-speeding-the-flag-scripts-2026-11-27-pr-2440-docto.md item (3)
