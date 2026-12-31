---
name: "after-marshal-factory-dispatch-a-verified-run-and-a-story-sp-2"
description: "After a dispatch, review and run measurement ACs; a full preflight before a push is optional"
supersedes: "feedback/after-marshal-factory-dispatch-a-verified-run-and-a-story-sp"
metadata:
  type: feedback
---

After marshal factory dispatch, a verified run and a story spec at status: done are not evidence. Read the branch diff and the verify-fix log, run the spec's measurement ACs yourself (same day, main's files as the baseline, median of three), and get a separate review before landing. CI holds the merge gate. A full local preflight before a push is optional evidence, not a requirement. A dispatch landing is not refused for a missing pyforge/preflight-full receipt: the Detectors job no longer waits for that status. This record supersedes feedback/after-marshal-factory-dispatch-a-verified-run-and-a-story-sp.

Enforcement: detector — src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_matches_the_ci_merge_gate.py
