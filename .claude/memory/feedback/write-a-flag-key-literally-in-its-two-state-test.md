---
name: "write-a-flag-key-literally-in-its-two-state-test"
description: "Write a flag key as a literal next to flag_states in its two-state test; the flag gate reads test files as text"
metadata:
  type: feedback
---

`scripts/flag_gate_check.py` judges a done, flagged story's two-state test by reading the test files its `## Verification` names as text, never importing them. A file runs both states only when it contains the spec's `flag.key` as written, together with the testing kit's `flag_states`. A key imported from a module constant, or a bare `parametrize("flag_on", ...)`, reads as `flag-test-not-two-state`.

**Why:** on 2026-10-08 every group-2 story of marshal Epic 87 hit this, 87.4 and 87.5 among them. The check is a static text match (`runs_both_states`, around line 855 of the script).

**How to apply:** follow `src/shared/packages/pyforge-marshal/tests/unit/test_intent_gap_preserve.py` (about lines 341-372): define the key as a literal at module level (`_PRESERVE_REFS_FLAG = "pyforge.marshal.preserve_refs"`), decorate with `@flag_states(_PRESERVE_REFS_FLAG)`, read `flag_provider[_PRESERVE_REFS_FLAG]`, and assert the literal equals the module's own constant so the two cannot drift.
