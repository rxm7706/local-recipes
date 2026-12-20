---
name: "quote-heredoc-delimiter-with-markdown"
description: "Quote the heredoc delimiter (<<'EOF') whenever the body holds backticks or $(...); an unquoted one runs them"
metadata:
  type: feedback
---

An unquoted heredoc delimiter (`<<EOF`, `<<PY`) lets the shell run command substitution over the body, so every backticked span and every `$(...)` in pasted markdown or prose executes as a command. Quote the delimiter (`<<'EOF'`), or write the text to a file first and pass the file.

**Why:** on 2026-10-02 (marshal Story 82.4) an unquoted `<<PY` body full of backticked `pixi run ...` and `git stash` spans started the whole station suite, hung `patch` on stdin, and would have run `git stash` in a shared worktree. Nothing tracked changed only because the tree happened to be clean.

**How to apply:** any shell call whose body carries backticks or `$(` from prose (spec text, triage logs, review results) gets a quoted delimiter. If such a call times out unexpectedly, check `ps` for its child processes before retrying.
