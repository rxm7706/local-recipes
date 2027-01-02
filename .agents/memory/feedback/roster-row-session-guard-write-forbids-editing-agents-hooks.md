---
name: "roster-row-session-guard-write-forbids-editing-agents-hooks"
description: "A session-hook gate consult lands only by an operator patch"
metadata:
  type: feedback
hub: "git-worktree-hooks"
---

Roster row session-guard-write forbids editing .agents/hooks/pre-shell.py, docs/governance/guild-roster.json session_denials, and the files that register the session hook in a Story worktree. When a Story needs the session-denials hook to consult pyforge.guild.gate.session_denials, prepare the change and its tests on a scratch clone, leave the patch for the operator, keep the result follow-up and its tracked twin, and do not apply the patch to the worktree or the primary checkout.

Enforcement: hook — docs/governance/guild-roster.json session-guard-write
