---
name: "a-skip-of-local-preflight-is-not-denied-by-the-session-hook"
description: "A skip of local preflight is not denied by the session hook"
supersedes: "feedback/after-pyforge-preflight-scope-full-pr-preflight-exits-0-on-a"
metadata:
  type: feedback
---

A skip of local preflight is not denied by the session hook. After a green full run a plain git push still works, and PYFORGE_PREFLIGHT=off or PYFORGE_PREFLIGHT_SKIP=1 is a journaled opt-out. This record supersedes feedback/after-pyforge-preflight-scope-full-pr-preflight-exits-0-on-a.

Enforcement: prose — this record
