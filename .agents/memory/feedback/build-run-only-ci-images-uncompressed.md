---
name: "build-run-only-ci-images-uncompressed"
description: "Build a CI image that is only run on the runner with compression=uncompressed; never one that is pushed"
metadata:
  type: feedback
---

The runner's docker stores images in containerd and compresses every layer on export (167 s of the guild image's 345 s). An image that is only run on the runner can be built with `--output type=image,name=<tag>,compression=uncompressed` and still runs by its name; never do it to an image that is pushed or recorded by ID.

**Why:** PR #2448 (2026-11-28).

**How to apply:** Check the image is neither pushed nor digest-recorded before changing its output.

**Source:** archive/.claude/memory/feedback/traps-met-fitting-the-station-tests-under-the-account-s-job.md item (7)
