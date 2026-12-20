---
name: "a-subagent-brief-allows-shell-and-file-tools-only-and-bars-e"
description: "A subagent brief allows shell and file tools only and bars every MCP tool; nobody answers its permission prompt"
metadata:
  type: feedback
---

A subagent brief allows shell and file tools only and bars every MCP tool, above all a terminal MCP tool: nobody answers the tool's permission prompt, and the subagent stalls until someone notices.

**Why:** on 2026-12-12 a subagent sat four hours on a permission prompt nobody could answer. The checked-in session hook's matchers (`.claude/settings.json`) cover the shell, file edits and three submission tools, not every MCP tool, so nothing refuses the call.

**How to apply:** put the line in every brief, beside where the subagent's scratch goes. Ruling (ek) of 2026-12-19, principle P5, puts it in a brief template.

Enforcement: prose — this record
