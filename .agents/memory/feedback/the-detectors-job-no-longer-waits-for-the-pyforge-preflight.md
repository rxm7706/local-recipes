---
name: "the-detectors-job-no-longer-waits-for-the-pyforge-preflight"
description: "The Detectors job no longer waits for pyforge/preflight-full; the receipt is optional evidence"
supersedes: "feedback/the-detectors-job-s-last-step-waits-preflight-receipt-wait-6"
metadata:
  type: feedback
---

The Detectors job no longer waits for the pyforge/preflight-full commit status. A green full pr-preflight still posts that status as optional evidence. CI's blocking detectors and suites hold the merge gate. A full local preflight before a push is optional. This record supersedes feedback/the-detectors-job-s-last-step-waits-preflight-receipt-wait-6.

Enforcement: detector — src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_matches_the_ci_merge_gate.py
