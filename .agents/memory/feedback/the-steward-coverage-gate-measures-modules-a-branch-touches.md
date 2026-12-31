---
name: "the-steward-coverage-gate-measures-modules-a-branch-touches"
description: "A new steward module needs steward unit tests; tests/scripts do not count toward the coverage floor"
metadata:
  type: feedback
---

The steward coverage gate measures modules a branch touches from the steward unit and live reports. tests/scripts can prove the hook and still leave a new steward module under the 80 percent floor. Story 241.4 review FAIL at 828bd4b5f2: pre_push_gate.py sat at 57 percent until steward tests imported it.

Enforcement: detector — tests/scripts/test_coverage_gates_ci_driver.py
