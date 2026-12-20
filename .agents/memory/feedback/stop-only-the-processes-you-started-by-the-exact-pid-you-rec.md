---
name: "stop-only-the-processes-you-started-by-the-exact-pid-you-rec"
description: "Stop only processes you started, by their recorded PID; never pkill -f, killall or a kill by name or pattern"
metadata:
  type: feedback
---

Stop only the processes you started, by the exact PID you recorded when you started them; never pkill -f, killall or any kill by name or pattern.

**Why:** several sessions run the same commands on one machine (preflights, test runs, local services), so a kill by pattern stops theirs too, and it can match your own shell (pgrep-f-matches-its-own-wait-loop).

**How to apply:** record $! (or the PID a tool reports) at start and kill that PID. To find a stray, list with ps -eo pid,args, read its working directory under /proc/<pid>/cwd, and stop only one you can prove is yours; report any other.

Enforcement: prose — this record
