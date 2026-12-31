---
name: "a-green-full-pr-preflight-on-a-clean-tree-still-posts-its-py"
description: "A systemd-unit full preflight still posts its receipt; Detectors no longer waits for it"
supersedes: "feedback/a-full-pr-preflight-run-as-its-own-systemd-run-user-collect"
metadata:
  type: feedback
---

A green full pr-preflight on a clean tree still posts its pyforge/preflight-full receipt when its HEAD is already on origin. When HEAD is not pushed yet, it hands the post to a detached waiter that waits for the push. Run as its own systemd-run --user --collect unit, the waiter dies with the unit, so post the receipt by hand after the push if the optional receipt is wanted. The Detectors job no longer waits for that status. A full local preflight before a push is optional evidence, not a requirement. This record supersedes feedback/a-full-pr-preflight-run-as-its-own-systemd-run-user-collect.

Enforcement: detector — src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_matches_the_ci_merge_gate.py
