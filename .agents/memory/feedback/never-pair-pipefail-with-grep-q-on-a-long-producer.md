---
name: "never-pair-pipefail-with-grep-q-on-a-long-producer"
description: "Never branch on producer | grep -q under set -o pipefail; the producer's SIGPIPE turns a match into exit 141"
metadata:
  type: feedback
---

`grep -q` exits at its first match; the command feeding it then dies of SIGPIPE on its next write, and under `set -o pipefail` the pipeline returns that failure (141) instead of grep's 0. A watcher or check that branches on `producer | grep -q pattern` therefore reads a successful match as "not found" whenever the producer still had output to write, and fails quietly.

**Why:** 2026-08-09, the fleet landing pass's escalation handler: written with `set -o pipefail` and a `… | grep -q` test, it missed every match for two hours. Re-checked 2026-12-02 in bash: `set -o pipefail; seq 1 200000 | grep -q 5` exits 141, the same pipeline without `pipefail` exits 0.

**How to apply:** In a script with `pipefail`, feed grep without a pipe (`grep -q pattern <(producer)`, or a file), or capture first (`out=$(producer); grep -q pattern <<<"$out"`), or drop `-q` and send grep's output to `/dev/null` so it reads to the end. Better, read a structured field directly (a JSON key in the run's state file) instead of grepping process or log text.
