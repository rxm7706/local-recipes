---
name: "register-a-new-docs-page-in-docs-map-yaml"
description: "Register every new quadrant page under docs/ in docs/map.yaml and re-render docs/MAP.md in the same change"
metadata:
  type: feedback
---

A page under one of the four quadrant directories of `docs/` (tutorials, how-to, reference, explanation) is not a page until `docs/map.yaml` lists it. The docs-site nav loader throws "docs/map.yaml and docs/ disagree: quadrant page missing from map.yaml: <path>", which reds the Pages build job and herald's `test_the_live_map_and_docs_agree` in `src/shared/packages/pyforge-herald/tests/unit/test_docs_site_nav.py`.

**Why:** on 2026-10-31 (PR #2347, steward Story 118.1) a new how-to page landed without its row. The dispatch session's own verify-fix turn fixes the station suite, not the docs map, so the landing was refused, cost a CI round and needed a hand fix.

**How to apply:** in the change that adds the page, give it `verified:` and `sources:` frontmatter, add its row to `docs/map.yaml` (`path`, `quadrant`, `owner`, `kind: authored`, alphabetical within its quadrant), run `pixi run -e pyforge-guild docs-map-render` to re-render the registry section of `docs/MAP.md`, then check with `pixi run -e pyforge-guild docs-map-hygiene-check` and herald's nav test. Re-stamping only the generated rows does not register the page.
