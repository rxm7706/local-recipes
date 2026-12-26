---
name: "never-rm-a-path-built-from-shell-variables"
description: "Never rm a path built from unquoted shell variables; write literal absolute paths or \"${VAR:?}\""
metadata:
  type: feedback
---

Claude Code's built-in safety check refuses `rm -rf $A/$B` on unquoted variables and does not run the rest of the command. Use literal absolute paths, `"${VAR:?}"`, or `find <literal path> -type f -delete`.

**Why:** 2026-11-26 cleanup and PR #2431 (2026-11-27).

**How to apply:** Spell the path out before any recursive delete.

