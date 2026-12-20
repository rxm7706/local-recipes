---
name: "in-a-worktree-isolated-session-switching-the-session-to-anot"
description: "Wait for a background subagent to finish before switching the session's worktree; the guard then refuses its Bash"
metadata:
  type: feedback
---

In a worktree-isolated session, switching the session to another worktree (EnterWorktree with path) while a background subagent is working in the first one makes the isolation guard refuse that subagent's Bash calls ("this command names git in a form too complex to verify that it stays inside the worktree"); its review then runs on Read alone and leaves checks unrun.

**Why:** 2026-12-06: a reviewer of marshal Story 25.8 was cut off mid-review when the session switched to the retirement worktree.

**How to apply:** Wait for every background subagent working in a worktree to report before switching the session away from it, or brief the subagent to work only in the worktree the session will be in. A long systemd-run preflight unit is not affected; it runs outside the session.
