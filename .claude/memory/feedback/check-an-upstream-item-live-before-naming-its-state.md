---
name: "check-an-upstream-item-live-before-naming-its-state"
description: "Read an upstream issue or PR live (kind, state, merged_at, state_reason) before calling it open, filed or trackable"
metadata:
  type: feedback
---

Before telling anyone an upstream issue or pull request is open, filed or worth tracking, read it live: whether it is an issue or a PR, its state, `merged_at` and `state_reason`. A comment in the repository is a claim as of the day it was written.

**Why:** on 2026-10-08 a `pixi.toml` comment cited conda-recipe-manager "feedstock issue #44" as an open item, and the operator was told to move it to tracking. #44 was a pull request, closed unmerged on 2026-09-01 and superseded by #46; the operator caught it. The comments now say so (`pixi.toml` lines 120-121).

**How to apply:** `gh api repos/<owner>/<repo>/issues/<n> --jq '{pr: (.pull_request != null), state, state_reason}'`, and for a pull request `gh pr view <n> --repo <owner>/<repo> --json state,mergedAt`. Quote what they return; fix any repository comment that disagrees.
