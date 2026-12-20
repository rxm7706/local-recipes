---
name: "key-astro-cachedir-by-build-input-config"
description: "Give each Astro config variant its own cacheDir; Astro empties its content store whenever the config hash changes"
metadata:
  type: feedback
---

Astro empties the whole content store whenever its config changes; it hashes every config key except `vite`, `integrations` and `adapter`. Config that depends on a build input (the Kedro-Viz redirects) changes between builds and empties the store; key `cacheDir` by a hash of that input so each variant keeps its own store.

**Why:** PR #2426 (2026-11-27): redirects emptied the store in 6 of 16 test builds.

**How to apply:** Hash only the config that varies with build inputs into the cacheDir name.

**Source:** archive/.claude/memory/feedback/traps-met-making-herald-s-test-builds-keep-the-docs-pages-th.md item (3)
