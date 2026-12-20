---
name: "reuse-rendered-pages-only-when-render-reads-only-the-page"
description: "Reuse a rendered docs page only when its render reads nothing but the page; PAGES_REUSE_RENDERED_DOCS stays opt-in"
metadata:
  type: feedback
---

A per-page digest is safe only if rendering reads nothing but the page. `rehype-shelf-links.js` stats every link target, so reuse is opt-in (`PAGES_REUSE_RENDERED_DOCS`) for herald's test builds, whose copy links a tree no test edits; the Pages build leaves it off.

**Why:** PR #2426 (2026-11-27, herald Story 61.1).

**How to apply:** Before caching a render, list every file the render plugins read; keep the cache off for any build where those change.

**Source:** archive/.claude/memory/feedback/traps-met-making-herald-s-test-builds-keep-the-docs-pages-th.md item (4)
