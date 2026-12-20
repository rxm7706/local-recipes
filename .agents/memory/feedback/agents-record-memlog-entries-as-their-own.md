---
name: "agents-record-memlog-entries-as-their-own"
description: "Record a memlog entry as the agent's own and quote the operator's ruling in its text; an agent's --by user is refused"
metadata:
  type: feedback
---

`memlog.py append --by user` from an agent session is refused by the permission classifier. Append the entry as the agent's and quote the operator's words in the text ("operator ruling <date>: '<words>'").

**Why:** 2026-11-25, closing fifteen named-blocker rows in one change.

**How to apply:** Never attribute a memlog entry to the user from an agent; quote the ruling instead.

**Source:** archive/.claude/memory/feedback/traps-met-closing-fifteen-named-blocker-rows-in-one-change-2.md item (2)
