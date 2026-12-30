---
name: "built-site-fixture-trees-have-no-git-docs-roadmap-py-render"
description: "docs_roadmap.py --render must print the page for a fixture tree with no .git; built-site tests call it that way"
metadata:
  type: feedback
---

Built-site fixture trees have no .git. docs_roadmap.py --render still prints the current roadmap for those trees, using a stand-in stamp, so the shelf loader can render during an Astro build. A git checkout still stamps from HEAD.

Enforcement: detector — src/shared/packages/pyforge-herald/tests/meta/test_roadmap.py
