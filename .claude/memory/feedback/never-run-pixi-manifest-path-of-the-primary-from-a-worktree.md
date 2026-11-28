---
name: "never-run-pixi-manifest-path-of-the-primary-from-a-worktree"
description: "Never run pixi run --manifest-path <primary>/pixi.toml from a worktree; the task runs from the primary root"
metadata:
  type: feedback
---

`pixi run --manifest-path <primary>/pixi.toml` runs the task from the primary checkout's root: a ledger sync run that way wrote the primary's tracked ledger from a worktree session. Run scripts with the environment's python from the worktree's own cwd instead (`<primary>/.pixi/envs/<env>/bin/python scripts/<x>.py`).

**Why:** 2026-10-31, steward Stories 118.2-118.5 (attended NKP pack run).

**How to apply:** Check `git -C <primary> status` after any cross-checkout command.

**Source:** archive/.claude/memory/feedback/attended-nkp-pack-install-on-rootless-docker-kind-steward-st.md item (10)
