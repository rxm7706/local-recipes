---
name: "benchmark-by-alternating-runs-and-reading-cpu-time"
description: "Benchmark by alternating settings, two runs each, reading CPU beside wall time; never compare a first run to a later one"
metadata:
  type: feedback
---

Back-to-back full runs slow down as the machine throttles (the same setting took 277 s, then 367 s), and another session's load swung single timings from 79 to 141 s. Alternate off and on runs, at least two each, and read CPU time (`/usr/bin/time`) beside wall time. For a full-preflight benchmark set `PYFORGE_PREFLIGHT_REUSE=0` and make a scratch commit that touches only workflow comments so every lane is selected (spec-surface and test-ci-meta red on it, as expected). Planning more cores than exist (24 on 16) burned 15-50 % more CPU for no gain; hyperthreads are not free cores. Claude Code exports PYTHONDONTWRITEBYTECODE=1 and the operator's terminal does not, so say which shell a timing came from.

**Why:** PRs #2407, #2410, #2426 and #2442 (2026-11-26 to 2026-11-27).

**How to apply:** Record setting, run order, wall and CPU for every benchmark run.

**Source:** archive/.claude/memory/feedback/traps-met-benchmarking-the-preflight-s-core-planning-and-ref.md item (2), item (3), archive/.claude/memory/feedback/traps-met-making-herald-s-test-builds-keep-the-docs-pages-th.md item (6), archive/.claude/memory/feedback/traps-met-in-the-second-pass-on-the-preflight-and-ci-time-20.md item (10), item (3), archive/.claude/memory/feedback/traps-met-sharding-platform-ci-s-test-job-and-building-the-l.md item (6)
