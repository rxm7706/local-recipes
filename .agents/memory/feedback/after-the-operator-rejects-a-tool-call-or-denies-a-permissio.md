---
name: "after-the-operator-rejects-a-tool-call-or-denies-a-permissio"
description: "After a rejected tool call, stop, re-list the options and wait for the operator's pick, even after a 'continue'"
metadata:
  type: feedback
---

After the operator rejects a tool call or denies a permission prompt, stop: re-list the options that were on the table and wait for the operator's pick. Never retry a variant or choose a path silently, even after a 'continue'.

**Why:** a 'no' asks to redirect, rescope or stop. On 2026-06-28, after a rejected version bump and a 'continue', the agent picked a path; the operator wanted the options repeated and confirmed.

**How to apply:** this holds in every harness that has a permission prompt. A session-hook denial is the other case (a-session-hook-denial-ends-that-step-for-a-subagent-as-for-t).

Enforcement: prose — this record
