---
name: "flag-gate-check-judges-a-built-story-as-done-and-reads-every"
description: "A built flagged Story whose Verification names a deleted test file reds flag-gate-check"
metadata:
  type: feedback
---

flag_gate_check judges a built Story as done and reads every backticked test_*.py path in the Story Verification plus the result Verification & AC Proof. Story 246.1 requires tests/scripts/test_agents_md_holds_no_planning_freeze_line.py and tests/scripts/test_spent_bmad_v7_scripts_have_left.py to be absent, and the landed Story Verification still names those paths, so detectors-ci exits 1 with flag-test-file-missing once status is built. Rewrite those Verification lines through bmad-agent-po so they name the remaining meta-test, not the deleted files.

Enforcement: detector — flag_gate_check
