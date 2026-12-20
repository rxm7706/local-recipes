---
name: "edit-planning-text-plans-tickets-ledgers-dream-addenda-with"
description: "Edit planning text with an anchored script: each old text must occur exactly once, or nothing changes"
metadata:
  type: feedback
---

Edit planning text (plans, tickets, ledgers, Dream addenda) with an anchored script in your scratch folder: each old text must occur exactly once in its file, or the script changes nothing and says which anchor failed. Never an unanchored sed or a heredoc that rewrites planning text.

**Why:** an unanchored replace silently edits a second match, or none, and a planning file has no test that notices; only a detector run much later does, if at all.

**How to apply:** for each edit, assert the count is one before replacing, and read the diff before committing. Requirement lines still change only through bmad-agent-po.

Enforcement: prose — this record
