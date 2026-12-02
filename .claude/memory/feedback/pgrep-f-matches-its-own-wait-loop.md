---
name: "pgrep-f-matches-its-own-wait-loop"
description: "Never wait on or kill a job with pgrep -f or pkill -f on a pattern your own command line holds; use a PID or output file"
metadata:
  type: feedback
---

`pgrep -f`, `pkill -f` and `ps ... | awk '/pattern/'` match full command lines, and the shell that runs your command carries the whole command text in its argv. A `while pgrep -f '<pattern>'; do sleep 15; done` waiter therefore finds itself and never exits, and `pkill -f '<pattern>'` kills the calling shell. The `[x]yz` bracket trick does not help, because the pattern words are still in that shell's argv.

**Why:** on 2026-10-03 a `while pgrep -f 'push_retry.sh .*core-surface'` waiter hung for about 40 minutes with two queued pushes behind it. On 2026-10-04 a `pkill -f` and an `awk '/[x]yz .*abc/'` match each hit the agent's own shell within one hour; exit 144 killed the command partway.

**How to apply:** run jobs that must be serial in one command (`a; b`). Wait on a PID (`while kill -0 <pid>; do sleep 10; done`) or on an output file. Find a target process by `/proc/<pid>/cwd` (a worktree path, say) or by its exact parent PID, and kill explicit PIDs. Put any pattern-based process detection in a script file, so the pattern is not in the matching process's argv.
