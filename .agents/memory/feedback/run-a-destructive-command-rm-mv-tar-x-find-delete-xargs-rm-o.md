---
name: "run-a-destructive-command-rm-mv-tar-x-find-delete-xargs-rm-o"
description: "Run rm, mv, tar -x, find -delete and xargs rm only on absolute paths; never pipe git ls-files into a delete"
metadata:
  type: feedback
---

Run a destructive command (rm, mv, tar -x, find -delete, xargs rm) only on absolute paths, or after an explicit cd <dir> && in the same command, and never pipe git ls-files into a destructive command.

**Why:** on 2026-10-16 a reviewer subagent set up a scratch copy with git -C <copy> ls-files -z | xargs -0 rm -f. git -C printed paths relative to the copy, but rm ran in the shell's own directory, which in that harness resets to the primary checkout on every call, and it deleted all 26,286 tracked files there. git -C changes git's directory, never the shell's.

**How to apply:** extract a scratch tree with git archive <sha> | tar -x -C <absolute dir>. After any agent reports touching the primary checkout, read git status --porcelain and git diff --stat there before trusting it. Related: use-absolute-paths-and-subshells-for-cd.

Enforcement: prose — this record
