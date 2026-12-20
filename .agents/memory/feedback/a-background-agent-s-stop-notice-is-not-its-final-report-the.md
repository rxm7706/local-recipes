---
name: "a-background-agent-s-stop-notice-is-not-its-final-report-the"
description: "A background agent's stop notice is not its final report; confirm the branch, PR or plan status before acting"
metadata:
  type: feedback
---

A background agent's stop notice is not its final report: the notice can fire each time the agent pauses with no live child, for example while it waits on its own subagent. Treat a session as finished only on its final report, then confirm the branch, the pull request or the plan status it names.

**Why:** on 2026-08-22 an interim 'waiting for the implementation subagent' result read as a finished run. Acting on a session's interim state is the failure class the operator named on 2026-12-19.

**How to apply:** on a notice, read what the agent says it did and check it (git log on its branch, the pull request's state, the plan's status) before starting the next step.

Enforcement: prose — this record
