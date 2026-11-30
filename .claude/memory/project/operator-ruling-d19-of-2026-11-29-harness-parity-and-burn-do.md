---
name: "operator-ruling-d19-of-2026-11-29-harness-parity-and-burn-do"
description: "D19: pr-preflight puts its scratch on disk, in the user cache, when TMPDIR is unset or in memory"
metadata:
  type: project
---

Operator ruling D19 of 2026-11-29 (harness-parity and burn-down gates; the Tier-3 gap analysis HARNESS-PARITY-GAP-ANALYSIS.md section 1): pr-preflight defaults its scratch to the user's cache (pyforge-preflight-tmp) when TMPDIR is unset or in memory (tmpfs or ramfs).
