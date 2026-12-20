---
name: "pass-outward-push-text-by-file-not-heredoc"
description: "Write commit or capture text that mentions an outward push to a file and pass it by path; the hook reads heredocs"
metadata:
  type: feedback
---

The session hook reads heredoc text: a capture or commit message containing the words for an outward push is refused. Write such text with the file tool and pass it by path (`git commit -F <file>`).

**Why:** PR #2415 (2026-11-27).

**How to apply:** Use -F/--file forms for long messages.

**Source:** archive/.claude/memory/feedback/traps-met-declaring-the-estate-s-python-once-and-moving-pixi.md item (12)
