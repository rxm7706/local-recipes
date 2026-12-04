---
name: "a-docs-generator-docs-roadmap-docs-pixi-tasks-stamps-tree-sh"
description: "Restamp a generated page in two commits: its new body, then one clean regenerate; never chase the next sha"
metadata:
  type: feedback
---

A docs generator (docs-roadmap, docs-pixi-tasks, ...) stamps tree <sha>-dirty while the page's rendered body differs from the body HEAD holds. So commit the regenerated page, regenerate once more on the clean tree and commit the clean stamp. Every further run stamps the new HEAD's sha and never settles; docs-currency compares bodies, so stop after the clean stamp (steward Epic 159, 2026-12-03).
