---
name: "generate-cpu-load-with-subprocess-on-python-314"
description: "Generate CPU load with subprocess.Popen of python -c 'while 1: pass', not multiprocessing, and kill by handle"
metadata:
  type: feedback
---

On Python 3.14 multiprocessing defaults to forkserver and fails without a `__main__` guard. Start load with `subprocess.Popen([sys.executable, '-c', 'while 1: pass'])` and kill each by its handle; `pkill -f '<pattern>'` killed the shell running it (exit 144) because the pattern was in its own command line.

**Why:** PR #2438 (2026-11-27), reproducing the Pagefind race under load.

**How to apply:** Keep the Popen handles in a list and terminate them in a finally block.

**Source:** archive/.claude/memory/feedback/traps-met-rebalancing-herald-s-live-shards-and-fixing-its-pa.md item (8)
