---
name: "give-a-background-agent-one-story-and-land-it-before-the-nex"
description: "Give a background agent one story and land it first; check worktrees and PRs before relaunching a 'killed' one"
metadata:
  type: feedback
---

Give a background agent one story and land it before the next; never hand one agent a whole backlog. Before relaunching a story whose agent reads as killed, check git worktree list and the open and merged pull requests for its branch.

**Why:** an agent handed a backlog was stopped by a no-progress watchdog while its nested subagent kept working; the 'killed' agent then kept landing, and a fresh duplicate nearly landed the same story twice.

**How to apply:** one agent, one story, one landing. A killed notice is a question, not a fact; see the stop-notice record in this hub.

Enforcement: prose — this record
