---
name: "dispatch-guild-container-before-merging-image-changes"
description: "Dispatch guild-container on the branch before merging a change to anything the guild image ships"
metadata:
  type: feedback
---

guild-container runs only on a push to main and on a dispatch, never on a pull request, so a new secret pattern in steward's table, or a change to shipped package sources, reds main after the merge on files no PR touched. `tests/scripts/test_guild_image_package_sources_scan_clean.py` now runs the image's scan over the shipped sources and their compiled code on every PR; also dispatch `gh workflow run pyforge-station-tests.yml --ref <branch>` before merging.

**Why:** PR #2425 added a pattern that redded main; PR #2444 (2026-11-27, steward Story 118.10) fixed it.

**How to apply:** Run the scan test locally, then dispatch the workflow on the branch and read guild-container.

**Source:** archive/.claude/memory/feedback/traps-met-making-the-guild-image-s-secret-scans-pass-and-run.md item (1)
