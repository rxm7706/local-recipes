---
name: "dispatch-a-security-sensitive-story-with-hold-landing"
description: "Dispatch a security-sensitive story with --hold-landing so an independent review gates its merge"
metadata:
  type: feedback
---

A first-run `marshal factory dispatch` merges the story by itself once its in-session review and verification pass. For a story that touches security (authentication, a network listener, a guard, secrets), pass `--hold-landing`: verification still runs, but the PR opens as a draft and the run journals held-for-review instead of merging (Story 83.18), so a review outside the session gates the merge.

**Why:** on 2026-10-10 marshal 87.4 landed on its own; the review after landing found a disconnect busy-loop, a denial-of-service bug, so its feature flag went dark again and Story 87.5 was minted to fix it.

**How to apply:** `pixi run -e pyforge-guild marshal factory dispatch <slug> <story> --hold-landing`. Review the draft's diff against the Spec in a separate session; record a failed review in the story spec. When it passes, re-dispatch the story: a held run takes the land-only path, with no new session.
