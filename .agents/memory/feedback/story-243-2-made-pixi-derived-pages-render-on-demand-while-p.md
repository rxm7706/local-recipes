---
name: "story-243-2-made-pixi-derived-pages-render-on-demand-while-p"
description: "While derived registries are on, docs-currency skips the pixi-derived pages so a pixi task edit need not rewrite them"
metadata:
  type: feedback
---

Story 243.2 made pixi-derived pages render on demand while pyforge.steward.derived_registries is on. Doctor's docs-currency generated-page check skips docs/how-to/pixi-tasks.md and docs/reference/environments.md in that state, so a pixi task edit can land without rewriting those pages. Flag OFF keeps the previous stale-page check.

Enforcement: detector — docs-currency
