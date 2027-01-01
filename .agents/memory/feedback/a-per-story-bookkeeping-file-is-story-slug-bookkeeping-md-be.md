---
name: "a-per-story-bookkeeping-file-is-story-slug-bookkeeping-md-be"
description: "story_covers_check skips story-<slug>-bookkeeping.md beside a Story ticket"
metadata:
  type: feedback
---

A per-Story bookkeeping file is story-<slug>-bookkeeping.md beside the Story ticket and carries no frontmatter. scripts/story_covers_check.py skips plan, result and bookkeeping files when it globs story-*.md; otherwise detectors-ci cannot judge the tree once a Story has written bookkeeping.

Enforcement: detector — story_covers_check
