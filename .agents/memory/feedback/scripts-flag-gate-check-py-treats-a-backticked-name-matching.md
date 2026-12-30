---
name: "scripts-flag-gate-check-py-treats-a-backticked-name-matching"
description: "Do not backtick a fixture flag key that matches the gate's test-file name pattern in a built Story Verification section"
metadata:
  type: feedback
---

scripts/flag_gate_check.py treats a backticked name matching *.test.* as a test file. A built Story whose Verification names pyforge.test.second fails flag-test-file-missing.

Enforcement: detector — flag_gate_check
