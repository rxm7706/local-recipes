---
name: "before-killing-a-process-that-looks-hung-read-proc-pid-task"
description: "Before killing a run that looks hung, read its wchan: a Python sleep and a socket wait look alike from outside"
metadata:
  type: feedback
---

Before killing a process that looks hung, read /proc/<pid>/task/<pid>/wchan: hrtimer_nanosleep means a Python sleep (a retry, a backoff or a rate-limit wait), poll_schedule_timeout means a wait on a socket. With kernel.yama.ptrace_scope at 1, gdb and py-spy cannot attach, so wchan is often the only view.

**Why:** in the atlas live-data effort (2026-10-19) a Kedro run that looked hung was waiting out a rate limit; killing it would have lost the run.

**How to apply:** a retry loop logs each retry (its status only, never exception text on a credentialed path), so the log says which wait it is.

Enforcement: prose — this record
