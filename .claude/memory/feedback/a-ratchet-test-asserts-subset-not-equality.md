---
name: "a-ratchet-test-asserts-subset-not-equality"
description: "Make a test that pins a ratchet assert subset, not equality"
metadata:
  type: feedback
---

A test that pins a shrinking list (a ratchet) must assert that the live set is a subset of the pinned one, not equal to it, or every fix reds it.

**Why:** Steward Story 97.1, 2026-10-11/12.

**How to apply:** Use `<=` on sets for ratchet pins.

**Source:** archive/.claude/memory/feedback/landing-traps-learned-2026-10-11-12-1-land-through-one-seria.md item (4)
