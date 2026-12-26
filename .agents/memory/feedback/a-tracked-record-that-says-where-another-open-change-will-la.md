---
name: "a-tracked-record-that-says-where-another-open-change-will-la"
description: "Never write another open change's merge order into a tracked record; say what main holds at a named commit"
metadata:
  type: feedback
---

A tracked record that says where another open change will land relative to yours ("merges after this one", "main does not hold the files yet") goes false the moment the order changes, and no detector reads it. Say what main holds at a named commit, and read every such sentence again after each merge of main into the branch.
**Why:** 2026-12-24, the closure of steward Epic 180 (pull request 24). The epic's Boundaries, its retrospective and two memlog lines said that the pyforge-pipeline-workbench change merges after the closure and that main did not hold the four knowledge bases. That change merged while the closure's gate ran. The gate was stopped, main merged in, three statements corrected, a memlog line appended to correct two lines that cannot be edited, and the gate run again.
**How to apply:** write "main at <commit> holds X" or "the files are not on main at <commit>". For a hand-over to another change, name that change by its branch and say what it carries, with no word on order. After merging main, search the branch's own diff for "after this one", "not on main", "lands after" and "merges after" before the gate.

Enforcement: prose — this record
