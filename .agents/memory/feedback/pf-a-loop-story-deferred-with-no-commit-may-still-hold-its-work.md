---
name: "pf-a-loop-story-deferred-with-no-commit-may-still-hold-its-work"
description: "A loop story deferred with commit_sha null may still hold its work: check its preserve branch, patch and transcript"
metadata:
  type: feedback
---

A story that a loop home's `state.json` shows deferred or escalated with `commit_sha` null, while the Tier-3 feed may already say done, has not necessarily lost its work. Before re-implementing it, look for the attempt in this order: an `attempt-preserve/<run>-<hash>` branch (or its `preserve/` tag twin), then the raw `failed/<story>/changes.patch`, then the dev session's own Claude Code transcript, which can carry the full diff inside an adversarial-review Agent prompt.

**Why:** On 2026-08-14, bmad-loop 0.9.0's `task.baseline_commit` drifted to a later commit while a dev session was still running. A reviewed attempt was then rejected ("spec baseline does not match orchestrator-recorded baseline"), and the run moved on to the next story instead of stopping. Five stories hit it in one session (marshal 8.1-9.5, 9.6 and 10.1; mason 3.6-3.9). Marshal 10.1, the intent-gap variant, left neither a branch nor a patch, and its diff survived only in the transcript. The root cause and the upstream report (bmad-loop issue #701) are in `docs/dreams/pyforge-marshal.md` § 2026-09-16.

**How to apply:** (1) Read the story's row in `~/.bmad-loops/<slug>/` state and the run journal. (2) List `attempt-preserve/*` branches and `preserve/` tags for the story. (3) Look for `failed/<story>/changes.patch` in the run. (4) Only then search the session transcript, and rebuild the patch from it. Recover through `bmad-loop-resolve` or `marshal factory resume`, never a bare re-arm (`reference/bmad-loop-escalation-and-landing-traps.md`).

**Source:** archive/.claude/memory/project/the-stuck-orchestrator-baseline-bug-bmad-loop-s-task-baselin.md
