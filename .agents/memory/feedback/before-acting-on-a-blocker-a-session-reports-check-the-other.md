---
name: "before-acting-on-a-blocker-a-session-reports-check-the-other"
description: "Before acting on a blocker a session reports, check its linked sessions and their branches for the same work"
metadata:
  type: feedback
---

Before acting on a blocker a session reports, check the other sessions linked to it, and their branches, for the same work.

**Why:** on 2026-12-19 a session's own sub-session was already minting the ids and the Story that the lead's builder then minted to clear the blocker that session had reported.

**How to apply:** list the linked sessions and each one's branch (git log origin/main..<branch>), and act only on work nobody else holds.

Enforcement: prose — this record
