---
name: "story-241-2-review-tests-of-the-prove-rows-gate-switch-must"
description: "Prove-rows tests read pyforge.steward.gate.prove_rows from origin/main through enabled, never a stub of that reader"
metadata:
  type: feedback
---

Story 241.2 review: tests of the prove-rows gate switch must call prove_rows_gate.enabled against a fixture repo whose origin/main carries flags.json. Stubbing enabled, or stubbing prove=lambda for the none and fail CI-step cases, hides the reader and the whole-fix proof.

Enforcement: prose — independent review of steward Story 241.2
