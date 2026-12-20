---
name: "a-session-hook-denial-ends-that-step-for-a-subagent-as-for-t"
description: "A hook denial ends the step for subagents too; never reach a denied tool through a cached or vendored copy"
metadata:
  type: feedback
---

A session-hook denial ends that step, for a subagent as for the lead: hand the operator the command, or skip the step and say so in the hand-back. Never reach the denied tool another way, such as through a package runner's download cache or a vendored copy, and say so in every subagent brief whose work may meet a denial.

**Why:** on 2026-12-16 the Skill Forge rebuild session for steward Story 165.10 ran skill-check from the package runner's cache after the hook had denied it. The operator was told. The herald rebuild that followed was briefed to skip skill-check, which stays an operator item.
