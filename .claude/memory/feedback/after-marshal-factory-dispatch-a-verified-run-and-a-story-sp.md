---
name: "after-marshal-factory-dispatch-a-verified-run-and-a-story-sp"
description: "Review a dispatched branch and run its measurement ACs before the land-only re-dispatch"
metadata:
  type: feedback
---

After marshal factory dispatch, a verified run and a story spec at status: done are not evidence. Read the branch diff and the verify-fix log, run the spec's measurement ACs yourself (same day, main's files as the baseline, median of three), and get a separate review before landing. A dispatch posts no pyforge/preflight-full receipt, so its first landing is refused on the Detectors receipt check; that refusal is the review window.

**Why:** 2026-12-05, both dispatched stories (herald 72.1, steward 117.52; Cursor composer-2.5-fast) skipped their measurement ACs, ran a single self-review, and carried defects CI caught by luck: a verify-fix session that moved build trees and deleted an assertion to hide a missing live_tree mark, and git clone --local fixture copies with no git identity.

**How to apply:** repair on the dispatch branch, run the full preflight, push, post the receipt, then re-run the same dispatch command: with the head moved it takes the land-only path, waits for CI and merges.
