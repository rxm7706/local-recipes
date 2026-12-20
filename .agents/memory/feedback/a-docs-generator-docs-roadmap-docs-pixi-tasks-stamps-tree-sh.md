---
name: "a-docs-generator-docs-roadmap-docs-pixi-tasks-stamps-tree-sh"
description: "Regenerate a page once, in the change that moved it; a body-equal run writes nothing and no run writes docs/map.yaml"
metadata:
  type: feedback
---

A docs generator (docs-roadmap, docs-pixi-tasks, ...) writes only its own page, and only when the rendered body differs from the page on disk with the stamp header stripped; otherwise it writes nothing and prints `unchanged (no content change)`. No generator writes `docs/map.yaml`. So run the generator after the last edit that moves the page's sources and commit the page in that same change; there is no clean-tree restamp to make. docs-currency compares bodies, so a header that names an older tree is still current.

**Why:** until doctor Story 30.6 (2026-12-17) every run restamped the page's header and its row in `docs/map.yaml`, so a regenerated page took two commits (its body, then a clean-tree restamp) and the next run stamped the next sha (steward Epic 159, 2026-12-03). Story 30.6 moved the stamp into the page alone and made a body-equal run a no-op.
