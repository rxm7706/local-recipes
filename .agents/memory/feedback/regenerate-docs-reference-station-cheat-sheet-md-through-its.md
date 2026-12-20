---
name: "regenerate-docs-reference-station-cheat-sheet-md-through-its"
description: "Regenerate the station cheat sheet with its pixi task on a clean tree, never by running its script directly"
metadata:
  type: feedback
---

Regenerate docs/reference/station-cheat-sheet.md through its pixi task, `pixi run --frozen -e pyforge-guild docs-station-cli`, on a clean tree. The generator captures a station's --help only when that station's CLI resolves on PATH, so running `python scripts/docs_station_cli.py` outside pixi's activation sees fewer stations and writes a page that docs-currency then finds stale.

**Why:** on wave 2 of the BMAD v7 move (2026-12-17), full preflight runs 4 and 5 each went red on docs-currency alone: first a -dirty stamp from a dirty tree, then a direct run that dropped stations. The full page also showed five station help strings still citing old ids, which the direct run had hidden.

**How to apply:** commit the code change first, then run the task, then commit the page; `-- --check` reports staleness without writing.
