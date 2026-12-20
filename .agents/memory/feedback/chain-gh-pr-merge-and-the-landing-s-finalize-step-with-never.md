---
name: "chain-gh-pr-merge-and-the-landing-s-finalize-step-with-never"
description: "Chain a merge and its finalize with &&, never ;, so a failed merge never promotes the story"
metadata:
  type: feedback
---

Chain gh pr merge and the landing's finalize step with &&, never with ;. With ;, finalize runs after a merge that failed, and promotes the story's ledger row to done for a pull request that did not merge.

**Why:** on 2026-10-13 a draft pull request failed to merge and the finalize that followed it on the same line promoted Story 102.2 early, leaving a false done row to unwind.

**How to apply:** write merge && finalize, or run finalize as its own step after reading the merge's exit code and the pull request's merged state.

Enforcement: prose — this record
