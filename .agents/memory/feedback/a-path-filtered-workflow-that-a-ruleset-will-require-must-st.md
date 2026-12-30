---
name: "a-path-filtered-workflow-that-a-ruleset-will-require-must-st"
description: "A required path-filtered workflow reports one summary check on every pull request"
metadata:
  type: feedback
---

A path-filtered workflow that a ruleset will require must start on every pull request and report one uniquely named summary check; suite jobs stay gated on a changes job so untouched pull requests skip the work and the summary still passes.

Enforcement: detector — tests/meta/test_summary_checks_workflows.py and protected_refs_ruleset_check
