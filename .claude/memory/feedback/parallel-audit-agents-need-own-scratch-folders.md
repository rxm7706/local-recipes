---
name: "parallel-audit-agents-need-own-scratch-folders"
description: "Give each parallel agent its own scratch subfolder in its brief; agents share one scratch directory and overwrite files"
metadata:
  type: feedback
---

Parallel subagents started from one session share that session's scratch directory. Name an exact, unique folder for each agent in its brief (for example `<scratch>/<station>/`) and tell it to write nowhere else; "temp files go under /tmp" is not enough.

**Why:** on 2026-11-10 nine audit agents ran in parallel with a brief that said only `/tmp`. They all wrote into the scratch root, and one reported another agent overwriting its `caps.json` mid-run. It noticed and re-ran, so no finding was lost, but a silent overwrite would have fed one station's data into another station's report. Generic file names (`caps.json`, `q1.py`) collide first.

**How to apply:** in every parallel brief, give each agent its folder path and have its report name the files it wrote there.
