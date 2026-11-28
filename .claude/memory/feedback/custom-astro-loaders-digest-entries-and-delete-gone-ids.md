---
name: "custom-astro-loaders-digest-entries-and-delete-gone-ids"
description: "A custom Astro content loader must digest entries to skip work and delete ids it no longer sees"
metadata:
  type: feedback
---

Astro's content store (`node_modules/.astro/`) outlives a build in the same tree. A custom loader such as `docs-site/src/loaders/shelf-docs-loader.ts` must store a digest per entry and skip unchanged ones, as Astro's glob loader does, and must delete the ids it no longer sees, or a deleted page stays in the store and the next local build publishes it.

**Why:** PR #2426 (2026-11-27, herald Story 61.1): the loader rendered all 94 docs pages every build (4.3 s of 7 s).

**How to apply:** Test a loader change by deleting a page and rebuilding in the same tree.

**Source:** archive/.claude/memory/feedback/traps-met-making-herald-s-test-builds-keep-the-docs-pages-th.md item (2)
